---
type: concept
title: "Software-Defined Vehicle"
domain: company-research
status: developing
created: 2026-12-10
updated: 2026-12-10
aliases: [SDV]
tags: [automotive, software, job-interview]
sources: ["[[AUMOVIO FY2025 Results Press Release]]", "[[EDB NTU AUMOVIO Corporate Lab Phase 2 Release]]"]
---

# Software-Defined Vehicle

A software-defined vehicle (SDV) is a car whose features are delivered and updated mainly through software running on a few powerful central computers, rather than through many separate electronic control units (ECUs) that each carry fixed firmware.

## Core ideas

- **Centralised architecture**: zonal controllers and high-performance computers (HPCs) replace dozens of distributed ECUs.
- **Hardware–software decoupling**: software is developed, tested and released independently of the hardware cycle.
- **Over-the-air (OTA) updates**: features, fixes and security patches arrive after the car is sold.
- **Service-oriented software**: functions are exposed as services and APIs, which makes cloud links, apps and AI features possible.

## Why it matters for AUMOVIO

[[AUMOVIO]] positions its whole portfolio around the SDV. The ANS business area supplies HPCs and network architecture, UX supplies displays and HMI, AM supplies ADAS and AD, and SAM supplies brake-by-wire and sensors. Its subsidiaries Elektrobit (automotive software) and PlaxidityX (automotive cybersecurity) cover the software and security layers.

## Interview angles for a software engineering student

- SDVs make automotive firms look like software companies, so CI/CD, testing automation, REST APIs, cloud and cybersecurity skills transfer directly.
- Security matters more because a connected car is an attack surface. Fuzzing, secure OTA updates and post-quantum cryptography are all active research areas at the [[AUMOVIO-NTU Corporate Lab]].
- AI on constrained hardware (model compression and quantisation) is a recurring theme.

> [!gap] Relevant standards (AUTOSAR Classic and Adaptive, ISO 26262 functional safety, ISO/SAE 21434 cybersecurity, UNECE R155/R156) are not yet covered in this wiki and are worth a quick read before a technical interview.
