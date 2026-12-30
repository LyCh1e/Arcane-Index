---
type: source
title: "MySQL Reference Manual and Release Model (2026)"
domain: database-systems
address: c-000269
status: established
created: 2026-12-30
updated: 2026-12-30
source_type: documentation
author: Oracle
date_published: 2026
url: https://dev.mysql.com/doc/refman/9.7/en/
confidence: high
tags: [source, mysql, innodb, indexes, isolation-levels]
related:
  - "[[mysql-and-mariadb-for-developers]]"
  - "[[database-indexing-transactions]]"
---

# MySQL Reference Manual and Release Model (2026)

## Summary

Official MySQL manual pages on composite indexes, index extensions, isolation levels and the release model, with Oracle's July 2026 release post. All were read as search extracts.

## Key Claims

| Claim | Confidence |
|---|---|
| MySQL 8.4 and 9.7 are the current long-term support lines; Innovation releases use year and month numbers from 26.7 (July 2026) | high |
| 9.7 is the last line with the old numbering | high |
| A composite index may have up to 16 columns, and any leftmost prefix of it can be used for lookups | high |
| InnoDB appends the primary key columns to every secondary index | high |
| `Using index` in `EXPLAIN` means the query is answered from the index alone | high |
| InnoDB offers four isolation levels, and `REPEATABLE READ` is the default | high |
| Plain `SELECT`s in one `REPEATABLE READ` transaction read the snapshot made by the first read; `READ COMMITTED` takes a new snapshot each time | high |
| The manual advises against mixing locking statements and plain `SELECT`s in one `REPEATABLE READ` transaction | high |

## Links

- https://dev.mysql.com/doc/refman/9.7/en/multiple-column-indexes.html
- https://dev.mysql.com/doc/refman/9.7/en/index-extensions.html
- https://dev.mysql.com/doc/refman/9.7/en/innodb-transaction-isolation-levels.html
- https://dev.mysql.com/doc/refman/26.10/en/mysql-releases.html
- https://blogs.oracle.com/mysql/mysql-july-2026-ga-releases-now-available
