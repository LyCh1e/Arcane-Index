---
type: concept
title: "MySQL and MariaDB for Application Developers"
domain: database-systems
address: c-000273
status: established
created: 2026-12-30
updated: 2026-12-30
complexity: high
sources:
  - "[[mysql-reference-manual-2026]]"
  - "[[mariadb-mysql-compatibility-2026]]"
tags: [concept, mysql, mariadb, innodb, indexes, isolation-levels, sql]
related:
  - "[[relational-algebra-and-sql]]"
  - "[[database-indexing-transactions]]"
  - "[[query-plans-and-slow-queries]]"
  - "[[n-plus-one-query-problem]]"
  - "[[SQL Permissions Joins and Window Functions]]"
  - "[[intern-prep-fund-order-worked-example]]"
---

# MySQL and MariaDB for Application Developers

> [!note] Evidence
> Statements with a source link were checked in this session. The rest is well-established general knowledge, at medium confidence.

MariaDB began in 2009 as a fork of MySQL. Everyday SQL is nearly identical, and both use the InnoDB storage engine. The differences appear at the edges.

## Versions

| | Long-term support lines | Newest |
|---|---|---|
| **MySQL** | 8.4 and 9.7 | 26.10, numbered by year and month |
| **MariaDB** | 11.8 and 12.3 among others | Not checked |

MySQL changed its numbering with 26.7 in July 2026 (Source: [[mysql-reference-manual-2026]]).

## Where They Differ

| Topic | MySQL | MariaDB |
|---|---|---|
| `JSON` | Binary format | Alias for `LONGTEXT` |
| `->` and `->>` | Yes | No; use `JSON_EXTRACT` and `JSON_VALUE` |
| `INSERT … RETURNING` | No (checked for 8.4) | Yes |
| Shared row lock | `FOR SHARE` | `LOCK IN SHARE MODE` |
| Measured plan | `EXPLAIN ANALYZE` | `ANALYZE SELECT …` |
| Changed row in a snapshot | Statement continues on the newest version | Error 1020 from 11.8; retry the transaction |
| Default login method | `caching_sha2_password` | `mysql_native_password` or `unix_socket` |

(Source: [[mariadb-mysql-compatibility-2026]]; the `ANALYZE` row is general knowledge.)

**Practical rule:** test against the same product and version as production.

## Joins: Where the Filter Goes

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

With the sample data in [[intern-prep-fund-order-worked-example]] this returns Ben (1 order, 1,200), Aisha (2, 800) and Chen (0, 0). Moving the status test to `WHERE` removes Chen, because his `status` is `NULL` and `NULL <> 'CANCELLED'` is not true.

## Indexes in InnoDB

- **The table is stored in primary key order.** This is the *clustered index*.
- **A secondary index stores the primary key** beside its own columns, so a lookup may need two steps: index, then table (Source: [[mysql-reference-manual-2026]]).
- **A covering index** holds every column that the query needs, so the second step disappears. `EXPLAIN` shows `Using index`.
- **Keep the primary key short**, because every secondary index repeats it.

For `INDEX (customer_id, created_at)`:

| Condition | Index lookup? |
|---|---|
| `customer_id = 1` | Yes |
| `customer_id = 1 AND created_at > '2027-01-01'` | Yes, both columns |
| `created_at > '2027-01-01'` | No: not a leftmost prefix |
| `YEAR(created_at) = 2027` | No: the function hides the column |

Put equality columns first and the range column last.

## Transactions

| Level | Dirty read | Non-repeatable read | Snapshot taken |
|---|---|---|---|
| `READ UNCOMMITTED` | Possible | Possible | None |
| `READ COMMITTED` | No | Possible | Every read |
| `REPEATABLE READ` (default) | No | No, for plain reads | First read |
| `SERIALIZABLE` | No | No | Reads also lock |

**Lost updates.** Reading a balance, subtracting in Java and writing it back can overwrite another change. Let the database do it in one statement:

```sql
UPDATE accounts
SET balance = balance - 500
WHERE id = 1 AND balance >= 500;   -- 0 rows changed means not enough money
```

Alternatives are `SELECT … FOR UPDATE`, or a `version` column checked on write (`@Version` in JPA).

**Deadlocks are normal.** InnoDB cancels one transaction with error 1213. Keep transactions short, lock rows in a fixed order and retry.

## Reading `EXPLAIN`

| Column | Good sign | Warning sign |
|---|---|---|
| `type` | `const`, `ref`, `range` | `ALL`: the whole table is read |
| `key` | An index name | `NULL` |
| `rows` | Close to the rows returned | Far more than returned |
| `Extra` | `Using index` | `Using filesort` or `Using temporary` on many rows |

## Habits

- Use `DECIMAL` for money, never `FLOAT`.
- Use `utf8mb4`; the old `utf8` cannot store every character.
- Pass values as parameters, never by joining strings, to prevent SQL injection.
- Change the schema through migration files (Flyway or Liquibase), not by hand.
