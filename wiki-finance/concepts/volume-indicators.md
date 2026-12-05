---
type: concept
title: Volume Indicators — OBV, A/D Line, CMF, MFI and VWAP
address: c-000167
domain: trading
complexity: medium
status: developing
created: 2026-12-05
updated: 2026-12-05
sources:
  - indicator-reference-definitions-2026-12-05
  - wang-et-al-2015-technical-rules-chinese-market
tags:
  - trading
  - volume
  - obv
  - vwap
  - chaikin-money-flow
  - money-flow-index
  - accumulation-distribution
  - indicator
related:
  - "[[bollinger-bands]]"
  - "[[simple-moving-average]]"
  - "[[order-book-and-execution-costs]]"
  - "[[technical-indicators-and-risk-sizing]]"
  - "[[research-sma-bollinger-donchian-volume]]"
---

# Volume Indicators

Volume indicators ask whether **participation confirms the price move**. The core idea, from Joseph Granville, is that volume precedes price. All of the indicators below combine price and volume, but they differ in which part of the bar they use: the close-to-close direction (OBV), the close's position within the bar's range (A/D, CMF), or the typical price (MFI, VWAP) (Source: [[indicator-reference-definitions-2026-12-05]]). Confidence: **high** for definitions.

## Summary table

| Indicator | Creator | Type | Bounded? | Key input |
|---|---|---|---|---|
| OBV | Joseph Granville (1963) | Cumulative | No | Close vs previous close |
| A/D Line | Marc Chaikin | Cumulative | No | Close location in the bar |
| CMF | Marc Chaikin | Oscillator (20/21) | ~ −1 to +1 | Close location in the bar |
| MFI | Gene Quong and Avrum Soudack | Oscillator (14) | 0–100 | Typical price direction |
| VWAP | Institutional execution benchmark | Price overlay | No | Typical price × volume |

## On-Balance Volume (OBV)

- If close > previous close: OBV = previous OBV + volume. If lower: subtract volume. If unchanged: no change.
- **Only the direction and shape matter**; the absolute value depends on an arbitrary start.
- **Uses:** confirmation (OBV trend agrees with price trend), divergence (price makes a higher high, OBV a lower high = bearish), and leading signals (OBV rising while price is flat).
- **Limits:** a whole day's volume is assigned to one side even if the close changed by a single tick; volume spikes distort it for a while; it is not a standalone signal.

## Accumulation/Distribution Line and Chaikin Money Flow

- **Money Flow Multiplier (MFM)** = [(close − low) − (high − close)] / (high − low). +1 at the high, −1 at the low, 0 at the mid-range.
- **Money Flow Volume** = MFM × volume.
- **A/D Line** = running total of Money Flow Volume.
- **CMF(20)** = Σ₂₀ Money Flow Volume / Σ₂₀ volume. Positive = buying pressure, negative = selling pressure; typical range ±0.5. Buffers of ±0.05 around zero reduce whipsaw.
- **Limit — gaps:** the multiplier ignores the previous close. A stock that gaps down 10% and then closes near the day's high scores as *accumulation*. OBV would score the same day as selling.

## Money Flow Index (MFI)

A volume-weighted RSI.

1. Typical price (TP) = (high + low + close) / 3.
2. Raw money flow = TP × volume.
3. Positive flow if TP rose from the prior bar, negative if it fell.
4. Money flow ratio = Σ₁₄ positive / Σ₁₄ negative.
5. **MFI = 100 − 100 / (1 + ratio).**

Readings above 80 (overbought) or below 20 (oversold); the creators treated 90 and 10 as the true extremes. As with RSI, strong trends can pin MFI at an extreme. Divergences plus failure swings are considered the stronger signal.

## Volume-Weighted Average Price (VWAP)

- **VWAP = Σ(TP × volume) / Σ(volume)**, accumulated from the session open; it **resets daily**.
- **Purpose:** an execution benchmark. A buy filled below VWAP (or a sell above it) is a good fill. Large institutions slice orders to track VWAP and avoid moving the price. See [[order-book-and-execution-costs]].
- **Limits:** intraday only (an *anchored* VWAP starts from a chosen event instead); early-session values rest on little data; its lag grows through the day, so a noon VWAP should be compared with a ~150-minute average, not a 390-minute one.

## Evidence

> [!gap] Peer-reviewed evidence on volume indicators is thin.

- An OBV moving-average rule was reported as increasingly profitable in Greater China stock markets (Tsang and Chong, 2009, *Economics Bulletin*; abstract only, cited via [[wang-et-al-2015-technical-rules-chinese-market]]). Confidence: **low**.
- On the Shanghai–Shenzhen 300 index, OBV-average rules produced both the best (0.09) and worst (−0.47) Sharpe ratios in a 7,846-rule set, i.e. results are highly parameter-sensitive (Source: [[wang-et-al-2015-technical-rules-chinese-market]]). Confidence: **medium**.
- Volume data quality differs by market. Exchange-reported equity and futures volume is reliable; spot crypto and forex "volume" is venue-specific or tick volume, which weakens all of these indicators there.

## How to use them together with price tools

- Confirm a [[donchian-channels]] or [[bollinger-bands]] breakout with rising OBV or positive CMF.
- Treat an upper-band tag with negative CMF or an MFI bearish divergence as weakness, not strength.
- Use a 20-day volume SMA to spot unusual volume (relative volume > 1.5–2× average).

## See also

[[technical-indicators-and-risk-sizing]] · [[candlestick-charts-and-patterns]]
