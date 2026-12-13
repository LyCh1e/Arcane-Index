---
type: concept
title: "Digital Key and CCC Standard"
domain: company-research
status: developing
created: 2026-12-12
updated: 2026-12-12
aliases: [CCC Digital Key, digital car key, CoSmA]
tags: [automotive, mobile, security, job-interview]
sources: ["[[AUMOVIO Software and Cloud Products]]"]
---

# Digital Key and CCC Standard

A **digital car key** lets a smartphone or smartwatch lock, unlock and start a vehicle in place of a physical key fob. The **Car Connectivity Consortium (CCC) Digital Key** standard, whose members include Apple, Google and carmakers, defines how the vehicle, the phone and the cloud interact securely, so that keys work across brands.

## Radio technologies

| Technology | Role |
|---|---|
| **NFC** | Tap-to-unlock; works even when the phone's battery is flat (on supporting phones) |
| **Bluetooth Low Energy (BLE)** | Connection and passive entry at short range |
| **Ultra-Wideband (UWB)** | Precise distance measurement, which defends against relay attacks and enables hands-free entry |

## Backend responsibilities (an app-development angle)

- Owner pairing and identity verification.
- **Key sharing** with friends or family, with limited rights (time windows, speed limits) and revocation.
- Key lifecycle management across phone models, and syncing with phone wallets.
- Security: certificate management, secure elements, audit logs.

These are classic backend and API problems: authentication, authorisation, multi-tenant SaaS and lifecycle state. They connect directly to REST API and database experience.

## AUMOVIO

AUMOVIO's product is **CoSmA**, with the **CoSmA Cloud** backend offered as SaaS. (Source: [[AUMOVIO Software and Cloud Products]])
