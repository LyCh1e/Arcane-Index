---
type: source
title: "INF2009 ECA — W4: Edge Caching and Computation Offloading"
address: c-000282
domain: embedded-systems
source-type: lecture-slides
course: INF2009
status: ingested
created: 2027-01-02
updated: 2027-01-02
tags: [inf2009, lecture, edge-computing, edge-caching, computation-offloading, robotics, on-device-llm]
---

# Source: INF2009 Week 4 — Edge Caching and Computation Offloading for Edge Analytics

**File:** `raw/INF2009 Edge Computing and Analytics - Week 4 - Edge Caching and Computation Offloading for Edge Analytics.md`
**Presenter:** Asst Prof. Tan Zheng Hui Ernest, Singapore Institute of Technology
**Type:** 45-slide lecture deck (Rev 1.4, AY26/27 Trimester 2)
**Concept pages:** [[edge-caching]], [[computation-offloading]] · related: [[edge-computing-fundamentals]]

> [!key-insight] Right data, right place
> **Caching** has the right data ready at the edge. **Offloading** runs the computation in the right place. Together, a task arrives at a server that already holds the model it needs.

---

## Summary

- Waiting for data is the biggest bottleneck in edge analytics; caching removes much of it.
- Three caching strategies: **popularity-based**, **proactive** (predictive) and **collaborative**.
- Offloading chooses between the **device**, the **edge server** and the **cloud server**.
- Four decision factors: task complexity, end-to-end latency requirement, network conditions and energy.
- **Binary** offloading moves the whole task; **partial** offloading splits it.
- Synergy: with a 500 MB recognition model already cached at the edge, the response falls from seconds to milliseconds.

## Slide guide

| Slide | Topic | Key content |
|---|---|---|
| 1–4 | Title, agenda, motivation, two pillars | Warehouse robot; caching and offloading support edge analytics |
| 5–7 | Edge caching | Definition, benefits, wind turbine (last 30 minutes cached) |
| 8–12 | Strategies | Popularity-based, proactive, collaborative, each with a flowchart |
| 13 | Demo | Caching simulation |
| 14–18 | Smart stadium case study | 55,000 fans; popularity-based, then predictive |
| 19 | Caching opportunities | Latency, cost, resilience |
| 20–23 | Offloading | Definition, three locations, four factors, mobile AR |
| 24–26 | Binary and partial | Flowcharts; partial adds a "split tasks" step |
| 27–28 | Demos | Simulation; YOLO11 and YOLO12 per-frame offloading |
| 29–31 | Robotics case study | 100 ms delay at 2 m/s is 20 cm; decision by measured latency |
| 32–34 | Gaming challenge; opportunities | Either strategy, with justification |
| 35–36 | Caching with offloading | Cached licence-plate model |
| 37–39 | Cache-aware offloading for embodied agents | Year 1 CEG student project; embeddings cached on the robot |
| 40–41 | Foundation model architecture | Lightweight models on robots and edge, large models in the cloud |
| 42–43 | Edge–cloud spectrum; on-device LLMs | "Edge and cloud", not "edge versus cloud" |
| 44–45 | Summary, references | Two papers by the lecturer |

## Figures worth remembering

| Item | Figure |
|---|---|
| Extra stopping distance from a 100 ms delay at 2 m/s | 20 cm |
| Lab trial reading | $T_{edge}$ = 201.074 ms, $T_{cloud}$ = 241.074 ms, so *edge* is selected |
| Model already cached | 500 MB download avoided; seconds become milliseconds |

## Project advice given in the lecture

- Be ready to **justify every design choice**, including why a language model is needed at all.
- A simple retrieval-augmented set-up at the edge may not need a vector database.
- The lecturer offers help with a Python version of the YOLO offloading demo for projects (slide 28).

## Notes

- The dashboard in the slide 39 still is blurry, so its run times and confidences are not repeated here.
- The notebooks, recorded demos and the xSiTe application were not opened during this ingest.
