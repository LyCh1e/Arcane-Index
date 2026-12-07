---
type: concept
title: "Tree Hashing for Unique Subtrees"
domain: coding-problems
status: active
created: 2026-12-07
updated: 2026-12-07
tags: [trees, hashing, hackerearth]
sources: ["[[Technical Assessment Practice Set 2026-12-07]]"]
---

# Tree Hashing for Unique Subtrees

**Problem — Count Unique Rooted Subtrees.** Rooted tree, N ≤ 10⁵ nodes with values; count distinct subtrees (same shape + same values). Signature: `Count_subtree(N, node, connections)`.

## Idea: canonical IDs bottom-up

Signature of a node = `(value, sorted tuple of children's IDs)`. Map each new signature to a new integer ID; answer = number of distinct signatures. Sorting makes child order irrelevant.

Sample (values `5 5 3 3`, edges 1-2, 1-3, 3-4) → leaf 5, leaf 3, 3→3, whole tree → **4**.

```python
def Count_subtree(N, node, connections):
    firstNodes, secondNodes = [], []
    degreeCount = [0] * (N + 2)
    for edge in connections:
        a, b = int(edge[0]), int(edge[1])
        firstNodes.append(a); secondNodes.append(b)
        degreeCount[a] += 1; degreeCount[b] += 1

    neighbourStart = [0] * (N + 2)
    total = 0
    for v in range(1, N + 1):
        neighbourStart[v] = total
        total += degreeCount[v]
    neighbourStart[N + 1] = total
    neighbourList = [0] * total
    writePos = neighbourStart[:]
    for a, b in zip(firstNodes, secondNodes):
        neighbourList[writePos[a]] = b; writePos[a] += 1
        neighbourList[writePos[b]] = a; writePos[b] += 1

    parentOf = [0] * (N + 1); parentOf[1] = -1
    order = [1]; add = order.append
    for u in order:                       # BFS by iterating while appending
        p = parentOf[u]
        for w in neighbourList[neighbourStart[u]:neighbourStart[u + 1]]:
            if w != p:
                parentOf[w] = u; add(w)

    subtreeIdOf = [0] * (N + 1)
    table = {}
    for u in reversed(order):             # children before parents
        p = parentOf[u]
        childIds = [subtreeIdOf[w]
                    for w in neighbourList[neighbourStart[u]:neighbourStart[u + 1]]
                    if w != p]
        childIds.sort()
        key = (node[u - 1], tuple(childIds))
        sid = table.get(key)
        if sid is None:
            sid = len(table); table[key] = sid
        subtreeIdOf[u] = sid
    return len(table)
```

O(N log N) time, O(N) space. Verified: sample → 4; random 10⁵-node tree ≈ 0.3 s.

> [!note] Interpretation risk
> The sample explanation also counted every node *alone* as a single-node subtree. Both readings give 4 on the sample. Variant: also insert `(value, ())` for every node.

## Related

- [[Python Performance on Online Judges]]
- [[Graph Representations]]
- [[Python Debugging Lessons]]
