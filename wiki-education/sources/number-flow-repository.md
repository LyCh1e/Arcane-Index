---
type: source
status: established
address: c-000186
created: 2026-12-16
updated: 2026-12-16
title: "NumberFlow Repository"
domain: web-development
source_type: repository / documentation
author: Maxwell Barvian
url: https://github.com/barvian/number-flow
commit: c5906cf35c86583e756a6b91e043291c10b416e0
raw: raw/articles/number-flow-repository-2026-12-16.md
confidence: high
tags: [source, number-flow, animation, web-development]
related:
  - "[[number-flow]]"
  - "[[ui-animation-principles]]"
  - "[[ui-library-claude-skills]]"
---

# NumberFlow Repository

## Summary

NumberFlow is a small component that formats a number and animates its digits when the value changes. It supports React, Vue, Svelte and plain JavaScript. It is MIT licensed and was read at commit `c5906cf`, dated 20 September 2026, when the version was 0.6.2.

## Key Points

- **Formatting comes from the browser's `Intl.NumberFormat`**, so currencies, percentages and compact notation need no extra library.
- **It is built on a custom element**, styled from outside through `::part()`.
- **It respects the reduced-motion setting by default.**
- **`NumberFlowGroup` synchronises numbers** whose widths affect one another.
- **Documented limits:** scientific and engineering notation, non-Latin digits and right-to-left locales are unsupported.
- **It ships no agent skill.**

## What Was Read

The README, the main documentation page, the React component source and its changelog.

## Pages Built From This Source

- [[number-flow]]: working reference
