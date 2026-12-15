---
name: process-map-generator-drawing
description: Transcribe and render the process map.
metadata:
  schema: "pgs/document/v4"
  version: "26.12.10"
  update_summary: "Derive export paths and protect existing maps"
  updated_at: "Tue 15 Dec 2026 at 09:48:56 pm AEDT (+11:00)"
  updated_by: "Adam Jaffrey"
  update_assisted_by_agent: "ChatGPT Codex"
---

# Drawing and Files

## Transcribe Privately

Use a private temporary directory. Write UTF-8 JSON as data, never shell commands from notes. Do not show the working JSON. Start with a sequence using the [capture rules](capture.md#read-the-layout) for arrows, alignment and handwritten capitals.

```json
{"name":"Enquiry","state":"Current state","steps":["🟩 Email received","🟨 Read email","🟨 Send reply","🟩 Enquiry closed"]}
```

Use `Current state` or `Future state`. Each string is one note, with the display wording after a square and one space. Use 🟩 trigger or outcome, 🟨 human or manual action, 🟦 decision or judgement, 🟧 exception, failure or rework, 🟪 AI action. Preserve actual colours over inferred roles. Use ⬜ only for a supplied intermediate state or direct connection without an activity. A bare `"⬜"` is valid. Use `{"note":"🟨 Another section","break":true}` where no connection exists. Use `"break":"direction"` before the other endpoint of an unclear connection. For a source with an unknown destination, use `{"note":"🟨 Review","unclear":"destination"}`. Never add an activity for a gap.

Keep literal characters such as ❓ or “🟩 02” inside the label. If a label uses placeholder words literally, use `{"note":"🟨 Type [UNREADABLE TEXT]","literal":true}` only after confirming every apparent placeholder in that label is intentional. Never use this to clear uncertainty.

For direct navigation, put a verb on the source note, such as `{"note":"🟧 Correct address","return":"check"}` after `{"key":"check","note":"🟨 Check address"}`. No split is required.

## Disconnected Notes

Keep the main sequence in `steps`. Append a top-level `disconnected` list, one object per isolated note or group. Each has its own `steps` using the same syntax. Preserve all internal routes. Keys must be unique across the map. A known route to or from the main sequence belongs in the main map.

```json
{"name":"Follow-up","state":"Current state","steps":["🟩 Call booked"],"disconnected":[{"steps":["🟩 Quote sent"]},{"steps":["🟨 Review","🟪 Send SMS"]}]}
```

Use `confirmed:true` on a group only when the participant explicitly keeps it separate. On resumption, UNPLACED NOTES still needs a decision. SEPARATE NOTES records that decision. A pending group blocks final export. A plain `break` only suppresses an arrow within a known layout. It cannot replace a divider for an isolated group.

## Side Paths

For one offset path beside a main sequence, insert a `side` list immediately after its source. The next main note continues directly from the source. The side path ends independently unless it has its own navigation. Never assume a return. Use a formal group instead for multiple sibling paths, explicit conditions or a wait.

```json
{"name":"Follow-up","state":"Current state","steps":["🟨 Client responds or books",{"side":["🟩 Call booked"]},"🟨 Attempt outbound call"]}
```

Start with a connected side note. Put any known navigation or uncertainty on the relevant note. Put isolated notes in `disconnected` even if the main sequence ends on a side path. When reviewing, trace both the continuing main line and the indented path back to the source. See the [photo example](examples.md#offset-outcomes).

## When Paths Split

Navigation ends the current path. If a split follows a navigation instruction directly, check the original map for the split’s source. Correct the transcription without inventing a step. A section break only removes the arrow between adjacent notes. If paths explicitly target a step across a break, check every path ending just as you would for an adjacent join.

Insert a group where paths diverge. Each path contains its own steps, including any nested groups. Give a destination a unique private key. Use that key wherever the map points there. Keep keys stable when editing.

```json
{
  "name":"Claim", "state":"Future state",
  "steps":[
    "🟩 Claim received", "🟦 Receipt attached?",
    {"heading":"DECISION (CHOOSE ONE)","paths":[
      {"when":"Yes","steps":["🟨 Check receipt"],"go":"log"},
      {"when":"No","steps":["⬜ No receipt"],"go":"log"}
    ]},
    {"key":"log","note":"🟩 Claim logged"}
  ]
}
```

- Use `DECISION` for choices, `PATHS` for routes, `PARALLEL PATHS` for concurrent activities and `LOOP CONDITION` for repetition. Use `when` only for supplied criteria. Keep plain headings when selection is unspecified.
- Append ` (CHOOSE ONE)` or ` (CHOOSE ANY)` to decisions. For either path heading use ` (RUN ONE)`, ` (RUN ANY)` or ` (RUN ALL)` only when established. ONE means exactly one. ANY permits one or more, including all. ALL is mandatory execution, so there is no CHOOSE ALL.
- Use `go`, `return`, `loop` or `exit` on a path for GO TO, RETURN TO, LOOP BACK TO or EXIT LOOP + GO TO STEP. Give each incoming path its actual destination, including nested children that go straight to an outer join. Put the verb on the path or its last note, never both. When a group resumes, put `"terminal":true` on each path that ends independently, including green outcomes. If a nested route exits early to an outer join, keep its destination on that route and mark any separate local outcome on its own path. This private flag adds no step. Use the supplied connections to identify endpoints. Ask only if the source is ambiguous. If validation flags an incomplete join, review the map before deciding which endpoints connect. Never invent a destination or use a terminal flag to silence a warning. Use `"unclear":"destination"` or `"unclear":"direction"` for an uncertain route.
- Add `"wait":"ALL"` or `"wait":"ANY"` on the group only for a supplied wait before the next keyed step. Wait for all activated paths or the first to finish, independently of the starting rule.
- Start with `MULTIPLE INPUTS` for several triggers. Omit navigation for a common immediate start. Put supplied criteria in `when`. Give separate destinations explicit keys and routes. Separate input destinations in the same sequence stay disconnected by default. Keep a decision’s own arrow to a child even if a separate input also reaches it. Put `"break":true` before a distinct routed section, or `"break":false` on the next target only if the preceding note actually leads there. End with `MULTIPLE OUTPUTS` for several outcomes or `ALTERNATIVE OUTPUTS` for mutually exclusive outcomes.

## Shared Destinations

Use the same private key for the same destination. The renderer adds `┌──── SHARED DESTINATION ────┤` above any intermediate step or outcome targeted by two or more explicit navigation instructions. A supplied wait takes precedence. This marker adds no activity, timing rule or connection. Preserve separate source notes even when their wording matches. Keep `"break":true` on the destination if the preceding step does not lead there.

## Render and Check

From the package directory, substitute actual file paths in these commands. Keep the reviewed text unchanged until the next revision.

```sh
python3 -B scripts/render.py map.json > review.txt
python3 -B scripts/render.py map.json --approved review.txt --folder "/chosen/folder"
python3 -B scripts/render.py map.json --draft --folder "/chosen/folder"
```

Run only the first command for review. Read the private Markdown preview and any warnings. Use the [full chat handoff](../SKILL.md#show-the-map) with the checked diagram and key. Keep the saved legend unchanged. Compare all details to the participant's source, including the name and state. Use a fenced text block. Regenerate after every edit. Only after explicit approval run the second command. The third is an alternative for an explicitly requested unfinished copy. Use the [save location handoff](../SKILL.md#choose-the-save-location) before export. Pass the resolved directory as a single literal argument. Preserve existing files. Follow the delivery checks below.

If Python cannot run, apply [the same rules](layout.md) using available code, or manually only if code execution is unavailable. Never claim checks you could not perform.


## Export Filenames

Run `python3 -B scripts/render.py map.json --filename` to preview the name without writing. Add `--draft` for an explicitly requested draft. Use the same naming rules for manual exports.

Normalise the name with Unicode NFKC, lowercase it, replace each ampersand with the word "and" surrounded by spaces and remove straight and curly apostrophes. Replace each run of other non-alphanumeric characters with one hyphen and trim outer hyphens. Strip repeated trailing `-process-map` suffixes and append `-process-map.md` once. Use `process-map.md` for an empty result or the name "Process Map". Keep the original title in the file.

For example, "Lead Capture & Follow-Up" becomes `lead-capture-and-follow-up-process-map.md`. Insert `-draft` before the extension for drafts. For an agreed numbered copy, add `--copy-number 2` or the next unused number to both preview and export. Insert the number after `process-map`, as in `claim-process-map-2-draft.md`. If another file appears during saving, offer the choice again.

## Recover and Deliver

When resuming, transcribe the saved draft exactly before changing anything. Run `python3 -B scripts/render.py map.json --resume claim-process-map-draft.md` to compare it with the saved file. If the check fails, compare the original and reconstruction, correct transcription errors and check again. If an older layout differs, compare the notes, connections and markers directly before proceeding. Never overwrite the original or claim an automated match that failed.

After export, reopen the file and compare all four sections with the approved preview or requested draft. The script retries a readback discrepancy once. If an error persists, keep the review, correct the cause and retry with the agreed destination and collision rules. If map content changed, obtain approval again. Supply an accessible attachment or link and identify unfinished drafts clearly. If a link fails, retry delivery from the verified file. If blocked, explain what remains and preserve the participant's work. Remove private working copies after successful delivery.
