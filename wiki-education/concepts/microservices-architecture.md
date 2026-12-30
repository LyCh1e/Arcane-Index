---
type: concept
title: "Microservices Architecture: Gateway, Data Ownership and Failure"
domain: software-engineering
address: c-000271
status: established
created: 2026-12-30
updated: 2026-12-30
complexity: high
sources:
  - "[[microservices-patterns-richardson-fowler]]"
tags: [concept, microservices, api-gateway, database-per-service, outbox, circuit-breaker]
related:
  - "[[spring-boot-microservices]]"
  - "[[saga-pattern]]"
  - "[[software-architecture-patterns]]"
  - "[[cloud-native]]"
  - "[[kubernetes]]"
  - "[[intern-prep-fund-order-worked-example]]"
---

# Microservices Architecture: Gateway, Data Ownership and Failure

> [!note] Evidence
> Statements with a source link were checked in this session. The rest is well-established general knowledge, at medium confidence.

A **microservice** is a small service that owns one business capability, has its own data and is deployed on its own. Services talk over the network, so every call can be slow, fail or arrive twice.

```mermaid
flowchart TD
  R[React app] --> G[API gateway]
  G --> O[Order service]
  G --> P[Price service]
  O --> ODB[(Orders DB)]
  P --> PDB[(Prices DB)]
  O -. OrderPlaced event .-> B[[Message broker]]
  B -.-> N[Notification service]
```

## Monolith or Microservices?

| | Monolith | Microservices |
|---|---|---|
| Deploy | Everything together | Each service alone |
| Call between modules | Method call | Network call |
| Transaction | One database transaction | Sagas and eventual consistency |
| Main cost | Large, shared codebase | Operations and debugging |

Fowler observed that almost all successful microservice systems began as a monolith that was later split. The advice is contested: he links to a colleague who argues against it (Source: [[microservices-patterns-richardson-fowler]]).

A **distributed monolith** has the worst of both: separate services that must still be released together.

## API Gateway

The gateway is the one address that clients know. It routes requests, can combine several calls into one and can check authorisation. It costs one more component and one more network hop (Source: [[microservices-patterns-richardson-fowler]]).

Each service must still check permissions itself, because a request may reach it by another path.

## Database per Service

Only the owning service touches its tables. Others ask through its interface or listen to its events. The price is the loss of cross-service joins and transactions.

- **Read across services:** call each and combine the results, or keep a local copy fed by events.
- **Write across services:** use a [[saga-pattern|saga]], with an undo step for each action.

## Dual Writes and the Transactional Outbox

Saving an order and then sending a message is a **dual write**. A crash between the two loses the message. The outbox writes both in one local transaction:

```mermaid
sequenceDiagram
  participant S as Order service
  participant D as Orders DB
  participant R as Relay
  participant B as Broker
  S->>D: BEGIN, insert order and outbox row, COMMIT
  R->>D: read unsent outbox rows
  R->>B: publish OrderPlaced
  R->>D: mark as sent
```

The relay can crash after publishing and before marking, so a message can arrive twice. Consumers must be **idempotent**: handling the same event again changes nothing (Source: [[microservices-patterns-richardson-fowler]]).

## Handling Failure

| Tool | What it does | Warning |
|---|---|---|
| **Timeout** | Stops waiting | Set one on every remote call |
| **Retry** | Tries again after a short, growing delay | Only for idempotent operations |
| **Circuit breaker** | Stops calling a service that keeps failing | Needs a sensible fallback |
| **Bulkhead** | Limits calls in progress to one dependency | Limits must be tuned |

```mermaid
stateDiagram-v2
  [*] --> Closed
  Closed --> Open: too many failures
  Open --> HalfOpen: wait time ends
  HalfOpen --> Closed: trial calls succeed
  HalfOpen --> Open: a trial call fails
```

## Finding Problems

Give each request a **trace identifier** at the edge and pass it to every service. Logs, metrics and traces can then be joined for one request.
