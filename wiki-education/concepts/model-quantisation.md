---
type: concept
title: "Model Quantisation"
address: c-000288
domain: embedded-systems
course: INF2009
source: inf2009-eca-w3-deep-learning-at-the-edge
complexity: high
status: established
created: 2027-01-02
updated: 2027-01-02
tags: [inf2009, edge-computing, quantisation, int8, ptq, qat, model-compression]
---

# Model Quantisation

**Quantisation** reduces the numerical precision of a model's weights and calculations, typically from 32-bit floating point (FP32) to 8-bit integers (INT8). The model becomes smaller, faster and cheaper to run.

Source: [[inf2009-eca-w3-deep-learning-at-the-edge]], which cites Horowitz (2014) and Nagel et al. (2021).

---

## 1. Why it pays

| Operation | INT8 | FP16 | FP32 | FP32 ÷ INT8 |
|---|---|---|---|---|
| Addition (pJ) | 0.03 | 0.4 | 0.9 | 30 |
| Multiplication (pJ) | 0.2 | 1.1 | 3.7 | 18.5 |

Storage also falls by a factor of 4, because 32 bits become 8.

---

## 2. The mapping

For a real range $[q_{min}, q_{max}]$ and $b$ bits:

$$s = \frac{q_{max} - q_{min}}{2^b - 1} \qquad z = \operatorname{round}\left(\frac{-q_{min}}{s}\right)$$

$$x_{int} = \operatorname{clamp}\left(\operatorname{round}\left(\frac{x_{FP}}{s}\right) + z,\ 0,\ 2^b - 1\right)$$

$$x'_{FP} = s\,(x_{int} - z)$$

- **Scale** $s$ is the size of one integer step.
- **Zero-point** $z$ is the integer that stands for the real value 0. The slide omits the rounding, but $z$ must be an integer.

> [!example] Worked example
> Map −1…3 to 8 bits. $s = 4/255 = 0.01569$ and $z = \operatorname{round}(63.75) = 64$.
> For 0.5: $\operatorname{round}(31.875) + 64 = 96$. Converting back gives $0.01569 \times (96 - 64) = 0.502$, an error of 0.002.

### Two kinds of error

| Error | Cause | Remedy |
|---|---|---|
| Rounding | The value falls between two integer steps | Smaller step: more bits or a narrower range |
| Clipping | The value lies outside $[q_{min}, q_{max}]$ | Wider range |

The remedies conflict: a wider range removes clipping but makes each step coarser. Calibration looks for the balance.

> [!example] The range from the lecture, calculated
> With $q_{min} = -0.30$, $q_{max} = 0.30$ and 8 bits, $s = 0.00235$ and $z = 128$.
> - 0.35 → 149 + 128 = 277, clamped to 255 → 0.299. This is **clipping** error.
> - −0.24 → −102 + 128 = 26 → −0.24. At 8 bits it is recovered.
>
> The slide shows −0.24 returning as −0.22. That illustrates **rounding** error, but it needs a far coarser step than 8 bits gives.

---

## 3. Symmetric or asymmetric

| | Symmetric | Asymmetric |
|---|---|---|
| Zero-point | 0 | Any integer |
| Typical range | −127 to 127 | 0 to 255 |
| Often used for | Weights | Values that are not centred on 0 |
| Cost | Lower | Higher: extra terms |

For $Y = WX$ the two forms expand as follows.

$$Y'_{sym} = (S_W S_X)\,W_{int} X_{int}$$

$$Y'_{asym} = S_W S_X \left( W_{int}X_{int} - Z_W X_{int} - Z_X W_{int} + Z_W Z_X \right)$$

The term in $Z_W X_{int}$ depends on the input, so it must be computed for every inference. Choosing symmetric weights ($Z_W = 0$) removes it.

---

## 4. PTQ or QAT

| | Post-training quantisation (PTQ) | Quantisation-aware training (QAT) |
|---|---|---|
| When | After training | During training |
| Steps | Attach observers → calibrate with data → convert | Attach quantisers → quantise in the forward pass → back-propagate → repeat |
| Effort | Low | High: needs training data and time |
| Accuracy | Some loss | The model adapts to the lost precision |

**Practical order:** try PTQ first, and move to QAT only if the accuracy loss is too large.

---

## Common mistakes

- Confusing *sample* quantisation (audio, images) with *model* quantisation.
- Forgetting to subtract the zero-point before multiplying by the scale.
- Calibrating with data that does not resemble real input.
- Assuming that INT8 is always faster. The hardware and runtime must support it.

---

## Connections

- [[model-pruning-and-distillation]] — usually applied before quantisation
- [[embedded-sensor-fusion-and-edge]] — TinyML, where integer arithmetic is preferred
- [[edge-performance-monitoring]] — confirm the gain on the device
- [[kv-cache-compression]] — the same idea applied to language models
- [[neural-networks-linear-models]] — the weight matrices being quantised
