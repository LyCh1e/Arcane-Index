---
type: concept
title: "Model Pruning and Knowledge Distillation"
address: c-000287
domain: embedded-systems
course: INF2009
source: inf2009-eca-w3-deep-learning-at-the-edge
complexity: medium
status: established
created: 2027-01-02
updated: 2027-01-02
tags: [inf2009, edge-computing, pruning, knowledge-distillation, fine-tuning, model-compression]
---

# Model Pruning and Knowledge Distillation

Both techniques produce a smaller network. **Pruning** cuts parts out of an existing model. **Distillation** trains a new small model to imitate a large one.

Source: [[inf2009-eca-w3-deep-learning-at-the-edge]].

---

## 1. Pruning

Many large networks are **over-parameterised**: they have more weights than the task requires. Pruning removes the redundant ones.

### It is a cycle

```mermaid
flowchart LR
    A[Evaluate importance] --> B[Remove the least important]
    B --> C[Fine-tune]
    C --> D{Continue?}
    D -->|Yes| A
    D -->|No| E[End]
```

### The objective

Find reduced parameters $W'$ whose cost stays close to the original, within a budget $B$:

$$\min_{W'} \left| C(D \mid W') - C(D \mid W) \right| \quad \text{subject to} \quad \lVert W' \rVert_{l} \le B, \quad l \in \{0, 1, 2\}$$

In plain words: lose as little performance as possible while keeping the weights within the limit. The $l_0$ norm counts the non-zero weights.

### Accuracy against compression

Approximate readings from the lecture's chart (Han et al., 2015):

| Method | About 80% pruned | About 90% pruned |
|---|---|---|
| L2, no retraining | −4.1% | Not shown |
| L1, no retraining | −1.3% | Beyond −4.5% |
| L1, with retraining | −0.4% | −1.8% |
| L2, with retraining | About 0% | −1.6% |
| L2, iterative prune and retrain | About 0% | About 0% |

Two lessons follow:

- **Retraining matters more than the norm.** L1 is the better choice without retraining, while L2 is better with it.
- **Small steps win.** Pruning a little and retraining, repeatedly, beats one large cut. Beyond about 95% even the best method loses accuracy quickly.

The same effect is visible in image captions. A model pruned by 90% still wrote a sensible sentence; at 95% the sentence became garbled.

### Weights or neurons?

The lecture defines pruning as removing **weights** but its flowchart removes **neurons**. The difference has practical consequences.

| | Unstructured (weights) | Structured (neurons, channels) |
|---|---|---|
| Result | Sparse matrix of the same shape | Smaller dense matrix |
| Size | Smaller once compressed | Smaller |
| Speed on ordinary hardware | Often unchanged | Faster |

> [!note] This table is general knowledge added for context; it is not from the slides.

---

## 2. Knowledge distillation

A large **teacher** trains a small **student** with two signals:

1. the **correct label**, for example "cat";
2. the teacher's **soft labels**, its full probability distribution.

Soft labels carry extra information. A distribution such as *cat 0.90, lynx 0.08, lorry 0.02* shows that a lynx resembles a cat far more than a lorry does. The label "cat" alone does not.

**Example use:** a wearable health monitor runs a distilled student on the device, which gives instant alerts and keeps the biometric data private.

---

## 3. Choosing and combining

| | Pruning | Quantisation | Distillation |
|---|---|---|---|
| Changes | Number of weights | Bits per weight | The whole architecture |
| Needs training | Yes, to fine-tune | PTQ: no. QAT: yes | Yes |
| Typical role | First large size reduction | Energy and speed | When a much smaller design is wanted |

For the 500 MB smart camera model the lecture's order is **prune → fine-tune**, with [[model-quantisation|quantisation]] available afterwards. Working: [[inf2009-lecture-case-studies-worked]].

## Common mistakes

- Pruning without fine-tuning.
- Pruning again while accuracy is still low. Recover first.
- Describing distillation as compressing the teacher. The teacher is unchanged; the student is a separate model.

---

## Connections

- [[model-quantisation]] — fewer bits rather than fewer weights
- [[collaborative-inference]] — several small models in place of one large one
- [[transfer-learning-and-domain-adaptation]] — fine-tuning in general
- [[convolutional-neural-networks]] — the networks usually pruned
- [[edge-computing-fundamentals]] — why size matters
