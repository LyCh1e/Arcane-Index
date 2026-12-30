---
type: area
status: established
title: "Programming Fundamentals"
domain: programming-fundamentals
address: c-000047
created: 2026-05-23
updated: 2026-12-27
tags: [area, programming-fundamentals, python, c, INF1002]
---

# Programming Fundamentals

Introductory programming covering two paradigms: Python (scripting and functional) and C (procedural and systems-level). This domain corresponds to SIT's INF1002 module. Rust was added on 16 December 2026 as self-study beyond the module: start at [[rust]], and see [[rust-fundamentals]] for a comparison of Rust, C and Python. A survey of 47 languages was added on 17 December 2026: start at [[research-programming-languages]], or use [[choosing-a-programming-language]] to pick a language for a task.

---

## Domain Overview

Programming fundamentals bridges the gap between no programming knowledge and competency in two languages with contrasting design philosophies:

- **Python** — high-level, dynamically typed, garbage-collected, interpreted. Prioritises readability and rapid development.
- **C** — low-level, statically typed, manually memory-managed, compiled. Prioritises performance and close-to-hardware control.

Together they teach: what a variable actually is in memory, how functions work at the call stack level, how data structures are laid out, and how files are accessed — concepts that transfer to every subsequent language.

---

## Concept Pages

| Page | Language | Topics |
|---|---|---|
|[[python-fundamentals\|Python Fundamentals]]] | Python | Variables, types, operators, control flow, I/O, f-strings |
|[[python-data-structures-and-io\|Python Data Structures & File I/O]]] | Python | Strings, lists, tuples, dicts, comprehensions, file I/O |
|[[python-functions-and-modules\|Python Functions, Modules & Functional Programming]]] | Python | Functions, scope, modules, HOFs, lambda, recursion |
|[[c-programming-fundamentals\|C Programming Fundamentals]]] | C | Compilation, data types, printf/scanf, control flow, arrays, strings |
|[[c-pointers-memory-and-data-structures\|C Pointers, Memory & Data Structures]]] | C | Pointers, dynamic memory, structs, linked lists, file I/O |
| [[rust-fundamentals\|Rust Fundamentals]] | Rust | Types, enums, `match`, `Option`, strings, iterators |
| [[rust-ownership-and-borrowing\|Rust Ownership, Borrowing and Lifetimes]] | Rust | Moves, references, lifetimes, smart pointers |
| [[rust-traits-generics-and-error-handling\|Rust Traits, Generics and Error Handling]] | Rust | Traits, dispatch, `Result`, `?` |
| [[rust-concurrency-and-async\|Rust Concurrency and Async]] | Rust | Threads, channels, locks, `Send`, `Sync`, futures |
| [[programming-language-classification\|Programming Language Classification]] | Several | Paradigms, type systems, execution, memory management |
| [[systems-programming-languages\|Systems Programming Languages]] | Several | C, C++, Rust, Zig, Ada, Assembly |
| [[application-and-mobile-languages\|Application and Mobile Languages]] | Several | Java, C#, Go, Kotlin, Swift, Dart and others |
| [[scripting-and-web-languages\|Scripting and Web Languages]] | Several | JavaScript, TypeScript, Python, PHP, Ruby, Bash and others |
| [[functional-programming-languages\|Functional Programming Languages]] | Several | Haskell, OCaml, F#, Elixir, Clojure and others |
| [[data-scientific-and-domain-languages\|Data, Scientific and Domain-Specific Languages]] | Several | SQL, R, MATLAB, Julia, Fortran, COBOL, Solidity and others |
| [[choosing-a-programming-language\|Choosing a Programming Language]] | Several | Choice by task, rankings, learning order |
| [[modern-java-platform\|Modern Java: Platform, Language and Versions]] | Java | Versions, records, sealed types, interview essentials |

---

## Source

| Source | Type |
|---|---|
|[[INF1002-programming-fundamentals\|INF1002 Programming Fundamentals]]] | Course notes (SIT) |
| [[rust-official-documentation\|Rust Official Documentation]] | Documentation (self-study) |
| [[research-programming-languages\|Research: Programming Languages]] | Autoresearch synthesis with seven sources |

---

## Key Contrasts Between Python and C

| Concept | Python | C |
|---|---|---|
| Variable declaration | Implicit (`x = 1`) | Explicit (`int x = 1;`) |
| Type system | Dynamic | Static |
| Memory | Automatic (GC) | Manual (`malloc`/`free`) |
| String | Immutable `str` object | Mutable `char[]` with `'\0'` sentinel |
| Array bounds | List grows dynamically | Fixed; no bounds check |
| Functions | First-class objects | Not first-class (no lambdas pre-C11) |
| Pointers | Hidden (references) | Explicit (`int *ptr`) |
| File I/O | `open()` / context manager | `FILE *` / `fopen`/`fclose` |

---

## Cross-Domain Connections

| Domain | Connection |
|---|---|
|[[computer-science\|Computer Science]]] | Linked lists, recursion, and algorithmic thinking taught here extend to[[data-structures-fundamentals\|Data Structures]]] and[[algorithm-complexity\|Algorithm Complexity]]] |
|[[operating-systems\|Operating Systems]]] | C is the language of OS internals; pointers and memory layout connect to[[memory-and-virtual-memory\|Virtual Memory]]] and[[os-processes-and-threads\|Processes & Threads]]] |
|[[computer-architecture\|Computer Architecture]]] | The compilation pipeline (C → assembly → machine code) connects to[[assembly-programming-msp430\|Assembly Programming]]] |
|[[software-engineering\|Software Engineering]]] | Python functions, modules, and HOFs are prerequisites for[[python-functions-and-modules\|functional patterns]]] used in data science and scripting |
