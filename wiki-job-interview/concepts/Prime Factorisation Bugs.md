---
type: concept
title: "Prime Factorisation Bugs"
domain: dsa
status: active
created: 2026-12-07
updated: 2026-12-07
tags: [debugging, number-theory]
sources: ["[[Technical Assessment Practice Set 2026-12-07]]"]
---

# Prime Factorisation Bugs

Buggy code meant to print prime factors in descending order (90 → `[5, 3, 3, 2]`). Bugs on **lines 6, 10, 15, 18**:

| Line | Buggy | Fixed |
|---|---|---|
| 6 | `if n % 2 != 0:` | `while n % 2 == 0:` |
| 10 | `range(3, int(math.sqrt(n))+1, 3)` | step **2** |
| 15 | `if n > 3:` | `if n > 2:` (else a leftover 3 is lost) |
| 18 | `return factors[-1::]` (last element only) | `return factors[::-1]` |

Line 8 `int(n / 2)` works for normal ints (cleaner: `n // 2`) — not counted as a bug.

## Related

- [[Python Language Behaviours]]
