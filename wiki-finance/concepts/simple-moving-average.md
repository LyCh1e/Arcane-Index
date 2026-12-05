---
type: concept
title: Simple Moving Average (SMA)
address: c-000164
domain: trading
complexity: low
status: developing
created: 2026-12-05
updated: 2026-12-05
sources:
  - indicator-reference-definitions-2026-12-05
  - faber-tactical-asset-allocation-10-month-sma
  - rink-2023-technical-trading-rules
tags:
  - trading
  - sma
  - moving-average
  - indicator
  - lag
  - trend-following
related:
  - "[[exponential-moving-average]]"
  - "[[moving-average-trading-evidence]]"
  - "[[bollinger-bands]]"
  - "[[donchian-channels]]"
  - "[[research-sma-bollinger-donchian-volume]]"
---

# Simple Moving Average (SMA)

The SMA is the arithmetic mean of the last *n* closing prices. It is the base layer for several other tools in this wiki: it is the middle line of [[bollinger-bands]], the input to the 200-day and 10-month trend filters in [[moving-average-trading-evidence]], and the benchmark against which the [[exponential-moving-average]] is compared. It describes the current direction with a lag; it does not predict (Source: [[indicator-reference-definitions-2026-12-05]]). Confidence: **high**.

## Formula

- **SMA(n) at time t = (P(t) + P(t−1) + … + P(t−n+1)) / n**.
- Each bar carries an equal weight of 1/n. When a new bar arrives, the oldest bar drops out.
- Incremental update: **SMA(t) = SMA(t−1) + (P(t) − P(t−n)) / n**, so computing it costs the same for any *n*.

Worked example (n = 5, closes 100, 102, 101, 104, 108): SMA = 515 / 5 = **103.0**. If the next close is 110, the 100 drops out: 103.0 + (110 − 100) / 5 = **105.0**.

## Lag

The average age of the data in an SMA(n) is **(n − 1) / 2 bars** (Zakamulin, via [[indicator-reference-definitions-2026-12-05]]). A 20-day SMA is centred about 9.5 days in the past; a 200-day SMA about 99.5 days.

An EMA with k = 2 / (N + 1) has the same average age, (1 − k) / k = (N − 1) / 2. The EMA multiplier is chosen so that an N-period EMA and an N-period SMA lag by the same amount *on average*; the EMA reacts faster to the latest bar because its weight is front-loaded, whereas the SMA reacts to a bar twice: once when it enters and again when it leaves the window (the "drop-off effect"). Confidence: **high** (derivation).

## SMA versus EMA

| Aspect | SMA | EMA |
|---|---|---|
| Weights | Equal (1/n) | Geometric, recent bars heavier |
| Memory | Exactly n bars | Infinite, decaying |
| Drop-off effect | Yes: an old outlier leaving the window moves the line | No |
| Typical use | Long-term filters (50, 200-day; 10-month), Bollinger middle band | Short-term signals (9, 20), MACD |

Practitioner convention favours SMAs for long-term charts and EMAs for short-term views (Source: [[indicator-reference-definitions-2026-12-05]]). This is convention, not a tested superiority result.

## Common uses

1. **Trend filter:** hold the asset while price is above the 200-day (or 10-month) SMA and step aside below it. The long-horizon evidence for this rule is SMA-based (Source: [[faber-tactical-asset-allocation-10-month-sma]]).
2. **Crossovers:** fast SMA crossing a slow SMA (the 50/200 "golden" and "death" crosses). See [[moving-average-trading-evidence]].
3. **Dynamic support or resistance:** in trends, price often pulls back to a rising SMA.
4. **Building block:** middle band of [[bollinger-bands]]; volume SMAs normalise [[volume-indicators]].

## Limits

- **Lag is the price of smoothness.** Longer windows give fewer false signals but later entries and exits.
- **Whipsaw in sideways markets.** Crossover rules generate repeated small losses in ranges.
- **Decaying edge.** Across 41 equity indices, 2,049 moving-average rules lost predictive power over time and low costs erased much of it (Source: [[rink-2023-technical-trading-rules]]).

## See also

- [[exponential-moving-average]] · [[moving-average-trading-evidence]] · [[technical-indicators-and-risk-sizing]]
