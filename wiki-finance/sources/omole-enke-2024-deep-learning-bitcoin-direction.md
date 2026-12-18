---
type: source
title: "Omole and Enke (2024) — Deep Learning for Bitcoin Price Direction Prediction: Models and Trading Strategies Empirically Compared"
address: c-000243
domain: trading
source_type: paper
author: "Oluwadamilare Omole, David Enke (Missouri University of Science and Technology)"
date_published: 2024-08-05
url: "https://doi.org/10.1186/s40854-024-00643-1"
confidence: low
status: ingested
created: 2026-12-18
updated: 2026-12-18
tags: [trading, deep-learning, bitcoin, long-short, on-chain, perp-screen]
key_claims:
  - "Boruta feature selection with a CNN–LSTM predicts Bitcoin direction with 82.44% accuracy from on-chain data"
  - "A long-and-short strategy driven by the predictions reports a 6,654% annual return in backtests"
  - "82.44% is prediction accuracy, not trade win rate; costs, trade count and test length are not in the abstract"
---

# Omole and Enke (2024): Deep Learning for Bitcoin Direction

*Financial Innovation* 10, article 117 (2024); peer-reviewed in an open-access journal. The headline figure is extreme and only the abstract and press release were read, so confidence is **low**.

## Claims

- Models compared: CNN–LSTM, LSTNet, a temporal convolutional network and an ARIMA benchmark, using on-chain features selected by Boruta, a genetic algorithm or LightGBM. **Boruta with CNN–LSTM** scores best, at **82.44% accuracy**.
- Three trading strategies and three positions are backtested. The **long-and-short** buy-and-sell approach driven by the most accurate predictions reports a **6,654% annual return**.

## Why this is a red flag

- **Accuracy is not win rate.** Correct direction calls on bars do not equal profitable trades after spread, fees, funding and slippage.
- **The test window is not stated** in the abstract. An annual figure in the thousands of percent usually means a short window annualised, near-zero costs, or look-ahead in features. On-chain data is published with a delay, which creates look-ahead risk. See [[high-return-backtest-red-flags]].
- It is not clear whether the short leg uses perps, futures or a notional short.

## Screen verdict

- **Screen B:** the return passes as reported; the payoff ratio is not reported. **Not verifiable.**
- **Screen A:** the trade win rate is not reported. **Not verifiable.**

> [!gap] Read the full paper for the test window, cost model, trade count and how on-chain data is time-stamped.

Used in [[research-long-short-perp-and-futures-strategy-screen]].
