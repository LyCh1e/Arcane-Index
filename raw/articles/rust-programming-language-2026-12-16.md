---
source_type: research digest
source_urls:
  - https://doc.rust-lang.org/book/ch03-02-data-types.html
  - https://doc.rust-lang.org/book/ch04-01-what-is-ownership.html
  - https://doc.rust-lang.org/book/ch04-02-references-and-borrowing.html
  - https://doc.rust-lang.org/book/ch09-02-recoverable-errors-with-result.html
  - https://doc.rust-lang.org/book/ch10-03-lifetime-syntax.html
  - https://doc.rust-lang.org/book/ch15-05-interior-mutability.html
  - https://doc.rust-lang.org/book/ch16-04-extensible-concurrency-sync-and-send.html
  - https://doc.rust-lang.org/book/ch17-01-futures-and-syntax.html
  - https://doc.rust-lang.org/book/ch18-02-trait-objects.html
  - https://doc.rust-lang.org/book/ch20-01-unsafe-rust.html
  - https://doc.rust-lang.org/edition-guide/editions/index.html
  - https://doc.rust-lang.org/edition-guide/rust-2024/index.html
  - https://blog.rust-lang.org/
  - https://blog.rust-lang.org/2026/11/12/Rust-1.100.0/
  - https://blog.rust-lang.org/2026/11/27/Rust-1.100.1/
  - https://blog.google/security/rust-in-android-move-fast-fix-things/
  - https://en.wikipedia.org/wiki/Rust_(programming_language)
fetched: 2026-12-16
---

# Rust Programming Language: Research Digest

The topic was given as a subject, not a file. This digest records what each web source states, in paraphrase. It is not a verbatim copy of any page.

## The Rust Programming Language (official book)

- **Data types (ch. 3.2).** Scalars are integers, floats, `bool` (one byte) and `char` (four bytes, a Unicode scalar value). Integer literals default to `i32`, floats to `f64`. Integer overflow panics in debug builds and wraps in release builds; `checked_*`, `wrapping_*`, `overflowing_*` and `saturating_*` make the choice explicit. An array index out of range panics at run time.
- **Ownership (ch. 4.1).** Each value has one owner at a time and is dropped when the owner leaves scope. Assigning or passing a `String` moves it. `clone` copies heap data explicitly. `Copy` types (integers, floats, `bool`, `char`, tuples of `Copy` types) are copied instead; a type with `Drop` cannot be `Copy`. Reassigning a variable drops the old value immediately.
- **Borrowing (ch. 4.2).** Either one mutable reference or any number of shared references may exist at a time, and references must always be valid. A reference lasts until its last use, not until the end of the block. The rules exclude data races at compile time.
- **Errors (ch. 9.2).** `Result<T, E>` represents recoverable errors. `?` returns early on `Err` and converts the error through `From`. `main` may return `Result`.
- **Lifetimes (ch. 10.3).** Annotations describe relationships between references and never extend a lifetime. Three elision rules cover the common cases. `'static` means valid for the whole program.
- **Smart pointers (ch. 15.5).** `Box<T>`: one owner. `Rc<T>`: several owners, shared access only. `RefCell<T>`: one owner, borrow rules checked at run time, with a panic on violation.
- **Send and Sync (ch. 16.4).** `Send`: ownership may move to another thread. `Sync`: `&T` may be sent to another thread. `Rc<T>` is neither; `RefCell<T>` is not `Sync`; `Mutex<T>` is `Sync`. Manual implementation needs `unsafe`.
- **Async (ch. 17.1).** Futures are lazy. The compiler turns async code into a state machine with a saved state at each await point. The language bundles no runtime, and `main` cannot be `async` (E0752).
- **Trait objects (ch. 18.2).** Generics are monomorphised and use static dispatch. `dyn Trait` uses a run-time lookup, allows mixed concrete types and prevents inlining of those calls.
- **Unsafe (ch. 20.1).** Five extra abilities: dereference raw pointers, call unsafe functions, access mutable statics, implement unsafe traits, read union fields. The borrow checker stays active. Miri detects undefined behaviour only on code paths that run.

## Edition Guide

- Editions are opt-in, set per crate in `Cargo.toml`, and crates of different editions interoperate. The 2024 edition arrived with Rust 1.85.0 (20 February 2025, dated from the blog post URL).

## Rust Blog

- 1.100.0 was released on 12 November 2026: the never type `!` is stable, the core of the allocator API is stable, `DropGuard` was added, Cargo warns about unused dependencies, and `global-min-publish-age` lets Cargo skip very recent crate versions.
- 1.100.1 was released on 27 November 2026 and fixes a regression in recognising `Iterator` implementations. It was the latest stable release on the blog when read.
- Titles only, posts not read: a supply chain attack on the `arrayref` crate (20 August 2026) and an alpha of the Polonius borrow checker on nightly (4 August 2026).

## Google: Rust in Android (November 2025)

- Memory-safety flaws fell below 20% of Android vulnerabilities in 2025.
- Estimated density: about 0.2 memory-safety vulnerabilities per million lines of Rust against roughly 1,000 for C and C++.
- Rust changes: about 4 times fewer rollbacks, 25% less review time, 20% fewer revisions.
- Caveats: the Rust figure rests on one near-miss (CVE-2025-48530, found before release) in about 5 million lines; the data is Google's own.

## Wikipedia

- Graydon Hoare began Rust in 2006; Mozilla sponsored it from 2009; 1.0 was released on 15 May 2015; the Rust Foundation was formed on 8 February 2021.
- Linux has had Rust support since 6.1 (late 2022), no longer labelled experimental since 2025.
- The page listed 1.99.1 as the stable version, which was out of date compared with the Rust blog.
