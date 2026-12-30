---
type: study-notes
title: "INTERN - Intern Prep Notes"
updated: 2026-12-30
tags: [study-notes, intern-prep, react, spring-boot, microservices, mysql, mariadb]
---

# Intern Prep Notes

The syllabus for the **Intern Prep** daily reading: React, Java and Spring Boot, microservices, and SQL with MySQL or MariaDB. Each heading below is one subtopic that the tutor can choose. The linked page holds the full content and the code.

> [!info] For the tutor agent
> Read the linked wiki page before writing a section. Pick at least one front-end, one back-end and one SQL subtopic for each run. Include code (`pre.code`) and at least one diagram (`figure.diagram`) on every page. The hands-on pool is any file in `wiki-education/examples/` whose name contains `intern-prep`.

## Front End: React

### Components, Props, State and Rendering
State is a snapshot; setting it schedules a new render. Never mutate state. Keys must be stable. → [[react-fundamentals]]

### Effects and When Not to Use Them
Effects synchronise with outside systems and return a clean-up function. Do not use them to derive data. → [[react-fundamentals]]

### Server State with TanStack Query
Query keys, `staleTime`, mutations and invalidation. `fetch` does not reject on 4xx or 5xx. → [[react-frontend-libraries]]

### Choosing Where State Lives
Local, server, URL, form and shared client state. → [[react-frontend-libraries]]

### Memoisation and the React Compiler
What `useMemo`, `useCallback` and `memo` do, and why the compiler replaces most of them. → [[react-fundamentals]]

### Forms, Errors and Testing in React
Controlled inputs, loading and error states, Vitest, Testing Library and Playwright. → [[react-frontend-libraries]]

## Back End: Java and Spring Boot

### Dependency Injection, Beans and Auto-Configuration
Constructor injection; singleton beans hold no request data. → [[spring-boot-fundamentals]]

### The Request's Journey: Controller, Service, Repository
Records as data transfer objects, `@Valid`, `@RestControllerAdvice`. → [[spring-boot-fundamentals]]

### `@Transactional` and Its Traps
Self-calls bypass the proxy; checked exceptions do not roll back; keep remote calls outside. → [[spring-boot-fundamentals]]

### JPA, Lazy Loading and N+1 Queries
Fetch joins, entity graphs and `open-in-view`. → [[spring-boot-fundamentals]], [[n-plus-one-query-problem]]

### Testing a Spring Boot Service
Mockito, `@WebMvcTest`, `@DataJpaTest`, Testcontainers. → [[spring-boot-fundamentals]]

### Modern Java: Records, Streams and Virtual Threads
→ [[modern-java-platform]], [[java-virtual-threads]]

### REST Design and Security Basics
Methods, status codes, idempotency, tokens and object-level authorisation. → [[rest-api-cross-stack]], [[REST API Fundamentals]]

## Microservices

### Monolith or Microservices, and the API Gateway
→ [[microservices-architecture]]

### Database per Service and Sagas
→ [[microservices-architecture]], [[saga-pattern]]

### Dual Writes and the Transactional Outbox
→ [[microservices-architecture]], [[spring-boot-microservices]]

### Timeouts, Retries and Circuit Breakers
→ [[microservices-architecture]], [[spring-boot-microservices]]

### Calling Services with `@HttpExchange`
→ [[spring-boot-microservices]]

### Containers and Kubernetes for Services
→ [[docker-compose]], [[kubernetes]]

## SQL: MySQL and MariaDB

### Joins, NULL and Where the Filter Goes
→ [[mysql-and-mariadb-for-developers]], [[relational-algebra-and-sql]]

### GROUP BY, HAVING and Aggregates
→ [[relational-algebra-and-sql]]

### CTEs and Window Functions
→ [[SQL Permissions Joins and Window Functions]], [[intern-prep-fund-order-worked-example]]

### Composite and Covering Indexes in InnoDB
→ [[mysql-and-mariadb-for-developers]]

### Reading EXPLAIN
→ [[mysql-and-mariadb-for-developers]], [[query-plans-and-slow-queries]]

### Transactions, Isolation Levels and Lost Updates
→ [[mysql-and-mariadb-for-developers]], [[database-indexing-transactions]]

### MySQL and MariaDB Differences
→ [[mysql-and-mariadb-for-developers]]
