---
type: synthesis
title: "Research: Strategy Research Since 2000 with ≥60% Win Rate and ≥ +50R Total"
address: c-000238
domain: trading
created: 2026-12-18
updated: 2026-12-18
tags:
  - research
  - trading
  - strategy-screen
  - win-rate
  - mean-reversion
  - autoresearch
status: developing
related:
  - "[[research-high-return-high-rr-strategy-papers]]"
  - "[[short-term-mean-reversion]]"
  - "[[reward-to-risk-and-payoff-ratio]]"
  - "[[larry-connors]]"
  - "[[gatev-goetzmann-rouwenhorst-2006-pairs-trading]]"
  - "[[pagonidis-2013-ibs-effect]]"
  - "[[connors-alvarez-2009-multiple-days-down-replication]]"
  - "[[ibs-es-futures-replication-2026]]"
  - "[[rsi2-index-dip-buying-backtests-2026]]"
  - "[[bondarenko-put-writing-indexes]]"
  - "[[high-return-backtest-red-flags]]"
sources:
  - "[[gatev-goetzmann-rouwenhorst-2006-pairs-trading]]"
  - "[[pagonidis-2013-ibs-effect]]"
  - "[[connors-alvarez-2009-multiple-days-down-replication]]"
  - "[[ibs-es-futures-replication-2026]]"
  - "[[rsi2-index-dip-buying-backtests-2026]]"
  - "[[bondarenko-put-writing-indexes]]"
---

# Research: Strategies with ≥60% Win Rate and ≥ +50R Total

## Overview

This screen follows [[research-high-return-high-rr-strategy-papers]]. It asks for strategy research since 2000 with a **win rate of at least 60%** and a **cumulative profit of at least +50R**. Only two strategies pass, both short-term **mean-reversion** systems on equity-index futures: Multiple Days Down (about +81R on ES and +110R on NQ at 75% wins) and IBS (about +180R at 67% wins). Both results come from **practitioner replications (low confidence)**, not peer-reviewed papers. The peer-reviewed high-win-rate literature reports monthly portfolio returns and has no stop, so it cannot be scored in R.

> [!note] Definitions used. **Win rate** is the share of closed trades that are profitable. **R**: where no stop is published, 1R = the average losing trade, so total R = trades × (average trade ÷ average loss) = (PF − 1) × n × (1 − p). This is wiki arithmetic, not the authors' figures. This is a literature screen, not investment advice.

## Screen results

| Source | Strategy, market | Win rate | Payoff | Trades | Total R | Pass |
|---|---|---|---|---|---|---|
| [[connors-alvarez-2009-multiple-days-down-replication]] | Multiple Days Down, ES (1997–2026) | **75.2%** | 0.85 | 206 | **~+81** | ✓ (low confidence) |
| same | Multiple Days Down, NQ (1999–2026) | **75.0%** | 1.11 | 188 | **~+110** | ✓ (low confidence) |
| [[ibs-es-futures-replication-2026]] | IBS, ES (since 1998) | **67.3%** | 0.83 | 765 | **~+180** | ✓ (low confidence) |
| [[rsi2-index-dip-buying-backtests-2026]] | RSI(2), S&P 500 (2016–2026) | 71.2% | 0.58 | 73 | ~+9 | ✗ (R) |
| same | RSI(2) dip buying, NAS100 (~14 years) | 73% | n/r | 121 | n/r | ? |
| [[pagonidis-2013-ibs-effect]] | IBS, equity ETFs | n/r | n/r | n/r | n/r | ? |
| [[gatev-goetzmann-rouwenhorst-2006-pairs-trading]] | Pairs trading, US stocks (1962–2002) | 74–85% **of months** | n/r | ~2 per pair per 6 months | undefined (no stop) | ✗ (not verifiable) |
| [[bondarenko-put-writing-indexes]] | Monthly ATM put writing, S&P 500 | not stated | <1 (negative skew) | ~350 months | undefined (no stop) | ✗ (not verifiable) |
| [[fischer-krauss-2018-lstm-sp500]] | LSTM long-short, S&P 500 | 61.5% of days before costs, 55.7% after | n/r | — | undefined | ✗ |
| [[zarattini-aziz-2023-orb-qqq]] (earlier screen) | 5-min ORB, QQQ | 24% | ~3.7 | 1,795 | ~+233 (gross) | ✗ (win rate) |
| [[zarattini-barbon-aziz-2024-stocks-in-play-orb]] (earlier screen) | ORB, Stocks in Play | 48.4% | n/r | n/r | n/r | ✗ (win rate) |

## Key findings

- **The two filters select one family.** Every result with a win rate of at least 60% is a short-term mean-reversion or premium-selling strategy, with payoff ratios of 0.58–1.11 (Source: [[short-term-mean-reversion]]).
- **The previous screen's breakout winners fail here.** ORB earns about +233R gross but wins only 24% of trades. Trend following wins 49% (Source: [[reward-to-risk-and-payoff-ratio]]).
- **Trade count decides total R.** At +0.24 to +0.58R per trade, reaching +50R takes about 90–210 trades. That is why decades-long futures tests pass and a 10-year single-index RSI(2) test (73 trades, ~+9R) fails (Source: [[rsi2-index-dip-buying-backtests-2026]]).
- **The passes are largely out of sample.** More than half of each Multiple Days Down record comes after the 2009 publication (Source: [[connors-alvarez-2009-multiple-days-down-replication]]).
- **Peer-reviewed work cannot be scored.** Pairs trading and put writing report monthly portfolio statistics and use no stops, so R is undefined (Source: [[gatev-goetzmann-rouwenhorst-2006-pairs-trading]]; [[bondarenko-put-writing-indexes]]).

## Key entities

- [[larry-connors]]: author of the RSI(2) and Multiple Days Down rules.

## Key concepts

- [[short-term-mean-reversion]]: IBS, RSI(2), multiple down days, pairs; win rate of about 70% with a payoff of about 1.
- [[reward-to-risk-and-payoff-ratio]]: now includes a **Total R** section with a comparison table.

## Contradictions

- Futures replications show durable Connors-style edges into 2026 ([[connors-alvarez-2009-multiple-days-down-replication]]). RSI(2) on the S&P 500 since 2016 made a 1.7% CAGR against 13.5% for buy-and-hold ([[rsi2-index-dip-buying-backtests-2026]]), and Kinlay found IBS returns negative in 2015–2016 ([[pagonidis-2013-ibs-effect]]). The futures replications do not state costs, so the cost-inclusive Backtrex test is the more conservative one, though it covers only 73 trades.

## Open questions

- No peer-reviewed paper reporting trade-level win rates of at least 60% **and** enough trades for +50R was found in three rounds.
- What are the costs, slippage and exact rules behind the two passing futures replications? Both are paywalled.
- What are the win rate and average loss in Pagonidis (2013) itself, and the monthly win rate of Bondarenko's PUT index?
- What R does the NAS100 RSI(2) dip-buying test produce (needs the average loss)?
- Not covered within the page budget: Avellaneda and Lee (2010) statistical arbitrage, Do and Faff (2010) pairs decay, and short-volatility (VIX futures) studies.

## Sources

- [[gatev-goetzmann-rouwenhorst-2006-pairs-trading]]: Gatev, Goetzmann and Rouwenhorst, *RFS*, 2006
- [[pagonidis-2013-ibs-effect]]: Pagonidis, 2013 (via Kinlay 2016; Pandey and Joshi 2023)
- [[connors-alvarez-2009-multiple-days-down-replication]]: Alpha Algo Trading Research, June 2026
- [[ibs-es-futures-replication-2026]]: Alpha Algo Trading Research, 2026
- [[rsi2-index-dip-buying-backtests-2026]]: Backtrex and MQL5, 2026
- [[bondarenko-put-writing-indexes]]: Bondarenko, 2016 and 2019
