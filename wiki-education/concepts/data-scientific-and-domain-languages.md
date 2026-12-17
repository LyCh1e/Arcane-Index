---
type: concept
title: "Data, Scientific and Domain-Specific Languages"
domain: programming-fundamentals
complexity: medium
address: c-000213
status: established
created: 2026-12-17
updated: 2026-12-17
tags: [concept, programming-fundamentals, programming-languages, sql, r, matlab, julia, fortran, cobol, solidity]
related:
  - "[[programming-language-classification]]"
  - "[[relational-algebra-and-sql]]"
  - "[[solidity-fundamentals]]"
sources:
  - "[[stack-overflow-developer-survey-2026]]"
  - "[[programming-language-reference-digest-2026]]"
  - "[[tiobe-index-december-2026]]"
---

# Data, Scientific and Domain-Specific Languages

These languages are excellent within one field and weak outside it. They are usually learnt beside a general-purpose language, not instead of one.

> [!note] Evidence
> Statements with a source link were checked in this session. The other strengths and weaknesses are well-established language characteristics recorded from general knowledge, at medium confidence.

## Data and Scientific Computing

| Language | Strengths | Weaknesses | Main uses |
|---|---|---|---|
| **SQL** | Declarative; nearly universal for relational data; the database optimises the query | Dialects differ; awkward for general logic | Querying and managing databases |
| **R** | Deep statistics library; excellent plots | Slow loops; unusual syntax; weak for general software | Statistics, bioinformatics, research |
| **MATLAB** | Concise matrix work; strong engineering toolboxes | Paid licence; weak general-purpose language | Control systems, signal processing |
| **Julia** | Readable like Python, with compiled speed | Compilation delay; smaller ecosystem | Simulation, numerical research |
| **Fortran** | Very fast array code; decades of tested libraries | Dated feel; narrow field | Weather, physics, supercomputing |
| **Mojo** | Python-like syntax aimed at compiled speed | Very young | AI kernels and experiments |

## Business and Other Domains

| Language | Strengths | Weaknesses | Main uses |
|---|---|---|---|
| **COBOL** | Exact decimal arithmetic; reliable batch processing | Verbose; shortage of skilled developers; costly to replace | Banking, insurance and government mainframes |
| **VBA** | Built into Microsoft Office | Old; a common malware route; poor for large programs | Spreadsheet automation |
| **Solidity** | Purpose-built for smart contracts | Mistakes cost money and deployed code is hard to change | Ethereum contracts; see [[solidity-security]] |
| **Prolog** | Solves problems from facts and rules | Hard to control performance; niche | Symbolic AI, rule systems, teaching |
| **Nix** | Reproducible builds and system configuration | Difficult to learn; single purpose | Package and system configuration |

## Key Points

- **SQL is the safest second language.** It was used by 58.4% of respondents, level with Python (Source: [[stack-overflow-developer-survey-2026]]).
- **Old does not mean dead.** Fortran is 17th on TIOBE (Source: [[tiobe-index-december-2026]]). Estimates of COBOL in production range from 220 to 850 billion lines. They come from vendors and have low confidence (Source: [[programming-language-reference-digest-2026]]).
- **Python competes with most of the first table.** It is a better general-purpose tool; R, MATLAB and Julia keep advantages in their own fields.

## Where to Go in This Vault

- SQL: [[relational-algebra-and-sql]], [[query-plans-and-slow-queries]]
- Solidity: [[solidity-fundamentals]], [[solidity-advanced-patterns]], [[solidity-security]]
