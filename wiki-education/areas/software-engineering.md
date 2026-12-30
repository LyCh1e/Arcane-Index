---
type: area
status: established
title: "Software Engineering"
domain: software-engineering
sources: [[[sources/ICT2113-software-modelling]], [[sources/INF1009-object-oriented-programming]], [[sources/ICT2112-software-design]]]
updated: 2026-12-27
tags: [area, software-engineering]
---

# Software Engineering

**Sources**: ICT2113 (Requirements Engineering), INF1009 (OOP), ICT2112 (Software Design), SIT.

---

## What I Know

Three modules cover the full software engineering pipeline: from eliciting and specifying requirements (ICT2113) through designing solutions (ICT2112) to implementing them in object-oriented code (INF1009). The pipeline runs: requirements → architecture → detailed design → construction.

---

## Concept Pages

| Page | Source | What It Covers |
|------|--------|---------------|
|[[requirements-engineering\|Requirements Engineering]]] | ICT2113 | BCIC analysis, SRS, PS, McCall's quality model, iRTM traceability |
|[[lightweight-rcm\|Lightweight RCM]]] | ICT2113 | User Stories (INVEST, Connextra), UseCase 2.0 (UC Slices, 8-step) |
|[[oop-four-pillars\|OOP Four Pillars]]] | INF1009 | Encapsulation, inheritance, polymorphism, abstraction; Java/C++ comparison |
|[[solid-and-design-patterns\|SOLID & Design Patterns]]] | INF1009/ICT2112 | All 5 SOLID principles + all 23 GoF patterns (Creational/Structural/Behavioural) |
| [[microservices-architecture\|Microservices Architecture]] | Research | Gateway, database per service, outbox, circuit breaker |
| [[spring-boot-microservices\|Spring Boot Microservices]] | Research | HTTP interfaces, resilience, events, common mistakes |
|[[software-design-process\|Software Design Process]]] | ICT2112 | Architecture vs detailed design, quality attributes, coupling/cohesion, ATAM, design smells |
|[[software-architecture-patterns\|Software Architecture Patterns]]] | ICT2112 | 3-Tier layered, Domain Model/Data Mapper/Active Record, MVC/MVP/MVVM, SOA, Circuit Breaker |
| [[java-virtual-threads\|Java Virtual Threads Compared with the Node.js Event Loop]] | Autoresearch | Cheap waiting, pinning, limits, comparison of concurrency models |
| [[spring-boot-fundamentals\|Spring Boot Fundamentals]] | Autoresearch | Dependency injection, layers, transactions, testing, version 4 changes |

---

## Key Ideas

- **The pipeline**: BCIC analysis → Problem Statement → SRS → Architecture → Detailed Design (Interface + Component) → Construction
- **Coupling/cohesion**: lowest coupling + highest cohesion = most maintainable. Content coupling is worst; data coupling is best. Informational cohesion is highest
- **GoF patterns by intent**: Creational (how objects are made), Structural (how objects are composed), Behavioural (how objects communicate)
- **ATAM outputs**: sensitivity points, trade-offs, risks, and non-risks — evaluates architecture against quality attributes before building
- **Design smells** signal SOLID violations: Rigidity (OCP), Fragility (SRP), Immobility (DIP), Viscosity, Needless Complexity

---

## Cross-Domain Connections

-[[dip-hilt-dependency-injection|DIP → Hilt]]] — SOLID DIP principle implemented in Android via Hilt
-[[data-mapper-repository-room-retrofit|Data Mapper → Room + Retrofit]]] — ICT2112 patterns applied to Android data layer
-[[re-elicitation-cia-aaa-security-requirements|RE × Security]]] — McCall's Integrity ↔ CIA+AAA; RE lifecycle ↔ SSDLC
-[[re-elicitation-hci-needfinding|RE × HCI]]] — elicitation methods ↔ needfinding methods

---

## Study Notes

*(none yet — ICT2113 and ICT2112 study-notes pages not yet created)*
