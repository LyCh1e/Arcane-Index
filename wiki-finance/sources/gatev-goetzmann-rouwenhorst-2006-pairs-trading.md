---
type: source
title: "Gatev, Goetzmann and Rouwenhorst (2006) — Pairs Trading: Performance of a Relative-Value Arbitrage Rule"
address: c-000230
domain: trading
source_type: paper
author: "Evan Gatev, William N. Goetzmann, K. Geert Rouwenhorst"
date_published: 2006
url: "https://econpapers.repec.org/RePEc:oup:rfinst:v:19:y:2006:i:3:p:797-827"
confidence: high
status: ingested
created: 2026-12-18
updated: 2026-12-18
tags: [trading, pairs-trading, statistical-arbitrage, mean-reversion, win-rate-screen]
key_claims:
  - "Distance-method pairs trading, 1962–2002: average annualised excess returns of up to 11% for self-financing portfolios of pairs"
  - "Top-20 portfolio, fully invested: 1.44% a month, with only 15% of months negative (26% for the top 5)"
  - "About two round trips per pair per six-month period; no stop-loss"
  - "No trade-level win rate or average win/loss is reported, so total R cannot be computed"
---

# Gatev, Goetzmann and Rouwenhorst (2006): Pairs Trading

*Review of Financial Studies* 19(3), 797–827. The reference paper for pairs trading. Peer-reviewed, so confidence is **high**. The 1963–2002 sample is foundational but **stale** for current markets.

## Rules

Each formation period matches every stock with the partner that minimises the summed squared distance between their normalised price series. A position opens when a pair diverges by **two historical standard deviations** and closes at the next crossing, at the end of the six-month trading period, or on delisting. There is **no stop-loss**.

## Results (July 1963 – December 2002, 474 months)

| Portfolio (fully invested, no wait) | Mean monthly excess | SD | Months negative |
|---|---|---|---|
| Top 5 pairs | 1.31% | 2.28% | 26% |
| Top 20 pairs | 1.44% | 1.69% | **15%** |

Waiting one day before trading cuts the means to 0.75% and 0.90% a month and raises the negative months to 35% and 23%; the authors partly attribute the drop to bid-ask bounce. Estimated costs are about 162 bp per pair per round trip, after which net profits are still significant. Pairs make about 2.0 round trips per six-month period and stay open about 3.75 months.

## Screen verdict

- **Win rate ≥ 60%:** not reported per trade. The share of **positive months** (74–85%) passes, but a month is not a trade.
- **Total ≥ +50R:** **not computable.** Without a stop there is no 1R, and the paper gives no average loss per trade.

Later work (for example Do and Faff 2010) reports that returns fall over time; this page does not cover it.

Used in [[research-high-win-rate-and-total-r-strategy-papers]] and [[short-term-mean-reversion]].
