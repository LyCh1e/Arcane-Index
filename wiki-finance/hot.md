---
type: meta
status: established
title: "Finance Hot Cache"
updated: 2026-12-05
tags: [meta, hot-cache, finance]
---

# Recent Context (Finance)

## Last Updated

2026-12-05 (autoresearch). **Session: SMA, Bollinger Bands, Donchian Channels and volume indicators.** New: [[synthesis/research-sma-bollinger-donchian-volume]], [[concepts/simple-moving-average]], [[concepts/bollinger-bands]], [[concepts/donchian-channels]], [[concepts/volume-indicators]], entities [[entities/john-bollinger]] and [[entities/richard-donchian]], and seven source pages.

**Four questions, four tools:** SMA = trend direction (lag (n − 1) / 2, same average lag as an EMA with k = 2 / (N + 1)); **Bollinger** = SMA(20) ± 2σ (population), %B = (close − lower) / (upper − lower), BandWidth = (upper − lower) / middle, and a tag is not a signal; **Donchian** = n-bar high/low, Turtle System 1 is 20-day entry / 10-day exit, System 2 is 55 / 20, sized by N (Wilder 20-day ATR) so 1 N = 1% of equity with a 2 N stop; **volume** = OBV (close direction), A/D and CMF (close location, blind to gaps), MFI (volume-weighted RSI, 80/20), VWAP (daily execution benchmark). **Evidence:** Bollinger rules failed to beat buy-and-hold after costs (Lento 2007); Donchian futures profits were large in 1963–74 but near zero by 1982–84 (Irwin and Brorsen 1985); fast 5–20 day trend signals broke after 2008/09 while 50–200 day signals survived (Kurth et al. 2026); OBV results are parameter-sensitive. **Gaps:** no modern peer-reviewed Turtle test; volume indicators on crypto/forex untested.

## Previous Session

2026-11-24 (autoresearch). **Session: EMAs in trading, and what the 9, 20 and 200 show.** New: [[synthesis/research-emas-in-trading]], [[concepts/exponential-moving-average]], [[concepts/ema-9-20-200-roles]], [[concepts/moving-average-trading-evidence]] and seven source pages.

**EMA = k x price + (1 - k) x previous EMA, with k = 2 / (N + 1)** (0.20 for the 9, 0.0952 for the 20, about 0.00995 for the 200); each EMA(N) puts about 86.5% of its weight on its last N bars. **By convention:** the 9 shows immediate momentum, the 20 the short-to-medium trend and pullback zone, the 200 the long-term trend filter. **Evidence:** the 200-day average improved risk-adjusted returns on indices (CFA Institute, Faber), but a 41-market study found predictability faded and low costs erased profits (Rink 2023); an EMA-crossover walk-forward on crypto only matched buy-and-hold (break-even cost about 0.4% per trade). The long-horizon tests use the **SMA**, not the 200 EMA; that gap and the "institutional 200" claim are logged as open questions.
