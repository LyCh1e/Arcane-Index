---
type: concept
title: "Component Library Distribution Models"
domain: web-development
complexity: medium
address: c-000182
status: established
created: 2026-12-16
updated: 2026-12-16
tags: [concept, web-development, react, design-system, component-library]
related:
  - "[[shadcn-ui]]"
  - "[[radix-themes]]"
  - "[[html-and-css]]"
sources:
  - "[[shadcn-ui-repository]]"
  - "[[radix-themes-repository]]"
  - "[[base-ui-repository]]"
  - "[[magic-ui-repository]]"
---

# Component Library Distribution Models

A user interface library can reach a project in three ways. The choice decides who owns the styling code and how updates arrive.

| Model | What the project receives | Example | Styling owner |
|---|---|---|---|
| Headless primitives | Behaviour and accessibility, without styles | Radix Primitives, [[base-ui]] | The project |
| Packaged, styled library | Finished components imported from npm | [[radix-themes]] | The library |
| Open code | Styled component source copied into the project | [[shadcn-ui]], [[magic-ui]] | The project |

The models stack. Radix Themes and the Radix version of shadcn/ui are both built on Radix Primitives. Magic UI is added through the shadcn CLI, so its components sit beside shadcn/ui ones in the same project.

## Trade-offs

| Question | Packaged library | Open code |
|---|---|---|
| How are updates applied? | Upgrade the package | Update primitives through npm; merge styled files by diff |
| How is a component changed? | Props, theme and tokens | Edit the file |
| What does customisation cost? | Rises sharply beyond the supported props | Low at first, then the project maintains the code |
| Where does consistency come from? | Enforced by the library | Depends on team discipline |
| Is Tailwind needed? | No, and its reset can conflict | Yes |

## Choosing

These recommendations are a synthesis of the sources, not a claim made by any one of them.

- **Choose a packaged library** for internal tools, prototypes and coursework where a consistent default look is enough.
- **Choose open code** when a brand or unusual design must be matched, or when the team already uses Tailwind.
- **Choose primitives alone** when building a design system from the beginning.
- **Avoid mixing two styled systems** in one project. Two sets of tokens and resets compete.

## Design Connection

Headless primitives separate behaviour from presentation, which is the same separation of concerns described in [[web-development]]. `asChild` and `render` let a component supply behaviour while the caller chooses the element, which favours composition over configuration.
