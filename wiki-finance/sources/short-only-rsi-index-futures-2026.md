---
type: source
title: "Short-Only RSI Mean-Reversion System on DAX and Euro Stoxx 50 Futures (Algomatic Trading, 2026)"
address: c-000248
domain: trading
source_type: web-research
author: "Algomatic Trading"
date_published: 2026-02
url: "https://algomatictrading.substack.com/p/strategy-15-a-simple-short-system"
confidence: low
status: ingested
created: 2026-12-18
updated: 2026-12-18
tags: [trading, short-only, mean-reversion, rsi, dax, euro-stoxx, short-side]
key_claims:
  - "Short only, and only in bear regimes (price below a long-term SMA); short when RSI is extremely overbought, cover when RSI is oversold or after a time limit"
  - "DAX 40 futures 2000–2026: 60% wins, profit factor 1.32, CAGR 1.18%, max drawdown −16.7%"
  - "Euro Stoxx 50 futures 2000–2026: 59% wins, profit factor 1.48, CAGR 1.41%, max drawdown −12.6%"
  - "Trade counts not shown, so total R cannot be computed"
---

# Short-Only RSI System on European Index Futures (2026)

A practitioner strategy write-up with the thresholds and code paywalled, so confidence is **low**. It is included as one of the few **short-only** futures systems with 26 years of statistics.

## Rules (from the free preview)

- Trade only when the index is **below its long-term SMA** (bear regime).
- **Short** at market when RSI spikes into extreme overbought territory.
- **Cover** when RSI reaches oversold, or after a maximum holding period.
- Size positions by ATR; the only stop is time-based.

## Results (daily bars, $20,000 start)

| Market | Period | Win rate | Profit factor | CAGR | Max drawdown |
|---|---|---|---|---|---|
| DAX 40 futures | 2000–2026 | **60%** | 1.32 | 1.18% | −16.68% |
| Euro Stoxx 50 futures | 2000–2026 | 59% | 1.48 | 1.41% | −12.56% |
| TLT (ETF, for reference) | 2007–2026 | 60% | 1.21 | 0.76% | −12.83% |

## Screen verdict

- **Screen A:** the win rate is borderline (59–60%); total R is **not computable** because trade counts are not shown. A return of 1.2–1.4% a year makes +50R unlikely unless the system trades very often.
- **Screen B:** fails (about 1% a year).

Main lesson: in equity indices, a short-only edge exists in bear regimes, but it is small in money terms because those regimes are short and infrequent.

Used in [[research-long-only-vs-short-only-perp-and-futures-strategies]].
