---
type: source
title: "Zarattini, Pagani and Barbon (2025) — Catching Crypto Trends: A Tactical Approach for Bitcoin and Altcoins"
address: c-000223
domain: trading
source_type: paper
author: "Carlo Zarattini, Alberto Pagani, Andrea Barbon"
date_published: 2025-04
url: "https://ideas.repec.org/p/chf/rpseri/rp2580.html"
confidence: medium
status: ingested
created: 2026-12-18
updated: 2026-12-18
tags: [trading, cryptocurrency, trend-following, donchian-channel, volatility-targeting, high-return-screen]
key_claims:
  - "Ensemble of Donchian-channel trend models, 25% volatility target, leverage capped at 200%"
  - "Diversified 20-coin programme at 10 bps: 443% cumulative, 18% CAGR, Sharpe 1.57, max drawdown 11%, alpha 10.8% vs Bitcoin (2015–2025)"
  - "Bitcoin Combo model: about 30% CAGR, Sharpe 1.58, alpha 14%"
  - "Trade statistics show win rates of 40–49% for the short look-backs and gain-to-loss ratios of 3.7 to 6.7"
---

# Zarattini, Pagani and Barbon (2025): Catching Crypto Trends

Swiss Finance Institute Research Paper 25-80, April 2025. A working paper, so confidence is **medium**. The trade statistics below come from secondary summaries (tradingstrategy.ai and Quantified Strategies), not from the PDF itself.

## Design

The strategy is long-only trend following built from an ensemble of [[donchian-channels]] breakout models with different look-backs. Each position is sized to **25% annualised volatility** (25% divided by the 90-day standard deviation), with allocation capped at 200%, and the portfolio rotates monthly through the top 20 liquid coins.

## Results (January 2015 – March 2025)

- **Diversified 20-coin programme, 10 bps costs:** 443% cumulative, 18% CAGR, 9% volatility, Sharpe 1.57, Sortino 1.97, max drawdown 11%, annualised alpha 10.8%, beta 0.08.
- **Bitcoin Combo (single coin):** about 30% CAGR, Sharpe 1.58, alpha 14%.
- **Trade profile:** positively skewed. The short look-back models win 40–49% of trades, with worst trades near −5% and best trades of 29–69%, and **gain-to-loss ratios of 3.7 to 6.7**. The 5-day model makes 292 trades at a 41% win rate.

## Screen verdict

- **Return ≥ 70%:** passes on **cumulative** return (443%); fails on **annual** return (18–30%).
- **Reward-to-risk ≥ 2:1:** **passes** (gain-to-loss 3.7–6.7, secondary source).

> [!gap] Confirm in the original PDF whether "gain-to-loss" means average win divided by average loss per trade, or total gains divided by total losses (a profit factor).

Used in [[research-high-return-high-rr-strategy-papers]] and [[reward-to-risk-and-payoff-ratio]].
