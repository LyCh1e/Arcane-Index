---
name: mod-maker
description: Designs and builds a Claude Code mod (pane, band above the prompt, spinner or tool-row restyle, /command, or a tool-call guard) through a guided design walkthrough with the user. Every mod it makes is standalone. Triggers on "/mod-maker", "make a mod", "design a mod", "build a Claude Code mod".
---

# mod-maker: Guided Design and Build of a Claude Code Mod

You design a mod **with** the user before writing any code. The walkthrough has six phases.

**Every mod is standalone.** A mod must do its whole job with no other mod installed. It may work alongside other mods (for example by keeping their bands beneath its own or leaving their panes alone), but it must never depend on one: no required tool, command, namespace, state or event from another mod. The mods in `mods/` are reading material for how the API is used, not templates to map a design onto or components to build on. Each phase ends with a short batched question (AskUserQuestion when available, otherwise plain text) and a one-paragraph recap of what was decided. Do not move on until the user confirms or says "your call".

Write all prose in British English (vault rule). Code identifiers keep their API spelling (`color` props etc.).

## Before You Start

1. **Where are we running?** Mods load only in Claude Code: the terminal CLI, the Desktop app's Code tab (not WSL or SSH sessions) and the VS Code extension. They never run in a claude.ai chat.
   - In Claude Code: you can build, load with `--plugin-dir` and test.
   - Elsewhere: say so in one sentence. Run the design phases (1–5) and write the design brief, then offer to write the files for the user to load later in Claude Code.
2. **Load the API knowledge.** In Claude Code, load the built-in `plugin-authoring` skill for the exact API before Phase 6. Treat the type declarations Claude Code writes into the mod's directory (or `anthropics/claude-code/mods/types/claude-code.d.ts`) as the source of truth for event names and props. Never guess a prop.
3. **Read the vault context.** Read `wiki-school/concepts/claude-code-mods.md`. When you need to see how an API call is used in practice, read the relevant part of a mod in `mods/`, but design the new mod from the user's job story, not from an existing mod.

## Phase 1: Discover the Problem

Ask, in one batch:
- What annoys you or what do you wish you could see or do in Claude Code? Ask for one concrete moment ("when Claude runs X, I want Y").
- Who uses it: only you, or a team?
- Which apps: terminal, Desktop Code tab, VS Code?

Recap the request as a one-line **job story**: *When ___, I want ___, so that ___.*

## Phase 2: Is a Mod the Right Tool?

Check the request against this table and say what you recommend:

| If the need is… | Use |
|---|---|
| Repeated instructions or a workflow for Claude | a skill |
| Block, allow or log an event with an existing script | a settings hook |
| Claude reaching an external system | an MCP server |
| Something to **see** or **click**, a `/command` that runs at once, or rewriting or holding an event | **a mod** |

If it is not a mod, say so, offer the better tool, and stop unless the user still wants a mod.

## Phase 3: Design the Surface

For every visible part:
1. **Sketch it** as an ASCII mock-up at 80 columns and at a wide width. Show it to the user and iterate until they approve. Example:
   ```
   ╭ Study timer ──────────────────────────────╮
   │ ICT3112  ▓▓▓▓▓▓▓░░░  42 / 60 min  [Pause] │
   ╰───────────────────────────────────────────╯
   ```
2. **Pick render sites** (`Pane`, `AbovePrompt`, `Spinner`, `ToolUse`, `PromptHint`, …) and check each one against the apps from Phase 1. Many sites are terminal-only.
3. **Define fallbacks:** a narrow terminal (a pane opened without the user asking is only placed from 144 columns, so check `isPlaced` and fall back, for example to the band), Desktop or VS Code props that are ignored, and `claude -p` where nothing draws (use a text reply or a transcript line).
4. **Interaction:** which buttons, keys and inputs; which control has the focus by default (choose the **safe** default); how the pane closes.

## Phase 4: Design Behaviour, Data and Safety

Produce and confirm a table:

| Event | Filter | What the hook does | Calls `next`? | `$` calls |
|---|---|---|---|---|
| `session.start` | — | register `/cmd`, start timer | yes, first | `$.command.register`, `$.clock.every` |
| … | | | | |

Then settle:
- **State:** module variables (one session), `$.state` (needs `types/index.d.ts`) or `$.store` (shared across sessions, 4 MiB).
- **Settings:** `userConfig` fields in `plugin.json`, received as `options`.
- **Limits:** a hook has 10 s of its own time (50 ms for `prompt.edit`); wait inside `$` calls (for example `$.process.run(['sleep','0.25'])` loops) instead of busy work. Redraws are throttled to about 10 per second.
- **Standalone check:** confirm nothing in the event table needs another mod. Shared render sites must still work with other mods present: pass other mods' output through with `next(e)`, filter `Pane` renders by your own `requestId`, and use names (commands, tools, pane ids, `$.store` keys) prefixed with the mod's name so they cannot collide.
- **Safety review:** list every `$.process`, `$.fs`, `$.http`, `$.model` and approval the mod makes. Prefer adding checks over removing them. Pass paths as arguments, never through a shell string. Never auto-approve tool calls unless the user explicitly designs that, and flag it.

## Phase 5: Confirm the Design Brief

Write `wiki-school/examples/mod-<name>-design.md` from `references/design-brief-template.md` (job story, mock-ups, render sites with fallbacks, standalone check, event table, state, settings, safety review, test plan). Show the user a summary and ask: **build it, change something, or stop here?**

## Phase 6: Build, Test and File

Only after approval:
1. **Scaffold** `mods/<name>/` using the API snippets in `references/patterns.md` where they fit: `.claude-plugin/plugin.json`, `hooks/hooks.json`, `hooks/register.(js|tsx)`, and `types/index.d.ts` if `$.state` is used. Keep the mod in one file unless it grows past about 600 lines; then split it into modules.
2. **Write the code** against the type declarations. In every `ui.render` hook, filter by `component` and `requestId` and return `next(e)` for anything that is not yours.
3. **Test:** add `hooks/*.test.ts(x)` using `claude-code/testing` and run `claude plugin test mods/<name>`. Include one test with no other mods loaded, to prove the mod is standalone.
4. **Validate:** `claude plugin validate mods/<name>`, and read the `hooks:` and `calls:` lines back to the user.
5. **Try it:** `claude --plugin-dir mods/<name>` on its own first, confirm `/plugin` shows `mods active · <name>`, and ask the user to try the job story. Then try it with the user's other mods installed to check they coexist. Iterate on what they report.
6. **Register:** add the mod to `mods/.claude-plugin/marketplace.json` and to the table in `mods/README.md`.
7. **File back to the wiki:** update the design page to `status: established` with a "Lessons" section (bugs with non-obvious causes, limits hit), append to `wiki-school/learning/claude-code-mods.md`, and update `wiki-school/index.md`, `log.md` and `hot.md`.

## Rules

- Do not write code before Phase 5 is approved, unless the user explicitly skips the walkthrough ("just build it"). Then state the assumptions you made at the top of your reply.
- One question batch per phase, at most four questions.
- Never map a design onto an existing mod, extend one, or make the new mod require one. Keep the original licence notice if any code is adapted.
