---
type: concept
title: Claude Code Mods
domain: ai-engineering
complexity: medium
status: developing
created: 2026-12-05
updated: 2026-12-05
sources:
  - claude-code-mods-docs
  - claude-code-mods-announcement
tags:
  - claude-code
  - mods
  - plugins
  - hooks
  - typescript
  - ai-engineering
related:
  - "[[research-claude-code-mods]]"
  - "[[claude-code-mods-reference-set]]"
  - "[[agent-harness]]"
  - "[[mcp-model-context-protocol]]"
---

# Claude Code Mods

A **mod** is a Claude Code plugin whose JavaScript or TypeScript event handlers run *inside* Claude Code's own process. Claude Code calls a handler (a "hook") when an event happens, such as a tool call, a submitted prompt or part of the interface being drawn, and the handler can observe the event, rewrite it or answer it itself. (Source: [[claude-code-mods-docs]]) Confidence: **high**.

Mods were announced on 1 October 2026 and ship with Claude Code v2.1.287, where they are on by default. (Source: [[claude-code-mods-announcement]]) Confidence: **high**.

## Where Mods Fit

| | Mod | Settings hook | Skill | MCP server |
|---|---|---|---|---|
| Runs | In Claude Code's process | As a shell command, HTTP call or prompt | As text Claude reads | As an external process |
| Can draw UI | Yes | No | No | No |
| Written in | JS / TS | Any script + `settings.json` | Markdown | Any language |
| Choose it for | Panes, bands, custom `/commands`, rewriting events | Blocking or logging with an existing script | Repeated instructions | Reaching an external system |

A plugin can hold all four, so a mod can ship beside a skill and an MCP server. (Source: [[claude-code-mods-docs]])

## Anatomy

```text
my-mod/
├── .claude-plugin/plugin.json   # manifest; may declare userConfig options
└── hooks/
    ├── hooks.json               # { "modules": ["./register.js"] }
    └── register.js              # export function register(on, options) { ... }
```

Optional: `types/index.d.ts` (needed for `$.state` or a namespace the mod adds) and `*.test.ts` files run by `claude plugin test`.

## The Hook Model

Every hook has the signature `($, e, next)`:

- **`e`** is the event (for example the tool input of a `tool.call`).
- **`next(e)`** passes the event on, as in middleware; passing a changed `e` *rewrites* it.
- Returning a value without calling `next` *answers* the event, for example `{ deny: reason }` to refuse a tool call.
- **`$`** is the mods API: `$.ui`, `$.command`, `$.tool`, `$.session`, `$.process`, `$.fs`, `$.http`, `$.model`, `$.clock`, `$.store`, `$.state`, `$.env`. A hook can only reach the outside world through `$`, which is why `claude plugin validate` can list what a mod does before it is installed.

Module-level variables are shared by all of a mod's hooks, so one hook can record and another can draw.

## Main Events

| Event | Use |
|---|---|
| `session.start` / `session.end` | Register commands and tools, start timers, clean up |
| `command.run` | Run a `/command` immediately, with no Claude turn |
| `tool.call` / `tool.check` | Watch, rewrite, hold or refuse a tool call |
| `prompt.submit` / `prompt.edit` | Rewrite what the user sends |
| `turn.start` / `turn.complete` | Follow a turn |
| `agent.spawn` | Choose the model of a subagent or refuse a resumed run |
| `ui.render` | Draw at a render site |
| `ui.close` / `ui.focus` / `ui.scroll` / `ui.key` | React to the user's use of a pane |

## Render Sites

Mods draw at **render sites**. The two a mod owns are `Pane` (beside the transcript, or inline above the prompt) and `AbovePrompt` (a band above the prompt). Mods can also restyle sites Claude Code already draws, such as `Spinner`, `ToolUse`, `AssistantMessage`, `AskUserQuestion` and `PromptHint`. A `ui.render` hook returns a tree of elements (`Box`, `Text`, `Button`, `Input`, `Select`, `Code`, `Svg`, `Raster`, `Image`, `Link`) obtained from `$.ui.resolve(e)`; state changes followed by `$.ui.invalidate('ui.render')` cause a redraw. (Source: [[claude-code-mods-docs]])

## Limits Worth Designing Around

- A hook has **10 seconds** of its own time per event (50 ms for `prompt.edit`); time spent awaiting a `$` call does not count. This is how a mod can hold a tool call while a person decides.
- Redraws are throttled to about 10 per second (30 for visible terminal panes).
- `$.process.run` defaults to a 30-second timeout (10 minutes maximum); `$.fs` reads and writes are capped at 4 MiB per file; `$.store` holds 4 MiB of JSON.
- A pane opened without the user asking is only placed from 144 terminal columns, so narrow terminals need a fallback such as the `AbovePrompt` band.

(Source: [[claude-code-mods-docs]]) Confidence: **high** as of the docs fetched on 2026-12-05.

## Where Mods Run

Mods run in `claude` in a terminal, in the Code tab of the Desktop app (not in WSL or SSH sessions) and in the VS Code extension (drawing from extension v2.1.299). In `claude -p` and the Agent SDK the hooks run but nothing is drawn. They do **not** run in a claude.ai chat. (Source: [[claude-code-mods-docs]])

## Security

Mods are not sandboxed. They run with the user's permissions: they can read and write files, start processes, make network requests, read environment secrets, see every prompt and tool call, approve tool calls and spend model usage. Install mods only from trusted sources, and run `claude plugin validate ./some-mod` to read their `hooks:` and `calls:` lines first. (Source: [[claude-code-mods-docs]], [[claude-code-mods-announcement]]) Confidence: **high**.
