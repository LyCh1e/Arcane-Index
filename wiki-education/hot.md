---
type: meta
status: established
title: "Hot Cache"
updated: 2027-01-02
tags: [meta, hot-cache]
---

# Recent Context

> Keep this page under about 500 words: the latest session in full, then up to three earlier ones in brief. Older sessions are in [[wiki-education/log|the log]], and the full earlier text is in [[hot-cache-archive-2026-12-27]].

## Last Updated

2027-01-02 (ingest). **INF2009 Edge Computing and Analytics, Weeks 1 to 5.** Start at [[edge-computing]]. New concepts: [[edge-computing-fundamentals]], [[audio-feature-extraction]], [[edge-image-and-video-analytics]], [[model-pruning-and-distillation]], [[model-quantisation]], [[collaborative-inference]], [[edge-caching]], [[computation-offloading]], [[edge-performance-monitoring]]. Class questions: [[inf2009-lecture-case-studies-worked]].

- The thread: extract features, shrink the model, cache and offload, then measure.
- Order for compression: prune, fine-tune, then quantise.
- INF2009 teaches three layers (device, edge, cloud); INF2004 adds fog.
- Slide errors are noted on the Week 2, 3 and 5 source pages.
- [[INF2009 - Edge Computing and Analytics Exam Notes]] now has content, so the tutor can include it.

## Previous Sessions

- **2027-01-02, module set-up.** ICT2215 Mobile Security and INF2006 Cloud Computing and Big Data were added to the daily reading. Their notes stay empty at the user's request until lectures are ingested; the tutor should skip them.
- **2026-12-30, React, Spring Boot microservices and MySQL or MariaDB, for the internship.** Start at [[research-react-spring-microservices-mysql]]. New: [[microservices-architecture]], [[spring-boot-microservices]], [[mysql-and-mariadb-for-developers]], [[intern-prep-fund-order-worked-example]] and four source pages. The new daily-read module is **INTERN**; its syllabus is [[INTERN - Intern Prep Notes]]. Each service owns its database, so work across services becomes a saga. The transactional outbox saves the event with the data, and consumers must be idempotent. Spring Cloud 2026.0 pairs with Spring Boot 4.2. MariaDB 11.8 and later raises error 1020 when a row changed after the snapshot; MySQL does not.
- **2026-12-27, Node.js, React, Java and Spring Boot.** Current versions, state libraries, virtual threads and `@Transactional` traps. Start at [[research-nodejs-react-java-spring-boot]].

## Open Items

- Ingest the ICT2215 and INF2006 lectures, INF2009 from Week 6, and all three modules' labs when they are released.
- Compile the Spring Boot examples in [[spring-boot-fundamentals]] and [[intern-prep-fund-order-worked-example]].
- Run the example SQL on a real MariaDB or MySQL server.
- Confirm whether Spring Boot 4.2 supports Java 27.

## Where to Look Next

- Full catalogue: [[wiki-education/index]]
- Domain overviews: [[wiki-education/areas/_index|Areas]]
- Claude, MCP and mods: [[wiki-claude/hot|Claude hot cache]]
- Exam notes and Intern Prep: `study-notes/index.md`
