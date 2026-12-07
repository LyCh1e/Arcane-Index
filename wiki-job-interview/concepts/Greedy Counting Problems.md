---
type: concept
title: "Greedy Counting Problems"
domain: coding-problems
status: active
created: 2026-12-07
updated: 2026-12-07
tags: [greedy, number-theory, hackerearth]
sources: ["[[Technical Assessment Practice Set 2026-12-07]]"]
---

# Greedy Counting Problems

## Component Assembly Challenge — `Resource(A, B, C)`

Groups of 3: all same type or all different. Maximise groups (A, B, C ≤ 10⁹). Same as Codeforces 322B *Ciel and Flowers*.

Insight: 3 mixed groups = same components as 3 identical triples → never make ≥ 3 mixed. Try k = 0, 1, 2:

```python
def Resource(A, B, C):
    best = 0
    for k in range(0, min(2, min(A, B, C)) + 1):
        best = max(best, k + (A-k)//3 + (B-k)//3 + (C-k)//3)
    return best
```

Example A=4, B=4, C=5 → k=1 gives **4** (pure triples give 3).

## Square investment — `solution(N)`

Count pairs (i, j), 1 ≤ i, j ≤ N, with i·j a perfect square.
Insight: i·j is a square ⇔ i and j have the **same square-free part**. Group 1..N by square-free part; a group of size c gives **c²** ordered pairs.

```python
def solution(N):
    sf = list(range(N + 1))
    f = 2
    while f * f <= N:
        sq = f * f
        for m in range(sq, N + 1, sq):
            while sf[m] % sq == 0:
                sf[m] //= sq
        f += 1
    count = [0] * (N + 1)
    for x in range(1, N + 1):
        count[sf[x]] += 1
    return sum(c * c for c in count)
```

Verified: N=3 → 3, N=4 → 6, matches brute force for N < 80; N = 10⁵ in ≈ 0.02 s.

## Related

- [[Tree Hashing for Unique Subtrees]]
- [[Distributed Scheduling Makespan]]
