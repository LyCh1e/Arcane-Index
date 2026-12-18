---
type: synthesis
title: "Research: Trading Strategy Papers Since 2000 with ≥70% Returns and 1:2 or 1:3 Reward-to-Risk"
address: c-000229
domain: trading
created: 2026-12-18
updated: 2026-12-18
tags:
  - research
  - trading
  - strategy-screen
  - payoff-ratio
  - machine-learning
  - day-trading
  - autoresearch
status: developing
related:
  - "[[reward-to-risk-and-payoff-ratio]]"
  - "[[high-return-backtest-red-flags]]"
  - "[[concretum-research]]"
  - "[[krauss-do-huck-2017-statistical-arbitrage-sp500]]"
  - "[[fischer-krauss-2018-lstm-sp500]]"
  - "[[liu-tsyvinski-wu-2022-crypto-risk-factors]]"
  - "[[jiang-xu-liang-2017-drl-crypto-portfolio]]"
  - "[[zarattini-aziz-2023-orb-qqq]]"
  - "[[zarattini-barbon-aziz-2024-stocks-in-play-orb]]"
  - "[[zarattini-aziz-barbon-2024-spy-intraday-momentum]]"
  - "[[zarattini-pagani-barbon-2025-catching-crypto-trends]]"
  - "[[wilcox-crittenden-2005-trend-following-stocks]]"
  - "[[zhang-zohren-roberts-2020-drl-futures]]"
  - "[[moving-average-trading-evidence]]"
  - "[[donchian-channels]]"
sources:
  - "[[krauss-do-huck-2017-statistical-arbitrage-sp500]]"
  - "[[fischer-krauss-2018-lstm-sp500]]"
  - "[[liu-tsyvinski-wu-2022-crypto-risk-factors]]"
  - "[[jiang-xu-liang-2017-drl-crypto-portfolio]]"
  - "[[zarattini-aziz-2023-orb-qqq]]"
  - "[[zarattini-barbon-aziz-2024-stocks-in-play-orb]]"
  - "[[zarattini-aziz-barbon-2024-spy-intraday-momentum]]"
  - "[[zarattini-pagani-barbon-2025-catching-crypto-trends]]"
  - "[[wilcox-crittenden-2005-trend-following-stocks]]"
  - "[[zhang-zohren-roberts-2020-drl-futures]]"
---

# Research: Strategy Papers (2000–2026) with ≥70% Returns and 1:2 or 1:3 Reward-to-Risk

## Overview

The screen asked for trading-strategy research since 2000 that reports **at least a 70% return** and a **reward-to-risk of 1:2 or 1:3** (average win at least twice the average loss). Under the strict reading, with 70% **a year** net of costs and a **reported** payoff ratio of 2 or more, **no paper found passes both tests**. Papers with returns above 70% a year (mostly machine learning and crypto) do not report average win and average loss. Papers that do report a payoff of 2 or more (mostly trend following and opening-range breakout) earn 15–46% a year. Under a lenient reading, with 70% **cumulative** return over the backtest, two papers pass both tests.

> [!note] This is a literature screen, not investment advice. Backtested returns are hypothetical and routinely fail to survive costs, slippage and time.

## Screen results

| Paper | Strategy, market | Annual return | Cumulative | Payoff (avg win / avg loss) | Strict | Lenient |
|---|---|---|---|---|---|---|
| [[fischer-krauss-2018-lstm-sp500]] | LSTM long-short, S&P 500, 1992–2015 | **82.3%** net | — | not reported | ✗ (RR) | ✗ (RR) |
| [[krauss-do-huck-2017-statistical-arbitrage-sp500]] | ML ensemble long-short, S&P 500 | **73.0%** net | — | not reported | ✗ (RR) | ✗ (RR) |
| [[liu-tsyvinski-wu-2022-crypto-risk-factors]] | Crypto momentum long-short | ~140–213% (gross, ×52) | — | not reported | ✗ (RR) | ✗ (RR) |
| [[jiang-xu-liang-2017-drl-crypto-portfolio]] | Deep RL crypto portfolio | — | +300% in 50 days | not applicable | ✗ | ✗ |
| [[zarattini-aziz-2023-orb-qqq]] | 5-min ORB, QQQ / TQQQ | 31% / 46% | 675% / ~1,485% | ~3.7 implied (1:10 design) | ✗ (return) | **✓** |
| [[zarattini-pagani-barbon-2025-catching-crypto-trends]] | Donchian ensemble, crypto | 18–30% | 443% | 3.7–6.7 (secondary) | ✗ (return) | **✓** |
| [[zarattini-barbon-aziz-2024-stocks-in-play-orb]] | 5-min ORB, Stocks in Play | 41.6% | 1,637% | not reported | ✗ | ✗ (RR) |
| [[zarattini-aziz-barbon-2024-spy-intraday-momentum]] | SPY intraday momentum | 19.6% | 1,985% | not reported (~1.97 in a replication) | ✗ | ✗ (RR) |
| [[wilcox-crittenden-2005-trend-following-stocks]] | All-time-high breakout, US stocks | 15% (2025 update) | not reported | **2.56** | ✗ (return) | ✗ (return) |
| [[zhang-zohren-roberts-2020-drl-futures]] | Deep RL, futures | vol-targeted, low | — | ~1.0–1.1 (baselines) | ✗ | ✗ |

**Strict:** at least 70% a year net and a reported payoff of at least 2. **Lenient:** at least 70% cumulative and a payoff of at least 2, reported or derivable.

## Key findings

- **Return and reward-to-risk come from different literatures.** Returns above 70% a year come from daily long-short ML statistical arbitrage and crypto factor portfolios, which hold portfolios rather than discrete trades and so report Sharpe and drawdown but not payoff ratios (Source: [[reward-to-risk-and-payoff-ratio]]).
- **The 70%-a-year ML results have decayed.** Krauss et al.'s ensemble fell from 233.5% a year (1992–2001) to −18.0% (2010–2015), and Fischer and Krauss find LSTM profit near zero after costs from 2010 (Source: [[krauss-do-huck-2017-statistical-arbitrage-sp500]]; [[fischer-krauss-2018-lstm-sp500]]).
- **High-payoff strategies are low-win-rate breakouts.** ORB wins 24% of trades with an implied payoff of about 3.7:1; stock trend following wins 49% with a payoff of 2.56:1; crypto trend ensembles win 40–49% with gain-to-loss ratios of 3.7–6.7 (Source: [[zarattini-aziz-2023-orb-qqq]]; [[wilcox-crittenden-2005-trend-following-stocks]]; [[zarattini-pagani-barbon-2025-catching-crypto-trends]]).
- **Leverage, not edge, lifts ORB returns.** The same rules earn 31% a year on QQQ and 46% on 3x TQQQ (Source: [[zarattini-aziz-2023-orb-qqq]]).
- **Disciplined ML papers that do report payoff show it near 1:1.** Oxford-Man's deep RL futures paper reports Ave. P / Ave. L of about 1.0–1.1 for its baselines (Source: [[zhang-zohren-roberts-2020-drl-futures]]).

## Key entities

- [[concretum-research]]: authors of most of the papers that report R-multiples and hit ratios.

## Key concepts

- [[reward-to-risk-and-payoff-ratio]]: planned R:R versus realised payoff, expectancy, and break-even win rates (33.3% at 1:2, 25% at 1:3).
- [[high-return-backtest-red-flags]]: costs, decay, short windows, leverage, and cumulative-versus-annual framing.

## Contradictions

- The ORB paper reports +0.13R per trade on QQQ; an MQL5 CFD replication reproduces that gross figure but finds it about zero net of spread and slippage. The replication is the more conservative test, but it is an informal source (Source: [[zarattini-aziz-2023-orb-qqq]]).
- Liu, Tsyvinski and Wu find strong crypto momentum, while later samples (after mid-2020) find it negative and insignificant (Source: [[liu-tsyvinski-wu-2022-crypto-risk-factors]]).
- Jiang et al. claim +300% in 50 days; an informal replication reached about +100% in testing (Source: [[jiang-xu-liang-2017-drl-crypto-portfolio]]).

## Open questions

- Do any peer-reviewed papers report both annual returns above 70% and a payoff of at least 2? None were found in three rounds; ML trading papers in lower-tier journals and arXiv (many claiming huge returns) were not screened systematically.
- What do the full PDFs of Catching Crypto Trends (definition of "gain-to-loss") and Deep RL for Trading (DQN, PG and A2C payoff rows) say?
- What are the average win and average loss of Stocks in Play ORB and SPY intraday momentum in the original papers?
- Do intraday ORB results survive realistic slippage on single stocks, not only index CFDs?
- Skipped for the page budget: Gu, Kelly and Xiu (2020) ML asset pricing, Jegadeesh–Titman-style equity momentum and Moskowitz, Ooi and Pedersen's time-series momentum, all of which earn well below 70% a year and do not report payoff ratios.

## Sources

- [[krauss-do-huck-2017-statistical-arbitrage-sp500]]: Krauss, Do and Huck, *EJOR*, 2017
- [[fischer-krauss-2018-lstm-sp500]]: Fischer and Krauss, *EJOR*, 2018
- [[liu-tsyvinski-wu-2022-crypto-risk-factors]]: Liu, Tsyvinski and Wu, *Journal of Finance*, 2022
- [[jiang-xu-liang-2017-drl-crypto-portfolio]]: Jiang, Xu and Liang, arXiv, 2017
- [[zarattini-aziz-2023-orb-qqq]]: Zarattini and Aziz, SSRN, 2023
- [[zarattini-barbon-aziz-2024-stocks-in-play-orb]]: Zarattini, Barbon and Aziz, SFI, 2024
- [[zarattini-aziz-barbon-2024-spy-intraday-momentum]]: Zarattini, Aziz and Barbon, SFI, 2024
- [[zarattini-pagani-barbon-2025-catching-crypto-trends]]: Zarattini, Pagani and Barbon, SFI, 2025
- [[wilcox-crittenden-2005-trend-following-stocks]]: Wilcox and Crittenden, *The Technical Analyst*, 2005 (2025 update)
- [[zhang-zohren-roberts-2020-drl-futures]]: Zhang, Zohren and Roberts, *JFDS*, 2020
