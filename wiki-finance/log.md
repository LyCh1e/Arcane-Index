---
type: meta
status: established
title: "Finance Operation Log"
updated: 2026-12-18
tags: [meta, log, finance]
---

# Finance Operation Log

Chronological record of finance wiki operations. Append-only; new entries go at the TOP. Entries before 2026-11-25 were ported from the school wiki log.

## [2026-12-18] autoresearch | Long-only vs short-only strategies on perps and futures (both screens)

- Rounds: 2 (clarified scope: long and short strategies scored separately)
- Sources found: 4 new source pages (7 searches and 6 fetches), plus 5 reused
- Pages created: [[sources/connors-alvarez-2009-etf-pattern-es-ty-long-short-replication]], [[sources/short-only-rsi-index-futures-2026]], [[sources/token-unlock-short-perps-2026]], [[sources/jung-uhl-2026-basis-momentum-asymmetry]]
- Pages updated: [[synthesis/research-long-short-perp-and-futures-strategy-screen]] (pointer note), `wiki-finance/index.md`, `wiki-finance/hot.md`, `.vault-meta/address-counter.txt` (c-000247 to c-000251)
- Synthesis: [[synthesis/research-long-only-vs-short-only-perp-and-futures-strategies]]
- Key finding: Long-only mean reversion on ES/NQ futures passes Screen A (+81R to +180R, low confidence); no short-only strategy passes either screen (TY short 81% wins but ~+30R; perp unlock shorts 77% wins, ~+6R, −87% drawdown).

## [2026-12-18] autoresearch | Long-and-short strategies on perpetual futures and futures (both screens)

- Rounds: 3
- Sources found: 6 new source pages (6 searches and 7 fetches), plus 2 reused
- Pages created: [[sources/he-manela-ross-von-wachter-2024-fundamentals-of-perpetual-futures]], [[sources/schmeling-schrimpf-todorov-2025-crypto-carry]], [[sources/moskowitz-ooi-pedersen-2012-time-series-momentum]], [[sources/bui-nguyen-2026-adaptivetrend-crypto-perps]], [[sources/omole-enke-2024-deep-learning-bitcoin-direction]], [[sources/deng-2025-autoquant-perp-backtest-realism]], [[concepts/crypto-carry-and-funding-arbitrage]]
- Pages updated: [[concepts/perpetual-futures]] (Strategy evidence section), `wiki-finance/index.md`, `wiki-finance/hot.md`, `.vault-meta/address-counter.txt` (c-000239 to c-000246)
- Synthesis: [[synthesis/research-long-short-perp-and-futures-strategy-screen]]
- Key finding: No long/short perp or futures study passes either screen; hedged carry and convergence trades have no R and fall to ~13% a year net, directional systems win 41–54% at 10–40% a year, and the only >70% directional claim (6,654%) is not verifiable.

## [2026-12-18] autoresearch | Strategies with ≥60% win rate and ≥ +50R total

- Rounds: 3
- Sources found: 6 new source pages (9 searches and 6 fetches), plus 4 pages reused from the earlier screen
- Pages created: [[sources/gatev-goetzmann-rouwenhorst-2006-pairs-trading]], [[sources/pagonidis-2013-ibs-effect]], [[sources/connors-alvarez-2009-multiple-days-down-replication]], [[sources/ibs-es-futures-replication-2026]], [[sources/rsi2-index-dip-buying-backtests-2026]], [[sources/bondarenko-put-writing-indexes]], [[concepts/short-term-mean-reversion]], [[entities/larry-connors]]
- Pages updated: [[concepts/reward-to-risk-and-payoff-ratio]] (new Total R section), `wiki-finance/index.md`, `wiki-finance/hot.md`, `.vault-meta/address-counter.txt` (c-000230 to c-000238)
- Synthesis: [[synthesis/research-high-win-rate-and-total-r-strategy-papers]]
- Key finding: Only short-term mean reversion on index futures passes (Multiple Days Down ~+81R/+110R at 75% wins; IBS ~+180R at 67% wins), and only in low-confidence practitioner replications; peer-reviewed high-win-rate work cannot be scored in R.

## [2026-12-18] autoresearch | Strategy papers since 2000 with ≥70% returns and 1:2 or 1:3 reward-to-risk

- Rounds: 3
- Sources found: 10 source pages (16 searches and 10 fetches)
- Pages created: [[sources/krauss-do-huck-2017-statistical-arbitrage-sp500]], [[sources/fischer-krauss-2018-lstm-sp500]], [[sources/liu-tsyvinski-wu-2022-crypto-risk-factors]], [[sources/jiang-xu-liang-2017-drl-crypto-portfolio]], [[sources/zarattini-aziz-2023-orb-qqq]], [[sources/zarattini-barbon-aziz-2024-stocks-in-play-orb]], [[sources/zarattini-aziz-barbon-2024-spy-intraday-momentum]], [[sources/zarattini-pagani-barbon-2025-catching-crypto-trends]], [[sources/wilcox-crittenden-2005-trend-following-stocks]], [[sources/zhang-zohren-roberts-2020-drl-futures]], [[concepts/reward-to-risk-and-payoff-ratio]], [[concepts/high-return-backtest-red-flags]], [[entities/concretum-research]]
- Pages updated: `wiki-finance/index.md`, `wiki-finance/hot.md`, `.vault-meta/address-counter.txt` (c-000216 to c-000229 used)
- Synthesis: [[synthesis/research-high-return-high-rr-strategy-papers]]
- Key finding: No paper found reports both ≥70% a year net and a payoff ratio of 2 or more; the 70%+ papers (ML statistical arbitrage, crypto momentum) omit payoff ratios and have decayed, while the high-payoff papers (ORB, trend following) earn 15–46% a year, and only two pass on a cumulative-return reading.

## [2026-12-07] link | Job interview wiki added

- Added a link to [[wiki-job-interview/index|the job interview wiki]] under Related wikis in this wiki's index

## [2026-12-05] autoresearch | SMA, Bollinger Bands, Donchian Channels and volume indicators

- Rounds: 3
- Sources found: 7 source pages (about 20 pages read or skimmed across 10 searches and 11 fetches)
- Pages created: [[concepts/simple-moving-average]], [[concepts/bollinger-bands]], [[concepts/donchian-channels]], [[concepts/volume-indicators]], [[entities/john-bollinger]], [[entities/richard-donchian]], [[sources/indicator-reference-definitions-2026-12-05]], [[sources/turtle-rules-and-donchian-history]], [[sources/irwin-brorsen-1985-donchian-system]], [[sources/kurth-et-al-2026-is-trend-still-your-friend]], [[sources/lento-gradojevic-wright-2007-bollinger-bands]], [[sources/ni-et-al-2020-bollinger-bands-taiwan-50]], [[sources/wang-et-al-2015-technical-rules-chinese-market]]
- Pages updated: [[concepts/technical-indicators-and-risk-sizing]] (See also), `wiki-finance/index.md`, `wiki-finance/hot.md`
- Synthesis: [[synthesis/research-sma-bollinger-donchian-volume]]
- Key finding: The four tools cover trend, volatility, breakout and participation; their definitions are settled, but costed evidence for profits is weak and has decayed, with slow trend signals surviving better than fast ones and volume indicators barely tested.

## [2026-11-25] restructure | Split finance content out of the school wiki

- `wiki/` renamed to `wiki-education/`; `wiki-finance/` created.
- Ported 17 pages: 8 concepts, 8 sources and 1 synthesis page (all trading and EMA material).
- Related indexes: [[wiki-education/index|School wiki index]], [[wiki-finance/index|Finance wiki index]].

## [2026-11-24] autoresearch | EMAs in trading and what the 9, 20 and 200 EMAs show

- Rounds: 3
- Sources found: 7 source pages (about 25 pages read or skimmed across 8 searches and 10 fetches)
- Pages created: [[concepts/exponential-moving-average]], [[concepts/ema-9-20-200-roles]], [[concepts/moving-average-trading-evidence]], [[sources/cfa-moving-averages-sp500-2022]], [[sources/faber-tactical-asset-allocation-10-month-sma]], [[sources/rink-2023-technical-trading-rules]], [[sources/mroziewicz-slepaczuk-2026-ema-crossover]], [[sources/gray-2014-simulation-sma-rules]], [[sources/factset-golden-death-crosses-2018]], [[sources/ema-practitioner-references-2026-11-24]]
- Pages updated: [[concepts/technical-indicators-and-risk-sizing]], `wiki/index.md`, `wiki/sources/_index.md`, `wiki/concepts/_index.md` (new Trading section)
- Synthesis: [[synthesis/research-emas-in-trading]]
- Key finding: The 9, 20 and 200 EMAs are three horizons (momentum, short-to-medium trend, long-term filter) by trader convention, and the research supports slow trend filters as risk reducers far more than fast crossovers, which costs and decay erode; the 200-day evidence is for the SMA, not the EMA.

## [2026-11-19] autoresearch | Trading — perpetuals, candlesticks, order books, indicators

- Trigger: wiki had no coverage; five web searches run and findings ingested.
- Summary: [[sources/trading-autoresearch-2026-11-19]]
- New: [[concepts/perpetual-futures]], [[concepts/perpetual-dex-landscape]], [[concepts/candlestick-charts-and-patterns]], [[concepts/order-book-and-execution-costs]], [[concepts/technical-indicators-and-risk-sizing]].
- Updated: index.md, hot.md.

