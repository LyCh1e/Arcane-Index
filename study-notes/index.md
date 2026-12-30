---
type: index
title: "Study Notes — Index"
updated: 2026-12-30
tags: [index, study-notes]
---

> **Part of the Arcane-Index wiki** — [[wiki-education/index|Wiki Index]] · [[hot|Recent Context]]

# Study Notes

All exam notes and formula sheets in this folder. Each module has a full notes file and a compact formula/cheat sheet.

---

## Create Study Notes For

> [!tip] Auto-Update
> The `update-study-notes` skill reads this table at the end of every session. Add a row to track a new module; set **Auto-Update** to `yes` to have study notes refreshed automatically whenever new content is ingested for that course.

| Module | Title | Source Pattern | Notes File | Formula Sheet | Auto-Update |
|--------|-------|---------------|------------|---------------|-------------|
| ICT3112 | Software Verification and Validation | `ict3112` | [[ICT3112 - Software Verification and Validation Exam Notes]] | [[ICT3112 - Formula Sheet]] | yes |
| ICT3113 | Performance Optimisation and Design | `ict3113` | [[ICT3113 - Performance Optimisation Exam Notes]] | [[ICT3113 - Formula Sheet]] | yes |
| INTERN | Intern Prep | `intern-prep` | [[INTERN - Intern Prep Notes]] | — | no |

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
| **ICT3112** | Software Verification and Validation | [[ICT3112 - Software Verification and Validation Exam Notes]] | [[ICT3112 - Formula Sheet]] |
| **ICT3113** | Performance Optimisation and Design | [[ICT3113 - Performance Optimisation Exam Notes]] | [[ICT3113 - Formula Sheet]] |
| **INF2005** | Cyber Security Fundamentals | [[INF2005 - Cyber Security Fundamentals Exam Notes]] | [[INF2005 - Formula Sheet]] |
| **INTERN** | Intern Prep (React, Spring Boot, microservices, SQL) | [[INTERN - Intern Prep Notes]] | — |

---

## Coverage Summary

| Module | Topics Covered |
|--------|---------------|
| **ICT3112 SVV** | V&V fundamentals · Static vs dynamic · V-Model · ISTQB principles · Reliability (MTTF/MTTR/MTBF, Musa models) · Static analysis · Whitebox testing (CFG, coverage criteria, cyclomatic complexity, basis paths, LCSAJ) · Blackbox testing (use case, EP, BVA, decision tables, state transition) · Browser-based system testing (Selenium WebDriver, explicit waits, Page Object, CI) · Hoare logic (partial/total correctness, 6 inference rules, WP calculus) · Loop invariants (4 obligations, 5-step recipe, undo-check, helper variables, drop-the-¬B-conjunct, not-touched-yet region, visited/not-visited picture, four-slot template, too weak/too strong/witness repairs) · Array rules (ARRAY-READ, ARRAY-ASSIGN, select–store axioms, array-loop invariants, aliasing) · Frama-C / ACSL (contracts, RTE annotations, pointer validity, loop annotations, vacuity, ACSL array patterns) |
| **ICT3113 POD** | Performance metrics · Utilisation law · Little's Law · M/M/1 queueing · Multi-server queues (M/M/c) · Operational laws (Forced Flow, Service Demand) · Bottleneck analysis · Kingman formula · Sakasegawa formula · Interactive Response Time Law · Four Sources Framework · Performance testing types (load, stress, soak, regression, benchmark, pipe-clean) · Open-loop vs closed-loop load generation · JMeter test plan sizing (Little's Law bridge, APDEX) · Lost work and Erlang B (formula, recursion, table, sizing) · Reading a stress table by column (knee, ceiling, failure mode) and the serialisation signature (Lab Wk 11) · Connection pool as a c-server queue, hold time, three causes and three instruments (Lab Wk 12) · Database request hold time: N+1 queries, `EXPLAIN ANALYZE`, indexes, histograms, non-sargable queries, saga pattern (Lec09) · AI agents: model vs chatbot vs workflow vs agent, think-act-observe loop (ReAct), agent = model + harness, six harness components and their performance effects, token cost of instructions and context (Lec10) |
| **INF2005 CSF** | CIA triad · Symmetric crypto (substitution, transposition, DES/3DES/AES, OTP) · Kerckhoffs's Principle · Asymmetric crypto (RSA, Diffie–Hellman) · Hashing & digital signatures · Cryptanalysis (brute force, frequency analysis, known plaintext, birthday attack) · Steganography (LSB, BPCS, steganalysis) · Access control (passwords, biometrics, DAC/RBAC/MAC) · Ethical hacking (CMA, hat types, pen testing stages) · Social engineering (Cialdini principles, phishing/spear/whaling/BEC, vishing, pretexting, deepfakes, MFA fatigue) · Malware (virus/worm/trojan, infection vectors, polymorphic/metamorphic, signs of infection) · System security (hardware/software/OS/hypervisor attacks, privilege escalation, ransomware/WannaCry) · Network security (DoS/DDoS/DRDoS, Evil Twin, ARP poisoning, packet sniffing, port scanning, DPI) · Network defence (defence in depth, stateless/stateful firewall, NIDS/NIPS, application proxy, IPsec/OpenVPN, MAC flooding/port security, RADIUS/TACACS) · Digital forensics (evidence integrity, Pollitt model, Windows registry/event logs, Linux logs, web-log attack signatures, packet analysis, vertical/horizontal scan detection) · IoT security (Mirai, Jeep hack, five device challenges, buffer overflow/code injection/XSS, default passwords, botnet enslaving, data leakage) · Nmap scan types (SYN/Connect/UDP, -O, -sV, NSE) · Wireshark analysis (cleartext Telnet/FTP, FTP brute force, MSN, SIP/RTP) |
| **INTERN** | React state, effects and server data · Spring Boot layers, transactions, JPA and testing · Microservices (gateway, database per service, saga, outbox, circuit breaker) · MySQL and MariaDB (joins, window functions, indexes, `EXPLAIN`, isolation, differences) |

---

## See Also

- [[ICT3113 - Performance Testing and Optimisation Cheat Sheet]] — ICT3113 testing types, JMeter sizing, Erlang B, optimisation levers and connection-pool diagnosis with formulas and worked examples
- [[wiki-education/index|Wiki Index]] — master catalogue of all ingested sources, concepts, and pages
- [[hot|Recent Context]] — latest session output (~300 words)
- [[wiki-education/log|Operation Log]] — chronological record of every ingest and update
