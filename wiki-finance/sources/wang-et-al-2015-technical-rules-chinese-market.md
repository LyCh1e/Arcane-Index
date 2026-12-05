---
type: source
title: "Wang, Jiang, Li and Zhou (2015) — Testing the performance of technical trading rules in the Chinese market"
address: c-000174
domain: trading
source_type: paper
author: "Shan Wang, Zhi-Qiang Jiang, Sai-Ping Li, Wei-Xing Zhou"
date_published: 2015-04-23
url: "https://arxiv.org/abs/1504.06397"
confidence: medium
status: ingested
created: 2026-12-05
updated: 2026-12-05
tags: [trading, technical-analysis, obv, channel-breakout, moving-average, data-snooping, china]
key_claims:
  - "7,846 rules (filter, moving average, support–resistance, channel breakout, OBV averages) tested with the SPA data-snooping test"
  - "Best rules significant only on the full Shanghai Composite sample and in the 2005–2009 bubble window"
  - "OBV rules gave both the best (0.09) and worst (−0.47) Sharpe on SHSZ 300"
---

# Wang et al. (2015): Technical rules in the Chinese market

arXiv preprint 1504.06397. Uses Hansen's Superior Predictive Ability (SPA) test to control for data snooping. Potentially stale (2015).

## Data and rules

- Shanghai Composite (1992–2013) and SHSZ 300 (2005–2013); rolling five-year windows.
- 7,846 rules: 497 filter, 2,049 moving average, 1,220 support/resistance, 2,040 **channel breakout**, 2,040 **OBV averages** (moving averages applied to OBV instead of price).

## Findings

- Full Shanghai Composite: best rule significant at 10%. SHSZ 300: not significant. After 2005 significance largely disappears, except in the 2005–2009 bubble window.
- The authors conclude rules work mainly in **strongly trending** markets.
- Best Shanghai Sharpe (0.062) came from a channel breakout (20-day formation, 10% band, 5-day hold).
- OBV rules on SHSZ 300 produced both the highest and lowest Sharpe in the set: strongly parameter-sensitive. No family-level SPA p-values are reported.

## Related study found during research

Tsang and Chong (2009), "Profitability of the On-Balance Volume Indicator", *Economics Bulletin*: abstract reports an OBV rule as increasingly profitable in Greater China markets. Abstract only; **low** confidence.

Used in [[volume-indicators]], [[donchian-channels]] and [[research-sma-bollinger-donchian-volume]].
