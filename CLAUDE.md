# claude-obsidian — Claude + Obsidian Wiki Vault

This folder is both a Claude Code plugin and an Obsidian vault.

**Plugin name:** `claude-obsidian`
**Skills:** `/wiki`, `/wiki-ingest`, `/wiki-query`, `/wiki-lint`
**Vault path:** This directory (open in Obsidian directly)

## What This Vault Is For

This vault demonstrates the LLM Wiki pattern — a persistent, compounding knowledge base for Claude + Obsidian. Drop any source, ask any question, and the wiki grows richer with every session.

## Vault Structure

```
raw/                source documents — immutable, Claude reads but never modifies
wiki-education/        Claude-generated knowledge base — coursework, software, security, blockchain, ML
wiki-finance/       Claude-generated knowledge base — trading, markets, indicators, personal finance
wiki-claude/        Claude-generated knowledge base — Claude, Claude Code, mods, plugins, skills, MCP, Anthropic guides
wiki-job-interview/ Claude-generated knowledge base — technical assessments, aptitude tests, interview preparation
mods/               Claude Code mods (local marketplace `arcane-index-mods`)
  concepts/         deep concept and theory pages
  sources/          source index pages (one per ingested file)
  examples/         real-world examples and ingested lab sessions
  learning/         study notes, flashcard-style summaries
  goals/            personal and academic targets
  areas/            topic domain overviews
  synthesis/        cross-concept synthesis pages
  gaps/             open questions and knowledge gaps
  resources/        external references
  entities/         people, organisations, tools
  arguments/        tracked positions and beliefs with critique history
_templates/         Obsidian Templater templates
_attachments/       images and PDFs referenced by wiki pages
```

## Four Wikis: Routing Rule

The vault holds four separate wikis with an identical folder layout (`concepts/`, `sources/`, `examples/`, `learning/`, `synthesis/`, `areas/`, `resources/`, `entities/`, `gaps/`, `arguments/`, plus `index.md`, `hot.md`, `log.md`). They cross-link through their `index.md` files.

- **Finance, trading, markets, instruments, indicators, investing** → `wiki-finance/`
- **Claude, Claude Code, mods, plugins, skills, settings hooks, MCP, Anthropic's products and guides** → `wiki-claude/`
- **Job applications, interview preparation, online assessments, aptitude tests, practice question sets** → `wiki-job-interview/`
- **Everything else (coursework, software, security, general AI and LLM concepts, blockchain as technology)** → `wiki-education/`
- **Overlaps:** coursework comes first. A module lecture, lab or assignment that uses Claude stays in `wiki-education/` and links to the relevant `wiki-claude/` pages.

Each wiki keeps its own `index.md`, `hot.md` and `log.md`. Read the matching wiki's `hot.md` first. In the Layer 1 snippet and the skills below, read `wiki/` as the wiki that matches the topic.

## How to Use

Drop a source file into `raw/`, then tell Claude: "ingest [filename]".

Ask any question. Claude reads the index first, then drills into relevant pages.

Run `/wiki` to scaffold a new vault or check setup status.

Run "lint the wiki" every 10-15 ingests to catch orphans and gaps.

## Cross-Project Access

There are three layers to connecting any VSCode/Claude Code project to this vault. Use whichever layers suit the project.

### Layer 1 — CLAUDE.md snippet (required, ~1 min setup)

Drop this block into any project's `CLAUDE.md`. It tells Claude where the vault lives, when to read it, and when to write back.

```markdown
## Wiki Knowledge Base

Vault: C:\Arcane-Index

Always read from the wiki and project to get context first to reduce token usage, after reading from the wiki, try to solve or help the user with the information found. If the information is not substantial enough then you may find a solution.

If the wiki is not accessible, prompt the user to run
`cd C:\Arcane-Index && python -m http.server 8000` 
in the command prompt so that you can access it via a local host server.

### Reading from the wiki
When you need context not in this project:
1. Read `wiki-education/hot.md` (coursework and software), `wiki-finance/hot.md` (finance), `wiki-claude/hot.md` (Claude, Claude Code, MCP) or `wiki-job-interview/hot.md` (interviews and assessments) first — recent context, ~500 words
2. If not enough, read that wiki's `index.md` for the full catalogue
3. Drill into `<wiki>/concepts/<page>.md` for specifics
4. With the information found try to solve what the user is asking for
5. If the information is not substantial enough, then source from outside
Do NOT read the wiki for general coding questions already answered here.

### Writing back to the wiki
At the end of any session where something genuinely new was learned or built, write it back:
- **New concept or pattern** → create or update `wiki/concepts/<topic>.md`
- **Real-world example or working code** → create `wiki/examples/<project>-<topic>.md`
- **Bug, mistake, or lesson learnt** → append to `wiki/learning/<topic>.md`
- **Useful library or tool discovered** → create or update `wiki/resources/<tool>.md`
- Always update `wiki/index.md` tables and append to `wiki/log.md`
- Update `wiki/hot.md` to reflect the session's main output (~300 words)

### What counts as "something new"
- A design pattern or architectural decision that took effort to reach
- A library, API, or tool not already in the wiki
- A bug whose root cause was non-obvious
- A working solution to a problem that is likely to recur
- A gap in your understanding that was resolved
```

### Layer 2 — Claude Code stop hook (automated, ~5 min setup)

This fires automatically at the end of every Claude Code session in the project, prompting Claude to write back anything worth keeping — without you having to remember to ask.

Add to the **project's** `.claude/settings.json` (create the file if it does not exist):

```json
{
  "hooks": {
    "Stop": [
      {
        "matcher": "",
        "hooks": [
          {
            "type": "command",
            "command": "echo 'Session ended. Review conversation for anything worth ingesting into C:\\Arcane-Index wiki.'"
          }
        ]
      }
    ]
  }
}
```

For a fully automated ingest, replace the `echo` with a call to Claude Code in non-interactive mode:

```json
"command": "claude --print \"Read C:\\Arcane-Index\\wiki\\hot.md then review this session and write any new concepts, examples, or lessons into the Arcane-Index wiki at C:\\Arcane-Index. Update wiki/index.md and wiki/log.md.\""
```

> **Note:** The automated hook runs Claude again as a sub-process. It costs tokens but requires no manual action.

### Layer 3 — VSCode task (on-demand, ~2 min setup)

Adds an "Ingest to Wiki" entry to VSCode's task runner (`Ctrl+Shift+P` → Run Task) for when you want to trigger ingestion manually mid-session.

Add to the project's `.vscode/tasks.json`:

```json
{
  "version": "2.0.0",
  "tasks": [
    {
      "label": "Ingest to Wiki",
      "type": "shell",
      "command": "claude",
      "args": [
        "--print",
        "Read C:\\Arcane-Index\\wiki\\index.md, then look at the recent work in this project and write any new concepts, patterns, or examples into the Arcane-Index wiki. Update wiki/index.md, wiki/hot.md, and wiki/log.md."
      ],
      "problemMatcher": [],
      "presentation": {
        "reveal": "always",
        "panel": "new"
      }
    }
  ]
}
```

### Recommended setup per project type

| Project type | Layers to use |
|---|---|
| Active coursework / studying | 1 + 3 (manual ingest after each lab) |
| Side project / personal build | 1 + 2 (auto-ingest at session end) |
| Work project (sensitive code) | 1 only (manual, selective — don't ingest proprietary logic) |
| Quick experiment / throwaway | None — not worth the overhead |

## Plugin Skills

| Skill | Trigger |
|-------|---------|
| `/wiki` | Setup, scaffold, route to sub-skills |
| `ingest [source]` | Single or batch source ingestion |
| `query: [question]` | Answer from wiki content |
| `lint the wiki` | Health check |
| `/save` | File the current conversation as a structured wiki note |
| `/autoresearch [topic]` | Autonomous research loop: search, fetch, synthesize, file |
| `/canvas` | Visual layer: add images, PDFs, notes to Obsidian canvas |
| `/critique [topic\|note]` | Structured epistemic critique: fallacies, premise analysis, bias detection, steelman; appends to argument note |
| `/steelman [topic\|claim]` | Constructs the strongest opposing case and attacks your position from it; adversarial chat response |
| `/track-belief [topic]` | Snapshots current confidence and position into the Belief History table; tracks evolution over time |
| `/affirm [topic\|note]` | Structured epistemic affirmation: identifies sound premises, valid reasoning, strong evidence; inverse of /critique |
| `/workflow-loop [goal]` | Designs a complete workflow loop: interviews for goal/pattern/agent/tools/prompt/stopping condition; writes vault note + ready-to-run /loop invocation |
| `update study notes` | Reads `study-notes/index.md`, diffs wiki against existing notes, patches all tracked modules |
| `/daily-notes` | Reads `study-notes/index.md` for the module list, generates a dated session worksheet per module under `study-notes/daily-reads/` |
| `/writer [mode]` | Structured writing agent — three modes: **academic** (essays, lit reviews, thesis), **report** (technical, findings, lab, incident), **proposal** (project, grant, research). Reads wiki for context first, outlines before drafting, enforces British English. |
| `/editor` | Structured editing agent — three-phase review: **grammar & mechanics** (subject–verb, tense, punctuation, British English compliance), **vocabulary & register** (precision, nominalisation, colloquialism), **flow & continuity** (structural coherence, paragraph logic, gap detection, repetition). Produces an annotated edit report with priority action list and overall rating. |
| `/mod-maker` | Guided design and build of a Claude Code mod (pane, band, spinner restyle, `/command` or tool-call guard): six-phase walkthrough with the user. Every mod it makes is standalone: it can coexist with other mods but never depends on them. Shows the design brief in the chat for approval, then scaffolds, tests and validates the mod in `mods/<name>/`. It does not write to the wiki. Mods run only in Claude Code (CLI, Desktop Code tab, VS Code), not in claude.ai chats. |
| `shadcn` | Official shadcn/ui skill: adds, composes, styles and debugs shadcn/ui components. Loads automatically in projects that use shadcn/ui; it has no slash command. |
| `/migrate-radix-to-base` | Official shadcn/ui skill: migrates a React project from Radix to Base UI, one component at a time by default. |
| `/radix-themes` | Builds interfaces with `@radix-ui/themes`. Written for this vault; Radix publishes no skill. |
| `/base-ui` | Builds interfaces with the unstyled `@base-ui/react` library. Written for this vault. |
| `/magic-ui` | Official Magic UI skill: adds animated landing-page components through the shadcn CLI. |
| `/number-flow` | Animates changing numbers in React, Vue, Svelte or plain JavaScript. Written for this vault. |
| `/ask-emil` | Entry point to Emil Kowalski's 22 animation and interface-polish skills (`/animate`, `/review-animations`, `/prototype` and others). The full list is in `wiki-claude/resources/emil-kowalski-design-skills.md`. |

## Writing Style

All content written into this vault — wiki pages, concept notes, source summaries, examples, log entries, and any other prose — **must** follow these rules:

- **British English** spelling and grammar at all times (e.g. *colour*, *organise*, *analyse*, *behaviour*, *programme*, *licence* (noun), *practise* (verb), *centre*, *catalogue*).
- Grammatically correct sentences — no sentence fragments used as prose, no dangling modifiers, subject–verb agreement throughout.
- Formal but readable register: technical precision without unnecessary jargon.
- These rules apply to Claude-generated content only; raw source files in `raw/` are ingested verbatim and are exempt.

## MCP (Optional)

If you configured the MCP server, Claude can read and write vault notes directly.
See `skills/wiki/references/mcp-setup.md` for setup instructions.
