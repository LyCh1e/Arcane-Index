---
type: source
title: "Zarattini and Aziz (2023) — Can Day Trading Really Be Profitable? (5-minute ORB on QQQ and TQQQ)"
address: c-000220
domain: trading
source_type: paper
author: "Carlo Zarattini, Andrew Aziz"
date_published: 2023-04-10
url: "https://papers.ssrn.com/abstract=4416622"
confidence: medium
status: ingested
created: 2026-12-18
updated: 2026-12-18
tags: [trading, day-trading, opening-range-breakout, r-multiple, high-return-screen]
key_claims:
  - "5-minute ORB on QQQ, 1% risk, 10R target or end of day: 675% total, about 31% a year, Sharpe 1.12, 2016–Feb 2023"
  - "Win rate 24% with an average of +0.13R per trade; implied payoff ratio of at least about 3.7:1"
  - "Same rules on TQQQ: about 1,485% total, 46% a year, +0.18R per trade"
  - "Commission charged but no slippage; an independent CFD replication found net expectancy near zero"
---

# Zarattini and Aziz (2023): Can Day Trading Really Be Profitable?

SSRN 4416622, first posted April 2023, revised September 2025. Working paper by [[concretum-research]] and a day-trading educator; not peer-reviewed as far as found. Confidence **medium**: clear rules, but no slippage.

## Rules

Trade in the direction of the first 5-minute candle on a break of its high (long) or low (short). The stop sits at the other end of that candle; the distance is **1R**. The target is **10R** or the close, whichever comes first. Each trade risks 1% of equity with a 4x leverage cap. The test runs from 1 January 2016 to 17 February 2023, starting at $25,000 and charging $0.0005 a share in commission with no slippage.

## Results

| Variant | Total return | Annual | Sharpe | Trades | Win rate | Mean R per trade |
|---|---|---|---|---|---|---|
| QQQ | 675% | ~31% | 1.12 | 1,795 | 24% | +0.13R |
| TQQQ | ~1,485% | ~46% | 1.18 | n/r | n/r | +0.18R |

Annualised alpha is 33% for QQQ and 47% for TQQQ, with beta not different from zero. An ATR-stop TQQQ variant shows 9,350% total, which the authors themselves call unrealistic once slippage is considered.

## Implied payoff ratio (wiki arithmetic)

Expectancy = p × W − (1 − p) × L. With p = 0.24, expectancy 0.13R and full-stop losses (L = 1R), W ≈ (0.13 + 0.76) / 0.24 ≈ **3.7R**, so the payoff ratio is about **3.7:1**. End-of-day exits make some losses smaller than 1R, which would push the ratio higher. The paper does not state average win and loss directly.

## Contradicting evidence

A 2026 replication on MQL5 (NQ, SPX, Dow, DAX and FTSE CFDs, 2015–2026) reproduced the gross edge (+0.131R and a 23.2% hit rate on NQ) but found **net expectancy indistinguishable from zero, negative on four of five markets**, once spread and slippage worth about 6–12% of risk per trade were charged. The 10R target was hit on only 2–4% of trades. This is an informal blog, so confidence is **low**, but it isolates the missing slippage assumption.

## Screen verdict

- **Return ≥ 70%:** passes on **cumulative** return (675% and 1,485%); fails on **annual** return (31% and 46%).
- **Reward-to-risk ≥ 2:1:** passes; the design is 1:10 and the implied realised payoff is about 3.7:1.

Used in [[research-high-return-high-rr-strategy-papers]], [[reward-to-risk-and-payoff-ratio]] and [[high-return-backtest-red-flags]].
