---
type: source
title: "He, Manela, Ross and von Wachter (2024) — Fundamentals of Perpetual Futures"
address: c-000239
domain: trading
source_type: paper
author: "Songrun He, Asaf Manela, Omri Ross, Victor von Wachter"
date_published: 2024-08-21
url: "https://arxiv.org/abs/2212.06888"
confidence: medium
status: ingested
created: 2026-12-18
updated: 2026-12-18
tags: [trading, perpetual-futures, funding-rate, arbitrage, long-short, perp-screen]
key_claims:
  - "Derives no-arbitrage perp prices via 'random-maturity arbitrage'; crypto deviations are far larger than in FX and shrink over time"
  - "Strategy: short the perp and buy spot when the perp is rich, the reverse when it is cheap; close when the gap closes"
  - "Zero-cost annualised excess returns, 2020–2024: BTC 52.55%, ETH 62.83%, BNB 134.91%, DOGE 180.96%, ADA 155.13%; BTC Sharpe 11.65"
  - "At Binance's highest fee tier, BTC earns 12.96% a year (Sharpe 3.35); net Sharpe ranges from 3.27 (BTC) to 6.63 (BNB)"
  - "Hit rate and average win/loss not reported; no stop-loss"
---

# He, Manela, Ross and von Wachter (2024): Fundamentals of Perpetual Futures

arXiv 2212.06888 (v6, August 2024), presented at the 2024 Utah Winter Finance Conference. Washington University in St. Louis and University of Copenhagen. The paper is widely cited but the arXiv version is not yet the published one, so confidence is **medium**.

## Strategy (long or short the perp)

Every hour, compute ρ, the annualised interest-rate wedge that would justify the perp–spot gap. If ρ > 0 (perp rich), **short the perp and buy spot**; if ρ < 0, **buy the perp and short spot**. Close when ρ returns to zero. With fees, positions open only when |ρ| exceeds a fee-tier threshold (about ±53% for low fees, ±114% for medium and ±179% for high) and still close at zero. The data covers BTC, ETH, BNB, DOGE and ADA on Binance. Leverage is not stated.

## Results: zero cost (annualised excess return, %)

| Coin | 2020 | 2021 | 2022 | 2023 | 2024 | All |
|---|---|---|---|---|---|---|
| BTC | 49.62 | 64.81 | 60.02 | 41.68 | 21.44 | **52.55** |
| ETH | 67.53 | 75.56 | 70.73 | 44.81 | 25.11 | **62.83** |
| BNB | 159.83 | 166.86 | 134.73 | 87.08 | 102.83 | **134.91** |
| DOGE | 408.14 | 207.91 | 191.43 | 62.89 | 35.36 | **180.96** |
| ADA | 147.47 | 138.28 | 210.28 | 145.53 | 42.29 | **155.13** |

Most of the return comes from price convergence rather than funding: for BTC, 37.61 of the 52.55 is convergence and 14.94 is funding. BTC's zero-cost Sharpe is 11.65, with volatility of 4.51%, a −3.82% maximum drawdown and positions held about 4.9 hours.

## Results: with costs (highest Binance fee tier)

BTC earns **12.96% a year** (12.55% with spread), Sharpe 3.35 (3.27), maximum drawdown −2.63%, and is active about 24% of the time. Net Sharpe ratios range from 3.27 (BTC) to 6.63 (BNB). Drawdowns are larger on DOGE (−13.90%) and ADA (−5.69%).

## Screen verdict

- **Screen B (≥70% a year, payoff ≥2):** the return passes **only at zero cost** for BNB, DOGE and ADA; with costs, BTC falls to 13%. The payoff ratio is not reported. **Fail.**
- **Screen A (≥60% wins, ≥ +50R):** not reported. Convergence trades closed at zero should win often, but there is no stop, so R is undefined. **Not verifiable.**

Used in [[research-long-short-perp-and-futures-strategy-screen]] and [[crypto-carry-and-funding-arbitrage]].
