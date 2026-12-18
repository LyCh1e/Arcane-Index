---
type: synthesis
title: "Research: Long-Only vs Short-Only Strategies on Perps and Futures Against the Two Screens"
address: c-000251
domain: trading
created: 2026-12-18
updated: 2026-12-18
tags:
  - research
  - trading
  - strategy-screen
  - perpetual-futures
  - futures
  - long-only
  - short-only
  - autoresearch
status: developing
related:
  - "[[research-long-short-perp-and-futures-strategy-screen]]"
  - "[[research-high-win-rate-and-total-r-strategy-papers]]"
  - "[[research-high-return-high-rr-strategy-papers]]"
  - "[[connors-alvarez-2009-etf-pattern-es-ty-long-short-replication]]"
  - "[[short-only-rsi-index-futures-2026]]"
  - "[[token-unlock-short-perps-2026]]"
  - "[[jung-uhl-2026-basis-momentum-asymmetry]]"
  - "[[connors-alvarez-2009-multiple-days-down-replication]]"
  - "[[ibs-es-futures-replication-2026]]"
  - "[[zarattini-pagani-barbon-2025-catching-crypto-trends]]"
  - "[[bui-nguyen-2026-adaptivetrend-crypto-perps]]"
  - "[[short-term-mean-reversion]]"
  - "[[perpetual-futures]]"
sources:
  - "[[connors-alvarez-2009-etf-pattern-es-ty-long-short-replication]]"
  - "[[short-only-rsi-index-futures-2026]]"
  - "[[token-unlock-short-perps-2026]]"
  - "[[jung-uhl-2026-basis-momentum-asymmetry]]"
---

# Research: Long-Only vs Short-Only Strategies on Perps and Futures

## Overview

This screen scores **long strategies** and **short strategies** on futures and perps **separately**, against Screen A (≥60% wins and ≥ +50R) and Screen B (≥70% a year and payoff ≥2:1). It replaces the reading in [[research-long-short-perp-and-futures-strategy-screen]], which treated long/short as one combined book.

- **Long side:** three long-only mean-reversion systems on ES and NQ futures pass Screen A (about +81R to +180R at 67–75% wins). All three are low-confidence practitioner replications.
- **Short side:** nothing passes. Short-only systems on futures and perps reach high win rates (60–81%) but make only +6R to +30R, because good short setups are rare and squeezes cap the edge.
- **Screen B:** nothing passes on either side.

> [!note] R uses 1R = average loss, so total R = (PF − 1) × n × (1 − p); this is wiki arithmetic. This is a literature screen, not investment advice.

## Long strategies

| Source | Strategy, instrument | Win rate | Trades | Total R | Annual return | Screen A | Screen B |
|---|---|---|---|---|---|---|---|
| [[ibs-es-futures-replication-2026]] | IBS mean reversion, ES | 67.3% | 765 | **~+180** | n/r | **✓** | ✗ |
| [[connors-alvarez-2009-multiple-days-down-replication]] | Multiple Days Down, NQ | 75.0% | 188 | **~+110** | n/r | **✓** | ✗ |
| same | Multiple Days Down, ES | 75.2% | 206 | **~+81** | n/r | **✓** | ✗ |
| [[connors-alvarez-2009-etf-pattern-es-ty-long-short-replication]] | ETF pattern, TY long leg | n/r | n/r | n/r (net ≈ $123.9k) | n/r | ? | ✗ |
| [[zarattini-pagani-barbon-2025-catching-crypto-trends]] | Donchian trend, crypto, long only | 40–49% | 292+ | n/r | 18% | ✗ (win rate) | ✗ (return; payoff 3.7–6.7 passes) |
| [[rsi2-index-dip-buying-backtests-2026]] | RSI(2), S&P 500 2016–2026 | 71.2% | 73 | ~+9 | 1.7% | ✗ (R) | ✗ |

## Short strategies

| Source | Strategy, instrument | Win rate | Trades | Total R | Annual return | Screen A | Screen B |
|---|---|---|---|---|---|---|---|
| [[connors-alvarez-2009-etf-pattern-es-ty-long-short-replication]] | ETF pattern, **TY short leg** (2001–2026) | **81.3%** | 75 | ~+30 | n/r | ✗ (R) | ✗ |
| [[token-unlock-short-perps-2026]] | Short Binance perps before unlocks | **77.3%** | 22 | ~+6 | n/r (max DD −87%) | ✗ (R) | ✗ |
| [[short-only-rsi-index-futures-2026]] | Short-only RSI in bear regime, DAX | 60% | n/r | n/r | 1.18% | ? (R unknown) | ✗ |
| same | same, Euro Stoxx 50 | 59% | n/r | n/r | 1.41% | ✗ (win rate) | ✗ |
| [[jung-uhl-2026-basis-momentum-asymmetry]] | Basis-momentum short leg, commodities | n/r | — | — | 3.33% (cross-section) | — | ✗ |

## Key findings

- **Long legs carry the edge in futures.** Every Screen A pass is long-only on equity-index futures. The academic evidence agrees: the short side of basis momentum adds no incremental value in the time-series version (Source: [[jung-uhl-2026-basis-momentum-asymmetry]]), and the best crypto-perp trend system tilts its capital 70/30 towards longs (Source: [[bui-nguyen-2026-adaptivetrend-crypto-perps]]).
- **Short setups win often but rarely.** The TY short leg wins 81% of trades but has only 75 trades in about 25 years, for about +30R (Source: [[connors-alvarez-2009-etf-pattern-es-ty-long-short-replication]]). Short-only systems on European index futures trade only in bear regimes and compound about 1% a year (Source: [[short-only-rsi-index-futures-2026]]).
- **Squeezes decide short-perp results.** A 77% win rate before token unlocks still ends in a −87% drawdown from one squeeze (Source: [[token-unlock-short-perps-2026]]). Shorts on perps also pay funding when longs are crowded ([[crypto-carry-and-funding-arbitrage]]).
- **Mean-reversion payoffs are below 1 on both sides.** The implied payoff is about 0.83–1.1 on the long side and about 0.6–0.7 on the short side, so neither side can meet Screen B's payoff of at least 2 (Source: [[short-term-mean-reversion]]).

## Key concepts

- [[short-term-mean-reversion]]: source of the passing long-side systems.
- [[crypto-carry-and-funding-arbitrage]] and [[perpetual-futures]]: funding and liquidation costs specific to shorting perps.

## Contradictions

- The short side of the TY pattern has a higher win rate and profit factor (81%, PF 3.14) than the combined book (75.8%, PF 2.71), yet earns less in total because it trades less. Both figures come from the same source, so this is a frequency effect, not a contradiction.

## Open questions

- Does the IBS ES test trade only longs? The free text gives no direction, and IBS can also be traded short above 0.8.
- What are the long-leg trade statistics for the TY pattern and the ES split?
- What are the DAX and Euro Stoxx short-system trade counts? They decide whether +50R is reachable.
- Are there peer-reviewed **short-only** perp strategies with trade statistics? None were found in this pass.
- Not covered within the page budget: Peltomäki, Agerback and Gudmundsen-Sinclair (2016) on long versus short trend legs (paywalled summary), and short-side ORB statistics.

## Sources

- [[connors-alvarez-2009-etf-pattern-es-ty-long-short-replication]]: Alpha Algo Trading Research, 2026
- [[short-only-rsi-index-futures-2026]]: Algomatic Trading, February 2026
- [[token-unlock-short-perps-2026]]: MEXC News research note, April 2026
- [[jung-uhl-2026-basis-momentum-asymmetry]]: Jung and Uhl, SSRN, November 2026
- Reused: [[connors-alvarez-2009-multiple-days-down-replication]], [[ibs-es-futures-replication-2026]], [[rsi2-index-dip-buying-backtests-2026]], [[zarattini-pagani-barbon-2025-catching-crypto-trends]], [[bui-nguyen-2026-adaptivetrend-crypto-perps]]
