---
type: concept
title: "Computation Offloading"
address: c-000291
domain: embedded-systems
course: INF2009
source: inf2009-eca-w4-caching-and-offloading
complexity: high
status: established
created: 2027-01-02
updated: 2027-01-02
tags: [inf2009, edge-computing, offloading, latency, energy, robotics, mobile-edge-computing]
---

# Computation Offloading

**Computation offloading** moves a demanding task from a constrained device to a more powerful edge or cloud server, and returns the result.

Source: [[inf2009-eca-w4-caching-and-offloading]].

---

## Where to compute

| Location | For | Against |
|---|---|---|
| Local device | No network latency | Limited compute and battery |
| Edge server | Moderate compute, low latency | Still needs a network round trip |
| Cloud server | Very large compute | High network latency |

## Four decision factors

| Factor | Question | Tends towards |
|---|---|---|
| Task complexity | How much computation? | Complex: offload to the edge |
| Latency requirement | How soon is the result needed? | Real-time: local or edge |
| Network conditions | What are the delay and bandwidth now? | Poor network: stay local |
| Energy | Does offloading save more than transmitting costs? | Yes: offload |

The network changes constantly, so the decision is **dynamic** and not fixed at design time.

### As an inequality

$$\underbrace{\frac{D}{B} + T_{rtt} + \frac{C}{f_{server}}}_{\text{offload}} < \underbrace{\frac{C}{f_{local}}}_{\text{local}}$$

$D$ is the data size in bits, $B$ the bandwidth, $C$ the CPU cycles and $f$ the processor speed. The slides give the factors in words; this is the usual way to write them.

---

## Binary or partial

| | Binary | Partial |
|---|---|---|
| What moves | The entire task, or nothing | Some components |
| Suits | Indivisible tasks, such as authentication or one calculation | Applications with separable parts |
| Example | Send a whole video frame for detection | Game interface on the phone; physics and enemy AI at the edge |
| Extra step | — | **Split the task** first |

```mermaid
flowchart TD
    A[New task arrives] --> S[Split task: partial only]
    S --> B[Choose destination from performance metrics]
    B --> C[Send to destination]
    C --> D[Await result, if needed]
    D --> A
```

---

## Case: autonomous mobile robots

- At 2 m/s, a 100 ms delay adds $2 \times 0.1 = 0.2$ m, or **20 cm**, to the stopping distance.
- The lab system measures end-to-end latency to **every** candidate server and picks the lowest.
- In the recorded trial $T_{edge} = 201.074$ ms and $T_{cloud} = 241.074$ ms, so the frame went to the edge.

> [!warning] The lowest latency is not always low enough
> At the lecture's 2 m/s, 201 ms corresponds to about 40 cm of travel. This combines figures from two separate slides, so treat it as an illustration. "Edge beats cloud" and "the deadline is met" are different tests.

### Semantic, cache-aware offloading

A Year 1 student project kept **embeddings** and earlier responses on the robot. The robot sends compact semantic information instead of raw images, which greatly reduced its reaction time according to the lecture.

---

## Where foundation models fit

| Location | Model | Work |
|---|---|---|
| Robot | Lightweight model, such as YOLO | Time-critical perception |
| Edge server | Small language or vision model, with a cache | Delay-sensitive reasoning |
| Cloud | Large language model | Complex work that is not urgent |

The lecturer's warning for projects: do not add a language model because it is fashionable, and be ready to justify every choice.

## Opportunities

- Powerful applications on light, efficient devices.
- Specialised hardware, such as GPUs, shared at the edge.
- Upgrading one server instead of millions of deployed devices.

## Common mistakes

- Comparing only compute time and ignoring transmission.
- Mixing bytes and bits in $D/B$.
- Choosing partial offloading for a task that cannot be divided.

---

## Connections

- [[edge-caching]] — have the model ready before the task arrives
- [[edge-performance-monitoring]] — supplies the latency measurements
- [[edge-computing-fundamentals]] — the device–edge–cloud spectrum
- [[model-quantisation]] — the alternative: make the task small enough to stay local
- [[retrieval-augmented-generation]] — can run in simple form at the edge
- [[performance-metrics]] — response time and percentiles
