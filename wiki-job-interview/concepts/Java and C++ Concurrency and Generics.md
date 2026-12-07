---
type: concept
title: "Java and C++ Concurrency and Generics"
domain: programming
status: active
created: 2026-12-07
updated: 2026-12-07
tags: [java, cpp, concurrency]
sources: ["[[Technical Assessment Practice Set 2026-12-07]]"]
---

# Java and C++ Concurrency and Generics

## `ConcurrentHashMap`

Thread-safe **without external synchronisation**: lock-free reads, CAS + per-bin locks on writes, atomic `putIfAbsent` / `computeIfAbsent` / `merge`. `ArrayList`, `HashMap`, `TreeMap` are **not** thread-safe.

## Bounded generics + auto-unboxing

```java
class IntegerBox<I extends Integer> extends Box<I> {
    int getIncrementedValue() { return getContent() + 1; }
}
// (7 + 1) * (3 + 1)
```

Compiles fine (`I extends Integer` unboxes to `int`) → **32**.

## C++ `std::lock_guard`

**RAII wrapper**: locks a mutex on construction, unlocks automatically when it goes out of scope (even on exceptions). Read-write locks are `std::shared_mutex` + `std::shared_lock`.

```cpp
void safe_increment() {
    std::lock_guard<std::mutex> lock(m);
    ++counter;
}   // unlocked here
```

## Related

- [[Python Language Behaviours]]
- [[Hash Tables]]
