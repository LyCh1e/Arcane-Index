---
type: source
title: "Spring Boot 4 Releases (4.0 to 4.2)"
domain: software-engineering
address: c-000257
status: established
created: 2026-12-27
updated: 2026-12-27
source_type: release notes, documentation and news
author: Spring team, InfoQ
date_published: 2025-11 to 2026-11
url: https://spring.io/projects/spring-boot
confidence: high
tags: [source, spring-boot, spring, java]
related:
  - "[[spring-boot-fundamentals]]"
---

# Spring Boot 4 Releases (4.0 to 4.2)

## Summary

This page groups release material for Spring Boot 4.0, 4.1 and 4.2, with the Spring reference pages on dependency injection and transactions. The InfoQ article on 4.0 and the Spring announcement of 4.2.0 were fetched; the other items were read as search extracts.

## Releases

| Version | Date | Main changes |
|---|---|---|
| 4.0 | November 2025 | Spring Framework 7, Jakarta EE 11, Jackson 3, smaller modules, JSpecify null safety, API versioning |
| 4.1 | 10 June 2026 | gRPC auto-configuration, protection against server-side request forgery in HTTP clients |
| 4.2 | 19 November 2026 | AMQP 1.0, faster start of executable JARs, `RestTemplate` support deprecated |

## Key Claims

| Claim | Confidence |
|---|---|
| Spring Boot 4 keeps Java 17 as its minimum | high |
| Jackson 3 moves its packages from `com.fasterxml.jackson` to `tools.jackson`, and writes dates as ISO-8601 text by default | high |
| Undertow is not supported in Spring Boot 4 | high |
| `RestTemplate` gives way to `RestClient`, and `TestRestTemplate` to `RestTestClient` | high |
| Free support for Spring Boot 3.5, the last 3.x release, ended in June 2026 | high |
| Free support ends on 31 July 2027 for 4.1 and on 31 December 2027 for 4.2 | medium: one secondary source |
| Spring recommends constructor injection, and one constructor needs no `@Autowired` | high |
| In the default proxy mode, `@Transactional` applies only to calls that arrive through the proxy | high |

## Links

- https://www.infoq.com/news/2025/11/spring-7-spring-boot-4
- https://www.infoq.com/news/2026/06/spring-boot-4-1
- https://spring.io/blog/2026/11/19/spring-boot-4-2-0-available-now/
- https://docs.spring.io/spring-boot/4.2/reference/using/spring-beans-and-dependency-injection.html
- https://docs.spring.io/spring/reference/7.1/data-access/transaction/declarative/annotations.html
- https://ecorpit.com/spring-boot-4-1-end-of-support-2027/ (support dates)
