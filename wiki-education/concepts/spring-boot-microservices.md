---
type: concept
title: "Spring Boot Microservices: Clients, Resilience and Events"
domain: software-engineering
address: c-000272
status: established
created: 2026-12-30
updated: 2026-12-30
complexity: high
sources:
  - "[[spring-cloud-2026-and-circuit-breaker]]"
  - "[[microservices-patterns-richardson-fowler]]"
tags: [concept, spring-boot, spring-cloud, microservices, resilience4j]
related:
  - "[[spring-boot-fundamentals]]"
  - "[[microservices-architecture]]"
  - "[[java-virtual-threads]]"
  - "[[intern-prep-fund-order-worked-example]]"
---

# Spring Boot Microservices: Clients, Resilience and Events

> [!note] Evidence
> Statements with a source link were checked in this session. The rest is well-established general knowledge, at medium confidence.

Each microservice is an ordinary Spring Boot application (see [[spring-boot-fundamentals]]). Spring Cloud adds the parts that a distributed system needs.

| Need | Spring tool |
|---|---|
| One entry point | Spring Cloud Gateway |
| Shared settings | Spring Cloud Config, or Kubernetes ConfigMaps |
| Finding services | Kubernetes DNS, Consul or Eureka |
| Calling a service | `@HttpExchange` interface or `RestClient` |
| Surviving its failure | Spring Cloud Circuit Breaker with Resilience4j |
| Messages | Spring for Apache Kafka, or Spring Cloud Stream |
| Health and metrics | Spring Boot Actuator |

**Match the versions.** Each Spring Cloud train supports only certain Spring Boot versions. Version 2026.0 pairs with Spring Boot 4.2, and 2025.1 with 4.0 and 4.1 (Source: [[spring-cloud-2026-and-circuit-breaker]]).

## Calling Another Service

Declare an interface and Spring generates the client. The circuit breaker wraps the call.

```java
record Price(String fundCode, BigDecimal value) {}

@HttpExchange("/api/prices")
interface PriceApi {                  // Spring generates the HTTP client
    @GetExchange("/{fundCode}")
    Price latest(@PathVariable String fundCode);
}

@Configuration
@ImportHttpServices(group = "price", types = PriceApi.class)
class PriceClientConfig {}

@Service
class PriceService {
    private final PriceApi api;
    private final CircuitBreakerFactory<?, ?> breakers;

    PriceService(PriceApi api, CircuitBreakerFactory<?, ?> breakers) {
        this.api = api;
        this.breakers = breakers;
    }

    Optional<Price> latest(String fundCode) {
        return breakers.create("price").run(
            () -> Optional.of(api.latest(fundCode)),   // the remote call
            error -> Optional.empty());                // the fallback
    }
}
```

The base address and timeouts belong in the configuration for the `price` group. Always set a read timeout.

**Choose an honest fallback.** An empty result that the page shows as "price unavailable" is safe. Inventing a price of zero is not.

## Saving Data and an Event Together

```java
@Service
class OrderService {
    private final FundOrderRepository orders;
    private final OutboxRepository outbox;

    OrderService(FundOrderRepository orders, OutboxRepository outbox) {
        this.orders = orders;
        this.outbox = outbox;
    }

    @Transactional(readOnly = true)
    public List<OrderResponse> list(Long customerId) {
        return orders.findByCustomerIdOrderByCreatedAtDesc(customerId)
                     .stream().map(OrderResponse::from).toList();
    }

    @Transactional                    // both rows commit, or neither does
    public OrderResponse place(Long customerId, PlaceOrder request) {
        FundOrder order = orders.save(
            new FundOrder(customerId, request.fundCode(), request.amount()));
        outbox.save(new OutboxEvent("OrderPlaced", order.getId()));
        return OrderResponse.from(order);
    }
}
```

A separate relay publishes the unsent rows, as described in [[microservices-architecture]].

## Common Mistakes

- **A remote call inside `@Transactional`.** The database connection is held while the network waits. See [[saga-pattern]] for the measured effect.
- **Retrying a payment without an idempotency key.** The first attempt may have worked, although its reply was lost.
- **Sharing one database between services.** A schema change then breaks several teams.
- **Trusting the customer identifier in the request body.** Take it from the verified token.
- **Falling behind on patches.** The 2026.0.0 release fixed several flaws in the Gateway and Config Server (Source: [[spring-cloud-2026-and-circuit-breaker]]).
