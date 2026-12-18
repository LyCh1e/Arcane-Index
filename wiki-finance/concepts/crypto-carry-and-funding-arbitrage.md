---
type: concept
title: Crypto Carry, Basis and Funding-Rate Arbitrage
address: c-000245
domain: trading
complexity: medium
status: developing
created: 2026-12-18
updated: 2026-12-18
sources:
  - he-manela-ross-von-wachter-2024-fundamentals-of-perpetual-futures
  - schmeling-schrimpf-todorov-2025-crypto-carry
  - deng-2025-autoquant-perp-backtest-realism
tags:
  - trading
  - perpetual-futures
  - funding-rate
  - basis-trade
  - arbitrage
related:
  - "[[perpetual-futures]]"
  - "[[research-long-short-perp-and-futures-strategy-screen]]"
  - "[[order-book-and-execution-costs]]"
---

# Crypto Carry, Basis and Funding-Rate Arbitrage

These are the **long-and-short** strategies specific to [[perpetual-futures]]: hold opposite positions in the perp (or dated future) and spot, and earn the gap.

## Three versions

| Version | Position | Earns | Source |
|---|---|---|---|
| Always-on carry ("funding farming") | Long spot, short perp, held | Funding, about 8–10% a year on average, up to ~60% at peaks | [[schmeling-schrimpf-todorov-2025-crypto-carry]] |
| Dated-future cash and carry | Long spot, short the quarterly future, held to expiry | Basis locked in at entry | [[schmeling-schrimpf-todorov-2025-crypto-carry]] |
| Conditional convergence | Short perp and long spot when the perp is rich; the reverse when cheap; exit at fair value | Convergence plus funding | [[he-manela-ross-von-wachter-2024-fundamentals-of-perpetual-futures]] |

## Why the returns look huge

- Crypto deviations are far larger than in FX, because retail demand for leveraged longs meets scarce arbitrage capital.
- The **zero-cost** conditional strategy shows 53–181% a year with Sharpe ratios above 10. At the highest Binance fee tier, BTC falls to about **13% a year** (Sharpe about 3.3).

## Why it is not risk-free

- **Liquidation risk on the short leg.** A sharp rally raises margin on the short perp while the spot gain sits in another account. Margins spike in drawdowns.
- **Carry predicts crashes**, so the trade is most crowded just before the market breaks.
- **Decay.** The carry Sharpe fell from 6.45 (2020–2025) to 4.06 (from 2024) and turned negative in 2025.
- **Costs.** Fees, spread, slippage and funding all compound on round trips ([[deng-2025-autoquant-perp-backtest-realism]]).

## How it fits the wiki's screens

There is **no stop-loss** and the position is hedged, so R per trade is undefined and payoff ratios are not reported. The strategies cannot pass a win-rate-plus-R screen or a reward-to-risk screen as defined in [[reward-to-risk-and-payoff-ratio]]. Their natural metrics are Sharpe ratio and maximum drawdown.
