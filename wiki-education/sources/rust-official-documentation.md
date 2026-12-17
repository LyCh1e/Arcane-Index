---
type: source
status: established
address: c-000193
created: 2026-12-16
updated: 2026-12-16
title: "Rust Official Documentation and Release Notes"
domain: programming-fundamentals
source_type: documentation / web research
author: Rust project, Google, Wikipedia contributors
url: https://doc.rust-lang.org/book/
raw: raw/articles/rust-programming-language-2026-12-16.md
confidence: high
tags: [source, rust, systems-programming, memory-safety]
related:
  - "[[rust]]"
  - "[[rust-ownership-and-borrowing]]"
  - "[[rust-memory-safety-and-unsafe]]"
---

# Rust Official Documentation and Release Notes

## Summary

This is a web-research ingest on the Rust programming language. The main source is the official book, *The Rust Programming Language*, supported by the Edition Guide, the Rust blog, a Google report on Rust in Android and the Wikipedia article for history. Rust gives C-like control without a garbage collector and checks memory and thread safety at compile time.

## Key Points

- **Ownership replaces both `free` and a garbage collector.** Each value has one owner and is dropped when that owner leaves scope.
- **Shared or mutable, never both.** One mutable reference or any number of shared references may exist at a time.
- **Errors are values.** `Result` and `Option` replace exceptions and null.
- **The same rules exclude data races in safe code**, through the `Send` and `Sync` traits.
- **`unsafe` unlocks five abilities and leaves the borrow checker on.**
- **Safe Rust can still leak memory, panic and deadlock.**
- **The latest stable release was 1.100.1** (27 November 2026) when this page was written. The current edition is 2024.

## What Was Read

Ten sections of the book (chapters 3, 4, 9, 10, 15, 16, 17, 18 and 20), two Edition Guide pages, the blog's front page, the 1.100.0 and 1.100.1 announcements, the Google report and the first part of the Wikipedia article. The Rustonomicon, the Reference and the Cargo Book were not ingested.

Where the concept pages go beyond these sources, for example on mutex poisoning, scoped threads and the orphan rule, the material is general Rust knowledge. Every `rust` code block was compiled with `rustc` 1.97.0 in the 2024 edition; blocks marked with an error code were checked to fail with that code.

> [!contradiction] Stable version
> Wikipedia listed 1.99.1 as the stable release, while the Rust blog announced 1.100.1 on 27 November 2026. The official blog is used here.

## Pages Built From This Source

- [[rust]]: toolchain, Cargo, releases and adoption
- [[rust-fundamentals]]: syntax, types, enums, pattern matching and collections
- [[rust-ownership-and-borrowing]]: moves, references, lifetimes and smart pointers
- [[rust-traits-generics-and-error-handling]]: traits, dispatch, `Result` and `?`
- [[rust-concurrency-and-async]]: threads, channels, locks, `Send`, `Sync` and futures
- [[rust-memory-safety-and-unsafe]]: what is guaranteed, what is not, and the evidence
- [[rust-log-summary-worked-example]]: a tested program that combines these ideas
