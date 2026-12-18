---
type: source
title: "Zarattini, Aziz and Barbon (2024) — Beat the Market: An Effective Intraday Momentum Strategy for SPY"
address: c-000222
domain: trading
source_type: paper
author: "Carlo Zarattini, Andrew Aziz, Andrea Barbon"
date_published: 2024-05-10
url: "https://www.alexandria.unisg.ch/handle/20.500.14171/122124"
confidence: medium
status: ingested
created: 2026-12-18
updated: 2026-12-18
tags: [trading, intraday-momentum, spy, noise-boundary, vwap, high-return-screen]
key_claims:
  - "SPY intraday momentum with noise-boundary breakouts and VWAP trailing stops: 1,985% total net, 19.6% a year, Sharpe 1.33, 2007–2024"
  - "Maximum drawdown about 25%; Sharpe rises to 3.50 when VIX is above 40"
  - "Payoff ratio not reported in the paper; one QuantConnect replication shows a 1.97 profit-loss ratio at a 37% win rate"
---

# Zarattini, Aziz and Barbon (2024): Beat the Market (SPY intraday momentum)

Swiss Finance Institute Research Paper 24-97; first version May 2024, revised February 2025. Fourth place at the Quantpedia Awards 2025. A working paper, so confidence is **medium**.

## Rules (summary)

The strategy computes "noise boundaries" around the daily open from recent intraday moves and enters long or short when SPY breaks out of them, checking only at HH:00 and HH:30. It trails a VWAP-based stop, is flat at the close, and is volatility-targeted.

## Results (May 2007 – April 2024)

Total return **1,985%** net of costs, **19.6% a year**, Sharpe 1.33 against 0.45 for buy-and-hold SPY, and a maximum drawdown of about −25%. Performance improves with volatility: Sharpe reaches 3.50 when VIX is above 40.

## Replication (low confidence)

A public QuantConnect backtest built on the paper reports 7,727 orders, a 37% win rate, an average win of 0.90% against an average loss of −0.46% (**profit-loss ratio 1.97**), 9.9% compound annual return and a 32.8% drawdown. This is an informal replication with its own fee model, so it is not evidence about the paper's own numbers.

## Screen verdict

- **Return ≥ 70%:** passes on **cumulative** return (1,985%); fails on **annual** return (19.6%).
- **Reward-to-risk ≥ 2:1:** **not verifiable** from the paper; the replication lands just under 2:1.

Used in [[research-high-return-high-rr-strategy-papers]].
