---
name: agent-skills
description: Browse agent skills by Adam Jaffrey and find their distribution history.
metadata:
  schema: "pgs/document/v4"
  version: "26.12.5"
  update_summary: "Explain how to find earlier licence terms"
  updated_at: "Tue 15 Dec 2026 at 06:40:43 pm AEDT (+11:00)"
  updated_by: "Adam Jaffrey"
  update_assisted_by_agent: "ChatGPT Codex"
---

# Agent Skills

Wavelength Creative distributes agent skills by Adam Jaffrey. Each skill includes instructions for an AI agent and any supporting files it needs.

## Skill catalogue

The [skills directory](skills/) is ready for the first distribution. No skills are available to install yet.

[Distribution history](CHANGELOG.md) • [Repository instructions](AGENTS.md)

## Licence

The [Wavelength Internal Use Licence](LICENSE.md) permits personal use, internal business use and paid client work. You may share or sell intended outputs such as process maps and generated starter documents without adding a skill credit. This permission does not extend to the underlying skill or its reusable instructions.

Keep Adam Jaffrey's original author credit, Wavelength Creative's copyright notice and the source and licence details in every copy and adaptation. Share the original link instead of redistributing the skill. The link opens the current licence. The terms in effect when you obtained your copy continue to apply. For earlier versions, check the Git history of `LICENSE.md`.

## Maintainer checks

Git restores the [agent instructions](AGENTS.md#protected-skills-directory) on a fresh clone. It does not preserve read-only permissions. On macOS, run this command from the repository root after cloning to protect the directory and its contents against accidental edits.

```sh
chmod -R a-w skills
```

The command removes write access without changing which files are executable. Leave the directory protected between distributions.

Run the following command from the repository root with Python 3, Git and a local copy of the Project Governance System (PGS). Adjust the path if your PGS checkout is elsewhere.

```sh
python3 -B "$HOME/projects/project-governance-system/package/project-governance-system/scripts/validate_project.py" --project-root . --project-kind distribution
```

PGS checks the catalogue structure, documents and skill references. Package comparison requires the separate distributor, which is planned for the first distribution.
