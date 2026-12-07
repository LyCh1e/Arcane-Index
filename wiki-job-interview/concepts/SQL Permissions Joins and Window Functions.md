---
type: concept
title: "SQL Permissions Joins and Window Functions"
domain: database
status: active
created: 2026-12-07
updated: 2026-12-07
tags: [sql, joins, window-functions]
sources: ["[[Technical Assessment Practice Set 2026-12-07]]"]
---

# SQL Permissions Joins and Window Functions

## GRANT — least privilege

```sql
GRANT SELECT ON reports TO new_user;           -- read-only table
GRANT SELECT, UPDATE ON orders TO new_user;    -- read + modify
```

## Join types

| Join | Returns |
|---|---|
| `INNER JOIN` | matching rows only |
| **`LEFT JOIN`** | **all left rows + matching right rows** (NULLs otherwise) |
| `RIGHT JOIN` | all right rows |
| `FULL OUTER JOIN` | all rows from both |

## Avoiding duplicate rows: `EXISTS` (Active backlogs problem)

Students may share names and have several backlogs. `JOIN` duplicates rows; `DISTINCT name` wrongly merges different students.

```sql
SELECT s.NAME AS STUDENT_NAME
FROM student AS s
WHERE EXISTS (SELECT 1 FROM backlog AS b WHERE b.STUDENT_ID = s.ID)
ORDER BY s.NAME;
```

## Running totals (Family's earning children problem)

Age of each sibling = 15 + cumulative `age_diff`; count ages ≥ 20.

```sql
SELECT COUNT(*) AS count
FROM (
  SELECT 15 + SUM(age_diff) OVER (ORDER BY sibling_rank) AS sibling_age
  FROM siblings
) AS sibling_ages
WHERE sibling_age >= 20;
```

Fallback for MySQL ≤ 5.7: self-join on `younger.sibling_rank <= current.sibling_rank` and `GROUP BY`.

## Related

- [[PostgreSQL Set-Returning Functions]]
- [[Business Intelligence Tools]]
