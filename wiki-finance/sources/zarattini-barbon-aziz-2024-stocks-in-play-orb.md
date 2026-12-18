---
type: source
title: "Zarattini, Barbon and Aziz (2024) — A Profitable Day Trading Strategy for the U.S. Equity Market (Stocks in Play ORB)"
address: c-000221
domain: trading
source_type: paper
author: "Carlo Zarattini, Andrea Barbon, Andrew Aziz"
date_published: 2024-02
url: "https://papers.ssrn.com/sol3/papers.cfm?abstract_id=4729284"
confidence: medium
status: ingested
created: 2026-12-18
updated: 2026-12-18
tags: [trading, day-trading, opening-range-breakout, stocks-in-play, relative-volume, high-return-screen]
key_claims:
  - "5-minute ORB on the top 20 Stocks in Play: 1,637% total, 41.6% IRR, Sharpe 2.81, max drawdown 12%, 2016–2023"
  - "Hit ratio 48.4%; average win and loss not reported"
  - "15-minute ORB earned 272%; 30- and 60-minute versions were weak (21% and 39% total)"
  - "Commission $0.0035 a share; slippage not mentioned"
---

# Zarattini, Barbon and Aziz (2024): Stocks in Play ORB

SSRN 4729284; Swiss Finance Institute Research Paper 24-98. Andrea Barbon is at the University of St. Gallen. A working paper, so confidence is **medium**.

## Rules

The universe is more than 7,000 US stocks from 2016 to 2023. Each day it trades only **Stocks in Play**: open above $5, 14-day average volume of at least 1M shares, ATR above $0.50, and Relative Volume of at least 100%, keeping the top 20 by Relative Volume. Entry is a stop order at the 5-minute opening-range high or low, in the direction of the first candle (dojis are skipped). The stop is **10% of the 14-day ATR**; there is no profit target, so trades exit at the close. Risk is 1% per position with a 4x leverage cap and commission of $0.0035 a share.

## Results

| Version | Total return | IRR | Sharpe | Hit ratio | Max drawdown |
|---|---|---|---|---|---|
| **5-minute** | **1,637%** | 41.6% | 2.81 | 48.4% | 12% |
| 15-minute | 272% | 17.4% | 1.43 | 44.7% | 11% |
| 30-minute | 21% | 2.3% | 0.21 | 42.4% | 35% |
| 60-minute | 39% | 4.1% | 0.40 | 42.3% | 21% |

The 5-minute version earned an annualised alpha of 35.8% with zero beta, against a 198% total return for the S&P 500 over the same period.

## Screen verdict

- **Return ≥ 70%:** passes on **cumulative** return (1,637%); fails on **annual** return (41.6%).
- **Reward-to-risk ≥ 2:1:** **not verifiable.** With a 48.4% hit rate, any positive expectancy only requires a payoff above about 1.07:1, so the realised ratio could be well under 2:1.

> [!gap] The very tight stop (10% of ATR) and the absence of slippage make this the result most exposed to execution costs.

Used in [[research-high-return-high-rr-strategy-papers]].
