---
type: concept
title: "Security and Test Automation"
domain: security-testing
status: active
created: 2026-12-07
updated: 2026-12-07
tags: [security, sniffing, automation-testing, qtp, pom]
sources: ["[[Technical Assessment Practice Set 2026-12-07]]"]
---

# Security and Test Automation

## Packet sniffing

Easiest medium: **shared Ethernet** (hubs) — every frame reaches every NIC; promiscuous mode captures it.
Harder: switched Ethernet (needs ARP spoofing / SPAN), fibre (physical tap), ATM (virtual circuits). Real defence: encrypted protocols.

## QTP / UFT: Edit → Action → Split Action

Splits an action at the cursor into two — default **independent (sibling) actions**, optionally nested.

## Page Object Model

Main advantage: **separates test logic from page structure** — locators and page actions live in page classes; UI changes are fixed in one place. Doesn't make tests faster or eliminate maintenance.

## Related

- [[Frontend HTML CSS and JavaScript]]
