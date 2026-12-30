---
type: source
title: "Spring Cloud 2026.0 and Spring Cloud Circuit Breaker"
domain: software-engineering
address: c-000267
status: established
created: 2026-12-30
updated: 2026-12-30
source_type: release notes and documentation
author: Spring team
date_published: 2025-09 to 2026-11
url: https://spring.io/projects/spring-cloud
confidence: high
tags: [source, spring-cloud, circuit-breaker, microservices]
related:
  - "[[spring-boot-microservices]]"
  - "[[spring-boot-4-releases]]"
---

# Spring Cloud 2026.0 and Spring Cloud Circuit Breaker

## Summary

This page groups the Spring Cloud 2026.0.0 release announcement, the circuit breaker reference page and Spring's article on HTTP service clients. The circuit breaker page was fetched; the others were read as search extracts.

## Key Claims

| Claim | Confidence |
|---|---|
| Spring Cloud 2026.0.0 ("Paddington") was released on 20 November 2026; its pre-releases were built on Spring Boot 4.2 | high |
| Each Spring Cloud release train works with specific Spring Boot versions; 2025.1 supports 4.0 and 4.1 | high |
| The 2026.0.0 release fixes several security flaws in Config Server and Gateway, including cached responses that leaked across routes | high |
| `CircuitBreakerFactory.create(id).run(call, fallback)` is the common programming interface; the fallback receives the exception | high |
| Implementations include Resilience4j and one built on Spring Framework 7's own retry support | high |
| Spring Framework 7 adds `@ImportHttpServices`, which registers `@HttpExchange` interfaces as clients | high |
| `RestTemplate` is deprecated in favour of `RestClient` | high |

> [!gap] The circuit breaker page names the `@HttpServiceFallback` attributes in two ways (`forService` in the text, `service` in the example). Check the Javadoc before using it.

## Links

- https://spring.io/blog/2026/11/20/spring-cloud-2026-0-0-has-been-released/
- https://docs.spring.io/spring-cloud-commons/reference/spring-cloud-circuitbreaker.html
- https://spring.io/blog/2025/09/23/http-service-client-enhancements/
- https://docs.spring.io/spring-framework/reference/integration/rest-clients.html
