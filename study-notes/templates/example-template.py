# Universal worked example for claude/daily-reading-generator.py — NOT tied
# to any specific module. Copy this pattern for any module/course: keep the
# shape, replace every piece of content.
#
#   MODULE, TITLE_FULL, SUB_LINE, ACCENT  — fill in once per module, then
#                                            reuse every day (stable).
#   NOTES_HTML, QUESTIONS                 — fresh content, written new each
#                                            run from that day's chosen topics.
#
# For this project's three live modules, their stable MODULE/TITLE_FULL/
# ACCENT values are listed in claude/daily-reading-template-notes.md — reuse
# those rather than re-deriving them; only build a NEW set like this one
# below if a module is added to study-notes/index.md that isn't there yet.

import sys
sys.path.insert(0, '.')
from gen import build_page

# --- stable per-module metadata --------------------------------------------
MODULE = "COURSE101"                       # short course code — used as the artifact kicker/title prefix
TITLE_FULL = "COURSE101 Example Topic Study & Quiz"   # full page title
SUB_LINE = "Topic one name &middot; Topic two name &middot; Topic three name"  # &middot;-joined subtopic list for the header

# Pick one accent hex per module (dark-theme-friendly, medium-high lightness
# so it reads on the #161826 background) and keep it stable across runs —
# it's what makes each module's pages visually distinct at a glance.
ACCENT = {
    'light': '#6d5ce8', 'bg_light': 'rgba(109, 92, 232, 0.10)',  # unused by the current dark-only generator but kept for the dict shape
    'dark': '#9b8dff', 'bg_dark': 'rgba(155, 141, 255, 0.16)',
}

# --- fresh content, written each run ----------------------------------------
# One <h2> per subtopic (build_page wraps each into the required
# <section class="topic" id="sec-N"> automatically — just write the heading
# and the content that follows it). Use:
#   .key                     — inline monospace chip for a short stat/value
#   .formula-block + .flabel — a standalone equation card
#   .frac > .num/.den        — a stacked fraction inside a formula block
#   .callout-warn/tip/example — a labelled callout div: a <span class="label">
#                              header, then the text in its own plain <span>.
#                              The page stacks them — the label sits on its
#                              own line and the text starts on the line below
#                              it — so a label can be as long as it needs to
#                              be (e.g. "Worked example — short title").
NOTES_HTML = '''<h2>Topic one name</h2>
<p>Open with the core idea in one or two sentences — what this subtopic is and why it matters.</p>
<div class="formula-block"><span class="flabel">Named law or formula</span>A = B &times; C</div>
<p>Explain each symbol, then work a concrete example using real numbers, calling out the result as a <span class="key">42%</span>-style chip.</p>
<ul>
<li><strong>First distinction</strong> &mdash; a short definition or contrast worth remembering.</li>
<li><strong>Second distinction</strong> &mdash; another, with a worked detail.</li>
</ul>
<div class="callout-example"><span class="label">&#9998; Worked example &mdash; short title</span><span>a concrete worked example with real numbers, ending in a checkable result.</span></div>
<div class="callout-warn"><span class="label">&#9888; Watch out</span><span>the most common mistake or misconception for this subtopic.</span></div>
<div class="callout-tip"><span class="label">&#128161; Mnemonic</span><span>a short phrase that makes the idea stick.</span></div>

<h2>Topic two name</h2>
<p>Introduce the second subtopic's core idea.</p>
<div class="formula-block">
<span class="flabel">A fraction-based formula</span>
X&nbsp;=&nbsp;<span class="frac"><span class="num">1</span><span class="den">Y</span></span>
&nbsp;&nbsp;&nbsp;&nbsp;
Z&nbsp;=&nbsp;<span class="frac"><span class="num">Y</span><span class="den">1&nbsp;&minus;&nbsp;Y</span></span>
</div>
<p>Explain how the two results relate, with a key numeric threshold called out as <span class="key">&lt; 1</span>.</p>
<div class="callout-warn"><span class="label">&#9888; Watch out</span><span>a condition under which this formula does not apply.</span></div>
<div class="callout-tip"><span class="label">&#128161; Mnemonic</span><span>a short phrase that makes the idea stick.</span></div>

<h2>Topic three name</h2>
<p>Introduce the third subtopic.</p>
<ol>
<li><strong>First step</strong> &mdash; short supporting detail.</li>
<li><strong>Second step</strong> &mdash; short supporting detail.</li>
<li><strong>Third step</strong> &mdash; short supporting detail.</li>
</ol>
<p>Close with the common mistake or misconception students should avoid for this subtopic.</p>
<div class="callout-warn"><span class="label">&#9888; Watch out</span><span>the common mistake for this subtopic.</span></div>
<div class="callout-tip"><span class="label">&#128161; Mnemonic</span><span>a short phrase that makes the idea stick.</span></div>'''

# ~20 questions, split evenly across however many <h2> sections NOTES_HTML
# has (the generator infers the split automatically — don't tag a section
# yourself). correct is the 0-based index into options.
QUESTIONS = [
    # Subtopic 1
    {"text": "A question testing the first subtopic's core idea.", "options": [
        "Option A", "Option B", "Option C", "Option D"], "correct": 1,
     "explanation": "Why option B is correct, in one sentence."},
    {"text": "Another question on subtopic 1.", "options": [
        "Option A", "Option B", "Option C", "Option D"], "correct": 2,
     "explanation": "Why option C is correct."},
    # ... repeat to ~7 questions for this subtopic ...

    # Subtopic 2
    {"text": "A question testing the second subtopic's core idea.", "options": [
        "Option A", "Option B", "Option C", "Option D"], "correct": 0,
     "explanation": "Why option A is correct."},
    # ... repeat to ~7 questions for this subtopic ...

    # Subtopic 3
    {"text": "A question testing the third subtopic's core idea.", "options": [
        "Option A", "Option B", "Option C", "Option D"], "correct": 3,
     "explanation": "Why option D is correct."},
    # ... repeat to ~6 questions for this subtopic ...
]

if __name__ == '__main__':
    page = build_page(MODULE, TITLE_FULL, SUB_LINE, NOTES_HTML, QUESTIONS, ACCENT)
    with open('course101_page.html', 'w', encoding='utf-8') as f:
        f.write(page)
    print('Wrote course101_page.html, len=', len(page), 'questions=', len(QUESTIONS))
