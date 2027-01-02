---
type: concept
title: "Edge Computing Fundamentals"
address: c-000284
domain: embedded-systems
course: INF2009
source: inf2009-eca-w1-introduction-to-edge-computing
complexity: medium
status: established
created: 2027-01-02
updated: 2027-01-02
tags: [inf2009, edge-computing, iot, latency, bandwidth, hybrid-cloud, edge-ai]
---

# Edge Computing Fundamentals

**Edge computing** is a distributed computing paradigm that brings computation and data storage close to the source of the data. It extends the cloud and does not replace it.

Source: [[inf2009-eca-w1-introduction-to-edge-computing]].

---

## Why not send everything to the cloud?

Billions of connected devices produce data with high **volume**, **velocity** and **variety**. Sending it all to a distant data centre runs into three limits.

| Limit | Cause | Edge response |
|---|---|---|
| Slow | The speed of light over long distances | Process nearby, with a short round trip |
| Expensive | Pay-per-use computation, storage and traffic | Filter first and send only what matters |
| Unreliable | Operation stops when the connection is lost | Keep working locally |

## Four benefits

1. **Low latency.** An autonomous car cannot wait 200 ms for a cloud server to tell it to brake.
2. **Bandwidth conservation.** A camera that analyses its own 4K video uploads only an alert and a 10-second clip.
3. **Proximity.** An edge node in a shop knows that shop, which makes location-aware services possible.
4. **Reliability.** A factory safety monitor continues when the internet fails.

---

## Three-layer architecture

```mermaid
flowchart TB
    C["Cloud layer: powerful AI models, training, long-term storage"]
    E["Edge layer: lightweight AI models, filtering, immediate decisions"]
    D["Device layer: sensors, cameras, robots, phones, vehicles"]
    D -->|raw data| E
    E -->|commands| D
    E -->|summaries| C
    C -->|trained models| E
```

| Layer | Strength | Limitation | Examples |
|---|---|---|---|
| Device | Senses the world and acts on it | Little power and CPU | Camera, wearable, drone |
| Edge | Fast processing near the data | Moderate compute | Home gateway, factory server, 5G base station |
| Cloud | Heavy, large-scale work | Distance and dependence on the network | Data centre |

The edge layer takes three main forms: **on-premises edge** (a server in a factory), **network edge** (a 5G base station) and **data centre edge**.

> [!note] Three layers or four?
> [[embedded-sensor-fusion-and-edge]] (INF2004) places a **fog** layer of gateways between edge and cloud. INF2009 treats gateways as part of the edge layer. Neither is wrong; use the version your module teaches.

## The hybrid model

| Ask | Answer | Typical work |
|---|---|---|
| What must happen fast? | Edge | Real-time inference, immediate action, filtering |
| What needs intensive processing? | Cloud | Training, large-scale storage, complex analytics |

Week 4 restates this as a spectrum: **device** for interaction and capture, **edge** for real-time and context-aware tasks, **cloud** for heavy tasks that are not urgent. The choice is "edge *and* cloud", not "edge *versus* cloud".

---

## Where it is used

| Sector | Use | Why the edge |
|---|---|---|
| Manufacturing | Predictive maintenance from vibration data | Act before the machine fails |
| Manufacturing | Visual quality control with a robotic arm | Decisions in milliseconds; too many images to upload |
| Vehicles | Onboard perception; roadside units warn of hidden hazards | Safety cannot wait for a network |
| Cities | Traffic lights that analyse video locally | A decision at each intersection |
| Retail | Promotions and restocking alerts | The customer is there now |
| Healthcare | Fall detection through a home gateway; AR-assisted surgery | Every second matters |

## Opportunities and direction

- **Orchestration at scale:** automated deployment, monitoring and updates for very large fleets.
- **Interoperability:** open standards so that devices from different vendors work together.
- **Resource optimisation:** ultra-lightweight services and efficient code.
- **Edge AI:** inference on the device itself, described as *edge intelligence*.
- **5G:** low latency and high reliability link edge nodes, and allow clouds to collaborate.
- **On-device language models:** compressed models that run offline and keep data private.

## Common mistakes

- Saying that the edge replaces the cloud.
- Putting model *training* at the edge by default. Inference goes to the edge; training normally stays in the cloud.
- Confusing the **device** layer with the **edge** layer. In the retail case the phone is a device and the in-store server is the edge.

---

## Connections

- [[computation-offloading]] — how to decide where a task runs
- [[edge-caching]] — how to keep the right data nearby
- [[model-quantisation]] and [[model-pruning-and-distillation]] — how models become light enough for the edge
- [[edge-performance-monitoring]] — how to check that the edge is fast enough
- [[wireless-and-iot]] — the networks that join the layers
- [[iot-security]] — the risks of many exposed devices
- [[cloud-native]] — the other half of the hybrid model
