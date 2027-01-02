# INF2009 Edge Computing and Analytics - Deep Learning at the Edge

- **Week:** 3 (Rev 2.1)
- **Lecturer:** Asst Prof. Tan Zheng Hui Ernest
- **Module:** INF2009 – Edge Computing and Analytics
- **Term:** AY26/27 Trimester 2
- **Institution:** Singapore Institute of Technology (SIT)

*Slide numbers are in brackets. "Figure" blocks describe the pictures and diagrams on the slides. "Note" blocks are not from the slides; they flag points to check.*

---

## Lecture Agenda and Objectives (Slide 2)

**Agenda**
- Introduction: The Challenge of the Edge.
- Core Concepts: Making Models Smaller and Faster.
- Advanced Concepts: Knowledge Distillation & Collaborative Inference.
- Applications: Deep Learning with Edge Devices in the Real World.

**By the end of this lecture, you will be able to:**
- Identify the key challenges in deploying models on edge devices.
- Explain the core principles of Pruning and Quantization.
- Describe advanced concepts like Knowledge Distillation and Collaborative Inference.
- Apply core and advanced concepts in deep learning for edge devices in real-world use cases.

---

## What is a Deep Learning Model? (Slide 3)

**A deep learning model is a universal approximator comprising**
- A network of layers ($f(.)$) with 'neurons'
- Each layer produces **outputs** by adjusting **weights** between these neurons based on **input** data.

**Single neuron:**

$$y_i = f\left( \sum_j w_{ij} x_i \right)$$

**Matrix form** (*ignoring bias*):

$$Y = WX$$

where the Output $y_{ik}$ = Weight Matrix $w_{ij}$ × Input $x_{ik}$.

> **Figure:** A fully connected network: input layer → hidden layer 1 → hidden layer 2 → hidden layer 3 → output layer, alongside coloured blocks showing Output = Weight Matrix × Input.

> **Note:** The neuron formula is transcribed as printed. Since the sum runs over j, the input term would normally be written $x_j$.

---

## The Challenge: Big AI, Small Devices (Slide 4)

**Current Deep Learning Developments**
- Deep learning models can have billions of parameters and are computationally massive.

**Edge devices have strict limitations:**
- **Model Size:** Limited memory (RAM) and storage.
- **Inference Speed:** Lower processing power leads to slow predictions.
- **Energy Efficiency:** Battery life is a critical constraint.

**The fundamental problem**
- How do we run these powerful but resource-hungry models on constrained hardware?

> **Figure:** A large neural network with an arrow towards a Raspberry Pi board, blocked by a prohibition sign labelled "Does Not Fit".

---

## Solution: Model Compression & Optimization (Slide 5)

**The solution**
- Reduce the size and computational cost of a model without a significant drop in its accuracy.

**We will focus on two primary techniques:**
- **Pruning:** Removing unnecessary parts of the model.
- **Quantization:** Using a more efficient numerical format for calculations.

> **Figure:** Large model → Compressed model with "Similar accuracy", achieved via Pruning (remove unnecessary parts) and Quantization (efficient numerical format).

---

# Part 1: Core Concepts

## Core Concept: Pruning (Slide 6)

**Pruning**
- Process of removing redundant or unimportant connections (weights) from a neural network.
- Many large models are "over-parameterized," and have more weights than required.
- Pruning makes deep learning models smaller and faster.

> **Figure:** Before: a densely connected, over-parameterized network → prune redundant weights (scissors) → After: a pruned network with far fewer connections. Gauges: Smaller, Faster.

---

## The Pruning Process: Train, Prune, Finetune (Slide 7)

**Pruning isn't a single step; it's a cycle.**

```mermaid
flowchart LR
    A[Evaluate importance of neurons] --> B[Remove least important neuron]
    B --> C[Finetune model]
    C --> D{Continue pruning?}
    D -->|Yes| A
    D -->|No| E[End]
```

- Consider a set of training examples

$$D = \left\langle X = \{x_0, x_1, \ldots, x_N\} \ \middle|\ Y = \{y_0, y_1, \ldots, y_N\} \right\rangle$$

- The network's parameters $W = \{(w_1^{1}, b_1^{1}), (w_2^{2}, b_2^{2}), \ldots (w_L^{C_l}, b_L^{C_l})\}$ are optimized to minimize a cost function $C(D|W)$.
- The most common choice for a cost function $C(\cdot)$ is a **negative log-likelihood function**.

**Pruning objective:**

$$\min_{W'} \left| C(D|W') - C(D|W) \right| \quad s.t. \quad \lVert W' \rVert_{l=0,1,2} \leq B$$

---

## Pruning Results: The Accuracy vs. Compression Trade-off (Slide 8)

**Pruning involves a trade-off**
- Pruning too aggressively causes a sharp drop in performance.
- The goal is to find the "sweet spot" that maximizes compression while maintaining accuracy requirements

> **Figure 1:** Accuracy Loss (0.5% down to −4.5%) against Parameters Pruned Away (40% to 100%). Approximate readings from the chart:
>
> | Method | Behaviour |
> |---|---|
> | L2 regularization w/o retrain | Drops first: ~−0.9% at ~67% pruned, ~−2.2% at 75%, ~−4.1% at 80% |
> | L1 regularization w/o retrain | ~−0.7% at 75%, ~−1.3% at 80%, ~−3.0% at ~86%, ~−4.5% at ~87.5% |
> | L1 regularization w/ retrain | ~−0.4% at 80%, ~−1.1% at ~87.5%, ~−1.8% at 90%, ~−4.1% at ~93% |
> | L2 regularization w/ retrain | Slightly above 0% until about 80%, ~−0.8% at ~87.5%, ~−1.6% at 90%, ~−3.9% at ~93% |
> | L2 regularization w/ iterative prune and retrain | Best: about 0% loss up to ~89–90%, ~−1.0% at ~94%, ~−2.0% at ~95%, ~−4.2% at ~96% |

> **Figure 2:** Image captioning with pruned models.
>
> - **Figure 7: Generate sentence with pretrained model and 90% pruned model** (photo of a brown dog in grass)
>   - Pretrained: a brown dog is running through a grassy **field**
>   - Pruned: a brown dog is running through a grassy **area**
> - **Figure 13: Generate sentence with pretrained model and 95% pruned model** (photo of a football match)
>   - Pretrained: a soccer player in red is running in the field
>   - Pruned: a man in a red shirt **and black and white black shirt** is running through a field

**Sources**
- Han, Song, Jeff Pool, John Tran, and William Dally. "Learning both weights and connections for efficient neural network." *Advances in neural information processing systems* 28 (2015).
- Tang, Shijian, and Jiang Han. "A pruning based method to learn both weights and connections for LSTM." *Advances in Neural Information Processing Systems, NIPS, Montreal, QC, Canada* (2015): 7-12.

---

## Core Concept: Quantization (Slide 9)

**Quantization**
- Process of reducing the numerical precision of a model's weights and calculations.

**Example: From 32-bit Floating Point (FP32) to 8-bit Integer (INT8)**

| | | | Example value | | | |
|---|---|---|---|---|---|---|
| **FP32 number line** | 0.0 | 2.5 | **3.6123** | 5.0 | 7.5 | 10.0 |
| **INT8 number line** | 0 | 3 | **4** | 5 | 8 | 10 |

- FP32 bits of 3.6123: `01000000 01100111 00101111 11101100`
- INT8 bits shown for 4: `00001000`

> **Note:** The slide prints `00001000` for the INT8 value 4. In standard binary, 4 is `00000100` (`00001000` is 8), so this looks like a typo on the slide.

**Sources**
- Horowitz, Mark. "1.1 computing's energy problem (and what we can do about it)." In *2014 IEEE international solid-state circuits conference digest of technical papers (ISSCC)*, pp. 10-14. IEEE, 2014.
- <https://berkeley-deep-learning.github.io/cs294-dl-f16/slides/DL_HW_Berkeley_0916.pdf>

---

## Why Quantize? The Energy and Speed Payoff (Slide 10)

| Operation | Precision | Energy (pJ) |
|---|---|---|
| Addition | INT8 | **0.03** |
| Addition | INT16 | 0.05 |
| Addition | INT32 | 0.1 |
| Addition | FP16 | 0.4 |
| Addition | FP32 | **0.9** |
| Multiplication | INT8 | **0.2** |
| Multiplication | INT32 | 3.1 |
| Multiplication | FP16 | 1.1 |
| Multiplication | FP32 | **3.7** |

**Most models are trained using 32-bit floating-point (FP) numbers, which are precise but slow.**
- Quantization converts weights to a lower-precision format, like 8-bit integers (INT).
- Less memory consumption, shorter inference time, and lower energy consumption.

**Sources**
- Horowitz, Mark. "1.1 computing's energy problem (and what we can do about it)." In *2014 IEEE international solid-state circuits conference digest of technical papers (ISSCC)*, pp. 10-14. IEEE, 2014.
- <https://berkeley-deep-learning.github.io/cs294-dl-f16/slides/DL_HW_Berkeley_0916.pdf>

---

## How Quantization Works: Mapping Values (Slide 11)

**Quantization works by**
- Mapping the high-precision FP range ($x_{FP}$) to the low-precision INT range ($x_{int}$) via the clamp function.

**This is defined by two parameters:**
- **Scale:** A floating-point number that determines the step size of the mapping.
- **Zero-Point:** An integer that represents the floating-point value of 0.

De-quantization can also be computed but it can be affected by rounding and clipping errors due to the quantization range.

**Scale:**

$$s = \frac{q_{max} - q_{min}}{2^b - 1}$$

**Zero-point:**

$$z = -q_{min}/s$$

**Quantization:**

$$x_{int} = clamp\left( \left\lfloor \frac{x_{FP}}{s} \right\rceil + z,\ 0,\ 2^b - 1 \right)$$

**De-Quantization:**

$$x'_{FP} = s(x_{int} - z)$$

> **Figure:** Three parallel number lines: $x_{FP}$ → $x_{int}$ (0 to $2^b-1$) → $x'_{FP}$, with $q_{min}$ = −0.30 and $q_{max}$ = 0.30.
>
> | $x_{FP}$ | $x_{int}$ | $x'_{FP}$ after de-quantization | Effect |
> |---|---|---|---|
> | −0.30 ($q_{min}$) | 0 | −0.30 | Recovered |
> | −0.24 | Same integer as −0.22 | −0.22 | **Round Error** |
> | −0.22 | Nearest integer | −0.22 | Recovered |
> | 0.00 | z (zero-point) | 0.00 | Recovered |
> | 0.30 ($q_{max}$) | $2^b-1$ | 0.30 | Recovered |
> | 0.35 | $2^b-1$ (clamped) | 0.30 | **Clipping Error** |

**Sources**
- Nagel, Markus, Marios Fournarakis, Rana Ali Amjad, Yelysei Bondarenko, Mart van Baalen, and Tijmen Blankevoort. "A white paper on neural network quantization. arXiv 2021."
- <https://github.com/hkproj/quantization-notes>

---

## Types of Quantization: Symmetric vs. Asymmetric (Slide 12)

Starting from $Y = WX$:

**Symmetric Quantization**

$$Y' = (S_W S_X W_{int})\, X_{int}$$

- The range of FP values is mapped to a symmetric integer range (e.g., [-127, 127]).
- This method is simpler and often used for model weights.

**Asymmetric Quantization**

$$Y' = (S_W S_X W_{int})\, X_{int} + S_W S_X Z_W Z_X - S_W S_X Z_X W_{int} - (S_W S_X Z_W) X_{int}$$

- The range is mapped to an asymmetric integer range (e.g., [0, 255]).
- Flexible but higher computational complexity

> **Figure:** Three quantization grids, each with step size *s*:
>
> | Grid | Mapping | Integer range | Real-value range |
> |---|---|---|---|
> | Symmetric signed | $s \cdot x_{int8}$ | −128 to 127 | Centred on 0, up to max |
> | Symmetric unsigned | $s \cdot x_{uint8}$ | 0 to 255 | 0 to max |
> | Asymmetric | $s(x_{uint8} - z)$ | 0 to 255 | min = −sz to max, with 0 inside the range |

**Source**
- Nagel, Markus, Marios Fournarakis, Rana Ali Amjad, Yelysei Bondarenko, Mart van Baalen, and Tijmen Blankevoort. "A white paper on neural network quantization. arXiv 2021."

---

## Quantization Methods: PTQ vs. QAT (Slide 13)

**Post-Training Quantization (PTQ)**
- Converts a fully trained model to a lower precision like INT8.

```mermaid
flowchart LR
    A[Pre-trained Model] --> B[Attach Observers]
    B --> C[Calibrate]
    D[Data] --> C
    C --> E[Quantized Model]
```

*Attach Observers and Calibrate together "Calculate the S, Z parameters".*

**Quantization-Aware Training (QAT)**
- Simulates quantization during training, allowing the model to adapt to precision loss.

```mermaid
flowchart LR
    A[Trained Model] --> B[Attach Quantizers]
    B --> C["Forward Propagation: Apply Quantizers"]
    C --> D[Backward Propagation]
    D --> A
```

**Source**
- Nagel, Markus, Marios Fournarakis, Rana Ali Amjad, Yelysei Bondarenko, Mart van Baalen, and Tijmen Blankevoort. "A white paper on neural network quantization. arXiv 2021."

---

## Case Study: Smart Camera Design Challenge (Slides 14–18)

**The Challenge**
- You're an engineer building a smart security camera.
- It must detect people, packages, and animals on a low-power chip.

**The Problem**
- Your first model is very accurate (98%) but it's 500MB and too slow to run in real-time.

**Task (3 min)**
- Let's think about how the optimization decisions can be done.

> **Figure (shown on slides 14–18):** Smart security camera (person, package, animal) → Low-power chip → 500MB model (98% accurate, too slow for real-time) → "How to optimize?"

### Question 1 (Slides 15–16)

**What is the first and most impactful technique you should apply to drastically reduce its size?**

- A) Quantization-Aware Training (QAT)
- B) Pruning
- C) Knowledge Distillation

*Instructions: Type the answer in the chat*

**Answer: B) Pruning**

Pruning is the best first step for a large size reduction, do you remember why?

### Question 2 (Slides 17–18)

**After pruning, your model is 50MB and fast, but accuracy dropped to 92%. What is the essential next step in the cycle to recover accuracy?**

- A) Prune again
- B) Finetune the model
- C) Apply Quantization

*Instructions: Type the answer in the chat*

**Answer: B) Finetune the model**

Finetuning is critical to recovering performance after pruning

---

## Live Demo: Pruning & Quantization in Action (Slide 19)

**To see this concept in practice, you can run the interactive Google Colab notebook**
- **Pruning & Quantization Demo**
  - <https://colab.research.google.com/drive/1cqSFyYXrKrDN4XGMo9973IpYF3PBI3by?usp=sharing>
  - Demonstrates pruning and quantization for deploying deep learning models on edge devices.

---

# Part 2: Advanced Concepts

## Advanced Concept: Knowledge Distillation (Slide 20)

**Can we teach a small model to be as "smart" as a large model?**
- The answer is yes!

**This is known as Knowledge Distillation**
- A larger "teacher" model is used to train a smaller, "student" model.
- The student learns the correct labels (e.g., "cat") and the output probability distribution ("soft labels") of the teacher model.

> **Figure:** An image of a cat enters the large teacher model, which teaches the small student model through two paths: the correct label, and the soft labels (probability distribution).

**Sources**
- Gou, Jianping, Baosheng Yu, Stephen J. Maybank, and Dacheng Tao. "Knowledge distillation: A survey." *International Journal of Computer Vision* 129, no. 6 (2021): 1789-1819.
- G. Qu, Q. Chen, W. Wei, Z. Lin, X. Chen and K. Huang, "Mobile Edge Intelligence for Large Language Models: A Contemporary Survey," in IEEE Communications Surveys & Tutorials, January 2025.

---

## Advanced Concept: Collaborative Inference (Slide 21)

**Can we run an ensemble of smaller, simpler models instead of one powerful model?**
- The answer is yes!

**This is known as Collaborative Inference**
- Run multiple different models on multiple edge devices where with each model makes its own prediction (inference).
- An aggregator then combines these individual predictions to make a final, more robust decision.

> **Figure:** One input (a tree) goes to Edge device 1 (Model A, camera), Edge device 2 (Model B, gateway) and Edge device 3 (Model C, phone). Their individual predictions go to an Aggregator, which outputs the final decision.

---

## How Collaborative Inference Works: Aggregation (Slide 22)

**Aggregation is the key to making collaborative inference work**
- Some common strategies have been noted.

**Majority Voting:**
- Each model gets one vote and the class with the most votes wins.
- Simple to implement.

**Averaging:**
- The outputs of all models are averaged.
- This smooths out errors from any single model.

**Weighted Averaging:**
- Higher weight to models with higher pre-trained accuracy.

**Worked example (from the diagram)**

| Strategy | Model 1 | Model 2 | Model 3 | Aggregated result |
|---|---|---|---|---|
| Voting | "A" | "A" | "B" | **"A"** |
| Average/Weighted Averaging | [0.8, 0.2] | [0.5, 0.5] | [0.95, 0.05] | **[0.75, 0.25]** |

---

## Live Demo: Collaborative Inference in Action (Slide 23)

**To see this concept in practice, you can run the interactive Google Colab notebook**
- **Voting and Collaborative Inference Demo**
  - <https://colab.research.google.com/drive/1aq6I30thI2wBkv9otALfyL0iPlo9JPbZ?usp=sharing>
  - Demonstrates Voting and Averaging.

---

## Benefits and Challenges of Collaborative Inference (Slide 24)

**Benefits**
- **Higher Accuracy:** An ensemble of models is often more accurate than any single model.
- **Robustness:** The system is more fault-tolerant as bad predictions can be compensated by other models.

**Challenges**
- **Communication Overhead:** Sending inference outputs between devices adds latency.
- **Synchronization:** Coordinating the execution and aggregation of outputs from multiple devices can be complex.

> **Figure:** Benefits: several devices feeding one server, with one failed device compensated for by the others ("Ensemble beats single model", "Bad predictions compensated"). Challenges: the same devices with delayed links ("Added latency") and out-of-step messages (synchronization).

---

# Part 3: Applications

## Use Cases: Smart Manufacturing (Slide 25)

**Predictive Maintenance**
- Edge devices with quantized models analyze real-time sensor data from machinery.
- This enables predictive maintenance to prevent costly downtime, without constantly streaming data to the cloud.

> **Figure:** Machinery → Sensor data → Edge device (quantized model) → Predictive maintenance → Prevents costly downtime. The path to the cloud is crossed out: "No constant cloud streaming".

---

## Use Case: Real-time Perception for Autonomous Vehicles (Slide 26)

**Real-time Perception**
- On-board computers can benefit from compressed models (pruning + quantization).
- Leads to millisecond-level perception without cloud reliance.

> **Figure:** Vehicle sensors → On-board computer (full network → Pruning → Quantization → Compressed model) → Real-time perception (car and pedestrian detected) in milliseconds. "No cloud reliance".

---

## Use Case: Wearable Health Monitors (Slide 27)

**Wearable Health Monitors**
- Wearables can benefit from models created via knowledge distillation, for real-time on-device analysis of biometric data.
- This provides instant anomaly alerts while protecting user privacy.

> **Figure:** Wearable → Biometric data → Student model (distilled from a teacher model) → On-device analysis (privacy protected, no cloud) → Instant anomaly alert.

---

## Use Case: Intelligent Video Surveillance in Smart Cities (Slide 28)

**Intelligent Video Surveillance**
- Cameras can benefit from pruned models to analyze video locally, sending only alerts for specific events.
- This enables large-scale surveillance without continuous streaming to cloud servers.

> **Figure:** City cameras, each with a pruned model, perform local video analysis → Event detected → Alert only → Monitoring centre. Continuous streaming to cloud servers is crossed out.

---

## Summary (Slide 29)

**Recap of Important Points**
- ✓ **Efficiency is Essential:** Overcoming edge device constraints requires a toolbox of techniques like model compression and advanced optimization.
- ✓ **Enabling the Future:** These methods are crucial for enabling IoT applications in manufacturing, automotive, healthcare, and smart cities.

**Reference Textbooks**
- Ding et al., "Mobile Edge Computing and Communications: Driving Forces, Technology Foundation, and Application Areas", John Wiley & Sons, 2025.
- Lanyu Xi and Weisong Shi, "Edge Computing - Systems and Applications", John Wiley & Sons, 2025.
- Yan Zhang, "Mobile Edge Computing", Simula SpringerBriefs on Computing, 2022.

**Image References**
- Gemini (Google)

---

## Hands-On Demo: Deep Learning at the Edge (Slide 30)

**To see these concepts in practice, you can run this interactive web application**
- **Web Application**
  - <https://xsite.singaporetech.edu.sg/d2l/le/lessons/225610/topics/1013458>

---

*Slide 31: Thank You. @SingaporeTech | Singapore Institute of Technology | SingaporeTech.edu.sg*
