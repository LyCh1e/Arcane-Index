---
type: example
title: "Claude Code Mods — Reference Set (savvy-progress, filetree, blast-radius)"
domain: ai-engineering
status: developing
created: 2026-12-05
updated: 2026-12-05
tags:
  - claude-code
  - mods
  - examples
  - templates
related:
  - "[[claude-code-mods]]"
  - "[[research-claude-code-mods]]"
---

# Claude Code Mods — Reference Set

Three mods are stored in the vault at `mods/` as working references and as templates for the `mod-maker` skill. `mods/.claude-plugin/marketplace.json` makes the folder a local marketplace named `arcane-index-mods`.

| Mod | Author / licence | Size | Pattern it teaches |
|---|---|---|---|
| `blast-radius` | Anthropic sample, Apache-2.0 | one `.mjs`, ~530 lines | **Guard**: hold a `tool.call`, show a Pane with Proceed/Cancel, return `{ deny }` |
| `savvy-progress` | johnnyvizz, MIT | one `.tsx`, ~1,270 lines plus tests | **Monitor + band**: `AbovePrompt` progress bar, Pane, custom MCP tools, `/command`, `userConfig` |
| `filetree` | Kurt Buhler, MIT | ~60 `.ts/.tsx` modules | **Full pane app**: many events, keyboard handling, git polling, scroll and focus, per-surface drawing |

## blast-radius: Holding a Tool Call

- `on('tool.call', { tool: 'Bash' }, ...)` classifies the command; safe commands go straight to `next(e)`.
- For a risky command it measures the effect with `$.process.run`, passing paths as arguments so nothing is interpreted by a shell.
- It opens a pane with `$.ui.open({ id, focus: true })`. If `isPlaced` is false (narrow terminal), it draws the report in `AbovePrompt` instead.
- **Key lesson:** a hook has only 10 seconds of its own time, but awaiting `$` calls is free, so the hold is a loop of `await $.process.run(['sleep', '0.25'])` until a button's `onPress` sets the decision. It also checks `next.signal.aborted` and a 10-minute limit.
- Cancel holds the focus, so pressing Enter refuses rather than runs: a safe default.

## savvy-progress: Band, Pane, Tools and Commands

- `session.start` awaits `next(e)` first, then registers two MCP tools with `$.tool.register` (one with `isDeferred: false` so subagents see it without ToolSearch) and a `/agents-info` command with `$.command.register`.
- `$.clock.every(1000, ...)` ticks clocks only while something runs.
- `tool.call` on `Agent` tracks subagents; calls to its own tool from a subagent are ignored, which stops a worker from resetting the orchestrator's state.
- The `AbovePrompt` hook calls `next(e)` first and nests other mods' bands beneath its own row, and it draws an `Svg` on Desktop but plain `Text` in the terminal.
- Settings come from `userConfig` in `plugin.json`, received as `options` in `register(on, options)`.
- Tests use `claude-code/testing`: `$.session.start(...)`, `$.tool.call(...)`, `$.ui.mount(...)`, `ui.findAll(...)`.

## filetree: A Large Pane Application

- One entry `register.tsx` wires about a dozen events (`session.start`, `config.set`, `command.run`, `tool.call`, `tool.check`, `turn.*`, `prompt.submit`, `ui.message`, `ui.close`, `ui.focus`, `ui.scroll`, `ui.render`) and delegates to small modules (`state.ts`, `store.ts`, `pane.tsx`, `git.ts`).
- Persists the cached tree with `$.state` and declares the shape in `types/index.d.ts`.
- Restyles `AssistantMessage` as well as drawing its own `Pane`, and reacts to `tool.call` on `Read`, `Edit` and `Bash` to make the touched files shimmer.

## Lessons for Designing a New Mod

1. Start from the smallest pattern that fits: a spinner suffix, a band, a pane, or a guard.
2. Always call `next(e)` for events the mod does not own, and filter `ui.render` by `component` and `requestId`.
3. Design a fallback for surfaces that cannot draw (narrow terminal, `claude -p`, VS Code props it ignores).
4. Keep a hook's own work short; wait inside `$` calls.
5. Write tests with `claude-code/testing` and run `claude plugin validate` before installing.
