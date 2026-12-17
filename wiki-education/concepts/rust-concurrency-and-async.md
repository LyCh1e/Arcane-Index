---
type: concept
status: established
address: c-000198
created: 2026-12-16
updated: 2026-12-16
title: "Rust Concurrency and Async"
domain: programming-fundamentals
complexity: high
source: "[[rust-official-documentation]]"
tags: [concept, rust, concurrency, threads, async, mutex, channels, data-race]
related:
  - "[[rust-ownership-and-borrowing]]"
  - "[[os-processes-and-threads]]"
  - "[[kotlin-coroutines]]"
---

# Rust Concurrency and Async

The ownership rules also apply across threads, so a data race in safe Rust is a compile error. Deadlocks and other logic errors remain possible.

A **data race** needs three things at once: two or more pointers to the same data, at least one write, and no synchronisation. The rule *shared or mutable, never both* removes the combination.

## `Send` and `Sync`

| Trait | Meaning | Not implemented by |
|-------|---------|--------------------|
| `Send` | Ownership may move to another thread | `Rc<T>`, raw pointers |
| `Sync` | `&T` may be used from several threads | `Rc<T>`, `Cell<T>`, `RefCell<T>` |

The compiler derives both automatically from a type's fields. Implementing them by hand requires `unsafe`. `Rc` fails because its reference count is not atomic:

```rust
use std::rc::Rc;
use std::thread;

fn main() {
    let data = Rc::new(5);
    thread::spawn(move || { // error[E0277]: `Rc<i32>` cannot be sent between threads safely
        println!("{data}");
    });
}
```

## Three Ways to Share Work

### 1. Scoped threads: borrow local data

Scoped threads are guaranteed to finish before the scope ends, so they may borrow. This is the simplest option for dividing up a calculation.

```rust
use std::thread;

fn main() {
    let data = vec![1u64, 2, 3, 4, 5, 6];
    let (left, right) = data.split_at(3);

    let total = thread::scope(|s| {
        let a = s.spawn(|| left.iter().sum::<u64>());
        let b = s.spawn(|| right.iter().sum::<u64>());
        a.join().unwrap() + b.join().unwrap()
    });
    assert_eq!(total, 21);
}
```

### 2. Channels: transfer ownership

`thread::spawn` may outlive its caller, so its closure normally needs `move`. Sending a value moves it, and the sender cannot use it afterwards.

```rust
use std::sync::mpsc;
use std::thread;

fn main() {
    let (tx, rx) = mpsc::channel();
    for id in 0..3 {
        let tx = tx.clone();
        thread::spawn(move || tx.send(id * 10).unwrap());
    }
    drop(tx); // otherwise the receiving loop never ends

    let mut got: Vec<i32> = rx.iter().collect();
    got.sort();
    assert_eq!(got, [0, 10, 20]);
}
```

### 3. `Arc<Mutex<T>>`: share mutable state

The data sits *inside* the lock, so it cannot be reached without locking. The lock is released when the guard is dropped.

```rust
use std::sync::{Arc, Mutex};
use std::thread;

fn main() {
    let counter = Arc::new(Mutex::new(0));
    let handles: Vec<_> = (0..8)
        .map(|_| {
            let counter = Arc::clone(&counter);
            thread::spawn(move || *counter.lock().unwrap() += 1)
        })
        .collect();
    for h in handles {
        h.join().unwrap();
    }
    assert_eq!(*counter.lock().unwrap(), 8);
}
```

- `lock()` returns a `Result` because a mutex becomes *poisoned* if a thread panics while holding it.
- `RwLock<T>` allows many readers or one writer. Atomic types suit single counters and flags.
- Keep guards short-lived. Locking the same `Mutex` twice in one thread may deadlock or panic.
- Two locks taken in different orders can still deadlock; see [[deadlocks]].

## Async

Async suits programs that mostly **wait**, such as servers with many connections. Threads suit programs that mostly **compute**.

| | Threads | Async tasks |
|---|---|---|
| Scheduled by | Operating system | A runtime library |
| Switching | Pre-emptive | Co-operative, at `.await` |
| Typical number | Up to thousands | Often many more |
| Best for | CPU-bound work | I/O-bound work |

1. **Futures are lazy.** Calling an `async fn` runs nothing until the future is awaited or handed to a runtime. `thread::spawn`, by contrast, starts at once.
2. **The compiler builds a state machine**, with one saved state for each `.await`.
3. **Rust bundles no runtime.** Tokio is the most widely used. `main` cannot itself be `async` (E0752), so a runtime's macro or `block_on` starts the first future.

This example needs the `tokio` crate, so it is shown as plain text and was not compiled:

```text
#[tokio::main]
async fn main() {
    let (a, b) = tokio::join!(fetch("a"), fetch("b")); // both progress together
    println!("{a} {b}");
}
```

Awaiting one call and then the next runs them in sequence. Use `join!` or spawned tasks for overlap.

> [!warning] Do not block an async task
> A long calculation or `std::thread::sleep` holds its worker thread, because switching happens only at `.await`. Use `tokio::time::sleep` and `tokio::task::spawn_blocking`. Do not hold a `std::sync::Mutex` guard across an `.await`.

## Compared With Other Languages

- **Kotlin:** coroutines are also co-operative, but `launch` starts work immediately, and structured scopes are built into the library. See [[kotlin-coroutines]].
- **C with pthreads:** the connection between a mutex and its data exists only in comments. Rust records it in the type.

## See Also

- [[os-processes-and-threads]] and [[cpu-scheduling-and-synchronisation]]: the underlying theory
- [[rust-memory-safety-and-unsafe]]: what the guarantees leave out
