---
type: resource
status: established
address: c-000181
title: "Radix Themes"
domain: web-development
tags: [resource, tool, radix-themes, react, frontend]
created: 2026-12-16
updated: 2026-12-16
source: "[[radix-themes-repository]]"
---

# Radix Themes

**Type:** Pre-styled React component library  
**Domain:** web-development, frontend  
**URL:** https://www.radix-ui.com/themes/docs

## Setup

```bash
npm install @radix-ui/themes
```

```tsx
import "@radix-ui/themes/styles.css";
import { Theme, Button } from "@radix-ui/themes";

export default function App() {
  return (
    <Theme accentColor="indigo" radius="medium">
      <Button>Save</Button>
    </Theme>
  );
}
```

## Theme Settings

| Prop | Values | Default |
|---|---|---|
| `appearance` | `inherit`, `light`, `dark` | `inherit` |
| `accentColor` | 26 colour scales | `indigo` |
| `grayColor` | `auto` and six greys | `auto` |
| `panelBackground` | `solid`, `translucent` | `translucent` |
| `radius` | `none` to `full` | `medium` |
| `scaling` | `90%` to `110%` | `100%` |

## Key Facts

- **Space scale:** steps 1 to 9 are 4, 8, 12, 16, 24, 32, 40, 48 and 64 px at 100% scaling.
- **Breakpoints:** `xs` 520, `sm` 768, `md` 1024, `lg` 1280 and `xl` 1640 px, plus `initial`.
- **Multi-part components use dot notation** (`Dialog.Root`) since version 3.0.
- **`width` and `height` take CSS values** since 3.0, not space-scale steps.
- **Tokens for custom CSS:** `--accent-1` to `--accent-12`, `--gray-*`, `--space-*` and `--radius-*`.
- **React support:** 16.8 to 19.

## Cautions

- Tailwind's preflight reset can remove button backgrounds. Load Tailwind's base first or use CSS layers.
- To let custom CSS win, import `tokens.css`, `components.css`, your CSS and then `utilities.css`.
- A custom portal sits outside `Theme`; wrap its content in another `Theme`.
- There is no toast, date picker, combobox, accordion or chart component.

## Related

[[shadcn-ui]] · [[component-library-distribution-models]] · [[vite]] · [[ui-library-claude-skills]]
