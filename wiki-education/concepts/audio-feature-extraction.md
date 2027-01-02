---
type: concept
title: "Audio Feature Extraction"
address: c-000285
domain: embedded-systems
course: INF2009
source: inf2009-eca-w2-multimedia-inference
complexity: high
status: established
created: 2027-01-02
updated: 2027-01-02
tags: [inf2009, edge-computing, audio, sampling, fft, spectrogram, mfcc, keyword-spotting]
---

# Audio Feature Extraction

Raw audio is too large and unstructured for a small device to analyse directly. **Feature extraction** reduces it to a few informative numbers that a lightweight model can use.

Source: [[inf2009-eca-w2-multimedia-inference]].

---

## 1. From wave to numbers

1. **Sampling** measures the amplitude at regular intervals. Speech commonly uses 16 kHz.
2. **Quantisation** maps each sample to a discrete level, such as a 16-bit integer.

**Nyquist:** sample at least twice as fast as the highest frequency in the signal.

$$f_s \ge 2 f_{max}$$

At 16 kHz the highest frequency that can be represented is 8 kHz.

---

## 2. The feature map

| Group | Feature | Tells you | Sensitive to |
|---|---|---|---|
| Time | Envelope | Peak amplitude; onsets | Outliers (strongly) |
| Time | Root mean square (RMS) | Energy, close to loudness | Outliers (less) |
| Time | Zero-crossing rate | How often the sign changes; pitch, speech or music | Noise |
| Frequency | Spectral centroid | "Brightness", the centre of gravity of the spectrum | — |
| Frequency | Spectral contrast (band energy ratio) | Low against high band energy | Choice of the split frequency |
| Time-frequency | Spectrogram | Which frequencies are present, and when | Window length |
| Time-frequency | MFCC | Compact description of phonetic content | — |

Time-domain features are cheap but sensitive to noise. They tell you **when** something happens; frequency features tell you **what** it is.

---

## 3. Formulas

For a window of $K$ samples centred on $k$:

$$AE_k = \max\big(s(k - K/2), \ldots, s(k + K/2)\big)$$

$$RMS_k = \sqrt{\frac{1}{K}\sum_{i} s(i)^2}$$

$$ZCR_k = \frac{1}{2}\sum_{i} \left| \operatorname{sgn}(s(i)) - \operatorname{sgn}(s(i+1)) \right|$$

Each crossing changes the sign by 2, which is why the sum is halved.

**Discrete Fourier transform**, computed with the fast Fourier transform (FFT):

$$X[k] = \sum_{n=0}^{N-1} x[n]\, e^{-i 2\pi k n / N}$$

**Spectrogram:** run the FFT on consecutive, overlapping windows and plot the magnitude in decibels, $20\log_{10}|X|$.

**Spectral centroid and band energy ratio**, for magnitude $S(k)$ in frequency bin $k$ and split bin $F$:

$$SC = \frac{\sum_k k\,S(k)}{\sum_k S(k)} \qquad BER = \frac{\sum_{k=0}^{F-1} S(k)^2}{\sum_{k=F}^{N-1} S(k)^2}$$

> [!note] Cleaned-up notation
> The slides print the spectrogram with both $20\log_{10}$ and a square, and index the last two formulas with $n$ inside a sum over $k$. The versions above use the conventional notation.

---

## 4. Mel scale and MFCC

People hear pitch on a scale that is close to logarithmic. The mel scale copies this.

$$mel = 2595 \log_{10}\left(1 + \frac{f}{700}\right)$$

| Step | Change in mels |
|---|---|
| 100 → 200 Hz | 150.5 → 283.2, a change of 133 |
| 7,000 → 8,000 Hz | 2,702 → 2,840, a change of 138 |

A 100 Hz step at the bottom therefore sounds about as large as a 1,000 Hz step near the top.

```mermaid
flowchart LR
    A[Windowed signal] --> B[FFT: spectrogram]
    B --> C[Map to mel scale]
    C --> D[Logarithm]
    D --> E[Discrete cosine transform]
    E --> F[MFCCs]
```

The cosine transform produces a small set of coefficients, so the input to the model is compact.

---

## 5. Using the features

| Task | Input | Model | Example |
|---|---|---|---|
| Keyword spotting | MFCCs, continuously | Very small CNN or RNN | "Hey Siri" |
| Sound event detection | Spectrogram or MFCCs | Lightweight CNN | Glass breaking, smoke alarm |

**Smart speaker blueprint:** extract MFCCs and spot the keyword on the device; stream audio to the cloud only after the keyword is detected. This saves bandwidth and limits what leaves the home.

**Choosing a feature.** A siren rises and falls in pitch while a car horn is steady, so track the **spectral centroid** over time. RMS would only show that both are loud. See [[inf2009-lecture-case-studies-worked]].

---

## Connections

- [[edge-image-and-video-analytics]] — the same two-step strategy for pictures
- [[convolutional-neural-networks]] — treat a spectrogram as an image
- [[embedded-io-and-interrupts]] — the analogue-to-digital converter that does the sampling
- [[model-quantisation]] — a different use of the word *quantisation*: model weights, not samples
- [[edge-computing-fundamentals]] — why this happens on the device
