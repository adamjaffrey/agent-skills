"""Render a participant's transcription. All identifiers and columns are derived."""
import argparse
import json
import os
import re
import tempfile
from typing import NamedTuple
import sys
import unicodedata
from collections import defaultdict, deque
from pathlib import Path

LEGEND = """- 🟩 Green – Trigger or outcome
- 🟨 Yellow – Human or manual action
- 🟦 Blue – Decision or judgement
- 🟧 Orange – Exception, failure or rework
- 🟪 Purple – AI action
- ⬜ White – Digital structural marker only, no additional activity"""
INPUT = "MULTIPLE INPUTS"
FLAT = {INPUT, "MULTIPLE OUTPUTS", "ALTERNATIVE OUTPUTS"}
HEADINGS = FLAT | {"LOOP CONDITION"}
for kind, action, options in [
    ("DECISION", "CHOOSE", ("ONE", "ANY")),
    ("PATHS", "RUN", ("ONE", "ANY", "ALL")),
    ("PARALLEL PATHS", "RUN", ("ONE", "ANY", "ALL")),
]:
    HEADINGS.add(kind)
    HEADINGS.update(f"{kind} ({action} {x})" for x in options)
NAV = {"go": "GO TO", "return": "RETURN TO", "loop": "LOOP BACK TO",
       "exit": "EXIT LOOP + GO TO"}
UNKNOWN = ("[UNREADABLE TEXT]", "[UNRECOGNISED AUDIO]",
           "[DESTINATION UNCLEAR]", "[DIRECTION UNCLEAR]")
UNPLACED = "───── UNPLACED NOTES ─────"
RULE = "=" * len(UNPLACED)
KEPT = "───── SEPARATE NOTES ─────"
SHARED = "┌──── SHARED DESTINATION ────┤"


def require(ok, message):
    if not ok:
        raise ValueError(message)


def line(value):
    require(isinstance(value, str) and value.strip() == value and value
            and value.isprintable(), f"Expected one nonempty line: {value!r}")
    return value


def fields(obj, allowed):
    require(isinstance(obj, dict), "Expected a JSON object")
    require(not obj.keys() - set(allowed.split()), f"Check fields in {obj}")


def width(text):
    return sum(0 if unicodedata.combining(c) else
               2 if unicodedata.east_asian_width(c) in "WF" else 1 for c in text)


def letters(n):
    result = ""
    while n:
        n, i = divmod(n - 1, 26)
        result = chr(65 + i) + result
    return result


def route(obj):
    return next((k for k in (*NAV, "unclear", "terminal") if k in obj), None)


def check_route(obj):
    require(sum(k in obj for k in (*NAV, "unclear", "terminal")) <= 1, "Conflicting destinations")
    if "terminal" in obj:
        require(obj["terminal"] is True, "Use terminal only for a confirmed endpoint")
    if "unclear" in obj:
        require(obj["unclear"] in ("direction", "destination"), "Invalid uncertainty")


def number(items, n, suffix, keys, notes):
    """Number siblings from the same start. Retain symbolic destinations until edits settle."""
    require(isinstance(items, list) and items, "Supply at least one step")
    result = []
    for i, raw in enumerate(items):
        require(isinstance(raw, (dict, str)), "Expected note or group")
        item = {"note": raw} if isinstance(raw, str) else dict(raw)
        result.append(item)
        if "note" in item:
            fields(item, "note key break unclear go return loop exit literal")
            require(isinstance(item.get("literal", False), bool), "Use true for literal words")
            check_route(item)
            note = line(item["note"])
            require(note == "⬜" or (len(note)>2 and note[0] in "🟩🟨🟦🟧🟪⬜❓" and note[1:2] == " "
                    and note[2:].strip() == note[2:]), f"Check note: {note}")
            require(item.get("break", False) in (True, False, "direction"), "Invalid break")
            item["id"] = (n, suffix)
            notes.append(item)
            if "key" in item:
                key = line(item["key"])
                require(key not in keys, f"Duplicate key: {key}")
                keys[key] = item
            n += 1
            continue
        if "side" in item:
            fields(item, "side")
            require(i and "note" in result[-2] and not route(result[-2]),
                    "A side path needs a connected source step")
            steps, n = number(item.pop("side"), n, suffix + "-A", keys, notes)
            require("note" in steps[0] and not steps[0].get("break"),
                    "Start a side path with a connected note")
            item.update(heading=None, paths=[{"steps": steps}])
            continue
        fields(item, "heading paths wait")
        h = item["heading"]
        require(h in HEADINGS, f"Unknown heading: {h}")
        require(item.get("wait") in (None, "ALL", "ANY"), "Invalid wait")
        paths = item["paths"]
        require(isinstance(paths, list) and len(paths) >= 2, "A split needs two or more paths")
        require(h != INPUT or i == 0, "Start with inputs")
        require(i or h in FLAT, "Supply the source of the split")
        ends, branches = [], []
        for j, path in enumerate(paths, 1):
            fields(path, "when steps go return loop exit unclear terminal")
            check_route(path)
            branch = dict(path)
            if "when" in path:
                line(path["when"])
            branch["steps"], end = number(path["steps"], n, suffix + "-" + letters(j), keys, notes)
            ends.append(end)
            branches.append(branch)
        n = max(ends)
        item["paths"] = branches
    return result, n


def endpoints(group):
    """Follow only the final split in a branch. Earlier internal joins stay local."""
    for branch in group["paths"]:
        last = branch["steps"][-1]
        if "paths" in last:
            require(not route(branch), "Put navigation on the active child paths")
            yield from endpoints(last)
        else:
            require(not (route(branch) and route(last)), "Two endings on one step")
            yield (branch if route(branch) else last), last


def check_destination(obj, last, keys):
    verb = route(obj)
    key = line(obj[verb])
    require(key in keys, f"Unknown destination: {key}")
    if verb in ("loop", "return"):
        require(keys[key]["id"][0] < last["id"][0], "Return or loop needs an earlier step")
    # A nested endpoint may be checked again by its parent. Count each source once.
    keys[key].setdefault("sources", set()).add(last["id"])
    return key


def contains_destination(items, destinations):
    for item in items:
        if item.get("key") in destinations:
            return True
        for branch in item.get("paths", ()):
            if contains_destination(branch["steps"], destinations):
                return True
    return False


def connections(items, keys, separate):
    """Collect destinations throughout this scope, even before a later local outcome."""
    destinations = set()
    for i, item in enumerate(items):
        following = items[i+1] if i+1 < len(items) else {}
        if "note" in item:
            if route(item) in NAV:
                require("paths" not in following,
                        "A split after navigation needs its own source step")
                key = check_destination(item, item, keys)
                if route(item) in ("go", "exit"):
                    destinations.add(key)
            continue
        incoming = set()
        for branch in item["paths"]:
            incoming.update(connections(branch["steps"], keys, separate))
        ends = list(endpoints(item))
        for obj, last in ends:
            k = route(obj)
            if k in NAV:
                key = check_destination(obj, last, keys)
                if k in ("go", "exit"):
                    incoming.add(key)
        destinations.update(incoming)
        if item["heading"] is None:
            require(not following or "note" in following, "Supply the next main step before another split")
            item["continues"] = bool(following and not following.get("break") and
                                     (following.get("key") not in separate or "break" in following))
            continue
        if item["heading"] == INPUT:
            item["separate"] = any(route(obj) for obj, _ in ends)
            if not item["separate"]:
                require(all(len(p["steps"]) == 1 and "note" in p["steps"][0] for p in item["paths"]),
                        "Give separate input routes explicit destinations")
                require("wait" not in item, "Specify each incoming route for a wait")
                continue
            require(all(route(obj) for obj, _ in ends), "Identify each separate input route")
            if len(incoming) > 1:
                # An input may also enter a child of a decision. That child still
                # has its own incoming arrow. Only detach peers in this sequence.
                separate.update(x["key"] for x in items if x.get("key") in incoming)
        # A break removes the implicit arrow, never an explicit incoming route.
        resumes = following.get("key") in incoming
        if (following and not following.get("break")) or "wait" in item:
            require(resumes, "Resumption needs an incoming route to its keyed step")
        elif incoming and following and not resumes:
            # Search only later sections, so a join inside this group stays local.
            resumes = contains_destination(items[i+2:], incoming)
        if resumes:
            require(all(route(obj) for obj, _ in ends),
                    "Missing destination. Mark a confirmed independent endpoint as terminal")
        if "wait" in item:
            require(item["wait"] in ("ANY","ALL") and not following.get("break"),
                    "Wait needs a connected resumption")
    return destinations


class Cell(NamedTuple):
    x: int
    before: str
    kind: str
    source: dict
    field: int = 0


def text(cell, keys):
    obj = cell.source
    if cell.kind == "rule":
        return RULE
    if cell.kind == "shared":
        return SHARED
    if cell.kind == "divider":
        return KEPT if obj.get("confirmed") else UNPLACED
    if cell.kind == "note":
        note = obj["note"]
        return (note[0] + " " + obj["label"].ljust(cell.field) + note[1:]).rstrip()
    if cell.kind == "criterion":
        return "[" + obj["when"].upper() + "]"
    if cell.kind == "nav":
        verb = route(obj)
        if verb == "unclear":
            return "└──→ " + UNKNOWN[2] if obj[verb] == "destination" else UNKNOWN[3]
        return f"└──→ {NAV[verb]} STEP " + keys[obj[verb]]["label"]
    if cell.kind == "direction":
        return UNKNOWN[3]
    if cell.kind == "wait":
        rule = "ALL PATHS" if obj["wait"] == "ALL" else "ANY PATH"
        return f"┌──── WAIT FOR {rule} ────┤"
    if cell.kind == "hold":
        return "│"
    starts = obj["starts"]
    first = starts[0]
    if obj["heading"] is None:
        return ("├" if obj["continues"] else "└") + "─" * (first - 1) + "┐"
    bar = ("└" + "─" * (first - 1) + "┬" if first else "├") + "──── " + obj["heading"] + " "
    for col in starts[1:]:
        if cell.kind == "join":
            end = "┘" if col == starts[-1] else "┴"
        else:
            end = "┐" if col == starts[-1] else "┬"
        bar += "─" * (col - len(bar)) + end
    return bar


def combine(paths, starts):
    """Defer other activities during navigation. Preserve each pending child's own origin."""
    queues = [deque(path) for path in paths]
    while any(queues):
        moving = [bool(q and any(c.kind == "nav" for c in q[0])) for q in queues]
        row = []
        for q, origin, navigating in zip(queues, starts, moving):
            if not q:
                continue
            if any(moving) and not navigating:
                cells = [Cell(c.x + j, "│", "hold", {}) for c in q[0]
                         for j, ch in enumerate(c.before) if ch in "│↓"]
            else:
                cells = q.popleft()
            row.extend(c._replace(x=c.x + origin) for c in cells)
        yield row


def field_width(items):
    size = 0
    for item in items:
        if "note" in item:
            size = max(size, len(item["label"]))
        elif item["heading"] in FLAT:
            size = max(size, *(field_width(p["steps"]) for p in item["paths"]))
    return size


def measure(rows, keys):
    return max(c.x + width(text(c, keys)) for row in rows for c in row)


def draw(items, keys, separate, geometry, field=0):
    field = max(field, field_width(items))
    groups = [item for item in items if "heading" in item]
    for item in groups:
        h = item["heading"]
        branches = item["paths"]
        shared = max(field if h in FLAT else 0, *(field_width(p["steps"]) for p in branches))
        paths = []
        has_conditions = any("when" in p for p in branches)
        for p in branches:
            rows = draw(p["steps"], keys, separate, geometry, shared)
            if has_conditions:
                if "when" not in p and h == INPUT and not item["separate"]:
                    rows.insert(0, [])  # No upstream line above a starting trigger.
                else:
                    rows.insert(0, [Cell(0, "│", "criterion" if "when" in p else "hold", p)])
            if route(p) not in (None, "terminal"):
                rows.append([Cell(0, "│", "nav", p)])
            paths.append(rows)
        item["rows"] = paths
        item["sizes"] = [(measure(rows, keys), len(rows)*2-1) for rows in paths]
        item["starts"] = [0 if h in FLAT else field + 4]

    for j in range(1, max((len(g["rows"]) for g in groups), default=1)):
        peers = [g for g in groups if len(g["rows"]) > j]
        right = max(g["starts"][-1] + max(g["sizes"][j-1][0] + 4,
                    len(g["heading"]) + 11 if j == 1 else 0) for g in peers)
        for g in peers:
            g["starts"].append(right)

    out = []
    resume = False
    after_wait = False
    for item in items:
        if "note" in item:
            if item.get("break") == "direction":
                out.append([Cell(0, "│", "direction", item)])
            independent = not after_wait and item.get("key") in separate and "break" not in item
            sep = "" if resume or item.get("break") or independent else "↓"
            if not after_wait and len(item.get("sources", ())) >= 2:
                out.append([Cell(0, "│" if sep else "", "shared", item)])
                sep = "↓"
            after_wait = False
            out.append([Cell(0, sep, "note", item, field)])
            resume = bool(route(item))
            if resume:
                out.append([Cell(0, "│", "nav", item)])
            continue
        starts = item["starts"]
        geometry.append((field, tuple(starts), tuple(item["sizes"])))
        rows = list(combine(item.pop("rows"), starts))
        if item["heading"] is None:
            out.append([Cell(0, "│", "split", item, field)])
            for row in rows:
                if item["continues"]:
                    row.insert(0, Cell(0, "│", "hold", {}))
                out.append(row)
            resume = False
            continue
        common = item["heading"] == INPUT and not item["separate"]
        if common:
            out.extend(rows)
            stem = "".join("│".ljust(b-a) for a,b in zip(starts,starts[1:])) + "│"
            out.append([Cell(0, stem, "join", item)])
        else:
            out.append([Cell(0, "│", "split", item)])
            out.extend(rows)
        resume = not common
        if "wait" in item:
            out.append([Cell(0, "", "wait", item)])
            after_wait = True
            resume = False
    return out


class Notes(list):
    """Numbered source records with an independent description of each display slot."""


def trace(items, separate, expected, origin=0):
    """Read the source in path order, independently of the row scheduler and paint pass."""
    def record(kind, obj, column=origin):
        expected[column].append((kind, id(obj)))

    prior = None
    for item in items:
        if "paths" in item:
            common = item["heading"] == INPUT and not item["separate"]
            if not common:
                record("split", item)
            for p, offset in zip(item["paths"], item["starts"]):
                col = origin + offset
                if "when" in p:
                    record("criterion", p, col)
                trace(p["steps"], separate, expected, col)
                if route(p) not in (None, "terminal"):
                    record("nav", p, col)
            if common:
                record("join", item)
            if "wait" in item:
                record("wait", item)
        else:
            if item.get("break") == "direction":
                record("direction", item)
            if len(item.get("sources", ())) >= 2 and not (prior and "wait" in prior):
                record("shared", item)
                item["shared"] = True
            record("note", item)
            if route(item):
                record("nav", item)
            item["detached"] = not (prior and "wait" in prior) and bool(item.get("break") or
                (item.get("key") in separate and "break" not in item) or
                (prior and ("note" in prior and route(prior) or
                 "paths" in prior and prior["heading"] is not None and "wait" not in prior and
                 (prior["heading"] != INPUT or prior["separate"]))))
        prior = item


def layout(data):
    # Share numbering, but never infer or allow a route across a divider.
    groups = data.get("disconnected", [])
    require(isinstance(groups, list), "Supply a list of disconnected groups")
    notes, sections, keys, end = Notes(), [], {}, 1
    for index, group in enumerate([data, *groups]):
        if index:
            fields(group, "steps confirmed")
            require(isinstance(group.get("confirmed", False), bool), "Invalid confirmation")
        local = {}
        items, end = number(group["steps"], end, "", local, notes)
        require(keys.keys().isdisjoint(local), "Duplicate destination key across sections")
        keys.update(local)
        divider = {"confirmed": group.get("confirmed", False)} if index else None
        sections.append((divider, items, local))
    digits = max(2, len(str(end-1)))
    for note in notes:
        n, suffix = note["id"]
        note["label"] = str(n).zfill(digits) + suffix
    geometry, rows = [], []
    notes.expected = defaultdict(list)
    for divider, items, local in sections:
        separate = set()
        connections(items, local, separate)
        if divider is not None:
            if not divider["confirmed"]:
                rows.append([Cell(0, "", "rule", divider)])
                notes.expected[0].append(("rule", id(divider)))
            rows.append([Cell(0, "", "divider", divider)])
            notes.expected[0].append(("divider", id(divider)))
        section = draw(items, local, separate, geometry)
        section[0] = [c._replace(before="") for c in section[0]]
        rows.extend(section)
        trace(items, separate, notes.expected)
    geometry.append((measure(rows,keys), len(rows)*2-1,
                     tuple(tuple((c.x,c.field,c.kind,c.before) for c in r) for r in rows)))
    notes.rows, notes.keys = rows, keys
    return geometry, notes


def paint(notes):
    lines = []
    for index, row in enumerate(notes.rows):
        before = body = ""
        for c in row:
            if c.before:
                require(len(before) <= c.x, "Separator overlaps another column")
                before = before.ljust(c.x) + c.before
            pad = c.x - width(body)
            require(pad >= 0, "Column collision")
            body += " " * pad + text(c, notes.keys)
        if index:
            lines.append(before)
        lines.append(body)
    return "\n".join(lines)


def render(data):
    fields(data, "name state steps disconnected")
    name, state = line(data["name"]), data["state"]
    require(state in ("Current state", "Future state"), "Specify Current state or Future state")
    previous = None
    for _ in range(4):
        geometry, notes = layout(data)
        if geometry == previous:
            diagram = paint(notes)
            verify(diagram, notes)
            return name, state, diagram, notes
        previous = geometry
    raise ValueError("Layout did not stabilise. Check the transcription before review.")


def check_cell(c, keys):
    """Derive exact expected values from the numbered source, without parsing label text."""
    obj = c.source
    if c.kind == "rule":
        return RULE
    if c.kind == "shared":
        return SHARED
    if c.kind == "divider":
        return KEPT if obj.get("confirmed") else UNPLACED
    if c.kind == "note":
        colour, _, wording = obj["note"].partition(" ")
        label = obj["label"]
        return colour + " " + label + (" " * (1+c.field-len(label)) + wording if wording else "")
    if c.kind == "criterion":
        return f'[{obj["when"].upper()}]'
    if c.kind == "hold":
        return "│"
    if c.kind == "direction" or obj.get("unclear") == "direction":
        return "[DIRECTION UNCLEAR]"
    if c.kind == "nav":
        if "unclear" in obj:
            return "└──→ [DESTINATION UNCLEAR]"
        verb = next(k for k in NAV if k in obj)
        return "└──→ " + NAV[verb] + " STEP " + keys[obj[verb]]["label"]
    if c.kind == "wait":
        return {"ALL":"┌──── WAIT FOR ALL PATHS ────┤", "ANY":"┌──── WAIT FOR ANY PATH ────┤"}[obj["wait"]]
    origins = obj["starts"]
    start = origins[0]
    if obj["heading"] is None:
        require(origins == [c.field + 4], "Incorrect side path indentation")
        return ("├" if obj["continues"] else "└") + "─" * (c.field + 3) + "┐"
    require(origins[1]-start >= len(obj["heading"])+11, "Heading has insufficient padding")
    expected = ["─"] * (origins[-1]+1)
    expected[0] = "└" if start else "├"
    if start:
        expected[start] = "┬"
    caption = " " + obj["heading"] + " "
    expected[start+5:start+5+len(caption)] = caption
    for x in origins[1:-1]:
        expected[x] = "┴" if c.kind == "join" else "┬"
    expected[-1] = "┘" if c.kind == "join" else "┐"
    return "".join(expected)


def section_start(rows, i):
    return i == 0 or rows[i-1][0].kind == "divider"


def detached(c):
    # The heading inherits any break. Its own arrow always reaches the note.
    return (c.kind == "shared" or (c.kind == "note" and not c.source.get("shared"))) and c.source["detached"]


def check_continuations(rows):
    """Walk upward from source-backed events. Never use scheduled holds as evidence."""
    required = set()
    for i in reversed(range(len(rows))):
        supplied, incoming, holds = set(), set(), set()
        for c in rows[i]:
            if c.kind == "hold":
                holds.add(c.x)
                continue
            if c.kind == "split":
                supplied.update(c.x + x for x in c.source["starts"])
                if c.source.get("continues"):
                    supplied.add(c.x)
            else:
                supplied.add(c.x)
            if c.kind == "join":
                incoming.update(c.x + x for x in c.source["starts"])
            elif c.kind != "wait" and not detached(c):
                incoming.add(c.x)
        # A live column that skips this text row must continue vertically.
        # Unlabelled inputs at the top have no preceding source.
        first = section_start(rows, i)
        live = set() if first else required - supplied
        require(holds == live, "Missing or unexpected continuation")
        required = set() if first or rows[i][0].kind in ("divider", "rule") else live | incoming


def verify(diagram, notes):
    check_continuations(notes.rows)
    lines = diagram.split("\n")
    require(len(lines) == len(notes.rows)*2-1, "Unexpected row count")
    seen = set()
    actual = defaultdict(list)
    for i, cells in enumerate(notes.rows):
        body = lines[i*2]
        sep = lines[i*2-1] if i else ""
        cursor = col = 0
        connectors = {}
        for c in cells:
            if c.kind != "hold":
                actual[c.x].append((c.kind, id(c.source)))
            expected = check_cell(c, notes.keys)
            gap = c.x-col
            require(gap >= 0 and body[cursor:cursor+gap] == " "*gap, "Column shifted")
            cursor += gap
            require(body.startswith(expected, cursor), f"Changed content on row {i*2+1}")
            cursor += len(expected)
            col = c.x + width(expected)
            if c.kind == "note":
                require(c.source["label"] not in seen, "Duplicate step")
                seen.add(c.source["label"])
            if not section_start(notes.rows, i) and c.kind not in ("divider", "rule"):
                if c.kind == "join":
                    connectors.update({c.x+x:"│" for x in c.source["starts"]})
                elif c.kind != "wait" and not detached(c):
                    connectors[c.x] = "↓" if c.kind == "note" else "│"
        require(cursor == len(body), "Unexpected trailing content")
        require(len(sep) == max(connectors,default=-1)+1 and
                all(ch == connectors.get(x," ") for x,ch in enumerate(sep)), "Incorrect connector row")
    require(actual == notes.expected, "Path content or ordering differs from source")
    require(seen == {n["label"] for n in notes}, "Missing step")


def known_text(note):
    words = note["note"][2:]
    if not note.get("literal"):
        for marker in UNKNOWN:
            words = words.replace(marker, "")
    return words


def unresolved(notes):
    for row in notes.rows:
        for c in row:
            if c.kind == "divider" and not c.source.get("confirmed"):
                return True
            if c.kind == "note":
                if c.source["note"].startswith("❓") or known_text(c.source) != c.source["note"][2:]:
                    return True
            elif c.kind in ("direction","nav") and ("unclear" in c.source or c.kind == "direction"):
                return True
            elif c.kind == "criterion" and any(x in c.source["when"].upper() for x in UNKNOWN):
                return True
    return False


def document(name, state, diagram, draft=False, preview=False, notes=None):
    if not draft and not preview:
        require(not name.startswith("DRAFT – "), "Remove the draft title prefix")
        pending = unresolved(notes) if notes is not None else (
            UNPLACED in diagram.splitlines() or any(x in diagram for x in UNKNOWN)
            or any(row.lstrip().startswith("❓") for row in diagram.splitlines()))
        require(not pending and not any(x in name for x in UNKNOWN), "Resolve placeholders or save a draft")
    title = ("DRAFT – " if draft else "") + name
    return (f"# {title}\n\n## Process State\n\n- {state}\n\n## Sticky Note Colour Legend\n\n"
            f"{LEGEND}\n\n## Process Map\n\n```text\n{diagram}\n```\n")


def verify_file(content, notes):
    # The title and state are single lines. Only the document header opens the map.
    _, marker, body = content.partition("\n## Process Map\n\n```text\n")
    closing = "\n```\n"
    require(marker and body.endswith(closing), "Missing diagram boundaries")
    verify(body[:-len(closing)], notes)


def save(path, content, notes):
    """Verify a private candidate before publication. Never overwrite another file."""
    for _ in range(2):
        with tempfile.TemporaryDirectory(dir=path.parent) as tmp:
            candidate = Path(tmp) / "map.md"
            candidate.write_bytes(content.encode())
            if candidate.read_bytes() != content.encode():
                continue
            verify_file(content, notes)
            os.link(candidate, path)
            saved = path.read_bytes()
            if saved == content.encode():
                verify_file(saved.decode(), notes)
                return
            if not path.samefile(candidate):
                raise ValueError("Output replaced by another writer. Choose a new filename.")
            path.unlink()
    raise ValueError("Readback failed twice. Keep the reviewed map and retry in a new location.")


def filename(name, draft=False, copy_number=1):
    """Derive a single path component without changing the document title."""
    require(copy_number >= 1, "Use a positive copy number")
    text = unicodedata.normalize("NFKC", name).lower().replace("&", " and ")
    text = text.replace("'", "").replace("’", "")
    slug = re.sub(r"[\W_]+", "-", text).strip("-")
    while slug.endswith("-process-map"):
        slug = slug.removesuffix("-process-map")
    if slug and slug != "process-map":
        slug += "-process-map"
    else:
        slug = "process-map"
    if copy_number > 1:
        slug += f"-{copy_number}"
    return slug + ("-draft.md" if draft else ".md")


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("source", type=Path)
    mode = parser.add_mutually_exclusive_group()
    mode.add_argument("--approved", type=Path, metavar="REVIEWED_MAP")
    mode.add_argument("--resume", type=Path, metavar="SAVED_DRAFT")
    mode.add_argument("--draft", action="store_true")
    parser.add_argument("--folder", type=Path, help="Existing destination directory")
    parser.add_argument("--copy-number", type=int, default=1, help="Use 2 or higher for an agreed copy")
    parser.add_argument("--filename", action="store_true", help="Print the intended filename without saving")
    args = parser.parse_args()
    name, state, diagram, notes = render(json.loads(args.source.read_text(encoding="utf-8")))
    target = filename(name, args.draft, args.copy_number)
    if args.filename:
        require(not (args.folder or args.approved or args.resume), "Use --filename separately")
        print(target)
        return
    for note in notes:
        text = known_text(note)
        if len(text) > 50:
            print("Review long label at STEP " + note["label"], file=sys.stderr)
    review = document(name, state, diagram, preview=True)
    if args.resume:
        require(args.resume.read_text(encoding="utf-8") == document(name, state, diagram, draft=True),
                "Draft differs from transcription. Review discrepancies before editing.")
    if args.approved:
        require(args.approved.read_text(encoding="utf-8") == review, "Review has changed")
    if args.draft or args.approved:
        require(args.folder and args.folder.is_dir(), "Supply an existing destination with --folder")
        content = document(name, state, diagram, args.draft, notes=notes)
        output = args.folder / target
        save(output, content, notes)
        print(output)
    else:
        require(not args.folder and args.copy_number == 1, "Choose --draft or --approved to export")
        print(review, end="")


if __name__ == "__main__":
    try:
        main()
    except (ValueError, KeyError, TypeError, OSError) as exc:
        sys.exit(f"Check transcription or file: {exc}")
