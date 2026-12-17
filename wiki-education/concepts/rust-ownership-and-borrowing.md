---
type: concept
status: established
address: c-000196
created: 2026-12-16
updated: 2026-12-16
title: "Rust Ownership, Borrowing and Lifetimes"
domain: programming-fundamentals
complexity: high
source: "[[rust-official-documentation]]"
tags: [concept, rust, ownership, borrowing, lifetimes, smart-pointers, memory-management]
related:
  - "[[rust-fundamentals]]"
  - "[[c-pointers-memory-and-data-structures]]"
  - "[[rust-memory-safety-and-unsafe]]"
---

# Rust Ownership, Borrowing and Lifetimes

Ownership is how Rust frees memory without a garbage collector and without manual `free` calls. The compiler checks the rules, so they add no run-time cost.

## The Three Ownership Rules

1. Each value has an owner.
2. There is only one owner at a time.
3. When the owner goes out of scope, the value is dropped.

`String` keeps a pointer, a length and a capacity on the stack, and its text on the heap. Assignment copies only the stack part. If both variables stayed valid, both would free the same heap memory, so Rust invalidates the first. This is a **move**.

```rust
fn main() {
    let s1 = String::from("hello");
    let s2 = s1;
    println!("{s1} {s2}"); // error[E0382]: borrow of moved value: `s1`
}
```

Passing a value to a function moves it too, and returning a value moves it to the caller.

| Operation | Effect | Applies to |
|-----------|--------|------------|
| Move | Ownership transfers; the old name is unusable | Types that own a resource: `String`, `Vec<T>`, `Box<T>` |
| Copy | A cheap duplicate; both remain usable | Integers, floats, `bool`, `char`, `&T`, tuples of these |
| `clone()` | An explicit and possibly expensive deep copy | Types that implement `Clone` |

## Borrowing

A reference uses a value without owning it.

```rust
fn length(s: &str) -> usize {
    s.len()
}

fn shout(s: &mut String) {
    s.push('!');
}

fn main() {
    let mut s = String::from("hello");
    let n = length(&s); // shared borrow
    shout(&mut s);      // exclusive borrow
    assert_eq!((n, s.as_str()), (5, "hello!"));
}
```

**The borrowing rules:**

1. At any time there may be either one mutable reference or any number of shared references.
2. References must always be valid.

The first rule is easiest to remember as *shared or mutable, never both*. It prevents errors even in single-threaded code:

```rust
fn main() {
    let mut v = vec![1, 2, 3];
    let first = &v[0];
    v.push(4); // error[E0502]: cannot borrow `v` as mutable
    println!("{first}");
}
```

`push` may reallocate the vector and leave `first` pointing at freed memory. C accepts the equivalent `realloc` mistake described in [[c-pointers-memory-and-data-structures]].

**A borrow ends at its last use**, not at the closing brace. Moving the `println!` above the `push` makes the program valid.

## Lifetimes

A lifetime is the region in which a reference is valid. The compiler rejects a reference that would outlive its data:

```rust
fn main() {
    let r;
    {
        let x = 5;
        r = &x; // error[E0597]: `x` does not live long enough
    }
    println!("{r}");
}
```

An annotation such as `'a` is needed when the compiler cannot tell which input a returned reference comes from. **An annotation describes a relationship; it never makes a value live longer.**

```rust
fn longest<'a>(x: &'a str, y: &'a str) -> &'a str {
    if x.len() > y.len() { x } else { y }
}

fn main() {
    let a = String::from("long string");
    let result;
    {
        let b = String::from("xyz");
        result = longest(&a, &b).len(); // the reference is used while `b` is alive
    }
    assert_eq!(result, 11);
}
```

Here the result is valid only while *both* inputs are valid.

### Elision rules

Most signatures need no annotations, because the compiler applies three rules:

1. Each reference parameter receives its own lifetime.
2. If there is exactly one input lifetime, every output receives it.
3. If one parameter is `&self` or `&mut self`, every output receives its lifetime.

`longest` has two input lifetimes and no `self`, so the rules do not settle the output and it must be annotated.

### Structs and `'static`

A struct that stores a reference needs a lifetime parameter, as in `struct Excerpt<'a> { part: &'a str }`, and cannot outlive the borrowed data. When starting out, store `String` rather than `&str` in structs.

`'static` means that the reference may live for the whole program, as string literals do. If the compiler suggests it, the underlying cause is usually a dangling reference or mismatched lifetimes.

## Smart Pointers

| Type | Owners | Borrow check | Threads | Use when |
|------|--------|--------------|---------|----------|
| `Box<T>` | One | Compile time | Yes, if `T` allows | Heap data, recursive types, `dyn Trait` |
| `Rc<T>` | Several | Compile time, shared only | No | Shared read-only data, such as graph nodes |
| `Arc<T>` | Several | Compile time, shared only | Yes, if `T` allows | `Rc` across threads |
| `RefCell<T>` | One | **Run time**, panics on violation | Not shareable | Mutation behind a shared reference |
| `Mutex<T>` | One | Run time, blocks | Yes, if `T` is `Send` | `RefCell` across threads |

`Rc<RefCell<T>>` combines several owners with mutation:

```rust
use std::cell::RefCell;
use std::rc::{Rc, Weak};

fn main() {
    let shared = Rc::new(RefCell::new(5));
    let other = Rc::clone(&shared); // raises the count; does not copy the data
    *other.borrow_mut() += 10;
    assert_eq!(*shared.borrow(), 15);
    assert_eq!(Rc::strong_count(&shared), 2);

    // A Weak reference does not keep the value alive, so it breaks cycles.
    let weak: Weak<RefCell<i32>> = Rc::downgrade(&shared);
    drop(shared);
    drop(other);
    assert!(weak.upgrade().is_none());
}
```

Two `Rc` values that point to each other are never freed. Use `Weak` for the back-reference, such as a child's link to its parent.

## Common Compiler Errors

| Code | Meaning | First thing to try |
|------|---------|--------------------|
| E0382 | Value used after a move | Borrow with `&`, or `clone()` if a copy is really needed |
| E0499 | Two mutable borrows at once | End the first borrow earlier, or split the data |
| E0502 | Mutable and shared borrow overlap | Use the shared reference before mutating |
| E0505 | Value moved while borrowed | Finish using the reference first |
| E0506 | Value assigned while borrowed | Reorder the statements |
| E0596 | Mutable borrow of something not `mut` | Add `mut`, or take `&mut` |
| E0597 | Borrowed value does not live long enough | Move the owner to an outer scope |
| E0106 | Missing lifetime specifier | Return an owned value, or annotate |

`rustc --explain E0382` prints a longer explanation.

## Practical Guidance

- **In parameters, prefer `&str` to `&String` and `&[T]` to `&Vec<T>`.** The slice forms accept more callers.
- **Take ownership only when the function must keep or consume the value.**
- **`clone()` is acceptable while learning.** Remove it later if a profile shows that it matters.
- **If a design fights the borrow checker, store indexes or identifiers instead of references.** This often suits graphs and trees.

## Self-Test

1. Why can a type that implements `Drop` not be `Copy`?
2. Why does `v.push(4)` fail while `first` is still in use?
3. What does `'a` in `longest` promise to the caller?

> [!success]- Answers
> 1. A bitwise copy would give two owners, and the cleanup would run twice.
> 2. `push` may reallocate, which would leave `first` dangling.
> 3. The result is valid only for as long as both arguments are valid.

## See Also

- [[c-pointers-memory-and-data-structures]]: the manual approach that ownership replaces
- [[memory-and-virtual-memory]]: the operating system's view of the stack and heap
- [[rust-concurrency-and-async]]: the same rules applied to threads
