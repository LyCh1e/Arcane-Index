---
type: source
title: "Short Crypto Perps Ahead of Large Token Unlocks — event study (2026)"
address: c-000249
domain: trading
source_type: web-research
author: "MEXC News (republished research note)"
date_published: 2026-04
url: "https://www.mexc.com/tr-CT/news/1018427"
confidence: low
status: ingested
created: 2026-12-18
updated: 2026-12-18
tags: [trading, perpetual-futures, short-only, token-unlock, event-driven, short-side]
key_claims:
  - "Short Binance USDT perps the day before unlocks that add more than 5% dilution; hold 21 days; 59 symbols"
  - "22 trades, 77.3% wins, +8.88% average net per trade after 0.24% round-trip costs, profit factor 2.12"
  - "Maximum drawdown −86.6%, caused by a single short squeeze; the author judges it not tradable as a standalone strategy"
  - "About +5.6R in total (wiki arithmetic)"
---

# Short Perps Before Token Unlocks (2026)

A research note republished on MEXC News, dated about April 2026, with a small sample. Confidence is **low**. It is a clear example of the risk profile of **short-only crypto perp** trades.

## Strategy

Short **Binance USDT perpetuals** one day before a token unlock with a forward dilution rate above 5%, and hold for 21 days. The universe has 59 symbols and about 16.9 events a year.

## Results

| Trades | Win rate | Average net PnL | Profit factor | Max drawdown |
|---|---|---|---|---|
| 22 | **77.3%** | +8.88% a trade | 2.12 | **−86.6%** |

Costs are 0.24% per round trip (0.34% in a conservative case). One extreme **short squeeze** dominates the equity curve.

## Total R (wiki arithmetic)

With 1R = the average loss: (PF − 1) × n × (1 − p) = 1.12 × 22 × 0.227 ≈ **+5.6R**.

## Author's conclusion

The unlock price effect is real, but the sample is small, events are rare and the short-side tail risk is too severe. The author suggests using unlock data as a timing overlay, a sizing filter or a risk-off flag instead.

## Screen verdict

- **Screen A:** the win rate passes (77%); total R fails (about +6R).
- **Screen B:** fails; the implied payoff is about 0.62 and the drawdown is −87%.

Used in [[research-long-only-vs-short-only-perp-and-futures-strategies]].
