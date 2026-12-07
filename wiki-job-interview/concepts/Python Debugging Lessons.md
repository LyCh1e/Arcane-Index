---
type: concept
title: "Python Debugging Lessons"
domain: programming
status: active
created: 2026-12-07
updated: 2026-12-07
tags: [python, debugging]
sources: ["[[Technical Assessment Practice Set 2026-12-07]]"]
---

# Python Debugging Lessons

Errors hit while typing solutions into an online judge, and what each one means.

| Error | Cause | Fix |
|---|---|---|
| `cannot assign to function call` | `d(key) = v` | `d[key] = v` — square brackets index |
| `'builtin_function_or_method' object is not subscriptable` | `lst.append[x]` | `lst.append(x)` — round brackets call |
| `'int' object has no attribute 'append'` | singular name (`firstNode`) overwrote the plural list (`firstNodes`) | keep **plural for lists, singular for items** |
| `'int' object is not iterable` | `zip(firstNode, secondNode)` | `zip(firstNodes, secondNodes)` |
| `'tuple' object does not support item assignment` | wrote into the key tuple | write into the result list: `subtreeIdOf[node] = id` |
| `unexpected indent` | multi-line comprehension broken while retyping | replace with a plain `for` loop |
| `array assignment index out of range` | prefix array sized `N + 1` but indexed at `N + 1` | size it `N + 2` |
| `DataFrame has no attribute 'data'` | `index=df.data` | `index=df.index` |
| `KeyError: 'issue_data'` / `'height_cm'` | typo / mixing source column with new feature name | read `df['height(cm)']`, write `features['height_cm']` |
| Output `1` instead of `4` | BFS appended the wrong variable (`visitOrder` = `[1,1,1,1,1]`) | append `neighbourNode`, not `currentNode` |

> [!key-insight] Rules of thumb
> - `( )` **calls**, `[ ]` **indexes**.
> - Python treats `existingId` and `existingID` as different names.
> - In Jupyter, **re-run the cell that defines a function** after editing it.
> - Copy-paste tested code instead of retyping it.

## Related

- [[Python Language Behaviours]]
- [[Python Performance on Online Judges]]
