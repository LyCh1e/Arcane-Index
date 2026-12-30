---
type: source
title: "Java Platform Releases: JDK 25 to 27"
domain: programming-fundamentals
address: c-000256
status: established
created: 2026-12-27
updated: 2026-12-27
source_type: release notes and news
author: Oracle, OpenJDK, InfoQ
date_published: 2025-09 to 2026-09
url: https://openjdk.org
confidence: high
tags: [source, java, jvm, jdk]
related:
  - "[[modern-java-platform]]"
  - "[[java-virtual-threads]]"
---

# Java Platform Releases: JDK 25 to 27

## Summary

This page groups release material for JDK 25 (September 2025), JDK 26 (March 2026) and JDK 27 (15 September 2026), with references on virtual threads. The InfoQ report on JDK 27 was fetched; the other items were read as search extracts.

## Key Claims

| Claim | Confidence |
|---|---|
| JDK 25 is the first long-term support release since JDK 21 | high |
| JDK 25 finalised scoped values, module imports, compact source files and flexible constructor bodies | high |
| JDK 27 is not a long-term support release and contains nine JEPs, five of them preview or incubator | high |
| JDK 27 makes G1 the default collector everywhere and enables compact object headers by default | high |
| Structured concurrency is still a preview, in its seventh round | high |
| JDK 28 (March 2027) is due to preview value classes from Project Valhalla | medium: planned |
| Since JDK 24, `synchronized` no longer pins a virtual thread to its carrier (JEP 491) | high |
| Virtual threads should not be pooled | high |

JEP 444, the original virtual threads proposal, could not be fetched. Its advice is taken from Oracle's guide and secondary articles that quote it.

## Links

- https://www.infoq.com/news/2026/09/java27-released/
- https://www.infoq.com/news/2025/09/java25-released
- https://docs.oracle.com/en/java/javase/25/migrate/significant-changes-jdk-25.html
- https://docs.oracle.com/en/java/javase/26/core/virtual-threads.html
- https://openjdk.org/jeps/491
- https://sapmachine.io/docs/essential-information-on-virtual-threads
