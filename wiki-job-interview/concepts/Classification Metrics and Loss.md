---
type: concept
title: "Classification Metrics and Loss"
domain: data-science
status: active
created: 2026-12-07
updated: 2026-12-07
tags: [ml, metrics, cross-entropy]
sources: ["[[Technical Assessment Practice Set 2026-12-07]]"]
---

# Classification Metrics and Loss

## Precision / recall vs an "all YES" baseline

20% YES; new model: TP 190, FP 40, FN 10, TN 760.

| | Precision | Recall |
|---|---|---|
| Baseline (all YES) | 0.20 (= positive rate) | **1.00** (never misses) |
| New model | 190/230 ≈ 0.83 | 190/200 = 0.95 |

→ **higher precision, lower recall** than baseline.

## Average cross-entropy (natural log)

Take p(true class) per point: 0.9983, 0.9933, 0.9526 → −ln: 0.00170, 0.00672, 0.04856 → mean **0.01899**.
Large options (2.1, 2.7) come from using the **wrong-class** probability.

## Related

- [[Model Diagnostics and Regularisation]]
- [[Probability and Statistics]]
