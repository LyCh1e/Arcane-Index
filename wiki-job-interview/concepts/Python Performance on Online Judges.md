---
type: concept
title: "Python Performance on Online Judges"
domain: programming
status: active
created: 2026-12-07
updated: 2026-12-07
tags: [python, performance, hackerearth]
sources: ["[[Technical Assessment Practice Set 2026-12-07]]"]
---

# Python Performance on Online Judges

Lessons from hitting **Memory limit exceeded** (274 MB vs 256 MB) and **Time limit exceeded** on N = 10⁵ trees in Python.

## Memory

- 10⁵ separate small lists (`[[] for _ in range(N)]`) are expensive — each list has its own overhead.
- Use a **flat CSR adjacency**: `neighbourStart[v] … neighbourStart[v+1]` slices into one `neighbourList`.
- Drop per-node child lists; read child IDs directly from the neighbour slice.

## Speed

- `array('i')` saves memory but each read **boxes a new int** → slower than a list. Flat **lists** balance both.
- Prefer **slicing** (`lst[a:b]`, done in C) over `range()` + indexing.
- BFS without a queue index: `for node in order: ... order.append(child)` (iterating while appending works).
- Bind hot methods locally: `add = order.append`, `get = d.get`.
- Convert input with `int()` **once**; iterative traversal (no recursion limit).

Result: random 10⁵-node tree in ≈ **0.3 s**.

## Related

- [[Tree Hashing for Unique Subtrees]]
- [[Graph Representations]]
- [[Python Debugging Lessons]]
