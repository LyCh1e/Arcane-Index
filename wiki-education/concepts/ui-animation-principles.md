---
type: concept
title: "UI Animation Principles"
domain: web-development
complexity: medium
address: c-000191
status: established
created: 2026-12-16
updated: 2026-12-16
tags: [concept, animation, web-development, hci, css, accessibility]
related:
  - "[[hci-fundamentals]]"
  - "[[html-and-css]]"
  - "[[base-ui]]"
sources:
  - "[[emil-kowalski-skills-repository]]"
  - "[[base-ui-repository]]"
---

# UI Animation Principles

Animation in an interface should explain a change or confirm an action. The thresholds below come mainly from Emil Kowalski's skills; they are one practitioner's rules, not a formal standard.

## 1. Decide Whether to Animate

| How often the user sees it | Decision |
|---|---|
| 100 or more times a day, or by keyboard | No animation |
| Tens of times a day | Very subtle or none |
| Occasionally (dialogs, toasts) | Standard animation |
| Rarely (onboarding, success) | Room for delight |

A valid purpose is feedback, spatial consistency, state change, explanation or the softening of an abrupt change.

## 2. Choose the Easing

| Situation | Easing |
|---|---|
| Entering or leaving | `ease-out` |
| Moving on screen | `ease-in-out` |
| Hover or colour | `ease` |
| Constant motion | `linear` |

Avoid `ease-in`: it delays the first movement, so the interface feels slow.

## 3. Choose the Duration

| Element | Duration |
|---|---|
| Button press | 100–160 ms |
| Tooltip | 125–200 ms |
| Dropdown | 150–250 ms |
| Dialog or drawer | 200–500 ms |

Most interface animation should stay under 300 ms.

## 4. Build It Well

- **Animate `transform` and `opacity`.** Properties such as `width` and `top` also trigger layout and paint.
- **Start from `scale(0.95)` with zero opacity**, not from `scale(0)`.
- **Scale popovers from their trigger** and dialogs from their centre.
- **Prefer transitions to keyframes** for anything that can be triggered quickly. A transition continues from its current position, while keyframes restart.
- **Use springs for gestures**, because they keep the speed of the movement when interrupted.

```css
.popup {
  transform-origin: var(--transform-origin);
  transition: transform 180ms cubic-bezier(0.23, 1, 0.32, 1), opacity 180ms ease-out;
}
.popup[data-starting-style],
.popup[data-ending-style] { opacity: 0; transform: scale(0.95); }
```

## 5. Respect the User

- Under `prefers-reduced-motion`, remove movement but keep useful fades.
- Apply hover effects only where `(hover: hover) and (pointer: fine)` matches, because a tap can trigger them on touch screens.

## Connection to HCI

The purposes listed above match ideas in [[hci-fundamentals]]: press feedback narrows the gulf of evaluation, and consistent direction supports the user's conceptual model.
