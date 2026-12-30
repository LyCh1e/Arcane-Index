---
type: source
title: "MariaDB and MySQL Compatibility (2026)"
domain: database-systems
address: c-000270
status: established
created: 2026-12-30
updated: 2026-12-30
source_type: documentation
author: "MariaDB, Percona"
date_published: 2026
url: https://mariadb.com/docs/
confidence: high
tags: [source, mariadb, mysql, compatibility]
related:
  - "[[mysql-and-mariadb-for-developers]]"
---

# MariaDB and MySQL Compatibility (2026)

## Summary

MariaDB's own comparison pages (fetched) and its error reference for snapshot isolation, with a critical article from Percona (search extracts). MariaDB wrote the comparison, so its judgements favour MariaDB; the listed technical differences are checkable facts.

## Key Claims

| Claim | Confidence |
|---|---|
| Most applications written for MySQL run on MariaDB | medium: vendor statement |
| MariaDB's `JSON` is an alias for `LONGTEXT`; MySQL stores a binary format. MariaDB has no `->` or `->>` operators | high |
| MariaDB supports `RETURNING` on `INSERT`, `DELETE` and `REPLACE`, plus sequences and system-versioned tables; MySQL 8.4 does not | high |
| MariaDB does not support `FOR SHARE`; use `LOCK IN SHARE MODE` | high |
| Global transaction identifiers have different formats, so replication cannot be mixed directly | high |
| MySQL 8.4 favours `caching_sha2_password` and disables `mysql_native_password` by default | high |
| Default collations differ (`utf8mb4_0900_ai_ci` and `utf8mb4_uca1400_ai_ci`), so sort order can differ | high |
| `innodb_snapshot_isolation` is on by default from MariaDB 11.8 and raises error 1020 when a row changed after the snapshot | high |

## Contradiction

Community sources date the snapshot isolation default to 11.6.2, and MariaDB's error page says 11.8. Both fit: 11.6 was a short-term release and 11.8 is the first long-term one with it.

## Links

- https://mariadb.com/docs/server/server-management/install-and-upgrade-mariadb/migrating-to-mariadb/moving-from-mysql/mysql-to-mariadb-compatibility-matrix
- https://mariadb.com/docs/server/editions-and-compatibility/comparisons-with-other-databases/incompatibilities-and-feature-differences-between-mariadb-12-3-and-mysql-8-4-lts
- https://mariadb.com/docs/server/reference/error-codes/mariadb-error-codes-1000-to-1099/e1020
- https://www.percona.com/blog/mariadbs-snapshot-isolation-a-fix-that-breaks-more-than-it-fixes/
