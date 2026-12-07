---
type: concept
title: "Balanced Binary Search Trees"
domain: dsa
status: active
created: 2026-12-07
updated: 2026-12-07
tags: [trees, red-black, avl]
sources: ["[[Technical Assessment Practice Set 2026-12-07]]"]
---

# Balanced Binary Search Trees

| | Red-black | AVL |
|---|---|---|
| Balance | loose (longest path ≤ 2 × shortest) | strict (heights differ ≤ 1) |
| Rotations per insert | ≤ 2 | ≤ 2 |
| Rotations per delete | **≤ 3** | up to **O(log n)** |
| Search | O(log n), slightly slower | O(log n), slightly faster |
| Implementation | harder (recolouring cases) | simpler |

**Write-heavy workloads** (e.g. trading system with rapid inserts/deletes) → **red-black**, because it needs **fewer rotations** while staying well balanced.

## Related

- [[Hash Tables]]
- [[Sorting Algorithms]]
