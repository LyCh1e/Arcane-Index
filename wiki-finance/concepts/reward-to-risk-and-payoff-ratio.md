---
type: concept
title: Reward-to-Risk, Payoff Ratio and Expectancy
address: c-000226
domain: trading
complexity: low
status: developing
created: 2026-12-18
updated: 2026-12-18
sources:
  - zarattini-aziz-2023-orb-qqq
  - wilcox-crittenden-2005-trend-following-stocks
  - zarattini-pagani-barbon-2025-catching-crypto-trends
  - zhang-zohren-roberts-2020-drl-futures
tags:
  - trading
  - risk-management
  - payoff-ratio
  - expectancy
  - r-multiple
related:
  - "[[technical-indicators-and-risk-sizing]]"
  - "[[research-high-return-high-rr-strategy-papers]]"
---

# Reward-to-Risk, Payoff Ratio and Expectancy

## Three quantities that are often confused

- **Planned reward-to-risk (R:R):** the distance to the target divided by the distance to the stop, fixed before entry. A 1:3 trade risks 1R to make 3R. The ORB design in [[zarattini-aziz-2023-orb-qqq]] is 1:10.
- **Realised payoff ratio:** average winning trade divided by average losing trade, measured after the fact. Papers call it "Ave. P / Ave. L" ([[zhang-zohren-roberts-2020-drl-futures]]), "win/loss ratio" or "gain-to-loss". Planned and realised ratios differ because many trades exit at a time stop or trailing stop instead of at the target.
- **Profit factor:** total gross profit divided by total gross loss. It mixes win rate and payoff ratio, so it is not a reward-to-risk measure.

## Expectancy

Expectancy per trade, in R = p × W − (1 − p) × L, where p is the win rate, W the average win and L the average loss (both in R).

The break-even win rate for payoff ratio b = W / L is **p = 1 / (1 + b)**:

| Payoff ratio | Break-even win rate |
|---|---|
| 1:1 | 50% |
| 1:2 | 33.3% |
| 1:3 | 25% |
| 1:10 | 9.1% |

A high payoff ratio is not an edge by itself. It only says how low the win rate can fall before the strategy loses money.

## Worked examples from the literature

- **Wilcox and Crittenden (2005):** p = 49.3%, W = +51.2%, L = −20.0%, so the payoff is 2.56 and expectancy is about +15% a trade ([[wilcox-crittenden-2005-trend-following-stocks]]).
- **ORB on QQQ:** p = 24% and expectancy +0.13R; with full-stop losses, the implied W is about 3.7R ([[zarattini-aziz-2023-orb-qqq]]). Gross of slippage, the 24% win rate sits only slightly above the 21% break-even rate for a 3.7:1 payoff, so small costs erase it.
- **Crypto trend ensemble:** gain-to-loss ratios of 3.7–6.7 at win rates of 40–49% ([[zarattini-pagani-barbon-2025-catching-crypto-trends]]).

## Why academic papers rarely report it

Cross-sectional and factor studies hold portfolios, not discrete trades with stops, so they report mean return, Sharpe, drawdown and sometimes the share of positive days, but not average win and average loss. Machine-learning statistical-arbitrage papers ([[krauss-do-huck-2017-statistical-arbitrage-sp500]], [[fischer-krauss-2018-lstm-sp500]]) give quartiles and CVaR instead. A reward-to-risk filter therefore excludes most of the academic literature by construction.

## See also

[[technical-indicators-and-risk-sizing]] (ATR stops and position sizing) · [[high-return-backtest-red-flags]]
