---
type: concept
title: Red Flags in High-Return Strategy Backtests
address: c-000227
domain: trading
complexity: medium
status: developing
created: 2026-12-18
updated: 2026-12-18
sources:
  - krauss-do-huck-2017-statistical-arbitrage-sp500
  - fischer-krauss-2018-lstm-sp500
  - jiang-xu-liang-2017-drl-crypto-portfolio
  - zarattini-aziz-2023-orb-qqq
  - liu-tsyvinski-wu-2022-crypto-risk-factors
  - kurth-et-al-2026-is-trend-still-your-friend
tags:
  - trading
  - backtesting
  - overfitting
  - transaction-costs
  - alpha-decay
related:
  - "[[research-high-return-high-rr-strategy-papers]]"
  - "[[moving-average-trading-evidence]]"
  - "[[reward-to-risk-and-payoff-ratio]]"
---

# Red Flags in High-Return Strategy Backtests

Every paper found since 2000 with returns above 70% a year shows at least one of the patterns below. Use them as a checklist before trusting a headline figure.

## 1. Costs that change the answer

- Krauss et al. (2017): the ensemble earns **185.9% a year before costs and 73.0% after**, at only 5 bps per half-turn ([[krauss-do-huck-2017-statistical-arbitrage-sp500]]).
- ORB on QQQ: the paper charges commission but no slippage; one replication with 6–12% of risk per trade in spread and slippage turns +0.13R into about zero ([[zarattini-aziz-2023-orb-qqq]]).
- **Check:** does the paper report results both before and after costs, and does it include slippage as well as commission?

## 2. Alpha decay after discovery

- The ML statistical arbitrage of Krauss et al. went from 233.5% a year (1992–2001) to −18.0% (2010–2015). Fischer and Krauss (2018) find LSTM profits near zero after costs from 2010 ([[fischer-krauss-2018-lstm-sp500]]).
- Crypto momentum looks large in 2014–2018 samples ([[liu-tsyvinski-wu-2022-crypto-risk-factors]]) but later work finds it insignificant after mid-2020.
- Fast trend signals broke after 2008/09 ([[kurth-et-al-2026-is-trend-still-your-friend]]).
- **Check:** does the paper show sub-period results, and does the edge survive after the sample used by earlier papers?

## 3. Very short test windows

- Jiang et al. (2017) report a 4-fold gain over **50 days** ([[jiang-xu-liang-2017-drl-crypto-portfolio]]). A short window can capture a single market regime.
- **Check:** does the test cover at least one bull market, one bear market and one sideways market?

## 4. Leverage manufacturing the headline

- The same ORB edge earns 31% a year on QQQ and 46% on 3x TQQQ; an ATR variant on TQQQ shows 9,350% in total. Leverage raises the return without improving the edge per trade.
- **Check:** compare Sharpe ratios and mean R per trade rather than raw returns.

## 5. Cumulative versus annual figures

"1,985%" (SPY intraday momentum) is **19.6% a year** over 17 years. Total returns over long samples look enormous even for modest annual rates. Compound annual growth from a total return R over n years is (1 + R)^(1/n) − 1.

## 6. Missing trade-level statistics

Most high-return papers omit average win and average loss, so their reward-to-risk ratio cannot be checked ([[reward-to-risk-and-payoff-ratio]]).
