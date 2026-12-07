---
type: concept
title: "Model Diagnostics and Regularisation"
domain: data-science
status: active
created: 2026-12-07
updated: 2026-12-07
tags: [ml, overfitting, regularisation, xgboost]
sources: ["[[Technical Assessment Practice Set 2026-12-07]]"]
---

# Model Diagnostics and Regularisation

## Overfitting (train 1%, test 11%)

Do: **add more data**, **add regularisation/dropout**, **try a different architecture/algorithm**.
Don't: reduce data, train more epochs (use early stopping instead).

## "Too good to be true" — 90% importance on one feature

Likely **data leakage**. Appropriate: EDA on how feature A is derived; drop A and retrain to compare.
**Inappropriate:** removing the zero-importance features; deploying as-is.

## L1 vs L2

- Coefficients become **exactly 0** → **L1 / Lasso** (feature selection).
- All coefficients **shrink, none zero** → **L2 / Ridge**.

## XGBoost complexity parameters

Docs: control complexity directly with **`max_depth`, `min_child_weight`, `gamma`**; add randomness with `subsample`, `colsample_bytree`.
No option matched exactly; chosen **max_depth, min_child_weight, subsample** (low confidence).

## Imputing "recency" (days since last purchase)

Missing = no purchase in a year = *least* recent → impute **maximum** (≈ 365), optionally plus a flag. Mean/median/min misrepresent inactive customers.

## Outliers under MSE

Model `1500 + 100 × Age`; squared errors 36, 100, 1, 25, 100 and **16,000,000** (F: 8000 vs 4000) → outlier share ≈ **99.9%**.

## Related

- [[Classification Metrics and Loss]]
- [[Tabular ML Pipeline]]
- [[Probability and Statistics]]
