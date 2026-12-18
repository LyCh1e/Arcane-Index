---
type: source
title: "Connors and Alvarez (2009) High Probability ETF Trading pattern on ES and TY futures — 2026 replication with separate long and short sides"
address: c-000247
domain: trading
source_type: web-research
author: "Larry Connors, Cesar Alvarez (rules); Alpha Algo Trading Research (replication)"
date_published: 2026
url: "https://algotr.substack.com/p/this-simple-2009-strategy-still-wins"
confidence: low
status: ingested
created: 2026-12-18
updated: 2026-12-18
tags: [trading, mean-reversion, connors, es-futures, ty-futures, short-side, long-short-split]
key_claims:
  - "ES (from 1997): net $134,800, 74.41% wins, profit factor 2.48, average trade $638.86 (long and short combined)"
  - "TY 10-year note (from 2001): net $214,219, 75.79% wins, profit factor 2.71"
  - "TY short side alone: 75 trades, 81.33% wins, profit factor 3.14, net $90,312.50; about +30R in total (wiki arithmetic)"
  - "Rules, costs and stops are paywalled"
---

# Connors–Alvarez ETF pattern on ES and TY futures (2026 replication)

A Substack replication of a mean-reversion pattern from Connors and Alvarez's *High Probability ETF Trading* (2009), run on futures. Rules, costs and stops are paywalled, so confidence is **low**. It is the only source in this screen that reports a **short side separately** with trade statistics.

## Results (single contract)

| Market / side | Trades | Win rate | Profit factor | Net profit | Average trade |
|---|---|---|---|---|---|
| ES, long + short (from 1997) | n/r | 74.41% | 2.48 | $134,800 | $638.86 |
| TY, long + short (from 2001) | n/r | 75.79% | 2.71 | $214,218.75 | $1,127.47 |
| **TY, short only** | **75** | **81.33%** | **3.14** | **$90,312.50** | n/r |
| TY, long only (derived) | n/r | n/r | n/r | ≈ $123,906 | n/r |

The combined portfolio (1 ES + 5 TY) has a 75.06% win rate, a profit factor of 2.61 and a maximum drawdown of $14,796.87.

## Total R for the TY short side (wiki arithmetic)

With 1R = the average loss, total R = (PF − 1) × n × (1 − p) = 2.14 × 75 × 0.1867 ≈ **+30R**. The average short trade earns about 0.40R.

## Screen verdict (short side)

- **Screen A:** the win rate passes (81%), but total R fails (about +30R, below +50R), because there are only 75 short trades in about 25 years.
- **Screen B:** fails; annual return and payoff are not reported, and the implied payoff is about 0.72.

Used in [[research-long-only-vs-short-only-perp-and-futures-strategies]] and [[short-term-mean-reversion]].
