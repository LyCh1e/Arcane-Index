---
type: source
title: "Jiang, Xu and Liang (2017) — A Deep Reinforcement Learning Framework for the Financial Portfolio Management Problem"
address: c-000219
domain: trading
source_type: paper
author: "Zhengyao Jiang, Dixing Xu, Jinjun Liang"
date_published: 2017-07-16
url: "https://arxiv.org/abs/1706.10059"
confidence: low
status: ingested
created: 2026-12-18
updated: 2026-12-18
tags: [trading, reinforcement-learning, cryptocurrency, portfolio, high-return-screen]
key_claims:
  - "EIIE deep RL agents (CNN, RNN, LSTM) achieve at least 4-fold returns in 50 days in crypto backtests with 0.25% commission"
  - "Trading period of 30 minutes on a crypto exchange; three short back-test windows"
  - "No payoff ratio or win rate reported"
---

# Jiang, Xu and Liang (2017): Deep RL for Crypto Portfolio Management

arXiv 1706.10059 (Xi'an Jiaotong-Liverpool University). A preprint with three short backtests, so confidence is **low** despite about 100 citations.

## Claims

- The framework (Ensemble of Identical Independent Evaluators, a portfolio-vector memory, online stochastic batch learning) reallocates a crypto portfolio every 30 minutes.
- With a 0.25% commission it reaches **at least 4-fold returns in 50 days** (+300%), beating the benchmark portfolio-selection algorithms. An earlier version (arXiv 1612.01277) claimed 10-fold in about 1.8 months.

## Caveats

- Each test window is about 50 days long, so the result says nothing about performance across market regimes.
- An independent replication (wassname, GitHub) reached about 190% growth in training and 100% in testing over 50 days, well short of the claimed 300%. It is an informal source, so treat it as **low** confidence.

## Screen verdict

- **Return ≥ 70%:** passes as reported (over 50 days).
- **Reward-to-risk ≥ 2:1:** **not applicable.** A continuously rebalanced portfolio has no discrete trades with stops and targets.

Used in [[research-high-return-high-rr-strategy-papers]] and [[high-return-backtest-red-flags]].
