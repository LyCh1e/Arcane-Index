---
type: concept
title: Short-Term Mean Reversion (IBS, RSI(2), Multiple Days Down, Pairs)
address: c-000236
domain: trading
complexity: medium
status: developing
created: 2026-12-18
updated: 2026-12-18
sources:
  - pagonidis-2013-ibs-effect
  - ibs-es-futures-replication-2026
  - connors-alvarez-2009-multiple-days-down-replication
  - rsi2-index-dip-buying-backtests-2026
  - gatev-goetzmann-rouwenhorst-2006-pairs-trading
  - fischer-krauss-2018-lstm-sp500
tags:
  - trading
  - mean-reversion
  - ibs
  - rsi-2
  - pairs-trading
related:
  - "[[reward-to-risk-and-payoff-ratio]]"
  - "[[research-high-win-rate-and-total-r-strategy-papers]]"
  - "[[larry-connors]]"
  - "[[bollinger-bands]]"
---

# Short-Term Mean Reversion

Strategies that buy short-term weakness (or sell strength) and exit on a bounce, usually within 1–10 days. They are the main source of **win rates above 60%** in the trading literature.

## Common signals

| Signal | Typical rule | Source |
|---|---|---|
| Internal bar strength | IBS = (close − low) / (high − low); buy below 0.2, exit next close or above 0.8 | [[pagonidis-2013-ibs-effect]] |
| RSI(2) pullback | Above the 200-day SMA, buy when RSI(2) < 5–10, exit above the 5-day SMA | [[rsi2-index-dip-buying-backtests-2026]] |
| Multiple days down | Several consecutive down closes in an uptrend | [[connors-alvarez-2009-multiple-days-down-replication]] |
| Pairs spread | Open at a 2σ divergence, close at convergence | [[gatev-goetzmann-rouwenhorst-2006-pairs-trading]] |
| ML short-term reversal | LSTM picks are high-volatility, short-term losers | [[fischer-krauss-2018-lstm-sp500]] |

## Trade profile

- **High win rate (67–75%) and a payoff near or below 1** (0.58–1.11 in the tests filed here). Many small wins pay for occasional larger losses.
- **Often no hard stop.** Exits come from the bounce or a time limit. R is therefore defined after the fact (1R = average loss), not before entry.
- **Low time in the market** (about 9% for Multiple Days Down), so a single market produces few trades a year. Large total R needs either a long history or many markets.

## Evidence and caveats

- The IBS and RSI(2) effects are strongest in equity **indices** and in high-volatility periods (Source: [[pagonidis-2013-ibs-effect]]).
- They are cost-sensitive. Kinlay finds QQQ IBS results "distinctly less encouraging" once $0.02 a share in slippage is charged.
- They decay. IBS returns on SPY and EWS turned negative in 2015–2016, and RSI(2) on the S&P 500 made a 1.7% CAGR from 2016 to 2026 against 13.5% for buy-and-hold.
- The evidence base is mostly practitioner work. Peer-reviewed tests (Gatev et al. 2006) report monthly portfolio returns, not trade win rates.

## See also

[[reward-to-risk-and-payoff-ratio]] · [[high-return-backtest-red-flags]] · [[bollinger-bands]] (band-touch mean reversion)
