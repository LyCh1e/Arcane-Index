---
type: source
title: "Deng (2025) — AutoQuant: Execution-Constrained Auto-Tuning in Cryptocurrency Perpetual Futures"
address: c-000244
domain: trading
source_type: paper
author: "Kaihong Deng"
date_published: 2025-12-27
url: "https://arxiv.org/abs/2512.22476"
confidence: medium
status: ingested
created: 2026-12-18
updated: 2026-12-18
tags: [trading, perpetual-futures, backtesting, overfitting, transaction-costs, perp-screen]
key_claims:
  - "Zero-cost and fee-only perp backtests materially overstate annualised returns compared with fully costed ones (fees, slippage, funding)"
  - "BTC/USDT perp case study (with ETH, SOL and AVAX replications) on 4-hour bars with post-ETF and post-2024 blind hold-outs"
  - "Best training-window net annual return is about 15.9%; validation monthly return is about 0.4% with drawdowns of about 36.5%"
  - "Overfitting diagnostics (CSCV/PBO) show substantial residual overfitting risk"
---

# Deng (2025): AutoQuant

arXiv 2512.22476, December 2025. A single-author preprint, but it is a methods paper about realism rather than a performance claim, so confidence is **medium**.

## Contribution

A framework for choosing perp strategy settings with full execution costs. Net return per bar subtracts **fees, slippage and funding** (8-hour funding mapped onto a 4-hour grid with no look-ahead). Parameters are screened twice and tested on blind hold-out periods.

## Findings

- **Fee-only "standard" and zero-cost backtests materially inflate** annualised performance relative to fully costed runs. The magnitudes are in a section that was not captured.
- The BTC case study's best training-window net return is about **15.9% a year**. On validation, the monthly geometric return is about **0.4%**, with a maximum drawdown of about **36.5%**.
- Overfitting diagnostics still show **substantial** residual risk.

## Relevance to the screen

This is the counterweight to the large figures in [[he-manela-ross-von-wachter-2024-fundamentals-of-perpetual-futures]] (zero cost) and [[omole-enke-2024-deep-learning-bitcoin-direction]]. On perps, funding and slippage belong in any honest test of a long/short system.

Used in [[research-long-short-perp-and-futures-strategy-screen]] and [[high-return-backtest-red-flags]].
