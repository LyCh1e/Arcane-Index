---
type: concept
status: established
address: c-000199
created: 2026-12-16
updated: 2026-12-16
title: "Rust Memory Safety and Unsafe Code"
domain: secure-software-development
complexity: high
source: "[[rust-official-documentation]]"
tags: [concept, rust, memory-safety, unsafe, ffi, secure-coding, supply-chain]
related:
  - "[[rust-ownership-and-borrowing]]"
  - "[[static-code-analysis]]"
  - "[[system-security]]"
---

# Rust Memory Safety and Unsafe Code

Memory-safety flaws, such as buffer overflows and use-after-free, are among the most serious bugs in C and C++. Safe Rust excludes them by design. This page sets out what that covers, what it does not, and how `unsafe` fits in.

## What Safe Rust Prevents

| Flaw | CWE | How Rust handles it |
|------|-----|---------------------|
| Use-after-free | CWE-416 | Compile error: a reference cannot outlive its data |
| Double free | CWE-415 | Compile error: one owner, one drop |
| Out-of-bounds access | CWE-787, CWE-125 | Run-time check, then a panic |
| Null dereference | CWE-476 | No null references; `Option<T>` instead |
| Uninitialised read | CWE-457 | Compile error |
| Data race | CWE-362 (part) | Compile error, through `Send` and `Sync` |

The out-of-bounds case becomes a controlled stop rather than memory corruption. It can still be a denial of service if an attacker controls the index.

## What It Does Not Prevent

- **Logic flaws:** broken access control, injection, weak cryptography and most of the [[owasp-top-10]].
- **Panics**, which may crash a service.
- **Memory leaks.** `Rc` cycles and `mem::forget` are considered safe.
- **Deadlocks and race conditions** in program logic. Only *data races* are excluded.
- **Silent integer wrap-around** in release builds, unless `checked_*` methods are used.
- **Flaws in dependencies** or in `unsafe` code, including C libraries.

> [!key-insight] Memory-safe does not mean secure
> Rust removes a class of implementation bugs. Threat modelling, input validation and testing are still required; see [[threat-modeling]] and [[secure-input-validation]].

## `unsafe`

`unsafe` marks code whose safety the programmer, rather than the compiler, must establish. It adds exactly five abilities:

1. Dereference a raw pointer.
2. Call an `unsafe` function or method.
3. Read or write a mutable `static`.
4. Implement an `unsafe` trait.
5. Read a field of a `union`.

**It does not switch off the borrow checker.** References inside an `unsafe` block are checked as usual.

### Wrap it in a safe interface

Keep the block small, check the conditions first, and record the reasoning in a `SAFETY` comment. Callers then need no `unsafe`.

```rust
use std::slice;

fn split_mut(values: &mut [i32], mid: usize) -> (&mut [i32], &mut [i32]) {
    let len = values.len();
    let ptr = values.as_mut_ptr();
    assert!(mid <= len);
    // SAFETY: mid <= len, so both ranges lie inside the slice, and they do not overlap.
    unsafe {
        (
            slice::from_raw_parts_mut(ptr, mid),
            slice::from_raw_parts_mut(ptr.add(mid), len - mid),
        )
    }
}

fn main() {
    let mut v = [1, 2, 3, 4];
    let (a, b) = split_mut(&mut v, 2);
    a[0] = 10;
    b[0] = 30;
    assert_eq!(v, [10, 2, 30, 4]);
}
```

The borrow checker would reject two `&mut` slices of one array, because it cannot see that the halves are separate. The `assert!` is essential: without it, safe callers could cause undefined behaviour. This follows the same reasoning as a precondition in [[hoare-logic]].

### Calling C

The 2024 edition requires `unsafe extern`. A function known to be sound for every input may be marked `safe`.

```rust
unsafe extern "C" {
    safe fn abs(input: i32) -> i32;
    unsafe fn strlen(s: *const std::ffi::c_char) -> usize;
}

fn main() {
    assert_eq!(abs(-3), 3);
    // SAFETY: the C string literal is valid and ends with a null byte.
    let n = unsafe { strlen(c"rust".as_ptr()) };
    assert_eq!(n, 4);
}
```

The compiler trusts these declarations. An incorrect signature is undefined behaviour.

### Checking unsafe code

- `cargo +nightly miri test` detects many kinds of undefined behaviour, but only on paths that the tests run. A clean result is not a proof.
- `#![forbid(unsafe_code)]` bans `unsafe` in a crate, though not in its dependencies.
- Miri is dynamic analysis, while the borrow checker is static; compare [[static-code-analysis]].

## Evidence From Android

Google's November 2025 report gives these figures:

| Measure | Reported result |
|---------|-----------------|
| Memory-safety share of Android vulnerabilities | Below 20% in 2025, for the first time |
| Density, Rust | About 0.2 per million lines |
| Density, C and C++ (historical) | About 1,000 per million lines |
| Rollback rate, medium and large changes | About 4 times lower than C++ |
| Time in code review | About 25% lower |

**Read the numbers with care.** The Rust density rests on a single near-miss in about 5 million lines: CVE-2025-48530, an overflow in an image library that was found before release. The data is Google's own, the 2025 figures were published before the year ended, and differences between teams and projects may explain part of the result.

That near-miss also shows that Rust code can contain a memory-safety flaw, and why secondary defences remain useful. According to Google, guard pages in the Scudo allocator made it non-exploitable.

## Adopting Rust

Android's results come mostly from writing **new** code in Rust, not from rewriting everything. Reasonable first candidates are parsers and other components that handle untrusted input. Each boundary with C needs careful review, because it relies on `unsafe`.

## See Also

- [[rust]]: supply-chain settings in Cargo
- [[c-pointers-memory-and-data-structures]]: where these flaws come from
- [[embedded-systems-fundamentals]]: a field where C remains common
- [[frama-c]]: proving C code correct, an alternative route to assurance
