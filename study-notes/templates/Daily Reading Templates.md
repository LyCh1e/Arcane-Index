---
type: resource
title: "Daily Reading Templates — Backup"
created: 2027-01-02
updated: 2027-01-02
tags: [study-notes, daily-reading, template, backup]
---

# Daily Reading Templates — Backup

> **Navigation** — [[study-notes/index|Study Notes Index]]

This folder is a backup of the templates that build the daily reading and quiz pages. The working copies are in the **Arcane Index** project on claude.ai, under `claude/`, and the tutor agent reads them from there. The files here are exact copies taken on 2027-01-02.

## Files

| File | Purpose |
|---|---|
| `daily-reading-generator.py` | Builds a complete page through `build_page(...)`. It contains all the CSS and JavaScript it needs. |
| `daily-reading-template-notes.md` | Authoring rules, callout and diagram markup, quiz checks, and each module's title and accent colour. |
| `example-template.py` | A worked example of one day's content file, not tied to any module. |
| `study-quiz-template-index.html` | The original page skeleton. |
| `study-quiz-template-page.css` | The original page layout and callout styles. |
| `study-quiz-template-app.js` | The original quiz, scoring and progress behaviour. |

## Restoring

1. Upload the required file to the Arcane Index project under its original path, for example `claude/daily-reading-generator.py`.
2. To build a page locally instead, copy `daily-reading-generator.py` to `gen.py` beside `example-template.py`, then run `python example-template.py`.

## Known Gap

`study-quiz-template-index.html` links to a stylesheet named `nocturne.css`, which is not stored as a separate file. Generated pages are unaffected, because the generator holds that CSS in its `NOCTURNE_CSS` constant. To display the HTML skeleton by itself, save the contents of that constant as `nocturne.css`.

## Keeping the Backup Current

The backup does not update itself. When a template changes in the project, copy the new version here and change the `updated` date above.
