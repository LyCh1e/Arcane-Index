---
type: concept
title: Bollinger Bands, %B and BandWidth
address: c-000165
domain: trading
complexity: medium
status: developing
created: 2026-12-05
updated: 2026-12-05
sources:
  - indicator-reference-definitions-2026-12-05
  - lento-gradojevic-wright-2007-bollinger-bands
  - ni-et-al-2020-bollinger-bands-taiwan-50
tags:
  - trading
  - bollinger-bands
  - volatility
  - standard-deviation
  - squeeze
  - mean-reversion
  - indicator
related:
  - "[[simple-moving-average]]"
  - "[[donchian-channels]]"
  - "[[john-bollinger]]"
  - "[[technical-indicators-and-risk-sizing]]"
  - "[[research-sma-bollinger-donchian-volume]]"
---

# Bollinger Bands, %B and BandWidth

Bollinger Bands are a volatility envelope around a [[simple-moving-average]]. [[john-bollinger]] developed them in the early 1980s because fixed percentage bands had to be re-tuned by hand as volatility changed; using standard deviation makes the band width adapt automatically (Source: [[indicator-reference-definitions-2026-12-05]]). They answer the question "is price high or low *relative to its recent range*?", not "is price going up?". Confidence: **high**.

## Formula

With default settings (20, 2):

- **Middle band** = SMA(20) of the close.
- **Upper band** = SMA(20) + 2 × σ(20).
- **Lower band** = SMA(20) − 2 × σ(20).

σ is the standard deviation of the last 20 closes. Bollinger specifies the **population** standard deviation (divide by n, not n − 1). Bollinger's suggested adjustments: multiplier **1.9 for a 10-period** average and **2.1 for a 50-period** average (Source: [[indicator-reference-definitions-2026-12-05]]).

> [!note] "95% inside the bands"
> Two standard deviations contain about 95% of observations only for normally distributed data. Price returns have fat tails, so this is a rough default, not a probability.

## Derived indicators

- **%B = (close − lower) / (upper − lower).** 1.0 at the upper band, 0.5 at the middle, 0.0 at the lower; above 1 or below 0 when price is outside the bands. It turns the bands into an oscillator that can be compared across assets.
- **BandWidth = (upper − lower) / middle.** A normalised measure of volatility; falling BandWidth means contracting volatility.

Worked example: SMA(20) = 100, σ = 2.5, close = 103. Upper = 105, lower = 95, %B = (103 − 95) / 10 = **0.80**, BandWidth = 10 / 100 = **0.10**.

## Reading the bands

| Pattern | What it shows |
|---|---|
| **Tag** of a band | Price touched or crossed a band. Bollinger states a tag is **not a signal by itself**. |
| **Walking the bands** | In a strong trend price rides the upper (or lower) band repeatedly; the middle band often acts as support (or resistance). Fading every upper-band tag in a trend loses money. |
| **Squeeze** | BandWidth at a multi-month low: volatility is compressed and often precedes a large move, but the squeeze does not tell you the direction. |
| **Head fake** | A first break out of a squeeze that reverses before the real move. |
| **W-bottom** | Second low is lower in price but holds *inside* the lower band (higher %B), then price breaks resistance. |
| **M-top** | Second high fails to reach the upper band (lower %B), then support breaks. |

(Source: [[indicator-reference-definitions-2026-12-05]])

Bollinger recommends pairing the bands with an indicator that does **not** use the same inputs, for example a volume indicator (see [[volume-indicators]]), to confirm tags.

## Two opposite trading readings

1. **Mean reversion (contrarian):** buy at the lower band, sell at the upper band. Works in ranges; fails in trends.
2. **Breakout (trend):** buy a close above the upper band after a squeeze. Works in trends; fails in ranges.

The same tag means opposite things in each reading, which is why context (trend filter, BandWidth, volume) matters.

## Evidence

- After transaction costs, Bollinger Band rules were **consistently unable to beat buy-and-hold** on several equity indices; a contrarian version did better (Source: [[lento-gradojevic-wright-2007-bollinger-bands]]). Confidence: **medium** (abstract and summaries only).
- On Taiwan 50 stocks (2007–2016), entries at both lower and upper bands showed small positive abnormal returns over days to weeks, but the results are gross of costs and did not hold in the 2012–2016 sub-period for lower-band entries or in the SSE 50 comparison (Source: [[ni-et-al-2020-bollinger-bands-taiwan-50]]). Confidence: **low to medium**.

## See also

- [[donchian-channels]]: an envelope from highs and lows instead of standard deviation
- [[technical-indicators-and-risk-sizing]]: ATR and Keltner, the other volatility tools
