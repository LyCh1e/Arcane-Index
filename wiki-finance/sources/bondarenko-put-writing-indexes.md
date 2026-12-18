---
type: source
title: "Bondarenko (2016, 2019) — Index Put-Writing Performance (CBOE PUT and WPUT)"
address: c-000235
domain: trading
source_type: paper
author: "Oleg Bondarenko (University of Illinois at Chicago), sponsored by Cboe"
date_published: 2016-01
url: "https://www.cxoadvisory.com/equity-options/performance-of-cboe-putwrite-indexes"
confidence: medium
status: ingested
created: 2026-12-18
updated: 2026-12-18
tags: [trading, options, put-writing, volatility-risk-premium, win-rate-screen]
key_claims:
  - "PUT (monthly at-the-money cash-secured S&P 500 puts), July 1986 – December 2015: 10.1% a year gross vs 9.8% for the S&P 500 total return, Sharpe 0.67 vs 0.47"
  - "PUT rose 1,835% from 1986 to 2018"
  - "Returns are negatively skewed; gains come from the volatility risk premium"
  - "A trade-level win rate is not in the summaries read; selling puts has no stop, so R is undefined"
---

# Bondarenko: Index Put-Writing

Studies sponsored by Cboe: *An Analysis of Index Option Writing with Monthly and Weekly Rollover* (2016) and *Historical Performance of Put-Writing Strategies* (2019). Confidence **medium**: an academic author, but sponsored by the exchange and read through summaries.

## Why it is in the screen

Put writing is the classic high-win-rate strategy. Most monthly at-the-money puts expire profitably, while losses are rare and large (negative skew). This is the opposite shape to breakout strategies with a high payoff ([[reward-to-risk-and-payoff-ratio]]).

## Findings

- From July 1986 to December 2015, PUT compounded **10.1% a year** gross against 9.8% for the S&P 500 total return index, with a Sharpe of 0.67 against 0.47. Volatility and drawdowns were lower than the index's from 2006 to 2015.
- PUT rose **1,835%** from 1986 to 2018, against 708% for a protective-put index (PPUT). The difference is the volatility risk premium.
- Weekly WPUT collected an average annual premium of 37.1% against 22.1% for PUT (2006–2018).
- A daily study finds high win rates on the days just before expiry, but extreme drawdowns on those days during crashes.

## Screen verdict

- **Win rate ≥ 60%:** probable but **not verified**; the summaries read give no monthly win percentage.
- **Total ≥ +50R:** **undefined.** There is no stop, and the true risk per trade is the full notional.

> [!gap] Extract the share of profitable months for PUT from the original Bondarenko PDF.

Used in [[research-high-win-rate-and-total-r-strategy-papers]].
