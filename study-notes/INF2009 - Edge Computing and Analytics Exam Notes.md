---
type: study-notes
title: "INF2009 Edge Computing and Analytics — Exam Notes"
module: INF2009
tags: [study-notes, inf2009, edge-computing, analytics, edge-ai, exam-prep]
created: 2027-01-02
updated: 2027-01-02
---

# INF2009 Edge Computing and Analytics
## Exam Study Notes

> [!info] Coverage
> Built from the official lectures for Weeks 1 to 5. Points marked *(added)* are not in the slides.

> [!info] For the tutor agent
> Each `###` heading is one subtopic; read the linked wiki page before writing. No lab has been ingested yet, so leave out the lab section. [[inf2009-lecture-case-studies-worked]] holds lecture questions, not labs; use it for quiz ideas.

## Module Map

```mermaid
flowchart LR
    A[Week 1: Why the edge] --> B[Week 2: Features from audio and video]
    B --> C[Week 3: Smaller models]
    C --> D[Week 4: Caching and offloading]
    D --> E[Week 5: Measuring performance]
    E --> C
```

---

## Week 1 — Introduction to Edge Computing

### Why the Edge: Limits of the Cloud and Four Benefits

**Edge computing** is a distributed paradigm that brings computation and storage closer to the data source. It **extends** the cloud; it does not replace it.

- **Driver:** the Internet of Things, with up to 29 billion devices by 2030, and data with high volume, velocity and variety.
- **Cloud limits:** *slow* (speed of light), *expensive* (pay per use), *unreliable* (needs a connection).

| Benefit | Lecture example |
|---|---|
| Low latency | A car cannot wait 200 ms to be told to brake |
| Bandwidth conservation | A 4K camera sends only an alert and a 10-second clip |
| Proximity | A shop's edge node knows that shop |
| Reliability | A factory safety monitor works without the internet |

→ [[edge-computing-fundamentals]]

### Device, Edge and Cloud: The Three Layers

| Layer | Role | AI | Examples |
|---|---|---|---|
| Device | Senses and acts; limited power and CPU | — | Camera, robot, phone |
| Edge | First processing, immediate decisions | Lightweight models | Home gateway, factory server, 5G base station |
| Cloud | Large-scale storage, training, analytics that can wait | Powerful models | Data centre |

- **Forms of edge:** on-premises, network and data centre.
- **Watch out:** the customer's phone is a *device*; the in-store server is the *edge*.
- INF2004 adds a *fog* layer; INF2009 does not.

→ [[edge-computing-fundamentals]]

### The Hybrid Model and Real-World Uses

- **Edge:** what needs to happen *fast*? **Cloud:** what needs *intensive* processing?
- **Manufacturing:** vibration → anomaly → maintenance alert; visual inspection with a robotic arm.
- **Vehicles:** the onboard computer is the primary edge node; roadside units (RSUs) warn beyond the car's own sensors.
- **Cities, retail, healthcare:** traffic lights, promotions and restocking, fall alerts through a home gateway.
- **Opportunities:** orchestration at scale, interoperability, resource optimisation, edge AI, 5G.

→ [[edge-computing-fundamentals]]

---

## Week 2 — Edge Analytics for Multimedia Inference

### Sampling, Nyquist and Time-Domain Audio Features

- **Strategy for the week:** efficient feature extraction, then a lightweight model.
- **Nyquist:** sample at least twice the highest frequency. Speech uses 16 kHz.
- **Quantisation:** map each sample to a discrete level, for example 16 bits.

| Feature | Measures | Note |
|---|---|---|
| Envelope | Maximum amplitude in a window | Very sensitive to outliers; good for onsets |
| RMS | Energy | Less sensitive to outliers; good for segmentation |
| Zero-crossing rate | Sign changes | Pitch estimation, speech segmentation |

- **Trade-off:** cheap to compute but sensitive to noise.

→ [[audio-feature-extraction]]

### Spectrograms, the Mel Scale and MFCCs

- Time features say **when**; frequency features say **what**.
- **Spectrogram:** FFT on consecutive, overlapping windows.
- **Mel scale:** $mel = 2595\log_{10}(1 + f/700)$, because people hear pitch on a near-logarithmic scale.
- **MFCC, four steps:** FFT → mel scale → logarithm → discrete cosine transform.
- **Spectral centroid:** centre of gravity of the spectrum, or brightness. **Spectral contrast:** low-band against high-band energy; separates music from speech.
- **Siren or horn?** Track the spectral centroid: the siren's moves, the horn's does not.

> [!example] Mel scale *(added)*
> 100 → 200 Hz is 133 mels. 7,000 → 8,000 Hz is 138 mels. Low frequencies are spread out and high ones compressed.

→ [[audio-feature-extraction]]

### Audio Inference: Keyword Spotting and Sound Events

- **Keyword spotting:** MFCCs computed continuously → very small CNN or RNN → probability of each keyword.
- **Sound event detection:** spectrogram or MFCCs → lightweight CNN → baby crying, glass breaking, smoke alarm.
- **Smart speaker:** features and keyword on the device; audio goes to the cloud only *after* the keyword.

→ [[audio-feature-extraction]]

### Image Preprocessing on the Edge

- **Spatial resolution** = how many pixels. **Intensity resolution** = how many bits.
- **Histogram:** a quick check that the image is usable *before* inference.
- **Equalisation:** normalised histogram → cumulative histogram → use it as the transfer function.
- **Gaussian filter** smooths. **Median filter** removes salt-and-pepper noise and keeps edges.

→ [[edge-image-and-video-analytics]], [[digital-image-processing]]

### Landmarks and Optical Flow

- **Landmarks:** a hand is 21 $(x, y)$ points, far less data than an image.
- **Tracking trick:** the palm detector runs on frame 1 only; later frames reuse the previous box.
- **Optical flow:** apparent motion between two consecutive frames.
- **Lucas–Kanade:** assume constant brightness, write one equation per pixel in a window, and solve by least squares:

$$\mathbf{v} = (A^T A)^{-1} A^T b$$

$A$ holds the spatial gradients $I_x, I_y$; $b$ holds $-I_t$.

→ [[edge-image-and-video-analytics]]

### YOLO and Learned Features

- **CNN hierarchy:** pixels → edges → textures and shapes → parts → object.
- **YOLO** looks at the image once (single-stage detector): **backbone** (extract) → **neck** (combine scales) → **head** (detect at 80×80, 40×40, 20×20).
- **Trade-off:** YOLO11n about 39.5 mAP at 1.5 ms; YOLO11x about 54.7 mAP at 12.5 ms.
- **Watch out:** those times are for a T4 GPU, not an edge board.

→ [[edge-image-and-video-analytics]], [[convolutional-neural-networks]]

---

## Week 3 — Deep Learning at the Edge

### Pruning: The Train, Prune and Fine-Tune Cycle

- **Problem:** large models do not fit the memory, speed and energy limits of edge devices.
- **Pruning** removes unimportant connections from an over-parameterised network.
- **Cycle:** evaluate importance → remove the least important → fine-tune → repeat.
- **Objective:** keep $|C(D|W') - C(D|W)|$ small while $\lVert W' \rVert \le B$.
- **Best result:** L2 with *iterative* prune and retrain, with about no loss up to roughly 89–90% pruned.
- **Without retraining,** accuracy collapses much earlier.

> [!example] Smart camera
> 500 MB at 98% is too slow. **Prune** → 50 MB at 92%. Next step: **fine-tune**, not prune again.

→ [[model-pruning-and-distillation]]

### Quantisation: Scale, Zero-Point and Errors

$$s = \frac{q_{max}-q_{min}}{2^b-1} \qquad z = -\frac{q_{min}}{s} \qquad x_{int} = \operatorname{clamp}\left(\operatorname{round}(x/s) + z,\ 0,\ 2^b-1\right) \qquad x' = s(x_{int} - z)$$

- **Rounding error:** the value falls between steps. **Clipping error:** the value lies outside the range.
- **Energy:** INT8 addition 0.03 pJ against FP32 0.9 pJ; multiplication 0.2 against 3.7 pJ.

> [!example] Worked example *(added)*
> Range −0.30 to 0.30, 8 bits: $s = 0.6/255 = 0.00235$ and $z = 127.5 \to 128$. The value 0.35 gives 277, clamped to 255, which returns 0.299: a clipping error.

- **Slide error:** the INT8 value 4 is `00000100`, not `00001000`.

→ [[model-quantisation]]

### Symmetric, Asymmetric, PTQ and QAT

| | Symmetric | Asymmetric |
|---|---|---|
| Example range | −127 to 127 | 0 to 255 |
| Cost | Simple; often used for weights | Flexible, but extra terms to compute |

| | PTQ | QAT |
|---|---|---|
| When | After training | During training |
| How | Observers and calibration data set $s$ and $z$ | Quantisers in the forward pass; the model adapts |

→ [[model-quantisation]]

### Knowledge Distillation

- A large **teacher** trains a small **student**.
- The student learns the **correct labels** and the teacher's **soft labels** (probability distribution).
- **Use:** wearables, with instant alerts and private data.

→ [[model-pruning-and-distillation]]

### Collaborative Inference and Aggregation

- Several simple models on several devices; an **aggregator** combines the predictions.
- **Majority voting** (simple), **averaging** (smooths errors), **weighted averaging** (trusts accurate models).
- **Example:** [0.8, 0.2], [0.5, 0.5], [0.95, 0.05] average to [0.75, 0.25].
- **Benefits:** accuracy and robustness. **Challenges:** communication overhead and synchronisation.

→ [[collaborative-inference]]

---

## Week 4 — Edge Caching and Computation Offloading

### Edge Caching and Its Three Strategies

**Edge caching** stores frequently or recently used data on edge nodes. Waiting for data is the biggest bottleneck in edge analytics.

| Strategy | Idea | Example |
|---|---|---|
| Popularity-based | Keep the greatest hits | Famous museum exhibits |
| Proactive (predictive) | Fetch before the request | Map data for the road ahead |
| Collaborative | Ask neighbouring servers before the cloud | Stadium replay on Server B |

- **Benefits:** instant access, less congestion, offline resilience.
- **Popularity loop:** collect → sort → evict → fill → discard → repeat. **Proactive** adds *preprocess* and *forecast*.
- **Stadium:** the replay everyone wants → popularity. Pre-loading at half-time → predictive.

→ [[edge-caching]]

### Computation Offloading: Where to Compute

- **Local:** no network latency, little power. **Edge:** moderate compute, low latency. **Cloud:** large compute, high latency.
- **Four factors:** task complexity, end-to-end latency requirement, network conditions, energy.
- **Poor network** → stay local. **Real-time** → local or edge. **Complex** → edge server.
- **Robot example:** 100 ms at 2 m/s adds 20 cm to the stopping distance. The system measures latency to every server and picks the lowest.

→ [[computation-offloading]]

### Binary and Partial Offloading

| | Binary | Partial |
|---|---|---|
| Moves | The whole task or nothing | Some components |
| Suits | Indivisible tasks (authentication) | Separable applications (games) |
| Extra step | — | Split the task |

- **Exam habit:** for the multiplayer game, either answer is accepted if you justify it by *task separability* and *phone energy*.

→ [[computation-offloading]]

### Caching and Offloading Together

- **Synergy:** offload to a server that already holds the model. A 500 MB licence-plate model in the cache turns seconds into milliseconds.
- **Foundation models:** lightweight models on robots, small language models with a cache at the edge, large ones in the cloud.
- **Lecturer's advice:** justify every design choice; do not use a language model because it is fashionable.
- **Takeaway:** "edge *and* cloud", not "edge *versus* cloud".

→ [[edge-caching]], [[computation-offloading]]

---

## Week 5 — Performance Monitoring Tools

### Communications Latency: ping3 and Scapy

- **Components on the slide:** transmission, queuing and processing delay. *(Added: propagation delay.)*
- **Reliability** = are packets dropped? **Jitter** = is the delay consistent?

| `ping3` | Scapy |
|---|---|
| Round-trip time with an ICMP echo | Builds ICMP, TCP or UDP packets |
| Quick health check | Protocol latency, one-way delay, diagnosis |

- **Vehicle alert:** use Scapy to send UDP packets like the real ones to the roadside unit.

→ [[edge-performance-monitoring]]

### Computing Latency: The Profiling Workflow

- **Influences:** algorithm, hardware, software. **30 FPS → under 33 ms per frame.**

| Question | Tool |
|---|---|
| Is it slow? | `time.perf_counter()` |
| Which function? | `cProfile` |
| Which line? | `line_profiler` |
| Which small snippet is faster? | `timeit` |

- **Workflow:** profile → identify the top one to three functions → analyse. *Always measure, do not guess.*
- **`tottime`** excludes called functions (slow itself); **`cumtime`** includes them (calls something slow).
- **Watch out:** `timeit` returns the total, so divide by `number`.

→ [[edge-performance-monitoring]], [[python-profiling]]

### Energy Tools and the Performance Triangle

- **CodeCarbon:** high-level energy and CO₂ estimate; works on most hardware.
- **pyRAPL:** precise CPU readings; needs Linux and a supported Intel or AMD CPU, and **does not work in virtual machines**.
- **Triangle:** low latency, low energy and high accuracy compete. Monitoring makes the trade-off an informed one.
- **Future:** AI for performance, TinyML, green computing.

→ [[edge-performance-monitoring]]

---

## Quick Self-Test

1. Why does edge computing not replace the cloud?
2. Name the four steps of MFCC in order.
3. Why does the palm detector run only once?
4. What restores accuracy after pruning?
5. A value lies outside $[q_{min}, q_{max}]$. Which error results?
6. Which caching strategy suits content nobody has requested yet?
7. Name the four offloading factors.
8. `cProfile` names the slow function. Which tool comes next?

> [!success]- Answers
> 1. It handles fast, local work; training, storage and heavy analytics stay in the cloud.
> 2. FFT, mel scale, logarithm, discrete cosine transform.
> 3. Later frames reuse the bounding box from the previous frame.
> 4. Fine-tuning.
> 5. Clipping error.
> 6. Predictive (proactive).
> 7. Task complexity, latency requirement, network conditions, energy.
> 8. `line_profiler`.

More questions with full reasoning: [[inf2009-lecture-case-studies-worked]].
