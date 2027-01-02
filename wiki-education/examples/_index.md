---
type: meta
status: established
title: "Examples Index"
updated: 2027-01-02
tags: [meta, index, examples]
---

# Examples Index

This folder contains two categories of grounded, applied content that sit alongside the abstract concept pages in `wiki/concepts/`:

| Category | Description |
|----------|-------------|
| **Real-world examples** | Concrete instances of concepts observed in industry, news, or practice (e.g. a software failure illustrating poor RE, a real app's MVVM implementation) |
| **Lab sessions** | Ingested practical exercises, code walkthroughs, and worksheet solutions from university lab work |

## How to Use This Folder

- Each page links back to its parent concept page (e.g. an HCI lab links to [[needfinding-and-task-analysis]]).
- Pages are tagged with both `example` or `lab` and the relevant course code (e.g. `inf2002`, `inf1008`).
- When ingesting a lab session, use the naming convention: `[COURSE]-lab-[week]-[topic].md` (e.g. `inf1008-lab-03-sorting.md`).
- When adding a real-world example, use: `example-[topic]-[short-descriptor].md` (e.g. `example-hci-hawaii-missile-alert.md`).

## Pages

| Page | Type | Course / Domain | Concept |
|------|------|-----------------|---------|
| [[ict2216-lab1-docker-compose\|ICT2216 Lab 1 — Multi-Container Docker Compose Stack]] | lab | ICT2216 | [[docker-compose\|Docker Compose]] |
| [[ict2216-lab2-securityrat\|ICT2216 Lab 2 — SecurityRAT: Defining Secure Software Requirements]] | lab | ICT2216 | [[secure-software-requirements\|Secure Software Requirements]] |
| [[ict2216-lab3-threat-modeling-tool\|ICT2216 Lab 3 — Microsoft Threat Modeling Tool]] | lab | ICT2216 | [[threat-modeling\|Threat Modeling]] |
| [[ict2216-lab4-owasp-threat-dragon\|ICT2216 Lab 4 — OWASP Threat Dragon]] | lab | ICT2216 | [[threat-modeling\|Threat Modeling]] |
| [[ict2216-lab5-github-actions\|ICT2216 Lab 5 — Web Proxy and GitHub Actions with Docker]] | lab | ICT2216 | [[nginx-reverse-proxy-and-tls\|Nginx TLS]], [[github-actions-cicd\|GitHub Actions]] |
| [[ict2216-project-phase4-auth\|ICT2216 Project — Phase 4 Authentication & Docker Stack]] | project | ICT2216 | [[secure-design-implementation\|Secure Design]] |
| [[ict2216-project-deployment-phases-9-12\|ICT2216 Project — Deployment Phases 9–12 (EC2)]] | project | ICT2216 | [[docker-compose\|Docker Compose]] |
| [[ict3112-lab1-nunit-tdd-calculator\|ICT3112 SVV Lab 1 — NUnit + TDD Calculator]] | lab | ICT3112 | [[test-driven-development\|Test-Driven Development]] |
| [[ict3112-lab2-reqnroll-bdd\|ICT3112 SVV Lab 2 — Reqnroll BDD + Acceptance Testing]] | lab | ICT3112 | [[test-driven-development\|Test-Driven Development / BDD]] |
| [[ict3112-lab3-ci-and-dependencies\|ICT3112 SVV Lab 3 — CI + Testing with Dependencies]] | lab | ICT3112 | [[test-doubles-and-dependency-injection\|Test Doubles and Dependency Injection]] |
| [[ict3112-frama-c-lab3-loops-run\|ICT3112 Frama-C Lab 3 — Loops: Run Results and Tested Failure Claims]] | lab | ICT3112 | [[loop-invariants\|Loop Invariants]] |
| [[ict3112-array-exercises-worked\|ICT3112 Array Exercises — Worked Proofs]] | tutorial | ICT3112 | [[select-store-axioms\|Select–Store Axioms]] |
| [[ict3112-loop-invariant-exercises-worked\|ICT3112 Loop Invariant Exercises — Worked Proofs]] | tutorial | ICT3112 | [[loop-invariants\|Loop Invariants]] |
| [[inf2005-lab-wk1-cryptography\|INF2005 Lab Wk 1 — Cryptography (Ciphers, Cryptanalysis & RSA Team Challenge)]] | lab | INF2005 | [[classical-ciphers-and-cryptanalysis\|Classical Ciphers]], [[public-key-cryptography-and-key-exchange\|Public-Key Cryptography]] |
| [[inf2005-acw1-stego-verification\|INF2005 ACW1 — Steganographic Integrity Verification with Digital Signatures]] | project | INF2005 | [[steganography\|Steganography]], [[public-key-cryptography-and-key-exchange\|Public-Key Cryptography]] |
| [[inf2005-acw3-mod-dav-fs-proppatch-dos\|INF2005 ACW3 — CVE-2026-93546 mod_dav_fs PROPPATCH Worker-Crash DoS (reproducible PoC)]] | project | INF2005 | [[webdav-proppatch-namespace-overflow\|WebDAV PROPPATCH Namespace Overflow]] |
| [[stock-prediction-neural-network\|Stock Prediction Neural Network — SOLID ML App with Tkinter GUI]] | project | machine-learning | [[neural-networks-linear-models\|Neural Networks & Linear Models]] |
| [[ict2216-project-vite-refactor\|ICT2216 Project — UMD Prototype to Vite + React SPA Refactor]] | project | ICT2216 / web-development | [[vite\|Vite]], [[javascript-fundamentals\|JavaScript]] |
| [[inf2005-week10-tutorial-worked-answers\|INF2005 Week 10 Tutorial — Worked Answers for the Packet Captures (Tasks 5–8)]] | tutorial | INF2005 / cyber-security | [[wireshark-packet-analysis\|Wireshark Packet Analysis]], [[nmap-scan-types\|Nmap Scan Types]] |
| [[rust-log-summary-worked-example\|Rust Worked Example: Log Summary]] | worked example | programming-fundamentals | [[rust-fundamentals\|Rust Fundamentals]], [[rust-traits-generics-and-error-handling\|Error Handling]] |
| [[react-spring-boot-express-worked-example\|Worked Example: One React Client, Two Back Ends]] | worked example | web-development | [[react-frontend-libraries\|React Front-End Libraries]], [[nodejs-backend-frameworks\|Node.js Frameworks]], [[spring-boot-fundamentals\|Spring Boot]] |
| [[intern-prep-fund-order-worked-example\|Intern Prep Worked Example: Placing a Fund Order from React to MariaDB]] | worked example | software-engineering | [[spring-boot-microservices\|Spring Boot Microservices]], [[mysql-and-mariadb-for-developers\|MySQL and MariaDB]] |
| [[inf2009-lecture-case-studies-worked\|INF2009 Lecture Case Studies — Worked Answers (Weeks 1 to 5)]] | case study | INF2009 / embedded-systems | [[edge-computing-fundamentals\|Edge Computing]], [[model-pruning-and-distillation\|Pruning]], [[edge-performance-monitoring\|Monitoring]] |
| [[hedera-account-creation-js\|Hedera Account Creation — JavaScript (ECDSA + EVM Alias + Mirror Node)]] | worked example | blockchain | [[hedera-network]] |
| [[hedera-hts-hcs-batch-js\|Hedera HTS, HCS, and Batch Transactions — JavaScript (TokenCreate, TopicCreate, HIP-551, HIP-904)]] | worked example | blockchain | [[hedera-network]] |
| [[hedera-lecture4-voting-contract\|Hedera Lecture 4 — Voting Contract (Poll V1 and V2)]] | worked example | blockchain | [[solidity-fundamentals]] |
| [[hedera-local-ledger-js\|Hedera Local Ledger — Hash-Chained Audit Trail + Testnet Transactions (JavaScript)]] | worked example | blockchain | [[hedera-network]] |
| [[ict2216-lab11-zap-burp\|ICT2216 Lab 11 — Vulnerability Assessment with OWASP ZAP & Fuzzing with Burp Suite]] | lab | ICT2216 | [[security-testing-and-verification]] |
| [[ict2216-lab6-owasp-dependency-check\|ICT2216 Lab 6 — Integrating OWASP Dependency Check]] | lab | ICT2216 | [[owasp-dependency-check]] |
| [[ict2216-lab7-automated-testing\|ICT2216 Lab 7 — GitHub Actions with Automated Testing (Mocha + Selenium)]] | lab | ICT2216 | [[github-actions-cicd]] |
| [[ict2216-lab8-static-code-analysis\|ICT2216 Lab 8 — Static Code Analysis (ESLint + SARIF + CodeQL)]] | lab | ICT2216 | [[github-actions-cicd]] |
| [[ict2216-lab9-sonarqube\|ICT2216 Lab 9 — Static Analysis Using SonarQube]] | lab | ICT2216 | [[github-actions-cicd]] |
| [[ict2216-practical-test-secure-webapp\|ICT2216 Practical Test — Secure Web App + Full DevSecOps Stack (Gitea, act_runner, SonarQube, ESLint)]] | project | ICT2216 | [[docker-compose]] |
| [[ict3112-assignment2-verification-loop\|ICT3112 Assignment 2: AI-Assisted Verification Loop]] | project | ICT3112 | — |
| [[ict3112-frama-c-assignment1-leaderboard\|ICT3112 Assignment 1 — Bounded Leaderboard, ACSL Specification (94/94 proved)]] | project | ICT3112 | [[acsl-sorted-array-insert-pattern]] |
| [[ict3112-frama-c-lab0-installation\|ICT3112 Frama-C Lab 0 — Installation]] | lab | ICT3112 | [[frama-c]] |
| [[ict3112-frama-c-lab1-first-steps\|ICT3112 Frama-C Lab 1 — Contracts, Pointers, Behaviors]] | lab | ICT3112 | [[frama-c]] |
| [[ict3112-frama-c-lab2-loops\|ICT3112 Frama-C Lab 2 — Loops]] | lab | ICT3112 | [[loop-invariants]] |
| [[ict3112-frama-c-lab3-pointers-run\|ICT3112 Frama-C Lab 3 Folder — Pointer Examples and Exercises, Run Results]] | lab | ICT3112 | [[acsl-contract-strength-and-pointer-memory]] |
| [[ict3112-frama-c-labs-0-2\|ICT3112 Frama-C Labs 0–2 — Install, Contracts, Loops]] | lab | ICT3112 | [[hoare-logic]] |
| [[ict3112-hoare-exercises-worked\|ICT3112 Hoare Logic — Key Worked Proofs]] | worked example | ICT3112 | — |
| [[ict3112-lab4-selenium-browser-testing\|ICT3112 SVV Lab 4 — Selenium Browser-based System Testing]] | lab | ICT3112 | [[browser-based-system-testing]] |
| [[ict3113-a1-ticket-triage-service\|ICT3113 Assignment 1 — Ticket Triage Service (FastAPI + Ollama + Docker)]] | project | ICT3113 | [[ollama-local-inference]] |
| [[ict3113-lab-wk11-load-stress-build-c\|ICT3113 Week 11 Lab — Load and Stress Test on Build C (method, not yet run)]] | lab | ICT3113 | [[performance-engineering]] |
| [[ict3113-lab-wk12-slow-endpoint-worked\|ICT3113 Week 12 Lab — Diagnosing a Slow Endpoint (worked answers)]] | lab | ICT3113 | [[connection-pool-diagnosis]] |
| [[ict3113-lab1-profiling\|ICT3113 Lab 1 — Introduction to Profiling]] | lab | ICT3113 | [[python-profiling]] |
| [[ict3113-lab2-jmeter-testing\|ICT3113 Lab 2 — Introduction to Testing (Flask Profiling + JMeter)]] | lab | ICT3113 | [[performance-engineering]] |
| [[ict3113-lec09-worked-examples\|ICT3113 Lecture 09 — Worked Numbers (pool ceilings, N+1, query ranking, plans, hold time)]] | worked example | ICT3113 | [[connection-pool-diagnosis]] |
| [[ict3113-t04-worked-examples\|ICT3113 Tutorial Week 04 — Worked Examples (pipeline capacity, retries, replicas)]] | tutorial | ICT3113 | [[performance-metrics]] |
| [[ict3113-t05-worked-examples\|ICT3113 Tutorial Week 05 — Worked Examples (bounds, MapReduce, Erlang B)]] | tutorial | ICT3113 | [[performance-metrics]] |
| [[learnix-encrypted-env-build\|Learnix — Encrypted .env + PyArmor Build Pipeline]] | project | ICT2114 ITP (Learnix) | [[pyinstaller-secret-protection]] |
| [[learnix-fontsize-and-srl-pacing\|Learnix — Font-Size Setting + Slower Forethought SRL Pacing]] | project | ICT2114 ITP (Learnix) | [[customtkinter-widget-scaling]] |
| [[learnix-hci-caching-and-loading-session\|Learnix — HCI Pass, Client Caching and Loading Improvements]] | project | ICT2114 ITP (Learnix) | [[customtkinter-widget-scaling]] |
| [[learnix-usage-graph-and-fast-theme-session\|Learnix — Admin Usage Graph, Fast Theme Switch, Clearer Delete Label]] | project | ICT2114 ITP (Learnix) | [[customtkinter-widget-scaling]] |
| [[leetcode-add-two-numbers-python\|LeetCode 2 — Add Two Numbers (Python)]] | worked example | computer-science | [[linked-list-patterns]] |
| [[leetcode-array-basics-python\|LeetCode Array Basics — Python Solutions]] | worked example | computer-science | [[array-manipulation-patterns]] |
| [[leetcode-count-missing-python\|LeetCode 1365 & 448 — Count Smaller / Find Disappeared (Python)]] | worked example | computer-science | [[array-manipulation-patterns]] |
| [[leetcode-longest-substring-python\|LeetCode 3 — Longest Substring Without Repeating Characters (Python)]] | worked example | computer-science | [[sliding-window-patterns]] |
| [[leetcode-max-element-rearranging-python\|LeetCode 1946 — Maximum Element After Decreasing and Rearranging (Python)]] | worked example | computer-science | [[greedy-patterns]] |
| [[leetcode-merge-alternately-python\|LeetCode 1768 — Merge Strings Alternately (Python)]] | worked example | computer-science | [[array-manipulation-patterns]] |
| [[leetcode-set-mismatch-python\|LeetCode 645 — Set Mismatch (Python)]] | worked example | computer-science | [[array-manipulation-patterns]] |
| [[leetcode-stack-ops-python\|LeetCode 1441 — Build an Array With Stack Operations (Python)]] | worked example | computer-science | [[simulation-patterns]] |

---

*Drop a lab file into `raw/` and say "ingest [filename] as a lab session" to populate this folder.*
