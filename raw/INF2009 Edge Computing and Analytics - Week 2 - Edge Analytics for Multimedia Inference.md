# INF2009 Edge Computing and Analytics - Edge Analytics for Multimedia Inference

- **Week:** 2 (Rev 1.1)
- **Lecturer:** Asst Prof. Tan Zheng Hui Ernest
- **Module:** INF2009 – Edge Computing and Analytics
- **Term:** AY26/27 Trimester 2
- **Institution:** Singapore Institute of Technology (SIT)

*Slide numbers are in brackets. "Figure" blocks describe the pictures and diagrams on the slides. "Note" blocks are not from the slides; they flag points to check.*

---

## Lecture Agenda and Objectives (Slide 2)

**Agenda**
- The Edge Opportunity
- Edge Analytics with Audio
- Edge Analytics with Image & Video
- Deployment Blueprints

**By the end of this lecture, you will be able to:**
- Explain the signal processing pipeline for audio and video.
- Compare different feature types and their functions.
- Identify the role of lightweight AI models in edge inference.
- Design a high-level edge analytics solution for a given multimedia problem.

> **Figure:** Roadmap of the four agenda items, each paired with an outcome: signal processing pipeline, compare feature types, lightweight AI models, design an edge solution.

---

## The Core Opportunity: Bridging the Compute Gap (Slide 3)

**The Challenge**
- An edge device has limited CPU, memory, and power.
- A raw audio or video stream is a massive, unstructured firehose of data.

**The Opportunity**
- This constraint forces us to be smarter and more efficient.

**We can build better systems by focusing on a two-part strategy:**
- **Efficient Feature Extraction:** Intelligently pulling out only the most useful information from the raw signal.
- **Lightweight AI Models:** Using AI designed specifically for performance and efficiency.

> **Figure:** Raw audio / video firehose → Efficient feature extraction → Lightweight AI models → Edge device (limited CPU, limited memory, limited power) → Useful information only.

---

# Part 1: Edge Analytics with Audio

## Audio Analytics: From Analog Wave to Digital Data (Slide 4)

**Introduction**
- Before we can analyze sound on an edge device, we first need to capture it from the real world.
- This process involves converting the physical vibrations of a sound wave into a digital signal.

**The Goal**
- Convert a continuous, analog sound wave into a digital format our computers can understand.

**Step 1: Sampling**
- We measure the amplitude of the sound wave at regular intervals.
- The sampling rate (e.g., 16,000 times per second or 16 kHz for speech) is critical.
- Nyquist Theorem: We must sample at least twice the highest frequency in the signal to accurately reconstruct it.

**Step 2: Digitization (Quantization)**

Each sample's amplitude is mapped to a discrete value (e.g., a 16-bit integer) to create a digital audio signal.

> **Figure:** Three plots: "Analog Signal" (smooth sine wave, amplitude −1 to 1, about 0–0.05 s) → *Sampling* → "Sampled (Fs = 800 Hz)" → *Digitisation* → "Quantized (k = 8 bits)" (quantized value against sample index n).

---

## Time-Domain Features: Low Complexity Analysis (Slide 5)

**What is it?**
- Analysing the digitized waveform in the time domain
- Such techniques offer **low complexity analysis** but are **sensitive noise**.

**Envelope:**

$$AE_k = \max(s(k)) \ \text{ for } \ k - K/2 : k + K/2$$

- Useful in onset detection, music genre classification but it is **very sensitive to outliers.**

**Root Mean Square (RMS):**

$$RMS_k = \sqrt{\frac{1}{K} \sum_{k-K/2}^{k+K/2} s(k)^2}$$

- Audio segmentation, music genre classification and is **less sensitive to outliers.**

**Zero-Crossing Rate (ZCR):**

$$ZCR_k = \frac{1}{2} \sum_{k-K/2}^{k+K/2} \left| sgn(s(k)) - sgn(s(k+1)) \right|$$

- Number of times a signal crosses the horizontal axis.
- Useful for music genre recognition, pitch estimation, speech segmentation.

> **Figure:** Three waveforms (blue) with the feature overlaid in red: "Envelope" follows the peaks of a decaying sound; "RMS" is a smoother curve that follows the overall energy; "Zero Crossing" is mostly flat and rises at the quiet tail of the signal.

---

## Time-Frequency Features: Uncovering the "What" (Slide 6)

**What is it?**
- Time-domain features tell us when something happens, but frequency-domain features tell us what is happening (e.g., the pitch of a note, the formants of a vowel).

**Discrete Fourier Transform (FFT):**

$$X[k] = \sum_{n=0}^{N-1} x[n]\, \exp^{-i2\pi \frac{k}{N} n}$$

- This algorithm helps us to find which frequencies exist.
- *The Discrete Fourier Transform is calculated via Fast Fourier Transform (FFT).*

**Spectrogram:**

$$S(k,m) = 20 \log10 \left( \left| \sum_{n=0}^{N_w-1} x[n]\, w[m-n]\, \exp^{-i2\pi \frac{k}{N} n} \right| \right)^2$$

- A visual representation of the spectrum of frequencies as it varies with time.
- Created by running FFT on consecutive, overlapping windows of the audio.
- It's like a "musical score" for sound.

> **Figure:** Left: a time-domain signal (red) decomposed into its sine components, whose amplitudes form the frequency-domain view (blue). Right: a spectrogram with Time 0–1.5 on the x-axis, Frequency 0–10000 Hz on the y-axis, and colour from −80 dB to +0 dB; energy sits in horizontal bands at the lower frequencies.

> **Note:** As printed, the spectrogram formula combines 20 log10 with an outer square. The usual forms are 20 log10|·| or 10 log10|·|².

---

## The Mel Scale: Hearing Like a Human (Slide 7)

**The Problem**
- Humans perceive sound in log frequency scale and not linear frequency scale.

**The Mel Scale Solution**
- It converts linear Hertz into a scale that more closely resembles human auditory perception.

$$mel_f = 2595 \log_{10} \left( 1 + \frac{lin_f}{700} \right)$$

> **Figure:** Plot of Mel Frequency (Mels) against Linear Frequency (kHz, 0–8): a curve that is steep at low frequencies and flattens at high ones. Orange guide lines show that an equal step of roughly 0.5 kHz covers a large Mel change near 0.5–1 kHz but only a small one near 6–6.5 kHz.
>
> The slide also has two audio clips (not playable in the PDF): "Linear Scale Change from 100 Hz to 200 Hz" and "Mel Scale Change from 100 Hz to 200 Hz".

---

## Time-Frequency Features: Mel-Frequency Cepstral Coefficients (Slide 8)

**What is it?**
- Combine the spectrogram with the Mel scale to produce Mel-Frequency Cepstral Coefficients (MFCCs).

**The Process (High Level)**
- Compute FFT of an audio signal.
- Map onto the Mel Scale.
- Compute the logarithm of the powers at each mel frequency.
- Compute Discrete Cosine Transform (DCT) to get a compact set of coefficients.

**The Opportunity**
- MFCC results in highly descriptive phonetic contents in sounds, making it useful for lightweight AI models to process.

> **Figure:** Signal (split into windows) → Spectrogram → Mel-Spectrogram (dB) → Discrete Cosine Transform → MFCC heat map.

---

## Frequency Features: Texture and Brightness (Slide 9)

**What is it?**
- Other frequency-domain features can describe the texture and quality of a sound, which is useful for sound classifications.

**Spectral Contrast:**

$$BER[n] = \frac{\sum_{k=0}^{F-1} S_n(n)^2}{\sum_{k=F}^{N-1} S_n(n)^2}$$

- Comparison of energy in the lower/higher frequency bands
- Music/speech discrimination

**Spectral Centroid:**

$$SC_n = \frac{\sum_{k=0}^{N-1} S_n(n)\, n}{\sum_{k=0}^{N-1} S_n(n)}$$

- Centre of gravity of magnitude spectrum
- Frequency band where most of the energy is concentrated
- Measure of brightness of sound!

> **Figure:** Left: "Spectral Contrast" heat map over time (colour scale about 10 to 50), brightest in the top band. Right: "log Power spectrogram" (Hz against time) with the spectral centroid drawn as a white line that rises and falls over time.

> **Note:** Both formulas are transcribed as printed: they sum over k, but the terms are written with n. Read the summed terms as functions of the frequency bin k.

---

## Case Study: Designing a Siren Detector (Slides 10–14)

**The Challenge**
- An autonomous vehicle needs to detect an emergency siren and pull over.
- This must happen instantly and reliably, regardless of internet connection.
- The system needs to distinguish a siren from other city noises like car horns or music.

**Your Task:**
- Let's think like an edge engineer (3 mins).
- How would we use the features we've discussed to solve this?
- How would a siren's sound features differ from a car horn?
- What is the most critical requirement for this system? (e.g., low latency, low power, high accuracy).

> **Figure (shown on slides 10–14):** Siren, car horn and music → microphone on an autonomous vehicle → edge processing ("Distinguish siren", works without internet) → pull over. Gauges: low latency, low power, high accuracy.

### Question 1 (Slides 11–12)

**To distinguish a siren (which has a rising and falling pitch) from a car horn (which has a steady pitch), which feature would be most useful to analyze over time?**

- A. RMS Energy (Loudness)
- B. Spectral Centroid (Brightness/Pitch Center)
- C. Zero-Crossing Rate

*Instructions: Type the answer in the chat*

**Answer: B. Spectral Centroid (Brightness/Pitch Center)**

As the siren's pitch changes, the "center of mass" of its frequency would move up and down, making it a great feature to track

### Question 2 (Slides 13–14)

**For this siren detection system, what is the most important trade-off to make?**

- A. Prioritize low power consumption over speed.
- B. Prioritize low latency (speed) and accuracy over everything else.
- C. Prioritize sending high-quality audio to the cloud for analysis.

*Instructions: Type the answer in the chat*

**Answer: B. Prioritize low latency (speed) and accuracy over everything else.**

In a safety-critical system like this, the decision must be instant and correct as cloud processing is too slow.

---

## Putting it all together (Slide 15)

This slide is a single diagram: all the features feed Machine Learning, which performs the Tasks.

| Time Domain | Frequency Domain | Time-Frequency |
|---|---|---|
| Envelope | Spectral Centroid | Spectrogram |
| Zero Crossing Rate | Spectral Contrast | MFCC |
| RMSE | | |

**Features (all three groups) → Machine Learning → Tasks**

---

## Lightweight AI for Audio: Keyword Spotting & Event Detection (Slide 16)

**We can perform inference with audio for**
- **Keyword Spotting**
  - Use Case: "Hey Siri", "OK Google".
  - Model: Typically a very small Convolutional Neural Network (CNN) or a Recurrent Neural Network (RNN).
  - Process: The device continuously calculates MFCCs to infer the probability of known keywords.
- **Sound Event Detection**
  - Use Case: Detecting a baby crying, glass breaking, or a smoke alarm.
  - Model: Similar lightweight CNNs, trained on spectrograms or MFCCs of various sounds.

> **Figure:** Microphone audio → MFCCs / spectrograms, then two branches: (1) Keyword spotting: Small CNN or RNN → keyword probability. (2) Sound event detection: Lightweight CNN → baby crying, glass breaking, smoke alarm.

---

## Hands-On Demo: Edge Analytics for Audio in Action (Slide 17)

**To see these concepts in practice, you can run these interactive Google Colab notebooks**
- **Audio Analytics Demo**
  - <https://colab.research.google.com/drive/1zpNwmMM8VcJz3SQsBT2OFU6j2CsG-kWO?usp=sharing>
  - The audio waveform, spectrogram, and MFCCs are visualized.
  - YAMNet is used for sound classifications.

---

# Part 2: Edge Analytics with Image & Video

## Image Acquisition: From Scene to Pixels (Slide 18)

**Introduction**
- For edge analytics, two key types of resolutions directly impact data size and processing loads

**Spatial Resolution (The "How Many") → Number of pixels per area**
- Refers to the number of pixels in the image, determines the level of detail.

**Intensity Resolution (The "How Fine"): → Number of intensity levels (bits)**
- Refers to the number of bits used to represent the intensity of each pixel, determines the number of distinct brightness/color.

**The Edge Trade-off**
- Higher resolutions gives the AI more information but creates a massive data load and it is a key design choice.

> **Figure:** Left: an illumination (energy) source lights a scene element; the imaging system projects it onto the (internal) image plane, giving an output (digitized) image made of pixels. Right: a scan line A–B across the object shown as a continuous intensity profile, which is then converted by sampling (along the line) and quantization (into discrete grey levels).

---

## Image Preprocessing: Computing the Histogram (Slide 19)

**Introduction**
- A histogram gives us a quick, statistical summary of the image's brightness and contrast.

**How it's computed:**

$$h(D) = \sum_{x=0}^{M-1} \sum_{y=0}^{N-1} I(x,y) == D \qquad D \in \{0, 2^L - 1\} \ \text{ for unsigned } L\text{-bit image representation}$$

- *(# of pixels of I(x,y) that have intensity D)*

**The Opportunity for the Edge**
- Fast and efficient way to decide if an image is usable before running an inference

> **Figure:** A mostly dark greyscale chest scan and its histogram (intensity 0–255 against pixel count, axis up to about 9000). Counts are heavily concentrated at the dark end (below about 50), with a long low tail and a slight rise near 255.

---

## Image Preprocessing: Enhancing Contrast (Slide 20)

**Introduction**
- Histogram equalization is a technique is fix images captured in poor lighting by by redistributing the pixel intensity values.

**Steps (from the diagram)**
1. Find normalized histogram
2. Use the cumulative histogram as the transfer function

**The Opportunity for the Edge**
- Efficient preprocessing step to significantly improve an AI model's accuracy in challenging lighting conditions.

> **Figure:** A dull, low-contrast landscape (right) has a normalized histogram bunched roughly between 50 and 150. Its S-shaped cumulative histogram is used as the transfer function: red guide lines show a narrow input range being mapped to a wider output range. The result (left) is a high-contrast version of the landscape whose histogram is spread across 0–255.

---

## Image Preprocessing: Filtering for Clarity (Slide 21)

**Introduction**
- Preprocessing helps clean up the image and it is a crucial, low-cost step at the edge.

**Noise Reduction (Smoothing):**
- Gaussian Blur: A common filter that averages pixel values with their neighbors to create a cleaner image.

> **Figure:** Row 1: **Original** (seeds and grains under uneven lighting, dark on the left), **Gaussian Filtered** (only the smooth lighting gradient remains), and **Original ÷ Gaussian Filtered** (evenly lit result, shading removed). Row 2: **Original** (circuit board with salt-and-pepper noise) and **Median Filtered** (noise removed, edges kept).

---

## Learned Features: The Deep Learning Opportunity (Slide 22)

**From Raw Data to Insight**
- Raw data can be fed directly into convolutional neural networks (CNNs).
- It then automatically learns to combine them to find meaningful patterns in a hierarchical way

**The Opportunity**
- No need to manually design feature extractors.
- AI model learns the best features for the task directly from the data.

> **Figure:** A photo of a cat broken down by a CNN: Pixels → Edges/Colors (abstract patterns) → Textures/Shapes (recognizable shapes) → Parts (Eyes) → Cat.

---

## Landmark Recognition: A Highly Efficient Representation (Slide 23)

**What it is**
- An AI model outputs the (x, y) coordinates of specific key points on a face or a hand.

**The Opportunity for the Edge**
- Highly efficient way to represent complex objects with just a few dozen coordinates.

**Applications**
- **Gesture Control:** Track fingertip landmarks to control a UI.
- **Emotion Analysis:** Track facial landmarks (e.g., corners of the mouth).
- **AR Filters:** Use facial landmarks to accurately overlay virtual objects.

**Hand landmarks (from the diagram)**

| # | Landmark | # | Landmark | # | Landmark |
|---|---|---|---|---|---|
| 0 | WRIST | 7 | INDEX_FINGER_DIP | 14 | RING_FINGER_PIP |
| 1 | THUMB_CMC | 8 | INDEX_FINGER_TIP | 15 | RING_FINGER_DIP |
| 2 | THUMB_MCP | 9 | MIDDLE_FINGER_MCP | 16 | RING_FINGER_TIP |
| 3 | THUMB_IP | 10 | MIDDLE_FINGER_PIP | 17 | PINKY_MCP |
| 4 | THUMB_TIP | 11 | MIDDLE_FINGER_DIP | 18 | PINKY_PIP |
| 5 | INDEX_FINGER_MCP | 12 | MIDDLE_FINGER_TIP | 19 | PINKY_DIP |
| 6 | INDEX_FINGER_PIP | 13 | RING_FINGER_MCP | 20 | PINKY_TIP |

> **Figure:** The 21-point hand skeleton above; a photo of a closed hand with the landmarks overlaid, classified as "FIST"; and the tracking pipeline below. The palm detector runs only on frame 1. Later frames reuse the hand bounding box (BB) from the previous frame.

```mermaid
flowchart LR
    F1["Frame #1"] -->|Image| PD[Palm detector]
    PD -->|Hand BB| HL1[Hand Landmarks]
    F1 -->|Image| HL1
    HL1 --> G1[Gesture recognizer]
    HL1 -->|Hand BB| HL2[Hand Landmarks]
    F2["Frame #2"] -->|Image| HL2
    HL2 --> G2[Gesture recognizer]
    HL2 -->|Hand BB| HL3[Hand Landmarks]
    F3["Frame #3"] -->|Image| HL3
    HL3 --> G3[Gesture recognizer]
```

---

## Motion Estimation: The Opportunity in Tracking (Slide 24)

**Motion Estimation Goal**
- To understand how objects are moving between video frames via optical flow

**Optical Flow**
- Refers to *the pattern of apparent motion of objects between two consecutive frames* caused by the camera's movement or the objects themselves.

**The Opportunity for the Edge**
- Traffic Monitoring
- Hand/Face tracking

**Solution using Lucas-Kanade Method**

$$I(x, y, t) = I(x + \Delta x,\ y + \Delta y,\ t + \Delta t)$$

$$Av = b$$

$$A = \begin{bmatrix} I_x(q_1) & I_y(q_1) \\ I_x(q_2) & I_y(q_2) \\ \vdots & \vdots \\ I_x(q_n) & I_y(q_n) \end{bmatrix} \qquad v = \begin{bmatrix} v_x \\ v_y \end{bmatrix} \qquad b = \begin{bmatrix} -I_t(q_1) \\ -I_t(q_2) \\ \vdots \\ -I_t(q_n) \end{bmatrix}$$

$$\mathbf{v = (A^T A)^{-1} A^T b}$$

> **Figure:** Two consecutive greyscale frames of a road junction. In the second, the moving vehicles are marked in red with their detected motion.

---

## Lightweight AI Models: The YOLO Family for Real-Time Detection (Slide 25)

**Lightweight AI Models with Single-Stage Detectors (SSD), e.g., YOLO.**
- You Only Look Once (YOLO) is a lightweight model which adopts a "single shot" approach, i.e., only looks at the image once.
- Example YOLO variants include YOLOv10 and YOLOv11.
- These models can achieve classification, detection (including oriented detection), instance segmentation and pose estimation on edge devices!

### Figure: Yolo V11 Architecture

Three stages: **Backbone → Neck → Head**. Sizes are height × width × channels; *mc*, *w* and *d* appear in the diagram without definitions (in YOLO these are the max-channels, width and depth scaling settings).

**Backbone** (input 640×640×3)

| Order | Block | Settings | Output size |
|---|---|---|---|
| 1 | Conv | | 320×320×(min(64,mc)×w) |
| 2 | Conv | | 160×160×(min(128,mc)×w) |
| 3 | C3K2 | shortcut=False, n=3×d | 160×160×(min(128,mc)×w) |
| 4 | Conv | | 80×80×(min(256,mc)×w) |
| 5 | C3K2 | shortcut=False, n=6×d | 80×80×(min(256,mc)×w), also sent to the Neck |
| 6 | Conv | | 40×40×(min(512,mc)×w) |
| 7 | C3K2 | shortcut=True, n=6×d | 40×40×(min(512,mc)×w), also sent to the Neck |
| 8 | Conv | | 20×20×(min(1024,mc)×w) |
| 9 | C3K2 | shortcut=True, n=3×d | 20×20×(min(1024,mc)×w), sent to SPFF in the Neck |

**Neck and Head** (all Neck C3K2 blocks use shortcut=False, n=3×d)

```mermaid
flowchart LR
    B5["Backbone 80x80"] --> CC2
    B7["Backbone 40x40"] --> CC1
    B9["Backbone 20x20"] --> SPFF
    SPFF --> C2PSA
    C2PSA --> U1[Upsample]
    U1 -->|40x40| CC1[Concat]
    CC1 --> K1[C3K2]
    K1 --> U2[Upsample]
    U2 -->|80x80| CC2[Concat]
    CC2 --> K2[C3K2]
    K2 -->|80x80| D1[Detect]
    K2 --> CV1[Conv]
    CV1 --> CC3[Concat]
    K1 -->|40x40| CC3
    CC3 --> K3[C3K2]
    K3 -->|40x40| D2[Detect]
    K3 --> CV2[Conv]
    CV2 -->|20x20| CC4[Concat]
    C2PSA -->|20x20| CC4
    CC4 --> K4[C3K2]
    K4 -->|20x20| D3[Detect]
```

The Head has three Detect blocks, at 80×80×(min(256,mc)×w), 40×40×(min(512,mc)×w) and 20×20×(min(1024,mc)×w).

### Figure: Ultralytics YOLO performance chart

COCO mAP<sup>50–95</sup> (val) against latency on T4 TensorRT10 FP16 (ms/img). Curves: YOLO11, YOLOv10, YOLOv9, YOLOv8, YOLOv7, YOLOv6-3.0, YOLOv5, PP-YOLOE+, DAMO-YOLO, YOLOX, EfficientDet. YOLO11 sits at or near the top across most of the latency range, closely followed by YOLOv10; EfficientDet is the lowest.

Approximate YOLO11 values read off the chart:

| Model | Latency (ms/img) | mAP 50–95 |
|---|---|---|
| 11n | ~1.5 | ~39.5 |
| 11s | ~2.6 | ~47.0 |
| 11m | ~5.3 | ~51.4 |
| 11l | ~6.8 | ~53.2 |
| 11x | ~12.5 | ~54.7 |

---

## Hands-On Demo: Edge Analytics for Image and Video in Action (Slides 26–27)

**To see these concepts in practice, you can run these interactive Google Colab notebooks**
- **Image Analytics Demo**
  - <https://colab.research.google.com/drive/1MbiKq1n6Jas96NXsDrdgmOrvlUDG-cYM?usp=sharing>
  - Loads a single image and runs the YOLO model to detect objects.
- **Video Analytics Demo**
  - <https://colab.research.google.com/drive/11y5rp-_rW8JQXj8oo_8xNplpwxkyx0Kw?usp=sharing>
  - Processes a sample video frame-by-frame to detect and track objects in real-time.

**To see these concepts in practice, you can run this interactive web application**
- **Web Application**
  - <https://xsite.singaporetech.edu.sg/d2l/le/lessons/225610/topics/1013456>

---

# Part 3: Deployment Blueprints

## Blueprint: Smart Speaker Voice Commands (Slide 28)

**Introduction**
- Edge Analytics can enable responsive smart speakers.

**How?**
- **On-Device Feature Extraction:** Continuously convert microphone audio into compact MFCCs.
- **Local Keyword Spotting:** Edge models infer the stream of MFCCs to recognize keywords.
- **Hybrid Edge-Cloud System:** When the edge model detects the keyword, audio is streamed to the cloud for processing.

> **Figure:** Edge: Microphone audio → On-device feature extraction (compact MFCCs) → Local keyword spotting → Keyword detected. Then across the edge/cloud boundary: Stream audio to cloud → Cloud processing.

---

## Blueprint: Enabling Robotic Gesture Control (Slide 29)

**Introduction**
- Edge analytics can enable real-time visual understanding for robotics

**How?**
- **On-Device Video Processing:** Video streamed directly to robot's onboard edge computer, ensuring zero cloud latency.
- **Efficient Feature Extraction:** A lightweight AI model for hand landmark recognition runs in real-time, extracting keypoint coordinates of the hand instead of processing the entire image.
- **Local Inference:** A simple classifier translates these coordinates into gestures and then into robot commands.

> **Figure:** Video stream → Onboard edge computer (Hand landmark recognition → Keypoint coordinates → Simple classifier → Gesture) → Robot command. Caption: "Zero cloud latency".

---

## Blueprint: Enabling Automatic Lane Detection (Slide 30)

**Introduction**
- Edge analytics can enable safety-critical low-latency automatic lane keeping.

**How?**
- **On-Device Preprocessing:** Onboard computer applies filtering and contrasting for consistent view of the road.
- **Lightweight AI Inference:** A small AI model detects the pixels corresponding to the lane lines.
- **Local Decision Making:** The system fits a curve to these lines and immediately corrects the car's steering control.

> **Figure:** Road camera view → Onboard computer (Filtering and contrast → Lightweight AI inference: lane-line pixels → Fit curve to lines) → Steering correction, with a low-latency feedback loop back to the onboard computer.

---

## Summary (Slide 31)

**Recap of Important Points**
- ✓ The key to multimedia analytics is converting raw signals into meaningful features.
- ✓ We detailed the full pipelines for audio and video, covering signal processing, preprocessing, and feature extraction, and highlighted the essential role of efficient AI models.
- ✓ We saw how these techniques enable practical systems.

**Reference Textbooks**
- Ding et al., "Mobile Edge Computing and Communications: Driving Forces, Technology Foundation, and Application Areas", John Wiley & Sons, 2025.
- Lanyu Xi and Weisong Shi, "Edge Computing - Systems and Applications", John Wiley & Sons, 2025.
- Yan Zhang, "Mobile Edge Computing", Simula SpringerBriefs on Computing, 2022.

**Image References**
- Gemini (Google)

---

*Slide 32: Thank You. @SingaporeTech | Singapore Institute of Technology | SingaporeTech.edu.sg*
