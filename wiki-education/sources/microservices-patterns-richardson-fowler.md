---
type: source
title: "Microservices Patterns (Richardson, Fowler, AWS)"
domain: software-engineering
address: c-000268
status: established
created: 2026-12-30
updated: 2026-12-30
source_type: pattern catalogue and articles
author: "Chris Richardson, Martin Fowler, AWS"
date_published: 2014 to 2026
url: https://microservices.io
confidence: high
tags: [source, microservices, api-gateway, outbox, saga]
related:
  - "[[microservices-architecture]]"
  - "[[saga-pattern]]"
---

# Microservices Patterns (Richardson, Fowler, AWS)

## Summary

Chris Richardson's pattern catalogue at microservices.io, Martin Fowler's articles on when to use microservices, and AWS guidance on the transactional outbox. The API gateway page was fetched; the others were read as search extracts.

## Key Claims

| Claim | Confidence |
|---|---|
| An API gateway is the single entry point for clients; it routes or combines requests and can check authorisation | high |
| Its costs are one more component to run and one more network hop | high |
| A dual write (database, then message) can leave the two out of step if one fails | high |
| The outbox sends a message if and only if the database transaction commits, without two-phase commit | high |
| The message relay can publish a message more than once, so consumers must be idempotent | high |
| Fowler saw that almost all successful microservice systems began as a monolith that grew too large | medium: an observation from 2015, and he links to a colleague who disagrees |
| Microservices add work on deployment, monitoring, failure handling and eventual consistency | high |

## Links

- https://microservices.io/patterns/apigateway.html
- https://microservices.io/patterns/data/transactional-outbox
- https://martinfowler.com/articles/microservice-trade-offs.html
- https://martinfowler.com/bliki/MonolithFirst.html
- https://martinfowler.com/articles/dont-start-monolith.html
- https://docs.aws.amazon.com/prescriptive-guidance/latest/cloud-design-patterns/transactional-outbox.html
