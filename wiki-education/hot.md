---
type: meta
status: established
title: "Hot Cache"
updated: 2026-12-30
tags: [meta, hot-cache]
---

# Recent Context

> Keep this page under about 500 words: the latest session in full, then up to three earlier ones in brief. Older sessions are in [[wiki-education/log|the log]], and the full earlier text is in [[hot-cache-archive-2026-12-27]].

## Last Updated

2026-12-30 (autoresearch). **React, Spring Boot microservices and MySQL or MariaDB, for the internship.** Start at [[research-react-spring-microservices-mysql]]. New: [[microservices-architecture]], [[spring-boot-microservices]], [[mysql-and-mariadb-for-developers]], [[intern-prep-fund-order-worked-example]] and four source pages. The new daily-read module is **INTERN**; its syllabus is [[INTERN - Intern Prep Notes]].

**Key points:** each service owns its database, so work across services becomes a saga. The transactional outbox saves the event with the data, and consumers must be idempotent. Spring Cloud 2026.0 pairs with Spring Boot 4.2. MariaDB 11.8 and later raises error 1020 when a row changed after the snapshot; MySQL does not.

## Previous Sessions

- **2026-12-27, Node.js, React, Java and Spring Boot.** Current versions, state libraries, virtual threads and `@Transactional` traps. Start at [[research-nodejs-react-java-spring-boot]].
- **2026-12-17, programming languages.** 47 languages compared. JavaScript, Python and TypeScript each lead a different ranking, because the rankings measure different things. Start at [[research-programming-languages]].
- **2026-12-16, Rust.** Ownership, traits, concurrency and `unsafe`, from the official documentation. Start at [[rust]].

## Open Items

- Compile the Spring Boot examples in [[spring-boot-fundamentals]] and [[intern-prep-fund-order-worked-example]].
- Run the example SQL on a real MariaDB or MySQL server.
- Confirm whether Spring Boot 4.2 supports Java 27.

## Where to Look Next

- Full catalogue: [[wiki-education/index]]
- Domain overviews: [[wiki-education/areas/_index|Areas]]
- Claude, MCP and mods: [[wiki-claude/hot|Claude hot cache]]
- Exam notes and Intern Prep: `study-notes/index.md`
