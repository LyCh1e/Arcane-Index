---
type: source
title: "INF2009 ECA — W5: Performance Monitoring Tools for Edge Analytics"
address: c-000283
domain: embedded-systems
source-type: lecture-slides
course: INF2009
status: ingested
created: 2027-01-02
updated: 2027-01-02
tags: [inf2009, lecture, edge-computing, profiling, latency, energy, scapy, codecarbon, rapl]
---

# Source: INF2009 Week 5 — Performance Monitoring Tools for Edge Analytics

**File:** `raw/INF2009 Edge Computing and Analytics - Week 5 - Performance Monitoring Tools for Edge Analytics.md`
**Presenter:** Asst Prof. Tan Zheng Hui Ernest, Singapore Institute of Technology
**Type:** 35-slide lecture deck (Rev 2.1, AY26/27 Trimester 2)
**Concept pages:** [[edge-performance-monitoring]] · related: [[python-profiling]]

> [!key-insight] Always measure, do not guess
> Three quantities matter: communications latency, computing latency and energy. Each has a quick tool and a precise one.

---

## Summary

- **Communications latency:** `ping3` for a simple round-trip time; Scapy for a chosen protocol or one-way delay.
- **Computing latency:** `time.perf_counter()` for a baseline, `cProfile` for the slowest function, `line_profiler` for the slowest line, `timeit` for small snippets.
- **Energy:** CodeCarbon for a high-level estimate; pyRAPL for hardware readings on a supported CPU under Linux.
- **Workflow:** profile, identify the top one to three functions, then analyse the lines.
- **Performance triangle:** low latency, low energy and high accuracy compete with one another.

## Slide guide

| Slide | Topic | Key content |
|---|---|---|
| 1–4 | Title, agenda, need, three quantities | Autonomous vehicle example |
| 5 | Communications latency | Transmission, queuing and processing delay; reliability and jitter |
| 6–10 | `ping3` and Scapy | ICMP echo; custom packets; when to use each |
| 11 | Computing latency | Algorithm, hardware, software; 30 FPS needs under 33 ms |
| 12–16 | `perf_counter`, `timeit`, `line_profiler` | Code and example output |
| 17–19 | `cProfile` | Column meanings; `tottime` against `cumtime` |
| 20 | Workflow | Profile → identify → analyse |
| 21–27 | Lagging factory camera case study | `perf_counter` → `cProfile` → `line_profiler` |
| 28–31 | CodeCarbon and pyRAPL | Estimate against hardware measurement |
| 32 | Demo | Web application |
| 33 | Performance triangle | Accurate model against simple model |
| 34–35 | Summary | AI for performance, TinyML, green computing |

## Notes

- Slide 20 writes `time.per_counter()`; the function is `time.perf_counter()`.
- Slide 11 says an O(n²) algorithm is "always" slower than O(n log n). This holds only for large enough inputs; see [[hybrid-sorting-algorithms]].
- Slide 5 lists transmission, queuing and processing delay but leaves out **propagation delay**, the speed-of-light limit that Week 1 uses to argue against a distant cloud.

> [!contradiction] `cProfile` percall: the lecture and [[python-profiling]] differ
> Slide 19 gives the second percall as cumtime / **ncalls**. [[python-profiling]] gives cumtime / **primitive calls**, which excludes recursive calls. The two agree unless the function is recursive.
