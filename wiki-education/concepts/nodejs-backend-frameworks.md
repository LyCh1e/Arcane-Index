---
type: concept
title: "Node.js Back-End Frameworks: Express, Fastify, NestJS and Hono"
domain: web-development
address: c-000259
status: established
created: 2026-12-27
updated: 2026-12-27
complexity: medium
sources:
  - "[[nodejs-framework-comparisons-2026]]"
  - "[[nodejs-official-documentation-2026]]"
tags: [concept, nodejs, express, fastify, nestjs, hono, rest-api]
related:
  - "[[nodejs-runtime-and-event-loop]]"
  - "[[spring-boot-fundamentals]]"
  - "[[server-side-web-development]]"
  - "[[react-spring-boot-express-worked-example]]"
---

# Node.js Back-End Frameworks: Express, Fastify, NestJS and Hono

A framework adds routing, middleware, validation and error handling to Node.js. The four below differ mainly in how much structure they impose.

> [!note] Evidence
> Statements with a source link were checked in this session. The rest is well-established general knowledge, at medium confidence.

## Comparison

| | Express 5 | Fastify 5 | NestJS 12 | Hono 5 |
|---|---|---|---|---|
| **Style** | Minimal, unopinionated | Minimal, driven by schemas | Full structure: modules, controllers, providers | Minimal, built on web-standard `Request` and `Response` |
| **Validation** | Add a library such as Zod | JSON Schema built in | Pipes, usually with `class-validator` | Add a validator |
| **Logging** | Add a library | Pino built in | Built in | Middleware |
| **Runs on** | Node.js | Node.js | Node.js, on Express or Fastify | Node.js, Bun, Deno, Cloudflare Workers |
| **Main strength** | Familiar; most tutorials and middleware | Speed and typed schemas | Consistent structure for large teams | Portable to edge platforms |
| **Main weakness** | Every team invents its own structure | Smaller ecosystem | Most concepts to learn; relies on decorators | Youngest ecosystem of the four |

Versions, built-in features and the default NestJS adapter are from [[nodejs-framework-comparisons-2026]].

## Choosing

- **Learning, or a small API:** Express.
- **A new API where validation and speed matter:** Fastify.
- **A large codebase or many developers:** NestJS. Its dependency injection and controllers resemble [[spring-boot-fundamentals|Spring Boot]], so knowledge transfers both ways.
- **Edge or serverless platforms:** Hono.

Do not choose on requests per second alone. The benchmarks measure tiny responses, and a database query usually costs far more than the framework does.

## What Changed in Express 5

- **Rejected promises reach the error handler.** An `async` route that throws no longer needs a wrapper or `try`/`catch`. The worked example tests this.
- **Path syntax is stricter.** A wildcard needs a name: `/*splat`, not `*`.
- **`req.body` is `undefined` when no body was parsed**, even with `express.json()` in place. In Express 4 the parser set it to `{}`, so older code may now fail. Use `req.body?.title`.

See [[react-spring-boot-express-worked-example]] for a tested Express 5 API.

## Production Checklist

1. Validate every input against a schema ([[secure-input-validation]]).
2. Register one error handler last, and never return stack traces.
3. Set security headers, for example with `helmet`, and configure CORS narrowly.
4. Add rate limits and body size limits.
5. Log as JSON with a request identifier.
6. On `SIGTERM`, stop accepting connections, finish open requests and close the database pool.
