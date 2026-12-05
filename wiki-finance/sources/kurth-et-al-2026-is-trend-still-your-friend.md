---
type: source
title: "Kurth, Eisler, Rej and Bouchaud (2026) — Is Trend Still Your Friend? The demise of short-term trend following"
address: c-000171
domain: trading
source_type: paper
author: "Jutta G. Kurth, Zoltan Eisler, Adam Rej, Jean-Philippe Bouchaud"
date_published: 2026-07-03
url: "https://www.alphaxiv.org/abs/2607.01550"
confidence: medium
status: ingested
created: 2026-12-05
updated: 2026-12-05
tags: [trading, trend-following, cta, microstructure, tick-size, futures]
key_claims:
  - "Fast trend signals (5–20 day EWMA) lost most profitability after about 2008/09, as an abrupt break"
  - "Slow signals (50–200 days) mostly survived; Sharpe fell from about 0.70 to 0.40"
  - "Equity indices and currencies hit hardest; yields and most commodities little affected"
  - "Volatility-normalised tick size separates degraded from surviving contracts"
---

# Kurth et al. (2026): Is Trend Still Your Friend?

arXiv 2607.01550, July 2026. Preprint (not yet peer-reviewed as far as found), from authors at Capital Fund Management, so confidence is **medium**: strong data, single study.

## Data

About 101 liquid futures (commodities, equity indices, currencies, bonds), daily 1995–2025; 5-minute bars for 53 of them; CTA industry proxy from the SG CTA Index and BarclayHedge.

## Findings

- **Fast trend broke after 2008/09.** 5–20 day EWMA crossover signals lost most of their profit abruptly, concentrated in large-return days.
- **Slow trend survived:** 50–200 day signals' Sharpe fell from about 0.70 to 0.40.
- **By asset class:** equity indices and FX were hit hardest; yields and most commodities showed little degradation.
- **Explanation:** tick size divided by volatility predicts which contracts degraded. Post-crisis HFT market makers withdraw liquidity ahead of directional flow, breaking the price-impact loop that used to make short trends self-reinforcing. Capacity, electronification and order-flow changes were rejected as primary causes.
- **Passive execution is not a fix:** it gives up the impact channel and adds missed-trade costs.

## Relevance

Directly about EWMA crossovers; by inference relevant to fast [[donchian-channels]] (20-day) and fast [[simple-moving-average]] crossovers. It complements [[rink-2023-technical-trading-rules]] (decay in equity indices) and contrasts with [[irwin-brorsen-1985-donchian-system]] (strong early futures returns).

Used in [[donchian-channels]] and [[research-sma-bollinger-donchian-volume]].
