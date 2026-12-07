---
type: concept
title: "Tabular ML Pipeline"
domain: data-science
status: active
created: 2026-12-07
updated: 2026-12-07
tags: [ml, classification, pandas, hackerearth]
sources: ["[[Technical Assessment Practice Set 2026-12-07]]"]
---

# Tabular ML Pipeline

**Problem — Predict the pet type.** Predict `pet_category` and `breed_category`; score = 100 × mean of weighted F1 for each.

## Features

- `days_in_shelter` = listing_date − issue_date (strong signal); issue/listing year, listing month
- `condition` NaN → −1 plus a missing flag (missingness is informative)
- `length(m)` → cm; 0 treated as missing; height-to-length ratio
- `X1`, `X2`; `color_type` label-encoded on train ∪ test

## Two-stage model

1. Predict `pet_category`.
2. Add it as a feature (true labels on train, predictions on test) to predict `breed_category`.

Model fallback: LightGBM → `HistGradientBoostingClassifier` → `RandomForestClassifier`.

## Submission

```python
submission.to_csv('submission.csv', index=False)   # returns None
print(submission.head().to_csv(index=False))       # to display
```

Columns in order `pet_sale_id, pet_category, breed_category`; cast `breed_category` (float in data) to int.

## Related

- [[Model Diagnostics and Regularisation]]
- [[Classification Metrics and Loss]]
- [[Python Debugging Lessons]]
