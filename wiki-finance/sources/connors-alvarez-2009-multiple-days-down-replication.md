---
type: source
title: "Connors and Alvarez (2009) Multiple Days Down — 2026 futures replication (Alpha Algo Trading Research)"
address: c-000232
domain: trading
source_type: web-research
author: "Larry Connors, Cesar Alvarez (rules); Alpha Algo Trading Research (replication)"
date_published: 2026-06
url: "https://algotr.substack.com/p/this-2009-trading-strategy-still"
confidence: low
status: ingested
created: 2026-12-18
updated: 2026-12-18
tags: [trading, mean-reversion, connors, es-futures, nq-futures, win-rate-screen]
key_claims:
  - "ES (from 1997): 206 trades, 75.24% win rate, profit factor 2.60, average win $1,207, average loss $1,413"
  - "NQ (from 1999): 188 trades, 75.00% win rate, profit factor 3.33, average win $2,008, average loss $1,807"
  - "More than half of each record falls after the 2009 publication (about 17 years out of sample)"
  - "Loss-normalised total R (wiki arithmetic): about +81R on ES and +110R on NQ"
  - "Rules, costs and stop are behind a paywall"
---

# Multiple Days Down (Connors and Alvarez 2009): futures replication

The rules come from Connors and Alvarez's book *Short Term Trading Strategies That Work* (2009), which is not a peer-reviewed paper. The data comes from a 2026 Substack replication whose exact rules, costs and stop are paywalled, so confidence is **low**. The replication is included because it publishes the trade statistics that the screen needs and because most of its record falls after the rules were published.

## Concept

A long-only dip buyer. It enters after several consecutive down closes while the broader market is in an uptrend, and exits on a short-term bounce. The model is in the market about 9% of the time.

## Results (single contract, no compounding)

| Market | Trades | Win rate | Profit factor | Average trade | Average win | Average loss | Payoff |
|---|---|---|---|---|---|---|---|
| ES (1997–2026) | 206 | **75.24%** | 2.60 | $558.43 | $1,207.18 | $1,413.24 | 0.85 |
| NQ (1999–2026) | 188 | **75.00%** | 3.33 | $1,053.99 | $2,007.52 | $1,806.60 | 1.11 |

The combined ES + NQ portfolio has a maximum drawdown of $19,402.50 and a return-to-drawdown ratio of 16.14. The longest losing streak is three trades on ES and two on NQ.

## Total R (wiki arithmetic)

The model has no published fixed stop, so 1R is set to the **average loss**. R per trade = average trade ÷ average loss:

- ES: 558.43 / 1,413.24 ≈ 0.395R per trade, so **206 × 0.395 ≈ +81R**
- NQ: 1,053.99 / 1,806.60 ≈ 0.583R per trade, so **188 × 0.583 ≈ +110R**

## Screen verdict

- **Win rate ≥ 60%:** passes (75%).
- **Total ≥ +50R:** passes on loss-normalised R.

> [!gap] Costs and slippage are not stated, and the rules are paywalled, so the numbers cannot be checked independently.

Used in [[research-high-win-rate-and-total-r-strategy-papers]], [[short-term-mean-reversion]] and [[larry-connors]].
