---
type: resource
status: established
address: c-000194
created: 2026-12-16
updated: 2026-12-17
title: "Rust: Language and Toolchain"
domain: programming-fundamentals
url: https://www.rust-lang.org
tags: [resource, tool, rust, cargo, rustup, systems-programming]
related:
  - "[[rust-fundamentals]]"
  - "[[rust-official-documentation]]"
---

# Rust: Language and Toolchain

**Type:** Programming language, compiler and package manager
**Website:** https://www.rust-lang.org
**Latest stable when written:** 1.100.1, 27 November 2026 ([[rust-official-documentation]])

## What It Is

Rust is a statically typed, compiled language for systems work. It has no garbage collector and no mandatory runtime. Its compiler enforces ownership rules that exclude use-after-free, double free and data races from safe code.

**Choose it for** command-line tools, network services, embedded firmware, WebAssembly and components that replace C or C++. **Think twice** for short scripts, throwaway prototypes and work that depends on an ecosystem found mainly in Python, such as most machine-learning research. The usual costs are a steep start and longer compile times. [[systems-programming-languages]] compares it with C, C++, Zig and Ada.

## Learning Path

1. [[rust-fundamentals]]
2. [[rust-ownership-and-borrowing]], which deserves the most time
3. [[rust-traits-generics-and-error-handling]]
4. [[rust-log-summary-worked-example]]
5. [[rust-concurrency-and-async]]
6. [[rust-memory-safety-and-unsafe]]

## Installing on Windows

Install `rustup` from https://www.rust-lang.org/tools/install. The default Windows toolchain also needs the Microsoft C++ Build Tools, because it uses their linker. Inside WSL, use the Linux instructions and a C linker such as `gcc`.

```bash
rustup update stable     # update the compiler
rustc --version
```

| Tool | Purpose |
|------|---------|
| `rustup` | Installs and switches toolchains |
| `rustc` | The compiler; rarely called directly |
| `cargo` | Builds, tests, runs and manages dependencies |
| `clippy` | Linter: `cargo clippy` |
| `rustfmt` | Formatter: `cargo fmt` |
| `rust-analyzer` | Editor support, including VS Code |
| `miri` | Detects undefined behaviour in tests; nightly only |

## Cargo Essentials

```bash
cargo new hello          # create a project
cargo check              # type-check without producing a binary (fastest feedback)
cargo run                # debug build and run
cargo test               # run unit, integration and documentation tests
cargo build --release    # optimised build
cargo add serde          # add a dependency
cargo doc --open         # build and open documentation
```

```toml
[package]
name = "hello"
version = "0.1.0"
edition = "2024"

[dependencies]
serde = { version = "1", features = ["derive"] }
```

- A **crate** is a unit of compilation; a **package** holds one or more crates; a **module** organises code inside a crate.
- `version = "1"` accepts any compatible 1.x release. `Cargo.lock` records the exact versions chosen.
- Measure performance only on `--release` builds. Debug builds are much slower and also behave differently on integer overflow (see [[rust-fundamentals]]).

> [!warning] Dependencies run code at build time
> A crate's `build.rs` and procedural macros execute on the developer's machine, so each dependency is part of the supply chain. `cargo audit`, a separate tool, checks for known advisories. Rust 1.100.0 added `global-min-publish-age`, which makes Cargo skip crate versions published too recently. `cargo install` ignores that setting. Compare [[owasp-dependency-check]].

## Releases and Editions

- A new stable version normally arrives every six weeks.
- An **edition** (2015, 2018, 2021, 2024) is an opt-in set of incompatible changes, chosen per crate. Crates of different editions work together.
- The 2024 edition arrived with Rust 1.85.0 in February 2025. `cargo fix --edition` helps with migration.

**Recent changes in 1.100.0** (12 November 2026): the never type `!` became stable, the core of the custom allocator API became stable, and Cargo began to warn about unused dependencies.

## History and Adoption

| Date | Event |
|------|-------|
| 2006 | Graydon Hoare starts Rust as a personal project |
| 2009 | Mozilla begins sponsorship |
| 15 May 2015 | Rust 1.0 |
| 8 February 2021 | Rust Foundation formed |
| Late 2022 | Linux 6.1 adds experimental Rust support |
| 2025 | Rust in the Linux kernel is no longer considered experimental |

Android, Windows, AWS, Cloudflare and Discord also use Rust. In this vault, `py-spy` in [[python-profiling]] is written in Rust, and Rust's unstable sort is covered in [[hybrid-sorting-algorithms]].

## Sources

- [[rust-official-documentation]]
