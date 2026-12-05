---
type: source
title: "Turtle Trading Rules and Donchian History (Faith 2003 and secondary references)"
address: c-000169
domain: trading
source_type: web-research
author: "Curtis Faith / OriginalTurtles.org (2003) via secondary summaries; Wikipedia (Donchian channel, Richard Donchian); FXStreet; TradingView scripts; MQL5"
date_published: 2003-01-01
url: "https://en.wikipedia.org/wiki/Donchian_channel"
confidence: medium
status: ingested
created: 2026-12-05
updated: 2026-12-05
tags: [trading, donchian-channel, turtle-trading, trend-following, position-sizing, atr]
key_claims:
  - "Donchian channel = highest high and lowest low of the last n periods, n usually 20"
  - "Donchian's 4-week rule: buy above the 4-week high, sell short below the 4-week low"
  - "Turtle System 1: 20-day entry, 10-day exit, skip after a winner; System 2: 55-day entry, 20-day exit"
  - "N = (19 × previous N + TR) / 20; unit = 1% of account ÷ (N × dollars per point); stop 2N; add every ½N up to 4 units"
---

# Turtle Trading Rules and Donchian History

The Turtle rules were taught by Richard Dennis and William Eckhardt to trainees from 1983 and published free in 2003 by former Turtle Curtis Faith (OriginalTurtles.org) to undercut people selling them. The primary PDF was not fetched directly; the rules below are consistent across several secondary implementations (MQL5 article, TradingView scripts, a study deck reproducing the N formula), so confidence is **medium**.

## Donchian channel and the 4-week rule

- Channel = highest high and lowest low of the last n periods; n is usually 20 (Wikipedia).
- 4-week rule: enter long and cover shorts above the 4-week high; enter short and close longs below the 4-week low (FXStreet). Always in the market.
- Wikipedia cites a retail backtest (StockChartPro, 2024) of 4,887 trades with a 35% win rate that concludes the default channel "might be unprofitable" after slippage. Treat as **low** confidence.

## Turtle rules

| Element | Rule |
|---|---|
| System 1 | Enter on 20-day breakout; exit on 10-day opposite breakout; skip if the last System 1 signal was a winner |
| System 2 | Enter on 55-day breakout; exit on 20-day opposite breakout; never skipped |
| N | N = (19 × PDN + TR) / 20, a Wilder-smoothed 20-day ATR |
| Unit | 1% of account ÷ (N × dollars per point) |
| Stop | 2N from entry |
| Pyramid | Add a unit every ½N, maximum 4 units per market |

## Reliability notes

- The exact entry trigger (intraday touch versus close) differs between implementations.
- Many TradingView scripts are unreviewed; they were used only where several agreed.

Used in [[donchian-channels]], [[richard-donchian]] and [[research-sma-bollinger-donchian-volume]].
