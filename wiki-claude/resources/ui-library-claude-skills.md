---
type: resource
status: established
address: c-000183
title: "Claude Skills for User Interface Libraries"
domain: ai-engineering
tags: [resource, claude, claude-code, skills, mcp, shadcn-ui, radix-themes]
created: 2026-12-16
updated: 2026-12-16
source: "[[shadcn-ui-repository]]"
---

# Claude Skills for User Interface Libraries

Six library skills were added to the vault's `skills/` folder on 16 December 2026. A further 22 about animation and polish are listed in [[emil-kowalski-design-skills]].

| Skill | Origin | Use |
|---|---|---|
| `shadcn` | Official, commit `e6e247e` | Adding, composing, styling and debugging shadcn/ui components; presets; registries; design systems |
| `migrate-radix-to-base` | Official, commit `e6e247e` | Moving a React project from Radix to Base UI, one component at a time |
| `radix-themes` | Written for this vault | Building interfaces with `@radix-ui/themes` |
| `magic-ui` | Official, commit `6874efd` | Adding animated landing-page components from the `@magicui` registry |
| `base-ui` | Written for this vault | Building with the unstyled `@base-ui/react` library |
| `number-flow` | Written for this vault | Animating numbers in React, Vue, Svelte or plain JavaScript |

Radix Themes and NumberFlow publish no skill, and Base UI's two skills are for its maintainers. The three skills written for this vault are based on each repository and its documentation. Their main React examples were type-checked against Radix Themes 3.3.0, Base UI 1.9.0 and NumberFlow 0.6.2.

## Use in Another Project

The official skills can be installed into a project directly:

```bash
npx skills add shadcn/ui
npx skills add magicuidesign/magicui
```

The shadcn MCP server lets Claude search and install registry items. It belongs in a user interface project, not in this vault, because it reads `components.json`:

```bash
npx shadcn@latest mcp init --client claude
```

Magic UI also has an MCP server, installed with `npx @magicuidesign/cli@latest install claude`. The shadcn server can read the `@magicui` registry too, so one server is usually enough.

## Behaviour to Know About

- When Claude Code loads the `shadcn` skill, the skill runs `npx shadcn@latest info --json`. This downloads and runs the newest CLI version. It also pre-approves `npx shadcn@latest` commands through `allowed-tools`.
- `migrate-radix-to-base` expects a clean Git tree, works on a branch and commits once per component.
- The copies are snapshots. Refresh them from the repository when shadcn/ui changes.

## Related

[[shadcn-ui]] · [[radix-themes]] · [[base-ui]] · [[magic-ui]] · [[number-flow]] · [[emil-kowalski-design-skills]] · [[mcp-model-context-protocol]] · [[mcp-security]]
