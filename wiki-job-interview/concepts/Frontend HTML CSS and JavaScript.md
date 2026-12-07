---
type: concept
title: "Frontend HTML CSS and JavaScript"
domain: web
status: active
created: 2026-12-07
updated: 2026-12-07
tags: [html, css, javascript, bootstrap]
sources: ["[[Technical Assessment Practice Set 2026-12-07]]"]
---

# Frontend HTML CSS and JavaScript

## HTML5 `<article>`

Marks **self-contained, reusable, independent content** (blog post, news story, product card). Header → `<header>`, footer → `<footer>`, nav → `<nav>`.

## HTML tables with `colspan` / `rowspan`

Method: build a **column grid** from the header, then place each row's cells, remembering cells that span down from earlier rows.

- Header `Sl No | Order ID | Item(colspan 2) | Price(colspan 2)` → **6 columns**.
- A `rowspan="2"` cell occupies the same column in the **next row** too, so that row supplies fewer cells.
- Rows with fewer cells than columns leave a **gap with no border**.
- `Total` with `colspan="4"` pushes 104/116 into columns 5–6 (under *Price*).

## CSS box model

| Layer | Background? |
|---|---|
| Content | element's |
| **Padding** | **element's background colour** |
| Border | visible line |
| Margin | **transparent** (shows parent) |

Q: space around an image takes the card's background → intended answer **Padding**.

> [!note] Ambiguity
> A transparent *margin* on the image would also reveal the card's background; quizzes use "takes on background colour" as the padding cue.

## Bootstrap cards

Cards have **no fixed width** — they're block-level and fill **100% of the parent**. Size them with grid columns, `.w-*` utilities or custom CSS (docs examples use `style="width: 18rem;"`).

## JavaScript dynamic typing

Types belong to **values**, checked at runtime, so one variable can hold a number then a string. Not the same as *type coercion/conversion* (`"5" * 2 → 10`).

## Related

- [[REST API Fundamentals]]
