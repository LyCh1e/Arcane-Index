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

| Module  | Title                                | Source Pattern | Notes File                                                    | Formula Sheet               | Auto-Update |
| ------- | ------------------------------------ | -------------- | ------------------------------------------------------------- | --------------------------- | ----------- |
| INTERN  | Intern Prep                          | `intern-prep`  | [[INTERN - Intern Prep Notes]]                                | —                           | no          |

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
| **INF2005** | Cyber Security Fundamentals | [[INF2005 - Cyber Security Fundamentals Exam Notes]] | [[INF2005 - Formula Sheet]] |
| **INTERN** | Intern Prep (React, Spring Boot, microservices, SQL) | [[INTERN - Intern Prep Notes]] | — |

---

## Coverage Summary

| Module | Topics Covered |
|--------|---------------|
| **INF2005 CSF** | CIA triad · Symmetric crypto (substitution, transposition, DES/3DES/AES, OTP) · Kerckhoffs's Principle · Asymmetric crypto (RSA, Diffie–Hellman) · Hashing & digital signatures · Cryptanalysis (brute force, frequency analysis, known plaintext, birthday attack) · Steganography (LSB, BPCS, steganalysis) · Access control (passwords, biometrics, DAC/RBAC/MAC) · Ethical hacking (CMA, hat types, pen testing stages) · Social engineering (Cialdini principles, phishing/spear/whaling/BEC, vishing, pretexting, deepfakes, MFA fatigue) · Malware (virus/worm/trojan, infection vectors, polymorphic/metamorphic, signs of infection) · System security (hardware/software/OS/hypervisor attacks, privilege escalation, ransomware/WannaCry) · Network security (DoS/DDoS/DRDoS, Evil Twin, ARP poisoning, packet sniffing, port scanning, DPI) · Network defence (defence in depth, stateless/stateful firewall, NIDS/NIPS, application proxy, IPsec/OpenVPN, MAC flooding/port security, RADIUS/TACACS) · Digital forensics (evidence integrity, Pollitt model, Windows registry/event logs, Linux logs, web-log attack signatures, packet analysis, vertical/horizontal scan detection) · IoT security (Mirai, Jeep hack, five device challenges, buffer overflow/code injection/XSS, default passwords, botnet enslaving, data leakage) · Nmap scan types (SYN/Connect/UDP, -O, -sV, NSE) · Wireshark analysis (cleartext Telnet/FTP, FTP brute force, MSN, SIP/RTP) |
| **INTERN** | React state, effects and server data · Spring Boot layers, transactions, JPA and testing · Microservices (gateway, database per service, saga, outbox, circuit breaker) · MySQL and MariaDB (joins, window functions, indexes, `EXPLAIN`, isolation, differences) |

---

## See Also

- [[wiki-education/index|Wiki Index]] — master catalogue of all ingested sources, concepts, and pages
- [[hot|Recent Context]] — latest session output (~300 words)
- [[wiki-education/log|Operation Log]] — chronological record of every ingest and update
