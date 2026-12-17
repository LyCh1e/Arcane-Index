---
type: synthesis
title: "Research: Programming Languages"
address: c-000215
domain: programming-fundamentals
created: 2026-12-17
updated: 2026-12-17
tags:
  - research
  - programming-languages
  - programming-fundamentals
status: developing
related:
  - "[[programming-language-classification]]"
  - "[[choosing-a-programming-language]]"
  - "[[systems-programming-languages]]"
  - "[[application-and-mobile-languages]]"
  - "[[scripting-and-web-languages]]"
  - "[[functional-programming-languages]]"
  - "[[data-scientific-and-domain-languages]]"
sources:
  - "[[stack-overflow-developer-survey-2026]]"
  - "[[tiobe-index-december-2026]]"
  - "[[github-octoverse-2026]]"
  - "[[memory-safe-roadmaps-2023]]"
  - "[[energy-efficiency-programming-languages]]"
  - "[[programming-languages-code-quality-studies]]"
  - "[[programming-language-reference-digest-2026]]"
---

# Research: Programming Languages

## Overview

This research compares the strengths, weaknesses and main uses of 47 programming languages, grouped into five families. Hundreds more exist, so the set covers the languages a working developer is likely to meet. Each language trades speed, safety, simplicity and ecosystem against one another, and the platform often decides the choice.

## The Most Used Languages at a Glance

| Language | Best at | Main weakness | Details |
|---|---|---|---|
| Python | Data, machine learning, automation | Slow execution | [[scripting-and-web-languages]] |
| JavaScript | Anything in a browser | Loose typing | [[scripting-and-web-languages]] |
| TypeScript | Large web projects | Extra build step | [[scripting-and-web-languages]] |
| SQL | Relational data | Not general-purpose | [[data-scientific-and-domain-languages]] |
| Java | Enterprise back ends | Verbose | [[application-and-mobile-languages]] |
| C# | .NET systems and Unity games | Microsoft-centred | [[application-and-mobile-languages]] |
| Go | Cloud services | Few abstractions | [[application-and-mobile-languages]] |
| C | Firmware and kernels | No memory safety | [[systems-programming-languages]] |
| C++ | Games and high-performance software | Complexity | [[systems-programming-languages]] |
| Rust | Safe, fast native code | Steep learning curve | [[systems-programming-languages]] |
| Kotlin | Android apps | Small outside the JVM | [[application-and-mobile-languages]] |
| Swift | Apple apps | Tied to Apple platforms | [[application-and-mobile-languages]] |
| PHP | Websites | Inconsistent library | [[scripting-and-web-languages]] |

## Key Findings

- JavaScript is the most used language in the 2026 survey at 62.0%; SQL and Python follow at about 58% (Source: [[stack-overflow-developer-survey-2026]]). Confidence: high.
- Python leads TIOBE at 22.49%, and Rust reaches a record ninth place (Source: [[tiobe-index-december-2026]]). Confidence: medium, secondary reports.
- TypeScript leads GitHub by monthly contributors (Source: [[github-octoverse-2026]]). Confidence: medium, secondary report.
- About 70% of Microsoft's CVEs from 2006 to 2018 were memory safety flaws, which is the strongest case against C and C++ for new work (Source: [[memory-safe-roadmaps-2023]]). Confidence: high, but the data is old.
- Compiled languages run far faster than interpreted ones on small benchmarks, but the published rankings compare implementations (Source: [[energy-efficiency-programming-languages]]). Confidence: high.
- Evidence that a language alone reduces bugs is weak (Source: [[programming-languages-code-quality-studies]]). Confidence: medium, abstracts only.

## Key Entities

- TIOBE, Stack Overflow and GitHub: publishers of the three rankings.
- CISA and NSA: lead authors of the memory-safety guidance.
- Emery D. Berger: co-author of both the energy and the code-quality reanalyses.

## Key Concepts

- [[programming-language-classification]]: paradigm, types, execution and memory.
- [[choosing-a-programming-language]]: choice by task, and how to read rankings.

## Contradictions

- **Which language is first?** JavaScript, Python and TypeScript each lead one ranking. All three are correct for what they measure.
- **TypeScript** is first on GitHub and about 42nd on TIOBE. The cause was not established. GitHub and the survey both show heavy use, so they are better guides here than search hits.
- **Energy rankings.** Pereira et al. rank languages by energy use; van Kempen et al. show that run time explains the difference. The later paper is more credible because it isolates the causes.
- **Static typing.** A 2014 study linked language to defects; the 2019 reproduction found only a very small effect.
- **COBOL volume.** Estimates range from 220 to 850 billion lines, all from interested parties.

## Open Questions

> [!gap] The per-language strengths and weaknesses were not checked one by one
> Only the statements with a source link were verified in this session. The rest is general knowledge at medium confidence.

- Salaries and job demand, including demand in Singapore, were not researched.
- Not covered: D, Nim, Crystal, Odin, V, Scheme, Smalltalk, Forth, Tcl, APL, SAS, ABAP, Apex, hardware languages such as VHDL and Verilog, and many others.
- The original Octoverse report and TIOBE's December page need a direct read.
- The two code-quality papers need a full read.
- The limits of 15 pages and 20 web calls were reached.

## Sources

- [[stack-overflow-developer-survey-2026]]: Stack Overflow, October 2026
- [[tiobe-index-december-2026]]: TIOBE, December 2026
- [[github-octoverse-2026]]: GitHub, October 2026
- [[memory-safe-roadmaps-2023]]: CISA, NSA and partners, December 2023
- [[energy-efficiency-programming-languages]]: van Kempen et al., October 2024
- [[programming-languages-code-quality-studies]]: Berger et al., 2019; Bogner and Merkel, 2022
- [[programming-language-reference-digest-2026]]: official notes and references, 2026
