---
type: source
status: established
address: c-000179
created: 2026-12-16
updated: 2026-12-16
title: "Radix Themes Repository"
domain: web-development
source_type: repository / documentation
author: WorkOS (Radix)
url: https://github.com/radix-ui/themes
commit: 1faff10ac26ae17f09944d418c6949b93fc6b566
raw: raw/articles/radix-themes-repository-2026-12-16.md
confidence: high
tags: [source, radix-themes, react, design-system, web-development]
related:
  - "[[radix-themes]]"
  - "[[component-library-distribution-models]]"
  - "[[ui-library-claude-skills]]"
---

# Radix Themes Repository

## Summary

Radix Themes (`@radix-ui/themes`) is a pre-styled React component library built on Radix Primitives and installed as an npm package. It is MIT licensed, with copyright held by WorkOS. The repository was read at commit `1faff10`, dated 11 April 2026; npm's latest release was 3.3.0, published on 31 January 2026.

## Key Points

- **One provider sets the look.** `Theme` controls appearance, accent colour, grey colour, panel background, radius and scaling.
- **Components are fairly closed.** They are styled through props and tokens. The documentation treats heavy overriding as a sign to use tokens, build a custom component or choose another library.
- **Each component has three co-located files:** implementation, prop definitions and CSS.
- **Props can be responsive objects**, for example `size={{ initial: "1", md: "3" }}`.
- **The repository ships no Claude skill or plugin.** Its `AGENTS.md` and `CLAUDE.md` are identical guides for contributors, not for people who use the library.
- **The changelog runs ahead of npm.** Version 3.4.0 is listed but unpublished, so `ghost-offset` fails type checking on 3.3.0.

## What Was Read

The README, `AGENTS.md`, the changelog, the `Theme` and shared prop definitions and the export list, plus two documentation pages: [Getting started](https://www.radix-ui.com/themes/docs/overview/getting-started) and [Styling](https://www.radix-ui.com/themes/docs/overview/styling).

## Pages Built From This Source

- [[radix-themes]]: working reference
- [[component-library-distribution-models]]: comparison with [[shadcn-ui]]
- [[ui-library-claude-skills]]: the skill written for this vault
