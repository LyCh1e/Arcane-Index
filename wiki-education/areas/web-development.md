---
type: area
status: established
title: "Web Development"
domain: web-development
source: [[sources/INF1005-web-systems-technologies]]
updated: 2026-12-27
tags: [area, web-development]
---

# Web Development

**Source**: INF1005 — *Fundamentals of Web Development* (Connolly & Hoar, 3rd Ed.), SIT.

---

## What I Know

The full web stack from network fundamentals to modern frameworks. The Internet (1969) is the infrastructure; the Web (1989, Berners-Lee) is the application. INF1005 covers 21 chapters spanning HTML/CSS, JavaScript, PHP, Node.js, MySQL, security, and DevOps.

**Core model**: browser (client) ↔ HTTP ↔ server. The client renders HTML/CSS/JS; the server processes requests, queries databases, and returns responses. Security threats originate wherever user input crosses a trust boundary.

---

## Concept Pages

| Page | What It Covers |
|------|---------------|
|[[web-fundamentals\|Web Fundamentals]]] | TCP/IP model, DNS resolution, URLs, HTTP methods/status codes, browser rendering |
|[[html-and-css\|HTML and CSS]]] | Semantic HTML5, tables, forms, CSS selectors/cascade/box model, Flexbox, Grid, responsive design, WCAG |
|[[javascript-fundamentals\|JavaScript Fundamentals]]] | Types, closures, DOM, events, async/await, Fetch API, ES6 modules, browser APIs |
|[[server-side-web-development\|Server-Side Development]]] | PHP, LAMP stack, MySQL/PDO, Node.js, Express, REST API, WebSockets, NoSQL |
|[[web-security-and-devops\|Web Security & DevOps]]] | CIA/STRIDE, XSS/SQLi/CSRF defences, TLS, bcrypt, CI/CD, hosting, DNS records |
| [[component-library-distribution-models\|Component Library Distribution Models]] | Headless, packaged and open-code libraries; [[shadcn-ui]] compared with [[radix-themes]] |
| [[ui-animation-principles\|UI Animation Principles]] | When to animate, easing, duration, performance and reduced motion; tools include [[base-ui]], [[magic-ui]] and [[number-flow]] |
| [[nodejs-runtime-and-event-loop\|Node.js Runtime and Event Loop]] | Two kinds of thread, phases, blocking, versions, built-in tools |
| [[nodejs-backend-frameworks\|Node.js Back-End Frameworks]] | Express 5, Fastify, NestJS and Hono compared |
| [[react-fundamentals\|React Fundamentals]] | State, Hooks, effects, compiler, React 19.3, Server Components |
| [[react-frontend-libraries\|React Front-End Libraries: Choosing a Stack]] | Kinds of state, TanStack Query, Zustand, forms, routing, testing |
| [[react-spring-boot-express-worked-example\|Worked Example: One React Client, Two Back Ends]] | A tested React client for an Express or Spring Boot API |

---

## Key Ideas

- **Separation of concerns**: HTML = structure, CSS = presentation, JavaScript = behaviour. Mixing them causes maintenance problems
- **Validation layers**: HTML5 (hint) → JavaScript (UX) → server-side (only guaranteed). Never rely solely on client-side validation
- **Security principle**: treat all user input as hostile until sanitised. `htmlspecialchars()` for XSS; prepared statements for SQLi; CSRF tokens for form submissions
- **Node.js event loop**: single-threaded but non-blocking — delegates I/O to OS, then processes callbacks; scales better than thread-per-request (PHP/Apache) model
- **REST is a contract**: both server (Express route) and client (Retrofit/Fetch) agree on URL pattern, HTTP verb, and JSON shape

---

## Cross-Domain Connections

-[[web-security-ssdlc-bridge|Attack Patterns ↔ SSDLC Process]]] — web developer's XSS/SQLi knowledge maps to OWASP ASVS requirements
-[[rest-api-cross-stack|REST API Cross-Stack]]] — Express server ↔ Android Retrofit client
-[[relational-database-fundamentals|Relational DB Fundamentals]]] — INF2003 provides the theory behind INF1005's basic PDO/SQL
-[[owasp-top-10|OWASP Top 10]]] — formal security vulnerability catalogue complementing INF1005's code-level defences

---

## Study Notes
[[inf1005-web-systems-study-notes|INF1005 Study Notes]]] — exam-prep summaries
