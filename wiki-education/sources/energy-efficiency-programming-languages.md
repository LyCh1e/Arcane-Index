---
type: source
status: ingested
address: c-000205
title: "Speed and Energy Use of Programming Languages (Pereira et al.; van Kempen et al.)"
source_type: paper
author: Nicolas van Kempen, Hyuk-Je Kwon, Dung Tuan Nguyen, Emery D. Berger
date_published: 2024-10
date_ingested: 2026-12-17
created: 2026-12-17
updated: 2026-12-17
domain: computer-science
url: https://arxiv.org/abs/2410.05460
confidence: high
key_claims:
  - The widely quoted energy ranking compares implementations, not languages
  - With the number of active cores fixed, energy is proportional to execution time
  - Language choice has no significant effect on energy beyond its effect on run time
tags: [source, programming-languages, performance, energy, autoresearch]
related:
  - "[[programming-language-classification]]"
  - "[[performance-engineering]]"
---

# Speed and Energy Use of Programming Languages

**Type:** arXiv paper, *It's Not Easy Being Green*, which re-examines the earlier rankings by Pereira et al. (2017 and 2021).

## The Earlier Figures, Relative to C

| Language | Time | Energy |
|---|---|---|
| C | 1.00 | 1.00 |
| Rust | 1.04 | 1.03 |
| C++ | 1.56 | 1.34 |
| Java | 1.89 | 1.98 |
| Go | 2.83 | 3.23 |
| C# | 3.14 | 3.14 |
| JavaScript | 6.52 | 4.45 |
| PHP | 27.64 | 29.30 |
| TypeScript | 46.20 | 21.50 |
| Python | 71.90 | 75.88 |
| Lua | 82.91 | 45.98 |

## Why the Table Misleads

- **C++ appears slower than C because of one benchmark.** The two regular-expression programs use different libraries.
- **TypeScript appears seven times slower than JavaScript**, although TypeScript compiles to JavaScript. The main cause is that one TypeScript program is sequential while its JavaScript counterpart uses about 28 cores.
- **The programs are small benchmarks.** Just-in-time warm-up and garbage collection weigh more heavily in them than in long-running services.

## Conclusion

A language and its implementation are separate things: CPython and PyPy both run Python. To save energy, reduce execution time. The table supports broad groups (compiled, managed, interpreted) and not fine distinctions between neighbours.
