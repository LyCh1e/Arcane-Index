---
type: example
title: "Intern Prep Worked Example: Placing a Fund Order from React to MariaDB"
domain: software-engineering
address: c-000274
status: established
created: 2026-12-30
updated: 2026-12-30
source: "[[research-react-spring-microservices-mysql]]"
tags: [example, intern-prep, react, spring-boot, mysql, mariadb, outbox]
related:
  - "[[react-fundamentals]]"
  - "[[spring-boot-fundamentals]]"
  - "[[spring-boot-microservices]]"
  - "[[microservices-architecture]]"
  - "[[mysql-and-mariadb-for-developers]]"
  - "[[react-spring-boot-express-worked-example]]"
---

# Intern Prep Worked Example: Placing a Fund Order from React to MariaDB

One small feature, followed through every layer: a customer places an order for a fund and sees it in a list. The domain is invented for practice and does not describe any bank's real system.

> [!note] What was tested
> - The React component passed the TypeScript strict check (React 19, TanStack Query 5).
> - The Java files passed a syntax check only. **They were not compiled against Spring**, because the Maven repository could not be reached.
> - The SQL was parsed as MySQL, and the queries were run on SQLite with the sample data. They were not run on a real MySQL or MariaDB server.

```mermaid
sequenceDiagram
  participant U as React
  participant G as Gateway
  participant O as Order service
  participant D as MariaDB
  U->>G: POST /api/orders with token
  G->>O: forward
  O->>O: validate the body
  O->>D: BEGIN, insert order and outbox row, COMMIT
  O-->>U: 201 Created, status PENDING
  U->>G: GET /api/orders (list refreshed)
```

## 1. Tables

```sql
CREATE TABLE customers (
  id   BIGINT PRIMARY KEY AUTO_INCREMENT,
  name VARCHAR(100) NOT NULL
);

CREATE TABLE fund_orders (
  id          BIGINT PRIMARY KEY AUTO_INCREMENT,
  customer_id BIGINT NOT NULL,
  fund_code   VARCHAR(10) NOT NULL,
  amount      DECIMAL(12,2) NOT NULL,          -- never FLOAT for money
  status      VARCHAR(20) NOT NULL DEFAULT 'PENDING',
  created_at  DATETIME NOT NULL DEFAULT CURRENT_TIMESTAMP,
  FOREIGN KEY (customer_id) REFERENCES customers(id),
  INDEX idx_customer_created (customer_id, created_at)
);

CREATE TABLE outbox_events (
  id           BIGINT PRIMARY KEY AUTO_INCREMENT,
  type         VARCHAR(50) NOT NULL,
  order_id     BIGINT NOT NULL,
  published_at DATETIME NULL                   -- NULL means not sent yet
);
```

## 2. Entities, Repositories and Records

```java
@Entity
@Table(name = "fund_orders")          // "order" is a reserved word in SQL
class FundOrder {
    @Id @GeneratedValue(strategy = GenerationType.IDENTITY)
    private Long id;
    private Long customerId;
    private String fundCode;
    private BigDecimal amount;
    private String status = "PENDING";
    private LocalDateTime createdAt = LocalDateTime.now();

    protected FundOrder() {}          // required by JPA

    FundOrder(Long customerId, String fundCode, BigDecimal amount) {
        this.customerId = customerId;
        this.fundCode = fundCode;
        this.amount = amount;
    }

    Long getId() { return id; }
    String getFundCode() { return fundCode; }
    BigDecimal getAmount() { return amount; }
    String getStatus() { return status; }
}

@Entity
@Table(name = "outbox_events")
class OutboxEvent {
    @Id @GeneratedValue(strategy = GenerationType.IDENTITY)
    private Long id;
    private String type;
    private Long orderId;
    private LocalDateTime publishedAt;

    protected OutboxEvent() {}

    OutboxEvent(String type, Long orderId) {
        this.type = type;
        this.orderId = orderId;
    }
}

interface FundOrderRepository extends JpaRepository<FundOrder, Long> {
    // Spring Data writes the SQL from the method name.
    List<FundOrder> findByCustomerIdOrderByCreatedAtDesc(Long customerId);
}

interface OutboxRepository extends JpaRepository<OutboxEvent, Long> {}

record PlaceOrder(@NotBlank String fundCode,
                  @NotNull @Positive BigDecimal amount) {}

record OrderResponse(Long id, String fundCode, BigDecimal amount, String status) {
    static OrderResponse from(FundOrder o) {
        return new OrderResponse(o.getId(), o.getFundCode(), o.getAmount(), o.getStatus());
    }
}
```

## 3. Service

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

## 4. Controller

```java
@RestController
@RequestMapping("/api/orders")
class OrderController {
    private final OrderService service;

    OrderController(OrderService service) { this.service = service; }

    @GetMapping
    List<OrderResponse> list(@AuthenticationPrincipal Jwt user) {
        return service.list(customerId(user));
    }

    @PostMapping
    ResponseEntity<OrderResponse> place(@AuthenticationPrincipal Jwt user,
                                        @Valid @RequestBody PlaceOrder request) {
        OrderResponse order = service.place(customerId(user), request);
        return ResponseEntity.created(URI.create("/api/orders/" + order.id()))
                             .body(order);
    }

    // Identity comes from the verified token, never from the request body.
    private static Long customerId(Jwt user) {
        return Long.valueOf(user.getSubject());
    }
}
```

## 5. React

```tsx
import { useState, type FormEvent } from 'react';
import { useMutation, useQuery, useQueryClient } from '@tanstack/react-query';

type Order = { id: number; fundCode: string; amount: number; status: string };

async function request<T>(url: string, init?: RequestInit): Promise<T> {
  const res = await fetch(url, init);
  if (!res.ok) throw new Error(`HTTP ${res.status}`); // fetch does not reject on 4xx or 5xx
  return res.json() as Promise<T>;
}

export function Orders() {
  const queryClient = useQueryClient();
  const [amount, setAmount] = useState('');            // local state

  const orders = useQuery({                            // server state
    queryKey: ['orders'],
    queryFn: () => request<Order[]>('/api/orders'),
  });

  const place = useMutation({
    mutationFn: (value: number) =>
      request<Order>('/api/orders', {
        method: 'POST',
        headers: { 'Content-Type': 'application/json' },
        body: JSON.stringify({ fundCode: 'SGEQ', amount: value }),
      }),
    onSuccess: () => {
      setAmount('');
      return queryClient.invalidateQueries({ queryKey: ['orders'] });
    },
  });

  function submit(event: FormEvent) {
    event.preventDefault();
    place.mutate(Number(amount));
  }

  if (orders.isPending) return <p>Loading…</p>;
  if (orders.isError) return <p role="alert">Could not load orders.</p>;

  // Derived during render, so it can never be out of date.
  const pending = orders.data.filter((o) => o.status === 'PENDING').length;

  return (
    <>
      <form onSubmit={submit}>
        <label>
          Amount <input value={amount} onChange={(e) => setAmount(e.target.value)} />
        </label>
        <button disabled={place.isPending}>Place order</button>
      </form>
      {place.isError && <p role="alert">Could not place the order.</p>}
      <p>{pending} pending</p>
      <ul>{orders.data.map((o) => <li key={o.id}>{o.fundCode}: {o.amount} ({o.status})</li>)}</ul>
    </>
  );
}
```

## 6. Queries to Practise

```sql
INSERT INTO customers (id, name) VALUES (1, 'Aisha'), (2, 'Ben'), (3, 'Chen');

INSERT INTO fund_orders (id, customer_id, fund_code, amount, status, created_at) VALUES
  (1, 1, 'SGEQ',  500.00, 'SETTLED',   '2027-01-04 09:00:00'),
  (2, 1, 'ASBD',  300.00, 'SETTLED',   '2027-01-05 10:00:00'),
  (3, 2, 'SGEQ', 1200.00, 'PENDING',   '2027-01-05 11:00:00'),
  (4, 1, 'SGEQ',  200.00, 'CANCELLED', '2027-01-06 09:30:00');
```

**Total per customer, including customers with none** gives Ben 1 / 1,200, Aisha 2 / 800, Chen 0 / 0:

```sql
SELECT c.name,
       COUNT(o.id)                AS orders,
       COALESCE(SUM(o.amount), 0) AS total
FROM customers c
LEFT JOIN fund_orders o
       ON o.customer_id = c.id
      AND o.status <> 'CANCELLED'   -- in ON, so Chen is kept
GROUP BY c.id, c.name
ORDER BY total DESC;
```

**Latest order per customer** gives order 4 for customer 1 and order 3 for customer 2:

```sql
WITH ranked AS (
  SELECT o.*,
         ROW_NUMBER() OVER (PARTITION BY customer_id
                            ORDER BY created_at DESC) AS rn
  FROM fund_orders o
)
SELECT customer_id, id, fund_code, status
FROM ranked
WHERE rn = 1
ORDER BY customer_id;
```

**Running total for one customer** gives 500, 800, 1,000:

```sql
SELECT id, amount,
       SUM(amount) OVER (ORDER BY created_at) AS running_total
FROM fund_orders
WHERE customer_id = 1
ORDER BY created_at;
```

## What to Notice

- The database transaction covers two inserts and no network call.
- The reply says `PENDING`, because other services finish the work later.
- The identity comes from the token, not the body. Otherwise anyone could order for someone else.
- A double click can send two orders. The disabled button helps, but the real protection is an idempotency key with a unique index.

## Exercises

1. Add an `idempotency_key` column with a unique index, and return the first order when the key repeats.
2. Write the relay that reads rows where `published_at IS NULL`.
3. Add `GET /api/orders/{id}`, returning 404 when the order belongs to another customer.
4. Run `EXPLAIN` on the list query with and without `idx_customer_created`.
