---
type: source
title: "Moskowitz, Ooi and Pedersen (2012) — Time Series Momentum (with Hurst, Ooi and Pedersen 2017)"
address: c-000241
domain: trading
source_type: paper
author: "Tobias J. Moskowitz, Yao Hua Ooi, Lasse Heje Pedersen; Brian Hurst"
date_published: 2012
url: "https://econpapers.repec.org/RePEc:eee:jfinec:v:104:y:2012:i:2:p:228-250"
confidence: high
status: ingested
created: 2026-12-18
updated: 2026-12-18
tags: [trading, time-series-momentum, trend-following, futures, long-short, perp-screen]
key_claims:
  - "TSMOM is significant in each of 58 liquid equity-index, currency, commodity and bond futures; returns persist for 1–12 months and partly reverse later"
  - "A diversified TSMOM portfolio earns substantial abnormal returns with little exposure to standard factors and does best in extreme markets"
  - "Hurst, Ooi and Pedersen (2017): 1-, 3- and 12-month TSMOM across 67 markets, 1880–2016, 10% volatility target; average per-market gross Sharpe about 0.4"
  - "Positive in 8 of the 10 worst 60/40 drawdowns; drawdowns up to about 25%"
  - "Win rate and payoff ratio not reported"
---

# Moskowitz, Ooi and Pedersen (2012): Time Series Momentum

*Journal of Financial Economics* 104(2), 228–250, with about 485 citations. The follow-up, Hurst, Ooi and Pedersen, "A Century of Evidence on Trend-Following Investing", appeared in the *Journal of Portfolio Management* (Fall 2017). The authors are at AQR. Confidence **high**; the sample ends in 2009 (2016 for Hurst et al.), so treat the figures as **potentially stale**.

## Strategy (long and short futures)

Go **long** each futures contract whose past 12-month excess return is positive and **short** it when negative, with positions scaled to equal ex-ante volatility. Hurst et al. blend 1-, 3- and 12-month signals across 67 markets (commodities, equity indices, bonds and currencies), rebalance monthly and target 10% portfolio volatility. They charge 6x today's costs for 1880–1992, plus 2/20 fees.

## Findings

- Past 12-month excess return predicts the next month's return for **all 58** contracts. The effect lasts about a year and then partly reverses.
- Speculators profit from TSMOM at the expense of hedgers (CFTC position data).
- Over 1880–2016 the average per-market gross Sharpe is about **0.4**, every market has a positive average return, and every decade is positive for every signal horizon.
- The strategy is positive in **8 of the 10 worst 60/40 drawdowns** but weak in very fast crashes such as 1987. Drawdowns reach about 25%.
- Fast signals have since decayed: short-horizon trend signals broke down after 2008/09 ([[kurth-et-al-2026-is-trend-still-your-friend]]).

## Screen verdict

- **Screen B:** fails; a 10% volatility target makes 70% a year impossible by design.
- **Screen A:** win rate is not reported; trend following usually wins under half its trades ([[wilcox-crittenden-2005-trend-following-stocks]]).

Used in [[research-long-short-perp-and-futures-strategy-screen]].
