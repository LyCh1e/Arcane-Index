---
title: Daily Reading page template — reference notes for the scheduled task
updated: 2026-11-11
---

# Daily Reading page template

Reference for a future run of the "Daily Readings" scheduled task (or anyone picking up this work): what the current page design is, where its pieces live in this project, and how to build a page with it.

## Current source template (use this one)

The user's final, authoritative template is a plain static page — no React, no compiler, no runtime dependency at all:

- `claude/study-quiz-template-index.html` — the page skeleton (nav, intro header, topic sections, quiz, results, footer).
- `claude/study-quiz-template-app.js` — the vanilla-JS behaviour (scroll-spy nav, read-progress bar, segmented quiz progress, per-question scoring with immediate feedback, by-topic results breakdown, missed-question chips, `localStorage` answer persistence). Content is driven by a `CONFIG`/`SECTIONS`/`QUESTIONS` block at the top.
- `claude/study-quiz-template-page.css` — the page's own layout CSS. Plain CSS, no build step. The "Nocturne" design-system tokens (dark theme, Inter type) are in the generator's `NOCTURNE_CSS` constant.

Earlier in this project's history the user also supplied a `.dc.html` + `support.js` version of the same design that compiled to React in the browser via a CDN runtime. It could never be published as-is (the Artifact tool only allows Google Fonts as an external host, and that format needed React/ReactDOM/Babel from a CDN plus the Phosphor Icons web font), so the plain HTML/CSS/JS version above replaced it. The two reference copies (`claude/dc-template-reference.dc.html` / `claude/dc-template-reference-support.js`) were **deleted from this project on 2026-11-11 at the user's request** since they were no longer used — don't look for them or recreate them.

## What's live now — a direct port

`claude/daily-reading-generator.py` (`build_page(module_code, title_full, sub_line, notes_html, questions, accent)`) ports the template above almost verbatim:

- The `NOCTURNE_CSS` constant holds the design-system tokens, and `PAGE_CSS` holds the page layout CSS from `study-quiz-template-page.css`.
- `APP_JS_BODY` is `study-quiz-template-app.js` verbatim, except every Phosphor icon reference (`<i class="ph ph-...">`, and the JS lines that set `icon.className = 'ph ph-...'`) is swapped for a plain Unicode glyph (⏱ 📑 ❓ ↓ ✓ ✕ ↩ ↺ ↑ 🔒 ⏳) via `textContent`, since the Phosphor web font is an external host the Artifact tool blocks. Scoring, scroll-spy, progress bar and `localStorage` logic are untouched.
- `CONFIG`/`SECTIONS`/`QUESTIONS` are generated from this project's own content format rather than hand-edited: `notes_html` (this project's established authoring format — see below) supplies `SECTIONS` and the topic sections; `questions` (a list of `{text, options, correct, explanation}` dicts) supplies `QUESTIONS`.
- Each module keeps its own accent color (ICT3112 purple, ICT3113 orange, INF2005 teal) via `_accent_ramp_css()`, which derives the full `--color-accent-100..900` ramp the template's CSS expects from the module's single accent hex using `color-mix()`.
- **Reading time has an enforced floor: `MIN_READ_MINUTES = 10`** (raised from the earlier value of 5 at explicit user request, on 2026-10-20, specifically to make room for each day's new lab/practical section alongside the three lecture subtopics — not a padded or false label, the floor just tracks the larger amount of real content now expected per page). `build_page` computes an estimate from word count but never reports less than this floor — don't lower this constant without being asked.
- This project's own color-coded callouts and formula/fraction rendering (`.callout-warn`/`.callout-tip`/`.callout-example`, `.formula-block` — renamed from the template's own unrelated `.formula` span class to avoid a collision, `.frac`, `.key`) are added as extra CSS (the generator's `EXTRA_CSS` block; of these, only the callouts are also mirrored in the `study-quiz-template-*` files — see the callout note below) and kept from earlier work in this thread, recolored to fit the dark Nocturne theme.

As of 2026-10-02 (artifact version 21), all three module pages (ICT3112, ICT3113, INF2005) were built this way; as of 2026-10-20 the reading-time floor was raised to 10 minutes and the content now includes a lab section per module (see below); as of 2026-11-11 the callouts use a stacked layout (see the callout note below).

## `notes_html` authoring format (unchanged, still in effect)

A run of `<h2>` subtopic headings (`build_page` wraps each into the template's required `<section class="topic" id="sec-N">` automatically — just write the headings and content, not the wrapper), each followed by freeform `<p>`/`<ul>`/`<ol>`, using:

- `.key` — inline monospace chip for a short stat/value (e.g. `<span class="key">83%</span>`).
- `.formula-block` + `<span class="flabel">Label</span>` — a standalone equation card; `.frac` with nested `.num`/`.den` spans for stacked fractions inside it.
- `.callout-warn` / `.callout-tip` / `.callout-example` — a `<div>` with a `<span class="label">` (e.g. `&#9888; Watch out`, `&#128161; Mnemonic`, `&#9998; Example`, or a longer one such as `&#9998; Worked example &mdash; router buffers`) followed by the callout text wrapped in its own plain `<span>`.

### Callout layout — header on its own line, text below it (user request, 2026-11-11)

Until 2026-11-11 the callouts laid the label and the text out side by side (`display: flex` in a row), so the text started to the right of the label and every wrapped line hung indented under it — with a long label such as "Worked example — DB connection pool" the text was squeezed into roughly half the card's width. The user asked for the text to start below the header instead, for every callout type (worked example, watch out, mnemonic).

The generator's `EXTRA_CSS` now stacks them: `.callout-warn, .callout-tip, .callout-example { display: flex; flex-direction: column; gap: 6px; … }` with the `.label` as a block on its own line and the text starting on the next line at the card's left edge, full width. One shared rule covers all three classes, so any label text gets the same treatment. The authoring markup did not change — keep writing `<div class="callout-…"><span class="label">…</span><span>…</span></div>`. All three live pages were republished with only this CSS rule changed (no topic, notes or quiz change, so not a numbered run).

The same change was mirrored into the project's template files the same day, at the user's request, so they match what's live: `claude/study-quiz-template-page.css` now carries the stacked callout rules (plus the `--warn`/`--tip`/`--ex` colours), `claude/study-quiz-template-index.html` shows one example of each callout type in its sample topics, and `claude/example-template.py` describes the stacked layout and uses a long "Worked example — short title" label. `claude/study-quiz-template-app.js` needed no change (callouts are static notes markup). If the callout CSS changes again, change it in both places — the generator's `EXTRA_CSS` and `study-quiz-template-page.css`.

**Don't go back to the label-beside-text layout**, and if a new callout class is ever added, add it to that same shared selector so it stacks too.

`notes_html` is inserted into the page as raw HTML (`innerHTML`), so HTML named entities (`&rho;`, `&times;`, `&mdash;`, numeric entities like `&#9888;`, etc.) and tags all render correctly there. **This is NOT true of `questions` text — see the warning below.**

`questions` is a flat list of ~20 `{text, options (4), correct (0-based index), explanation}` dicts, split evenly across however many `<h2>` sections `notes_html` has (the generator infers this automatically — no need to tag questions with a section yourself).

### ⚠️ Point form over paragraphs — the default writing style for `notes_html` (user feedback, 2026-10-24)

Run 44 (2026-10-24) shipped two dense paragraphs on the INF2005 page — a "how hashing + signing + verifying fit together" explanation and a "why the birthday attack works" explanation — each bundling 3–4 distinct sub-facts into one multi-clause paragraph instead of a scannable list. The user flagged this directly: the daily reads should be "easy to understand with point form and short explanations of concepts," not mostly paragraphs. Both paragraphs were rewritten into short intro lines plus bulleted sub-facts and republished the same day (presentation-only fix, not a new numbered run); `agents/tutor.md`'s Step 7 guidance was also strengthened with the same rule so future runs default to this style rather than needing another correction.

**Rule going forward:** any explanation in `notes_html` that names two or more sub-facts, steps, properties, or stages — how a mechanism works, what a term implies, why one thing follows from another — should be written as a short one-sentence intro (if needed) followed by a `<ul>` of `<li><strong>Label</strong> — one short clause.</li>` items, each labelled with the term or step it explains. Reserve flowing multi-sentence `<p>` prose for the rare case that genuinely has no sub-parts to break out (a single worked numeric derivation, or a short "why this is surprising" aside). When in doubt, prefer the list — it's always faster to scan and revise from than the equivalent paragraph. This applies to lecture and lab sections alike; tables, `.formula-block`s, and the existing `.callout-*` divs are already point-form-friendly and don't need to change.

### ⚠️ Quiz text (`question`/`options`/`explanation`) must use literal Unicode characters, never HTML entities

Found and fixed 2026-10-21: the quiz question text, option labels, and explanation text are rendered client-side through `study-quiz-template-app.js`'s `esc()` helper (`qtext`, `.opt .label`, the feedback `<p>`, etc. all call `esc(...)`), which exists to safely escape real `&`/`<`/`>`/`"` characters in authored content before inserting it as text. That escaping also turns any HTML named/numeric entity written in the authored string into its own literally-escaped text — e.g. authoring `"&rho;"` in a question's `text`/`options`/`explanation` produces literal `&rho;` on the page (the `&` gets escaped to `&amp;`, so the browser never gets the chance to decode the entity), not the ρ symbol. This was shipped on 2026-10-21's ICT3113 page (Greek letters `&rho;`/`&lambda;`/`&mu;`/`&times;` in the Queueing Theory Foundations questions) and caught by the user from a screenshot; fixed same-day by rewriting those strings with the literal Unicode characters (ρ λ μ ×) instead of entities, then republishing — no topic/content change, so not logged as a new numbered run in `study-notes/log.md`, just a presentation-only fix note.

**Rule going forward: in `notes_html`, HTML entities and tags both work (raw `innerHTML`). In `questions` (`text`/`options`/`explanation` strings), write plain Unicode characters only — e.g. `ρ λ μ × ÷ → — –` typed directly, not `&rho;`/`&times;`/`&rarr;`/`&mdash;`. Before finalising a day's `questions`, grep the content file's `QUESTIONS`/`questions` block for `&[a-zA-Z#0-9]+;` and replace any hits with the literal character.** A real `&` that should display as the word "and" symbol is fine either way since `esc()` handles a bare `&` correctly — this issue is specific to *named/numeric entities* written out in question/option/explanation text.

### ⚠️ Quiz option length-tell — a numeric self-check is now mandatory, not optional (recurred twice; last fixed 2026-10-26)

The correct quiz option must never be identifiable just by being the longest, most detailed, most heavily-qualified option of the four. This was first flagged by the user and fixed on content from "run 40," with a prose instruction added to `agents/tutor.md` Step 8 telling the tutor agent to keep all four options close in length. It recurred anyway: run 46's live content (shipped 2026-10-25, still live and unchanged on 2026-10-26) was re-checked programmatically on 2026-10-26 after the user reported the same tell again, and the check — done properly this time, not just by eye — found the correct option was more than 15 characters longer than the longest distractor on 7/20 ICT3112 questions (worst case: 37 characters longer), 10/20 ICT3113 questions (worst: 40 characters), and 11/20 INF2005 questions (worst: 39 characters). Position distribution (which letter A–D holds the correct answer) was actually fine both times — a clean 5/5/5/5 split across all 20 questions on all three modules — so that half of the earlier fix has held up; it's specifically the length tell that a prose-only instruction failed to prevent twice.

All three modules were fixed the same way both times: rewrite the short distractors with specific, plausible wrong detail (a wrong number, a wrong mechanism, a wrong named cause — never generic filler words like "this is simply not true"), or as a last resort lightly trim the correct option's wording (meaning preserved) when lengthening the distractors further would start to sound absurd. No topics, correct answers, or explanations changed either time — purely option-text edits, then rebuild and republish to the existing Artefact URL.

Because a vague "keep lengths close" instruction clearly isn't enough to make the tutor agent actually check its own output, `agents/tutor.md` Step 8 was rewritten on 2026-10-26 from a soft style preference into an explicit, mandatory, per-question numeric procedure: for every one of the 20 questions, count the characters in each of the 4 options, and if `len(correct) - len(longest distractor) > 15`, the question fails and must be rewritten before moving on — not spot-checked, not eyeballed, every single question. **Treat any run log entry (including earlier ones in `study-notes/log.md`) that claims "verified — no length outliers" as only as trustworthy as whether that numeric count was actually run; the run-46 entry made that claim and it was wrong.**

**Rule going forward: before publishing, for every question, compute `len(correct_option) - len(longest_distractor)` and fix anything over 15 — by lengthening distractors with specific wrong detail first, trimming the correct option only when that would read as forced. Do this as a discrete counting step, not a "does this look okay" skim.** Also re-check the A–D position distribution (aim for 5/5/5/5 across 20 questions) — it hasn't failed since it was first fixed, but check it the same way: by counting, not by eye.

A content-agnostic worked example of this whole shape — `MODULE`/`TITLE_FULL`/`SUB_LINE`/`ACCENT` plus placeholder `NOTES_HTML`/`QUESTIONS` demonstrating every CSS class above — is saved at `claude/example-template.py`. Copy its structure for any module; it isn't tied to ICT3112/ICT3113/INF2005 or any other specific course.

## Lab/practical section (added 2026-10-20)

Each day's `notes_html` now covers 4 topics rather than 3 whenever lab material exists for that module: the usual 3 lecture subtopics, plus one `<h2>` section drawn from that module's lab/practical write-ups. These write-ups already exist in the vault under `wiki/examples/` (e.g. `ict3112-lab1-nunit-tdd-calculator.md`, `ict3113-lab1-profiling.md`, `inf2005-lab-wk1-cryptography.md`), matched to a module by the same "Source Pattern" column in `study-notes/index.md` that's used for lecture sources — a module can have more than one lab filename series (for example ICT3112 has both an `ict3112-lab*.md` series and a separate `ict3112-frama-c-lab*.md` series; either belongs to it). If a module has no lab write-ups yet, its page simply keeps the 3-lecture-subtopic shape — nothing forces a 4th section to exist.

The lab section uses the same `notes_html` vocabulary as the lecture sections (`.key`, `.formula-block`/`.frac`, callouts) and should run a bit longer than a single lecture subtopic (roughly 400–600 words, vs. 300–400 for a lecture subtopic) since it's typically covering a worked procedure rather than a single concept. `build_page` itself needs no code change for this — it already infers section count and splits `questions` evenly from however many `<h2>` tags `notes_html` contains, so adding a 4th section is just a matter of writing one more `<h2>` block. Lecture and lab topics rotate as two separate pools in `study-notes/log.md`'s Topic Rotation History (lab entries prefixed `[Lab]`), so a recently-covered lab topic never blocks a lecture subtopic from being picked, or vice versa.

## Read-aloud control — tried and reverted (2026-10-20)

A "Listen" read-aloud control (in-browser `window.speechSynthesis`, per-section Play/Pause/Stop plus a speed selector) was added to `claude/daily-reading-generator.py` on 2026-10-20 and briefly shipped on all three live pages, then **removed the same day at the user's explicit request** ("the voice is not good remove it") — the in-browser TTS voice quality wasn't good enough to keep. `claude/daily-reading-generator.py` no longer contains `NARRATION_JS`, the `SECTION_TEXT` extraction, the `.listen-bar`/`.listen-rate-label`/`.listen-status`/`.topic.is-reading` CSS, or the `#listen-bar` markup — the generator is back to producing exactly the same page shape as before this feature existed (plus the unrelated lab-section and 10-minute-floor changes above, which are unaffected and stay in place).

**Do not re-add a read-aloud/narration feature on your own initiative.** If it comes up again, it needs a fresh decision from the user (and, if pre-generated audio is the request, a fresh test of this environment's network egress — a prior investigation found cloud TTS APIs unreachable and the offline `espeak-ng` fallback too robotic, but don't assume that's still true without re-testing).

## Per-module metadata (so a fresh session doesn't have to re-derive it)

These three values are stable per module and should be reused as-is rather than re-derived each run:

| Module | Title | Accent (dark) |
|---|---|---|
| ICT3112 | ICT3112 Software Verification and Validation Study & Quiz | `#9b8dff` |
| ICT3113 | ICT3113 Performance Optimisation and Design Study & Quiz | `#f3a44f` |
| INF2005 | INF2005 Cyber Security Fundamentals Study & Quiz | `#3fd6bd` |
| INTERN | Intern Prep Study & Quiz | `#ff8fb1` |

INTERN (added 2026-12-30) prepares for a full-stack internship: React, Java and Spring Boot, microservices, and SQL with MySQL or MariaDB. Every INTERN page must include code and at least one diagram, at the user's request.

## Code blocks and diagrams (added 2026-12-30)

`EXTRA_CSS` in the generator styles these two blocks for any module's `notes_html`:

- **Code:** `<div class="code"><span class="code-title">File.java</span><pre tabindex="0">…</pre></div>`. Escape `&`, `<` and `>`. Optional colours: `<span class="k">` keyword, `.s` string, `.c` comment. Put a comment on its own line above the code, because long lines are cut off on a phone.
- **Diagram:** `<figure class="diagram"><svg viewBox="0 0 360 H" role="img" aria-label="…">…</svg><figcaption>…</figcaption></figure>`. Keep the viewBox 360 wide so that the text stays readable on a phone. Boxes: `<rect class="bx">`, plus `alt` (blue), `db` (green) or `warn` (yellow). Text: plain `<text>`, or `class="sm"` for the small second line. Arrows: `<path class="ln">` (add `dash` for a dashed line) with `marker-end` pointing to a `<marker>` whose id is unique on the page.
- **Wide table:** wrap it in `<div class="scroll-x">`.

For a module newly added to `study-notes/index.md` that isn't in this table, pick a new accent hex (dark-theme-friendly, medium-high lightness) and add a row here so future runs reuse it too.

## For a future run

1. Read `claude/daily-reading-generator.py` from this project and write it to a scratch working directory (it has no dependency on anything else in this project at runtime — it's a single self-contained Python file).
2. For each module, read that module's study notes for lecture content and its `wiki/examples/` lab write-ups (matched by Source Pattern) for lab content, then write a small file following the shape in `claude/example-template.py`: `MODULE`, `TITLE_FULL`, `SUB_LINE`, `ACCENT` (from the table above, or newly chosen for a new module) plus that day's fresh `NOTES_HTML` (3 lecture `<h2>` sections, plus a 4th lab `<h2>` section when lab material exists) and `QUESTIONS`, then call `build_page(...)` and write the result to an HTML file.
3. Write `NOTES_HTML` in point form by default (see the rule above) — short intro line plus a bulleted list of labelled sub-facts, not a dense multi-clause paragraph, for any explanation covering more than one sub-fact.
4. Before publishing, grep the content file's `QUESTIONS` block for stray HTML entities (`&[a-zA-Z#0-9]+;`) and replace any with the literal Unicode character — see the warning above. (`notes_html` can keep entities; `questions` text cannot.)
5. Before publishing, run the quiz-option numeric self-check on every question: `len(correct_option) - len(longest_distractor) > 15` must be false for all 20 questions per module, and the correct-answer letter should land close to 5/5/5/5 across A/B/C/D. Fix anything that fails by rewriting distractors (specific wrong detail, not filler) or lightly trimming the correct option — see the warning above. Do this by actually counting, not by skimming.
6. Publish that HTML file with the Artifact tool to the module's existing URL in `study-notes/log.md` (keeps the same bookmark-able link), or first-publish and record a new URL for any module newly added to the index.
7. If the generator or template itself needs further changes, update `claude/daily-reading-generator.py` (and the `claude/study-quiz-template-*` source files, if the change should also be reflected there) so later runs keep inheriting the improvement.
