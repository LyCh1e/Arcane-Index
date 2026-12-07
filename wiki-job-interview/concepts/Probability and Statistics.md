---
type: concept
title: "Probability and Statistics"
domain: data-science
status: active
created: 2026-12-07
updated: 2026-12-07
tags: [statistics, probability]
sources: ["[[Technical Assessment Practice Set 2026-12-07]]"]
---

# Probability and Statistics

## Ordered draws without replacement

12 students (4 first-sem, 5 second, 3 third); P(second, third, first in that order):
5/12 × 3/11 × 4/10 = **1/22**.

## z-score

z = (x − μ)/σ = (0.31 − 0.395)/0.035 ≈ **−2.43** (option written −2.42). Negative because below the mean; P(z < −2.43) ≈ 0.75%.

## Sample variance

Data 70, 40, 30, 50, 10 → mean **40**; Σ(x − x̄)² = 2000.
It's a **sample**, so divide by n − 1 → **500**. (2000/5 = 400 is the population variance — a trap.)

## Sampling distributions

- Normal population → sampling distribution of the mean is **also normal**.
- Standard error σ/√n **≤ σ**.
- Sampling error is **inversely** related to accuracy.
→ true statements **2, 3, 6**.

## Related

- [[Classification Metrics and Loss]]
- [[Model Diagnostics and Regularisation]]
