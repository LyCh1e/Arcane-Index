---
type: source
title: "INF2009 ECA — W3: Deep Learning at the Edge"
address: c-000281
domain: embedded-systems
source-type: lecture-slides
course: INF2009
status: ingested
created: 2027-01-02
updated: 2027-01-02
tags: [inf2009, lecture, edge-computing, pruning, quantisation, knowledge-distillation, collaborative-inference]
---

# Source: INF2009 Week 3 — Deep Learning at the Edge

**File:** `raw/INF2009 Edge Computing and Analytics - Week 3 - Deep Learning at the Edge.md`
**Presenter:** Asst Prof. Tan Zheng Hui Ernest, Singapore Institute of Technology
**Type:** 31-slide lecture deck (Rev 2.1, AY26/27 Trimester 2)
**Concept pages:** [[model-pruning-and-distillation]], [[model-quantisation]], [[collaborative-inference]]

> [!key-insight] Make one model smaller, or share the work among several
> Pruning, quantisation and distillation shrink a single model. Collaborative inference combines several simple models on different devices.

---

## Summary

- Edge devices limit **model size**, **inference speed** and **energy**.
- **Pruning** removes unimportant weights in a cycle: evaluate, remove, fine-tune, repeat.
- **Quantisation** stores and computes with fewer bits, typically FP32 to INT8, using a scale and a zero-point.
- **PTQ** converts a trained model after calibration. **QAT** simulates quantisation during training.
- **Knowledge distillation** trains a small student on the true labels and on a large teacher's soft labels.
- **Collaborative inference** runs different models on different devices and aggregates the predictions.

## Slide guide

| Slide | Topic | Key content |
|---|---|---|
| 1–5 | Title, agenda, neuron, challenge, solution | $Y = WX$; size, speed and energy limits |
| 6–8 | Pruning | Cycle, objective, accuracy against compression |
| 9–10 | Quantisation and why | FP32 to INT8; energy table |
| 11 | Mapping values | Scale, zero-point, clamp; rounding and clipping errors |
| 12 | Symmetric and asymmetric | Extra terms in the asymmetric product |
| 13 | PTQ and QAT | Observers and calibration; quantisers in the forward pass |
| 14–18 | Smart camera case study | Prune first, then fine-tune |
| 19 | Demo | Pruning and quantisation notebook |
| 20 | Knowledge distillation | Teacher, student, soft labels |
| 21–24 | Collaborative inference | Voting, averaging, weighted averaging; benefits and challenges |
| 25–28 | Applications | Manufacturing, vehicles, wearables, surveillance |
| 29–31 | Summary, demo | Three textbooks |

## Figures worth remembering

| Item | Figure |
|---|---|
| Energy of an addition, INT8 against FP32 | 0.03 pJ against 0.9 pJ (30 times less) |
| Energy of a multiplication, INT8 against FP32 | 0.2 pJ against 3.7 pJ (18.5 times less) |
| Iterative prune and retrain with L2, read off the chart | About no loss up to roughly 89–90% pruned |
| Case study | 500 MB at 98% → 50 MB at 92% → fine-tune |

## Notes

- **Slide error:** slide 9 prints the INT8 value 4 as `00001000`, which is 8. The value 4 is `00000100`.
- Slide 3 prints the neuron sum over $j$ with the input written $x_i$; it should be $x_j$.
- Slide 11's number line is illustrative. With $q_{min} = -0.30$, $q_{max} = 0.30$ and 8 bits, −0.24 is recovered almost exactly, so its rounding error needs a much coarser step. The calculation is in [[model-quantisation]].
- Cited papers: Han et al. (2015), Tang and Han (2015), Horowitz (2014), Nagel et al. (2021), Gou et al. (2021), Qu et al. (2025). They were not read for this ingest.
