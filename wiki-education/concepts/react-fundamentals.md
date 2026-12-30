---
type: concept
title: "React Fundamentals: Components, State, Effects and React 19"
domain: web-development
address: c-000260
status: established
created: 2026-12-27
updated: 2026-12-27
complexity: medium
sources:
  - "[[react-official-blog-2025-2026]]"
  - "[[state-of-react-2025-survey]]"
tags: [concept, react, hooks, react-compiler, server-components, frontend]
related:
  - "[[react-frontend-libraries]]"
  - "[[javascript-fundamentals]]"
  - "[[component-library-distribution-models]]"
  - "[[vite-react-spa-migration]]"
  - "[[react-spring-boot-express-worked-example]]"
---

# React Fundamentals: Components, State, Effects and React 19

React is a JavaScript library for building user interfaces from components. A component is a function that takes **props** and returns a description of the interface. When state changes, React calls the function again and updates only the parts of the page that differ.

> [!note] Evidence
> Statements with a source link were checked in this session. The rest is well-established general knowledge, at medium confidence.

## Core Rules

- **Rendering must be pure.** The same props and state give the same output, with no side effects during rendering.
- **State is a snapshot.** Setting state schedules a new render; the variable does not change in the current one.
- **Never mutate state.** Pass a new object or array.
- **Data flows down and events flow up.** To share state, lift it to the nearest common parent.
- **Lists need stable keys.** Use an identifier from the data, not the array index, if items can move.
- **Call Hooks at the top level**, never in a condition or loop.

```jsx
function Counter() {
  const [count, setCount] = useState(0);
  // The function form uses the latest value, so two calls add two.
  const addTwo = () => { setCount((c) => c + 1); setCount((c) => c + 1); };
  return <button onClick={addTwo}>{count}</button>;
}
```

## Main Hooks

| Hook | Purpose |
|---|---|
| `useState` | A value that belongs to one component |
| `useReducer` | State with several related updates |
| `useContext` | A value read by many descendants, such as a theme |
| `useRef` | A value or DOM node that does not cause a render |
| `useEffect` | Synchronising with something outside React |
| `useTransition` | Marking an update as non-urgent |
| `useActionState`, `useOptimistic` | Form submissions and instant feedback (React 19) |

## Effects Are for External Systems

An effect connects a component to something React does not control, such as a socket, a timer or a browser API. It should return a clean-up function.

Two common uses are mistakes:

- **Deriving data.** Calculate it during rendering instead of copying it into state.
- **Fetching data by hand.** A simple `useEffect` fetch lacks caching and retries, and can show an old response after a newer one. Use a library, as described in [[react-frontend-libraries]].

## React Compiler

React Compiler 1.0 adds memoisation at build time, so components skip unnecessary work without `useMemo`, `useCallback` or `memo`. It supports React 17 and later. The React team advises relying on it in new code, keeping the manual Hooks for cases that need precise control, and leaving existing memoisation in place unless its removal is tested (Source: [[react-official-blog-2025-2026]]).

## What React 19.3 Added

- **`<ViewTransition>`** animates elements as they enter, leave, move or resize, using the browser's View Transition API.
- **Fragment refs** act on a group of siblings without a wrapper element.
- **`use(browser())`** keeps a component out of server rendering.
- **Trusted Types** objects now pass through to the browser unchanged.

(Source: [[react-official-blog-2025-2026]])

## Where Components Render

| Approach | How it works | Suits |
|---|---|---|
| **Client-side (SPA)** | The browser builds the page | Dashboards and internal tools behind a login |
| **Server-side (SSR)** | The server sends HTML, then React attaches to it | Public pages that need fast first display and search ranking |
| **Server Components** | Some components run only on the server and send no JavaScript | Content-heavy pages in a framework such as Next.js |

`'use client'` marks the boundary where client code begins. `'use server'` marks functions the client may call. **Treat every such function as a public endpoint:** check authentication, authorisation and input inside it.

> [!warning] Security
> CVE-2025-55182 allowed remote code execution, without logging in, in applications that support React Server Components. It was rated 10.0 out of 10. Client-only applications were not affected (Source: [[react-official-blog-2025-2026]]). Keep React and the framework on their latest patches.

React escapes text by default, which prevents most cross-site scripting. `dangerouslySetInnerHTML` and unchecked `javascript:` links bypass that protection.
