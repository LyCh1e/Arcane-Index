---
type: source
title: "Bui and Nguyen (2026) — AdaptiveTrend: Systematic Trend-Following with Adaptive Portfolio Construction on Crypto Perpetuals"
address: c-000242
domain: trading
source_type: paper
author: "Duc Bui, Thanh Nguyen (Talyxion Research)"
date_published: 2026-02
url: "https://arxiv.org/html/2602.11708v1"
confidence: low
status: ingested
created: 2026-12-18
updated: 2026-12-18
tags: [trading, trend-following, perpetual-futures, long-short, binance, perp-screen]
key_claims:
  - "6-hour momentum entries, ATR trailing stop, monthly Sharpe-based selection across 150+ Binance perps, 70/30 long/short capital"
  - "Out of sample, 2022–2024: 40.5% a year, Sharpe 2.41, max drawdown −12.7%, Calmar 3.18 (4 bps taker fee, slippage, funding)"
  - "Win rate 54.2% in bull markets, 47.8% sideways, 41.3% bear; about 142 trades a month"
  - "Sharpe falls to 2.01 at 8 bps per trade and 1.62 at 12 bps"
---

# Bui and Nguyen (2026): AdaptiveTrend on Crypto Perps

An arXiv preprint (2602.11708) from Talyxion Research in Hanoi, with one in-sample year and one out-of-sample split. Its stated window conflicts with a figure caption that runs to October 2025. Confidence **low**.

## Strategy (long and short perps)

Signals use 6-hour Binance perpetual bars. A trade opens **long** when momentum exceeds an entry threshold θ and **short** when it falls below −θ, with θ re-optimised each month. Positions use an ATR trailing stop S_t = max(S_{t−1}, P_t − α·ATR), with α about 2.5. Each month the strategy picks coins by rolling Sharpe ratio with a market-cap filter and splits capital **70% to the long leg and 30% to the short leg**. Costs are a 4 bp taker fee, slippage linear in size relative to 5-minute volume, and 8-hour funding.

## Results (out of sample, January 2022 – December 2024)

| Allocation | Annual return | Volatility | Sharpe | Max drawdown | Calmar |
|---|---|---|---|---|---|
| 70/30 | **40.5%** | 16.8% | 2.41 | −12.7% | 3.18 |
| 50/50 | 34.2% | — | 2.12 | −14.3% | 2.39 |

- Win rate by regime: **54.2%** in bull markets, 47.8% sideways and 41.3% in bear markets. The average trade by regime is +1.82%, +0.63% and −0.21%.
- About 142 trades a month, or roughly 5,100 over the out-of-sample window (wiki arithmetic). Long and short legs are not reported separately.
- Cost sensitivity: Sharpe 2.01 at 8 bps and 1.62 at 12 bps.

## Screen verdict

- **Screen A:** fails; win rates of 41–54% are below 60%. R cannot be computed because no average loss is reported.
- **Screen B:** fails; 40.5% a year is below 70%, and the payoff ratio is not reported.

Used in [[research-long-short-perp-and-futures-strategy-screen]].
