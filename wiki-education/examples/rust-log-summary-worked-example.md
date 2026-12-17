---
type: example
status: established
address: c-000200
created: 2026-12-16
updated: 2026-12-16
title: "Rust Worked Example: Log Summary"
domain: programming-fundamentals
source: "[[rust-official-documentation]]"
tags: [example, rust, parsing, error-handling, iterators, testing]
related:
  - "[[rust-fundamentals]]"
  - "[[rust-ownership-and-borrowing]]"
  - "[[rust-traits-generics-and-error-handling]]"
---

# Rust Worked Example: Log Summary

This program parses lines of the form `LEVEL milliseconds path`, then reports the number of errors and the slowest request. It uses only the standard library. The program and its tests were compiled and run with `rustc` 1.97.0.

## The Program

```rust
use std::{fmt, str::FromStr};

#[derive(Debug, PartialEq, Clone, Copy)]
enum Level { Info, Error }

#[derive(Debug, PartialEq)]
struct Entry<'a> {
    level: Level,
    millis: u32,
    path: &'a str, // borrowed from the input: no text is copied
}

#[derive(Debug, PartialEq)]
enum ParseError {
    MissingField(&'static str),
    BadLevel(String),
    BadNumber(String),
}

impl fmt::Display for ParseError {
    fn fmt(&self, f: &mut fmt::Formatter<'_>) -> fmt::Result {
        match self {
            ParseError::MissingField(name) => write!(f, "missing field: {name}"),
            ParseError::BadLevel(s) => write!(f, "unknown level: {s}"),
            ParseError::BadNumber(s) => write!(f, "not a number: {s}"),
        }
    }
}

impl std::error::Error for ParseError {}

impl FromStr for Level {
    type Err = ParseError;
    fn from_str(s: &str) -> Result<Self, Self::Err> {
        match s {
            "INFO" => Ok(Level::Info),
            "ERROR" => Ok(Level::Error),
            other => Err(ParseError::BadLevel(other.to_string())),
        }
    }
}

fn parse_line(line: &str) -> Result<Entry<'_>, ParseError> {
    let mut parts = line.split_whitespace();
    let level = parts.next().ok_or(ParseError::MissingField("level"))?.parse()?;
    let raw = parts.next().ok_or(ParseError::MissingField("millis"))?;
    let millis = raw.parse().map_err(|_| ParseError::BadNumber(raw.to_string()))?;
    let path = parts.next().ok_or(ParseError::MissingField("path"))?;
    Ok(Entry { level, millis, path })
}

fn parse_all(text: &str) -> Result<Vec<Entry<'_>>, ParseError> {
    text.lines().filter(|l| !l.trim().is_empty()).map(parse_line).collect()
}

fn slowest<'e, 'a>(entries: &'e [Entry<'a>]) -> Option<&'e Entry<'a>> {
    entries.iter().max_by_key(|e| e.millis)
}

fn main() -> Result<(), Box<dyn std::error::Error>> {
    let log = "INFO 12 /home\nERROR 340 /login\nINFO 95 /search\n";
    let entries = parse_all(log)?;
    let errors = entries.iter().filter(|e| e.level == Level::Error).count();
    println!("{} entries, {errors} error(s)", entries.len());
    if let Some(e) = slowest(&entries) {
        println!("slowest: {} ({} ms)", e.path, e.millis);
    }
    Ok(())
}

#[cfg(test)]
mod tests {
    use super::*;

    #[test]
    fn parses_a_valid_line() {
        let e = parse_line("INFO 12 /home").unwrap();
        assert_eq!(e, Entry { level: Level::Info, millis: 12, path: "/home" });
    }

    #[test]
    fn reports_each_kind_of_error() {
        assert_eq!(parse_line("INFO"), Err(ParseError::MissingField("millis")));
        assert_eq!(parse_line("WARN 1 /"), Err(ParseError::BadLevel("WARN".into())));
        assert_eq!(parse_line("INFO -5 /"), Err(ParseError::BadNumber("-5".into())));
    }

    #[test]
    fn one_bad_line_fails_the_batch() {
        assert!(parse_all("INFO 1 /a\nINFO x /b").is_err());
    }

    #[test]
    fn empty_log_has_no_slowest_entry() {
        assert!(slowest(&parse_all("").unwrap()).is_none());
    }
}
```

**Output:**

```text
3 entries, 1 error(s)
slowest: /login (340 ms)
```

## What Each Part Shows

| Code | Idea | Page |
|------|------|------|
| `Entry<'a>` with `path: &'a str` | Borrowing the input instead of copying it | [[rust-ownership-and-borrowing]] |
| `enum ParseError` | Every failure is listed and can be matched | [[rust-traits-generics-and-error-handling]] |
| `impl FromStr for Level` | Makes `.parse()` work on a custom type | [[rust-traits-generics-and-error-handling]] |
| `.ok_or(...)?` | `Option` converted to `Result`, then returned early | [[rust-traits-generics-and-error-handling]] |
| `.collect()` into `Result<Vec<_>, _>` | Stops at the first error | [[rust-fundamentals]] |
| `#[cfg(test)]` | Tests beside the code, excluded from normal builds | [[test-driven-development]] |

## Try Next

1. Read the log from a file named on the command line, with `std::env::args` and `std::fs::read_to_string`.
2. Add a `Warn` level and note which parts of the program the compiler points to.
3. Skip invalid lines and count them, instead of failing the batch.
4. Return `entries` from a function that creates the `String` itself, and read the lifetime error.
