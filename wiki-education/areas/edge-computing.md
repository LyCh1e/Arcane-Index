---
type: area
title: "Edge Computing and Analytics"
address: c-000294
domain: embedded-systems
status: active
created: 2027-01-02
updated: 2027-01-02
tags: [area, edge-computing, edge-ai, analytics, inf2009]
---

# Edge Computing and Analytics

Edge computing places computation and data close to where the data is produced. Edge analytics uses that position to turn raw data into immediate decisions. This area follows INF2009 and builds on [[embedded-systems]].

---

## Concept Pages

| Page | What it covers | Week |
|---|---|---|
| [[edge-computing-fundamentals]] | Definition, benefits, device–edge–cloud layers, hybrid model | 1 |
| [[audio-feature-extraction]] | Sampling, time and frequency features, mel scale, MFCC | 2 |
| [[edge-image-and-video-analytics]] | Preprocessing, landmarks, optical flow, YOLO | 2 |
| [[model-pruning-and-distillation]] | Prune and fine-tune cycle; teacher and student | 3 |
| [[model-quantisation]] | Scale and zero-point, symmetric and asymmetric, PTQ and QAT | 3 |
| [[collaborative-inference]] | Voting, averaging and weighted averaging | 3 |
| [[edge-caching]] | Popularity-based, proactive and collaborative caching | 4 |
| [[computation-offloading]] | Where to compute; binary and partial offloading | 4 |
| [[edge-performance-monitoring]] | Latency, profiling and energy tools; performance triangle | 5 |
| [[embedded-sensor-fusion-and-edge]] | Sensor fusion and TinyML (INF2004) | — |

## How the topics fit together

```mermaid
flowchart LR
    A[Raw data] --> B[Extract features]
    B --> C[Lightweight model]
    C --> D{Fast enough on the device?}
    D -->|Yes| E[Act locally]
    D -->|No| F[Offload to edge or cloud]
    G[Cached data and models] --> F
    H[Monitoring] --> D
```

## Sources

| Source | Week |
|---|---|
| [[inf2009-eca-w1-introduction-to-edge-computing]] | 1 |
| [[inf2009-eca-w2-multimedia-inference]] | 2 |
| [[inf2009-eca-w3-deep-learning-at-the-edge]] | 3 |
| [[inf2009-eca-w4-caching-and-offloading]] | 4 |
| [[inf2009-eca-w5-performance-monitoring]] | 5 |

Worked answers: [[inf2009-lecture-case-studies-worked]]. Exam notes: [[INF2009 - Edge Computing and Analytics Exam Notes]].

## Not yet covered by a lecture

Lectures after Week 5 and all labs. Add them here as they are ingested.

## Related Areas

- [[embedded-systems]] — the hardware underneath
- [[machine-learning]] — the models being compressed
- [[computer-vision]] — image and video methods
- [[performance-optimisation-design]] — performance engineering in general
- [[computer-networks]] — the links between device, edge and cloud
