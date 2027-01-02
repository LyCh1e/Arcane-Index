---
type: concept
title: "Edge Performance Monitoring"
address: c-000292
domain: embedded-systems
course: INF2009
source: inf2009-eca-w5-performance-monitoring
complexity: medium
status: established
created: 2027-01-02
updated: 2027-01-02
tags: [inf2009, edge-computing, latency, jitter, profiling, energy, ping3, scapy, codecarbon, pyrapl]
---

# Edge Performance Monitoring

An edge application must meet its deadline on a device with limited power. Three quantities need monitoring: **communications latency**, **computing latency** and **energy consumption**.

Source: [[inf2009-eca-w5-performance-monitoring]]. General Python profiling, including memory, is in [[python-profiling]].

---

## Tool chooser

| Question | Tool | Level |
|---|---|---|
| Is the edge node reachable, and how far away is it? | `ping3` | Quick |
| What is the UDP or TCP latency, or the one-way delay? | Scapy | Precise |
| Does this function meet its deadline? | `time.perf_counter()` | Quick |
| Which of two small snippets is faster? | `timeit` | Repeated |
| Which **function** is slowest? | `cProfile` | Function |
| Which **line** is slowest? | `line_profiler` | Line |
| Roughly how much energy and CO₂? | CodeCarbon | Estimate |
| Exactly how much CPU energy? | pyRAPL | Hardware |

---

## 1. Communications latency

| Component | Meaning |
|---|---|
| Transmission delay | Pushing all the bits onto the link |
| Queuing delay | Waiting in router queues |
| Processing delay | Reading the packet header |
| Propagation delay | Travelling along the link (not on the slide, but part of the standard list) |

Also watch **reliability** (are packets dropped?) and **jitter** (is the delay consistent?).

- **`ping3`** sends an ICMP echo request and times the reply, giving the round-trip time (RTT).
- **Scapy** builds ICMP, TCP or UDP packets, so the test can imitate real traffic. For a vehicle's safety alert, send UDP packets of the same kind to the roadside unit.

> [!warning] One-way delay needs synchronised clocks
> The send and receive timestamps come from different machines, so any clock difference appears as latency. Halving the RTT is only an estimate, because the two directions may differ. This caution is not in the slides.

---

## 2. Computing latency

It depends on **algorithm complexity**, **hardware** and **software optimisation**.

**Frame budget:** at 30 frames per second, each frame has $1000/30 \approx 33$ ms.

### Measure, then narrow down

```mermaid
flowchart LR
    A["perf_counter: is it slow?"] --> B["cProfile: which function?"]
    B --> C["line_profiler: which line?"]
    C --> D[Fix]
    D --> A
```

The three-step workflow on slide 20 is **profile** (`cProfile` on the whole application), **identify** (the top one to three functions) and **analyse** (`line_profiler`). The case study puts a `perf_counter()` baseline in front of it.

```python
import time

start = time.perf_counter()
analyse_frame(frame)
elapsed_ms = (time.perf_counter() - start) * 1000
print(f"{elapsed_ms:.2f} ms, within budget: {elapsed_ms < 33.3}")
```

### Reading the output

- **`tottime`** excludes called functions: it finds functions that are slow *themselves*.
- **`cumtime`** includes them: it finds functions that *call* slow ones.
- **`line_profiler`** reports hits, time, time per hit and % time for each line. In the lecture's example, `flag = is_prime(n)` takes 98.5% of 1.57 s.
- `line_profiler` has high overhead, so use it only on hot spots that `cProfile` has already found.
- **`timeit.timeit()`** returns the *total* for all runs; divide by `number` for the mean.

---

## 3. Energy

| | CodeCarbon | pyRAPL |
|---|---|---|
| Gives | Energy and CO₂ estimate | Hardware-level energy readings |
| Requires | No special hardware | Linux and a supported Intel or AMD CPU |
| Virtual machines | Usable | **Does not work** |
| Use for | Comparing how "green" two algorithms are | Fine engineering and research |

> [!note] On a Raspberry Pi
> The Pi has an ARM processor, and RAPL is a feature of Intel and AMD CPUs, so pyRAPL is not an option there. Use an estimate or an external power meter.

Energy per inference is average power multiplied by latency. A faster chip that draws more power can therefore still use less energy.

---

## 4. The performance triangle

**Low latency**, **low energy** and **high accuracy** compete.

| Model | Latency | Energy | Accuracy |
|---|---|---|---|
| Large and accurate | Higher | More | High |
| Simple | Lower | Less | Lower |

Monitoring does not remove the trade-off. It shows where you stand so that the choice is informed. [[embedded-testing-and-optimisation]] describes a similar triangle for firmware.

## Common mistakes

- Optimising before profiling.
- Starting with `line_profiler` on the whole program.
- Testing with `ping3` when the application uses UDP.
- Running pyRAPL in a virtual machine.
- Reporting one run. Repeat it, and report percentiles; see [[performance-metrics]].

---

## Connections

- [[python-profiling]] — the full profiling toolkit
- [[performance-engineering]] — measure, model, optimise, deploy
- [[computation-offloading]] — uses measured latency to choose a server
- [[model-quantisation]] — a common fix for slow inference
- [[wireshark-packet-analysis]] — inspecting captured traffic
- [[energy-efficiency-programming-languages]] — energy measured across languages
