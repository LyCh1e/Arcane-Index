---
type: source
status: established
title: "Claude Code Documentation — Mods (Overview and Reference)"
source_type: documentation
author: Anthropic
date_published: 2026-10-01
url: "https://code.claude.com/docs/en/plugins/mods/overview"
confidence: high
ingested: 2026-12-05
tags:
  - claude-code
  - mods
  - documentation
key_claims:
  - A mod is a plugin made of JS/TS event handlers that run inside Claude Code
  - Hooks can observe, rewrite or answer an event; all outside effects go through the $ mods API
  - Mods draw at render sites such as Pane and AbovePrompt
  - A hook has 10 seconds of its own time per event; awaiting $ calls does not count
  - Mods are not sandboxed and run with the user's permissions
related:
  - "[[claude-code-mods]]"
  - "[[research-claude-code-mods]]"
---

# Claude Code Documentation — Mods

**Pages read:** the mods overview (`/plugins/mods/overview`) and the mods reference (`/plugins/mods/reference`), fetched 2026-12-05. Other pages in the section cover creating, drawing, events, the API, testing, troubleshooting and administration.

## Summary

The overview defines a mod as a plugin whose handlers run inside Claude Code, compares mods with settings hooks, skills and MCP servers, lists where mods run, explains trust and the `claude plugin validate` check, and lists built-in mods (`cc-plugin-diff`, `cc-plugin-agents-md`, `cc-plugin-plugin-authoring`, `cc-plugin-sec-default`, `cc-plugin-telemetry`, `cc-plugin-easel`, `cc-plugin-you-should-know`).

The reference gives the file layout, the full list of render sites with the apps that draw each one, element notes (border styles, props ignored by VS Code) and a table of time and size limits. It points to the TypeScript declarations at `anthropics/claude-code/mods/types/claude-code.d.ts` as the complete reference, and notes that Claude Code writes a version-matched copy into each mod's directory when it loads.

## Contribution to the Topic

This is the primary, authoritative source for every API detail in [[claude-code-mods]]. Version-gated details (for example `BesidePrompt` from v2.1.331) change quickly, so they should be re-checked against the local type declarations.
