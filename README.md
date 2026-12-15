---
name: agent-skills
description: Browse agent skills by Adam Jaffrey and find their distribution history.
metadata:
  schema: "pgs/document/v4"
  version: "26.12.6"
  update_summary: "Refresh the skill catalogue"
  updated_at: "Tue 15 Dec 2026 at 07:34:39 pm AEDT (+11:00)"
  updated_by: "Adam Jaffrey"
  update_assisted_by_agent: "ChatGPT Codex"
---

# Agent Skills

Wavelength Creative distributes agent skills by Adam Jaffrey. Each skill includes instructions for an AI agent and any supporting files it needs.

## Skill catalogue

<!-- skills:start -->

- [business-dna-extractor](skills/business-dna-extractor/) v26.12.6 — Research a business website and one user-selected folder of business documents, then draft, clarify, approve, write, and verify the canonical `projects/dna/BUSINESS.md` file. Use when a user wants to create, populate, rebuild, or improve their Business DNA or `BUSINESS.md` context file quickly from source material while preserving its simple frontmatter and five-section structure.
- [create-dna-folder](skills/create-dna-folder/) v26.12.11 — Create and verify a `dna` subfolder inside an existing standard `projects` folder, containing starter `USER.md` and `BUSINESS.md` context documents with the `pgs/document/v4` metadata schema, then ask whether to configure Codex, Claude, or both to load those documents when relevant. Use when a user is setting up Business DNA, personal and business context files, or the DNA workspace that follows creation of their standard projects directory.
- [create-projects-folder](skills/create-projects-folder/) v26.12.11 — Create and verify a safe parent folder for code repositories on macOS or Windows. Use when a user is setting up a computer for development, wants a `projects` directory, needs a repository workspace folder, or asks Codex to prepare the standard location in which future repositories will be stored.
- [process-map-generator](skills/process-map-generator/) v26.12.19 — Capture or revise a workshop process map from sticky note photos, dictation or text. Use when turning an existing map into a numbered vertical emoji diagram and a verified Markdown file.
- [system-blueprint-creator](skills/system-blueprint-creator/) v26.12.8 — Conduct a ten-question interview beginning with a project name and including a conditional process-replacement follow-up, create and review SYSTEM-BLUEPRINT.md for one to three selected AI workflow steps, and explain how the participant can start a separate build session. Use to define a bounded first AI build from a future-state workflow.
- [system-brick-builder](skills/system-brick-builder/) v26.12.5 — Interview a participant about inputs, outputs, rules and success criteria, then help them build and test one working component of a business AI system. Use when starting a small build from an idea.
- [system-build-assistant](skills/system-build-assistant/) v26.12.6 — Implement a reviewed SYSTEM-BLUEPRINT.md in the current build session. Inspect and research the actual build, recommend a practical approach, and deliver the selected scope through Make it work, Make it better, and optional Make it automatic. Use when a participant uploads their reviewed Blueprint and asks to build it; not for editing this skill or conducting the Blueprint interview.

Install one skill by replacing SKILL_NAME with a name above.

~~~sh
npx skills add adamjaffrey/agent-skills --skill SKILL_NAME
~~~

<!-- skills:end -->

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

PGS checks the catalogue structure, documents and skill references. The distributor verifies each copy against its approved source package.
