---
type: concept
status: established
address: c-000197
created: 2026-12-16
updated: 2026-12-16
title: "Rust Traits, Generics and Error Handling"
domain: programming-fundamentals
complexity: high
source: "[[rust-official-documentation]]"
tags: [concept, rust, traits, generics, dynamic-dispatch, result, error-handling]
related:
  - "[[rust-fundamentals]]"
  - "[[oop-four-pillars]]"
  - "[[solid-and-design-patterns]]"
---

# Rust Traits, Generics and Error Handling

Rust has no class inheritance and no exceptions. Traits describe shared behaviour, and errors are ordinary return values.

## Traits

A trait resembles an interface and may include default methods.

```rust
trait Summary {
    fn title(&self) -> String;
    fn summary(&self) -> String {
        format!("Read more: {}", self.title())
    }
}

#[derive(Debug, Clone, PartialEq)]
struct Post { title: String }

impl Summary for Post {
    fn title(&self) -> String { self.title.clone() }
}

fn main() {
    let p = Post { title: "Ownership".into() };
    assert_eq!(p.summary(), "Read more: Ownership");
    assert_eq!(p, p.clone()); // PartialEq and Clone come from `derive`
}
```

**The orphan rule:** a trait can be implemented for a type only if the trait or the type is defined in the current crate. To implement a foreign trait for a foreign type, wrap the type in a one-field struct, known as a *newtype*.

| Common trait | Provides |
|--------------|----------|
| `Debug`, `Display` | `{:?}` and `{}` formatting |
| `Clone`, `Copy` | Explicit and implicit duplication |
| `PartialEq`, `Eq`, `Hash` | Comparison, and use as a `HashMap` key |
| `Default` | `T::default()` |
| `From`, `Into` | Conversion; also used by `?` |
| `Iterator` | `next()` and all adaptor methods |
| `Drop` | Cleanup at the end of scope |

## Generics and Dispatch

```rust
trait Draw { fn draw(&self) -> String; }
struct Button;
struct Field;
impl Draw for Button { fn draw(&self) -> String { "button".into() } }
impl Draw for Field { fn draw(&self) -> String { "field".into() } }

// Static dispatch: one compiled copy for each concrete type.
fn show<T: Draw>(item: &T) -> String { item.draw() }

// Dynamic dispatch: one compiled copy; the method is looked up at run time.
fn show_all(items: &[Box<dyn Draw>]) -> Vec<String> {
    items.iter().map(|i| i.draw()).collect()
}

fn main() {
    assert_eq!(show(&Button), "button");
    let mixed: Vec<Box<dyn Draw>> = vec![Box::new(Button), Box::new(Field)];
    assert_eq!(show_all(&mixed), ["button", "field"]);
}
```

| | Generics `T: Draw` | Trait object `dyn Draw` | Enum |
|---|---|---|---|
| Chosen | Compile time | Run time | Run time, by `match` |
| Mixed types in one `Vec` | No | Yes | Yes |
| New types from other crates | Yes | Yes | No |
| Calls can be inlined | Yes | Generally no | Yes |
| Main cost | Larger binary, slower compile | Pointer lookup | Every `match` must be updated |

**Rule of thumb:** use an enum for a closed set of types, generics by default, and `dyn Trait` for an open, mixed collection. A trait must be *dyn compatible* to be used with `dyn`; for example, a generic method normally prevents it.

Traits cover the abstraction and polymorphism described in [[oop-four-pillars]], while composition takes the place of inheritance. Passing a trait as a parameter also gives dependency inversion, as in [[solid-and-design-patterns]].

## Error Handling

| Situation | Use |
|-----------|-----|
| A value may be absent | `Option<T>` |
| An operation may fail, and the caller can respond | `Result<T, E>` |
| A bug: a condition that should be impossible | `panic!`, `assert!`, `expect` |

### The `?` operator

`?` unwraps `Ok` or returns the `Err` from the current function. It converts the error with `From`, so one function can combine several kinds of error.

```rust
use std::{fmt, fs, io, num::ParseIntError};

#[derive(Debug)]
enum ConfigError {
    Io(io::Error),
    Parse(ParseIntError),
}

impl fmt::Display for ConfigError {
    fn fmt(&self, f: &mut fmt::Formatter<'_>) -> fmt::Result {
        match self {
            ConfigError::Io(e) => write!(f, "cannot read file: {e}"),
            ConfigError::Parse(e) => write!(f, "invalid number: {e}"),
        }
    }
}

impl std::error::Error for ConfigError {}

impl From<io::Error> for ConfigError {
    fn from(e: io::Error) -> Self { ConfigError::Io(e) }
}

impl From<ParseIntError> for ConfigError {
    fn from(e: ParseIntError) -> Self { ConfigError::Parse(e) }
}

fn parse_port(text: &str) -> Result<u16, ConfigError> {
    Ok(text.trim().parse()?) // ParseIntError becomes ConfigError
}

fn read_port(path: &str) -> Result<u16, ConfigError> {
    let text = fs::read_to_string(path)?; // io::Error becomes ConfigError
    parse_port(&text)
}

fn main() {
    assert_eq!(parse_port(" 8080\n").unwrap(), 8080);
    assert!(matches!(parse_port("http"), Err(ConfigError::Parse(_))));
    assert!(matches!(read_port("/no/such/file"), Err(ConfigError::Io(_))));
}
```

- `?` works only in a function that returns a compatible type; otherwise the compiler reports E0277.
- `?` does not mix `Option` and `Result`. Convert with `ok_or` or `ok`.
- `fn main() -> Result<(), Box<dyn std::error::Error>>` allows `?` in `main`. An `Err` gives a non-zero exit code.
- The `thiserror` crate generates the repeated code above for libraries. The `anyhow` crate supplies one general error type for applications.

### `unwrap` and `expect`

Both panic on failure. `expect` adds a message, so prefer it when failure would be a bug, and state why success was expected. Do not use either on user input, files or network data.

> [!key-insight] Errors are visible in the signature
> A Python function gives no sign that it may raise an exception. A Rust function that can fail says so in its return type, and ignoring a `Result` produces a compiler warning.

## See Also

- [[rust-fundamentals]]: `Option`, enums and `match`
- [[dip-hilt-dependency-injection]]: dependency inversion in another language
- [[test-doubles-and-dependency-injection]]: traits make the same kind of substitution possible
- [[rust-log-summary-worked-example]]: these patterns in one program
