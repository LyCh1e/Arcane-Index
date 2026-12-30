---
type: concept
title: "Application and Mobile Languages"
domain: programming-fundamentals
complexity: medium
address: c-000210
status: established
created: 2026-12-17
updated: 2026-12-27
tags: [concept, programming-fundamentals, programming-languages, java, csharp, go, kotlin, swift, dart]
related:
  - "[[programming-language-classification]]"
  - "[[oop-four-pillars]]"
  - "[[android-architecture]]"
  - "[[server-side-web-development]]"
sources:
  - "[[programming-language-reference-digest-2026]]"
  - "[[memory-safe-roadmaps-2023]]"
  - "[[stack-overflow-developer-survey-2026]]"
  - "[[energy-efficiency-programming-languages]]"
---

# Application and Mobile Languages

These languages are statically typed or mostly so, and manage memory automatically. They trade some control for safety and productivity, which suits business systems, back ends and apps maintained by large teams.

> [!note] Evidence
> Statements with a source link were checked in this session. The other strengths and weaknesses are well-established language characteristics recorded from general knowledge, at medium confidence.

## Back End and Enterprise

| Language | Strengths | Weaknesses | Main uses |
|---|---|---|---|
| **Java** | Portable through the JVM; huge library ecosystem; strong backward compatibility | Verbose; JVM start-up and memory cost | Banking and enterprise back ends, Android (older code), big-data tools |
| **C#** | Modern, consistent language with excellent tooling; cross-platform .NET | Ecosystem centred on Microsoft | Enterprise systems, Windows apps, Unity games |
| **Go** | Simple; fast builds; built-in concurrency; one self-contained binary | Repetitive error handling; few abstractions; large minimum binary | Cloud infrastructure, network services, command-line tools |
| **Scala** | Combines object-oriented and functional styles; strong types | Complex; slow compilation; shrinking mindshare | Data engineering with Spark, distributed back ends |
| **Groovy** | Concise scripting on the JVM | Slower and less type-safe than Java; niche today | Gradle builds, Jenkins pipelines |
| **Visual Basic .NET** | Readable; quick Windows forms | Receives few new features | Maintaining older business software |
| **Delphi / Object Pascal** | Fast native compilation; visual form designer | Small community; commercial tooling | Maintaining Windows desktop software |

Go leaves out exceptions, inheritance and pointer arithmetic on purpose, and names Docker and Kubernetes as examples of its use (Source: [[programming-language-reference-digest-2026]]). See [[kubernetes]].

## Mobile and Cross-Platform

| Language | Strengths | Weaknesses | Main uses |
|---|---|---|---|
| **Kotlin** | Concise; null safety; coroutines; works with Java code | Slower builds than Java; small outside the JVM and Android | Android apps, JVM back ends |
| **Swift** | Safe, readable and fast; works with Objective-C | Centred on Apple platforms; frequent language changes | iOS, macOS and watchOS apps |
| **Objective-C** | Mature; direct access to C | Dated syntax; memory-unsafe parts; replaced by Swift | Maintaining older Apple apps |
| **Dart** | One codebase for several platforms; hot reload | Depends almost entirely on Flutter | Flutter apps |

## Key Points

- Java and C# are used by almost equal shares of respondents (27.6% and 27.1%), but C# is admired more (50.0% against 38.5%) (Source: [[stack-overflow-developer-survey-2026]]).
- Java, Go and C# took roughly two to three times as long as C in one small benchmark set, far closer to C than to Python (Source: [[energy-efficiency-programming-languages]]).
- C#, Go, Java and Swift are all described as memory-safe (Source: [[memory-safe-roadmaps-2023]]).

## Where to Go in This Vault

- Java: [[modern-java-platform]], [[java-virtual-threads]], [[spring-boot-fundamentals]]
- Kotlin and Android: [[android-architecture]], [[kotlin-coroutines]]
- Object-oriented design: [[oop-four-pillars]], [[solid-and-design-patterns]]
