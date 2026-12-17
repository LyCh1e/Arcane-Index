---
type: concept
title: "Functional Programming Languages"
domain: programming-fundamentals
complexity: medium
address: c-000212
status: established
created: 2026-12-17
updated: 2026-12-17
tags: [concept, programming-fundamentals, programming-languages, functional-programming, haskell, elixir]
related:
  - "[[programming-language-classification]]"
  - "[[python-functions-and-modules]]"
sources:
  - "[[stack-overflow-developer-survey-2026]]"
  - "[[programming-language-reference-digest-2026]]"
---

# Functional Programming Languages

Functional languages build programs from functions and immutable values. Because data is not changed in place, code is easier to reason about, test and run in parallel. The costs are an unfamiliar style and smaller job markets.

> [!note] Evidence
> Statements with a source link were checked in this session. The other strengths and weaknesses are well-established language characteristics recorded from general knowledge, at medium confidence.

## Comparison

| Language | Strengths | Weaknesses | Main uses |
|---|---|---|---|
| **Haskell** | Pure and lazy, with a very expressive type system | Steep learning curve; memory use is hard to predict | Compilers, research, some finance |
| **OCaml** | Fast native code; strong type inference | Small ecosystem | Compilers, proof tools, trading systems |
| **F#** | Functional style with full access to .NET | Small community beside C# | Data and finance on .NET |
| **Erlang** | Lightweight processes; built for fault tolerance | Unusual syntax; slow at number-crunching | Telecoms, messaging |
| **Elixir** | Erlang's reliability with modern syntax; productive Phoenix framework | Small job market; slow at number-crunching | Real-time web back ends |
| **Gleam** | Static types on the Erlang platform | Very young | Small back-end services |
| **Clojure** | Immutable data and Lisp macros on the JVM | Dynamic typing; difficult error messages | Data-heavy back ends |
| **Lisp family** | Code is data, so the language extends itself through macros | Fragmented dialects; few libraries | Teaching, symbolic AI, Emacs |
| **Elm** | Designed to avoid run-time exceptions in web pages | Tiny community; slow development | Web front ends |

Scala also belongs partly here and is listed in [[application-and-mobile-languages]].

## Key Points

- **Use is small but satisfaction is high.** Elixir was used by 2.6% of respondents and admired by 62.1%; Haskell was used by 2.3% (Source: [[stack-overflow-developer-survey-2026]]).
- **The ideas have spread further than the languages.** Lambdas, `map`, `filter`, pattern matching and immutability now appear in Java, C#, Kotlin, Rust and Python. See [[python-functions-and-modules]].
- **Learning one improves code in other languages**, even if it is never used at work.
