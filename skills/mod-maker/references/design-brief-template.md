---
type: example
title: "Mod Design: <name>"
domain: ai-engineering
status: developing
created: YYYY-MM-DD
updated: YYYY-MM-DD
tags:
  - claude-code
  - mods
  - design
related:
  - "[[claude-code-mods]]"
---

# Mod Design: <name>

## Job Story

When ___, I want ___, so that ___.

**Users:** ___  **Apps:** terminal / Desktop Code tab / VS Code

## Why a Mod

(Why a skill, settings hook or MCP server would not do this.)

## Standalone Check

- Works with no other mod installed: yes / no (must be yes)
- Shares render sites with other mods: ___ (how it passes their output through)
- Name prefix for commands, tools, pane ids and store keys: ___

## Mock-ups

80 columns:

```
```

Wide (140+ columns):

```
```

## Render Sites and Fallbacks

| Site | Apps | Fallback |
|---|---|---|
| | | |

Default focus: ___  How it closes: ___

## Events

| Event | Filter | What the hook does | Calls `next`? | `$` calls |
|---|---|---|---|---|
| | | | | |

## State and Settings

- State: module variables / `$.state` / `$.store`
- `userConfig`: ___
- Commands and tools: ___

## Safety Review

| `$` call | Why | Risk and mitigation |
|---|---|---|
| | | |

## Test Plan

- [ ] Unit tests with `claude-code/testing`
- [ ] `claude plugin validate` reviewed with the user
- [ ] Tried live in: ___

## Lessons

(Filled in after the build.)
