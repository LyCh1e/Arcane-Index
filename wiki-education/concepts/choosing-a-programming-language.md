---
type: concept
title: "Choosing a Programming Language"
domain: programming-fundamentals
complexity: medium
address: c-000214
status: established
created: 2026-12-17
updated: 2026-12-17
tags: [concept, programming-fundamentals, programming-languages, decision-guide]
related:
  - "[[programming-language-classification]]"
  - "[[research-programming-languages]]"
  - "[[software-architecture-patterns]]"
sources:
  - "[[stack-overflow-developer-survey-2026]]"
  - "[[tiobe-index-december-2026]]"
  - "[[github-octoverse-2026]]"
  - "[[memory-safe-roadmaps-2023]]"
---

# Choosing a Programming Language

No language is best overall. The platform and the available libraries usually decide the matter before the qualities of the language do. The recommendations here are a synthesis of the sources and general knowledge, not a claim made by any one source.

## By Task

| Task | First choice | Alternatives | Deciding factor |
|---|---|---|---|
| Web front end | TypeScript | JavaScript | Browsers run JavaScript |
| Web back end | The team's strongest language | TypeScript, Java, C#, Go, Python, PHP | Team skill and framework |
| Android app | Kotlin | Java, Dart (Flutter) | Platform support |
| iOS app | Swift | Dart (Flutter) | Platform support |
| Machine learning and data | Python | R, Julia | Libraries |
| Database queries | SQL | None | Universal interface |
| Cloud and DevOps tools | Go | Python, Rust | Single binary and concurrency |
| Embedded firmware | C | C++, Rust | Vendor toolchain support |
| New security-critical native code | Rust | Ada, C++ with strict rules | Memory safety |
| Game development | C# (Unity) or C++ (Unreal) | GDScript (Godot) | Engine |
| Enterprise back end | Java or C# | Kotlin, Go | Ecosystem and existing systems |
| Automation scripts | Python | Bash, PowerShell | Size of the script |
| Smart contracts | Solidity | Rust on some chains | Target chain |

## Questions to Ask, in Order

1. Does the platform fix the language?
2. Which libraries does the project need, and where are they mature?
3. What does the team already know?
4. What are the limits on speed, memory or real-time response?
5. What would a memory error or a type error cost? (See [[memory-safe-roadmaps-2023]].)
6. Who will maintain the code in five years?

## Reading Popularity Rankings

The three main rankings name three different leaders because each measures something else.

| Ranking | Measures | Leader | TypeScript's place |
|---|---|---|---|
| [[stack-overflow-developer-survey-2026\|Stack Overflow]] | Reported use | JavaScript | 6th, 43.8% |
| [[tiobe-index-december-2026\|TIOBE]] | Search-engine hits | Python | About 42nd |
| [[github-octoverse-2026\|GitHub]] | Monthly contributors | TypeScript | 1st |

Use the survey for what developers work with and GitHub for open-source activity. None of the three measures quality or job openings.

## A Learning Order for a Software Engineering Student

1. **Python**, for quick progress and wide use.
2. **SQL**, which almost every system needs.
3. **JavaScript, then TypeScript**, for the web.
4. **Java, C# or Kotlin**, for typed, object-oriented work in large systems.
5. **C**, to understand memory, followed by **Rust** or **Go** according to interest.

Depth in one language and its ecosystem is worth more than a shallow knowledge of many. [[programming-fundamentals]] lists the pages for the languages already covered.
