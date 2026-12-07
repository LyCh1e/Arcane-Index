---
type: concept
title: "Python Language Behaviours"
domain: programming
status: active
created: 2026-12-07
updated: 2026-12-07
tags: [python]
sources: ["[[Technical Assessment Practice Set 2026-12-07]]"]
---

# Python Language Behaviours

## `super()`

Calls methods from the **parent class** — strictly, the **next class in the MRO**.

```python
class Dog(Animal):
    def __init__(self, name, breed):
        super().__init__(name)
        self.breed = breed
```

## Inheritance + `print` (OOP Hard)

`Employee` overrides `isEmployee()` → `True`; inherits `getName()`.
`print(a, b, c)` prints `str()` of each, space-separated, **no quotes**:

```
Person1 True E101
```

## Installing packages in Jupyter

`%pip install pkg` (preferred — targets the kernel's environment) or `!pip install pkg`. Restart the kernel if the import still fails.

## Generators are single-use

```python
gen_1 = my_generator(5)      # yields 0..4
next(gen_1) + next(gen_1) + next(gen_1) + list(gen_1)[0] + list(gen_1)[1]
```

`next` ×3 → 0, 1, 2; `list(gen_1)` → `[3, 4]` (exhausts it); second `list(gen_1)` → `[]` → **`IndexError`** ("accessing an empty list").

## Assignment copies references, not objects

```python
DEFAULT_IN_PREM = {"Medisave": 5}
bob_premium = DEFAULT_IN_PREM        # same dict!
bob_premium["Medisave"] = 10
X = bob_premium["Medisave"] + DEFAULT_IN_PREM["Medisave"]   # 20
```

Use `.copy()` / `copy.deepcopy()` for independence (then X = 15).

## `to_csv()` returns `None` when given a path

`print(df.to_csv('file.csv'))` prints `None`; `print(df.to_csv(index=False))` prints the text.

## Related

- [[Python Debugging Lessons]]
- [[Java and C++ Concurrency and Generics]]
