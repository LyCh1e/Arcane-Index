---
type: source
status: established
title: "Customize Claude Code with Mods — Anthropic Announcement and Coverage"
source_type: article
author: Anthropic; The New Stack; Classmethod
date_published: 2026-10-01
url: "https://claude.com/blog/claude-code-mods"
confidence: high
ingested: 2026-12-05
tags:
  - claude-code
  - mods
  - announcement
key_claims:
  - Mods were announced on 1 October 2026 as small TypeScript functions that change how Claude Code works
  - Mods ship inside plugins and install with /plugin in the CLI and Desktop app
  - Anthropic plans to move more built-in features to mods; /diff and AGENTS.md support are already mods
  - Mods are not sandboxed
related:
  - "[[claude-code-mods]]"
  - "[[research-claude-code-mods]]"
---

# Customize Claude Code with Mods — Announcement and Coverage

**Primary:** Anthropic's blog post "Customize Claude Code with mods" (claude.com, 1 October 2026).
**Secondary:** The New Stack, Classmethod's v2.1.287 release notes and The Decoder (October 2026).

## Summary

Anthropic introduced mods as a way to change Claude Code's behaviour and appearance with a few lines of TypeScript, written by hand or by asking Claude Code. Mods are packaged in plugins, so existing plugin controls apply to teams and enterprises. Anthropic states an intention to move more built-in features into mods so that Claude Code can be reduced to a small core. Classmethod's release notes describe the distinction: settings hooks, skills, status lines and MCP servers run outside Claude Code, while mods run inside it. The New Stack reports that the feature was previously called "function hooks" during early access, which explains the now-ignored `CLAUDE_CODE_ENABLE_FUNCTION_HOOKS` variable.

## Contribution to the Topic

Dates, positioning and the security warning. Secondary coverage is **medium** confidence on its own but agrees with the primary post and the documentation.
