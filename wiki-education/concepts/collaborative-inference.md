---
type: concept
title: "Collaborative Inference"
address: c-000289
domain: embedded-systems
course: INF2009
source: inf2009-eca-w3-deep-learning-at-the-edge
complexity: medium
status: established
created: 2027-01-02
updated: 2027-01-02
tags: [inf2009, edge-computing, ensemble, aggregation, distributed-inference]
---

# Collaborative Inference

**Collaborative inference** runs several smaller models on several edge devices. Each makes its own prediction, and an **aggregator** combines them into one decision.

Source: [[inf2009-eca-w3-deep-learning-at-the-edge]].

```mermaid
flowchart LR
    I[Input] --> A[Device 1: Model A]
    I --> B[Device 2: Model B]
    I --> C[Device 3: Model C]
    A --> G[Aggregator]
    B --> G
    C --> G
    G --> D[Final decision]
```

---

## Aggregation strategies

| Strategy | Rule | Strength | Weakness |
|---|---|---|---|
| Majority voting | One vote each; most votes wins | Simple; only a label is sent | Ignores confidence; ties are possible |
| Averaging | Mean of the output probabilities | Smooths out individual errors | A weak model counts as much as a strong one |
| Weighted averaging | More weight to models with higher pre-trained accuracy | Trusts the better models | Needs known accuracies |

> [!example] Worked example
> Three models output [0.8, 0.2], [0.5, 0.5] and [0.95, 0.05] for classes A and B.
> - **Average:** $(0.8 + 0.5 + 0.95)/3 = 0.75$, so the result is [0.75, 0.25] and the class is A.
> - **Weighted** with illustrative weights 0.5, 0.2 and 0.3: $0.40 + 0.10 + 0.285 = 0.785$, so the result is [0.785, 0.215].
>
> The slide gives [0.75, 0.25] for both forms of averaging. That is the equal-weight result.

## Benefits and challenges

| Benefits | Challenges |
|---|---|
| Higher accuracy than a single model, in many cases | **Communication overhead:** sending outputs adds latency |
| Robustness: other models compensate for a bad prediction | **Synchronisation:** the aggregator must coordinate all devices |

The aggregator normally waits for its inputs, so the **slowest device or link sets the response time**. A deadline, after which late answers are ignored, limits this.

## Do not confuse it with

| Term | What is shared |
|---|---|
| Collaborative inference | Predictions from different complete models |
| Split computing | One model divided between device and server |
| Federated learning | Training updates, not predictions |
| [[edge-caching\|Collaborative caching]] | Stored data |
| [[computation-offloading]] | The task itself |

---

## Connections

- [[decision-trees-and-ensembles]] — the same principle inside one machine
- [[embedded-sensor-fusion-and-edge]] — this is *decision-level* fusion
- [[model-pruning-and-distillation]] — ways to obtain the small models
- [[edge-performance-monitoring]] — measure the added communication delay
