---
type: concept
status: established
address: c-000195
created: 2026-12-16
updated: 2026-12-16
title: "Rust Fundamentals"
domain: programming-fundamentals
complexity: medium
source: "[[rust-official-documentation]]"
tags: [concept, rust, programming-fundamentals, enums, pattern-matching, iterators]
related:
  - "[[rust]]"
  - "[[rust-ownership-and-borrowing]]"
  - "[[c-programming-fundamentals]]"
---

# Rust Fundamentals

This page covers the syntax and types needed to read and write simple Rust. Ownership, the feature that makes Rust distinctive, has its own page: [[rust-ownership-and-borrowing]].

## Variables and Functions

Variables are immutable unless marked `mut`. Types are inferred inside functions but must be written in function signatures.

```rust
fn add(a: i32, b: i32) -> i32 {
    a + b // no semicolon: this expression is the return value
}

fn main() {
    let x = 5;          // immutable
    let mut count = 0;  // mutable
    count += add(x, 2);

    let label = "7";                          // &str
    let label: i32 = label.parse().unwrap();  // shadowing: a new variable, new type

    let size = if count > 5 { "big" } else { "small" }; // `if` is an expression
    println!("{count} {label} {size}");
    assert_eq!(count, 7);
}
```

> [!tip] Semicolons matter
> `a + b` returns a value. `a + b;` discards it and yields `()`, the unit type. A stray semicolon on the last line of a function is a common first error.

## Types

| Group | Types | Notes |
|-------|-------|-------|
| Integers | `i8` to `i128`, `u8` to `u128`, `isize`, `usize` | Default `i32`; indexes use `usize` |
| Floats | `f32`, `f64` | Default `f64` |
| Others | `bool`, `char` | `char` is 4 bytes, one Unicode scalar value |
| Compound | `(i32, bool)`, `[i32; 3]` | Fixed length |
| Text | `String`, `&str` | Owned and growable; borrowed view |
| Sequences | `Vec<T>`, `&[T]` | Owned and growable; borrowed view |

Rust never converts between number types implicitly. Use `i64::from(x)` where no value can be lost, `u8::try_from(x)` where one might be, and `as` only when truncation is acceptable.

### Integer overflow

Overflow panics in a debug build and wraps in a release build. Relying on the wrapping is treated as an error, so state the intention:

```rust
fn main() {
    let x: u8 = 250;
    assert_eq!(x.checked_add(10), None);
    assert_eq!(x.wrapping_add(10), 4);
    assert_eq!(x.saturating_add(10), 255);
    assert_eq!(x.overflowing_add(10), (4, true));
}
```

In C, signed overflow is undefined behaviour. In Rust it is always defined, though the result depends on the build profile. The same question appears as a proof obligation in [[frama-c]].

## Structs, Enums and `match`

An enum variant can carry data, so one type can describe every valid state. `match` must handle all of them.

```rust
enum Shape {
    Circle { radius: f64 },
    Rect { w: f64, h: f64 },
}

impl Shape {
    fn area(&self) -> f64 {
        match self {
            Shape::Circle { radius } => std::f64::consts::PI * radius * radius,
            Shape::Rect { w, h } => w * h,
        }
    }
}

fn main() {
    let shapes = [Shape::Rect { w: 2.0, h: 3.0 }, Shape::Circle { radius: 1.0 }];
    let total: f64 = shapes.iter().map(|s| s.area()).sum();
    println!("{total:.2}");
}
```

If a variant is added and a `match` forgets it, the program no longer compiles:

```rust
enum Light { Red, Amber, Green }

fn can_go(l: Light) -> bool {
    match l { // error[E0004]: non-exhaustive patterns: `Light::Amber` not covered
        Light::Red => false,
        Light::Green => true,
    }
}

fn main() {
    can_go(Light::Amber);
}
```

## `Option` Instead of Null

Safe references are never null. A value that may be absent has type `Option<T>`, and the compiler requires both cases to be considered.

```rust
fn find(names: &[&str], target: &str) -> Option<usize> {
    names.iter().position(|n| *n == target)
}

fn main() {
    let names = ["Ada", "Grace"];

    if let Some(i) = find(&names, "Grace") {
        println!("found at {i}");
    }

    let Some(i) = find(&names, "Ada") else {
        println!("missing");
        return;
    };
    assert_eq!(i, 0);

    assert_eq!(find(&names, "Alan").unwrap_or(99), 99);
}
```

This serves the same purpose as Kotlin's nullable types in [[kotlin-coroutines]].

## Strings Are UTF-8

`len()` counts bytes, and `s[0]` does not compile because one byte may be only part of a character.

```rust
fn main() {
    let s = String::from("café");
    assert_eq!(s.len(), 5);
    assert_eq!(s.chars().count(), 4);
    assert_eq!(&s[0..3], "caf"); // slicing panics if it cuts through a character
}
```

## Collections and Iterators

Iterator chains do nothing until consumed, for example by `collect`, `sum` or a `for` loop.

```rust
use std::collections::HashMap;

fn main() {
    let words = ["red", "blue", "red"];

    let mut counts: HashMap<&str, u32> = HashMap::new();
    for w in words {
        *counts.entry(w).or_insert(0) += 1;
    }
    assert_eq!(counts["red"], 2);

    let squares: Vec<i32> = (1..=5).filter(|n| n % 2 == 1).map(|n| n * n).collect();
    assert_eq!(squares, vec![1, 9, 25]);
    assert_eq!(squares.get(10), None); // squares[10] would panic
}
```

| Method | Yields | Collection afterwards |
|--------|--------|-----------------------|
| `iter()` | `&T` | Still usable |
| `iter_mut()` | `&mut T` | Still usable, modified |
| `into_iter()` on a `Vec` | `T` | Consumed |

## Rust Beside C and Python

| Concept | Python | C | Rust |
|---------|--------|---|------|
| Memory | Garbage collected | `malloc` and `free` | Ownership, freed at end of scope |
| Missing value | `None`, found at run time | `NULL`, unchecked | `Option<T>`, checked at compile time |
| Errors | Exceptions | Return codes | `Result<T, E>` |
| Index out of range | Exception | Undefined behaviour | Panic |
| Default mutability | Mutable | Mutable | Immutable |
| Polymorphism | Duck typing | Function pointers | Generics and traits |

## See Also

- [[rust-ownership-and-borrowing]]: the next page to read
- [[c-programming-fundamentals]] and [[python-fundamentals]]: the same topics in other languages
- [[rust-log-summary-worked-example]]: a complete small program
