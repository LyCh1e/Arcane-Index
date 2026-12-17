---
type: source
status: ingested
address: c-000207
title: "Programming Language Reference Digest (2026)"
source_type: documentation / web research
author: Wikipedia contributors, Go project, Python project, Microsoft, COBOL vendors
date_published: various
date_ingested: 2026-12-17
created: 2026-12-17
updated: 2026-12-17
domain: programming-fundamentals
url: https://en.wikipedia.org/wiki/Comparison_of_programming_languages
confidence: medium
key_claims:
  - Go omits exceptions, inheritance and pointer arithmetic by design
  - Python 3.15 was released on 9 October 2026, and its JIT compiler is still experimental
  - TypeScript 7.0, with a compiler written in Go, was released on 8 July 2026
tags: [source, programming-languages, documentation, autoresearch]
related:
  - "[[research-programming-languages]]"
  - "[[programming-language-classification]]"
---

# Programming Language Reference Digest (2026)

This page groups the shorter references used for [[research-programming-languages]].

## Wikipedia: Comparison of Programming Languages

It supplies the intended use and paradigms of about 40 languages. It is a tertiary source, so the claims have medium confidence. The table omits TypeScript, SQL and Solidity.

## Go FAQ

URL: https://go.dev/doc/faq

- Go began at Google in September 2007 and became open source on 10 November 2009. Its authors were frustrated by slow builds and complexity in C++ and Java.
- It aims for fast builds, simple syntax, garbage collection and built-in concurrency.
- Errors are ordinary return values. There is no type hierarchy; a type satisfies an interface by having its methods.
- Binaries include the runtime, so a minimal program is a couple of megabytes.
- Docker and Kubernetes are named as examples of its use in cloud infrastructure.

## Python 3.15

URL: https://docs.python.org/3.15/whatsnew/3.15.html

- Released on 9 October 2026 with explicit lazy imports, a `frozendict` type and UTF-8 as the default encoding.
- It adds a stable binary interface for free-threaded builds, which run without the global interpreter lock.
- The experimental JIT is about 7% to 8% faster than the standard interpreter on x86-64 Linux, as reported by Phoronix and BetaNews.

## TypeScript 7.0

URL: https://devblogs.microsoft.com/typescript/announcing-typescript-7-0/

Microsoft released it on 8 July 2026. The compiler was ported from TypeScript to Go and is described as about ten times faster. The gain applies to compiling and type-checking, not to the speed of the resulting JavaScript.

## COBOL Estimates

| Estimate | Origin |
|---|---|
| 220 billion lines in use | Attributed to Reuters; repeated by DXC in February 2026 |
| 775 to 850 billion lines | Micro Focus survey, 2022 |

> [!warning] Low confidence
> These figures come from vendors that sell mainframe services or tools, and they differ by a factor of about four. They support only the claim that a large amount of COBOL remains in production.
