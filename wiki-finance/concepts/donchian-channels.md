---
type: concept
title: Donchian Channels and Breakout Systems
address: c-000166
domain: trading
complexity: medium
status: developing
created: 2026-12-05
updated: 2026-12-05
sources:
  - turtle-rules-and-donchian-history
  - irwin-brorsen-1985-donchian-system
  - kurth-et-al-2026-is-trend-still-your-friend
  - wang-et-al-2015-technical-rules-chinese-market
  - rink-2023-technical-trading-rules
tags:
  - trading
  - donchian-channel
  - breakout
  - trend-following
  - turtle-trading
  - atr
  - position-sizing
related:
  - "[[richard-donchian]]"
  - "[[bollinger-bands]]"
  - "[[technical-indicators-and-risk-sizing]]"
  - "[[moving-average-trading-evidence]]"
  - "[[research-sma-bollinger-donchian-volume]]"
---

# Donchian Channels and Breakout Systems

A Donchian channel plots the **highest high** and **lowest low** of the last *n* bars. It was developed by [[richard-donchian]] and is the entry engine of the Turtle Trading system. Where [[bollinger-bands]] are built from standard deviation around an average, a Donchian channel is built from actual extremes, so a break of the channel means price has done something it has not done in *n* bars (Source: [[turtle-rules-and-donchian-history]]). Confidence: **high**.

## Formula

- **Upper** = max(high) over the last n bars.
- **Lower** = min(low) over the last n bars.
- **Middle** = (upper + lower) / 2 (optional).
- Default n = **20**. Channel width (upper − lower) is itself a volatility measure: narrow when price is stable, wide when it swings.

> [!warning] Off-by-one
> A breakout must be measured against the channel of the **previous** n bars (high[1]…high[n]). If today's bar is included, today's high can never exceed the upper band and the signal never fires. Many coding bugs come from this.

## Donchian's 4-week rule

Buy (and cover shorts) when price exceeds the highest price of the past four weeks; sell short (and close longs) when it falls below the lowest price of the past four weeks. The system is always in the market (stop-and-reverse). 4 weeks ≈ 20 trading days, which is where the default n = 20 comes from (Source: [[turtle-rules-and-donchian-history]]).

## The Turtle systems

Richard Dennis's Turtles (1983) used Donchian breakouts with volatility-based sizing (Source: [[turtle-rules-and-donchian-history]], from Curtis Faith's 2003 publication of the rules):

| | System 1 | System 2 |
|---|---|---|
| Entry | Break of 20-day high (long) or low (short) | Break of 55-day high or low |
| Exit | 10-day low (long) or high (short) | 20-day low or high |
| Filter | Skip the signal if the previous System 1 breakout would have been a winner | None; take every signal |
| Horizon | Weeks to a couple of months | Several months |

**Risk rules (shared):**

- **N** = 20-day Wilder-smoothed true range: N = (19 × previous N + TR) / 20.
- **Unit size** = 1% of account ÷ (N × dollars per point), so a 1 N move costs 1% of equity.
- **Initial stop** = 2 N from entry (a 2% account risk per unit).
- **Pyramiding:** add a unit every ½ N in the trade's favour, up to 4 units, raising stops as units are added.

Note the exit channel is shorter than the entry channel: the system lets winners run but gives back part of each trend before exiting. Low win rates (often 30–40%) with large average winners are typical of this design.

## Evidence

- **Early futures (strong):** an annually re-optimised 1–12 week Donchian system on 14 futures, 1963–1984, was profitable in 21 of 22 years after commissions, but returns fell from ~70% a year (1963–74) to ~36% (1975–84) and ~0% (1982–84). Returns were negatively correlated with stocks and bonds and improved a portfolio's risk–return trade-off (Source: [[irwin-brorsen-1985-donchian-system]]). Confidence: **medium** (single study; the return base is not stated in the summary read).
- **Equity indices (weak):** channel-breakout rules were among 6,406 rules whose predictability on 41 indices faded over time and was offset by low costs (Source: [[rink-2023-technical-trading-rules]]). On Chinese indices the best channel rule's edge was significant only in strongly trending periods (Source: [[wang-et-al-2015-technical-rules-chinese-market]]).
- **Modern decline of fast trend:** 5–20 day trend signals in futures lost most profitability after about 2008–09, concentrated in equity indices and currencies; 50–200 day signals mostly survived, with Sharpe falling from about 0.7 to 0.4 (Source: [[kurth-et-al-2026-is-trend-still-your-friend]]). The study tests EWMA signals, not channels; extending it to 20-day breakouts is an inference.
- A widely repeated retail backtest (4,887 trades, 35% win rate, 20-day default) concludes the plain channel may be unprofitable after slippage. Confidence: **low** (blog source quoted by Wikipedia).

> [!gap] No peer-reviewed post-2010 test of the 20/55-day Turtle rules on modern futures or crypto was found.

## Practical notes

- The channel says **where**; the Turtle sizing says **how much**. Most of the system's robustness comes from the sizing and exits, not the entry.
- Breakouts are vulnerable to **slippage**: everyone's stop or entry sits at the same obvious level. See [[order-book-and-execution-costs]].

## See also

[[bollinger-bands]] · [[technical-indicators-and-risk-sizing]] (ATR) · [[moving-average-trading-evidence]]
