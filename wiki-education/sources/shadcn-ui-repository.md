---
type: source
status: established
address: c-000178
created: 2026-12-16
updated: 2026-12-16
title: "shadcn/ui Repository"
domain: web-development
source_type: repository / documentation
author: shadcn
url: https://github.com/shadcn-ui/ui
commit: e6e247e855b0a72d056db5645541a39399ddf6da
raw: raw/articles/shadcn-ui-repository-2026-12-16.md
confidence: high
tags: [source, shadcn-ui, react, tailwind, design-system, web-development]
related:
  - "[[shadcn-ui]]"
  - "[[component-library-distribution-models]]"
  - "[[ui-library-claude-skills]]"
---

# shadcn/ui Repository

## Summary

shadcn/ui is a React component collection and a code distribution system. A command-line tool copies component source into the project, so the project owns and edits that code. The repository (MIT licence, `shadcn` CLI 4.24.1) also ships two agent skills and an MCP server. It was read at commit `e6e247e`, dated 15 December 2026.

## Key Points

- **Five stated principles:** open code, composition, distribution, good default styles and readiness for AI tools.
- **Base UI is the default primitive library since 2 July 2026.** Radix remains supported and existing projects are not asked to migrate. `npx shadcn init -b radix` selects Radix.
- **Four bases exist:** `base`, `radix`, `aria` (React Aria) and `ui-sdk` (beta). The base changes component APIs.
- **Theming uses semantic CSS variables** in OKLCH, mapped to Tailwind utilities such as `bg-primary`.
- **Registries distribute more than components.** Hooks, tokens, pages, configuration and documentation can all be registry items. A public GitHub repository with a root `registry.json` works as a registry.
- **The skill encodes usage rules** such as using `FieldGroup` and `Field` for forms, `gap-*` rather than `space-y-*`, and a title in every dialog.

## What Was Read

The README, introduction, skills and MCP pages, the Base UI changelog entry, and the main skill files. The component source and the rest of the documentation site were not ingested.

## Pages Built From This Source

- [[shadcn-ui]]: working reference
- [[component-library-distribution-models]]: comparison with [[radix-themes]]
- [[ui-library-claude-skills]]: the agent skills and MCP server
