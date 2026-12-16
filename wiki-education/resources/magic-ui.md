---
type: resource
status: established
address: c-000189
title: "Magic UI"
domain: web-development
tags: [resource, tool, magic-ui, shadcn-ui, animation, frontend]
created: 2026-12-16
updated: 2026-12-16
source: "[[magic-ui-repository]]"
---

# Magic UI

**Type:** Animated component registry for shadcn/ui projects  
**Domain:** web-development, frontend  
**URL:** https://magicui.design/docs

## Setup

The project needs React, Tailwind CSS and an initialised shadcn configuration.

```bash
npx shadcn@latest init
npx shadcn@latest add @magicui/marquee
```

## Choosing a Component

| Need | Components |
|---|---|
| Logos and testimonials | `marquee`, `avatar-circles` |
| Feature grid | `bento-grid`, `magic-card` |
| Hero centrepiece | `globe`, `warp-background`, `animated-grid-pattern` |
| Text entrance | `blur-fade`, `text-animate`, `word-rotate` |
| Call to action | `shimmer-button`, `shiny-button`, `rainbow-button` |
| Background | `dot-pattern`, `grid-pattern`, `particles`, `flickering-grid` |

## Cautions

- Use one main effect and one supporting effect per view.
- Check each component for reduced-motion support and add it where it is missing.
- Make sure that moving content can be paused, and that text keeps its contrast over animated backgrounds.
- Some components need extra packages or keyframes in the global CSS file.
- For product interfaces rather than marketing pages, apply the frequency test in [[ui-animation-principles]] first.

## Related

[[shadcn-ui]] · [[number-flow]] · [[ui-animation-principles]] · [[ui-library-claude-skills]]
