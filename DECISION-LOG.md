---
name: agent-skills-decisions
description: Explain the distribution model and the scope of this repository.
metadata:
  schema: "pgs/document/v4"
  version: "26.12.3"
  update_summary: "Link to the Current Licence"
  updated_at: "Tue 15 Dec 2026 at 06:40:43 pm AEDT (+11:00)"
  updated_by: "Adam Jaffrey"
  update_assisted_by_agent: "ChatGPT Codex"
---

# Decision Log

This log explains why the catalogue and the original skill projects are maintained separately.

## 2026-12-15 — Link to the Current Licence

**Decision:** Link every skill to `LICENSE.md` on `main`. Maintain the licence version in that file alone.

**Rationale:** Readers can open the current terms without requiring a new build of every skill when the licence changes.

**Supersedes:** [Keep Attribution With Each Skill](#2026-12-15--keep-attribution-with-each-skill) for the licence URL only.

**Current guidance:** Follow the [licence maintenance instructions](AGENTS.md#licence-maintenance).

## 2026-12-15 — Keep Attribution With Each Skill

**Decision:** Use the Wavelength Internal Use Licence for personal and internal business use. Credit Adam Jaffrey as original author and Wavelength Creative as copyright holder. Match the licence heading to its document version and link each skill to the applicable committed revision.

**Rationale:** Recipients can deliver paid work while keeping the skill and its attribution intact. A fixed link preserves the terms supplied with each copy when the catalogue changes.

**Current guidance:** Follow the [licence maintenance instructions](AGENTS.md#licence-maintenance) and [licence terms](LICENSE.md).

## 2026-12-15 — Distribute Approved Skill Copies

**Decision:** Keep the original packages and development history in their source projects. Track all seven catalogue governance documents in Git. Use a separate distributor as the sole writer to the read-only skills directory.

**Rationale:** A fresh clone needs the full governance record for validation. Copying complete packages preserves the original skill versions and keeps private development history out of the catalogue. Restricting writes helps prevent accidental edits by agents.

**Current guidance:** Follow the [distribution workflow](AGENTS.md#distribution-workflow).
