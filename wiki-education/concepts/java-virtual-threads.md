---
type: concept
title: "Java Virtual Threads Compared with the Node.js Event Loop"
domain: software-engineering
address: c-000263
status: established
created: 2026-12-27
updated: 2026-12-27
complexity: high
sources:
  - "[[java-platform-releases-2025-2026]]"
  - "[[nodejs-official-documentation-2026]]"
  - "[[spring-boot-4-releases]]"
tags: [concept, java, concurrency, virtual-threads, nodejs, scalability]
related:
  - "[[modern-java-platform]]"
  - "[[nodejs-runtime-and-event-loop]]"
  - "[[spring-boot-fundamentals]]"
  - "[[os-processes-and-threads]]"
  - "[[kotlin-coroutines]]"
  - "[[connection-pool-diagnosis]]"
---

# Java Virtual Threads Compared with the Node.js Event Loop

Virtual threads are lightweight threads managed by the JVM instead of the operating system. They have been final since Java 21. They let a server handle many waiting requests with ordinary blocking code.

> [!note] Evidence
> Statements with a source link were checked in this session. The rest is well-established general knowledge, at medium confidence.

## How They Work

The JVM runs many virtual threads on a few operating system threads, called **carriers**. When a virtual thread blocks on I/O, it leaves its carrier, which picks up another virtual thread.

```java
import java.time.Duration;
import java.time.Instant;
import java.util.concurrent.*;
import java.util.stream.IntStream;

public class Virtual {
    static long run(ExecutorService executor, int tasks) throws Exception {
        var start = Instant.now();
        try (executor) {                        // close() waits for every task
            IntStream.range(0, tasks).forEach(i -> executor.submit(() -> {
                Thread.sleep(Duration.ofMillis(100));   // stands in for a blocking call
                return i;
            }));
        }
        return Duration.between(start, Instant.now()).toMillis();
    }

    public static void main(String[] args) throws Exception {
        System.out.println("200 platform threads: " + run(Executors.newFixedThreadPool(200), 10_000) + " ms");
        System.out.println("virtual threads:      " + run(Executors.newVirtualThreadPerTaskExecutor(), 10_000) + " ms");
    }
}
```

Each of 10,000 tasks waits for 100 ms. Two runs on JDK 21 gave:

| Executor | Time |
|---|---|
| 200 platform threads | about 5,040 ms |
| Virtual threads | 220 to 239 ms |

With 200 threads the tasks go through in 50 batches of 100 ms. The gain comes from **waiting** more cheaply, not from computing faster. The result is from one small test machine.

## Rules

1. **Do not pool them.** Create one for each task (Source: [[java-platform-releases-2025-2026]]).
2. **Limit scarce resources separately.** Use a `Semaphore`, or Spring's `@ConcurrencyLimit`.
3. **Do not use them for heavy computation.** They cannot exceed the number of cores.
4. **Prefer JDK 24 or later.** On JDK 21 to 23, blocking inside `synchronized` pins the virtual thread to its carrier. JEP 491 removed that limit in JDK 24; calls into native code can still pin (Source: [[java-platform-releases-2025-2026]]).
5. **Avoid large thread-local caches**, because there may be a great many threads.

> [!warning] The bottleneck moves
> With thousands of concurrent requests, a database pool of ten connections becomes the queue. See [[connection-pool-diagnosis]].

## Comparison of Concurrency Models

| | Node.js event loop | Platform thread per request | Virtual threads |
|---|---|---|---|
| **Code style** | `async` and `await` | Ordinary blocking code | Ordinary blocking code |
| **Cost of a waiting request** | Very low | A whole operating system thread | Very low |
| **CPU-heavy request** | Stalls every client | Occupies one thread | Occupies one carrier |
| **Uses all cores** | Needs several processes or workers | Yes | Yes |
| **Shared-memory races** | Rare, though state can change across an `await` | Yes | Yes |

Both approaches solve the same problem: a thread should not sit idle while waiting. Node.js does so with callbacks on one thread, and Java does so by making threads cheap. [[kotlin-coroutines]] take a third route, with functions that suspend.

## In Spring Boot

Set `spring.threads.virtual.enabled=true` on Java 21 or later, and Spring MVC handles each request on a virtual thread. This removes much of the reason to choose WebFlux for scale alone. WebFlux still suits streaming and back-pressure.
