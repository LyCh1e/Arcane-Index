---
type: concept
title: "Edge Caching"
address: c-000290
domain: embedded-systems
course: INF2009
source: inf2009-eca-w4-caching-and-offloading
complexity: medium
status: established
created: 2027-01-02
updated: 2027-01-02
tags: [inf2009, edge-computing, caching, popularity, proactive-caching, collaborative-caching]
---

# Edge Caching

**Edge caching** is the strategic, temporary storage of frequently or recently used data on edge nodes. A request goes to the distant cloud only when the item is not available nearby.

Source: [[inf2009-eca-w4-caching-and-offloading]].

---

## Why it matters

The lecture calls waiting for data the **biggest bottleneck** in edge analytics. Caching offers:

- **Instant access** to recent data;
- **less congestion**, because only summaries go to the cloud;
- **offline resilience**, because analytics continue without a connection.

Anything can be cached: video, sensor readings, map tiles and **machine learning models**.

**Example:** an edge server at the base of a wind turbine keeps the last 30 minutes of vibration, temperature and speed readings. A maintenance model on the same server queries them at once.

### Mean delay

$$T = h\,T_{hit} + (1 - h)\,T_{miss}$$

Here $h$ is the hit ratio. With $h = 0.8$, $T_{hit} = 10$ ms and $T_{miss} = 110$ ms, the mean is $8 + 22 = 30$ ms. This formula is standard but does not appear in the slides, which compare average latency by simulation.

---

## Three strategies

| | Popularity-based | Proactive (predictive) | Collaborative |
|---|---|---|---|
| Idea | Keep the greatest hits | Fetch before it is requested | Share between neighbours |
| Needs | Request counts | A forecasting model | Links between edge servers |
| Best when | Hotspots are predictable | Access follows a sequence | Many servers stand close together |
| Lecture example | Famous museum exhibits | Map tiles for the road ahead | Stadium replay held by another server |
| Weakness | Slow to notice new items | Wrong guesses waste space and traffic | Coordination between servers |

The last row is analysis rather than lecture content.

### Popularity-based and proactive loops

```mermaid
flowchart TD
    A[Collect access data] --> B{Strategy}
    B -->|Popularity| C[Sort items by popularity]
    B -->|Proactive| D[Preprocess, then forecast future requests]
    C --> E[Evict cached items]
    D --> E
    E --> F[Fill cache]
    F --> G[Discard access data]
    G --> A
```

The two loops differ only in the middle. Popularity *counts the past*; proactive caching *predicts the future*. Discarding the data after each round keeps the ranking recent.

### Collaborative caching on a miss

1. Look in the local cache.
2. Ask **neighbouring edge servers** over the local network.
3. Only then go to the cloud.

---

## Choosing: the stadium

- Thousands of fans want the **same** goal replay. The popular item is already known, so use **popularity-based** caching.
- The app pre-loads first-half highlights onto phones **before** fans ask. Popularity is not yet known, so this is **predictive**.

Working: [[inf2009-lecture-case-studies-worked]].

## Caching with offloading

A traffic camera sends a frame to an edge server for licence-plate recognition.

| | Steps | Time |
|---|---|---|
| Model not cached | Receive the frame, download a 500 MB model, analyse | Seconds |
| Model cached | Receive the frame, analyse | Milliseconds |

**Cache-aware offloading** therefore sends a task to a server that already holds what the task needs. See [[computation-offloading]].

## Common mistakes

- Calling any pre-loading "popularity-based". If nobody has requested the item yet, it is predictive.
- Forgetting freshness. A cached sensor reading loses value as it ages.
- Assuming that only content is cached. Models and embeddings count too.

---

## Connections

- [[computation-offloading]] — the second pillar of edge analytics
- [[edge-computing-fundamentals]] — the architecture that caching supports
- [[stale-while-revalidate-client-cache]] — handling freshness in a web client
- [[memory-and-virtual-memory]] — replacement policies such as LRU
- [[collaborative-inference]] — sharing predictions instead of data
