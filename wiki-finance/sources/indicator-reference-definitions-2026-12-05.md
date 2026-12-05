---
type: source
title: "Indicator Reference Definitions — StockCharts ChartSchool, John Bollinger (IG) and moving-average references"
address: c-000168
domain: trading
source_type: web-research
author: "StockCharts ChartSchool; John Bollinger (writing for IG); Wikipedia; Valeriy Zakamulin via Alpha Architect; Charles Schwab"
date_published: 2026-12-05
url: "https://chartschool.stockcharts.com/"
confidence: high
status: ingested
created: 2026-12-05
updated: 2026-12-05
tags: [trading, bollinger-bands, sma, obv, cmf, mfi, vwap, definitions]
key_claims:
  - "Bollinger Bands = SMA(20) ± 2 standard deviations; 1.9 for 10 periods and 2.1 for 50 periods; tags are not signals by themselves"
  - "%B = (last − lower) / (upper − lower); BandWidth measures the normalised width"
  - "SMA lag = (n − 1) / 2 bars"
  - "OBV (Granville, 1963), CMF, MFI (Quong and Soudack) and VWAP formulas and limitations"
---

# Indicator Reference Definitions (2026-12-05)

Bundle of definitional references read during the autoresearch on SMA, Bollinger Bands, Donchian Channels and volume indicators. These are educational or documentation pages, not empirical tests, so they are trusted for **formulas and conventions** but not for claims about profitability.

## Pages read

| Page | Contribution |
|---|---|
| StockCharts — *Bollinger Bands* | (20, 2) formula; 1.9 / 2.1 multiplier guidance; walking the bands, W-bottoms, M-tops; "tags are not signals" |
| StockCharts — *Bollinger BandWidth* | BandWidth falls as bands narrow (lower volatility), rises as they widen |
| John Bollinger, "What are Bollinger Bands and how do you use them in trading?" (IG) | Origin story: percentage bands needed manual adjustment, so he moved to an n-period average with bands at a multiple of **population** standard deviation; names the Squeeze and Head Fake |
| Wikipedia — *Bollinger Bands* | %B formula; options traders use band width as a volatility cue; "Bollinger Bands" registered as a US trademark in 2011 |
| StockCharts — *On-Balance Volume* | OBV rules; Granville 1963; confirmation, divergence; absolute value meaningless; spikes distort |
| StockCharts — *Chaikin Money Flow* | Multiplier, Money Flow Volume, 20-period CMF; ±0.05 buffers; gap blindness; relation to A/D Line |
| StockCharts — *Money Flow Index* | Five-step formula; 80/20 and 90/10 thresholds; Quong and Soudack |
| StockCharts — *VWAP* | Formula with typical price; daily reset; institutional execution benchmark; growing intraday lag |
| Alpha Architect (Zakamulin) | SMA definition; lag (n − 1) / 2, smoothness n |
| Charles Schwab, *Simple vs Exponential Moving Averages* (2025) | Moving averages define direction with a lag and do not predict; SMAs for long-term, EMAs for short-term views |

## Reliability notes

- Formulas agree across sources. StockCharts's Donchian page returned "not found"; Donchian definitions come from [[turtle-rules-and-donchian-history]].
- StockCharts does not state population versus sample standard deviation; Bollinger's own article specifies population.

Used in [[simple-moving-average]], [[bollinger-bands]], [[volume-indicators]] and [[research-sma-bollinger-donchian-volume]].
