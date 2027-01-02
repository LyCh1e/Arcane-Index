/* ============ EDIT THIS ============ */
const CONFIG = {
  courseCode: 'COURSE101',
  courseName: 'Course name',
  readTime: 7,              // minutes
  storageKey: 'day1',       // change per topic so saved answers don't carry over
  feedback: 'each',         // 'each' = show answer after each question, 'end' = submit at the end
  gateQuiz: false,          // true = quiz locked until notes are scrolled through
};

// One entry per <section class="topic" id="sec-N"> in index.html, in order.
const SECTIONS = ['Topic one', 'Topic two', 'Topic three'];

// s = section index (0-based), o = options, a = index of correct option, e = explanation
const QUESTIONS = [
  { s: 0, q: 'Question 1 — replace with your question.', o: ['Option A', 'Option B', 'Option C', 'Option D'], a: 1, e: 'Explain why B is correct.' },
  { s: 0, q: 'Question 2 — replace with your question.', o: ['Option A', 'Option B', 'Option C', 'Option D'], a: 2, e: 'Explain why C is correct.' },
  { s: 0, q: 'Question 3 — replace with your question.', o: ['Option A', 'Option B', 'Option C', 'Option D'], a: 0, e: 'Explain why A is correct.' },
  { s: 0, q: 'Question 4 — replace with your question.', o: ['Option A', 'Option B', 'Option C', 'Option D'], a: 3, e: 'Explain why D is correct.' },
  { s: 0, q: 'Question 5 — replace with your question.', o: ['Option A', 'Option B', 'Option C', 'Option D'], a: 1, e: 'Explain why B is correct.' },
  { s: 0, q: 'Question 6 — replace with your question.', o: ['Option A', 'Option B', 'Option C', 'Option D'], a: 2, e: 'Explain why C is correct.' },
  { s: 0, q: 'Question 7 — replace with your question.', o: ['Option A', 'Option B', 'Option C', 'Option D'], a: 0, e: 'Explain why A is correct.' },
  { s: 1, q: 'Question 8 — replace with your question.', o: ['Option A', 'Option B', 'Option C', 'Option D'], a: 1, e: 'Explain why B is correct.' },
  { s: 1, q: 'Question 9 — replace with your question.', o: ['Option A', 'Option B', 'Option C', 'Option D'], a: 3, e: 'Explain why D is correct.' },
  { s: 1, q: 'Question 10 — replace with your question.', o: ['Option A', 'Option B', 'Option C', 'Option D'], a: 2, e: 'Explain why C is correct.' },
  { s: 1, q: 'Question 11 — replace with your question.', o: ['Option A', 'Option B', 'Option C', 'Option D'], a: 0, e: 'Explain why A is correct.' },
  { s: 1, q: 'Question 12 — replace with your question.', o: ['Option A', 'Option B', 'Option C', 'Option D'], a: 1, e: 'Explain why B is correct.' },
  { s: 1, q: 'Question 13 — replace with your question.', o: ['Option A', 'Option B', 'Option C', 'Option D'], a: 3, e: 'Explain why D is correct.' },
  { s: 1, q: 'Question 14 — replace with your question.', o: ['Option A', 'Option B', 'Option C', 'Option D'], a: 2, e: 'Explain why C is correct.' },
  { s: 2, q: 'Question 15 — replace with your question.', o: ['Option A', 'Option B', 'Option C', 'Option D'], a: 0, e: 'Explain why A is correct.' },
  { s: 2, q: 'Question 16 — replace with your question.', o: ['Option A', 'Option B', 'Option C', 'Option D'], a: 1, e: 'Explain why B is correct.' },
  { s: 2, q: 'Question 17 — replace with your question.', o: ['Option A', 'Option B', 'Option C', 'Option D'], a: 2, e: 'Explain why C is correct.' },
  { s: 2, q: 'Question 18 — replace with your question.', o: ['Option A', 'Option B', 'Option C', 'Option D'], a: 3, e: 'Explain why D is correct.' },
  { s: 2, q: 'Question 19 — replace with your question.', o: ['Option A', 'Option B', 'Option C', 'Option D'], a: 0, e: 'Explain why A is correct.' },
  { s: 2, q: 'Question 20 — replace with your question.', o: ['Option A', 'Option B', 'Option C', 'Option D'], a: 1, e: 'Explain why B is correct.' },
];
/* =================================== */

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

  // static bits
  document.querySelectorAll('[data-course="code"]').forEach((el) => (el.textContent = CONFIG.courseCode));
  document.querySelectorAll('[data-course="name"]').forEach((el) => (el.textContent = CONFIG.courseName));
  document.title = CONFIG.courseCode + ' · Study & Quiz';
  $('meta-time').textContent = CONFIG.readTime;
  $('meta-topics').textContent = SECTIONS.length;
  $('meta-qs').textContent = N;
  $('quiz-count').textContent = N;
  $('score-of').textContent = N;
  $('quiz-intro').textContent = EACH
    ? 'Pick an answer to see whether you\u2019re right and why. Your score appears at the bottom once all ' + N + ' are answered.'
    : 'Answer all ' + N + ', then submit at the bottom to see your score and explanations.';

  $('toc').innerHTML = SECTIONS.map((name, i) =>
    `<button class="btn btn-ghost" data-go="sec-${i + 1}"><span class="num">${String(i + 1).padStart(2, '0')}</span>${esc(name)}</button>`
  ).join('') + '<button class="btn btn-ghost skip" data-go="quiz"><i class="ph ph-arrow-down" style="width:20px"></i>Skip to the quiz</button>';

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
        <button class="btn btn-ghost" data-go="sec-${q.s + 1}"><i class="ph ph-arrow-bend-up-left"></i>Review \u201c${esc(SECTIONS[q.s])}\u201d</button>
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
        icon.className = '';
        if (revealed) {
          if (i === q.a) { btn.classList.add('is-correct'); icon.className = 'ph ph-check-circle'; }
          else if (i === chosen) { btn.classList.add('is-wrong'); icon.className = 'ph ph-x-circle'; }
          else btn.classList.add('is-dim');
        } else if (i === chosen) btn.classList.add('is-selected');
      });
      const fb = card.querySelector('.feedback');
      fb.hidden = !revealed;
      if (revealed) {
        const right = chosen === q.a;
        const t = fb.querySelector('.feedback-title');
        t.className = 'feedback-title ' + (right ? 'good' : 'bad');
        t.querySelector('i').className = right ? 'ph ph-check-circle' : 'ph ph-info';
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
    pending.querySelector('span').textContent = `${left} question${left === 1 ? '' : 's'} left — your score appears here when you\u2019re done.`;

    $('results').hidden = !done;
    if (done) {
      const pct = N ? correct / N : 0;
      $('score').textContent = correct;
      $('verdict').textContent = pct >= 0.9 ? 'Excellent — you\u2019ve got this down. Retake in a couple of days to lock it in.'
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
