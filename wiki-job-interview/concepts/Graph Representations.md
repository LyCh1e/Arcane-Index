---
type: concept
title: "Graph Representations"
domain: dsa
status: active
created: 2026-12-07
updated: 2026-12-07
tags: [graphs, adjacency-list]
sources: ["[[Technical Assessment Practice Set 2026-12-07]]"]
---

# Graph Representations

## Weighted edges in an adjacency list

Store **(neighbour, weight) pairs** in each list — O(V + E) space, weight available during traversal (Dijkstra, Prim).

```python
graph = {'A': [('B', 4), ('C', 2)], 'B': [('C', 5)], 'C': [('A', 1)]}
```

A separate V × V weight matrix costs O(V²), defeating the purpose of a list.

## CSR (compressed sparse row) layout

Flat arrays for large graphs: count degrees → prefix sums into `neighbourStart` → fill `neighbourList` with a moving write position. See [[Python Performance on Online Judges]].

## Related

- [[Tree Hashing for Unique Subtrees]]
- [[Python Performance on Online Judges]]
