---
type: source
title: "Krauss, Do and Huck (2017) — Deep Neural Networks, Gradient-Boosted Trees, Random Forests: Statistical Arbitrage on the S&P 500"
address: c-000216
domain: trading
source_type: paper
author: "Christopher Krauss, Xuan Anh Do, Nicolas Huck"
date_published: 2017
url: "https://doi.org/10.1016/j.ejor.2016.10.031"
confidence: high
status: ingested
created: 2026-12-18
updated: 2026-12-18
tags: [trading, machine-learning, statistical-arbitrage, random-forest, sp500, high-return-screen]
key_claims:
  - "Ensemble (DNN + GBT + RAF), k = 10 long and 10 short: 185.9% a year before costs, 73.0% after costs, 1992–2015"
  - "Sharpe after costs 1.81; maximum drawdown after costs 73.7%"
  - "Returns collapse over time: ENS 233.5% a year in 1992–2001, 22.3% in 2001–2008, −18.0% in 2010–2015"
  - "Average win and average loss are not reported, so the payoff ratio cannot be checked"
---

# Krauss, Do and Huck (2017): ML Statistical Arbitrage on the S&P 500

*European Journal of Operational Research* 259(2), 689–702; working-paper version FAU Discussion Paper 03/2016. Peer-reviewed, widely cited, so confidence is **high** for what the paper reports.

## Method

Daily, survivorship-free S&P 500 constituents, December 1992 to October 2015. Each model is trained on lagged returns and ranks stocks by the probability of beating the cross-sectional median the next day. The top k are bought and the bottom k sold short; costs are 5 bps per share per half-turn.

## Results (k = 10)

| Model | Annual return before costs | After costs | Sharpe after costs | Max drawdown after costs |
|---|---|---|---|---|
| DNN | 109.8% | 26.9% | 0.55 | 95.4% |
| GBT | 141.5% | 46.1% | 1.23 | 84.3% |
| RAF | 176.3% | 67.1% | 1.90 | 66.9% |
| **ENS** | 185.9% | **73.0%** | 1.81 | 73.7% |

Share of positive days after costs is only 51.7–54.2%.

## Decay

ENS after costs: 233.5% a year in 12/92–03/01, 22.3% in 04/01–08/08, 405.2% in the 09/08–12/09 crisis window, and **−18.0%** in 01/10–10/15 (max drawdown 70.3%). The authors attribute the decline to wider use of machine learning and cheaper computing.

## Screen verdict

- **Return ≥ 70%:** passes for the full sample (ENS only, 73.0% after costs), fails for every sub-period after 2001 except the 2008–09 crisis.
- **Reward-to-risk ≥ 2:1:** **not verifiable.** The paper reports medians and quartiles of daily returns, not average win and average loss.

Used in [[research-high-return-high-rr-strategy-papers]] and [[high-return-backtest-red-flags]].
