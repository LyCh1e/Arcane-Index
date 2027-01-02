#!/usr/bin/env python3
"""
Daily Reading page generator — built directly from the user-supplied plain
HTML/CSS/JS "Study & Quiz" template (nocturne.css + page.css + index.html +
app.js), not the earlier .dc.html/support.js version. That template has no
React/runtime dependency at all — it's already a self-contained static page
— so it's used here almost verbatim. The only change needed for the
Artifact tool (which only allows Google Fonts as an external host) is
swapping the Phosphor Icons web font for plain inline glyphs; everything
else (layout, scroll-spy nav, read-progress bar, segmented quiz progress,
per-question scoring, by-topic results, localStorage persistence) is the
user's own CSS/JS, copied in.

Public interface:
    build_page(module_code, title_full, sub_line, notes_html, questions, accent)

`notes_html` keeps the authoring format used throughout this project: a
run of `<h2>...</h2>` subtopic headings each followed by `<p>`/`<ul>`/`<ol>`
and the color-coded `.callout-warn` / `.callout-tip` / `.callout-example`,
`.formula-block` / `.frac`, and `.key` classes. Each `<h2>` is wrapped into
one `<section class="topic" id="sec-N">` block, matching the template's
required structure, and SECTIONS/QUESTIONS are generated for app.js from
the same data.
"""
import hashlib, html, json, re

MIN_READ_MINUTES = 10

# ---------------------------------------------------------------------------
# nocturne.css — verbatim from the user's upload (design-system tokens).
# ---------------------------------------------------------------------------
NOCTURNE_CSS = r'''
@import url('https://fonts.googleapis.com/css2?family=Inter:wght@400;500;600;700&display=swap');

:root {
  --color-bg: #161826;
  --color-surface: #232532;
  --color-text: #e9e9ed;
  --color-accent: #9184d9;
  --color-accent-2: #a7a1db;
  --color-divider: color-mix(in srgb, #e9e9ed 16%, transparent);

  --color-neutral-100: #f3f5fe;
  --color-neutral-200: #e4e7f5;
  --color-neutral-300: #cfd3e5;
  --color-neutral-400: #b2b6ca;
  --color-neutral-500: #9397ab;
  --color-neutral-600: #75798c;
  --color-neutral-700: #595d6c;
  --color-neutral-800: #3f424d;
  --color-neutral-900: #292b31;

  --color-accent-100: #f5f4ff;
  --color-accent-200: #e7e5fe;
  --color-accent-300: #d2cefd;
  --color-accent-400: #b5abfc;
  --color-accent-500: #968ae0;
  --color-accent-600: #796cbf;
  --color-accent-700: #5d5294;
  --color-accent-800: #423a6a;
  --color-accent-900: #2b2741;

  --font-heading: "Inter", system-ui, sans-serif;
  --font-heading-weight: 500;
  --font-body: "Inter", system-ui, sans-serif;

  --space-1: 2.8px; --space-2: 5.6px; --space-3: 8.4px; --space-4: 11.2px; --space-6: 16.8px; --space-8: 22.4px;
  --radius-sm: 4px; --radius-md: 8px; --radius-lg: 14px;
  --shadow-sm: 0 0 0 1px #3f424d;
  --shadow-md: 0 0 0 1px #595d6c, 0 6px 18px rgba(0,0,0,0.55);
  --shadow-lg: 0 0 0 1px #9397ab, 0 16px 40px rgba(0,0,0,0.65);
}
body { background: var(--color-bg); color: var(--color-text); font-family: var(--font-body); }
h1, h2, h3, h4 { font-family: var(--font-heading); font-weight: var(--font-heading-weight); }
*, *::before, *::after { box-sizing: border-box; }
body { margin: 0; font-size: 15px; line-height: 1.55; font-weight: 400; }
h1, h2, h3, h4, h5, h6 { font-family: var(--font-heading); font-weight: var(--font-heading-weight); line-height: 1.12; letter-spacing: -0.015em; margin: 0 0 var(--space-2); }
h1 { font-size: 42px; } h2 { font-size: 32px; } h3 { font-size: 25px; } h4 { font-size: 20px; } h5 { font-size: 16px; } h6 { font-size: 13px; letter-spacing: 0.08em; text-transform: uppercase; }
p { margin: 0 0 var(--space-3); }
a { color: var(--color-accent); text-underline-offset: 3px; }
:focus { outline: none; }
:focus-visible { outline: 2px solid var(--color-accent); outline-offset: 2px; }
::selection { background: color-mix(in srgb, var(--color-accent) 30%, transparent); }
.hr { height: 1px; border: 0; margin: var(--space-4) 0; background: linear-gradient(to right, transparent, var(--color-divider) 48px, var(--color-divider) calc(100% - 48px), transparent); }
.btn { display: inline-flex; align-items: center; justify-content: center; gap: 6px; cursor: pointer; text-decoration: none; font-family: var(--font-heading); font-weight: var(--font-heading-weight); font-size: 14px; line-height: 1.2; color: var(--color-text); background: transparent; border: 1px solid transparent; padding: var(--space-2) calc(var(--space-3) * 1.2); border-radius: var(--radius-md); font: inherit; }
.btn:disabled { opacity: 0.45; cursor: not-allowed; }
.btn-primary { color: var(--color-accent); border-color: var(--color-accent); }
.btn-primary:hover { background: color-mix(in srgb, var(--color-accent) 12%, transparent); }
.btn-primary:active { background: color-mix(in srgb, var(--color-accent) 22%, transparent); }
.btn-secondary { border-color: var(--color-divider); }
.btn-secondary:hover { background: color-mix(in srgb, var(--color-text) 7%, transparent); }
.btn-secondary:active { background: color-mix(in srgb, var(--color-text) 14%, transparent); }
.btn-ghost { color: var(--color-accent); padding-inline: var(--space-1); }
.btn-ghost:hover { background: color-mix(in srgb, var(--color-accent) 10%, transparent); }
.btn-ghost:active { background: color-mix(in srgb, var(--color-accent) 18%, transparent); }
.card { display: flex; flex-direction: column; gap: var(--space-2); padding: var(--space-3); border-radius: var(--radius-md); background: var(--color-surface); }
.card-kicker { font-size: 10px; letter-spacing: 0.1em; text-transform: uppercase; color: var(--color-accent); }
'''

# ---------------------------------------------------------------------------
# page.css — verbatim from the user's upload (page layout/components).
# ---------------------------------------------------------------------------
PAGE_CSS = r'''
html { scroll-behavior: smooth; }
body { margin: 0; background: var(--color-bg); color: var(--color-text); font-family: var(--font-body); -webkit-font-smoothing: antialiased; }
a { color: var(--color-accent-300); }
a:hover { color: var(--color-accent-200); }
:focus-visible { outline: 2px solid var(--color-accent); outline-offset: 2px; }

.page { min-height: 100vh; background: radial-gradient(120% 40% at 0% 0%, var(--color-neutral-900), transparent 70%); }
.wrap { max-width: 720px; margin: 0 auto; }

.topnav { position: sticky; top: 0; z-index: 5; background: color-mix(in srgb, var(--color-bg) 88%, transparent); backdrop-filter: blur(10px); -webkit-backdrop-filter: blur(10px); }
.topnav-inner { display: flex; align-items: center; gap: 4px; padding: 6px 12px 6px 20px; }
.brand { font-family: var(--font-heading); font-weight: 500; font-size: 15px; margin-right: auto; min-width: 0; line-height: 1.25; display: flex; flex-direction: column; }
.brand small { font-size: 12px; font-weight: 400; color: var(--color-neutral-300); white-space: nowrap; overflow: hidden; text-overflow: ellipsis; }
.navlink { min-height: 40px; font-size: 14px; padding: 0 10px; gap: 6px; color: var(--color-text); }
.navlink.is-active { color: var(--color-accent); }
.navlink .count { font-variant-numeric: tabular-nums; color: var(--color-neutral-300); font-size: 12px; }
.readbar { height: 2px; background: var(--color-neutral-800); }
.readbar > div { height: 100%; width: 0; background: var(--color-accent); box-shadow: 0 0 8px var(--color-accent); transition: width .1s linear; }

.intro { padding: 36px 20px 12px; display: flex; flex-direction: column; gap: 12px; }
.kicker { font-size: 11px; letter-spacing: .1em; text-transform: uppercase; color: var(--color-accent); }
h1 { margin: 0; font-family: var(--font-heading); font-weight: 500; font-size: 32px; line-height: 1.12; letter-spacing: -.02em; text-wrap: pretty; }
.lede { margin: 0; font-size: 16px; line-height: 1.55; color: var(--color-neutral-200); max-width: 56ch; text-wrap: pretty; }
.meta { display: flex; gap: 16px; flex-wrap: wrap; font-size: 13px; color: var(--color-neutral-300); padding-top: 4px; }
.meta span { display: flex; align-items: center; gap: 6px; }
.toc { display: flex; flex-direction: column; gap: 2px; padding-top: 12px; }
.toc .btn { justify-content: flex-start; min-height: 40px; font-size: 14px; color: var(--color-text); text-align: left; }
.toc .btn.skip { color: var(--color-accent); }
.toc .num { color: var(--color-accent); font-size: 12px; width: 20px; flex: none; text-align: left; }

.rule { height: 1px; margin: 0 20px; background: linear-gradient(90deg, transparent, var(--color-neutral-700) 48px, var(--color-neutral-700) calc(100% - 48px), transparent); }

.topic { padding: 28px 20px; display: flex; flex-direction: column; gap: 14px; scroll-margin-top: 56px; }
.topic-head { display: flex; align-items: baseline; gap: 12px; }
.topic-head .num { font-size: 12px; color: var(--color-accent); font-variant-numeric: tabular-nums; }
.topic h2 { margin: 0; font-family: var(--font-heading); font-weight: 500; font-size: 22px; line-height: 1.25; text-wrap: pretty; }
.topic p { margin: 0; font-size: 16px; line-height: 1.65; text-wrap: pretty; }
.topic ul, .topic ol { margin: 0; padding-left: 20px; display: flex; flex-direction: column; gap: 6px; font-size: 16px; line-height: 1.55; }
.topic li::marker { color: var(--color-accent); font-weight: 600; }
.topic strong { font-weight: 600; }
.term { color: var(--color-accent-200); background: var(--color-accent-900); padding: 1px 4px; border-radius: 3px; }
.block { padding: 16px; gap: 10px; box-shadow: var(--shadow-sm); }
.block p { font-size: 14px; line-height: 1.55; color: var(--color-neutral-200); }

.quiz { padding: 40px 20px 28px; display: flex; flex-direction: column; gap: 18px; scroll-margin-top: 52px; }
.quiz-head { display: flex; flex-direction: column; gap: 10px; }
.quiz h2 { margin: 0; font-family: var(--font-heading); font-weight: 500; font-size: 28px; line-height: 1.15; letter-spacing: -.01em; }
.quiz-intro { margin: 0; font-size: 15px; line-height: 1.55; color: var(--color-neutral-200); text-wrap: pretty; }
.segments { display: grid; gap: 3px; padding-top: 6px; max-width: 420px; }
.seg-btn { height: 6px; border: none; padding: 0; border-radius: 2px; background: var(--color-neutral-700); cursor: pointer; }
.seg-btn.is-picked { background: var(--color-accent); }
.seg-btn.is-right { background: var(--good); }
.seg-btn.is-wrong { background: var(--bad); }
.progress { font-size: 12px; color: var(--color-neutral-300); font-variant-numeric: tabular-nums; }
.lock { display: flex; align-items: center; gap: 10px; font-size: 14px; color: var(--color-neutral-200); }
.lock i { color: var(--color-accent); font-size: 18px; }
.qlist { display: flex; flex-direction: column; gap: 14px; transition: opacity .3s; }
.qlist.is-locked { opacity: .4; pointer-events: none; }
.qcard { padding: 18px 16px 14px; gap: 14px; box-shadow: var(--shadow-sm); scroll-margin-top: 64px; }
.qmeta { display: flex; align-items: baseline; gap: 10px; font-size: 12px; }
.qmeta .qn { color: var(--color-accent); font-variant-numeric: tabular-nums; }
.qmeta .qs { color: var(--color-neutral-300); }
.qtext { margin: 0; font-size: 17px; line-height: 1.4; font-weight: 500; text-wrap: pretty; }
.opts { display: flex; flex-direction: column; gap: 8px; }
.opt { display: flex; align-items: center; gap: 12px; width: 100%; text-align: left; padding: 10px 12px; min-height: 52px; border-radius: var(--radius-md); border: none; background: transparent; color: var(--color-text); font: inherit; font-size: 15px; line-height: 1.4; cursor: pointer; box-shadow: inset 0 0 0 1px var(--color-neutral-700); transition: box-shadow .15s, background .15s, opacity .2s; }
.opt:hover:not(:disabled) { box-shadow: inset 0 0 0 1px var(--color-accent); background: color-mix(in srgb, var(--color-accent) 7%, transparent); }
.opt:active:not(:disabled) { background: color-mix(in srgb, var(--color-accent) 16%, transparent); }
.opt:disabled { cursor: default; }
.opt .badge { width: 28px; height: 28px; flex: none; border-radius: 6px; display: grid; place-items: center; font-size: 12px; font-weight: 500; background: var(--color-neutral-800); color: var(--color-neutral-200); transition: background .15s; }
.opt .label { flex: 1; text-wrap: pretty; }
.opt i { font-size: 18px; font-style: normal; }
.opt.is-selected { box-shadow: inset 0 0 0 1px var(--color-accent); background: color-mix(in srgb, var(--color-accent) 12%, transparent); }
.opt.is-selected .badge { background: var(--color-accent-800); color: var(--color-accent-100); }
.opt.is-correct { box-shadow: inset 0 0 0 1px var(--good); background: color-mix(in oklch, var(--good) 12%, transparent); color: var(--good); }
.opt.is-correct .badge { background: var(--good); color: var(--color-bg); }
.opt.is-wrong { box-shadow: inset 0 0 0 1px var(--bad); background: color-mix(in oklch, var(--bad) 12%, transparent); color: var(--bad); }
.opt.is-wrong .badge { background: var(--bad); color: var(--color-bg); }
.opt.is-dim { opacity: .5; }
.feedback { display: flex; flex-direction: column; gap: 6px; padding-top: 4px; }
.feedback-title { display: flex; align-items: center; gap: 8px; font-size: 15px; font-weight: 500; }
.feedback-title.good { color: var(--good); }
.feedback-title.bad { color: var(--bad); }
.feedback-title i { font-style: normal; }
.feedback p { margin: 0; font-size: 14px; line-height: 1.55; color: var(--color-neutral-200); text-wrap: pretty; }
.feedback .btn { align-self: flex-start; font-size: 13px; margin-left: -4px; min-height: 36px; }
.pending { display: flex; align-items: center; gap: 10px; font-size: 14px; color: var(--color-neutral-300); padding: 4px 0; }
.wide-btn { width: 100%; min-height: 48px; font-size: 15px; }

.results { padding: 12px 20px 40px; display: flex; flex-direction: column; gap: 24px; scroll-margin-top: 52px; }
.results .rule { margin: 0; }
.score-line { display: flex; align-items: baseline; gap: 8px; }
.score { font-family: var(--font-heading); font-weight: 500; font-size: 64px; line-height: 1; letter-spacing: -.03em; font-variant-numeric: tabular-nums; }
.score-of { font-size: 22px; color: var(--color-neutral-400); }
.results h3 { margin: 0; font-family: var(--font-heading); font-weight: 500; font-size: 15px; color: var(--color-neutral-200); }
.byrow { display: grid; grid-template-columns: 150px minmax(0,1fr) 32px; align-items: center; gap: 12px; background: none; border: none; padding: 6px 0; color: var(--color-text); font: inherit; font-size: 14px; text-align: left; cursor: pointer; min-height: 36px; width: 100%; }
.byrow:hover span:first-child { color: var(--color-accent); }
.byrow .track { height: 4px; border-radius: 2px; background: var(--color-neutral-800); overflow: hidden; display: block; }
.byrow .fill { display: block; height: 100%; border-radius: 2px; background: var(--color-accent); }
.byrow .fill.full { background: var(--good); }
.byrow .sc { text-align: right; font-variant-numeric: tabular-nums; color: var(--color-neutral-300); font-size: 13px; }
.chips { display: flex; flex-wrap: wrap; gap: 8px; }
.chips .btn { min-height: 40px; font-size: 13px; font-variant-numeric: tabular-nums; }

footer { padding: 24px 20px 40px; display: flex; align-items: center; gap: 12px; font-size: 12px; color: var(--color-neutral-400); }
footer span { margin-right: auto; }
footer .btn { font-size: 12px; min-height: 36px; }

[hidden] { display: none !important; }

:root { --good: oklch(0.8 0.12 160); --bad: oklch(0.74 0.14 22); }
'''

# ---------------------------------------------------------------------------
# Extra CSS for this project's own content classes (color-coded callouts,
# formula/fraction blocks, key chips) — kept as separate classes from the
# template's own `.formula`/`.term` demo-widget styles so nothing collides.
# ---------------------------------------------------------------------------
EXTRA_CSS = '''
.key {
  color: color-mix(in srgb, var(--color-accent) 70%, white); background: color-mix(in srgb, var(--color-accent) 16%, transparent);
  font-family: ui-monospace, Menlo, monospace; font-weight: 600; font-size: 0.9em;
  padding: 1px 7px; border-radius: 5px; white-space: nowrap;
}
.topic sub, .topic sup { font-size: 0.68em; }
.key sub, .key sup { font-size: 0.74em; }

.formula-block {
  display: flex; flex-wrap: wrap; align-items: center; justify-content: center; gap: 12px;
  background: color-mix(in srgb, var(--color-accent) 10%, var(--color-surface)); border: 1px solid color-mix(in srgb, var(--color-accent) 35%, transparent);
  border-radius: var(--radius-md); padding: 12px 16px;
  font-family: ui-monospace, Menlo, monospace; font-size: 1.05rem; font-weight: 600;
  color: color-mix(in srgb, var(--color-accent) 75%, white); text-align: center; line-height: 1.35;
}
.formula-block .flabel {
  width: 100%; font-family: var(--font-heading); font-weight: 600; font-size: 0.72rem;
  text-transform: uppercase; letter-spacing: 0.05em; color: var(--color-neutral-300);
}
.formula-block sub, .formula-block sup { font-size: 0.62em; }
.frac { display: inline-flex; flex-direction: column; align-items: center; justify-content: center; vertical-align: middle; margin: 0 3px; line-height: 1.15; font-size: 0.92em; }
.frac .num { padding: 0 4px 2px; border-bottom: 1.6px solid currentColor; }
.frac .den { padding: 2px 4px 0; }

.topic table { width: 100%; border-collapse: collapse; margin: 2px 0; font-size: 0.9rem; }
.topic th, .topic td { border-bottom: 1px solid var(--color-divider); padding: 7px 8px; text-align: left; }
.topic th { color: var(--color-accent); font-weight: 600; }

.callout-warn, .callout-tip, .callout-example {
  display: flex; flex-direction: column; gap: 6px; padding: 11px 14px; border-left: 3px solid;
  border-radius: 0 var(--radius-md) var(--radius-md) 0; background: var(--color-surface);
  font-size: 0.9rem; line-height: 1.55;
}
.callout-warn .label, .callout-tip .label, .callout-example .label { font-weight: 700; display: block; }
.callout-warn { border-color: var(--warn); } .callout-warn .label, .callout-warn strong { color: var(--warn); }
.callout-tip { border-color: var(--tip); } .callout-tip .label, .callout-tip strong { color: var(--tip); }
.callout-example { border-color: var(--ex); } .callout-example .label, .callout-example strong { color: var(--ex); }
:root { --warn: #f0b429; --tip: #7dd3fc; --ex: #34d399; }

/* Code blocks, inline SVG diagrams and wide tables (added 2026-12-30 for INTERN).
   Markup: see "Code blocks and diagrams" in daily-reading-template-notes.md. */
.code { border-radius: var(--radius-md); background: #10121d; box-shadow: var(--shadow-sm); overflow: hidden; }
.code .code-title { display: block; padding: 7px 14px; font-size: 12px; color: var(--color-neutral-300); background: var(--color-surface); }
.code pre { margin: 0; padding: 12px 14px; overflow-x: auto; font-family: ui-monospace, Menlo, Consolas, monospace; font-size: 13px; line-height: 1.6; color: var(--color-neutral-200); tab-size: 2; }
.code .k { color: var(--color-accent-400); } .code .s { color: var(--ex); } .code .c { color: var(--color-neutral-500); }
.topic code { font-family: ui-monospace, Menlo, Consolas, monospace; font-size: 0.88em; color: var(--color-accent-200); overflow-wrap: anywhere; }
.diagram { margin: 0; padding: 14px 10px 12px; border-radius: var(--radius-md); background: var(--color-surface); box-shadow: var(--shadow-sm); }
.diagram svg { display: block; width: 100%; max-width: 460px; height: auto; margin: 0 auto; font-family: var(--font-body); }
.diagram figcaption { margin-top: 8px; font-size: 13px; line-height: 1.5; color: var(--color-neutral-300); text-align: center; }
.diagram .bx { fill: var(--color-bg); stroke: var(--color-accent-600); stroke-width: 1.3; }
.diagram .bx.alt { stroke: var(--tip); } .diagram .bx.db { stroke: var(--ex); } .diagram .bx.warn { stroke: var(--warn); }
.diagram text { fill: var(--color-text); font-size: 13px; text-anchor: middle; } .diagram .sm { fill: var(--color-neutral-300); font-size: 11.5px; }
.diagram .ln { stroke: var(--color-neutral-400); stroke-width: 1.4; fill: none; } .diagram .ln.dash { stroke-dasharray: 5 4; }
.scroll-x { overflow-x: auto; }
'''

# ---------------------------------------------------------------------------
# app.js — verbatim from the user's upload, with the CONFIG/SECTIONS/
# QUESTIONS block parameterized and Phosphor icon usage swapped for plain
# text glyphs (no external icon font).
# ---------------------------------------------------------------------------
APP_JS_BODY = r'''
(() => {
  const N = QUESTIONS.length;
  const KEY = 'studyquiz-' + CONFIG.courseCode + '-' + CONFIG.storageKey;
  const EACH = CONFIG.feedback !== 'end';
  const $ = (id) => document.getElementById(id);
  const esc = (s) => String(s).replace(/[&<>"]/g, (c) => ({ '&': '&amp;', '<': '&lt;', '>': '&gt;', '"': '&quot;' }[c]));

  let state = { answers: Array(N).fill(null), submitted: false, maxRead: 0 };
  try {
    const s = JSON.parse(localStorage.getItem(KEY));
    if (s && Array.isArray(s.answers) && s.answers.length === N) state = { ...state, ...s };
  } catch (e) {}
  const save = () => { try { localStorage.setItem(KEY, JSON.stringify(state)); } catch (e) {} };

  const scrollToId = (id) => {
    const el = $(id);
    if (el) window.scrollTo({ top: el.getBoundingClientRect().top + window.scrollY - 60, behavior: 'smooth' });
  };

  document.querySelectorAll('[data-course="code"]').forEach((el) => (el.textContent = CONFIG.courseCode));
  document.querySelectorAll('[data-course="name"]').forEach((el) => (el.textContent = CONFIG.courseName));
  document.title = CONFIG.courseCode + ' · Study & Quiz';
  $('meta-time').textContent = CONFIG.readTime;
  $('meta-topics').textContent = SECTIONS.length;
  $('meta-qs').textContent = N;
  $('quiz-count').textContent = N;
  $('score-of').textContent = N;
  $('quiz-intro').textContent = EACH
    ? 'Pick an answer to see whether you’re right and why. Your score appears at the bottom once all ' + N + ' are answered.'
    : 'Answer all ' + N + ', then submit at the bottom to see your score and explanations.';

  $('toc').innerHTML = SECTIONS.map((name, i) =>
    `<button class="btn btn-ghost" data-go="sec-${i + 1}"><span class="num">${String(i + 1).padStart(2, '0')}</span>${esc(name)}</button>`
  ).join('') + '<button class="btn btn-ghost skip" data-go="quiz"><span aria-hidden="true">↓</span>Skip to the quiz</button>';

  const segs = $('segments');
  segs.style.gridTemplateColumns = `repeat(${N}, minmax(0,1fr))`;
  segs.style.maxWidth = Math.min(420, N * 21) + 'px';
  segs.innerHTML = QUESTIONS.map((_, i) => `<button class="seg-btn" data-go="q-${i + 1}" aria-label="Go to question ${i + 1}"></button>`).join('');

  $('qlist').innerHTML = QUESTIONS.map((q, qi) => `
    <div class="card qcard" id="q-${qi + 1}">
      <div class="qmeta"><span class="qn">Q${qi + 1}</span><span class="qs">${esc(SECTIONS[q.s])}</span></div>
      <p class="qtext">${esc(q.q)}</p>
      <div class="opts">${q.o.map((o, i) => `
        <button class="opt" data-q="${qi}" data-o="${i}"><span class="badge">${'ABCDEFGH'[i]}</span><span class="label">${esc(o)}</span><i></i></button>`).join('')}
      </div>
      <div class="feedback" hidden>
        <div class="feedback-title"><i></i><span></span></div>
        <p>${esc(q.e)}</p>
        <button class="btn btn-ghost" data-go="sec-${q.s + 1}"><span aria-hidden="true">↩</span>Review “${esc(SECTIONS[q.s])}”</button>
      </div>
    </div>`).join('');

  function render() {
    const { answers, submitted } = state;
    const answered = answers.filter((a) => a !== null).length;
    const correct = answers.reduce((n, a, i) => n + (a === QUESTIONS[i].a ? 1 : 0), 0);
    const done = EACH ? answered === N : submitted;
    const left = N - answered;
    const locked = CONFIG.gateQuiz && state.maxRead < 0.98;

    $('nav-count').textContent = answered + '/' + N;
    $('progress').textContent = EACH ? `${answered} of ${N} answered · ${correct} correct` : `${answered} of ${N} answered`;
    $('lock').hidden = !locked;
    $('qlist').classList.toggle('is-locked', locked);

    QUESTIONS.forEach((q, qi) => {
      const card = $('q-' + (qi + 1));
      const chosen = answers[qi];
      const revealed = (EACH && chosen !== null) || submitted;
      card.querySelectorAll('.opt').forEach((btn, i) => {
        btn.className = 'opt';
        btn.disabled = revealed;
        const icon = btn.querySelector('i');
        icon.textContent = '';
        if (revealed) {
          if (i === q.a) { btn.classList.add('is-correct'); icon.textContent = '✓'; }
          else if (i === chosen) { btn.classList.add('is-wrong'); icon.textContent = '✕'; }
          else btn.classList.add('is-dim');
        } else if (i === chosen) btn.classList.add('is-selected');
      });
      const fb = card.querySelector('.feedback');
      fb.hidden = !revealed;
      if (revealed) {
        const right = chosen === q.a;
        const t = fb.querySelector('.feedback-title');
        t.className = 'feedback-title ' + (right ? 'good' : 'bad');
        t.querySelector('i').textContent = right ? '✓' : 'ℹ';
        t.querySelector('span').textContent = right ? 'Correct' : chosen === null ? 'Not answered' : 'Not quite';
      }
      const seg = segs.children[qi];
      seg.className = 'seg-btn';
      if (chosen !== null) seg.classList.add(EACH || submitted ? (chosen === q.a ? 'is-right' : 'is-wrong') : 'is-picked');
    });

    const submit = $('submit');
    submit.hidden = EACH || submitted;
    submit.querySelector('span').textContent = left === 0 ? 'Submit answers' : `Submit answers · ${left} unanswered`;
    const pending = $('pending');
    pending.hidden = !(EACH && !done);
    pending.querySelector('span').textContent = `${left} question${left === 1 ? '' : 's'} left — your score appears here when you’re done.`;

    $('results').hidden = !done;
    if (done) {
      const pct = N ? correct / N : 0;
      $('score').textContent = correct;
      $('verdict').textContent = pct >= 0.9 ? 'Excellent — you’ve got this down. Retake in a couple of days to lock it in.'
        : pct >= 0.7 ? 'Solid. A quick pass over the weaker topic below will close the gaps.'
        : pct >= 0.5 ? 'A good start. Rework the examples in the notes, then retake.'
        : 'Worth another read. Go through the notes again, then try again.';
      $('bytopic').innerHTML = SECTIONS.map((name, s) => {
        const idx = QUESTIONS.map((q, i) => (q.s === s ? i : -1)).filter((i) => i >= 0);
        const c = idx.filter((i) => answers[i] === QUESTIONS[i].a).length;
        const w = idx.length ? (c / idx.length) * 100 : 0;
        return `<button class="byrow" data-go="sec-${s + 1}"><span>${esc(name)}</span><span class="track"><span class="fill${idx.length && c === idx.length ? ' full' : ''}" style="width:${w}%"></span></span><span class="sc">${c}/${idx.length}</span></button>`;
      }).join('');
      const missed = QUESTIONS.map((q, i) => (answers[i] !== q.a ? i : -1)).filter((i) => i >= 0);
      $('missed-wrap').hidden = missed.length === 0;
      $('missed-count').textContent = missed.length;
      $('missed').innerHTML = missed.map((i) => `<button class="btn btn-secondary" data-go="q-${i + 1}">Q${i + 1}</button>`).join('');
    }
  }

  function onScroll() {
    const h = document.documentElement.scrollHeight - window.innerHeight;
    const pct = h > 4 ? Math.min(1, window.scrollY / h) : 1;
    $('readbar').style.width = (pct * 100).toFixed(1) + '%';
    const quiz = $('quiz');
    const inQuiz = quiz.getBoundingClientRect().top < 160;
    $('nav-notes').classList.toggle('is-active', !inQuiz && $('sec-1').getBoundingClientRect().top < 160);
    $('nav-quiz').classList.toggle('is-active', inQuiz);
    const notesRead = Math.min(1, (window.scrollY + window.innerHeight) / (quiz.offsetTop + 120));
    if (notesRead > state.maxRead) {
      const wasLocked = CONFIG.gateQuiz && state.maxRead < 0.98;
      state.maxRead = notesRead;
      save();
      if (wasLocked && state.maxRead >= 0.98) render();
    }
  }

  document.addEventListener('click', (e) => {
    const opt = e.target.closest('.opt');
    if (opt && !opt.disabled) {
      const qi = +opt.dataset.q;
      state.answers[qi] = +opt.dataset.o;
      save(); render();
      return;
    }
    const go = e.target.closest('[data-go]');
    if (go) scrollToId(go.dataset.go);
  });
  $('nav-notes').addEventListener('click', () => scrollToId('sec-1'));
  $('nav-quiz').addEventListener('click', () => scrollToId('quiz'));
  $('to-top').addEventListener('click', () => window.scrollTo({ top: 0, behavior: 'smooth' }));
  $('submit').addEventListener('click', () => { state.submitted = true; save(); render(); setTimeout(() => scrollToId('results'), 50); });
  $('retake').addEventListener('click', () => { state.answers = Array(N).fill(null); state.submitted = false; save(); render(); scrollToId('quiz'); });
  window.addEventListener('scroll', onScroll, { passive: true });
  window.addEventListener('resize', onScroll);

  render();
  onScroll();
})();
'''

def esc(s):
    return html.escape(s, quote=True)

def _accent_ramp_css(hex_color):
    """Approximate the 100..900 accent tint/shade ramp the template's CSS
    expects, derived from a single module accent color via color-mix()."""
    return f'''
:root {{
  --color-accent: {hex_color};
  --color-accent-100: color-mix(in srgb, {hex_color} 12%, white);
  --color-accent-200: color-mix(in srgb, {hex_color} 28%, white);
  --color-accent-300: color-mix(in srgb, {hex_color} 45%, white);
  --color-accent-400: color-mix(in srgb, {hex_color} 65%, white);
  --color-accent-500: {hex_color};
  --color-accent-600: color-mix(in srgb, {hex_color} 82%, black);
  --color-accent-700: color-mix(in srgb, {hex_color} 65%, black);
  --color-accent-800: color-mix(in srgb, {hex_color} 50%, black);
  --color-accent-900: color-mix(in srgb, {hex_color} 28%, black);
}}
'''

def build_page(module_code, title_full, sub_line, notes_html, questions, accent):
    total = len(questions)

    # Pull <h2> subtopic titles out of notes_html, wrap each into the
    # template's required <section class="topic" id="sec-N"> block, and
    # tag each question with its (positional) section index.
    h2_raw = re.findall(r'<h2[^>]*>(.*?)</h2>', notes_html, re.S)
    section_titles = [html.unescape(re.sub(r'<[^>]+>', '', h)).strip() for h in h2_raw]
    n_sections = len(section_titles) or 1

    counter = [0]
    def _tag_h2(m):
        counter[0] += 1
        return f'<h2 id="__sec_{counter[0]}__">{m.group(1)}</h2>'
    notes_html_tagged = re.sub(r'<h2[^>]*>(.*?)</h2>', _tag_h2, notes_html, flags=re.S)
    parts = re.split(r'(?=<h2 id="__sec_\d+__">)', notes_html_tagged)
    sections_html = ''
    n = 0
    for part in parts:
        if not part.strip():
            continue
        m = re.match(r'<h2 id="__sec_(\d+)__">(.*?)</h2>(.*)', part, re.S)
        if not m:
            continue
        n += 1
        _, heading, rest = m.groups()
        sections_html += (f'<section class="topic" id="sec-{n}">'
                           f'<div class="topic-head"><span class="num">{n:02d}</span><h2>{heading}</h2></div>'
                           f'{rest}</section>\n<div class="rule"></div>\n')

    base, rem = divmod(total, n_sections)
    sizes = [base + (1 if i < rem else 0) for i in range(n_sections)]
    section_of = []
    for si, sz in enumerate(sizes):
        section_of += [si] * sz
    while len(section_of) < total:
        section_of.append(n_sections - 1)

    plain_text = re.sub(r'<[^>]+>', ' ', notes_html)
    word_count = len(plain_text.split())
    read_minutes = max(MIN_READ_MINUTES, round(word_count / 200))

    content_hash = hashlib.md5('|'.join(q['text'] for q in questions).encode('utf-8')).hexdigest()[:8]

    questions_js = [
        {'s': section_of[i], 'q': q['text'], 'o': q['options'], 'a': q['correct'], 'e': q['explanation']}
        for i, q in enumerate(questions)
    ]

    config_block = (
        'const CONFIG = ' + json.dumps({
            'courseCode': module_code,
            'courseName': title_full,
            'readTime': read_minutes,
            'storageKey': content_hash,
            'feedback': 'each',
            'gateQuiz': False,
        }, indent=2) + ';\n'
        'const SECTIONS = ' + json.dumps(section_titles) + ';\n'
        'const QUESTIONS = ' + json.dumps(questions_js, indent=2) + ';\n'
    ).replace('</', '<\\/')

    css = NOCTURNE_CSS + '\n' + PAGE_CSS + '\n' + _accent_ramp_css(accent['dark']) + '\n' + EXTRA_CSS
    script = config_block + APP_JS_BODY

    page = f'''<title>{esc(title_full)}</title>
<style>
{css}
</style>

<div class="page">
  <nav class="topnav">
    <div class="wrap topnav-inner">
      <span class="brand"><span data-course="code"></span><small data-course="name"></small></span>
      <button class="btn btn-ghost navlink" id="nav-notes">Notes</button>
      <button class="btn btn-ghost navlink" id="nav-quiz">Quiz <span class="count" id="nav-count"></span></button>
    </div>
    <div class="readbar"><div id="readbar"></div></div>
  </nav>

  <main class="wrap">
    <header class="intro">
      <span class="kicker"><span data-course="name"></span> &middot; Study &amp; Quiz</span>
      <h1>{esc(title_full)}</h1>
      <p class="lede">{sub_line}</p>
      <div class="meta">
        <span><span aria-hidden="true">&#9201;</span><span id="meta-time"></span> min read</span>
        <span><span aria-hidden="true">&#128209;</span><span id="meta-topics"></span> topics</span>
        <span><span aria-hidden="true">&#10067;</span><span id="meta-qs"></span> questions</span>
      </div>
      <div class="toc" id="toc"></div>
    </header>
    <div class="rule" style="margin-top:12px"></div>

{sections_html}

    <section class="quiz" id="quiz">
      <div class="quiz-head">
        <span class="kicker">Check your understanding</span>
        <h2>Quiz &middot; <span id="quiz-count"></span> questions</h2>
        <p class="quiz-intro" id="quiz-intro"></p>
        <div class="segments" id="segments"></div>
        <span class="progress" id="progress"></span>
      </div>
      <div class="lock" id="lock" hidden><span aria-hidden="true">&#128274;</span>Finish reading the notes above to unlock the quiz.</div>
      <div class="qlist" id="qlist"></div>
      <button class="btn btn-primary wide-btn" id="submit" hidden><span aria-hidden="true">&#10003;</span><span></span></button>
      <div class="pending" id="pending" hidden><span aria-hidden="true" style="font-size:18px">&#8987;</span><span></span></div>
    </section>

    <section class="results" id="results" hidden>
      <div class="rule"></div>
      <div style="display:flex;flex-direction:column;gap:10px">
        <span class="kicker">Your result</span>
        <div class="score-line"><span class="score" id="score"></span><span class="score-of">/ <span id="score-of"></span></span></div>
        <p class="lede" id="verdict"></p>
      </div>
      <div style="display:flex;flex-direction:column;gap:6px">
        <h3 style="margin-bottom:4px">By topic</h3>
        <div id="bytopic"></div>
      </div>
      <div id="missed-wrap" style="display:flex;flex-direction:column;gap:10px">
        <h3>Review missed &middot; <span id="missed-count"></span></h3>
        <div class="chips" id="missed"></div>
      </div>
      <button class="btn btn-primary wide-btn" id="retake"><span aria-hidden="true">&#8635;</span>Retake quiz</button>
    </section>

    <footer>
      <span><span data-course="code"></span> <span data-course="name"></span></span>
      <button class="btn btn-ghost" id="to-top"><span aria-hidden="true">&#8593;</span>Top</button>
    </footer>
  </main>
</div>

<script>
{script}
</script>
'''
    return page

if __name__ == '__main__':
    pass
