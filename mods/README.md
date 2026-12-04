# Mods

Claude Code mods kept in this vault as working references and as templates for the `mod-maker` skill. Each folder is a complete plugin. This folder is also a local marketplace named `arcane-index-mods`.

| Mod | What it does | Source | Licence |
|---|---|---|---|
| `savvy-progress/` | A progress bar above the prompt and a live panel of subagents (`/agents-info`) | [johnnyvizz/claude-kit](https://github.com/JohnnyVizz/claude-kit/tree/main/plugins/savvy-progress) @ c871c15 | MIT |
| `filetree/` | An IDE-style file tree pane with git status and a shimmer on files Claude touches (`/filetree`) | [data-goblin/claude-code-filetree](https://github.com/data-goblin/claude-code-filetree) @ ed9ef59 (the `media/` folder is left out) | MIT |
| `blast-radius/` | Holds risky shell commands and shows what they would change, with Proceed and Cancel buttons | [anthropics/claude-code-playground](https://github.com/anthropics/claude-code-playground/tree/main/claude-code/mods/blast-radius) @ 569c528 | Apache-2.0 |

## Install (Claude Code v2.1.287 or later; filetree needs v2.1.306)

Mods run in Claude Code in the terminal, in the Code tab of the Desktop app and in the VS Code extension. They do not run in claude.ai chats.

```bash
claude plugin marketplace add C:\Arcane-Index\mods
claude plugin install savvy-progress@arcane-index-mods
claude plugin install filetree@arcane-index-mods
claude plugin install blast-radius@arcane-index-mods
```

To try one for a single session instead, run `claude --plugin-dir C:\Arcane-Index\mods\blast-radius`. Run `/reload-plugins` in an open session after installing from the shell, and `/plugin` to confirm the `mods active` line.

Mods are not sandboxed. Run `claude plugin validate <folder>` to read a mod's `hooks:` and `calls:` before installing it.

## Notes

- Wiki page: [[claude-code-mods-reference-set]]. Concept: [[claude-code-mods]].
- New mods made with `/mod-maker` go in this folder and get a row in `.claude-plugin/marketplace.json`.
