---
type: concept
title: "Array Rotation Reversal Algorithm"
domain: dsa
status: active
created: 2026-12-07
updated: 2026-12-07
tags: [arrays, rotation]
sources: ["[[Technical Assessment Practice Set 2026-12-07]]"]
---

# Array Rotation Reversal Algorithm

Left-rotate by d with three reversals (O(n) time, O(1) space):

1. reverse `arr[0 .. d-1]`
2. reverse `arr[d .. n-1]`
3. reverse whole array

`[1,2,3,4,5,6,7]`, d = 2 → `[2,1,7,6,5,4,3]` → **`3 4 5 6 7 1 2`**.

## Related

- [[Sorting Algorithms]]
