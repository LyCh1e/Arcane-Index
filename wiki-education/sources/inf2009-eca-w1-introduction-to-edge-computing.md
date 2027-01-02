---
type: source
title: "INF2009 ECA — W1: Introduction to Edge Computing"
address: c-000279
domain: embedded-systems
source-type: lecture-slides
course: INF2009
status: ingested
created: 2027-01-02
updated: 2027-01-02
tags: [inf2009, lecture, edge-computing, iot, latency, hybrid-cloud]
---

# Source: INF2009 Week 1 — Introduction to Edge Computing

**File:** `raw/INF2009 Edge Computing and Analytics - Week 1 - Introduction to Edge Computing.md`
**Presenter:** Asst Prof. Tan Zheng Hui Ernest, Singapore Institute of Technology
**Type:** 33-slide lecture deck (Rev 2, AY26/27 Trimester 2)
**Concept pages:** [[edge-computing-fundamentals]] · related: [[embedded-sensor-fusion-and-edge]]

> [!key-insight] The edge extends the cloud; it does not replace it
> The edge takes the work that must happen *fast*. The cloud keeps the work that is *heavy* but not urgent. The lecture calls the combination the hybrid, or optimal, model.

---

## Summary

- The growth of the Internet of Things (up to 29 billion devices expected by 2030) creates data with high **volume, velocity and variety**.
- A distant cloud is **slow** (speed of light), **expensive** (pay per use) and **unreliable** (it needs a connection).
- Edge computing is a distributed paradigm that places computation and storage close to the data source.
- Four benefits: low latency, bandwidth conservation, proximity (location awareness) and reliability.
- Three layers: **device**, **edge** and **cloud**. The edge runs lightweight AI models; the cloud trains powerful ones.
- Computing has swung between centralised and decentralised models before, so the edge is an evolution rather than a new idea.

## Slide guide

| Slide | Topic | Key content |
|---|---|---|
| 1–2 | Title, agenda, outcomes | Define, describe, differentiate, identify |
| 3–4 | Why now; limits of the cloud | 29 billion devices; slow, expensive, unreliable |
| 5–6 | Definition; the next logical step | Extension of the cloud; centralised to decentralised swing |
| 7–9 | Latency, bandwidth, proximity and reliability | 200 ms braking example; 4K camera sends an alert and a 10-second clip |
| 10–12 | Three-layer architecture | Device, edge (on-premises, network, data centre) and cloud |
| 13 | Hybrid model | Real-time work at the edge, intensive work in the cloud |
| 14–18 | Smart retail case study | Two questions; see [[inf2009-lecture-case-studies-worked]] |
| 19–25 | Deployments | Manufacturing, vehicles, cities, retail, healthcare |
| 26 | Edge Computing Explorer | Web application on xSiTe |
| 27–28 | Opportunities | Orchestration at scale, interoperability, resource optimisation |
| 29–30 | What is next | Edge AI ("edge intelligence"); 5G and inter-cloud collaboration |
| 31–33 | Summary, references | Three textbooks |

## Figures worth remembering

| Item | Figure |
|---|---|
| IoT devices expected by 2030 | Up to 29 billion |
| Cloud round trip in the braking example | 200 ms |
| What an edge camera uploads | A small alert and a 10-second clip |

## Notes

- This lecture uses **three** layers. [[embedded-sensor-fusion-and-edge]] (from INF2004) adds a **fog** layer of gateways between edge and cloud. In INF2009, gateways belong to the edge layer, so use three layers in INF2009 answers.
- The xSiTe demo needs a login and was not opened during this ingest.
