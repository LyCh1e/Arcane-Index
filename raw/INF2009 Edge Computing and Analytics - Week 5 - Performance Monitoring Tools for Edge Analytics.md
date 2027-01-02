# INF2009 Edge Computing and Analytics - Performance Monitoring Tools for Edge Analytics

- **Week:** 5 (Rev 2.1)
- **Lecturer:** Asst Prof. Tan Zheng Hui Ernest
- **Module:** INF2009 – Edge Computing and Analytics
- **Term:** AY26/27 Trimester 2
- **Institution:** Singapore Institute of Technology (SIT)

*Slide numbers are in brackets. "Figure" blocks describe the pictures and diagrams on the slides. "Note" blocks are not from the slides; they flag points to check.*

---

## Lecture Agenda and Objectives (Slide 2)

**Agenda**
- Introduction: The "Why" and "What" of performance monitoring for edge analytics.
- Communications Latency: Programmatically measuring network delays.
- Computing Latency: Profiling code to find and fix bottlenecks.
- Energy Consumption: Tracking the power footprint of your applications.
- Synthesis: The Performance Triangle and making smart trade-offs.

**By the end of this lecture, you will be able to:**
- Define and grasp the importance of performance monitoring for edge analytics.
- Identify and select the right Python frameworks for monitoring latency and energy.
- Apply these monitoring tools to real-world edge computing use cases.

---

# Part 1: Introduction

## The Critical Need for Performance Monitoring (Slide 3)

**Scenario**
- An autonomous vehicle's camera detects an obstacle.
- The system has milliseconds to identify it, calculate a new path, and act.

**What if**
- Network is slow? (Communications Latency) -> Delayed data from other cars or roadside sensors.
- Onboard computer is overloaded? (Computing Latency) -> Slow analysis of the camera feed.
- Battery drains too fast? (Energy Consumption) -> Mission-critical failure.

**Edge computing can overcome these problems**
- but it requires proper performance monitoring tools.

> **Figure:** Camera detects obstacle (milliseconds to act) → three risks: Network is slow (communications latency), Onboard computer overloaded (computing latency), Battery drains fast (energy consumption) → all addressed by "Edge computing + monitoring tools".

---

## Opportunity: Optimizing for Resource Constraints (Slide 4)

**Edge computing presents an opportunity to optimise the following:**

- **Communications Latency**
  - The time for data to travel between an edge device and a server.
  - Critical for real-time applications like AR/VR and V2X communication.
- **Computing Latency**
  - The time an edge device takes to run a task, e.g., AI inference.
  - Optimizing this leads to ultra-responsive edge analytics applications.
- **Energy Consumption**
  - The power used by an edge device.
  - Mastering this leads to long-lasting IoT devices.

**Our Goal** - Building highly efficient and reliable edge analytics applications via software frameworks.

> **Figure:** Communications latency (device to server travel time), Computing latency (run a task, e.g. AI inference) and Energy consumption (power used by device, long-lasting IoT devices) all lead to "Efficient, reliable edge analytics".

---

# Part 2: Communications Latency

## Communications Latency: The Network Bottleneck (Slide 5)

**Communications latency is about reliability (are packets dropped?) and jitter (is the delay consistent?).**

- **Key Components of Latency:**
  - **Transmission Delay:** Time to push all the packet's bits onto the link.
  - **Queuing Delay:** Time spent waiting in router queues.
  - **Processing Delay:** Time for a router to process the packet header.
- **Use Case:** A connected vehicle sending a safety warning to other vehicles require ultra-low latency to be effective.

> **Figure:** Vehicle → Safety warning → Router queue → Processor → Vehicle, over a bar split into transmission delay, queuing delay and processing delay. Gauges: "Reliability: dropped packets?" and "Jitter: consistent delay?". Caption: "Ultra-low latency needed".

---

## ping3 for Simple RTT Measurement (Slide 6)

**Purpose**
- ping3 is a simple, cross-platform Python library for measuring Round-Trip Time (RTT)

**How it Works**
- It sends an ICMP "echo request" and waits for the "echo reply," measuring the total time taken.

**Why it's useful for Edge Analytics**
- Quickly verify if an edge node is reachable and get a baseline for network latency without complex setup.

> **Figure:** Python script (ping3, no complex setup) → ICMP echo request → Edge node → ICMP echo reply → Python script. The full loop is the Round-Trip Time (RTT). Results: Node reachable? and Baseline network latency.

### Live Demo: ping3 (Slide 7)

**To see this concept in practice, you can run the interactive Google Colab notebook**
- **ping3**
  - <https://colab.research.google.com/drive/155FB9QRzWsyNOt7Q9em4MYMO608V2BTC?usp=sharing>
  - Measure the latency to a server.

---

## Scapy for Granular Packet Analysis (Slide 8)

**Purpose**
- Scapy is a powerful packet manipulation library to build any packet (ICMP, TCP, UDP) from scratch.

**Why it's powerful for Edge Analytics**
- Measure latency for specific protocols (e.g., "What's the UDP latency for my real-time sensor stream?").
- Measure one-way latency by timestamping packets.
- Diagnose network issues beyond simple connectivity.

> **Figure:** Scapy builds ICMP, TCP or UDP packets from scratch. One-way latency is measured between "Timestamp at send" and "Timestamp at receive" (UDP latency of sensor stream). A magnifying glass over a packet: "Diagnose beyond connectivity".

### Live Demo: Scapy (Slide 9)

**To see this concept in practice, you can run the interactive Google Colab notebook**
- **Scapy**
  - <https://colab.research.google.com/drive/11LJMCaQ9HSfuF7dazUN0zVa7SkjAaXbW?usp=sharing>
  - Measure RTT to a public server (8.8.8.8) with more control than ping3.

---

## Choosing the Right Tool (Slide 10)

**When to use ping3**
- For quick, simple health checks.
- When you just need a basic RTT value.
- In scripts where you don't want the complexity of packet crafting.

**When to use Scapy**
- When you need to measure latency for specific protocols (TCP, UDP).
- For advanced network diagnostics.
- When you need to measure one-way delay or other granular metrics.

**Application to Connected Vehicle Use Case**
- An engineer would use Scapy to send UDP packets mimicking the vehicle's safety alert data to the RSU.
- This would measure the actual protocol latency for critical safety messages.

> **Figure:** ping3 (quick health checks, basic RTT value, no packet crafting) beside Scapy (TCP / UDP latency, advanced diagnostics, one-way delay). Below: vehicle UDP safety alerts → Roadside unit (RSU).

---

# Part 3: Computing Latency

## Computing Latency: The Processing Bottleneck (Slide 11)

**Once data arrives at the edge device, it must be processed. The time this takes is the computing latency.**

- **Key Factors Influencing Computing Latency**
  - **Algorithm Complexity:** An O(n²) algorithm will always be slower than an algorithm with O(n log n).
  - **Hardware:** The capabilities of the CPU, GPU, or specialized AI accelerators (TPUs, NPUs).
  - **Software Optimization:** How well the code is written and compiled for the target hardware.
- **Use Case**
  - A smart camera must run an object detection model on a **30 FPS video stream**.
  - This means the computing latency for each frame **must be less than 33 milliseconds**.

> **Figure:** Data arrives at edge → Object detection model → Under 33 ms per frame, for a 30 FPS video stream. Three influences feed the edge device: Algorithm complexity (O(n²) vs O(n log n) curves), Hardware (CPU, GPU, TPU, NPU), Software optimization.

> **Note:** "Always" holds for large enough inputs. For small n, constant factors can make an O(n²) algorithm the faster one.

---

## time.perf_counter() for Overall Execution Time (Slide 12)

**Purpose**
- This is our fundamental tool for measuring the wall-clock time of a specific block of code.
- It gives you the "total time spent."

**Why it's useful for Edge Analytics**
- Provides a high-level, accurate measurement of processing time for a function or task.
- It answers the question: "Is this function fast enough to meet my real-time deadline?"

**Code shown on the slide** (the slide marks the `start` line "Start" and the `end` line "Stop")

```python
import time

def complex_computation(data):
    # Simulate a heavy analytics task
    result = sum([x**2 for x in range(data)])
    return result

start = time.perf_counter()
complex_computation(1000000)
end = time.perf_counter()

print(f"Computing latency: {(end - start) * 1000:.2f} ms")
```

### Live Demo: time.perf_counter() (Slide 13)

**To see this concept in practice, you can run the interactive Google Colab notebook**
- **time.perf_counter()**
  - <https://colab.research.google.com/drive/1mrDkzg2ygmohd7ddkuNYbEhAy8da0WOb?usp=sharing>
  - Measure the execution time of a simulated heavy analytics task.

---

## timeit for Small Code Snippets (Slide 14)

**Purpose**
- timeit provides a simple way to time small bits of Python code.

**How it Works**
- It analyzes Python code while avoiding common traps, e.g., garbage collection, for measuring execution times.
- Provides a programmatic way to repeat executions of the main Python code for average execution time measurements.

**Why it's useful for Edge Analytics**
- Can be used when comparing code performance, benchmarking and optimization.

**Code shown on the slide**

```python
import timeit
from math import sqrt

def example():
    a = [sqrt(x) for x in range(100)]

print(timeit.timeit(example, number=10000))
```

Source: <https://docs.python.org/3/library/timeit.html#basic-examples>

> **Note:** `timeit.timeit()` returns the *total* time for all `number` runs. Divide by `number` to get the average.

---

## line_profiler for Granular Bottleneck Detection (Slide 15)

**Purpose**
- line_profiler tells you which lines inside that function are slow.

**How it Works**
- It analyzes the function line-by-line, measuring the time spent on each one.
- It has higher overhead, so you only use it on the specific "hot spot" functions you've already identified.

**Why it's useful for Edge Analytics**
- It's for deeper and focused optimization of source code.

**Example output shown on the slide** (line 23, the call to `is_prime(n)`, takes 98.5% of the time)

```text
Total time: 1.56771 s
File: ./demo_primes.py
Function: find_primes at line 19

Line #      Hits         Time  Per Hit   % Time  Line Contents
==============================================================
    19                                           @profile
    20                                           def find_primes(size):
    21         1          0.2      0.2      0.0      primes = []
    22    100001      10280.4      0.1      0.7      for n in range(size):
    23    100000    1544196.6     15.4     98.5          flag = is_prime(n)
    24    100000      11375.4      0.1      0.7          if flag:
    25      9594       1853.2      0.2      0.1              primes.append(n)
    26         1          0.1      0.1      0.0      return primes
```

Source: <https://kernprof.readthedocs.io/en/latest/>

### Live Demo: line_profiler (Slide 16)

**To see this concept in practice, you can run the interactive Google Colab notebook**
- **line_profiler**
  - <https://colab.research.google.com/drive/1miqB0u1bVh1rR1Pffh5Cg7-FOPNdZlCf?usp=sharing>

---

## cProfile for Function-Level Profiling (Slide 17)

**Purpose**
- cProfile is Python's built-in profiler.
- It tells you where the time was spent, function by function.

**Why it's useful for Edge Analytics**
- It helps you find bottlenecks in your code, which is the a critical step in any optimization effort.
- It answers the question: "Which function in my program is the slowest?"

> **Figure:** "Which function is slowest?" Python program (Function A, Function B, Function C) → cProfile (built in) → bar chart of time per function, with the longest bar flagged "Slowest function". Caption: "Find the bottleneck".

### Live Demo: cProfile (Slide 18)

**To see this concept in practice, you can run the interactive Google Colab notebook**
- **cProfile**
  - <https://colab.research.google.com/drive/1YjTcq0eVa5QFvNcWfIc59W-Qx50GH_7E?usp=sharing>
  - Profile a script with a known slow function to see how cProfile identifies it.

---

## Understanding cProfile Output (Slide 19)

**Example output shown on the slide**

```text
      214 function calls (207 primitive calls) in 0.002 seconds

Ordered by: cumulative time

ncalls  tottime  percall  cumtime  percall filename:lineno(function)
     1    0.000    0.000    0.002    0.002 {built-in method builtins.exec}
     1    0.000    0.000    0.001    0.001 <string>:1(<module>)
     1    0.000    0.000    0.001    0.001 __init__.py:250(compile)
     1    0.000    0.000    0.001    0.001 __init__.py:289(_compile)
```

**Let's break down the key columns in the cProfile report**
- **ncalls:** The number of times a function was called.
- **tottime:** The total time spent inside this function only, not including time spent in functions it called. This finds computationally heavy functions.
- **percall (tottime):** tottime / ncalls.
- **cumtime:** The cumulative time spent in this function plus all functions it called. This finds functions that are high up in the call stack and trigger slow operations.
- **percall (cumtime):** cumtime / ncalls.

**Key takeaway**
- Sorting by tottime finds functions that are slow themselves.
- Sorting by cumtime finds functions that call other slow functions.

---

## A Measurement-Based Workflow for Optimization (Slide 20)

**The General Rule of Thumb**
- **Always measure, don't guess!**
- **Never optimize without profiling first.**

**A Three-Step Workflow**
1. **Profile:** Use cProfile on your entire application to get a high-level view of computing delays.
2. **Identify:** List the top 1-3 slowest functions.
3. **Analyse:** Use granular tools like line_profiler or time.per_counter() to identify specific lines of "slow" code.

**Application to Smart Camera Use Case**
- An engineer profiling a video pipeline with cProfile might find the "bottleneck" function and focus optimization efforts there.

> **Figure:** "Always measure, don't guess": 1. Profile (cProfile on whole app) → 2. Identify (top 1-3 slowest functions) → 3. Analyse (line_profiler, time.perf_counter()) → Smart camera video pipeline.

> **Note:** `time.per_counter()` in step 3 is a slide typo for `time.perf_counter()`, as spelled in the slide's own figure.

---

## Case Study - The Lagging Factory Camera (Slides 21–27)

**Scenario**
- A smart factory uses a camera and an edge device to detect defects on an assembly line.
- The analysis is done in a Python function called analyze_frame().

**Problem**
- The system starts to lag, missing defects.
- The device is also overheating.

**Your Task**
- Apply the strategic workflow to diagnose the problem, how will you do it?

> **Figure (shown on slides 21–27):** Factory camera over an assembly line → Edge device running analyze_frame() → System lags (missing defects) and Device overheating → Apply the workflow: "How will you diagnose?"

### Question 1 (Slides 22–23)

**You suspect the analyze_frame() function is too slow. What is the very first tool you should use to confirm this and get a baseline for the total processing time?**

- A. Ping3
- B. time.perf_counter()
- C. line_profiler

*Instructions: Type the answer in the chat*

**Answer: B. time.perf_counter()**

Always establish a high-level baseline first. You need to confirm that there's a computing latency problem before you look for where it is.

### Question 2 (Slides 24–25)

**Your baseline test with time.perf_counter() confirms the function is slow. What's your next step to find out which internal function call is the main bottleneck?**

- A. Run Scapy to check the network
- B. Use cProfile on the analyze_frame() function
- C. Rewrite the function in a different language

*Instructions: Type the answer in the chat*

**Answer: B. Use cProfile on the analyze_frame() function**

After confirming the function is slow, cProfile is the perfect tool to identify which internal function is the "hot spot" without guessing.

### Question 3 (Slides 26–27)

**cProfile reveals that a function called expensive_filter() is consuming 90% of the time. What tool do you use now to find the exact line of code inside expensive_filter() that needs to be optimized?**

- A. time.perf_counter()
- B. Ping3
- C. line_profiler

*Instructions: Type the answer in the chat*

**Answer: C. line_profiler**

line_profiler is the precision tool to pinpoint the exact line that needs to be fixed.

---

# Part 4: Energy Consumption

## CodeCarbon for High-Level Estimation (Slide 28)

**Purpose**
- CodeCarbon is a Python library that tracks the energy consumption and CO2 emission of your code.

**Why it's useful for Edge Analytics**
- It provides a high-level, easy-to-understand metric for comparing the "greenness" of different algorithms.

> **Figure:** Your Python code → CodeCarbon (energy consumption) → CO2 emission → High-level metric → Compare greenness: Algorithm A (2 of 4 leaves) vs Algorithm B (4 of 4 leaves, ticked).

### Live Demo: CodeCarbon (Slide 29)

**To see this concept in practice, you can run the interactive Google Colab notebook**
- **CodeCarbon**
  - <https://colab.research.google.com/drive/1a6c1hUtuwn8a31npXc3MGMZVlI1qMf1i?usp=sharing>
  - Track the energy and CO2 footprint of a simulated data processing job.

---

## pyRAPL for Direct Hardware Measurement (Slide 30)

**Purpose**
- pyRAPL provides much more precise measurements by reading directly from the CPU's Running Average Power Limit (RAPL) interface.

**What is RAPL?**
- It's a feature on modern Intel and AMD CPUs that provides hardware-level energy consumption data.

**Key Constraint**
- RAPL is **hardware-dependent** and requires a Linux environment and a supported CPU.
- It does not work on **virtual machines**.

> **Figure:** pyRAPL (Python code) → CPU RAPL interface → Precise measurement (hardware-level energy data, Intel and AMD CPUs). Checklist: Linux required ✓, Supported CPU ✓, Not on virtual machines ✗.

---

## Choosing the Right Energy Tool (Slide 31)

**When to use CodeCarbon**
- When you need a high-level estimate of environmental impact.
- When you're on hardware that doesn't support pyRAPL.

**When to use pyRAPL**
- When you have compatible hardware (Linux + supported CPU).
- When you need precise, granular energy measurements for deep engineering optimization.
- For academic research or fine-tuning algorithms for ultra-low-power devices.

**Application to Industrial IoT Sensor Use Case**
- Designing energy-efficient algorithms on a development board to ensure the final sensor meets its target battery life.

> **Figure:** CodeCarbon (high-level estimate, environmental impact, unsupported hardware OK) beside pyRAPL (precise, granular; Linux + supported CPU; ultra-low-power tuning). Below: Development board → Sensor battery life target.

---

## Live Demo: Performance Monitoring (Slide 32)

**To see the concepts in practice, you can run the web application**
- Link to web application: <https://xsite.singaporetech.edu.sg/d2l/le/lessons/225610/topics/1013457>
- Open in new window to launch the web application

> **Figure:** Screenshot of the xSiTe web application page (the Week 1 Lab page is used as the example: "Web Application - Edge Analytics Learning Lab INF2009 Week 1 Lab"; "Interactive Learning: Introduction to Edge Computing (INF2009 Week 1 Lecture)"; tabs 1. Define, 2. Describe, 3. Differentiate, 4. Identify, 5. Architect), with the open-in-new-window icon boxed in red.

---

# Part 5: Synthesis

## Synthesis: The Performance Triangle (Slide 33)

**Performance Triangle**
- In edge computing, trade-offs between low latency, low energy consumption, and high accuracy is necessary.

**Example**
- A highly accurate AI model will likely have higher computing latency and consume more energy.
- A simpler model might be faster and more energy-efficient, but less accurate.

**Key Takeaway**
- Monitoring tools can identify trade-offs for informed decisions in optimising specific edge analytics applications.

> **Figure:** A triangle with corners Low latency, Low energy and High accuracy. A slider runs between two models, both measured by monitoring tools to reach "Informed decisions":
>
> | Model | Latency | Energy | Accuracy |
> |---|---|---|---|
> | Accurate AI model | Higher | More | High |
> | Simpler model | Faster | Efficient | Less accurate |

---

## Summary (Slide 34)

**Recap of Important Points**
- ✓ Performance monitoring is a critical feature for edge devices.
- ✓ As AI models grow more complex, the need for optimization will only increase.

**Future Opportunities**
- ✓ AI for Performance: Using ML to auto-optimize code and resources.
- ✓ TinyML: Running advanced AI on low-power microcontrollers.
- ✓ Green Computing: Designing software with minimal environmental impact.

**Reference Textbooks**
- Ding et al., "Mobile Edge Computing and Communications: Driving Forces, Technology Foundation, and Application Areas", John Wiley & Sons, 2025.
- Lanyu Xi and Weisong Shi, "Edge Computing - Systems and Applications", John Wiley & Sons, 2025.
- Yan Zhang, "Mobile Edge Computing", Simula SpringerBriefs on Computing, 2022.

**Image References**
- Gemini (Google)

---

*Slide 35: Thank You. @SingaporeTech | Singapore Institute of Technology | SingaporeTech.edu.sg*
