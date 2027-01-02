---
type: example
title: "INF2009 Lecture Case Studies — Worked Answers (Weeks 1 to 5)"
address: c-000293
domain: embedded-systems
course: INF2009
status: established
created: 2027-01-02
updated: 2027-01-02
tags: [example, inf2009, edge-computing, case-study, worked-examples, exam-prep]
---

# INF2009 Lecture Case Studies — Worked Answers

The in-class questions from Weeks 1 to 5, with the official answers and the reason each other option fails. The answers are the lecturer's. The reasoning about the wrong options was added here unless marked *(lecture)*.

> [!note] These are lecture case studies, not lab exercises.

---

## Week 1 — Smart retail

A shopper with a loyalty app enters a supermarket. Cameras and sensors find the aisle, and a promotion should arrive at once.

**Q1. Which layer analyses the location and triggers the coupon?** → **Edge layer (the in-store server).**

| Option | Why not |
|---|---|
| Device (phone) | It does not hold the store's sensor data |
| Cloud | The round trip is too slow, and the decision is local |
| Network (Wi-Fi router) | It carries data; it is not one of the three architectural layers |

**Q2. What is the main advantage of the in-store server?** → **It processes both location *and* preferences with minimal latency before delivering the offer.**

The other options either leave out one of the two inputs or move it to the customer's device. Read each option for *both* inputs and *where* they are processed.

Concept: [[edge-computing-fundamentals]].

---

## Week 2 — Siren detector

A vehicle must recognise an emergency siren among horns and music, with or without the internet.

**Q1. Which feature separates a siren from a horn over time?** → **Spectral centroid.** The siren's pitch rises and falls, so its centre of gravity moves *(lecture)*. A horn's stays still.

| Option | Why not |
|---|---|
| RMS energy | Both sounds are loud |
| Zero-crossing rate | It relates roughly to pitch but is sensitive to street noise |

**Q2. What matters most?** → **Low latency and accuracy, above everything else.** The decision must be instant and correct *(lecture)*. Cloud processing is too slow, and a vehicle has enough power for low consumption to come second.

Concept: [[audio-feature-extraction]].

---

## Week 3 — Smart camera

The first model is 98% accurate but 500 MB and too slow for a low-power chip.

**Q1. What is the first and most effective way to cut its size?** → **Pruning.** Large models are over-parameterised, so many weights can go.

| Option | Why not first |
|---|---|
| Quantisation-aware training | FP32 to INT8 gives at most about 4 times less storage |
| Knowledge distillation | Needs a new student model to be designed and trained |

**Q2. The pruned model is 50 MB and fast, but accuracy fell to 92%. What next?** → **Fine-tune.** Pruning again would lower accuracy further, and quantisation does not restore it.

**Check the numbers:** $500 \to 50$ MB is a 90% reduction. In the Week 3 chart, iterative pruning with retraining loses almost nothing at about 90%, while a single pass with retraining loses roughly 1.6–1.8 points. A careful cycle is therefore a realistic way to recover much of the lost accuracy.

If quantised to INT8 afterwards, 50 MB of FP32 weights would become about 12.5 MB.

Concepts: [[model-pruning-and-distillation]], [[model-quantisation]].

---

## Week 4 — Smart stadium

An app gives 55,000 fans instant replays from edge servers in the stadium.

**Q1. Thousands want the same goal replay. Which strategy?** → **Popularity-based.** The item in demand is already known, so no prediction is needed *(lecture)*.

**Q2. Highlights are pre-loaded onto phones at half-time. Which strategy?** → **Predictive.** The app acts before requests arrive, when popularity is unknown *(lecture)*.

**Rule:** requests already observed → popularity. No requests yet → predictive.

Concept: [[edge-caching]].

## Week 4 — Robot stopping distance

A robot moves at 2 m/s and the command arrives 100 ms late.

$$d = v\,t = 2 \times 0.1 = 0.2 \text{ m} = 20 \text{ cm}$$

Concept: [[computation-offloading]].

## Week 4 — Multiplayer mobile game

**Binary or partial offloading?** → **Either, if justified** by (1) whether the tasks can be separated and (2) the energy the phone can afford *(lecture)*.

A strong answer: *partial*. Keep the interface and input on the phone so that touch feels immediate, and offload physics and enemy AI to the edge. The edge server is also a natural place to keep one shared game state for all players. Choose *binary* if the engine cannot be divided.

---

## Week 5 — The lagging factory camera

`analyze_frame()` misses defects and the device overheats.

| Step | Question | Tool | Why not the others |
|---|---|---|---|
| 1 | Is the function really slow? | `time.perf_counter()` | `ping3` tests the network; `line_profiler` is too detailed for a baseline |
| 2 | Which inner function is the bottleneck? | `cProfile` | Scapy tests the network; rewriting first is guessing |
| 3 | `expensive_filter()` takes 90%. Which line? | `line_profiler` | `perf_counter()` gives one total, not a line |

**How much could it help?** If 90% of the time is in one function, removing it entirely gives at most $1/(1 - 0.9) = 10$ times speed-up. Making it 5 times faster gives $1/(0.1 + 0.9/5) \approx 3.6$ times. This is Amdahl's law, added here.

Concepts: [[edge-performance-monitoring]], [[python-profiling]].

---

## The pattern behind the answers

1. **Urgent and local** → edge, or the device itself.
2. **Feature** → pick the one that *changes* between the classes you must separate.
3. **Compression** → prune, fine-tune, then quantise.
4. **Caching** → known demand: popularity; future demand: predictive.
5. **Performance** → from coarse to fine: total, function, line.

---

## Connections

- Sources: [[inf2009-eca-w1-introduction-to-edge-computing]], [[inf2009-eca-w2-multimedia-inference]], [[inf2009-eca-w3-deep-learning-at-the-edge]], [[inf2009-eca-w4-caching-and-offloading]], [[inf2009-eca-w5-performance-monitoring]]
- Exam notes: [[INF2009 - Edge Computing and Analytics Exam Notes]]
