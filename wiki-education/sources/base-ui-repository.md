---
type: source
status: established
address: c-000184
created: 2026-12-16
updated: 2026-12-16
title: "Base UI Repository"
domain: web-development
source_type: repository / documentation
author: MUI (Base UI team)
url: https://github.com/mui/base-ui
commit: f4b2a21c6fd872ac9577b124934d8bd27ea7894c
raw: raw/articles/base-ui-repository-2026-12-16.md
confidence: high
tags: [source, base-ui, react, accessibility, web-development]
related:
  - "[[base-ui]]"
  - "[[component-library-distribution-models]]"
  - "[[ui-library-claude-skills]]"
---

# Base UI Repository

## Summary

Base UI (`@base-ui/react`) is an unstyled, accessible React component library by people who worked on Radix, Floating UI and Material UI. It is MIT licensed. The repository was read at commit `f4b2a21`, dated 16 December 2026; npm's latest release was 1.9.0, published on 9 October 2026.

## Key Points

- **It supplies behaviour, not appearance.** Components bundle no CSS and work with any styling method.
- **Popups share one structure:** `Root`, `Trigger`, `Portal`, `Positioner` and `Popup`.
- **`render` replaces the default element**, where Radix uses `asChild`.
- **CSS transitions are recommended over keyframe animations**, because a transition can be reversed midway.
- **Change handlers receive event details**, including the reason for the change and a `cancel()` method.
- **The npm package contains its own documentation** in `docs/`, so an assistant can read the version that is installed.
- **The repository runs ahead of npm.** Password Field is documented there as a preview but is absent from 1.9.0.
- **Its two agent skills are for maintainers:** one reviews pull requests and the other prepares releases. Neither teaches the use of the library.

## What Was Read

The README, `AGENTS.md`, the latest changelog entry, the overview pages and the styling, composition, animation, customisation and forms guides. Individual component pages were not ingested.

## Pages Built From This Source

- [[base-ui]]: working reference
- [[component-library-distribution-models]]: headless primitives compared with other models
