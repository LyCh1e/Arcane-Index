---
type: concept
title: "React Front-End Libraries: Choosing a Stack"
domain: web-development
address: c-000261
status: established
created: 2026-12-27
updated: 2026-12-27
complexity: medium
sources:
  - "[[state-of-react-2025-survey]]"
  - "[[react-official-blog-2025-2026]]"
tags: [concept, react, tanstack-query, zustand, redux, nextjs, vite, frontend]
related:
  - "[[react-fundamentals]]"
  - "[[component-library-distribution-models]]"
  - "[[stale-while-revalidate-client-cache]]"
  - "[[shadcn-ui]]"
  - "[[vite]]"
---

# React Front-End Libraries: Choosing a Stack

React handles only the interface. Routing, server data, shared state and forms come from other libraries. The best starting point is the kind of state involved, not a list of popular packages.

> [!note] Evidence
> Statements with a source link were checked in this session. The rest is well-established general knowledge, at medium confidence.

## Sort the State First

| Kind of state | Example | Tool |
|---|---|---|
| **Local** | An open menu | `useState` |
| **Server** | A list of orders | TanStack Query, SWR, or the framework's loader |
| **URL** | Filters, page number | The router's search parameters |
| **Form** | Unsaved input | React Hook Form |
| **Shared client** | Theme, shopping basket | Context, Zustand or Redux Toolkit |

Server state is a cached copy of data that the back end owns, so it goes out of date. Keeping it in Redux or Zustand means writing the caching, retry and refresh logic by hand. Once it moves to a dedicated library, little shared state usually remains: 34% of surveyed developers use no state library at all (Source: [[state-of-react-2025-survey]]).

## Libraries by Job

| Job | Default choice | Alternatives | Usage in survey |
|---|---|---|---|
| Server data | **TanStack Query** | SWR, RTK Query | 68% |
| Shared state | **Zustand** | Redux Toolkit, Jotai | No 2025 figure found |
| Forms | **React Hook Form** with Zod | TanStack Form | 74% |
| Routing | **React Router** | TanStack Router | Not found |
| Full-stack framework | **Next.js** | React Router in framework mode, TanStack Start | Not found |
| Build tool | **Vite** | Turbopack inside Next.js | 92% |
| Unit tests | **Vitest** with Testing Library | Jest | 60% |
| End-to-end tests | **Playwright** | Cypress | 52% |
| Animation | **Motion** | CSS, `<ViewTransition>` | 55% |

Usage figures are from [[state-of-react-2025-survey]]. The default choices are a judgement made here, based on usage, sentiment and fit.

For components, see [[shadcn-ui]], [[radix-themes]], [[base-ui]] and [[component-library-distribution-models]]. For motion, see [[ui-animation-principles]].

## TanStack Query in Brief

- The **query key** identifies the cached data; include every variable that the request uses.
- Data is stale at once by default. It is shown immediately and refreshed in the background, which is the pattern in [[stale-while-revalidate-client-cache]].
- `staleTime` is how long data counts as fresh. `gcTime` is how long unused data stays in memory.
- After a write, call `invalidateQueries` so that the affected lists reload.

## Zustand or Redux Toolkit?

- **Zustand:** a small store with no provider and very little code. Select only the field you need, as in `useStore((s) => s.count)`, to avoid extra renders.
- **Redux Toolkit:** stricter structure, strong developer tools and a clear history of actions. It suits large teams and complex client logic, and is common in existing enterprise code.
- **Context:** good for values that seldom change. Every reader renders again when the value changes.

## Two Sensible Stacks

**Dashboard or internal tool with a separate API** (Spring Boot, Express or FastAPI): Vite, TypeScript, React Router, TanStack Query, React Hook Form, Zod and shadcn/ui.

**Public site that needs search ranking:** Next.js with TypeScript, using Server Components for reads and TanStack Query only where the client needs live data.

Create React App is retired, so new projects should not use it. See [[vite-react-spa-migration]] for a past migration in this vault.
