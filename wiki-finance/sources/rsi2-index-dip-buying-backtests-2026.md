---
type: source
title: "RSI(2) Index Dip-Buying Backtests (Backtrex 2026; MQL5 2026)"
address: c-000234
domain: trading
source_type: web-research
author: "Backtrex; MQL5 blog author"
date_published: 2026-10
url: "https://backtrex.com/en/backtests/connors-rsi-2-sp-500"
confidence: low
status: ingested
created: 2026-12-18
updated: 2026-12-18
tags: [trading, rsi-2, connors, mean-reversion, sp500, win-rate-screen]
key_claims:
  - "Connors RSI(2) on the S&P 500, October 2016 – October 2026, with costs: 73 trades, 71.23% win rate, profit factor 1.43, CAGR 1.7% vs 13.5% buy-and-hold"
  - "Implied total of only about +9R (wiki arithmetic): a high win rate with too few trades and too thin an edge"
  - "MQL5 dip-buying test (RSI(2) < 10 above the 200-day SMA, 14 years, partly out of sample): NAS100 121 trades, 73% won, +0.49% a trade, about 2% a year at a careful risk level"
---

# RSI(2) Index Dip-Buying Backtests (2026)

Two independent practitioner tests of Connors's RSI(2) rule after its publication. Confidence is **low** (informal sources), but they are useful as recent out-of-sample checks.

## Backtrex: S&P 500, October 2016 – October 2026

Long when RSI(2) < 5 and the close is above the 200-day SMA; exit on a close above the 5-day average. Costs are included.

| Trades | Win rate | Profit factor | CAGR | Max drawdown | Buy-and-hold CAGR |
|---|---|---|---|---|---|
| 73 | **71.23%** | 1.43 | 1.7% | −21.5% | 13.5% |

Wiki arithmetic, with 1R = average loss: total ≈ (PF − 1) × n × (1 − p) = 0.43 × 73 × 0.2877 ≈ **+9R**, and the payoff is about 0.58.

## MQL5 blog: index dip-buying, about 14 years

Rules: long only above the 200-day average; buy when RSI(2) < 10; sell on a close above the 5-day average or after 10 days. The parameters were chosen on part of the data, and the strategy "also" made money in the years not used for selection. NAS100 made 121 trades with **73% winners** and an average of **+0.49%** a trade; at a careful risk level the profit is about **2% a year**. The full page could not be fetched, so the average loss and R are unknown.

## Screen verdict

- **Win rate ≥ 60%:** passes (71–73%).
- **Total ≥ +50R:** **fails** on S&P 500 (about +9R) and is unknown for NAS100.

The lesson: a high win rate on a single index generates too few trades to build up large R.

Used in [[research-high-win-rate-and-total-r-strategy-papers]], [[short-term-mean-reversion]] and [[larry-connors]].
