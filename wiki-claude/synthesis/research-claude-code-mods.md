---
type: synthesis
title: "Research: Claude Code Mods"
created: 2026-12-05
updated: 2026-12-05
tags:
  - research
  - claude-code
  - mods
status: developing
related:
  - "[[claude-code-mods]]"
  - "[[claude-code-mods-reference-set]]"
  - "[[claude-code-mods-docs]]"
  - "[[claude-code-mods-announcement]]"
sources:
  - "[[claude-code-mods-docs]]"
  - "[[claude-code-mods-announcement]]"
---

# Research: Claude Code Mods

## Overview

Claude Code mods are plugins whose JavaScript or TypeScript event handlers run inside Claude Code itself, so they can draw interface elements, rewrite or hold events, and add commands that run without a Claude turn. They were released on 1 October 2026 in v2.1.287 and are on by default. Three community and sample mods were collected in the vault as templates for a `mod-maker` skill.

## Key Findings

- A mod is three files: `plugin.json`, `hooks/hooks.json` pointing to one module, and that module exporting `register(on, options)`. (Source: [[claude-code-mods-docs]]) — **high**
- Each hook receives `($, e, next)` and can observe (`return next(e)`), rewrite (`next({...e})`) or answer (`return { deny }`). (Source: [[claude-code-mods-docs]]) — **high**
- All outside effects go through the `$` API, which lets `claude plugin validate` list a mod's events and calls before installation. (Source: [[claude-code-mods-docs]]) — **high**
- Mods draw at render sites; `Pane` and `AbovePrompt` are drawn in the terminal, Desktop and VS Code, while several others are terminal-only. (Source: [[claude-code-mods-docs]]) — **high**
- A hook has 10 seconds of its own time per event, but awaiting `$` calls does not count; [[claude-code-mods-reference-set|blast-radius]] uses this to hold a tool call for a person. (Source: [[claude-code-mods-docs]], [[claude-code-mods-reference-set]]) — **high**
- Mods are unsandboxed and run with the user's permissions, including reading secrets and approving tool calls. (Source: [[claude-code-mods-announcement]]) — **high**
- Anthropic already implements `/diff` and `AGENTS.md` support as built-in mods and plans to move more features to mods. (Source: [[claude-code-mods-announcement]]) — **high**
- Mods do not run in claude.ai chats; they run in the terminal CLI, the Desktop Code tab (not WSL or SSH) and the VS Code extension, and run without drawing in `claude -p`. (Source: [[claude-code-mods-docs]]) — **high**

## Key Entities

- **Anthropic**: publisher of Claude Code, the mods documentation and the `claude-code-playground` sample mods.
- **johnnyvizz**: author of `savvy-progress` in `claude-kit`.
- **Kurt Buhler (data-goblin)**: author of `claude-code-filetree`.

## Key Concepts

- [[claude-code-mods]]: plugins with in-process event handlers that can draw and rewrite.
- [[agent-harness]]: mods are a way of changing the harness around the model without changing the model.

## Contradictions

- The New Stack and Neoteo describe mods as working in the CLI and Desktop app only; the current overview also lists the VS Code extension. The documentation is newer and primary, so it is preferred.

## Open Questions

- How does the built-in `sec-default` guard interact with personally installed mods on a Team or Enterprise login?
- Which events and render sites are still version-gated in the user's installed Claude Code build? Check the local `types` copy.

> [!gap] The `events`, `api`, `interface`, `test` and `admin` documentation pages were found but not read in full in this session.

## Sources

- [[claude-code-mods-docs]]: Anthropic, 2026 (fetched 2026-12-05)
- [[claude-code-mods-announcement]]: Anthropic blog and press coverage, October 2026
