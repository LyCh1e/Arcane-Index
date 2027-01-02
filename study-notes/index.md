---
type: index
title: "Study Notes — Index"
updated: 2027-01-02
tags: [index, study-notes]
---

> **Part of the Arcane-Index wiki** — [[wiki-education/index|Wiki Index]] · [[hot|Recent Context]]

# Study Notes

All exam notes and formula sheets in this folder. Each module has a full notes file and a compact formula/cheat sheet.

---

## Create Study Notes For

> [!tip] Auto-Update
> The `update-study-notes` skill reads this table at the end of every session. Add a row to track a new module; set **Auto-Update** to `yes` to have study notes refreshed automatically whenever new content is ingested for that course.

| Module  | Title                                | Source Pattern | Notes File                                                    | Formula Sheet               | Auto-Update |
| ------- | ------------------------------------ | -------------- | ------------------------------------------------------------- | --------------------------- | ----------- |
| INTERN  | Intern Prep                          | `intern-prep`  | [[INTERN - Intern Prep Notes]]                                | —                           | no          |
| ICT2215 | Mobile Security                      | `ict2215`      | [[ICT2215 - Mobile Security Exam Notes]]                      | —                           | yes         |
| INF2006 | Cloud Computing and Big Data         | `inf2006`      | [[INF2006 - Cloud Computing and Big Data Exam Notes]]         | —                           | yes         |
| INF2009 | Edge Computing and Analytics         | `inf2009`      | [[INF2009 - Edge Computing and Analytics Exam Notes]]         | —                           | yes         |

**Source Pattern** is matched against filenames in `wiki-education/sources/` — any source page whose filename contains the pattern belongs to that module.

---

## Daily Read Topic Scopes

> [!info] Read by the tutor agent on every daily-read run
> A module with an entry below is restricted to part of its syllabus: **every** topic on its daily-read page — lecture subtopics, the lab section, and all 20 quiz questions — must come from inside that scope. A module with no entry covers its full syllabus as usual. Only the user sets or changes these; edit or delete an entry here to change or lift a restriction — nothing in `agents/tutor.md` needs to change. This affects the daily reads only, not the study notes or formula sheets.

_No modules are currently restricted to part of their syllabus._

---

## Modules

| Module | Title | Notes | Formula Sheet |
|--------|-------|-------|---------------|
| **INTERN** | Intern Prep (React, Spring Boot, microservices, SQL) | [[INTERN - Intern Prep Notes]] | — |
| **ICT2215** | Mobile Security | [[ICT2215 - Mobile Security Exam Notes]] | — |
| **INF2006** | Cloud Computing and Big Data | [[INF2006 - Cloud Computing and Big Data Exam Notes]] | — |
| **INF2009** | Edge Computing and Analytics | [[INF2009 - Edge Computing and Analytics Exam Notes]] | — |

---

## Coverage Summary

| Module | Topics Covered |
|--------|---------------|
| **INTERN** | React state, effects and server data · Spring Boot layers, transactions, JPA and testing · Microservices (gateway, database per service, saga, outbox, circuit breaker) · MySQL and MariaDB (joins, window functions, indexes, `EXPLAIN`, isolation, differences) |
| **ICT2215** | _None yet: waiting for lecture material_ |
| **INF2006** | _None yet: waiting for lecture material_ |
| **INF2009** | Weeks 1–5 · Edge benefits, three layers and hybrid model · Audio features, mel scale and MFCC · Image preprocessing, landmarks, optical flow and YOLO · Pruning, quantisation (PTQ, QAT) and distillation · Collaborative inference · Edge caching strategies · Binary and partial offloading · Latency, profiling and energy tools |

---

## See Also

- [[Daily Reading Templates]] — backup of the templates that build the daily reading and quiz pages
- [[wiki-education/index|Wiki Index]] — master catalogue of all ingested sources, concepts, and pages
- [[hot|Recent Context]] — latest session output (~300 words)
- [[wiki-education/log|Operation Log]] — chronological record of every ingest and update
