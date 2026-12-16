---
type: learning
title: "DBS Interview Preparation"
status: developing
created: 2026-12-16
updated: 2026-12-16
tags: [job-interview, company-research, dbs, revision]
related: ["[[DBS Bank]]", "[[Research DBS Bank Technology Internship]]", "[[AUMOVIO Interview Preparation]]"]
---

# DBS Interview Preparation

The first contact came from **Tom (DBS)**, who wants "a session … to understand more about your profile & skillset" for the 2027 internship. No specific role was named, so expect a profile conversation that may route you to WMT, GFMT or CBG Technology.

## 30-second pitch

> "I'm Chiyung, a Software Engineering student at SIT specialising in information security. I like building complete applications, from APIs and databases to the interface. In my internship I built backend features with Spring, SQL and REST APIs, which is close to DBS's Java and Spring Boot microservices stack. Recently I helped build Learnix, an AI learning assistant using retrieval-augmented generation, where I worked on retrieval quality, performance and secure packaging. I'm drawn to DBS because it's one of the few banks that runs technology like a tech company, and it's now scaling AI responsibly, which is exactly where I want to grow."

## Key points to bring up (mapped to DBS)

| Your evidence | DBS hook |
|---|---|
| **Internship: Spring, SQL, REST APIs** | WMT and GFM use Java Spring Boot, REST and microservices; DBS moved from monoliths to APIs |
| **Learnix RAG and retrieval evaluation (MRR, NDCG)** | DBS-GPT and 2,000+ models; DBS measures AI value with test-and-control groups, and you also measured rather than assumed |
| **Learnix: "don't let the AI grade itself"** (the self-fulfilling SRL bug) | Responsible AI and the **PURE** framework; trust is everything in banking |
| **Performance: 13.8 s → 3.4 s (N+1 queries), 16.5 s → 1.6 s (theme rebuild); measured first; output verified identical** | Resilience and correctness; changes must not break things (lessons from 2023) |
| **Security: encrypted secrets, recognised the need for a backend proxy** | Information security specialisation; "security by design" in the CIO statement |
| **Handoff decision and requirements gathering** | Relationship-led: business and tech teams jointly accountable |
| **Stock prediction (Python, TensorFlow, pandas)** | Interest in finance and markets, useful for **GFMT**; a fintech interest is genuine for you |
| **Testing modules (SVV, Performance Testing)** | Change management and testing after the outages |
| **OTH Regensburg (Trustworthy AI, ML meets blockchain)** | Responsible AI; digital assets (DBS has digital-asset awards); overseas experience (interviewers have asked about exchanges and culture fit) |

## Tailoring by division

- **WMT**: wealth is the growth engine (AUM SGD 544 bn). Mention full-stack work (Spring Boot plus React) and personalisation through AI.
- **GFMT**: trading systems need low latency, correctness and resilience. Mention your trading project and performance measurements.
- **CBG**: millions of retail users on digibank and PayLah!. Mention user-centred design, accessibility (WCAG) and reliability.

## Likely questions

**Profile and motivation**
1. Tell me about yourself.
2. Why DBS? Why technology in a bank rather than a tech company?
3. Which of WMT, GFMT or CBG interests you most, and why?
4. Tell me about your internship. What did you build and what did you learn?
5. Tell me about your overseas experience. How did you adapt?

**Projects and technical**
6. Walk me through Learnix. What was your part?
7. What is a REST API? What makes a good one? (See [[REST API Fundamentals]].)
8. How would you approach designing a payment system? (Cover idempotency, transactions and consistency, audit logs, security and failure handling.)
9. Java: checked versus unchecked exceptions; how a HashMap works (see [[Hash Tables]]); what Spring Boot gives you.
10. SQL: joins, indexes, transactions (ACID). (See [[SQL Permissions Joins and Window Functions]].)
11. What do Redis and Kafka do? (Redis is an in-memory cache and store; Kafka is a distributed event log for asynchronous messaging.)
12. How would you make sure a change doesn't break production?

**Values and behaviour (PRIDE!)**
13. A time you took ownership (Decisive: "Think. Act. Own.").
14. A time you worked through a disagreement (Relationship-led).
15. A time you tried something new or failed (Innovative).
16. How do you use AI tools in your own development work?

## Questions to ask

- Which team or division do you see my profile fitting, and what would an intern there build?
- What tech stack and practices does the team use (for example Spring Boot, React, cloud, CI/CD, AI-assisted development)?
- How are interns supported, through a mentor, buddy or regular check-ins?
- What distinguishes interns who are fast-tracked to TMAP?
- How is DBS's agentic-AI push changing how engineering teams work day to day?

## Handle with tact

- **The 2023 outages**: don't raise them, but show you value resilience.
- **Salary and allowances**: leave these for HR.
- **Logistics**: DBS's internship is **full time for at least 24 weeks from May**, and AUMOVIO's Period 1 also starts on 3 May 2027. Be honest if asked about other offers, and don't over-commit on dates.
