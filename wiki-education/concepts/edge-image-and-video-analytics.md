---
type: concept
title: "Edge Image and Video Analytics"
address: c-000286
domain: embedded-systems
course: INF2009
source: inf2009-eca-w2-multimedia-inference
complexity: high
status: established
created: 2027-01-02
updated: 2027-01-02
tags: [inf2009, edge-computing, computer-vision, landmarks, optical-flow, yolo, object-detection]
---

# Edge Image and Video Analytics

This page covers the image and video pipeline for a constrained device: control the input size, clean the image cheaply, then run a lightweight model. The underlying theory is in [[digital-image-processing]] and the library calls are in [[opencv-image-processing]].

Source: [[inf2009-eca-w2-multimedia-inference]].

---

## 1. The first design choice: resolution

| Type | Question | Measured by |
|---|---|---|
| Spatial resolution | How many? | Pixels per area |
| Intensity resolution | How fine? | Bits per pixel |

Higher resolution gives the model more information but increases the data to move and process.

## 2. Cheap preprocessing

| Step | What it does | Value at the edge |
|---|---|---|
| Histogram | Counts pixels at each intensity | Rejects an unusable image *before* running inference |
| Histogram equalisation | Uses the cumulative histogram as the transfer function | Improves accuracy in poor lighting |
| Gaussian filter | Smooths with a weighted average of neighbours | Reduces noise; dividing by a heavily blurred copy removes uneven lighting |
| Median filter | Takes the middle value of the neighbourhood | Removes salt-and-pepper noise and keeps edges |

For equalisation: find the normalised histogram, accumulate it, then map each intensity through the result.

---

## 3. What to extract

### Learned features

A CNN learns its own features in a hierarchy: pixels → edges and colours → textures and shapes → parts → object. No hand-made extractor is needed. See [[convolutional-neural-networks]].

### Landmarks

A landmark model outputs the $(x, y)$ positions of key points. A hand needs **21 points**, far less data than the image itself.

- **Uses:** gesture control, emotion analysis, augmented-reality filters.
- **Tracking trick:** the palm detector runs on the *first* frame only. Each later frame takes its bounding box from the previous frame's landmarks.

```mermaid
flowchart LR
    F1[Frame 1] --> P[Palm detector]
    P -->|box| L1[Hand landmarks]
    L1 --> G1[Gesture]
    L1 -->|box for frame 2| L2[Hand landmarks]
    F2[Frame 2] --> L2
    L2 --> G2[Gesture]
```

### Motion: Lucas–Kanade optical flow

**Optical flow** is the apparent motion of objects between two consecutive frames, caused by the object or the camera. The method assumes that a point keeps its brightness:

$$I(x, y, t) = I(x + \Delta x,\ y + \Delta y,\ t + \Delta t)$$

Every pixel $q_i$ in a small window gives one equation, $I_x v_x + I_y v_y = -I_t$. Stacking them gives $Av = b$, which has more equations than unknowns, so it is solved by least squares:

$$\mathbf{v} = (A^T A)^{-1} A^T b$$

$A$ holds the spatial gradients and $b$ the negative time gradients. If $A^T A$ cannot be inverted, as on a blank wall, the motion cannot be found.

**Uses:** traffic monitoring; hand and face tracking.

---

## 4. Lightweight detection: YOLO

"You Only Look Once" is a **single-stage** detector: it predicts boxes and classes in one pass over the image. The family also covers oriented boxes, instance segmentation and pose estimation.

| Stage | Role in YOLO11 |
|---|---|
| Backbone | Extracts features while shrinking 640×640 to 80×80, 40×40 and 20×20 |
| Neck | Combines the three scales by upsampling and concatenation |
| Head | Detects at each scale: 80×80 for small objects, 20×20 for large ones |

**Speed against accuracy** (approximate values read from the lecture's chart, T4 GPU with TensorRT FP16):

| Model | Latency (ms per image) | mAP 50–95 |
|---|---|---|
| YOLO11n | 1.5 | 39.5 |
| YOLO11s | 2.6 | 47.0 |
| YOLO11m | 5.3 | 51.4 |
| YOLO11l | 6.8 | 53.2 |
| YOLO11x | 12.5 | 54.7 |

Going from *n* to *s* gains about 7.5 points for about 1 ms. Going from *l* to *x* gains about 1.5 points for nearly 6 ms. Returns diminish.

> [!warning] These are data-centre GPU timings
> Measure on the target board before choosing a model. See [[edge-performance-monitoring]].

---

## 5. Blueprints

| System | Pipeline | Design reason |
|---|---|---|
| Robotic gesture control | Video → hand landmarks → simple classifier → command | The classifier sees coordinates, not pixels |
| Lane keeping | Filter and contrast → small model finds lane pixels → fit a curve → steer | The safety loop stays on the vehicle |

---

## Connections

- [[audio-feature-extraction]] — the audio counterpart
- [[digital-image-processing]] — histograms, equalisation and filtering in depth
- [[opencv-image-processing]] — optical flow, background subtraction and DNN inference in code
- [[ml-evaluation-metrics]] — what mAP measures
- [[model-quantisation]] and [[model-pruning-and-distillation]] — make the detector smaller
- [[computation-offloading]] — send frames elsewhere when the device is too slow
