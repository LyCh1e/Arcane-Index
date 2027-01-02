# INF2009 Edge Computing and Analytics - Introduction to Edge Computing

- **Week:** 1 (Rev 2)
- **Lecturer:** Asst Prof. Tan Zheng Hui Ernest
- **Module:** INF2009 – Edge Computing and Analytics
- **Term:** AY26/27 Trimester 2
- **Institution:** Singapore Institute of Technology (SIT)

*Slide numbers are in brackets. "Figure" blocks describe the pictures and diagrams on the slides.*

---

## Lecture Agenda and Objectives (Slide 2)

**Agenda**
- What is Edge Computing & Why Does It Matter?
- Core Concepts and Architecture
- Edge vs. Cloud: A Partnership
- Real-World Applications
- Opportunities and the Future of the Edge

**By the end of this lecture, you will be able to:**
- Define edge computing and its significance.
- Describe its key characteristics and architecture.
- Differentiate between edge and cloud computing.
- Identify real-world applications and use cases.

> **Figure:** Roadmap: What is edge computing? → Core concepts and architecture → Edge vs. cloud → Real-world applications → Opportunities and the future → finish flag. Beneath it, the four outcomes: Define and explain significance; Describe architecture; Differentiate edge and cloud; Identify use cases.

---

## Why Now? The Rise of the Internet of Things (IoT) (Slide 3)

**What is the IoT?**
- A network of physical objects embedded with sensors and software to connect and exchange data over the internet.
  - Think smart homes, connected cars, and industrial sensors.

**The IoT is Exploding**
- IoT applications are now available in industry, with up to 29 billion devices expected by 2030.

**A Tsunami of Data**
- This massive network of IoT devices creates a constant stream of data.
- This isn't just about volume; it's about Velocity (speed) and Variety (complexity).
- The fundamental driver for edge computing is this massive amount of data.
- The question is, can the cloud handle it all in real-time?

> **Figure:** Smart home, connected car and industrial sensor feed a "constant data stream" (Volume, Velocity (speed), Variety (complexity)) into a cloud marked "?", captioned "Can the cloud handle it?" A gauge reads "29 billion devices by 2030".

---

## The Cloud's Physical Limits (Slide 4)

**Sending all raw data to a distant cloud for processing is becoming:**
- **Slow:** Limited by the speed of light over long distances.
- **Expensive:** High computation costs, e.g., APIs with per usage charging.
- **Unreliable:** Operations halt if the internet connection is lost.

**The cloud is powerful, but it has physical limitations.**
- For applications that need instant responses, the delay is simply too long.

> **Figure:** Three panels: "Slow: speed of light" (raw data travelling to a distant cloud), "Expensive: pay per use" (coins and a meter), "Unreliable: connection lost" (broken link to the cloud). A bar below runs from "Instant response needed" to "Delay too long".

---

## The Solution: Processing at the Source with Edge Computing (Slide 5)

**Definition:**
- Edge Computing is a distributed computing paradigm that brings computation and data storage closer to data sources.
- It's an extension of the cloud and it is **not meant to replace the notion of cloud computing**!

**Key Idea is to Decentralize**
- We place small, powerful computers, i.e., edge nodes, near devices to handle immediate processing.

> **Figure:** Left: a centralized cloud connected directly to devices. An arrow labelled "Decentralize" leads to the right: each device has its own nearby edge node (computation near data sources, immediate processing), with dashed links up to the cloud. Caption: "Extension of the cloud. Not a replacement".

---

## The Next Logical Step (Slide 6)

**This isn't a new idea**
- A natural evolution in computing.

**We've swung between centralized and decentralized models before.**
- Edge computing is the modern, distributed response to the limitations of a purely centralized cloud.

> **Figure:** "Swinging between models": a wave moving Centralized → Decentralized → Centralized again → Edge computing (modern distributed response). Labels: "Not a new idea", "Natural evolution".

---

## The Need for Speed: Low Latency (Slide 7)

**By processing data locally, the round-trip delay is minimized**
- This is the most critical benefit for real-time applications.
- Example: An autonomous car cannot wait 200ms for a cloud server to tell it to brake.

**For robotics, AR/VR, and autonomous systems:**
- Near-instantaneous response is a matter of safety and functionality.

> **Figure:** Top: autonomous car ↔ cloud, "Cloud round trip: 200 ms". Bottom: autonomous car ↔ local edge processing, "Edge: minimal delay" → "Brake now!". This extends to robotics and AR/VR under "Safety and functionality".

---

## Saving the Network: Bandwidth Conservation (Slide 8)

**Edge computing reduces network traffic by filtering and processing data locally.**
- Example: A security camera streaming 4K video 24/7 consumes huge bandwidth.
- An edge-enabled camera analyzes the video and only sends a small alert and a 10-second clip when it detects motion.

**Sending less data means**
- Lower operational costs, e.g., API or storage charges.
- Less congestion for everyone else on the network.

> **Figure:** Path 1: camera → 4K video 24/7 → huge bandwidth → cloud. Path 2: camera → edge analyzes video → motion detected → alert + 10-second clip → cloud. Results: lower operational costs, less congestion.

---

## Being Local: Proximity and Reliability (Slide 9)

**Edge nodes are physically close to users**
- Enabling location-aware services.

**Crucially, local processing enhances reliability.**
- Operations can continue even if the connection to the internet or cloud is lost.

**Proximity allows for context.**
- An edge node in a retail store knows about that store's environment.
- Operating autonomously, critical systems (like a factory safety monitor) don't depend on an external network.

> **Figure:** Three panels: (1) "Physically close to users": a retail store edge node that knows its environment. (2) "Autonomous operation": a factory safety monitor whose operations continue when the internet or cloud is lost. (3) "Location-aware services": an edge node serving phones, maps, shops and homes around it.

---

## Architecture (Slides 10–12)

> **Figure (shown on all three slides):** Three stacked layers.
>
> | Layer (top to bottom) | AI models | Pictured |
> |---|---|---|
> | Cloud Layer | Powerful AI Models | Cloud servers |
> | Edge Layer | Lightweight AI Models | Gateway, edge server, AI chip |
> | Device Layer | – | Camera, mobile robot, drone, connected car, robotic arm, smart speaker |

### The Device Layer (Slide 10)

**This is the source of the data**
- It includes sensors, actuators, smartphones, and IoT devices.
- They are often resource-constrained (limited power, CPU).
- These devices are excellent at sensing the world but often lack the power to do complex analysis on their own.

### The Edge Layer (Slide 11)

**The heart of the system.**
- A distributed layer of compute nodes that perform the initial data processing with lightweight AI models.
- Examples: On-Premises Edge (a server in a factory), Network Edge (a 5G base station), Data Center Edge.

**This is where the magic happens.**
- The edge layer is not one single thing.
- It can be a gateway in your home, a server in a store, or even part of a 5G network.

### The Cloud Layer (Slide 12)

**The centralized "heavy lifter."**
- It's used for large-scale data storage, training powerful AI models, and complex analytics that aren't time-sensitive.

**The cloud doesn't go away.**
- It just gets a new, more focused job - handling the massive, long-term tasks that the edge isn't built for.

---

## The Hybrid Model: Best of Both Worlds (Slide 13)

**Edge handles:**
- What needs to happen fast? Real-time processing, immediate actions, data filtering.

**Cloud handles:**
- What needs intensive processing? Large-scale storage, complex analytics, training AI models.

**The future of computing is this hybrid (optimal) model.**
- The edge and cloud work in partnership, each playing to its strengths to create a system that is both fast and powerful.

> **Figure:** Venn diagram: Edge Computing (Real-Time Processing) and Cloud Computing (Intensive Processing) overlap in the "Hybrid (Optimal) Model".

---

## Case Study - The Smart Retail Experience (Slides 14–18)

### Scenario (Slide 14)
- A customer with a store's loyalty app enters a supermarket.
- The system uses in-store cameras and sensors to detect which aisle they are in.
- The goal is to instantly send them a personalized promotion for a product they are looking at.

> **Figure (shown on slides 14–18):** Loyalty app → Enters supermarket → Cameras and sensors → Detect aisle (marked "?") → Product being viewed → Personalized promotion → Instant delivery.

### Question 1 (Slides 15–16)

**In the smart retail system, which architectural layer is responsible for analyzing the customer's immediate location from in-store sensors and triggering the coupon?**

- A) The Device Layer (the customer's smartphone).
- B) The Edge Layer (the in-store server).
- C) The Cloud Layer (the retail chain's central data center).
- D) The Network Layer (the store's Wi-Fi router).

*Instructions: Type the answer in the chat*

**Answer: B) The Edge Layer (the in-store server).**

### Question 2 (Slides 17–18)

**What is the primary advantage of using an in-store edge server to send a real-time promotion?**

- A) To process the customer's location with minimal latency, and preferences on customer device, before delivering the offer.
- B) To process the customer's location and preferences with minimal latency before delivering the offer.
- C) To process the customer's location with minimal latency before delivering the offer.
- D) To process the customer's preferences with minimal latency, and location on customer device, before delivering the offer.

*Instructions: Type the answer in the chat*

**Answer: B) To process the customer's location and preferences with minimal latency before delivering the offer.**

---

## Where is the Edge Today? (Slide 19)

**Now let's move from theory to practice.**
- Edge computing isn't just a concept; it's already being deployed across major industries.

> **Figure:** Theory → Practice ("Already deployed"), with an edge node in each of: Manufacturing, Vehicles, Smart cities, Retail, Healthcare.

---

## Smart Manufacturing: Predictive Maintenance (Slide 20)

**Use Case: Predictive Maintenance.**
- Sensors on machines analyze vibrations in real-time.
- The local edge server detects anomalies and predicts a failure before it happens, alerting maintenance.

**In a factory, unplanned downtime can cost millions.**
- By analyzing data at the edge, you can fix a machine before it breaks.

> **Figure:** Machine sensors → Real-time vibration → Local edge server → Anomaly detected → Failure predicted → Alert maintenance. From "Failure predicted", a second branch: Fix before it breaks → unplanned downtime avoided.

---

## Smart Manufacturing: Quality Control (Slide 21)

**Use Case: Real-Time Product Inspection.**
- A high-speed camera inspects products on an assembly line.
- An edge node processes the video feed and instantly identifies a defect, triggering a robotic arm to remove the faulty product.
- Already being employed in the industry for fast moving consumer goods, e.g., SK-II bottles.

**You can't send thousands of high-res images per second to the cloud for inspection.**
- The decision must made on-site in milliseconds.

Source: <https://www.straitstimes.com/business/companies-markets/automated-system-to-cast-an-ai-on-sk-ii-bottles>

> **Figure:** High-speed camera over an assembly line → edge node (on-site decision in milliseconds) → defect identified → robotic arm removes product. The stream of "thousands of images per second" is not sent to the cloud. Beside it, a photo of SK-II bottles on a production line.

---

## Autonomous Vehicles: Cars That Think for Themselves (Slide 22)

**Use Case: Autonomous Driving**
- A self-driving car is a moving data center.
- Its powerful onboard computer is the primary edge node, processing gigabytes of sensor data per minute to make safety-critical driving decisions.
- This local processing is critical for safety with no room for high latency.
- Roadside Units (RSUs) can act as other edge nodes, pre-processing traffic data and sending alerts to the car, giving it information beyond what its own sensors can see.

> **Figure:** "Moving data center": gigabytes of sensor data per minute enter the onboard computer (primary edge node), which outputs safety-critical decisions. A roadside unit (RSU) sends traffic alerts about a vehicle around a bend, beyond the car's sensors. The link to the cloud is shown with a clock (delay).

---

## Smart Cities: Making Urban Spaces Smarter (Slide 23)

**Use Case: Intelligent Traffic Management.**
- Edge nodes in traffic lights analyze video feeds to optimize traffic flow, reduce congestion, and give priority to emergency vehicles.
- By making decisions locally at each intersection, traffic systems can become more fluid and responsive.

> **Figure:** Video feed → traffic light edge node (analyze locally) → optimize traffic flow / reduce congestion / emergency vehicle priority. Several linked intersections: "Decision at each intersection".

---

## Smart Retail: The Personalized Shopping Experience (Slide 24)

**Use Case: Real-Time Inventory Tracking**
- In-store cameras and sensors analyze foot traffic and shelf inventory.
- An edge server can trigger real-time promotions to a shopper's phone or automatically alert staff to restock empty shelves.
- This allows brick-and-mortar stores to compete with online retailers by offering dynamic, personalized experiences.

> **Figure:** Cameras and sensors (foot traffic, shelf inventory) → edge server → real-time promotion to the shopper's phone, and restock alert → dynamic personalized experience (physical store alongside online store).

---

## Healthcare: Real-Time Patient Care (Slide 25)

**Use Cases: Remote Health Alerts & AR-Assisted Surgery.**
- A wearable device detects a fall and a home gateway (the edge) analyzes the data and sends an immediate alert.
- In the operating room, a local edge server processes massive imaging data from a surgeon's AR headset in real-time.

**In healthcare, every second matters.**
- Edge computing enables faster responses in emergencies and powers next-generation medical procedures.

> **Figure:** Remote health alerts: Wearable detects fall → Home gateway (edge) → Immediate alert. AR-assisted surgery: AR headset → Massive imaging data → Local edge server. Caption: "Every second matters".

---

## Hands-On Demo: Edge Computing Explorer (Slide 26)

**To see these concepts in practice, you can run the following web application**
- **Edge Computing Explorer**
  - <https://xsite.singaporetech.edu.sg/content/enforced/225610-SIT-2620-INF2009/Untitled.html?ou=225610&d2l_body_type=3>
- Open in new window to launch the web application

> **Figure:** Screenshot of the xSiTe page "Web Application - Edge Analytics Learning Lab INF2009 Week 1 Lab" (Table of Contents › Web Applications), with the expand / open-in-new-window icon boxed in red. The app is titled "Interactive Learning: Introduction to Edge Computing (INF2009 Week 1 Lecture)" and has five tabs: 1. Define, 2. Describe, 3. Differentiate, 4. Identify, 5. Architect.

---

## Opportunity: Orchestration at Scale (Slide 27)

**Massive opportunity for new software platforms to manage millions of distributed devices**
- We can build intelligent orchestration tools that automate deployment, monitoring, and updates across a global fleet.

**While managing a global fleet is hard, it's also a huge business and engineering opportunity.**
- The companies that solve this problem will define the future of distributed systems.

> **Figure:** "Future of distributed systems": an orchestration platform sends automated deployment, monitoring and updates to millions of distributed devices (global fleet, shown on a world map) → business and engineering opportunity.

---

## Opportunity: A New Ecosystem of Devices (Slide 28)

**Interoperability:**
- The diversity of devices creates an opportunity to develop open standards and platforms that allow hardware from any vendor to work together seamlessly.

**Resource Optimization:**
- The constraints of edge devices drive innovation in software efficiency.
- This is a chance to create ultra-lightweight software services and highly optimized code.

> **Figure:** Interoperability: hardware from any vendor plugs into open standards and platforms and works together seamlessly. Resource optimization: edge device constraints → ultra-lightweight services → optimized code.

---

## What's Next? (1/2) - Edge AI (Slide 29)

**This is the biggest trend.**
- Instead of just filtering data, edge devices will run lightweight AI and machine learning models (inference) locally.
- This enables faster responses without needing the cloud for every decision.

**This moves us from simple data processing to true "Edge Intelligence."**
- Your camera won't just see a face; it will recognize who it is, on the device itself.

> **Figure:** Filtering data → Local inference (lightweight AI models, no cloud for every decision) → Recognizes on the device (Edge Intelligence). An arrow underneath reads "Faster responses".

---

## What's Next? (2/2) - 5G and Beyond (Slide 30)

**5G Integration:**
- 5G networks with ultra-low latency and high reliability are the backbone for advanced edge applications.

**New Paradigms:**
- The combination of 5G networks and edge computing will unlock applications which enable inter-cloud collaborations.

> **Figure:** A 5G network (ultra-low latency, high reliability; "Backbone for edge applications") connects edge nodes serving a phone, an IoT device and a laptop. The edge nodes link to Cloud A and Cloud B, which are joined by "Inter-cloud collaboration".

---

## Summary (Slide 31)

**Recap of Important Points**
- ✓ Edge computing moves processing closer to the data source.
- ✓ It solves the cloud's latency and bandwidth limitations.
- ✓ It complements the cloud, creating a powerful hybrid model.
- ✓ It is the key enabler for real-time applications like IoT and autonomous systems.
- ✓ It works with the cloud to create a more powerful and responsive computing ecosystem.

---

## References (Slide 32)

**Reference Textbooks**
- Ding et al., "Mobile Edge Computing and Communications: Driving Forces, Technology Foundation, and Application Areas", John Wiley & Sons, 2025.
- Lanyu Xi and Weisong Shi, "Edge Computing - Systems and Applications", John Wiley & Sons, 2025.
- Yan Zhang, "Mobile Edge Computing", Simula SpringerBriefs on Computing, 2022.

---

*Slide 33: Thank You. @SingaporeTech | Singapore Institute of Technology | SingaporeTech.edu.sg*
