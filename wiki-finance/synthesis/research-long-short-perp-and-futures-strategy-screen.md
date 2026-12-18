---
type: synthesis
title: "Research: Long-and-Short Strategies on Perpetual Futures and Futures Against the Two Screens"
address: c-000246
domain: trading
created: 2026-12-18
updated: 2026-12-18
tags:
  - research
  - trading
  - strategy-screen
  - perpetual-futures
  - futures
  - long-short
  - autoresearch
status: developing
related:
  - "[[research-high-return-high-rr-strategy-papers]]"
  - "[[research-high-win-rate-and-total-r-strategy-papers]]"
  - "[[crypto-carry-and-funding-arbitrage]]"
  - "[[perpetual-futures]]"
  - "[[he-manela-ross-von-wachter-2024-fundamentals-of-perpetual-futures]]"
  - "[[schmeling-schrimpf-todorov-2025-crypto-carry]]"
  - "[[moskowitz-ooi-pedersen-2012-time-series-momentum]]"
  - "[[bui-nguyen-2026-adaptivetrend-crypto-perps]]"
  - "[[omole-enke-2024-deep-learning-bitcoin-direction]]"
  - "[[deng-2025-autoquant-perp-backtest-realism]]"
  - "[[high-return-backtest-red-flags]]"
  - "[[research-long-only-vs-short-only-perp-and-futures-strategies]]"
sources:
  - "[[he-manela-ross-von-wachter-2024-fundamentals-of-perpetual-futures]]"
  - "[[schmeling-schrimpf-todorov-2025-crypto-carry]]"
  - "[[moskowitz-ooi-pedersen-2012-time-series-momentum]]"
  - "[[bui-nguyen-2026-adaptivetrend-crypto-perps]]"
  - "[[omole-enke-2024-deep-learning-bitcoin-direction]]"
  - "[[deng-2025-autoquant-perp-backtest-realism]]"
---

# Research: Long-and-Short Strategies on Perps and Futures

## Overview

> [!note] For long-only and short-only strategies scored **separately**, see [[research-long-only-vs-short-only-perp-and-futures-strategies]].


This third screen keeps only strategies that trade **both long and short on perpetual futures or dated futures**, and tests them against both earlier screens:

- **Screen A:** win rate ≥ 60% and ≥ +50R in total.
- **Screen B:** ≥ 70% a year and a payoff ratio of at least 2:1.

**No study found passes either screen.** Most long/short perp research is hedged carry or arbitrage, which has no stop and no trade statistics, and loses most of its return once costs are charged. Directional long/short systems on perps and futures win 41–54% of trades and earn 10–40% a year. The two Screen A passes from the previous screen (Multiple Days Down and IBS on ES and NQ) are **long-only**, so they drop out here.

> [!note] This is a literature screen, not investment advice. Leveraged perps add liquidation risk that backtests usually understate.

## Screen results

| Source | Long/short design, instrument | Annual return | Win rate | Payoff / R | Screen A | Screen B |
|---|---|---|---|---|---|---|
| [[he-manela-ross-von-wachter-2024-fundamentals-of-perpetual-futures]] | Perp vs spot convergence, Binance, 2020–2024 | 53–181% at zero cost; **13% net** (BTC, high fees) | n/r | none (no stop) | ✗ (not verifiable) | ✗ (net return) |
| [[schmeling-schrimpf-todorov-2025-crypto-carry]] | Long spot / short perp or future | ~8–10% average, up to ~60% peak | n/r | none | ✗ | ✗ |
| [[moskowitz-ooi-pedersen-2012-time-series-momentum]] | TSMOM across 58–67 futures | 10% vol target; Sharpe ~0.4 per market | n/r (typically <50%) | n/r | ✗ | ✗ |
| [[bui-nguyen-2026-adaptivetrend-crypto-perps]] | 6-hour trend, 150+ Binance perps, 70/30 | **40.5%** (out of sample, net) | 41–54% by regime | n/r | ✗ (win rate) | ✗ (return) |
| [[omole-enke-2024-deep-learning-bitcoin-direction]] | CNN–LSTM long/short on BTC | **6,654%** (reported) | 82% *prediction accuracy*, not trades | n/r | ✗ (not verifiable) | ✗ (not verifiable) |
| [[deng-2025-autoquant-perp-backtest-realism]] | Tuned BTC/ETH/SOL/AVAX perp systems | ~16% (training); ~0.4% a month (validation) | n/r | n/r | ✗ | ✗ |
| [[zarattini-pagani-barbon-2025-catching-crypto-trends]] (earlier) | BTC long-short Combo | 27% (gross) | 40–49% (short look-backs) | 3.7–6.7 | ✗ | ✗ (return) |

## Key findings

- **Hedged long/short perp trades earn their returns from convergence and funding, not from a directional edge.** Zero-cost convergence returns of 53–181% shrink to about 13% for BTC at high fees (Source: [[he-manela-ross-von-wachter-2024-fundamentals-of-perpetual-futures]]).
- **The carry trade is crash insurance sold to leveraged longs.** High carry predicts crashes, margins spike in drawdowns, and the Sharpe ratio turned negative in 2025 (Source: [[schmeling-schrimpf-todorov-2025-crypto-carry]]).
- **Directional long/short perp and futures systems resemble trend following.** Win rates fall below 50% outside bull markets and returns sit at 10–40% a year (Source: [[bui-nguyen-2026-adaptivetrend-crypto-perps]]; [[moskowitz-ooi-pedersen-2012-time-series-momentum]]).
- **The one return above 70% from a directional system is the least credible.** The 6,654% figure comes from prediction accuracy with no stated window or costs (Source: [[omole-enke-2024-deep-learning-bitcoin-direction]]).
- **Cost realism decides the result on perps.** Fee-only and zero-cost backtests materially overstate returns, and tuned systems show substantial overfitting risk (Source: [[deng-2025-autoquant-perp-backtest-realism]]).
- **Short legs pay funding when longs are crowded.** In bull markets, shorting perps carries a funding cost on top of trend risk, which is why AdaptiveTrend tilts 70/30 towards longs.

## Key concepts

- [[crypto-carry-and-funding-arbitrage]]: the three hedged long/short perp trades and their risks.
- [[perpetual-futures]]: mechanics (funding, mark price, liquidation), now linked to this screen.
- [[reward-to-risk-and-payoff-ratio]]: why hedged trades with no stop have no R.

## Contradictions

- He et al. (2024) report Sharpe ratios of 3.3–6.6 after the highest fees, while the 2025 survey of carry shows a negative Sharpe in 2025. The two use different strategies (conditional convergence versus always-on carry), and decay after 2024 affects both, so the newer data is the more relevant.
- Omole and Enke's 6,654% conflicts with every costed perp study read (13–40% a year). The costed studies are more credible.

## Open questions

- Do any peer-reviewed long/short perp papers report trade-level win rates and average win/loss? None were found in three rounds.
- What are the AdaptiveTrend results for the long and short legs separately, net of funding?
- How long is Omole and Enke's test window, what costs do they use, and when are the on-chain features time-stamped?
- What return does He et al.'s strategy earn after 2024 with costs, given the decay in carry?
- Not covered within the page budget: Lim, Zohren and Roberts (2019) deep momentum networks on futures, and liquidation-cascade and open-interest strategies on perps.

## Sources

- [[he-manela-ross-von-wachter-2024-fundamentals-of-perpetual-futures]]: He, Manela, Ross and von Wachter, arXiv, 2024
- [[schmeling-schrimpf-todorov-2025-crypto-carry]]: Schmeling, Schrimpf and Todorov, BIS WP 1087, 2023/2025
- [[moskowitz-ooi-pedersen-2012-time-series-momentum]]: Moskowitz, Ooi and Pedersen, *JFE*, 2012; Hurst, Ooi and Pedersen, *JPM*, 2017
- [[bui-nguyen-2026-adaptivetrend-crypto-perps]]: Bui and Nguyen, arXiv, 2026
- [[omole-enke-2024-deep-learning-bitcoin-direction]]: Omole and Enke, *Financial Innovation*, 2024
- [[deng-2025-autoquant-perp-backtest-realism]]: Deng, arXiv, 2025
