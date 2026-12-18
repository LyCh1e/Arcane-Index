---
type: source
title: "IBS Mean Reversion on ES Futures — 2026 replication (Alpha Algo Trading Research)"
address: c-000233
domain: trading
source_type: web-research
author: "Alpha Algo Trading Research"
date_published: 2026
url: "https://algotr.substack.com/p/the-mean-reversion-portfolio-that"
confidence: low
status: ingested
created: 2026-12-18
updated: 2026-12-18
tags: [trading, internal-bar-strength, ibs, mean-reversion, es-futures, win-rate-screen]
key_claims:
  - "ES single contract, no compounding (since 1998): 765 trades, 67.32% win rate, profit factor 1.72, average trade $382.61, net $292,695"
  - "Implied payoff about 0.83 and about +180R in total (wiki arithmetic, 1R = average loss)"
---

# IBS on ES Futures (2026 replication)

A Substack strategy write-up whose portfolio is described as having had "only one losing year since 1998". Costs, rules and stop are not visible in the free text, so confidence is **low**. The idea comes from [[pagonidis-2013-ibs-effect]].

## Results (ES, single contract, no compounding)

The test made 765 trades with a **67.32% win rate**, a profit factor of 1.72, an average trade of $382.61, a total net profit of $292,695 and a largest win of $11,400. The figures are consistent: 292,695 / 765 = $382.6.

## Derived figures (wiki arithmetic)

Payoff = PF × (1 − p) / p = 1.72 × 0.3268 / 0.6732 ≈ **0.83**.

The average loss is about $1,626 (gross loss = net / 0.72 ≈ $406,500, spread over about 250 losing trades). With 1R set to the average loss:

- R per trade = (PF − 1) × (1 − p) ≈ 0.235R
- **Total ≈ 765 × 0.235 ≈ +180R**

## Screen verdict

- **Win rate ≥ 60%:** passes (67%).
- **Total ≥ +50R:** passes on loss-normalised R.

> [!gap] The free text does not show the cost model or the test end date.

Used in [[research-high-win-rate-and-total-r-strategy-papers]] and [[short-term-mean-reversion]].
