---
type: concept
title: "Distributed Scheduling Makespan"
domain: coding-problems
status: active
created: 2026-12-07
updated: 2026-12-07
tags: [scheduling, distributed]
sources: ["[[Technical Assessment Practice Set 2026-12-07]]"]
---

# Distributed Scheduling Makespan

**Q:** 10 partitions (5 × 2 GB, 3 × 5 GB, 2 × 10 GB), 3 units, 1 min/GB + 1 min overhead per partition. Minimum time?

Task times: 3, 3, 3, 3, 3, 6, 6, 6, 11, 11 → total **55**.
Lower bound ⌈55/3⌉ = 19. 19 is impossible: units holding the 11s can add at most 8 → ≤ 17 each, leaving 21 for the third.

| Unit | Tasks | Time |
|---|---|---|
| 1 | 11 + 6 + 3 | 20 |
| 2 | 11 + 6 + 3 | 20 |
| 3 | 6 + 3 + 3 + 3 | 15 |

Answer **20 mins**.

## Related

- [[Greedy Counting Problems]]
