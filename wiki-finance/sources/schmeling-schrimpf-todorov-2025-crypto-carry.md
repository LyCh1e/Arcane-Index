---
type: source
title: "Schmeling, Schrimpf and Todorov (2023/2025) — Crypto Carry (with Christin et al. 2022 and a 2025 update)"
address: c-000240
domain: trading
source_type: paper
author: "Maik Schmeling, Andreas Schrimpf, Karamfil Todorov"
date_published: 2025-10
url: "https://www.bis.org/publ/work1087.htm"
confidence: high
status: ingested
created: 2026-12-18
updated: 2026-12-18
tags: [trading, crypto-carry, basis, perpetual-futures, cash-and-carry, perp-screen]
key_claims:
  - "Crypto carry (futures minus spot) averages above 10% a year and can reach about 60%, far above carry in other asset classes"
  - "Driven by trend-chasing retail demand for leverage and scarce arbitrage capital; interest-rate differentials explain little"
  - "High carry predicts crashes; cash-and-carry is risky because margins spike and positions get liquidated in drawdowns"
  - "Carry strategy Sharpe 6.45 over 2020–2025, 4.06 from 2024, negative in 2025 (per a 2025 survey)"
  - "Christin et al. (CMU, 2022) report in-sample Sharpe ratios of 7 to 10 for a perp carry trade"
---

# Schmeling, Schrimpf and Todorov: Crypto Carry

BIS Working Paper 1087 (April 2023, revised October 2025); also CEPR DP 20719, and published in *Management Science* (DOI 10.1287/mnsc.2024.05069). Confidence **high** for the stylised facts.

## Strategy

Cash and carry: **buy spot and short the future or perp**, collecting the basis or funding. It is market-neutral in price but exposed to margin and liquidation risk on the short leg.

## Findings

- Carry **averages above 10% a year and can reach about 60%**, much larger than carry in equities, bonds, currencies or commodities.
- Interest-rate differentials explain little of it. It comes from (i) trend-chasing smaller investors seeking leveraged long exposure in booms and (ii) arbitrage capital kept scarce by regulation and margin requirements.
- **High carry predicts crashes**, and crash insurance becomes more expensive as carry rises. The trade is risky because margins spike and positions get liquidated during drawdowns.
- Perpetuals carry more than 98% of Bitcoin futures volume in the sample.

## Later evidence

- A 2025 survey (arXiv 2510.14435) reports a carry Sharpe of **6.45 over 2020–2025**, falling to 4.06 from 2024 and **negative in 2025**. The funding leg's mean return is about 8% with about 0.8% volatility.
- Christin, Routledge, Soska and Zetlin-Jones (CMU, 2022) report in-sample annual Sharpe ratios of **7 to 10** for a perp carry trade. He et al. (2024) find their fundamental-price strategy beats this always-on carry.

## Screen verdict

- **Screen B:** return fails (about 8–10% average, 60% only at peaks); payoff is not applicable.
- **Screen A:** win rate is not reported, and a hedged position has no stop, so R is undefined.

Used in [[research-long-short-perp-and-futures-strategy-screen]] and [[crypto-carry-and-funding-arbitrage]].
