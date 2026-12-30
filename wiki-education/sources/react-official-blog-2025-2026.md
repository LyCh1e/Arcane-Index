---
type: source
title: "React Official Blog: 19.3, Compiler 1.0 and the RSC Vulnerability"
domain: web-development
address: c-000254
status: established
created: 2026-12-27
updated: 2026-12-27
source_type: official blog
author: React team
date_published: 2025-10 to 2026-09
url: https://react.dev/blog
confidence: high
tags: [source, react, react-compiler, security]
related:
  - "[[react-fundamentals]]"
  - "[[react-frontend-libraries]]"
---

# React Official Blog: 19.3, Compiler 1.0 and the RSC Vulnerability

## Summary

Three posts from the React team were fetched and read: React 19.3 (9 September 2026), React Compiler 1.0 (7 October 2025) and the critical vulnerability in React Server Components (3 December 2025).

## Key Claims

| Claim | Confidence |
|---|---|
| React 19.3 makes `<ViewTransition>` and Fragment refs stable | high |
| 19.3 adds `browser()` in `react-dom`, which opts a component out of server rendering | high |
| 19.3 lets a Server Component render a Context directly, without a wrapper provider | high |
| React Compiler memoises components and hooks at build time, and supports React 17 and later | high |
| Meta reports up to 12% faster loads and some interactions over 2.5 times faster in the Quest Store | medium: vendor result from one application |
| CVE-2025-55182 is an unauthenticated remote code execution flaw rated CVSS 10.0 | high |
| The flaw affected the `react-server-dom-*` packages at 19.0, 19.1.0, 19.1.1 and 19.2.0, and was fixed in 19.0.1, 19.1.2 and 19.2.1 | high |
| Applications whose React code uses no server were not affected | high |

Two further Server Components flaws, denial of service and source code exposure, were announced on 11 December 2025. That post was not read, so later patches must be applied as well.

The npm registry listed `react` 19.3.1 on 27 December 2026. No version 20 had been announced in the material read.

> [!gap] The 19.3 changelog summary says that calling `use` in a condition now gives a warning, while the same post says that `use(browser())` may be called conditionally. Check the React reference before relying on a conditional `use`.

## Links

- https://react.dev/blog/2026/09/09/react-19-3
- https://react.dev/blog/2025/10/07/react-compiler-1
- https://react.dev/blog/2025/12/03/critical-security-vulnerability-in-react-server-components
