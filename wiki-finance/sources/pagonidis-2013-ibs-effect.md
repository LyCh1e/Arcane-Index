---
type: source
title: "Pagonidis (2013) — The IBS Effect: Mean Reversion in Equity ETFs (with Kinlay 2016 and Pandey and Joshi 2023)"
address: c-000231
domain: trading
source_type: paper
author: "Alexander Pagonidis; replications by Jonathan Kinlay and by Aditya Pandey and Kunal Joshi"
date_published: 2013
url: "https://jonathankinlay.com/?p=2199"
confidence: medium
status: ingested
created: 2026-12-18
updated: 2026-12-18
tags: [trading, internal-bar-strength, ibs, mean-reversion, etf, win-rate-screen]
key_claims:
  - "IBS = (close − low) / (high − low); next-day returns average about +0.35% after IBS < 0.20 and −0.13% after IBS > 0.80"
  - "The effect is stronger in high-volatility, high-range periods and, for US ETFs, on high-volume days"
  - "Kinlay (1999–2016): pre-cost CAGR about 13% on SPY and up to 40% on EWS; returns turned negative in 2015–2016, and costs hurt a QQQ variant badly"
  - "Pandey and Joshi (2023, arXiv) confirm the IBS effect on country ETFs on recent data"
  - "Win rates and trade counts are not given in the text read"
---

# Pagonidis (2013): The IBS Effect

The original paper on the internal bar strength effect (*The IBS Effect: Mean Reversion in Equity ETFs*, 2013). The primary PDF was not retrieved, so this page relies on Jonathan Kinlay's 2016 summary and replication. Confidence **medium**.

## Definition

**IBS = (close − low) / (high − low)**, from 0 (close at the day's low) to 1 (close at the high). A low IBS is a buy signal for the next session and a high IBS a sell signal.

## Findings (as reported by Kinlay)

- Next-day returns average about **+0.35%** after IBS < 0.20 and **−0.13%** after IBS > 0.80. The effect appears in US and international index ETFs and has been consistent since the early 1990s.
- It is stronger when volatility and daily range are high, appears in US index ETFs only on high-volume days, is slightly larger in bear markets, and is strongest from Monday's close to Tuesday's close.

## Replications

- **Kinlay (2016):** buy below 0.2, sell above 0.8, exit at the next close, 1999–2016. Pre-cost CAGR is about 13% on SPY and up to 40% on EWS. Returns were negative in 2015 and 2016 year to date, and SPY's last 100 trades fell below the 95% Monte Carlo band but stayed within the 99% band. With $0.005 a share in commission and $0.02 a share in slippage, Pagonidis's QQQ variant was "distinctly less encouraging", and walk-forward efficiency was about 55%.
- **Pandey and Joshi (2023, arXiv 2306.12434):** confirm the IBS thresholds on recent country-ETF data and build a long-short basket. They warn that short-side costs could reduce returns.

## Screen verdict

- **Win rate ≥ 60%:** not verifiable from the sources read. Practitioner IBS tests on futures report about 67% ([[ibs-es-futures-replication-2026]]).
- **Total ≥ +50R:** not computable.

Used in [[research-high-win-rate-and-total-r-strategy-papers]] and [[short-term-mean-reversion]].
