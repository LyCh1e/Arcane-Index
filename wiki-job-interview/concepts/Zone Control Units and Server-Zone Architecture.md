---
type: concept
title: "Zone Control Units and Server-Zone Architecture"
domain: company-research
status: developing
created: 2026-12-12
updated: 2026-12-12
aliases: [ZCU, server-zone architecture, zonal architecture]
tags: [automotive, architecture, job-interview]
sources: ["[[AUMOVIO Order Wins and News 2026]]"]
---

# Zone Control Units and Server-Zone Architecture

A **server-zone (zonal) architecture** replaces the traditional approach of one electronic control unit (ECU) per function with:

1. A few **high-performance computers (HPCs)** that run most of the software (the "servers"), and
2. A few **zone control units (ZCUs)**, each serving one physical area of the car (for example the front-left) and handling the local sensors, actuators and power for that area.

The ZCUs connect to the HPCs over fast links such as automotive Ethernet.

## Why carmakers want it

- **Less wiring and complexity**: fewer ECUs and a shorter wiring harness, which saves weight and CO₂.
- **Separation of software and hardware**: functions live in software on the HPC, so they can be updated over the air.
- **Lower cost**: fewer distinct ECUs to develop and validate.

It is the hardware foundation of the [[Software-Defined Vehicle]].

## AUMOVIO's position

AUMOVIO sells a ZCU platform and HPCs for cockpit, automated driving, vehicle control and central computing, all within its ANS business area. It reported over €3 bn of ZCU orders in 2026. (Source: [[AUMOVIO Order Wins and News 2026]])

## Interview analogy for a software student

A zonal car works like a microservice backend with edge gateways. The HPCs are the application servers, and the ZCUs are edge nodes that translate between the physical world and the network. The same design concerns apply: clean interfaces (APIs), versioning, network latency and security at each boundary.
