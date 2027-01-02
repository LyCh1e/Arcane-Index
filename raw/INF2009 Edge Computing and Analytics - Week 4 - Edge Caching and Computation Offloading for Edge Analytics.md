# INF2009 Edge Computing and Analytics - Edge Caching and Computation Offloading for Edge Analytics

- **Week:** 4 (Rev 1.4)
- **Lecturer:** Asst Prof. Tan Zheng Hui Ernest
- **Module:** INF2009 – Edge Computing and Analytics
- **Term:** AY26/27 Trimester 2
- **Institution:** Singapore Institute of Technology (SIT)

*Slide numbers are in brackets. "Figure" blocks describe the pictures and diagrams on the slides. "Note" blocks are not from the slides; they flag points to check.*

---

## Lecture Agenda and Objectives (Slide 2)

**Agenda**
- Setting the Stage: Why Edge Analytics?
- Deep Dive: Edge Caching
- Deep Dive: Computation Offloading
- Synergy & Future Opportunities

**By the end of this lecture, you will be able to:**
- Define edge caching and computation offloading and explain their significance in the context of edge analytics.
- Devise edge caching and computation offloading strategies to improve the performance and efficiency of edge analytics.
- Analyse key decision factors in designing edge caching and computation offloading strategies for edge analytics.
- Determine how edge caching and computation offloading work together to enable real-time edge analytics applications.

---

# Part 1: Setting the Stage

## The Opportunity for Instant Insight (Slide 3)

**Imagine a smart factory floor.**
- A mobile robot is navigating the warehouse to retrieve an item.

**The Old Way (Cloud Analytics)**
- The robot's camera feed is sent miles away to a cloud data center to identify an unexpected obstacle.
- By the time the analysis is done and a "stop" command is sent back, the robot may have already collided with it.

**The Edge Opportunity**
- What if the robot could analyze its own camera feed in milliseconds to identify and avoid the obstacle instantly?
- The core promise of edge analytics is in transforming raw data into immediate, actionable intelligence at the source.

> **Figure:** Left, "The Old Way: Cloud Analytics": camera feed → cloud data center → "Stop command too late" → the robot hits the obstacle. Right, "The Edge Opportunity": analyse on the robot in milliseconds → instant, actionable intelligence, stopping before the obstacle.

---

## The "How": Our Key Enablers (Slide 4)

**If Edge Analytics is our goal (the "what")**
- **How do we technically achieve it?**

**We need two fundamental strategies:**
- **Edge Caching:** Having the right data ready at the edge, right when we need it.
- **Computation Offloading:** Performing the computation at the right place (device, edge, or cloud).

**These two concepts are the pillars that support nearly every powerful edge analytics use case.**

> **Figure:** "Edge Analytics (the what)" as a roof held up by two pillars: Edge Caching ("Right data, right time") and Computation Offloading ("Right place to compute": Device → Edge → Cloud). Beside them: "How do we achieve it?"

---

# Part 2: Edge Caching

## What is Edge Caching? (Slide 5)

**Definition**
- Edge caching is the strategic, temporary storage of frequently or recently accessed data on edge nodes, e.g., edge server.

**Analogy**
- It's like Netflix but for more than just videos.
- Beyond caching videos, we can cache sensor data, map tiles, or machine learning models.

**Goals**
- Serve data requests from a nearby edge server instead of making the long trip to the central cloud.
- Request data from the central cloud only when the requested item is unavailable at edge nodes

> **Figure:** Without Caching: User → Base Station → Cloud Network → Cloud Server. With Caching: User → Base Station with Edge Server.

---

## The Opportunity: Why Edge Caching for Edge Analytics? (Slide 6)

**Edge analytics thrives on speed**
- Waiting for data is the **biggest bottleneck**.

**Edge caching addresses this by offering:**
- **Instant Access:** Provides immediate access to recent data for faster analytics.
- **Reduced Network Congestion:** Reduces cloud traffic by processing data locally and sending only summaries to the cloud.
- **Offline Resilience:** Enables analytics to function even without a cloud connection.

> **Figure:** "Waiting for data is the bottleneck": local data → edge server cache → instant access; reduced network congestion (summaries only go to the cloud); offline resilience (no cloud connection).

---

## Use Case: Real-Time Monitoring in IIoT (Slide 7)

**Scenario**
- A wind turbine is fitted with sensors that measure vibrations, temperature, and rotational speed every second.

**Without Edge Caching**
- All data is streamed to a cloud-based analytics service which checks patterns that predict failure.

**With Edge Caching**
- An edge server at the base of the turbine caches the last 30 minutes of sensor readings.
- A predictive maintenance model runs on the same edge server.
- Cached data can be queried instantly to detect dangerous vibration patterns and prevent catastrophic failures.

> **Figure:** Without Edge Caching: wind turbine sensors → cloud analytics service. With Edge Caching: vibration, temperature and rotational speed → edge server (last 30 minutes cached + predictive maintenance model) → instant query → vibration warning.

---

## Caching Strategies: Popularity-Based (Slides 8–9)

**Concept**
- Cache the data that is requested most often, i.e., "Keep the greatest hits."

**How it Works**
- An edge server tracks which data items, e.g., videos or sensor data, are requested most frequently.

**Opportunity**
- Simple and effective for applications with predictable "hotspots" of data access.

**Example**
- In a museum, the information for the most famous exhibits would be cached on the local edge server to serve AR applications for visitors.

> **Figure (slide 8):** "Keep the greatest hits": requests per item for famous exhibits → edge server tracks popularity → cache holds the top items → AR app for visitors. Caption: "Predictable hotspots".

**Flowchart (Slide 9)**

```mermaid
flowchart TD
    S[Start] --> A[Collect data item access dataset]
    A --> B[Sort data items by popularity]
    B --> C[Evict cached data items from edge server]
    C --> D[Populate edge server cache with data items sorted by popularity]
    D --> E[Discard dataset]
    E --> A
```

---

## Caching Strategies: Proactive Caching (Slides 10–11)

**Concept**
- **Predict** what data will be needed before it's requested and cache it ahead of time, e.g., "pre-load the next episode on Netflix."

**How it Works**
- Uses machine learning to analyze patterns.
- If a user is watching a series of videos, the edge server can predict they'll request the next one and start caching it.

**Opportunity**
- Creates a seamless user experience by eliminating wait times for predictable sequential data access.

**Example**
- A self-driving car is traveling down a highway.
- The edge server in the next cell tower can proactively cache the high-definition map data for the upcoming stretch of road.

> **Figure (slide 10):** "Predict, then pre-load": a self-driving car heads along the upcoming road; at the next cell tower's edge server, ML analyses patterns and HD map data is cached ahead ("No wait time"). Side illustration: a video followed by its next episode.

**Flowchart (Slide 11)**

```mermaid
flowchart TD
    S[Start] --> A[Collect data item access dataset]
    A --> B[Preprocess data]
    B --> C[Predict/Forecast future requested data items based on trends]
    C --> D[Evict cached data items from edge server]
    D --> E[Populate edge server cache with data items sorted by popularity/custom rules]
    E --> F[Discard dataset]
    F --> A
```

---

## Caching Strategies: Collaborative Caching (Slide 12)

**Concept**
- Edge servers and user devices share their caches with each other, e.g., "a study group sharing notes."

**How it Works**
- If an edge server doesn't have a piece of data, it can ask its neighboring edge servers before going all the way to the cloud.

**Opportunity**
- Creates a resilient, distributed caching network that is much larger and more robust than any single cache.

**Example**
- In a stadium, multiple edge servers are deployed.
- If a user connected to Server A requests a video replay that is cached on Server B, Server B can share it directly with Server A over the local network.

> **Figure:** A stadium with Edge Servers A, B and C linked to the cloud. A phone sends a replay request to Server A (cache miss); Server B, which has the replay cached, shares it over the local network. Sequence: Populate caches → play → Exchange on miss.

**Flowchart**

```mermaid
flowchart TD
    S[Start] --> A[Populate edge server cache with data items sorted by popularity/custom rules]
    A --> B[Exchange data items if cache miss is encountered]
    B --> A
```

---

## Live Demo: Edge Caching (Slide 13)

**To see this concept in practice, you can run the interactive Google Colab notebook or web application**
- **Edge Caching Simulation**
  - Link to notebook: <https://colab.research.google.com/drive/1_UBWQMgH10E4lszA6lrxf6OgIPJfxHGG?usp=sharing>
  - Link to web application: <https://xsite.singaporetech.edu.sg/d2l/le/lessons/225610/topics/1013459>
  - Average latency comparison with and without edge caching.
  - Simulations assume random transmissions latency for both edge and cloud servers.
- Open in new window to launch the web application

> **Figure:** Screenshot of the xSiTe web application page (the Week 1 Lab page is used as the example: "Web Application - Edge Analytics Learning Lab INF2009 Week 1 Lab"; "Interactive Learning: Introduction to Edge Computing (INF2009 Week 1 Lecture)"; tabs 1. Define, 2. Describe, 3. Differentiate, 4. Identify, 5. Architect), with the open-in-new-window icon boxed in red.

---

## Case Study: Smart Stadium Caching (Slides 14–18)

**Scenario**
- A new app for a stadium allows 55,000 fans to get instant, high-definition replays of key moments on their phones.
- The stadium has edge servers installed at various points.
- The goal is to provide a seamless experience with zero buffering, even when thousands of users request the same replay at once.

**The Challenge**
- How do we devise an edge caching strategy to handle this massive, simultaneous demand without crashing the network or relying on slow cloud connections?

> **Figure (shown on slides 14–18):** 55,000 fans ("Same replay, all at once") → stadium edge servers ("Which caching strategy?") → instant HD replays, zero buffering, avoid network crash. The slow cloud connection is crossed out.

### Question 1 (Slides 15–16)

**To serve the most requested replay of a goal to thousands of fans, which caching strategy is the MOST effective?**

- A) Proximity-Based (caching data relevant to their seat)
- B) Popularity-Based (caching the most-watched clip)
- C) Predictive (caching what a fan might watch next)

*Instructions: Type the answer in the chat*

**Answer: B) Popularity-Based (caching the most-watched clip)**

The most request replay is already known a prior, therefore no need for predictive caching in the first place.

### Question 2 (Slides 17–18)

**To reduce network load even further, the app wants to pre-load highlights from the first half of the game onto fans' phones during halftime. This is an example of which strategy?**

- A) Proximity-Based
- B) Popularity-Based
- C) Predictive

*Instructions: Type the answer in the chat*

**Answer: C) Predictive**

Preloading entails dealing with unknown content popularity

---

## Edge Caching: Opportunities (Slide 19)

**Challenge - Data is often far away, leading to high latency.**
- **Opportunity:** Edge caching creates data proximity, dramatically reducing latency for analytics.

**Challenge: Streaming all raw data to the cloud is costly and inefficient.**
- **Opportunity:** Caching enables local processing, saving bandwidth and reducing operational costs.

**Challenge: Network connections to the cloud can be unreliable.**
- **Opportunity:** Caching provides increased resilience, allowing applications to function autonomously.

> **Figure:** Challenge → Opportunity pairs: Data far away: high latency → Data proximity; Costly raw data streaming → Save bandwidth and cost; Unreliable cloud connection → Autonomous resilience.

---

# Part 3: Computation Offloading

## What is Computation Offloading? (Slide 20)

**Definition**
- Computation offloading is the migration of computationally intensive tasks from a resource-constrained device (like a smartphone) to a more powerful external resource (like an edge or cloud server).

**Analogy**
- Delegating tasks to be done in a group project.
- Beyond offloading videos for processing, we can offload sensor data, map tiles, and even machine learning tasks too.

**The goal**
- Send complex computing tasks to a nearby server that is designed for it.
- This is essential for enabling complex applications like real-time AI, mobile AR, and advanced gaming on portable devices.

> **Figure:** A loop: User → Offload Task to Edge Server → Edge/Cloud Server → Send Results to User → User.

---

## The Core Trade-off: Where to Compute? (Slide 21)

**For any given task, we have a choice of three locations to perform the computation.**

1. **Local Device, e.g., smartphone or Raspberry Pis**
   - Pro: Zero network latency.
   - Con: Limited computing capabilities and battery life.
2. **Edge Server**
   - Pro: Moderate computing capabilities, low network latency.
   - Con: Still requires a network round-trip.
3. **Cloud Server**
   - Pro: Significant computing capabilities.
   - Con: High network latency.

> **Figure:** From the User there are three paths: Compute Locally (loop back to the user); Offload to Edge Server (→ Base Station with Edge Server); Offload to Cloud Server (→ Base Station → Cloud Network → Cloud Server).

---

## Key Decision Factors for Offloading (Slide 22)

**The decision to offload is a dynamic trade-off which must consider:**

1. **Task Complexity**
   - How computationally intensive is the task? (More complex -> Offload to edge server)
2. **End-to-End Latency Requirement**
   - How quickly do we need the result? (Real-time -> Stay local or edge)
3. **Network Conditions**
   - What is the current network latency and bandwidth? (Poor network -> Stay local)
4. **Energy Consumption**
   - Will offloading save more battery than it costs to transmit the data?

> **Figure:** A balance scale, "Offload or not?", weighing Task Complexity (more complex: edge server), Latency Requirement (real-time: local or edge), Network Conditions (poor network: stay local) and Energy Consumption (battery vs transmit), leading to device, edge server or cloud.

---

## Use Case: Mobile Augmented Reality (AR) (Slide 23)

**Scenario**
- An AR application that lets you place virtual furniture in your real room using your phone's camera.

**The Challenge**
- Rendering a high-fidelity 3D model of a sofa with realistic lighting and shadows is extremely computationally expensive.

**The Offloading Solution**
- The phone sends its video feed and sensor data to a nearby edge server.
- The server renders the 3D object into the scene and streams the final video back to the phone for display.

**This all happens in milliseconds, creating a smooth, realistic experience.**

> **Figure:** Phone camera → Video and sensor data → Nearby edge server (Render 3D sofa, lighting and shadows) → Streamed video back → Virtual furniture in your room. The whole loop takes milliseconds.

---

## Offloading Strategies: Binary vs. Partial (Slide 24)

**Binary Offloading (All or Nothing)**
- The entire task is either executed locally OR entirely on the edge server.
- **Benefit** - Indivisible tasks, e.g., user authentication or a single, complex mathematical calculation.

**Partial Offloading (Divide and Conquer)**
- The application is broken down into components, i.e., some run locally and others are offloaded.
- Not applicable for applications where tasks **cannot be broken down into components**.
- **Benefit** - Complex applications, e.g., mobile games where the user interface runs locally while the complex physics engine and enemy AI are offloaded to the edge.

> **Figure:** Binary Offloading: User → Entire Task Offloaded → Base Station with Edge Server. Partial Offloading: Sub Task A Computed Locally on the user's device; Sub Task B Offloaded → Base Station with Edge Server.

### Binary flowchart (Slide 25)

```mermaid
flowchart TD
    A[New task arrives] --> B[Compute offloading destination based on performance metrics]
    B --> C[Offload task to destination server]
    C --> D["Await task result (optional)"]
    D --> A
```

> **Figure (slide 25):** Repeats the Binary Offloading diagram: User → Entire Task Offloaded → Base Station with Edge Server.

### Partial flowchart (Slide 26)

```mermaid
flowchart TD
    A[New task arrives] --> S[Split tasks]
    S --> B[Compute offloading destination based on performance metrics]
    B --> C[Offload task to destination server]
    C --> D["Await task result (optional)"]
    D --> A
```

> **Figure (slide 26):** Repeats the Partial Offloading diagram: Sub Task A Computed Locally; Sub Task B Offloaded → Base Station with Edge Server.

---

## Live Demo: Computation Offloading (Slide 27)

**To see this concept in practice, you can run the interactive Google Colab notebook and web application**
- **Computation Offloading Simulations**
  - Link to notebook: <https://colab.research.google.com/drive/19IdipotnSiU4D46GRjIdkOox9zq7K79b?usp=sharing>
  - Link to web application: <https://xsite.singaporetech.edu.sg/d2l/le/lessons/225610/topics/1013459>
  - Average latency comparison with and without computation offloading.
  - Simulations assume random transmissions latency for both edge and cloud servers.
- Open in new window to launch the web application

> **Figure:** The same xSiTe web application screenshot as slide 13.

---

## Recorded Demo: Computation Offloading (Slide 28)

**Recorded Demo of Computation Offloading**
- Object recognition using YOLO11 and YOLO12.
- Video frames are offloaded on a per-frame basis between YOLO11 and YOLO12 based on offloading decision metric.
- Binary offloading is implemented here, since entire frames are offloaded.
- Please email me and Miss Sruthimol Rajesh if you are interested to implemented it in Python for your project.

> **Figure:** Still from the video. Left: a terminal repeatedly logging "Running yolo12" with the current model, last latency, average latency and alternative model, e.g. `cur=yolo12, last_lat=78.89, avg_lat=72.00, other=yolo11` (most last-latency values are about 66–83, with one spike at 110.01). Right: the camera view of an office ceiling with a green detection box, overlaid with "Model: YOLO12 | Latency: 78.89 ms".

---

## Real Case Study: Computation Offloading for Robotics (Slides 29–31)

### The problem (Slide 29)

**Current AMR solutions rely on cloud-hosted AI models due to battery, size, and cost constraints. This reliance introduces high latency which can compromise safety:**
- A **100ms delay** results in a **20cm stopping distance** for AMRs moving at **2m/s**.
- This leads to **less efficient AMR operations**.
- The **public's trust and acceptance** in AMR solutions may also be **eroded**.

> **Figure:** "20cm": the gap between a robot's Ideal Stop (w/o delay) and its Actual Stop (100ms delay), with a pedestrian in the gap. The late stop is caused by an "Outdated Command".

**Source:** A. Baxi et al., "Towards Factory-Scale Edge Robotic Systems: Challenges and Research Directions," in IEEE Internet Things Mag., vol. 5, no. 3, pp. 26-31, Sept. 2022.

### The approach (Slide 30)

**Computation offloading is a step towards addressing AMR deployment challenges**

**Key Idea**
- Leverage **edge intelligence** to **dynamically offload AI inference tasks** to edge servers over 5G and Wi-Fi connectivity.
- Dynamic offloading decisions are **driven by measurement of end-to-end latency** to all destination servers.

**Key Benefits**
- **Complex Edge-Based AI Capabilities:** Orchestrating complex AI inference tasks with minimal on-device AI reliance.
- **Dual-Link Ubiquitous Connectivity:** Robust connectivity is maintained when AMRs across indoor and outdoor areas.

> **Figure:** A photo of an AMR carrying boxes in a warehouse, plus the architecture below.

```mermaid
flowchart LR
    AMR[AMRs] -->|Delay-Sensitive Perception and Sensing| ES["AI Orchestration (Edge Server)"]
    ES -->|Orchestration and Coordination| AMR
    IOT[IoT Sensors] -->|Timely Sensor Update Transmissions| ES
    CL[Cloud-based AI Orchestration] -->|Non Time-Critical Inference| ES
```

### Lab trials (Slide 31)

**Lab trials in FCTLab featuring live video analytics with edge-based AI models**
- **Real-Time Processing** - Video frames are **dynamically offloaded from the robot to edge and cloud servers** for instantaneous inference.
- **Overcoming AMR Hardware Limits** – Achieving **low-latency high-performance perception** with **minimal** on-device AI reliance.
- **Next Steps** - Live testbed trials involving continuous video streams from **active robots are currently in the works**.

> **Figure:** Still from the video: a control dashboard beside a small wheeled robot facing a bottle on the floor.
>
> - **3 Manual Control (Press & Hold):** Forward, Left, Stop, Right, Backward. "Press and hold to move. Release to stop. Manual movement uses LiDAR safety."
> - **4 Edge / Cloud Offloading:**
>
> | Field | Value |
> |---|---|
> | T_edge | 201.074 ms |
> | T_cloud | 241.074 ms |
> | Selected Server | edge |
> | Reason | Decision based on lower latency |
>
> - **System Status:** Last Command: 10 STOP

---

## Scenario Challenge: Mobile Gaming Offloading (Slides 32–33)

**Scenario**
- You are designing a competitive, real-time multiplayer mobile game.

**Challenge: Devise an offloading strategy to meet the real-time requirements of the game with multiple players.**
- Which offloading strategies will you adopt for the game and why?
  1. Binary Offloading?
  2. Partial Offloading?

*Instructions: Type the answer in the chat*

**Answer: Both strategies are acceptable, depending on**
1. Task complexity, i.e., can tasks be decoupled?
2. Energy consumption acceptable on the mobile device

> **Figure:** Multiplayer mobile game with real-time requirements. Binary Offloading? Phones send the whole task to the edge server. Partial Offloading? The task is split and only part goes to the server. "Why? Answer in chat."

---

## Computation Offloading: Opportunities (Slide 34)

**Challenge - Mobile devices have limited battery and processing power.**
- **Opportunity:** Offloading enables powerful applications on lightweight, energy-efficient devices.

**Challenge: A single type of processor (like a phone's CPU) isn't good at everything.**
- **Opportunity:** Offloading allows us to use specialized hardware at the edge, e.g., GPUs, that are optimized for specific tasks.

**Challenge: Upgrading the hardware of millions of deployed IoT devices is impossible.**
- **Opportunity:** Offloading allows us to upgrade capabilities on the server side, avoiding the need to upgrade IoT devices.

> **Figure:** Challenge → Opportunity pairs: Limited battery and processing → Powerful apps, light devices; One processor not good at everything → Specialised edge GPUs; Millions of deployed IoT devices → Upgrade server side.

---

# Part 4: Synergy & Future Opportunities

## The Power Couple: Caching + Offloading (Slide 35)

**Combining Edge Caching and Computation Offloading leads to transformative solutions.**
- **Synergy** - Caching the necessary data and models at the edge makes the offloaded computation faster and highly efficient.

**Instead of just offloading a task**
- We are offloading tasks to a server that is already primed with everything it needs to execute that task instantly.

> **Figure:** Venn diagram: Edge Caching and Computation Offloading overlap at "Power Couple – Real-Time Edge Analytics".

---

## Use Case: Offloading with a Cached ML Model (Slide 36)

**Scenario**
- A traffic camera offloads a video frame to an edge server to identify the license plate.

**Without Caching**
- The edge server receives the frame and downloads a large (e.g., 500MB) license plate recognition model from the central cloud.

**With Caching (The Synergy)**
- With the model already cached at the edge, the camera offloads the video frame for instant analysis.
- Total time is **reduced from seconds to milliseconds**.

> **Figure:** Without Caching: Traffic camera → Video frame → Edge server ← Download 500MB model from cloud (seconds). With Caching: Traffic camera → Video frame → Model already cached → Instant analysis (milliseconds).

---

## Use Case: Cache-Aware Offloading with Small ViT for EAs (Slides 37–39)

**Use Case Objective**
- To develop a Semantic-Assisted Cache-Aware Offloading algorithm for embodied agents (EAs), i.e., robots, for low-latency inference services.
- Algorithm was developed within an ITP project by a team of **Year 1 CEG students**.

**Key Idea – Semantic-Assisted Cache-Aware Offloading for EAs**
- Embeddings are cached on EAs alongside their dynamic, contextualized inference responses to ensure the EA receives actionable and context-aware intelligence
- Dynamically offloads heavy computational burdens to edge and cloud servers

*Abbreviations: EA – Embodied Agent; BS – Base Station; CS – Cloud Server; FM – Foundation Model*

> **Figure (slide 37):** EA with Embedding Model → Semantic Information → BS-*n* with FM-*n* → Wired Backhaul → CS-*c* with FM-*c*.

**Results (Slide 38)**
- Experiments by the team **demonstrated object recognition capabilities** for the EA.
  - Semantic extraction is performed with a **lightweight FM on the robot**.
  - Reaction time of robot is **greatly reduced** as **raw images are not used** for inference.
- The team also demonstrated **autonomous navigation capabilities** enabled via semantic-assisted cache-aware offloading for EAs

> **Figure (slide 38):** Left: three overhead photos of the robot approaching a bottle from different angles, with a green line from robot to target. Right: the navigation course built from cardboard walls, labelled Start Point, Yahboom Bot, Can, and Target Bottle.

> **Figure (slide 39, video still, no slide text):** A "Mission Console" dashboard: "Real-time telemetry, video, and command surface for the cloud robot fleet".
>
> - **Header:** Dashboard and Controller tabs; Connection: CONNECTED; Latency: 0 ms; keyboard controls for Movement (W A S D), E-Stop (X), Camera (arrow keys), Center Camera (C).
> - **Live video feed:** the robot's view down the walled course, with a red can ahead.
> - **YOLO model panel:** Top detection: person, 69.7% confidence. Detections: 1. person 69.7%, 2. person 41.9%. Threshold 25%, YOLOv8 live feed, top 2.
> - **Mission test bench:** Network type Wi-Fi; Stop target `target_bottle`; Stop similarity 70%; Detection mode YOLO (active) or Cache Aware (selectable); Elapsed (Raspberry Pi clock) 0.00 seconds; Start button. In YOLO mode, the dashboard stops when a bottle is detected at or above the stop similarity (70%).
>
> | Run | Mission Time | Mode | Stopped By | Detection Confidence | Object Distance (centimeters) | Network |
> |---|---|---|---|---|---|---|
> | 1 | 15.98 | YOLO | YOLO Stop | 77.70 percent | 44 | Wi-Fi |
> | 2 | 18.12 | YOLO | YOLO Stop | 76.30 percent | 36 | Wi-Fi |

> **Note:** The small text in the slide 39 still is blurry, so treat its figures as best readings.

---

## Example Architecture for FM Deployment at the Edge (Slides 40–41)

*Abbreviations: AMR – Autonomous Mobile Robot; LM – Language Model*

```mermaid
flowchart LR
    IOT[IoT Sensors] <-->|Sensor Update Transmissions| NET[IoT Network]
    AMR[AMRs with Lightweight AI Models] <-->|Orchestration and Coordination| NET
    NET <-->|Delay-Sensitive Perception and Sensing| EDGE[Lightweight LM on Edge Servers with Cache]
    EDGE <-->|Non Time-Critical or Complex Inference| CLOUD[Large LM on Cloud Servers]
```

**What it enables (Slide 40)**
- Edge computing with **computation offloading and edge caching** can enable
  - **AI-assisted** orchestration and coordination
  - **Timely transmission** of FM sensor updates to trigger AMR operations
  - **Time-critical inference for AMRs** are handled via **local lightweight AI models** or **lightweight LMs on edge servers**
  - **Non time-critical inference tasks** can be sent to cloud-hosted LM models for complex tasks.
- Example architecture can be modified to suite IoT use cases which require edge intelligence for low-latency inferences.

**Example Configurations (Slide 41)**
- Deploying lightweight embedding models at edge servers or AMRs to handle specific tasks, e.g., Google' EmbeddingGemma.
- Deploying lightweight LMs at edge servers or AMRs, e.g., Google's Gemma with 270M parameters.
- Combine lightweight AI models, e.g., YOLO, on AMRs with lightweight vision transformers, e.g., OpenAI's ViT, on edge servers.
- Incorporating simple RAG processes at edge servers or AMRs. Here, vector databases may not even be necessary!
- Migrate some/all inference from the AMRs to edge or cloud servers via computation offloading or caching.

**Important Notes (Slide 41)**
- LM deployments require deliberate design choices which balances tradeoffs between performance and running costs
- Do not jump on the LM bandwagon simply for the hype, be prepared to justify why LMs are required.
- If you are implementing this for your project, be prepared to justify all design choices, e.g., choice of lightweight AI models.
- There exists many creative ways to enable LM-empowered use cases, including for AMRs.

---

## The Edge-Cloud Spectrum: A Balanced Approach (Slide 42)

**The key takeaway is that the choice is not "edge vs. cloud".**
- It's about using the entire spectrum of resources intelligently, i.e., **"edge and cloud"**.

**Cloud – Best for heavy, non-real-time tasks.**
- Training massive AI models.
- Archiving and analyzing large historical datasets.

**Edge – Best for real-time, context-aware tasks.**
- Running AI inference on live data.
- Filtering and aggregating data before sending it to the cloud.

**Device – Best for user interaction and data capture.**

> **Figure:** "Edge and cloud" spectrum from left to right: Device (user interaction and data capture) → Edge (real-time, context-aware; AI inference on live data, filter and aggregate) → Cloud (heavy, non-real-time tasks; train massive AI models, archive historical data).

---

## Future Opportunity: On-Device Large Language Models (LLMs) (Slide 43)

**What if your phone's assistant could be powerful, private, and work offline?**
- On-Device LLMs are making this a reality.

**How it Works**
- LLMs (like those in the cloud) are compressed into smaller, highly efficient models.
- These compact models run directly on the processors of edge devices (e.g., smartphones, cars).
- This enables powerful AI without a constant internet connection.

**Applications**
- Real-time translation, on-device summarization, and intelligent, context-aware assistants.

> **Figure:** Cloud LLM (powerful) → Compressed model → Smartphone and Car (works offline, private) → Real-time translation, On-device summarization, Context-aware assistant.

---

## Summary (Slide 44)

**Recap of Important Points**
- ✓ Edge Analytics provides instant insights by processing data at its source.
- ✓ Edge Caching ensures data proximity for faster, more resilient analytics.
- ✓ Computation Offloading enables powerful apps on any device by moving tasks to the optimal location.
- ✓ The synergy of caching and offloading is key to creating efficient, real-time systems.
- ✓ The future is a balanced edge-cloud architecture, with new tech like on-device LLMs enhancing performance.

**Reference Textbooks**
- Ding et al., "Mobile Edge Computing and Communications: Driving Forces, Technology Foundation, and Application Areas", John Wiley & Sons, 2025.
- Lanyu Xi and Weisong Shi, "Edge Computing - Systems and Applications", John Wiley & Sons, 2025.
- Yan Zhang, "Mobile Edge Computing", Simula SpringerBriefs on Computing, 2022.

**References**
- T. Z. H. Ernest and A. S. Madhukumar, "Peak Age of Information Analysis of Status Update Strategies in Cache-Enabled IIoT Networks," in IEEE Internet of Things Journal, vol. 12, no. 3, pp. 3028-3042, Feb. 2025.
- T. Z. H. Ernest and A. S. Madhukumar, "Timeliness-Aware Computation Offloading Strategies for IIoT Networks," in IEEE Transactions on Network Science and Engineering (Early Access), 2025.

**Image References**
- Gemini (Google)

---

*Slide 45: Thank You. @SingaporeTech | Singapore Institute of Technology | SingaporeTech.edu.sg*
