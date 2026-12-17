---
type: source
status: ingested
address: c-000204
title: "The Case for Memory Safe Roadmaps (2023)"
source_type: government guidance
author: CISA, NSA, FBI and partner agencies in Australia, Canada, the United Kingdom and New Zealand
date_published: 2023-12-06
date_ingested: 2026-12-17
created: 2026-12-17
updated: 2026-12-17
domain: secure-software-development
url: https://www.cyber.gov.au/business-government/secure-design/secure-by-design/case-memory-safe-roadmaps
confidence: high
key_claims:
  - About 70% of Microsoft CVEs from 2006 to 2018 were memory safety vulnerabilities
  - C#, Go, Java, Python, Rust and Swift are described as memory-safe languages
  - Garbage collection costs matter mainly on constrained and real-time systems
tags: [source, memory-safety, programming-languages, security, autoresearch]
related:
  - "[[systems-programming-languages]]"
  - "[[rust-memory-safety-and-unsafe]]"
---

# The Case for Memory Safe Roadmaps (2023)

**Type:** joint guidance that asks software manufacturers to plan a move to memory-safe languages. The publication date is taken from the file number of the official PDF (231206).

## Evidence Cited

- Memory safety accounts for about 70% of Microsoft's CVEs (2006 to 2018) and about 70% of the vulnerabilities in Chromium.
- Google's Project Zero classed 67% of the zero-day vulnerabilities of 2021 as memory safety flaws.

## Trade-offs It Accepts

- A garbage collector can add unpredictable latency, processor load and memory use. The effect is negligible on modern hardware but matters on constrained or real-time devices.
- Rust's `unsafe` keyword can defeat the guarantees.
- Most projects will still call C and C++ libraries, so mixed codebases are the normal case.
- Memory-safe options are scarcer on embedded and operational-technology platforms.

> [!note] Potentially stale
> The guidance is three years old. The vulnerability figures describe earlier periods, and [[rust-memory-safety-and-unsafe]] holds newer Android data.
