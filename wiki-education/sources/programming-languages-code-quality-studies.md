---
type: source
status: ingested
address: c-000206
title: "Programming Languages and Code Quality: Two Studies"
source_type: paper
author: Emery D. Berger et al. (2019); Justus Bogner and Manuel Merkel (2022)
date_published: 2019-04
date_ingested: 2026-12-17
created: 2026-12-17
updated: 2026-12-17
domain: software-engineering
url: https://arxiv.org/abs/1901.10220
confidence: medium
key_claims:
  - Only four of eleven languages show a significant association with defects on reanalysis, with a very small effect
  - TypeScript projects show better code quality than JavaScript projects but not fewer bug fixes
tags: [source, programming-languages, static-typing, code-quality, autoresearch]
related:
  - "[[programming-language-classification]]"
  - "[[static-code-analysis]]"
---

# Programming Languages and Code Quality: Two Studies

Both papers were read through their abstracts, not in full.

## Berger et al. (2019): a Reproduction Study

A 2014 study of GitHub projects by Ray et al. reported links between language and defects. Berger et al. repeated it and found flaws. After correction, only four languages keep a statistically significant association with defects, and the effect size is exceedingly small. URL: https://arxiv.org/abs/1901.10220

## Bogner and Merkel (2022): JavaScript and TypeScript

The study covers 604 GitHub projects with more than 16 million lines of code. URL: https://arxiv.org/abs/2203.11115

- TypeScript projects have significantly better code quality and understandability.
- They are not less prone to bugs. The mean share of bug-fix commits is higher in TypeScript (0.206) than in JavaScript (0.126).
- Less use of the `any` type correlates with better quality, understandability and bug resolution time. The correlations are weak (Spearman's rho between 0.17 and 0.26).

## Contribution to the Topic

Static typing improves tooling and readability, but these studies do not show that the choice of language alone reduces defects by much. Both are observational, and both are more than three years old. Memory safety is a separate question with much stronger evidence: see [[memory-safe-roadmaps-2023]].
