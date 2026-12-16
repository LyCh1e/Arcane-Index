---
type: resource
status: established
address: c-000180
title: "shadcn/ui"
domain: web-development
tags: [resource, tool, shadcn-ui, react, tailwind, frontend]
created: 2026-12-16
updated: 2026-12-16
source: "[[shadcn-ui-repository]]"
---

# shadcn/ui

**Type:** Component source, CLI and registry system  
**Domain:** web-development, frontend  
**URL:** https://ui.shadcn.com

## What It Is

A CLI copies React components, styled with Tailwind, into the project. The behaviour underneath comes from an npm primitive library ([[base-ui]] by default, or Radix, React Aria or UI SDK). Fixes to behaviour arrive through dependency updates; the styled layer belongs to the project.

## Common Commands

| Command | What it does |
|---------|-------------|
| `npx shadcn@latest init` | Set up an existing project, or create one with `--name` |
| `npx shadcn@latest init -b radix` | Set up with Radix instead of Base UI |
| `npx shadcn@latest add button card` | Copy components into the project |
| `npx shadcn@latest add button --dry-run` | List the files that would change |
| `npx shadcn@latest add button --diff button.tsx` | Compare the local file with upstream |
| `npx shadcn@latest search @shadcn -q "sidebar"` | Search a registry |
| `npx shadcn@latest docs dialog` | Get documentation links for a component |
| `npx shadcn@latest info --json` | Show the project's configuration and installed components |

## Rules Worth Remembering

- Use `className` for layout, not to change component colours or typography.
- Use semantic colours (`bg-primary`, `text-muted-foreground`), not raw values such as `bg-blue-500`.
- Space items with `flex` and `gap-*`, not `space-y-*`. Use `size-10` when width and height match.
- Build forms from `FieldGroup` and `Field`. Mark errors with `data-invalid` on `Field` and `aria-invalid` on the control.
- Give every `Dialog`, `Sheet` and `Drawer` a title, hidden with `sr-only` if necessary.
- Put items inside their group, for example `SelectItem` inside `SelectGroup`.
- `Button` has no loading prop. Combine `Spinner` with `disabled`.

## Theming

Variables come in pairs, such as `--primary` for the background and `--primary-foreground` for text on it. Values use OKLCH. Dark mode redefines them under `.dark`, and `--radius` sets the global corner radius. To add a colour, define the pair in the global CSS file and register it with Tailwind.

## Base UI and Radix Differences

| Topic | Base UI | Radix |
|---|---|---|
| Change the rendered element | `render={<Button />}` | `asChild` |
| Accordion and ToggleGroup | `multiple`; default value is an array | `type="single"` or `type="multiple"` |
| Single-thumb slider | `defaultValue={50}` | `defaultValue={[50]}` |
| Select placeholder | An item whose value is `null` | `<SelectValue placeholder="…" />` |
| Toasts | `toast` component | `sonner` |

## Cautions

- `--overwrite` replaces local edits. Preview with `--dry-run` and `--diff` first.
- Community registry code becomes project code, so read it before use.
- Scripts that run `init` and expect Radix now need `-b radix`.

## Related

[[radix-themes]] · [[base-ui]] · [[magic-ui]] · [[component-library-distribution-models]] · [[vite]] · [[ui-library-claude-skills]]
