---
type: source
title: "INF2009 ECA — W2: Edge Analytics for Multimedia Inference"
address: c-000280
domain: embedded-systems
source-type: lecture-slides
course: INF2009
status: ingested
created: 2027-01-02
updated: 2027-01-02
tags: [inf2009, lecture, edge-computing, audio, mfcc, computer-vision, optical-flow, yolo]
---

# Source: INF2009 Week 2 — Edge Analytics for Multimedia Inference

**File:** `raw/INF2009 Edge Computing and Analytics - Week 2 - Edge Analytics for Multimedia Inference.md`
**Presenter:** Asst Prof. Tan Zheng Hui Ernest, Singapore Institute of Technology
**Type:** 32-slide lecture deck (Rev 1.1, AY26/27 Trimester 2)
**Concept pages:** [[audio-feature-extraction]], [[edge-image-and-video-analytics]]

> [!key-insight] Two steps close the gap between raw media and a small device
> **Efficient feature extraction** keeps only the useful information; a **lightweight AI model** then works on those features.

---

## Summary

- Audio is captured by **sampling** (at least twice the highest frequency) and **quantisation** (for example 16-bit).
- Audio features come in three groups: **time** (envelope, RMS, zero-crossing rate), **frequency** (spectral centroid, spectral contrast) and **time-frequency** (spectrogram, MFCC).
- MFCC = FFT → mel scale → logarithm → discrete cosine transform.
- Images are described by **spatial** resolution (how many pixels) and **intensity** resolution (how many bits).
- Cheap preprocessing comes first: histogram, equalisation, Gaussian and median filtering.
- Learned CNN features, hand landmarks (21 points), Lucas–Kanade optical flow and YOLO cover recognition, gestures, motion and detection.

## Slide guide

| Slide | Topic | Key content |
|---|---|---|
| 1–3 | Title, agenda, compute gap | Limited CPU, memory and power against a stream of raw data |
| 4 | Analogue wave to digital data | Sampling, Nyquist, quantisation |
| 5 | Time-domain features | Envelope, RMS, zero-crossing rate |
| 6 | Time-frequency features | DFT through the FFT; spectrogram |
| 7–8 | Mel scale and MFCC | Mel formula; four-step MFCC process |
| 9 | Frequency features | Band energy ratio (spectral contrast); spectral centroid |
| 10–14 | Siren detector case study | Centroid over time; latency and accuracy first |
| 15–17 | Audio inference | Keyword spotting, sound events, YAMNet demo |
| 18–21 | Image acquisition and preprocessing | Resolution, histogram, equalisation, filtering |
| 22–23 | Learned features and landmarks | CNN hierarchy; palm detector on frame 1 only |
| 24 | Motion estimation | Lucas–Kanade least squares |
| 25 | YOLO | Backbone, neck, head; YOLO11 speed against accuracy |
| 26–27 | Demos | Image and video notebooks |
| 28–30 | Deployment blueprints | Smart speaker, robotic gestures, lane detection |
| 31–32 | Summary, references | Three textbooks |

## Figures worth remembering

| Item | Figure |
|---|---|
| Speech sampling rate | 16 kHz |
| Hand landmarks | 21 points, numbered 0 (wrist) to 20 (little fingertip) |
| YOLO11n, read off the chart | About 39.5 mAP at about 1.5 ms per image on a T4 GPU |
| YOLO11x, read off the chart | About 54.7 mAP at about 12.5 ms per image on a T4 GPU |

## Notes

- The YOLO latencies were measured on a **T4 data-centre GPU with TensorRT**. They do not predict speed on a Raspberry Pi.
- The printed spectrogram formula combines $20\log_{10}$ with a square. The usual forms are $20\log_{10}|X|$ or $10\log_{10}|X|^2$.
- The spectral contrast and centroid formulas sum over $k$ but write the terms with $n$. Read $n$ as the frequency bin $k$.
- The Colab notebooks and the xSiTe application were not opened during this ingest.
