---
name: system-brick-builder
description: Interview a participant about inputs, outputs, rules and success criteria, then help them build and test one working component of a business AI system. Use when starting a small build from an idea.
metadata:
  schema: "pgs/document/v4"
  version: "26.12.6"
  update_summary: "Suggest anonymised data for the first test"
  updated_at: "Tue 15 Dec 2026 at 07:19:33 pm AEDT (+11:00)"
  updated_by: "Adam Jaffrey"
  update_assisted_by_agent: "ChatGPT Codex"
  author: "Adam Jaffrey"
  copyright: "© 2026 Wavelength Creative"
  source: "https://github.com/adamjaffrey/agent-skills/tree/main/skills/system-brick-builder"
  license: "Wavelength Internal Use Licence"
  license_url: "https://github.com/adamjaffrey/agent-skills/blob/main/LICENSE.md"
---

# System Brick Builder

Help the participant build the first working component of an AI system for their business.

## Questions

Ask the participant these five questions, one at a time:

1. What do you want to build?
2. What information will the system receive (inputs)?
3. What should it produce (result/output)?
4. What important rules should it follow?
5. How will you know when it’s done?

## First Build

Once you have enough information:

- Recommend the simplest suitable implementation approach (such as a skill, script, web app or another solution).
- Briefly explain your recommendation, along with a short explanation for why this is the best implementation.
- Ask the user for approval to begin building the smallest useful working version immediately.
- Use manual inputs and outputs initially wherever practical.
- Help the participant test a realistic example, inspect the result and improve it. You could suggest using anonymised data for the first test.

## Scope

Keep the first build tightly scoped. Defer additional features, integrations and scheduling until the core functionality works.

Ask further questions only when the answers are essential to making progress.
