---
type: source
status: established
address: c-000187
created: 2026-12-16
updated: 2026-12-16
title: "Emil Kowalski's Skills Repository"
domain: ai-engineering
source_type: repository / documentation
author: Emil Kowalski
url: https://github.com/emilkowalski/skills
commit: 8660acef2380863cd8a6f40febd208e4f396d0d2
raw: raw/articles/emil-kowalski-skills-repository-2026-12-16.md
confidence: high
tags: [source, claude, skills, animation, design-engineering]
related:
  - "[[emil-kowalski-design-skills]]"
  - "[[ui-animation-principles]]"
  - "[[ui-library-claude-skills]]"
---

# Emil Kowalski's Skills Repository

## Summary

A set of 22 agent skills about interface animation and polish by Emil Kowalski, the author of the Sonner toast library, who cites his work at Vercel and Linear. It is also packaged as a Claude Code plugin named `emil`. It is MIT licensed and was read at commit `8660ace`, dated 13 December 2026.

## Key Points

- **The skills encode one designer's taste as rules**, with exact durations and easing curves.
- **The first question is whether to animate at all.** Actions repeated a hundred times a day, and keyboard actions, should not animate.
- **Skills are split by job:** building, reviewing, auditing, removing, performance and gestures.
- **Audit skills are read-only by default.** `improve-animations` writes plans rather than code.
- **Several skills treat repository content as data, not instructions**, which limits prompt injection.
- **The skills refer to one another's files**, so they work best when installed together.

## What Was Read

The README, both cheatsheets and five skill files in full, with parts of three more. The remaining files were checked by heading, description and a text scan for commands, links and hidden characters.

## Pages Built From This Source

- [[emil-kowalski-design-skills]]: which skill to use
- [[ui-animation-principles]]: the rules themselves
