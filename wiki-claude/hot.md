---
type: meta
status: established
title: "Claude Hot Cache"
updated: 2026-12-05
tags: [meta, hot-cache, claude]
---

# Recent Context (Claude)

## Last Updated

2026-12-05 (reorganise). **The Claude wiki was created.** Fourteen pages moved here from `wiki-education/`: the Claude Code mods set ([[research-claude-code-mods]], [[claude-code-mods]], [[claude-code-mods-reference-set]], [[claude-code-mods-docs]], [[claude-code-mods-announcement]]), the MCP set ([[research-mcp-servers]], [[mcp-model-context-protocol]], [[mcp-security]], [[mcp-spec-2025-11-25]], [[mcp-first-year-2025]], [[anthropic-mcp-launch-2024]], [[agentic-ai-foundation-aaif]]) and Anthropic's agent guides ([[anthropic-building-effective-agents]], [[anthropic-effective-context-engineering]]).

**Claude Code mods:** a mod is a plugin with `hooks/hooks.json` pointing to a module that exports `register(on, options)`. Each hook gets `($, e, next)` and observes (`next(e)`), rewrites (`next({...e})`) or answers (`{ deny }`), and draws in `ui.render` at render sites such as `Pane` and `AbovePrompt`. A hook has 10 s of its own time, but awaiting `$` calls is free. Mods are unsandboxed, need Claude Code v2.1.287+, and run in the CLI, the Desktop Code tab and VS Code, not in claude.ai chats. The reference mods are in `mods/` (local marketplace `arcane-index-mods`), and `skills/mod-maker/` runs a six-phase design walkthrough for new standalone mods.

**MCP:** an open standard (launched 25 November 2024) for connecting AI tools to data sources and services; see [[mcp-model-context-protocol]] and [[mcp-security]].
