---
type: concept
title: "Systems Programming Languages"
domain: programming-fundamentals
complexity: medium
address: c-000209
status: established
created: 2026-12-17
updated: 2026-12-17
tags: [concept, programming-fundamentals, programming-languages, systems-programming, c, cpp, rust, memory-safety]
related:
  - "[[programming-language-classification]]"
  - "[[c-programming-fundamentals]]"
  - "[[rust]]"
  - "[[embedded-systems-fundamentals]]"
sources:
  - "[[memory-safe-roadmaps-2023]]"
  - "[[energy-efficiency-programming-languages]]"
  - "[[stack-overflow-developer-survey-2026]]"
  - "[[tiobe-index-december-2026]]"
---

# Systems Programming Languages

These languages give direct control over memory and hardware. They suit operating systems, drivers, embedded devices, game engines, browsers and other software in which speed or size is critical.

> [!note] Evidence
> Statements with a source link were checked in this session. The other strengths and weaknesses are well-established language characteristics recorded from general knowledge, at medium confidence.

## Comparison

| Language | Strengths | Weaknesses | Main uses |
|---|---|---|---|
| **C** | Small, fast and portable; every platform and language can call it | No memory safety; small standard library; manual everything | Kernels, drivers, firmware, language runtimes |
| **C++** | Speed of C with classes, templates and a rich library | Very large and complex; memory-unsafe by default; slow builds | Game engines, browsers, trading systems, graphics |
| **Rust** | Memory and thread safety without a garbage collector; excellent tooling | Steep learning curve; longer compile times; smaller talent pool | Command-line tools, network services, kernel components, WebAssembly |
| **Zig** | Simple, explicit, with compile-time execution and easy C interoperability | Young, with a small ecosystem; no memory-safety guarantee | C replacement, tools, embedded work |
| **Ada** | Strong typing and run-time checks; built for high-integrity systems | Verbose; small community | Avionics, rail, defence |
| **Assembly** | Complete control of the processor | Not portable; slow to write and hard to maintain | Boot code, hot loops, reverse engineering |

## Key Points

- **C and Rust perform alike.** In one benchmark set Rust took 1.04 times as long as C, against 1.89 for Java and 71.9 for Python (Source: [[energy-efficiency-programming-languages]]). Treat such figures as broad groups.
- **Memory safety is the main weakness of C and C++.** About 70% of Microsoft's CVEs from 2006 to 2018 were memory safety flaws. Government agencies therefore ask manufacturers to plan a move to safer languages (Source: [[memory-safe-roadmaps-2023]]).
- **C and C++ are not disappearing.** They are second and fourth on TIOBE, and most safer projects still call C libraries (Sources: [[tiobe-index-december-2026]], [[memory-safe-roadmaps-2023]]).
- **Rust is admired more than it is used.** Of respondents, 18.0% used it, while 67.4% of its users want to continue (Source: [[stack-overflow-developer-survey-2026]]).

## Where to Go in This Vault

- C: [[c-programming-fundamentals]], [[c-pointers-memory-and-data-structures]]
- Rust: [[rust]], [[rust-memory-safety-and-unsafe]]
- Assembly: [[assembly-programming-msp430]]
- Application: [[embedded-systems-fundamentals]], [[os-processes-and-threads]]
