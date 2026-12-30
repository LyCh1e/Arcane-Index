---
type: synthesis
title: "Research: React, Spring Boot Microservices and MySQL or MariaDB"
domain: software-engineering
address: c-000275
status: developing
created: 2026-12-30
updated: 2026-12-30
sources:
  - "[[spring-cloud-2026-and-circuit-breaker]]"
  - "[[microservices-patterns-richardson-fowler]]"
  - "[[mysql-reference-manual-2026]]"
  - "[[mariadb-mysql-compatibility-2026]]"
tags: [synthesis, research, intern-prep, react, spring-boot, microservices, mysql, mariadb]
related:
  - "[[microservices-architecture]]"
  - "[[spring-boot-microservices]]"
  - "[[mysql-and-mariadb-for-developers]]"
  - "[[intern-prep-fund-order-worked-example]]"
  - "[[spring-cloud-2026-and-circuit-breaker]]"
  - "[[microservices-patterns-richardson-fowler]]"
  - "[[mysql-reference-manual-2026]]"
  - "[[mariadb-mysql-compatibility-2026]]"
  - "[[research-nodejs-react-java-spring-boot]]"
  - "[[DBS Interview Preparation]]"
---

# Research: React, Spring Boot Microservices and MySQL or MariaDB

## Overview

This research prepares for an internship with a React front end, Java and Spring Boot microservices, and a MySQL-family database. React and Spring Boot basics were covered on 27 December in [[research-nodejs-react-java-spring-boot]], so this session filled the gaps: microservices, resilience and MySQL compared with MariaDB. The daily reading built on it is **Intern Prep**.

## Key Findings

- The hard part of microservices is data, not code: each service owns its database, so cross-service transactions become sagas (Source: [[microservices-patterns-richardson-fowler]]).
- The transactional outbox solves the lost-message problem, but messages can arrive twice (Source: [[microservices-patterns-richardson-fowler]]).
- Spring Framework 7 replaces most hand-written HTTP clients with `@HttpExchange` interfaces (Source: [[spring-cloud-2026-and-circuit-breaker]]).
- Everyday SQL moves between MySQL and MariaDB; JSON, login methods, replication and conflict handling do not (Source: [[mariadb-mysql-compatibility-2026]]).
- Both use InnoDB with `REPEATABLE READ` by default, but MariaDB 11.8 and later rejects an update to a row that changed after the snapshot (Source: [[mariadb-mysql-compatibility-2026]]).

## Study Order

1. [[react-fundamentals]] and [[react-frontend-libraries]]
2. [[spring-boot-fundamentals]]
3. [[mysql-and-mariadb-for-developers]], after [[relational-algebra-and-sql]] and [[database-indexing-transactions]]
4. [[microservices-architecture]] and [[spring-boot-microservices]]
5. [[intern-prep-fund-order-worked-example]]

## Contradictions

- Fowler favours starting with a monolith; Stefan Tilkov's article on the same site argues against it. Both rest on experience, not controlled studies.
- MariaDB presents snapshot isolation as a correctness fix; Percona argues that it breaks existing applications. The behaviour itself is not disputed.

## Open Questions

- Which React, Java, Spring Boot and database versions the team uses. Large companies often run older ones, such as Spring Boot 3 or Java 17.
- Whether the team uses Kafka or another broker, and which gateway.
- The Java example still needs compiling, and the SQL needs a run on a real MariaDB server.

## Sources

- [[spring-cloud-2026-and-circuit-breaker]]: Spring team, 2025 to 2026
- [[microservices-patterns-richardson-fowler]]: Richardson, Fowler and AWS, 2014 to 2026
- [[mysql-reference-manual-2026]]: Oracle, 2026
- [[mariadb-mysql-compatibility-2026]]: MariaDB and Percona, 2026
