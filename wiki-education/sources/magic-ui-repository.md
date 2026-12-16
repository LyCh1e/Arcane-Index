---
type: source
status: established
address: c-000185
created: 2026-12-16
updated: 2026-12-16
title: "Magic UI Repository"
domain: web-development
source_type: repository / documentation
author: Magic UI
url: https://github.com/magicuidesign/magicui
commit: 6874efdc42dec5d5d52005743abc69bf0e8c9fe7
raw: raw/articles/magic-ui-repository-2026-12-16.md
confidence: high
tags: [source, magic-ui, shadcn-ui, animation, web-development]
related:
  - "[[magic-ui]]"
  - "[[shadcn-ui]]"
  - "[[ui-library-claude-skills]]"
---

# Magic UI Repository

## Summary

Magic UI is a collection of animated React components for landing pages, built with Tailwind CSS and distributed through the shadcn CLI. It is MIT licensed and was read at commit `6874efd`, dated 15 December 2026.

## Key Points

- **It is a shadcn registry.** Components are copied into the project with `npx shadcn@latest add @magicui/<name>`, so the project owns the code.
- **It targets marketing pages:** marquees, globes, text effects, animated buttons and backgrounds.
- **It ships an official agent skill** with component and recipe references, and an MCP server.
- **The skill advises restraint:** start with one main component and one supporting effect.
- **Reduced-motion support is uneven.** A text search found a reference to it in 12 of the component files in the registry folder, so each added component needs checking.

## What Was Read

The README, the installation and MCP pages, the component index and the whole skill. Component source was searched but not ingested.

## Pages Built From This Source

- [[magic-ui]]: working reference
