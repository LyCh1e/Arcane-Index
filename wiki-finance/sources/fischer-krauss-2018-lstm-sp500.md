---
type: source
title: "Fischer and Krauss (2018) — Deep Learning with LSTM Networks for Financial Market Predictions"
address: c-000217
domain: trading
source_type: paper
author: "Thomas Fischer, Christopher Krauss"
date_published: 2018
url: "https://doi.org/10.1016/j.ejor.2017.11.054"
confidence: high
status: ingested
created: 2026-12-18
updated: 2026-12-18
tags: [trading, machine-learning, lstm, statistical-arbitrage, sp500, high-return-screen]
key_claims:
  - "LSTM long-short (k = 10): 0.46% a day before costs, 0.26% after; 82.29% a year after costs, 1992–2015"
  - "Sharpe 5.83 before costs, 2.34 after; maximum drawdown after costs 52.33%"
  - "From 2010 the excess returns appear arbitraged away, with LSTM profit near zero after costs"
  - "Payoff ratio not reported"
---

# Fischer and Krauss (2018): LSTM on the S&P 500

*European Journal of Operational Research* 270(2), 654–669; working paper FAU 11/2017. The follow-up to [[krauss-do-huck-2017-statistical-arbitrage-sp500]], with the same universe, k = 10 design and 5 bps per half-turn costs. Confidence **high**.

## Results (December 1992 – October 2015)

| Model | Daily return before / after costs | Annual return after costs | Sharpe before / after | Max drawdown after costs |
|---|---|---|---|---|
| **LSTM** | 0.46% / 0.26% | **82.29%** | 5.83 / 2.34 | 52.33% |
| Random forest | 0.43% / 0.23% | 67.87% | 5.00 / 1.87 | 73.34% |
| DNN | 0.32% / 0.12% | 24.60% | 2.43 / 0.52 | 91.62% |
| Logistic | 0.26% / 0.06% | 7.11% | 1.70 / 0.10 | 98.84% |

LSTM had 55.74% positive days after costs.

## Decay and source of profit

The abstract states that outperformance is clear from 1992 to 2009, but that from 2010 LSTM profit fluctuates around zero after costs. Cumulative payout on 1 USD per day rose above 11 USD in 1993–2000 and to about 4 USD in 2001–2009, and stayed roughly flat in 2010–2015. The stocks the LSTM picks share high volatility and a **short-term reversal** profile, and a simple rules-based reversal strategy reproduces part of the return.

## Screen verdict

- **Return ≥ 70%:** passes for the full sample only; fails for the post-2010 period.
- **Reward-to-risk ≥ 2:1:** **not verifiable.** Quartiles, VaR and CVaR are given (5% CVaR after costs −4.50%), but not average win and average loss.

Used in [[research-high-return-high-rr-strategy-papers]] and [[high-return-backtest-red-flags]].
