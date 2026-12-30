---
type: concept
title: "Node.js Runtime and Event Loop"
domain: web-development
address: c-000258
status: established
created: 2026-12-27
updated: 2026-12-27
complexity: medium
sources:
  - "[[nodejs-official-documentation-2026]]"
tags: [concept, nodejs, event-loop, concurrency, javascript]
related:
  - "[[nodejs-backend-frameworks]]"
  - "[[java-virtual-threads]]"
  - "[[server-side-web-development]]"
  - "[[javascript-fundamentals]]"
  - "[[os-processes-and-threads]]"
---

# Node.js Runtime and Event Loop

Node.js runs JavaScript outside the browser. It combines the V8 engine, the libuv library for asynchronous input and output, and a standard library. For basic Express syntax, see [[server-side-web-development]].

> [!note] Evidence
> Statements with a source link were checked in this session. The rest is well-established general knowledge, at medium confidence.

## Two Kinds of Thread

| Thread | Runs | Blocked by |
|---|---|---|
| **Event loop** (one) | All your JavaScript callbacks, and non-blocking network I/O | Long loops, huge `JSON.parse` calls, `*Sync` functions, slow regular expressions |
| **Worker pool** (four by default) | File system calls, `crypto.pbkdf2`, `crypto.scrypt` and similar work | Too many slow tasks at once |

While a callback runs, no other client is served. A server therefore stays fast only when each piece of work is small. An input that makes one callback slow is also a denial-of-service risk (Source: [[nodejs-official-documentation-2026]]).

"Node.js is single-threaded" is a useful shorthand, but not exact: your JavaScript uses one thread by default, while the process uses several.

## Order of Execution

Each turn of the loop passes through phases, and each phase has its own queue (Source: [[nodejs-official-documentation-2026]]):

1. **Timers:** `setTimeout` and `setInterval` callbacks that are due.
2. **Pending callbacks:** some I/O callbacks deferred from the last turn.
3. **Poll:** collects new I/O events and runs their callbacks.
4. **Check:** `setImmediate` callbacks.
5. **Close:** for example, a socket's `close` event.

Two queues run between callbacks, before the loop moves on: `process.nextTick` first, then promise reactions.

```js
import { readFile } from 'node:fs';

readFile(import.meta.filename, () => {
  setTimeout(() => console.log('5 timeout'), 0);
  setImmediate(() => console.log('4 immediate'));
  Promise.resolve().then(() => console.log('3 promise'));
  process.nextTick(() => console.log('2 nextTick'));
  console.log('1 synchronous');
});
```

Run inside an I/O callback, this printed the lines in numbered order in five runs out of five on Node.js 22.24. In the main module of a script, the order of `setTimeout(…, 0)` and `setImmediate` is not fixed.

## Avoiding a Blocked Loop

- Use the asynchronous API; keep `*Sync` calls for start-up code.
- Start independent work together with `Promise.all` instead of awaiting each item in turn.
- Limit the size of request bodies and page through large results.
- Move heavy computation to `worker_threads`, a separate service or a job queue.
- Stream large files with `pipeline` from `node:stream/promises`, which also handles back-pressure.
- Run one process per core, or several containers, to use all the cores of a machine.

## Which Version to Use

Production code should run an LTS release. The LTS lines are 22, 24 and 26, so **26 is the choice for a new project**. From version 27, in April 2027, there is one major release a year and every one becomes LTS. The old rule about even and odd numbers then no longer applies (Source: [[nodejs-official-documentation-2026]]).

## Built-In Features That Replace Packages

| Feature | Replaces | Note |
|---|---|---|
| Running `.ts` files | `ts-node`, `tsx` | Types are removed, **not checked**; run `tsc --noEmit` in CI. Enums do not work |
| `node:test` | Jest, for simple cases | Run with `node --test` |
| `fetch` | `axios`, for simple cases | Does not reject on 4xx or 5xx |
| `--watch`, `--env-file` | `nodemon`, `dotenv` | |
| `node:sqlite` | A SQLite package | Release candidate in 25.7; check its status first |
| `--permission` | None | Restricts file, network and process access |

## Strengths and Limits

**Suits:** APIs that mostly wait for databases and other services, real-time features, and teams that want one language for front end and back end.

**Does not suit:** heavy computation in the request path. The npm ecosystem also brings many indirect dependencies, so commit the lockfile, install with `npm ci` and audit packages. See [[owasp-top-10]].
