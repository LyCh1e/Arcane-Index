---
type: synthesis
title: "Research: SMA, Bollinger Bands, Donchian Channels and Volume Indicators"
address: c-000177
domain: trading
status: developing
created: 2026-12-05
updated: 2026-12-05
tags:
  - research
  - trading
  - sma
  - bollinger-bands
  - donchian-channel
  - volume
  - autoresearch
related:
  - "[[simple-moving-average]]"
  - "[[bollinger-bands]]"
  - "[[donchian-channels]]"
  - "[[volume-indicators]]"
  - "[[john-bollinger]]"
  - "[[richard-donchian]]"
  - "[[exponential-moving-average]]"
  - "[[moving-average-trading-evidence]]"
  - "[[technical-indicators-and-risk-sizing]]"
sources:
  - "[[indicator-reference-definitions-2026-12-05]]"
  - "[[turtle-rules-and-donchian-history]]"
  - "[[irwin-brorsen-1985-donchian-system]]"
  - "[[kurth-et-al-2026-is-trend-still-your-friend]]"
  - "[[lento-gradojevic-wright-2007-bollinger-bands]]"
  - "[[ni-et-al-2020-bollinger-bands-taiwan-50]]"
  - "[[wang-et-al-2015-technical-rules-chinese-market]]"
---

# Research: SMA, Bollinger Bands, Donchian Channels and Volume Indicators

## Overview

The four tools answer four different questions. The **SMA** answers "which way is the trend?"; **Bollinger Bands** answer "is price stretched relative to its own volatility?"; **Donchian Channels** answer "has price broken out of its recent range?"; **volume indicators** answer "is participation confirming the move?". The definitions are settled; the evidence that any of them earns money on its own after costs is weak and has decayed over time, with slow trend signals holding up better than fast ones.

## How they fit together

| Tool | Built from | Category | Default | Typical role |
|---|---|---|---|---|
| [[simple-moving-average]] | Mean of n closes | Trend | 20, 50, 200 | Trend filter; base of Bollinger |
| [[bollinger-bands]] | SMA ± k·σ | Volatility | (20, 2) | Relative high/low; squeeze |
| [[donchian-channels]] | n-bar high and low | Trend / breakout | 20 (Turtles 20/55) | Breakout entries and trailing exits |
| [[volume-indicators]] | Price × volume | Volume | OBV; CMF 20; MFI 14; VWAP daily | Confirmation and divergence |

A coherent combination uses one tool per category: a slow SMA as regime filter, a Donchian or Bollinger breakout as trigger, ATR for sizing ([[technical-indicators-and-risk-sizing]]) and OBV/CMF for confirmation. Stacking several tools of the *same* category adds little because they share inputs.

## Key Findings

- **SMA lag = (n − 1) / 2 bars**, the same average lag as an EMA with k = 2 / (N + 1); the EMA simply reacts to the newest bar faster (Source: [[indicator-reference-definitions-2026-12-05]]).
- **Bollinger tags are not signals.** Bollinger himself says so; the same tag is a sell in a range and a sign of strength in a trend ("walking the bands") (Source: [[indicator-reference-definitions-2026-12-05]]).
- **Bollinger rules did not beat buy-and-hold after costs** on several equity markets; contrarian use did better (Source: [[lento-gradojevic-wright-2007-bollinger-bands]]). Positive event-study results on Taiwan 50 are gross of costs and fragile (Source: [[ni-et-al-2020-bollinger-bands-taiwan-50]]).
- **Donchian breakouts were strongly profitable in 1960s–70s futures but decayed to roughly zero by 1982–84** (Source: [[irwin-brorsen-1985-donchian-system]]).
- **Fast trend broke after 2008/09.** 5–20 day trend signals in futures lost most of their profit; 50–200 day signals survived with a lower Sharpe (Source: [[kurth-et-al-2026-is-trend-still-your-friend]]).
- **Turtle robustness is in the sizing and exits**: N-based units risk 1% per N, a 2N stop, shorter exit than entry channels (Source: [[turtle-rules-and-donchian-history]]).
- **Volume indicators are poorly tested.** OBV rule results are highly parameter-sensitive (Source: [[wang-et-al-2015-technical-rules-chinese-market]]). CMF is blind to gaps; OBV is blind to the size of the price change.
- **VWAP is an execution benchmark first**, not a signal: institutions judge fills against it (Source: [[indicator-reference-definitions-2026-12-05]]).

## Key Entities

- [[john-bollinger]]: creator of Bollinger Bands, %B and BandWidth.
- [[richard-donchian]]: father of trend following; 4-week rule; first public futures fund.
- Joseph Granville (OBV, 1963), Marc Chaikin (A/D, CMF), Gene Quong and Avrum Soudack (MFI), Richard Dennis and Curtis Faith (Turtles): mentioned in concept pages; no standalone pages yet.

## Key Concepts

- [[simple-moving-average]]: equal-weight mean of n closes; lag (n − 1) / 2.
- [[bollinger-bands]]: SMA(20) ± 2σ with %B and BandWidth.
- [[donchian-channels]]: n-bar high/low channel; Turtle 20/55-day systems.
- [[volume-indicators]]: OBV, A/D, CMF, MFI and VWAP.

## Contradictions

- **Bollinger contrarian versus momentum.** [[lento-gradojevic-wright-2007-bollinger-bands]] favours fading the bands; [[ni-et-al-2020-bollinger-bands-taiwan-50]] reports gains from buying at *both* bands. Lento et al. is costed and multi-market, so it is the more credible baseline.
- **Donchian profitability.** [[irwin-brorsen-1985-donchian-system]] finds large out-of-sample profits; a retail backtest and [[rink-2023-technical-trading-rules]] find little or none. The difference is mainly **era and market** (1960s–70s futures versus modern equities), consistent with [[kurth-et-al-2026-is-trend-still-your-friend]].
- **Futures fund start date.** Sources give 1948 and 1949 for Donchian's Futures, Inc.

## Open Questions

- No peer-reviewed post-2010 test of the 20/55-day Turtle rules on modern futures or crypto was found.
- Does the Kurth et al. tick-size effect apply to channel breakouts as well as EWMA crossovers?
- Volume indicators on crypto and forex, where volume is venue-specific or tick volume, are essentially untested.
- Lento et al. full text (exact band settings and cost levels) was not accessible.
- Skipped to stay within the page limit: standalone pages for Keltner Channels, anchored VWAP, volume profile, Granville and Chaikin.

## Sources

- [[indicator-reference-definitions-2026-12-05]]: StockCharts, Bollinger (IG), Wikipedia, Zakamulin, Schwab; 2025–2026
- [[turtle-rules-and-donchian-history]]: Faith (2003) via secondary sources
- [[irwin-brorsen-1985-donchian-system]]: Irwin and Brorsen, 1985
- [[kurth-et-al-2026-is-trend-still-your-friend]]: Kurth et al., 2026
- [[lento-gradojevic-wright-2007-bollinger-bands]]: Lento et al., 2007
- [[ni-et-al-2020-bollinger-bands-taiwan-50]]: Ni et al., 2020
- [[wang-et-al-2015-technical-rules-chinese-market]]: Wang et al., 2015
