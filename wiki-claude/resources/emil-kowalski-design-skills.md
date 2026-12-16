---
type: resource
status: established
address: c-000192
title: "Emil Kowalski's Design Skills"
domain: ai-engineering
tags: [resource, claude, skills, animation, design-engineering]
created: 2026-12-16
updated: 2026-12-16
source: "[[emil-kowalski-skills-repository]]"
---

# Emil Kowalski's Design Skills

Twenty-two official skills, copied to the vault's `skills/` folder on 16 December 2026 from commit `8660ace`. The rules behind them are summarised in [[ui-animation-principles]].

| Stage | Skill | Use |
|---|---|---|
| Build | `animate` | One animation from scratch |
| Build | `choreograph` | Several elements moving together |
| Build | `gestures` | Drag, swipe and sheet interactions |
| Build | `animate-expo` | Motion in React Native and Expo |
| Build | `prototype` | Several versions behind a live switcher |
| Build | `pick-ui-library` | Choosing a library from a curated list |
| Build | `ask-sonner` | Toasts with Sonner |
| Check | `review-animations` | Strict review of motion code |
| Check | `break-ui` | Worst-case data |
| Check | `interrupt-ui` | Animations that jump or ignore clicks |
| Check | `fix-layout-shift` | Content that moves while loading |
| Check | `animation-performance` | Dropped frames |
| Check | `mobile-native` | Web applications on phones |
| Maintain | `improve-animations` | Audit with written plans; does not edit source |
| Maintain | `find-animation-opportunities` | Places that would benefit from motion; read-only |
| Maintain | `remove-animations` | Removing unnecessary motion |
| Maintain | `learn-taste` | Turning design corrections into rules |
| Reference | `emil-design-eng` | General design-engineering guidance |
| Reference | `apple-design` | Apple's motion principles for the web |
| Reference | `animation-vocabulary` | Finding the name of an effect |
| Reference | `ask-emil` | Choosing between these skills |
| Reference | `write-swift` | Modern Swift code |

## Starting Points

- **Unsure which skill fits:** `/ask-emil`
- **Building something that moves:** `animate`, then `/review-animations`
- **An existing interface feels wrong:** `improve-animations` for poor motion, `find-animation-opportunities` for too little and `remove-animations` for too much

`ask-emil`, `learn-taste`, `pick-ui-library`, `prototype` and `review-animations` run only when they are called by name. The others can load automatically.

## Use in Another Project

In Claude Code, install them as a plugin. The skills are then named `/emil:animate`, `/emil:review-animations` and so on:

```
/plugin marketplace add emilkowalski/skills
/plugin install emil@emilkowalski
```

## Behaviour to Know About

- `fix-layout-shift` may install `playwright-core` in the project so that it can measure and record pages.
- `improve-animations` can hand a plan to a subagent that edits code in a separate worktree, but only when asked to execute it.
- `learn-taste` can read earlier Claude Code session files if sessions are named, and proposes rules for approval before writing them.
- The skills refer to one another's files, so keep the folders together.

## Related

[[ui-library-claude-skills]] · [[ui-animation-principles]] · [[base-ui]] · [[number-flow]]
