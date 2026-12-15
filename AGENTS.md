---
name: agent-skills-instructions
description: Protect distributed packages and guide maintenance of the catalogue.
metadata:
  schema: "pgs/document/v4"
  version: "26.12.5"
  update_summary: "Use the home directory variable for the PGS source path"
  updated_at: "Tue 15 Dec 2026 at 07:19:33 pm AEDT (+11:00)"
  updated_by: "Adam Jaffrey"
  update_assisted_by_agent: "ChatGPT Codex"
---

# Repository Instructions

Before making governed changes, read the Project Governance System (PGS) source package at `$HOME/projects/project-governance-system/package/project-governance-system/SKILL.md` in full and follow its applicable references.

As part of each authorised change, keep affected repo instructions, repo notes and other project documents current. Follow the PGS source package's rules for maintaining project documents and recording accepted decisions.

## Protected skills directory

Treat `skills/` and every descendant as read-only. Never create, edit, move or delete files there by hand. Never change permissions to work around this restriction.

Only the Python distributor in the separate `agent-skills-distributor` project may write to this directory. If it is unavailable, stop the distribution and report the missing dependency. Correct skill defects in the original source project. If a distributed copy has unexpected edits, preserve them and report the affected paths before replacing anything.

## Licence maintenance

Keep the version in the [licence](LICENSE.md) heading identical to its PGS document version, with a leading `v` in the heading. Before distribution, check each source package for the original author Adam Jaffrey, copyright holder Wavelength Creative, original source URL, `license` set to `Wavelength Internal Use Licence` and a `license_url` of `https://github.com/adamjaffrey/agent-skills/blob/main/LICENSE.md`. Verify the link is accessible before public distribution. Keep the licence version in `LICENSE.md` only.

## Distribution workflow

1. Use the distributor to copy each approved package directly to `skills/<name>/`. Keep the original files, version, attribution and licence information intact. Remove `skills/.gitkeep` through the distributor on the first distribution.
2. Verify the copies against the approved sources and restore read-only permissions, including after failures. Keep private development files and source history outside this repository.
3. Link each distributed skill from the [catalogue](README.md) and record the changes and inherited skill versions in the [distribution history](CHANGELOG.md).
4. Run the [maintainer checks](README.md#maintainer-checks) and review the complete staged diff before committing locally.

A distribution ends with a local commit. Never push, tag, release, publish, deploy or change repository visibility without explicit authorisation. Never add an AI co-author trailer.
