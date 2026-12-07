---
type: concept
title: "REST API Fundamentals"
domain: web
status: active
created: 2026-12-07
updated: 2026-12-07
tags: [rest, api, express, java-ee]
sources: ["[[Technical Assessment Practice Set 2026-12-07]]"]
---

# REST API Fundamentals

## Authentication methods (Q: John's RESTful app)

All four are common → **All of these**.

| Method | How it works |
|---|---|
| HTTP Basic auth | Base64 `user:pass` in `Authorization` header — HTTPS only |
| API keys | Static key in header/query — service-to-service |
| JWT | Signed, stateless token carrying claims |
| Access tokens | Usually OAuth 2.0 `Authorization: Bearer <token>` |

## Express optional route parameters

```js
app.get('/myapi/:name?', (req, res) =>
  res.json({ message: `myapi ${req.params.name || 'xyz'}!` }));
```

| URL | Response |
|---|---|
| `http://localhost:1331/myapi/` | `{"message":"myapi xyz!"}` (default) |
| `http://localhost:1331/myapi/abc/` | `{"message":"myapi abc!"}` |
| `http://://:1331/myapi/` | invalid URL (no host) |

## Java EE: which spec does REST?

**JAX-RS** (Java API for RESTful Web Services) — `@Path`, `@GET`, `@Produces`; implementations Jersey, RESTEasy.

| Spec | Purpose |
|---|---|
| JPA | ORM / persistence |
| JSON-P / JSON-B | JSON parsing & binding |
| JAX-WS | **SOAP** web services |
| **JAX-RS** | **REST** web services |

## JSON

A lightweight, text-based **data-exchange format**, easy for humans and machines to read and write. Not a programming language, database or markup language.

## Related

- [[Frontend HTML CSS and JavaScript]]
- [[SQL Permissions Joins and Window Functions]]
