---
type: resource
status: established
address: c-000188
title: "Base UI"
domain: web-development
tags: [resource, tool, base-ui, react, accessibility, frontend]
created: 2026-12-16
updated: 2026-12-16
source: "[[base-ui-repository]]"
---

# Base UI

**Type:** Unstyled React component library  
**Domain:** web-development, frontend  
**URL:** https://base-ui.com

## Setup

```bash
npm install @base-ui/react
```

```css
.root { isolation: isolate; }   /* app layout root: keeps popups on top */
body { position: relative; }    /* backdrops in iOS 26+ Safari */
```

## Structure of a Popup

```tsx
import { Popover } from "@base-ui/react/popover";

<Popover.Root>
  <Popover.Trigger>Details</Popover.Trigger>
  <Popover.Portal>
    <Popover.Positioner sideOffset={8}>
      <Popover.Popup>Last updated today.</Popover.Popup>
    </Popover.Positioner>
  </Popover.Portal>
</Popover.Root>
```

`Positioner` takes placement props and `Popup` takes styles. Dialogs use `Backdrop` and have no `Positioner`.

## Key Facts

| Topic | How it works |
|---|---|
| Change the element | `render={<MyButton />}` |
| Style a state | `data-open`, `data-checked`, `data-highlighted` |
| Animate | Transition from `data-starting-style` and to `data-ending-style` |
| Scale from the trigger | `transform-origin: var(--transform-origin)` |
| Refuse a change | `eventDetails.cancel()` in the change handler |
| Label a control | `Field.Label`, `Select.Label` or `Slider.Label` |

## Cautions

- A custom component passed to `render` must forward its ref and spread its props.
- Add `nativeButton={false}` when a button part renders a link.
- The documentation in `node_modules/@base-ui/react/docs` matches the installed version. The repository can describe unreleased components.

## Related

[[shadcn-ui]] · [[radix-themes]] · [[component-library-distribution-models]] · [[ui-animation-principles]] · [[ui-library-claude-skills]]
