---
type: concept
title: "Sorting Algorithms"
domain: dsa
status: active
created: 2026-12-07
updated: 2026-12-07
tags: [sorting, complexity]
sources: ["[[Technical Assessment Practice Set 2026-12-07]]"]
---

# Sorting Algorithms

## Merge sort

Split in half recursively, merge sorted halves in O(n).
T(n) = 2T(n/2) + O(n) → **O(n log n)** in all cases; **O(n)** extra space (slices).

## Radix sort (LSD)

d passes (digits of the max), each O(n + 10) bucket distribution:
- Time **O(nd)**
- Space **O(n + k)**, k = 10 buckets — the quiz wrote it as **O(n + d)**.

## Related

- [[Array Rotation Reversal Algorithm]]
- [[Balanced Binary Search Trees]]
