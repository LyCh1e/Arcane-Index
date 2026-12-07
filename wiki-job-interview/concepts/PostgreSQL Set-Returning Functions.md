---
type: concept
title: "PostgreSQL Set-Returning Functions"
domain: database
status: active
created: 2026-12-07
updated: 2026-12-07
tags: [postgresql, plpgsql]
sources: ["[[Technical Assessment Practice Set 2026-12-07]]"]
---

# PostgreSQL Set-Returning Functions

Return **multiple rows** from a PL/pgSQL function with `RETURNS SETOF <type>` or `RETURNS TABLE(...)`, then:

- **`RETURN QUERY`** — append all rows of a query.
- **`RETURN NEXT`** — append one row at a time (inside a loop).

```sql
CREATE FUNCTION get_active_users()
RETURNS TABLE(id INT, name TEXT) AS $$
BEGIN
  RETURN QUERY SELECT u.id, u.name FROM users u WHERE u.active;
END;
$$ LANGUAGE plpgsql;
```

> [!warning] Trap
> "RETURN ARRAY" is not PostgreSQL syntax — an array is **one value in one row**. A plain `RETURN` ends the function.

## Related

- [[SQL Permissions Joins and Window Functions]]
