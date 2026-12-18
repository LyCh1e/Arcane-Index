---
type: source
title: "Zhang, Zohren and Roberts (2020) — Deep Reinforcement Learning for Trading"
address: c-000225
domain: trading
source_type: paper
author: "Zihao Zhang, Stefan Zohren, Stephen Roberts"
date_published: 2020
url: "https://arxiv.org/abs/1911.10107"
confidence: medium
status: ingested
created: 2026-12-18
updated: 2026-12-18
tags: [trading, reinforcement-learning, futures, volatility-scaling, payoff-ratio, high-return-screen]
key_claims:
  - "DQN, policy-gradient and A2C agents trade the 50 most liquid futures, 2011–2019, with volatility scaling and transaction costs"
  - "The paper reports '% of +ve returns' and 'Ave. P / Ave. L', one of the few ML trading papers to report a payoff ratio"
  - "Baseline payoff ratios on commodities are about 1.0–1.1 (long-only 0.989, sign(R) 1.084, MACD 1.026)"
  - "Returns are volatility-targeted, so annual returns sit far below 70%"
---

# Zhang, Zohren and Roberts (2020): Deep RL for Trading

*Journal of Financial Data Science* (2020); arXiv 1911.10107, Oxford-Man Institute. Confidence **medium**: a peer-reviewed journal, but the full results table could not be captured.

## Why it is in this screen

It is a counter-example on method. Oxford-Man papers report **"% of +ve returns" and "Ave. P / Ave. L"** alongside Sharpe ratios, the same quantities a reward-to-risk filter needs. Their numbers show what disciplined, volatility-scaled strategies look like:

| Commodity baseline | E(R) | Sharpe | % positive | Ave. P / Ave. L |
|---|---|---|---|---|
| Long-only | −0.710 | −0.726 | 47.3% | 0.989 |
| Sign(R) momentum | 0.347 | 0.354 | 49.4% | 1.084 |
| MACD | −0.171 | −0.175 | 48.6% | 1.026 |

E(R) here is in volatility-scaled units, not percent. The DQN performs best overall and A2C second, but their rows were not captured.

## Screen verdict

- **Return ≥ 70%:** fails (volatility-targeted).
- **Reward-to-risk ≥ 2:1:** fails for the baselines (about 1:1).

> [!gap] DQN, PG and A2C payoff ratios still need to be extracted from the full table.

Used in [[research-high-return-high-rr-strategy-papers]] and [[reward-to-risk-and-payoff-ratio]].
