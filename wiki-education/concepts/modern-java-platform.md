---
type: concept
title: "Modern Java: Platform, Language and Versions"
domain: programming-fundamentals
address: c-000262
status: established
created: 2026-12-27
updated: 2026-12-27
complexity: medium
sources:
  - "[[java-platform-releases-2025-2026]]"
  - "[[spring-boot-4-releases]]"
tags: [concept, java, jvm, jdk, records, streams]
related:
  - "[[java-virtual-threads]]"
  - "[[spring-boot-fundamentals]]"
  - "[[oop-four-pillars]]"
  - "[[application-and-mobile-languages]]"
  - "[[Java and C++ Concurrency and Generics]]"
---

# Modern Java: Platform, Language and Versions

Java source compiles to bytecode, which the Java Virtual Machine (JVM) runs on any supported system. The JVM interprets code at first, then compiles the parts that run often into machine code. This is why Java services start slowly and speed up as they warm.

> [!note] Evidence
> Statements with a source link were checked in this session. The rest is well-established general knowledge, at medium confidence.

## Versions

| Release | Date | Status |
|---|---|---|
| 17 | September 2021 | LTS; the minimum for Spring Boot 4 |
| 21 | September 2023 | LTS; introduced virtual threads |
| **25** | September 2025 | **Latest LTS; the choice for new projects** |
| 27 | 15 September 2026 | Latest release; not LTS |
| 28 | March 2027 | Planned; previews value classes |

A new version arrives every six months, and a long-term support version every two years (Sources: [[java-platform-releases-2025-2026]], [[spring-boot-4-releases]]).

**JDK 25** finalised scoped values, module imports, compact source files and flexible constructor bodies. **JDK 27** makes G1 the default garbage collector in every environment and turns on compact object headers, which reduce memory use. Preview features need `--enable-preview` and can still change, so keep them out of production (Source: [[java-platform-releases-2025-2026]]).

## The Modern Language

```java
import java.util.List;
import java.util.Map;
import java.util.stream.Collectors;

sealed interface Payment permits Card, PayNow {}
record Card(String lastFour, long cents) implements Payment {}
record PayNow(String phone, long cents) implements Payment {
    PayNow {                                    // compact constructor: validates
        if (cents <= 0) throw new IllegalArgumentException("cents must be positive");
    }
}

public class ModernJava {
    static String describe(Payment p) {
        return switch (p) {                     // exhaustive: no default needed
            case Card c when c.cents() > 100_000 -> "Large card payment";
            case Card(var lastFour, var cents) -> "Card ending " + lastFour;
            case PayNow(var phone, var cents) -> "PayNow to " + phone;
        };
    }

    public static void main(String[] args) {
        var payments = List.of(new Card("4417", 2_500), new PayNow("+65 0000 0000", 900),
                               new Card("1881", 250_000));
        payments.forEach(p -> System.out.println(describe(p)));

        Map<String, Long> totals = payments.stream().collect(Collectors.groupingBy(
            p -> p.getClass().getSimpleName(),
            Collectors.summingLong(p -> switch (p) {
                case Card c -> c.cents();
                case PayNow n -> n.cents();
            })));
        System.out.println(totals.get("Card") + " " + totals.get("PayNow"));
    }
}
```

This program was compiled and run on JDK 21. It uses:

- **Records:** immutable data carriers with a generated constructor, `equals`, `hashCode` and `toString`.
- **Sealed interfaces:** a fixed list of implementations.
- **Pattern matching in `switch`:** the compiler reports a missing case, so adding a payment type shows every place to update.
- **`var`:** inferred types for local variables. Java remains statically typed.

## Essentials for Interviews

| Topic | Key point |
|---|---|
| `==` and `equals` | `==` compares references for objects; `equals` compares content if overridden |
| `equals` and `hashCode` | Override both together, or hash collections misbehave. See [[Hash Tables]] |
| Checked exceptions | The compiler forces handling, as with `IOException`; they signal conditions a caller may recover from |
| Unchecked exceptions | Subclasses of `RuntimeException`; they usually signal a programming error |
| `ArrayList` or `LinkedList` | `ArrayList` in almost every case, because its memory is contiguous |
| `Optional` | A return type for "may be absent"; avoid it for fields and parameters |
| Generics | Types are erased at run time. Producer `extends`, consumer `super` |
| `String` | Immutable; use `StringBuilder` for repeated joining in a loop |
| Streams | Lazy until a terminal operation, and usable once |
| Stack and heap | Local variables live on the thread's stack; objects live on the shared heap |

`ConcurrentHashMap` and bounded generics are covered in [[Java and C++ Concurrency and Generics]].

## Build Tools

**Maven** uses a declarative `pom.xml` and fixed phases such as `test` and `package`. **Gradle** uses a programmable build script and caches work, so large builds are faster. Commit the wrapper (`mvnw` or `gradlew`) so that everyone uses the same version.
