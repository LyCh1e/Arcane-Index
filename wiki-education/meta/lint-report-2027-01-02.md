---
type: meta
title: "Lint Report 2027-01-02"
created: 2027-01-02
updated: 2027-01-02
tags: [meta, lint]
status: developing
---

# Lint Report: 2027-01-02

Scope: all four wikis. Page names are written as code, not wikilinks, so that this report does not hide orphans from the next lint.

## Summary

| Check | Result |
|---|---|
| Pages scanned | 748 (703 content pages) |
| Fixed the same day, after approval | See below |
| Broken automation left by folder renames | 5 places |
| Stray `]` after a wikilink | 2545 in 86 files |
| List items with no space after the hyphen | 350 in 48 files |
| Dead link targets on live pages | 3 |
| Orphan pages | 1 |
| Pages linked only from index, log or meta pages | 39 |
| Pages missing from their sub-index | 205 |
| Content pages missing from the education index | 32 |
| Pages with frontmatter gaps | 275 |
| Duplicated addresses | 7 |
| Dated pages with no address | 312 |
| Semantic duplicates | Not checked (Ollama not reachable) |

## Fix Status (2027-01-02)

The findings below describe the vault **before** the fixes.

| Finding | Status |
|---|---|
| `allocate-address.sh`, `tiling-check.py`, hooks, dashboard | Fixed. All script tests pass; on a copy of the vault, `--rebuild` returns 295 instead of 1. |
| Stray brackets and broken lists | Fixed in 86 files. Link targets are unchanged. 1,863 lines were repaired; 1,772 of the 1,773 that could be compared match the text from before 2026-11-25. Three lines ending in `]]]` are valid YAML lists and were kept. |
| Three dead link targets, one orphan page | Fixed |
| Sub-indexes and main index | Complete: 205 and 32 entries added |
| Duplicated and missing addresses, frontmatter gaps | Open: these need decisions |
| Stale claims (section 8), weakly linked pages, long pages | Open |
| `scripts/boundary-score.py` | Open: found during the fixes. It also scans only the old `wiki/` folder. |

## 1. Automation Broken by the Folder Renames

The single `wiki/` folder no longer exists, but several tools still refer to it or to `wiki-school`.

| Place | Problem | Effect |
|---|---|---|
| `scripts/allocate-address.sh` | Scans `wiki/` to recover or rebuild the counter | `--rebuild`, or a lost counter file, would restart at 1 and issue addresses already in use. Normal allocation works. |
| `scripts/tiling-check.py` | Scans `wiki/` only | It would find no pages even with Ollama running. |
| `wiki-education/meta/dashboard.md` | Every query reads `FROM "wiki"` | All dashboard tables are empty. |
| `hooks/hooks.json`, Stop hook | Matches `wiki-(school\|finance\|claude)` | The reminder never fires for `wiki-education` or `wiki-job-interview`. |
| `hooks/hooks.json`, other hooks | `wiki-job-interview` is not listed | Its hot cache is not loaded and its pages are not auto-committed. |

> [!warning] Do not run `allocate-address.sh --rebuild` until the path is corrected.

## 2. Damaged Link Formatting

2545 wikilinks end in `]]]` and have usually lost the space before them. The vault history shows that most arrived in the backup of 2026-11-25, the day the wiki was split. The links still open, but a stray `]` is shown.

In 350 cases the lost space follows a list hyphen (`-[[page]]]`), so Obsidian does not display a list item.

Suggested fix: a scripted replacement outside code blocks, with a before-and-after check that the set of link targets is unchanged.

<details><summary>Affected files (86)</summary>

- `wiki-claude/concepts/mcp-model-context-protocol.md`
- `wiki-claude/sources/anthropic-effective-context-engineering.md`
- `wiki-education/areas/_index.md`
- `wiki-education/areas/agile-project-management.md`
- `wiki-education/areas/computer-architecture.md`
- `wiki-education/areas/computer-science.md`
- `wiki-education/areas/database-systems.md`
- `wiki-education/areas/embedded-systems.md`
- `wiki-education/areas/hci.md`
- `wiki-education/areas/it-ethics.md`
- `wiki-education/areas/machine-learning.md`
- `wiki-education/areas/mathematics.md`
- `wiki-education/areas/mobile-development.md`
- `wiki-education/areas/operating-systems.md`
- `wiki-education/areas/programming-fundamentals.md`
- `wiki-education/areas/secure-software-development.md`
- `wiki-education/areas/software-engineering.md`
- `wiki-education/areas/web-development.md`
- `wiki-education/concepts/_index.md`
- `wiki-education/concepts/ai-ethics-and-digital-society.md`
- `wiki-education/concepts/ai-workflows.md`
- `wiki-education/concepts/behavioural-ethics-and-workplace.md`
- `wiki-education/concepts/blockchain-technology.md`
- `wiki-education/concepts/c-pointers-memory-and-data-structures.md`
- `wiki-education/concepts/c-programming-fundamentals.md`
- `wiki-education/concepts/context-compression-llm.md`
- `wiki-education/concepts/embedded-sensor-fusion-and-edge.md`
- `wiki-education/concepts/privacy-data-protection-and-ip.md`
- `wiki-education/concepts/prompt-compression.md`
- `wiki-education/concepts/python-data-structures-and-io.md`
- `wiki-education/concepts/python-functions-and-modules.md`
- `wiki-education/concepts/python-fundamentals.md`
- `wiki-education/concepts/rag-architectures.md`
- `wiki-education/concepts/retrieval-augmented-generation.md`
- `wiki-education/concepts/sdlc-models.md`
- `wiki-education/concepts/software-configuration-management.md`
- `wiki-education/concepts/software-project-management.md`
- `wiki-education/concepts/uml-modelling.md`
- `wiki-education/entities/_index.md`
- `wiki-education/entities/nick-szabo.md`
- `wiki-education/entities/vitalik-buterin.md`
- `wiki-education/examples/_index.md`
- `wiki-education/examples/ict2216-lab3-threat-modeling-tool.md`
- `wiki-education/examples/ict2216-lab4-owasp-threat-dragon.md`
- `wiki-education/examples/ict2216-project-vite-refactor.md`
- `wiki-education/gaps/_index.md`
- `wiki-education/index.md`
- `wiki-education/learning/_index.md`
- `wiki-education/learning/ict1012-operating-systems-study-notes.md`
- `wiki-education/learning/inf1005-web-systems-study-notes.md`
- `wiki-education/learning/inf1008-data-structures-algorithms-study-notes.md`
- `wiki-education/learning/inf2003-database-systems-study-notes.md`
- `wiki-education/learning/vite-react-spa-migration.md`
- `wiki-education/log.md`
- `wiki-education/meta/hot-cache-archive-2026-12-27.md`
- `wiki-education/overview.md`
- `wiki-education/resources/_index.md`
- `wiki-education/sources/ICT1011-computer-organisation-architecture.md`
- `wiki-education/sources/ICT1012-operating-systems.md`
- `wiki-education/sources/ICT2112-software-design.md`
- `wiki-education/sources/ICT2216-secure-software-development.md`
- `wiki-education/sources/INF1003-mathematics-1.md`
- `wiki-education/sources/INF1004-mathematics-2.md`
- `wiki-education/sources/INF1005-web-systems-technologies.md`
- `wiki-education/sources/INF1007-ethics-professional-conduct.md`
- `wiki-education/sources/INF2003-database-systems.md`
- `wiki-education/sources/INF2004-embedded-systems-programming.md`
- `wiki-education/sources/INF2008-machine-learning.md`
- `wiki-education/sources/_index.md`
- `wiki-education/sources/acon-context-compression-agents.md`
- `wiki-education/sources/atlantic-council-cbdc-tracker-2026.md`
- `wiki-education/sources/chainalysis-crypto-crime-report-2025.md`
- `wiki-education/sources/factory-ai-compression-evaluation-2025.md`
- `wiki-education/sources/hacken-smart-contract-vulnerabilities-2025.md`
- `wiki-education/sources/kv-cache-compression-review-2025.md`
- `wiki-education/sources/layer2-scaling-comparison-2025.md`
- `wiki-education/sources/scrum-guide-2020.md`
- `wiki-education/synthesis/_index.md`
- `wiki-education/synthesis/data-mapper-repository-room-retrofit.md`
- `wiki-education/synthesis/dip-hilt-dependency-injection.md`
- `wiki-education/synthesis/ict1011-ict1012-architecture-bridge.md`
- `wiki-education/synthesis/maths-to-ml-bridge.md`
- `wiki-education/synthesis/re-elicitation-cia-aaa-security-requirements.md`
- `wiki-education/synthesis/re-elicitation-hci-needfinding.md`
- `wiki-education/synthesis/rest-api-cross-stack.md`
- `wiki-education/synthesis/web-security-ssdlc-bridge.md`

</details>

## 3. Dead Links

| Target | Found in | Suggested fix |
|---|---|---|
| `wiki/goals/_index` | `overview.md` | Remove: the folder was never created |
| `concepts/cryptography` | `bitcoin-history.md`, `blockchain-microcredentials.md` | `areas/cryptography` |
| `areas/performance-engineering` | `queueing-theory.md`, `ict3113-pod-l4.md`, `ict3113-pod-l5.md`, `ict3113-pod-l6.md`, `ict3113-pod-t04.md`, `ict3113-pod-t05.md` | `areas/performance-optimisation-design` |

Dead links in the log, older lint reports and the hot cache archive are history and need no change.

## 4. Orphan and Weakly Linked Pages

- `wiki-education/resources/hoare-logic-notation-cheatsheet.md`: no inbound links. Suggest linking it from `concepts/hoare-logic.md` and the resources sub-index.

<details><summary>Linked only from index, log or meta pages (39)</summary>

- `wiki-education/areas/agile-project-management.md`
- `wiki-education/areas/database-systems.md`
- `wiki-education/areas/hci.md`
- `wiki-education/areas/it-ethics.md`
- `wiki-education/areas/mobile-development.md`
- `wiki-education/concepts/model-cascade-break-even.md`
- `wiki-education/examples/ict3112-assignment2-verification-loop.md`
- `wiki-education/examples/learnix-usage-graph-and-fast-theme-session.md`
- `wiki-education/learning/agent-verification-loop-unguarded-paths.md`
- `wiki-education/learning/claude-cli-tool-use-and-frama-c-zero-goals.md`
- `wiki-education/learning/customtkinter-scaling-clips-fixed-widths.md`
- `wiki-education/learning/docker-named-volume-stale-content.md`
- `wiki-education/learning/frama-c-wp-sum-numof-lambda-unsupported.md`
- `wiki-education/learning/learnix-srl-keyword-detection-pitfalls.md`
- `wiki-education/learning/research-software-testing.md`
- `wiki-education/sources/ICT2216-lecture-7-transcript.md`
- `wiki-education/sources/ICT2216-lecture-9-transcript.md`
- `wiki-education/sources/inf2005-csf-access-control.md`
- `wiki-education/sources/inf2005-csf-crypto1.md`
- `wiki-education/sources/inf2005-csf-crypto2.md`
- `wiki-education/sources/inf2005-csf-social-engineering.md`
- `wiki-education/sources/inf2005-csf-steganography.md`
- `wiki-education/sources/ml-summer-school-lec2a.md`
- `wiki-education/synthesis/research-bitcoin-history.md`
- `wiki-education/synthesis/research-browser-extensions.md`
- `wiki-education/synthesis/research-distributed-ledger-technology.md`
- `wiki-education/synthesis/research-hedera-network.md`
- `wiki-education/synthesis/research-social-engineering.md`
- `wiki-job-interview/areas/aptitude.md`
- `wiki-job-interview/areas/coding-problems.md`
- `wiki-job-interview/areas/data-science.md`
- `wiki-job-interview/areas/database.md`
- `wiki-job-interview/areas/dsa.md`
- `wiki-job-interview/areas/programming.md`
- `wiki-job-interview/areas/security-testing.md`
- `wiki-job-interview/areas/web.md`
- `wiki-job-interview/entities/HackerEarth.md`
- `wiki-job-interview/entities/Tableau.md`
- `wiki-job-interview/entities/XGBoost.md`

</details>

## 5. Stale Sub-Indexes

| Folder | On disk | Missing from `_index.md` |
|---|---|---|
| `wiki-education/areas` | 21 | 3 |
| `wiki-education/concepts` | 214 | 69 |
| `wiki-education/entities` | 7 | 2 |
| `wiki-education/examples` | 62 | 39 |
| `wiki-education/learning` | 38 | 10 |
| `wiki-education/resources` | 21 | 12 |
| `wiki-education/sources` | 154 | 59 |
| `wiki-education/synthesis` | 31 | 11 |

`wiki-claude` and `wiki-job-interview` sub-indexes are complete. `wiki-finance` has no sub-indexes, but its main index lists every page.

<details><summary>Missing from wiki-education/areas (3)</summary>

- `wiki-education/areas/computer-vision.md`
- `wiki-education/areas/performance-optimisation-design.md`
- `wiki-education/areas/software-verification-validation.md`

</details>

<details><summary>Missing from wiki-education/concepts (69)</summary>

- `wiki-education/concepts/access-control.md`
- `wiki-education/concepts/acsl-contract-strength-and-pointer-memory.md`
- `wiki-education/concepts/acsl-sorted-array-insert-pattern.md`
- `wiki-education/concepts/ai-agent-architecture.md`
- `wiki-education/concepts/ai-in-medicine.md`
- `wiki-education/concepts/array-manipulation-patterns.md`
- `wiki-education/concepts/bitcoin-history.md`
- `wiki-education/concepts/blackbox-testing-techniques.md`
- `wiki-education/concepts/blockchain-microcredentials.md`
- `wiki-education/concepts/browser-based-system-testing.md`
- `wiki-education/concepts/browser-extensions.md`
- `wiki-education/concepts/classical-ciphers-and-cryptanalysis.md`
- `wiki-education/concepts/cloud-native.md`
- `wiki-education/concepts/comparison-sort-lower-bound.md`
- `wiki-education/concepts/connection-pool-diagnosis.md`
- `wiki-education/concepts/convolutional-neural-networks.md`
- `wiki-education/concepts/crypto-wallets.md`
- `wiki-education/concepts/cryptographic-hash-functions.md`
- `wiki-education/concepts/customtkinter-widget-scaling.md`
- `wiki-education/concepts/digital-image-processing.md`
- `wiki-education/concepts/distributed-ledger-technology.md`
- `wiki-education/concepts/ethereum-evm.md`
- `wiki-education/concepts/ethical-hacking.md`
- `wiki-education/concepts/file-format-prompt-injection.md`
- `wiki-education/concepts/greedy-patterns.md`
- `wiki-education/concepts/heapsort.md`
- `wiki-education/concepts/hedera-network.md`
- `wiki-education/concepts/hybrid-sorting-algorithms.md`
- `wiki-education/concepts/latex-formatting.md`
- `wiki-education/concepts/linked-list-patterns.md`
- `wiki-education/concepts/malware.md`
- `wiki-education/concepts/management-consulting-industry.md`
- `wiki-education/concepts/medmnist-v2-datasets.md`
- `wiki-education/concepts/ml-classification-models.md`
- `wiki-education/concepts/ml-evaluation-metrics.md`
- `wiki-education/concepts/model-cascade-break-even.md`
- `wiki-education/concepts/non-comparison-sorting.md`
- `wiki-education/concepts/opencv-core.md`
- `wiki-education/concepts/opencv-image-processing.md`
- `wiki-education/concepts/performance-engineering.md`
- `wiki-education/concepts/performance-metrics.md`
- `wiki-education/concepts/prompt-injection.md`
- `wiki-education/concepts/public-key-cryptography-and-key-exchange.md`
- `wiki-education/concepts/pyinstaller-secret-protection.md`
- `wiki-education/concepts/python-profiling.md`
- `wiki-education/concepts/queueing-theory.md`
- `wiki-education/concepts/secure-deployment-practices.md`
- `wiki-education/concepts/secure-input-validation.md`
- `wiki-education/concepts/security-terminology.md`
- `wiki-education/concepts/security-testing-and-verification.md`
- `wiki-education/concepts/shellsort.md`
- `wiki-education/concepts/simd-and-parallel-sorting.md`
- `wiki-education/concepts/simulation-patterns.md`
- `wiki-education/concepts/sliding-window-patterns.md`
- `wiki-education/concepts/social-engineering.md`
- `wiki-education/concepts/software-verification-and-validation.md`
- `wiki-education/concepts/solidity-advanced-patterns.md`
- `wiki-education/concepts/solidity-fundamentals.md`
- `wiki-education/concepts/solidity-security.md`
- `wiki-education/concepts/stale-while-revalidate-client-cache.md`
- `wiki-education/concepts/static-code-analysis.md`
- `wiki-education/concepts/steganography.md`
- `wiki-education/concepts/symmetric-encryption.md`
- `wiki-education/concepts/system-security.md`
- `wiki-education/concepts/test-doubles-and-dependency-injection.md`
- `wiki-education/concepts/token-standards-erc20-erc721.md`
- `wiki-education/concepts/transfer-learning-and-domain-adaptation.md`
- `wiki-education/concepts/whitebox-testing-techniques.md`
- `wiki-education/concepts/workload-identification.md`

</details>

<details><summary>Missing from wiki-education/entities (2)</summary>

- `wiki-education/entities/accenture-pte-ltd.md`
- `wiki-education/entities/deepseek.md`

</details>

<details><summary>Missing from wiki-education/examples (39)</summary>

- `wiki-education/examples/hedera-account-creation-js.md`
- `wiki-education/examples/hedera-hts-hcs-batch-js.md`
- `wiki-education/examples/hedera-lecture4-voting-contract.md`
- `wiki-education/examples/hedera-local-ledger-js.md`
- `wiki-education/examples/ict2216-lab11-zap-burp.md`
- `wiki-education/examples/ict2216-lab6-owasp-dependency-check.md`
- `wiki-education/examples/ict2216-lab7-automated-testing.md`
- `wiki-education/examples/ict2216-lab8-static-code-analysis.md`
- `wiki-education/examples/ict2216-lab9-sonarqube.md`
- `wiki-education/examples/ict2216-practical-test-secure-webapp.md`
- `wiki-education/examples/ict3112-assignment2-verification-loop.md`
- `wiki-education/examples/ict3112-frama-c-assignment1-leaderboard.md`
- `wiki-education/examples/ict3112-frama-c-lab0-installation.md`
- `wiki-education/examples/ict3112-frama-c-lab1-first-steps.md`
- `wiki-education/examples/ict3112-frama-c-lab2-loops.md`
- `wiki-education/examples/ict3112-frama-c-lab3-pointers-run.md`
- `wiki-education/examples/ict3112-frama-c-labs-0-2.md`
- `wiki-education/examples/ict3112-hoare-exercises-worked.md`
- `wiki-education/examples/ict3112-lab4-selenium-browser-testing.md`
- `wiki-education/examples/ict3113-a1-ticket-triage-service.md`
- `wiki-education/examples/ict3113-lab-wk11-load-stress-build-c.md`
- `wiki-education/examples/ict3113-lab-wk12-slow-endpoint-worked.md`
- `wiki-education/examples/ict3113-lab1-profiling.md`
- `wiki-education/examples/ict3113-lab2-jmeter-testing.md`
- `wiki-education/examples/ict3113-lec09-worked-examples.md`
- `wiki-education/examples/ict3113-t04-worked-examples.md`
- `wiki-education/examples/ict3113-t05-worked-examples.md`
- `wiki-education/examples/learnix-encrypted-env-build.md`
- `wiki-education/examples/learnix-fontsize-and-srl-pacing.md`
- `wiki-education/examples/learnix-hci-caching-and-loading-session.md`
- `wiki-education/examples/learnix-usage-graph-and-fast-theme-session.md`
- `wiki-education/examples/leetcode-add-two-numbers-python.md`
- `wiki-education/examples/leetcode-array-basics-python.md`
- `wiki-education/examples/leetcode-count-missing-python.md`
- `wiki-education/examples/leetcode-longest-substring-python.md`
- `wiki-education/examples/leetcode-max-element-rearranging-python.md`
- `wiki-education/examples/leetcode-merge-alternately-python.md`
- `wiki-education/examples/leetcode-set-mismatch-python.md`
- `wiki-education/examples/leetcode-stack-ops-python.md`

</details>

<details><summary>Missing from wiki-education/learning (10)</summary>

- `wiki-education/learning/agent-verification-loop-unguarded-paths.md`
- `wiki-education/learning/claude-cli-tool-use-and-frama-c-zero-goals.md`
- `wiki-education/learning/customtkinter-scaling-clips-fixed-widths.md`
- `wiki-education/learning/frama-c-wp-sum-numof-lambda-unsupported.md`
- `wiki-education/learning/frama-c-wsl-install-gotchas.md`
- `wiki-education/learning/gitea-act-runner-dood-networking.md`
- `wiki-education/learning/github-actions-version-deprecations.md`
- `wiki-education/learning/ict3113-fib-memoisation-off-by-one.md`
- `wiki-education/learning/textbook-rsa-64-bit-modulus.md`
- `wiki-education/learning/webdav-proppatch-namespace-overflow.md`

</details>

<details><summary>Missing from wiki-education/resources (12)</summary>

- `wiki-education/resources/ai-agent-frameworks.md`
- `wiki-education/resources/fake-indexeddb.md`
- `wiki-education/resources/frama-c.md`
- `wiki-education/resources/gitea-and-act-runner.md`
- `wiki-education/resources/hoare-logic-notation-cheatsheet.md`
- `wiki-education/resources/hoare-logic-workbench.md`
- `wiki-education/resources/latex-essential-packages.md`
- `wiki-education/resources/ollama-local-inference.md`
- `wiki-education/resources/owasp-cheat-sheet-series.md`
- `wiki-education/resources/owasp-dependency-check.md`
- `wiki-education/resources/owasp-threat-dragon.md`
- `wiki-education/resources/pyarmor.md`

</details>

<details><summary>Missing from wiki-education/sources (59)</summary>

- `wiki-education/sources/ICT2216-lecture6-secure-implementation.md`
- `wiki-education/sources/airbyte-data-mapping-guide.md`
- `wiki-education/sources/atlan-data-mapping-guide.md`
- `wiki-education/sources/cpython-listsort-timsort-powersort.md`
- `wiki-education/sources/hedera-lecture-1-bitcoin-wallets.md`
- `wiki-education/sources/hedera-lecture-2-blockchain-hashing.md`
- `wiki-education/sources/hedera-lecture-3-ethereum-solidity.md`
- `wiki-education/sources/hedera-lecture-4-hapi-tokens.md`
- `wiki-education/sources/ict3112-assignment1-leaderboard-brief.md`
- `wiki-education/sources/ict3112-frama-c-lab1-lab2-pointers-slides.md`
- `wiki-education/sources/ict3112-frama-c-lab3-loops.md`
- `wiki-education/sources/ict3112-lecture-w4-sec2-intro-transcript.md`
- `wiki-education/sources/ict3112-svv-l1.md`
- `wiki-education/sources/ict3112-svv-l2.md`
- `wiki-education/sources/ict3112-svv-l3.md`
- `wiki-education/sources/ict3112-svv-l4.md`
- `wiki-education/sources/ict3112-svv-l5-0.md`
- `wiki-education/sources/ict3112-svv-l5-1.md`
- `wiki-education/sources/ict3112-svv-l5-2.md`
- `wiki-education/sources/ict3112-svv-l5-3.md`
- `wiki-education/sources/ict3112-svv-l6-0.md`
- `wiki-education/sources/ict3112-svv-l6-1.md`
- `wiki-education/sources/ict3112-svv-l6-2.md`
- `wiki-education/sources/ict3112-svv-lab4.md`
- `wiki-education/sources/ict3113-pod-l1.md`
- `wiki-education/sources/ict3113-pod-l2.md`
- `wiki-education/sources/ict3113-pod-l3.md`
- `wiki-education/sources/ict3113-pod-l4.md`
- `wiki-education/sources/ict3113-pod-l5.md`
- `wiki-education/sources/ict3113-pod-l6.md`
- `wiki-education/sources/ict3113-pod-l7.md`
- `wiki-education/sources/ict3113-pod-lab-wk11-load-stress.md`
- `wiki-education/sources/ict3113-pod-lec11-12-kubernetes-docker.md`
- `wiki-education/sources/ict3113-pod-t04.md`
- `wiki-education/sources/ict3113-pod-t05.md`
- `wiki-education/sources/inf2005-csf-access-control.md`
- `wiki-education/sources/inf2005-csf-crypto1.md`
- `wiki-education/sources/inf2005-csf-crypto2.md`
- `wiki-education/sources/inf2005-csf-ethical-hacking.md`
- `wiki-education/sources/inf2005-csf-malware-introduction.md`
- `wiki-education/sources/inf2005-csf-social-engineering.md`
- `wiki-education/sources/inf2005-csf-steganography.md`
- `wiki-education/sources/inf2005-csf-system-security.md`
- `wiki-education/sources/kubernetes-official-docs.md`
- `wiki-education/sources/ml-summer-school-lec1.md`
- `wiki-education/sources/ml-summer-school-lec2.md`
- `wiki-education/sources/ml-summer-school-lec2a.md`
- `wiki-education/sources/ml-summer-school-lec2b.md`
- `wiki-education/sources/ml-summer-school-lec3.md`
- `wiki-education/sources/ml-summer-school-lec4a.md`
- `wiki-education/sources/ml-summer-school-lec4b.md`
- `wiki-education/sources/ml-summer-school-lec5.md`
- `wiki-education/sources/ml-summer-school-lec6.md`
- `wiki-education/sources/opencv-docs.md`
- `wiki-education/sources/pdqsort-peters-2021.md`
- `wiki-education/sources/solidity-advanced-patterns-sources.md`
- `wiki-education/sources/solidity-docs-0.8.36.md`
- `wiki-education/sources/sorting-lower-bound-decision-tree.md`
- `wiki-education/sources/vqsort-vectorized-quicksort-2022.md`

</details>

<details><summary>Missing from wiki-education/synthesis (11)</summary>

- `wiki-education/synthesis/research-accenture-pte-ltd.md`
- `wiki-education/synthesis/research-ai-agent-setup.md`
- `wiki-education/synthesis/research-bitcoin-history.md`
- `wiki-education/synthesis/research-blockchain-microcredentials.md`
- `wiki-education/synthesis/research-browser-extensions.md`
- `wiki-education/synthesis/research-distributed-ledger-technology.md`
- `wiki-education/synthesis/research-hedera-network.md`
- `wiki-education/synthesis/research-latex-formatting.md`
- `wiki-education/synthesis/research-prompt-injection.md`
- `wiki-education/synthesis/research-social-engineering.md`
- `wiki-education/synthesis/research-sorting-algorithms.md`

</details>

## 6. Main Index

No entry in any main index points to a missing page. `wiki-education/index.md` does not list 32 pages, of which 21 are area pages.

<details><summary>Not in the education index (32)</summary>

- `wiki-education/areas/agile-project-management.md`
- `wiki-education/areas/computer-architecture.md`
- `wiki-education/areas/computer-networks.md`
- `wiki-education/areas/computer-science.md`
- `wiki-education/areas/computer-vision.md`
- `wiki-education/areas/cryptography.md`
- `wiki-education/areas/database-systems.md`
- `wiki-education/areas/edge-computing.md`
- `wiki-education/areas/embedded-systems.md`
- `wiki-education/areas/hci.md`
- `wiki-education/areas/it-ethics.md`
- `wiki-education/areas/machine-learning.md`
- `wiki-education/areas/mathematics.md`
- `wiki-education/areas/mobile-development.md`
- `wiki-education/areas/operating-systems.md`
- `wiki-education/areas/performance-optimisation-design.md`
- `wiki-education/areas/programming-fundamentals.md`
- `wiki-education/areas/secure-software-development.md`
- `wiki-education/areas/software-engineering.md`
- `wiki-education/areas/software-verification-validation.md`
- `wiki-education/areas/web-development.md`
- `wiki-education/concepts/network-security-attacks.md`
- `wiki-education/entities/nick-szabo.md`
- `wiki-education/entities/satoshi-nakamoto.md`
- `wiki-education/entities/vitalik-buterin.md`
- `wiki-education/examples/ict2216-project-vite-refactor.md`
- `wiki-education/examples/ict3112-assignment2-verification-loop.md`
- `wiki-education/learning/hoare-logic-bottom-up-proof-method.md`
- `wiki-education/learning/research-software-testing.md`
- `wiki-education/learning/vite-react-spa-migration.md`
- `wiki-education/resources/hoare-logic-notation-cheatsheet.md`
- `wiki-education/resources/vite.md`

</details>

## 7. Frontmatter Gaps

| Field | Pages without it |
|---|---|
| updated | 116 |
| created | 114 |
| status | 109 |
| title | 58 |
| tags | 40 |
| type | 1 |
| NO FRONTMATTER | 1 |


<details><summary>Pages and missing fields</summary>

- `wiki-claude/sources/anthropic-building-effective-agents.md`: created, updated
- `wiki-claude/sources/anthropic-mcp-launch-2024.md`: created, updated
- `wiki-claude/sources/claude-code-mods-announcement.md`: created, updated
- `wiki-claude/sources/claude-code-mods-docs.md`: created, updated
- `wiki-claude/sources/mcp-first-year-2025.md`: created, updated
- `wiki-claude/sources/mcp-spec-2025-11-25.md`: created, updated
- `wiki-education/areas/agile-project-management.md`: created
- `wiki-education/areas/computer-architecture.md`: created
- `wiki-education/areas/computer-science.md`: created
- `wiki-education/areas/database-systems.md`: created
- `wiki-education/areas/embedded-systems.md`: created, updated
- `wiki-education/areas/hci.md`: created
- `wiki-education/areas/it-ethics.md`: created, updated
- `wiki-education/areas/machine-learning.md`: created
- `wiki-education/areas/mathematics.md`: created
- `wiki-education/areas/mobile-development.md`: created
- `wiki-education/areas/operating-systems.md`: created
- `wiki-education/areas/secure-software-development.md`: created
- `wiki-education/areas/software-engineering.md`: created
- `wiki-education/areas/web-development.md`: created
- `wiki-education/concepts/ai-agent-architecture.md`: status
- `wiki-education/concepts/ai-ethics-and-digital-society.md`: created, updated
- `wiki-education/concepts/array-manipulation-patterns.md`: status
- `wiki-education/concepts/behavioural-ethics-and-workplace.md`: created, updated
- `wiki-education/concepts/browser-based-system-testing.md`: tags, title
- `wiki-education/concepts/cloud-native.md`: title
- `wiki-education/concepts/convolutional-neural-networks.md`: created
- `wiki-education/concepts/customtkinter-widget-scaling.md`: tags, title
- `wiki-education/concepts/customtkinter-window-lifecycle.md`: tags, title
- `wiki-education/concepts/data-mapping.md`: title
- `wiki-education/concepts/digital-image-processing.md`: created
- `wiki-education/concepts/distributed-ledger-technology.md`: status
- `wiki-education/concepts/embedded-io-and-interrupts.md`: created, updated
- `wiki-education/concepts/embedded-sensor-fusion-and-edge.md`: created, updated
- `wiki-education/concepts/embedded-systems-fundamentals.md`: created, updated
- `wiki-education/concepts/embedded-testing-and-optimisation.md`: created, updated
- `wiki-education/concepts/embedded-timers-and-rtos.md`: created, updated
- `wiki-education/concepts/ethical-frameworks.md`: created, updated
- `wiki-education/concepts/github-actions-cicd.md`: title
- `wiki-education/concepts/greedy-patterns.md`: status
- `wiki-education/concepts/hedera-network.md`: status
- `wiki-education/concepts/kubernetes.md`: title
- `wiki-education/concepts/latex-formatting.md`: status
- `wiki-education/concepts/linked-list-patterns.md`: status
- `wiki-education/concepts/management-consulting-industry.md`: status
- `wiki-education/concepts/ml-evaluation-metrics.md`: created
- `wiki-education/concepts/model-cascade-break-even.md`: status
- `wiki-education/concepts/nginx-reverse-proxy-and-tls.md`: title
- `wiki-education/concepts/privacy-data-protection-and-ip.md`: created, updated
- `wiki-education/concepts/pyinstaller-secret-protection.md`: updated, tags, title
- `wiki-education/concepts/secure-deployment-practices.md`: status
- `wiki-education/concepts/secure-input-validation.md`: status
- `wiki-education/concepts/security-terminology.md`: status
- `wiki-education/concepts/security-testing-and-verification.md`: status
- `wiki-education/concepts/simulation-patterns.md`: status
- `wiki-education/concepts/sliding-window-patterns.md`: status
- `wiki-education/concepts/stale-while-revalidate-client-cache.md`: tags, title
- `wiki-education/concepts/static-code-analysis.md`: status
- `wiki-education/concepts/test-doubles-and-dependency-injection.md`: tags, title
- `wiki-education/concepts/transfer-learning-and-domain-adaptation.md`: created
- `wiki-education/entities/nick-szabo.md`: created, updated
- `wiki-education/entities/satoshi-nakamoto.md`: created, updated
- `wiki-education/entities/vitalik-buterin.md`: created, updated
- `wiki-education/examples/ict2216-lab1-docker-compose.md`: updated
- `wiki-education/examples/ict2216-lab11-zap-burp.md`: title
- `wiki-education/examples/ict2216-lab2-securityrat.md`: updated
- `wiki-education/examples/ict2216-lab3-threat-modeling-tool.md`: created
- `wiki-education/examples/ict2216-lab5-github-actions.md`: title
- `wiki-education/examples/ict2216-lab6-owasp-dependency-check.md`: title
- `wiki-education/examples/ict2216-lab7-automated-testing.md`: title
- `wiki-education/examples/ict2216-lab8-static-code-analysis.md`: title
- `wiki-education/examples/ict2216-lab9-sonarqube.md`: title
- `wiki-education/examples/ict2216-practical-test-secure-webapp.md`: title
- `wiki-education/examples/ict2216-project-deployment-phases-9-12.md`: tags, title
- `wiki-education/examples/ict2216-project-phase4-auth.md`: updated
- `wiki-education/examples/ict3112-array-exercises-worked.md`: status
- `wiki-education/examples/ict3112-assignment2-verification-loop.md`: updated
- `wiki-education/examples/ict3112-frama-c-lab0-installation.md`: status
- `wiki-education/examples/ict3112-frama-c-lab1-first-steps.md`: status
- `wiki-education/examples/ict3112-frama-c-lab2-loops.md`: status
- `wiki-education/examples/ict3112-frama-c-lab3-loops-run.md`: status
- `wiki-education/examples/ict3112-frama-c-lab3-pointers-run.md`: status
- `wiki-education/examples/ict3112-frama-c-labs-0-2.md`: status
- `wiki-education/examples/ict3112-hoare-exercises-worked.md`: status
- `wiki-education/examples/ict3112-lab1-nunit-tdd-calculator.md`: title
- `wiki-education/examples/ict3112-lab2-reqnroll-bdd.md`: tags, title
- `wiki-education/examples/ict3112-lab3-ci-and-dependencies.md`: tags, title
- `wiki-education/examples/ict3112-lab4-selenium-browser-testing.md`: tags, title
- `wiki-education/examples/ict3112-loop-invariant-exercises-worked.md`: status
- `wiki-education/examples/ict3113-a1-ticket-triage-service.md`: status
- `wiki-education/examples/ict3113-lab-wk11-load-stress-build-c.md`: title
- `wiki-education/examples/ict3113-lab-wk12-slow-endpoint-worked.md`: title
- `wiki-education/examples/ict3113-lab1-profiling.md`: title
- `wiki-education/examples/ict3113-lab2-jmeter-testing.md`: title
- `wiki-education/examples/ict3113-t04-worked-examples.md`: title
- `wiki-education/examples/ict3113-t05-worked-examples.md`: title
- `wiki-education/examples/inf2005-acw1-stego-verification.md`: title
- `wiki-education/examples/inf2005-acw3-mod-dav-fs-proppatch-dos.md`: title
- `wiki-education/examples/learnix-encrypted-env-build.md`: updated, tags, title
- `wiki-education/examples/learnix-fontsize-and-srl-pacing.md`: updated, tags, title
- `wiki-education/examples/learnix-hci-caching-and-loading-session.md`: updated, tags, title
- `wiki-education/examples/learnix-usage-graph-and-fast-theme-session.md`: updated, tags, title
- `wiki-education/examples/leetcode-add-two-numbers-python.md`: status
- `wiki-education/examples/leetcode-array-basics-python.md`: status
- `wiki-education/examples/leetcode-count-missing-python.md`: status
- `wiki-education/examples/leetcode-longest-substring-python.md`: status
- `wiki-education/examples/leetcode-max-element-rearranging-python.md`: status
- `wiki-education/examples/leetcode-merge-alternately-python.md`: status
- `wiki-education/examples/leetcode-set-mismatch-python.md`: status
- `wiki-education/examples/leetcode-stack-ops-python.md`: status
- `wiki-education/examples/stock-prediction-neural-network.md`: created, updated, tags
- `wiki-education/learning/agent-verification-loop-unguarded-paths.md`: status, created
- `wiki-education/learning/claude-cli-tool-use-and-frama-c-zero-goals.md`: updated
- `wiki-education/learning/customtkinter-after-teardown.md`: tags, title
- `wiki-education/learning/customtkinter-fast-theme-rebuild.md`: tags, title
- `wiki-education/learning/customtkinter-scaling-clipped-window.md`: tags, title
- `wiki-education/learning/customtkinter-scaling-clips-fixed-widths.md`: tags, title
- `wiki-education/learning/customtkinter-subclass-method-collision.md`: tags, title
- `wiki-education/learning/docker-compose-build-context.md`: updated
- `wiki-education/learning/docker-named-volume-stale-content.md`: updated
- `wiki-education/learning/docker-ro-mount-chmod-fails.md`: tags, title
- `wiki-education/learning/docker-volume-host-dir-created-as-root.md`: tags, title
- `wiki-education/learning/docker-windows-crlf.md`: updated
- `wiki-education/learning/dotnet-locked-exe-msb3021.md`: created
- `wiki-education/learning/frama-c-wp-sum-numof-lambda-unsupported.md`: updated
- `wiki-education/learning/frama-c-wsl-install-gotchas.md`: updated
- `wiki-education/learning/git-amend-remove-sensitive-push.md`: tags, title
- `wiki-education/learning/gitea-act-runner-dood-networking.md`: title
- `wiki-education/learning/github-actions-version-deprecations.md`: type, status, created, updated, tags, title
- `wiki-education/learning/hoare-logic-bottom-up-proof-method.md`: status
- `wiki-education/learning/ict1012-operating-systems-study-notes.md`: created
- `wiki-education/learning/ict3112-lab3-tooling-gotchas.md`: tags, title
- `wiki-education/learning/ict3113-fib-memoisation-off-by-one.md`: title
- `wiki-education/learning/inf1005-web-systems-study-notes.md`: created
- `wiki-education/learning/inf1008-data-structures-algorithms-study-notes.md`: created
- `wiki-education/learning/inf2003-database-systems-study-notes.md`: created
- `wiki-education/learning/learnix-srl-keyword-detection-pitfalls.md`: tags, title
- `wiki-education/learning/mixin-type-checking-pylance.md`: tags, title
- `wiki-education/learning/n-plus-one-remote-queries-token-usage.md`: tags, title
- `wiki-education/learning/prompt-injection-in-lab-handout-pdf.md`: created
- `wiki-education/learning/psm1-cheatsheet-study-notes.md`: created
- `wiki-education/learning/scrum-master-exam-study-notes.md`: created
- `wiki-education/learning/scrum-open-assessment-study-notes.md`: created
- `wiki-education/learning/ssh-stdout-known-hosts-warning.md`: title
- `wiki-education/learning/textbook-rsa-64-bit-modulus.md`: created
- `wiki-education/learning/webdav-proppatch-namespace-overflow.md`: NO FRONTMATTER
- `wiki-education/learning/windows-openssl-strawberry-broken.md`: tags, title
- `wiki-education/resources/ai-agent-frameworks.md`: status
- `wiki-education/resources/fake-indexeddb.md`: tags, title
- `wiki-education/resources/frama-c.md`: status, updated
- `wiki-education/resources/gitea-and-act-runner.md`: title
- `wiki-education/resources/hoare-logic-notation-cheatsheet.md`: status
- `wiki-education/resources/latex-essential-packages.md`: status
- `wiki-education/resources/microsoft-threat-modeling-tool.md`: tags, title
- `wiki-education/resources/ollama-local-inference.md`: status
- `wiki-education/resources/owasp-cheat-sheet-series.md`: status, created, updated
- `wiki-education/resources/owasp-dependency-check.md`: title
- `wiki-education/resources/owasp-threat-dragon.md`: title
- `wiki-education/resources/pyarmor.md`: updated, tags, title
- `wiki-education/resources/securityrat.md`: updated
- `wiki-education/sources/ICT1011-computer-organisation-architecture.md`: created, updated
- `wiki-education/sources/ICT1012-operating-systems.md`: created, updated
- `wiki-education/sources/ICT2112-software-design.md`: created, updated
- `wiki-education/sources/ICT2113-software-modelling.md`: created, updated, tags
- `wiki-education/sources/ICT2216-lecture-10-module-overview-secure-concepts.md`: status, updated
- `wiki-education/sources/ICT2216-lecture-7-secure-coding.md`: status
- `wiki-education/sources/ICT2216-lecture-7-transcript.md`: status
- `wiki-education/sources/ICT2216-lecture-8-secure-testing.md`: status, created, updated
- `wiki-education/sources/ICT2216-lecture-9-static-code-analysis.md`: status
- `wiki-education/sources/ICT2216-lecture-9-transcript.md`: status
- `wiki-education/sources/ICT2216-secure-software-development.md`: created, updated, tags
- `wiki-education/sources/INF1003-mathematics-1.md`: created, updated, tags
- `wiki-education/sources/INF1004-mathematics-2.md`: created, updated
- `wiki-education/sources/INF1005-web-systems-technologies.md`: created, updated
- `wiki-education/sources/INF1007-ethics-professional-conduct.md`: created, updated
- `wiki-education/sources/INF1008-data-structures-algorithms.md`: created, updated, tags
- `wiki-education/sources/INF1009-object-oriented-programming.md`: created, updated, tags
- `wiki-education/sources/INF2002-human-computer-interaction.md`: created, updated, tags
- `wiki-education/sources/INF2003-database-systems.md`: created, updated
- `wiki-education/sources/INF2004-embedded-systems-programming.md`: created, updated
- `wiki-education/sources/INF2007-mobile-app-development.md`: created, updated, tags
- `wiki-education/sources/INF2008-machine-learning.md`: created, updated
- `wiki-education/sources/alice-labs-agent-frameworks-2026.md`: status
- `wiki-education/sources/atlantic-council-cbdc-tracker-2026.md`: created, updated
- `wiki-education/sources/aws-agentic-ai-patterns-2025.md`: created, updated
- `wiki-education/sources/chainalysis-crypto-crime-report-2025.md`: created, updated
- `wiki-education/sources/cpython-listsort-timsort-powersort.md`: created, updated
- `wiki-education/sources/emonts-latex-best-practices.md`: status
- `wiki-education/sources/furmanets-ai-agents-2026.md`: status
- `wiki-education/sources/hacken-smart-contract-vulnerabilities-2025.md`: created, updated
- `wiki-education/sources/hedera-lecture-1-bitcoin-wallets.md`: created, updated
- `wiki-education/sources/hedera-lecture-2-blockchain-hashing.md`: created, updated
- `wiki-education/sources/hedera-lecture-3-ethereum-solidity.md`: created, updated
- `wiki-education/sources/hedera-lecture-4-hapi-tokens.md`: status, created, updated
- `wiki-education/sources/humanloop-rag-architectures-2025.md`: created, updated
- `wiki-education/sources/ict3112-lecture-w4-sec2-intro-transcript.md`: status, created, updated
- `wiki-education/sources/ict3112-svv-l1.md`: status, updated
- `wiki-education/sources/ict3112-svv-l2.md`: status, updated
- `wiki-education/sources/ict3112-svv-l3.md`: status, updated
- `wiki-education/sources/ict3112-svv-l4.md`: status, updated
- `wiki-education/sources/ict3112-svv-l5-0.md`: status, updated
- `wiki-education/sources/ict3112-svv-l5-1.md`: status, updated
- `wiki-education/sources/ict3112-svv-l5-2.md`: status, updated
- `wiki-education/sources/ict3112-svv-l5-3.md`: status, updated
- `wiki-education/sources/ict3112-svv-l6-0.md`: status, updated
- `wiki-education/sources/ict3112-svv-l6-1.md`: status, updated
- `wiki-education/sources/ict3112-svv-l6-2.md`: status, updated
- `wiki-education/sources/ict3112-svv-lab4.md`: status, updated
- `wiki-education/sources/ict3113-pod-l1.md`: status, updated
- `wiki-education/sources/ict3113-pod-l2.md`: status, updated
- `wiki-education/sources/ict3113-pod-l3.md`: status, updated
- `wiki-education/sources/ict3113-pod-l4.md`: status
- `wiki-education/sources/ict3113-pod-l5.md`: status
- `wiki-education/sources/ict3113-pod-l6.md`: status
- `wiki-education/sources/ict3113-pod-lec11-12-kubernetes-docker.md`: created
- `wiki-education/sources/ict3113-pod-t04.md`: status
- `wiki-education/sources/ict3113-pod-t05.md`: status
- `wiki-education/sources/inf2005-csf-access-control.md`: status, updated
- `wiki-education/sources/inf2005-csf-crypto1.md`: status, updated
- `wiki-education/sources/inf2005-csf-crypto2.md`: status, updated
- `wiki-education/sources/inf2005-csf-digital-forensics.md`: status, created, updated
- `wiki-education/sources/inf2005-csf-iot-security.md`: status, created, updated
- `wiki-education/sources/inf2005-csf-malware-introduction.md`: status, created, updated
- `wiki-education/sources/inf2005-csf-network-security-attacks.md`: status, created, updated
- `wiki-education/sources/inf2005-csf-network-security-defence.md`: status, created, updated
- `wiki-education/sources/inf2005-csf-steganography.md`: status, updated
- `wiki-education/sources/inf2005-csf-system-security.md`: status, created, updated
- `wiki-education/sources/inf2005-week10-tutorial-scanning-packet-analysis.md`: status, created, updated
- `wiki-education/sources/layer2-scaling-comparison-2025.md`: created, updated
- `wiki-education/sources/leetcode-add-two-numbers.md`: status
- `wiki-education/sources/leetcode-array-basics.md`: status
- `wiki-education/sources/leetcode-count-missing.md`: status
- `wiki-education/sources/leetcode-longest-substring.md`: status
- `wiki-education/sources/leetcode-max-element-rearranging.md`: status
- `wiki-education/sources/leetcode-merge-alternately.md`: status
- `wiki-education/sources/leetcode-set-mismatch.md`: status
- `wiki-education/sources/leetcode-stack-ops.md`: status
- `wiki-education/sources/ml-summer-school-lec1.md`: created, updated
- `wiki-education/sources/ml-summer-school-lec2.md`: created, updated
- `wiki-education/sources/ml-summer-school-lec2a.md`: created, updated
- `wiki-education/sources/ml-summer-school-lec2b.md`: created, updated
- `wiki-education/sources/ml-summer-school-lec3.md`: created, updated
- `wiki-education/sources/ml-summer-school-lec4a.md`: created, updated
- `wiki-education/sources/ml-summer-school-lec4b.md`: created, updated
- `wiki-education/sources/ml-summer-school-lec5.md`: created, updated
- `wiki-education/sources/ml-summer-school-lec6.md`: created, updated
- `wiki-education/sources/opencv-docs.md`: status, updated
- `wiki-education/sources/overleaf-learn-latex-30min.md`: status
- `wiki-education/sources/owasp-cheat-sheet-series-index.md`: status, created, updated
- `wiki-education/sources/owasp-security-terminology-cheat-sheet.md`: status, created, updated
- `wiki-education/sources/pdqsort-peters-2021.md`: created, updated
- `wiki-education/sources/pinecone-rag-guide.md`: created, updated
- `wiki-education/sources/scrum-guide-2020.md`: created, updated, tags
- `wiki-education/sources/solidity-advanced-patterns-sources.md`: status, created, updated
- `wiki-education/sources/solidity-docs-0.8.36.md`: status, created, updated
- `wiki-education/sources/sorting-lower-bound-decision-tree.md`: created, updated
- `wiki-education/sources/vqsort-vectorized-quicksort-2022.md`: created, updated
- `wiki-education/synthesis/data-mapper-repository-room-retrofit.md`: created
- `wiki-education/synthesis/dip-hilt-dependency-injection.md`: created
- `wiki-education/synthesis/ict1011-ict1012-architecture-bridge.md`: created
- `wiki-education/synthesis/maths-to-ml-bridge.md`: created
- `wiki-education/synthesis/re-elicitation-cia-aaa-security-requirements.md`: created
- `wiki-education/synthesis/re-elicitation-hci-needfinding.md`: created
- `wiki-education/synthesis/research-bitcoin-history.md`: status
- `wiki-education/synthesis/research-blockchain-microcredentials.md`: status
- `wiki-education/synthesis/research-browser-extensions.md`: status
- `wiki-education/synthesis/research-distributed-ledger-technology.md`: status
- `wiki-education/synthesis/research-game-saas-ideas.md`: status
- `wiki-education/synthesis/research-hedera-network.md`: status
- `wiki-education/synthesis/research-non-game-niche-saas.md`: status
- `wiki-education/synthesis/research-prompt-injection.md`: status
- `wiki-education/synthesis/research-simple-saas-ideas.md`: status
- `wiki-education/synthesis/research-social-engineering.md`: status
- `wiki-education/synthesis/rest-api-cross-stack.md`: created
- `wiki-education/synthesis/web-security-ssdlc-bridge.md`: created

</details>

## 8. Stale Claims

- `wiki-education/overview.md`: the statistics are from 2026-05-15 (14 sources, 53 concepts, 11 areas). There are now 154 source pages, 214 concept pages and 21 area pages. It also describes one wiki instead of four.
- `wiki-education/areas/computer-vision.md`: lists convolutional neural networks as a planned topic, although `concepts/convolutional-neural-networks.md` exists.
- Six pages carry a contradiction callout. They are deliberate records and need a decision only from you.

## 9. Missing Pages

Candidates found by searching for a selected list of terms, not every term in the vault.

| Term | Pages that mention it | Suggestion |
|---|---|---|
| GDPR and PDPA | 16 and 9 | Possibly a comparison page |
| OAuth and JWT | 12 and 7 | One page on token-based authentication |
| LangChain and LangGraph | 11 and 8 | Covered in part by `resources/ai-agent-frameworks.md` |
| MQTT | 5 | Wait for an INF2009 lecture |

## 10. Address Validation

- Counter: next address is `c-000295`; no address is at or above it, and every format is valid.
- **Errors, duplicated addresses:** 7

| Address | Pages |
|---|---|
| `c-000075` | `wiki-education/concepts/cryptographic-hash-functions.md`, `wiki-education/sources/leetcode-array-basics.md`, `wiki-education/synthesis/research-kubernetes.md` |
| `c-000082` | `wiki-education/concepts/cloud-native.md`, `wiki-education/sources/leetcode-stack-ops.md` |
| `c-000122` | `wiki-education/sources/ICT2216-lecture-9-transcript.md`, `wiki-education/sources/ict3113-pod-l5.md` |
| `c-000123` | `wiki-education/concepts/classical-ciphers-and-cryptanalysis.md`, `wiki-education/sources/ict3113-pod-l6.md` |
| `c-000124` | `wiki-education/concepts/public-key-cryptography-and-key-exchange.md`, `wiki-education/sources/ict3113-pod-t04.md` |
| `c-000125` | `wiki-education/examples/inf2005-lab-wk1-cryptography.md`, `wiki-education/sources/ict3113-pod-t05.md` |
| `c-000134` | `wiki-education/sources/inf2005-csf-iot-security.md`, `wiki-education/synthesis/research-non-game-niche-saas.md` |

- **Errors, no address although created after 2026-04-23:** 312
- **Cannot be classified, with neither a created date nor an address:** 96
- **Address map:** 155 entries in `raw/.manifest.json` still use the old `wiki/` path. All 155 pages exist under `wiki-education/` or another wiki folder. 147 addresses match; the other 8 pages have no address in their frontmatter.

<details><summary>Dated pages with no address (312)</summary>

- `wiki-claude/concepts/claude-code-mods.md`
- `wiki-claude/concepts/mcp-model-context-protocol.md`
- `wiki-claude/concepts/mcp-security.md`
- `wiki-claude/entities/agentic-ai-foundation-aaif.md`
- `wiki-claude/examples/claude-code-mods-reference-set.md`
- `wiki-claude/sources/anthropic-effective-context-engineering.md`
- `wiki-claude/synthesis/research-claude-code-mods.md`
- `wiki-claude/synthesis/research-mcp-servers.md`
- `wiki-education/areas/computer-vision.md`
- `wiki-education/areas/cryptography.md`
- `wiki-education/areas/performance-optimisation-design.md`
- `wiki-education/areas/software-verification-validation.md`
- `wiki-education/concepts/access-control.md`
- `wiki-education/concepts/acsl-contract-strength-and-pointer-memory.md`
- `wiki-education/concepts/acsl-sorted-array-insert-pattern.md`
- `wiki-education/concepts/ai-in-medicine.md`
- `wiki-education/concepts/ai-workflow-orchestration.md`
- `wiki-education/concepts/ai-workflows.md`
- `wiki-education/concepts/assembly-programming-msp430.md`
- `wiki-education/concepts/bitcoin-history.md`
- `wiki-education/concepts/blackbox-testing-techniques.md`
- `wiki-education/concepts/blockchain-microcredentials.md`
- `wiki-education/concepts/browser-based-system-testing.md`
- `wiki-education/concepts/browser-extensions.md`
- `wiki-education/concepts/comparison-sort-lower-bound.md`
- `wiki-education/concepts/computer-architecture-fundamentals.md`
- `wiki-education/concepts/connection-pool-diagnosis.md`
- `wiki-education/concepts/context-compression-llm.md`
- `wiki-education/concepts/cpu-scheduling-and-synchronisation.md`
- `wiki-education/concepts/crypto-wallets.md`
- `wiki-education/concepts/customtkinter-widget-scaling.md`
- `wiki-education/concepts/customtkinter-window-lifecycle.md`
- `wiki-education/concepts/database-indexing-transactions.md`
- `wiki-education/concepts/database-normalisation.md`
- `wiki-education/concepts/deadlocks.md`
- `wiki-education/concepts/digital-forensics.md`
- `wiki-education/concepts/distributed-ledger-technology.md`
- `wiki-education/concepts/docker-compose.md`
- `wiki-education/concepts/er-diagrams.md`
- `wiki-education/concepts/ethereum-evm.md`
- `wiki-education/concepts/file-format-prompt-injection.md`
- `wiki-education/concepts/file-systems.md`
- `wiki-education/concepts/github-actions-cicd.md`
- `wiki-education/concepts/heapsort.md`
- `wiki-education/concepts/hedera-network.md`
- `wiki-education/concepts/hoare-logic.md`
- `wiki-education/concepts/html-and-css.md`
- `wiki-education/concepts/hybrid-sorting-algorithms.md`
- `wiki-education/concepts/io-and-memory-systems.md`
- `wiki-education/concepts/javascript-fundamentals.md`
- `wiki-education/concepts/kv-cache-compression.md`
- `wiki-education/concepts/loop-invariants.md`
- `wiki-education/concepts/malware.md`
- `wiki-education/concepts/management-consulting-industry.md`
- `wiki-education/concepts/medmnist-v2-datasets.md`
- `wiki-education/concepts/memory-and-virtual-memory.md`
- `wiki-education/concepts/ml-classification-models.md`
- `wiki-education/concepts/model-cascade-break-even.md`
- `wiki-education/concepts/network-security-attacks.md`
- `wiki-education/concepts/network-security-defence.md`
- `wiki-education/concepts/nginx-reverse-proxy-and-tls.md`
- `wiki-education/concepts/non-comparison-sorting.md`
- `wiki-education/concepts/nosql-and-data-warehousing.md`
- `wiki-education/concepts/opencv-core.md`
- `wiki-education/concepts/opencv-image-processing.md`
- `wiki-education/concepts/os-processes-and-threads.md`
- `wiki-education/concepts/performance-engineering.md`
- `wiki-education/concepts/performance-metrics.md`
- `wiki-education/concepts/prompt-compression.md`
- `wiki-education/concepts/prompt-injection.md`
- `wiki-education/concepts/pyinstaller-secret-protection.md`
- `wiki-education/concepts/python-profiling.md`
- `wiki-education/concepts/rag-architectures.md`
- `wiki-education/concepts/relational-algebra-and-sql.md`
- `wiki-education/concepts/relational-database-fundamentals.md`
- `wiki-education/concepts/retrieval-augmented-generation.md`
- `wiki-education/concepts/scrum-framework.md`
- `wiki-education/concepts/secure-software-requirements.md`
- `wiki-education/concepts/security-by-design-principles.md`
- `wiki-education/concepts/server-side-web-development.md`
- `wiki-education/concepts/shellsort.md`
- `wiki-education/concepts/simd-and-parallel-sorting.md`
- `wiki-education/concepts/social-engineering.md`
- `wiki-education/concepts/software-architecture-patterns.md`
- `wiki-education/concepts/software-design-process.md`
- `wiki-education/concepts/software-testing-fundamentals.md`
- `wiki-education/concepts/software-verification-and-validation.md`
- `wiki-education/concepts/solidity-advanced-patterns.md`
- `wiki-education/concepts/solidity-fundamentals.md`
- `wiki-education/concepts/solidity-security.md`
- `wiki-education/concepts/stale-while-revalidate-client-cache.md`
- `wiki-education/concepts/steganography.md`
- `wiki-education/concepts/symmetric-encryption.md`
- `wiki-education/concepts/system-security.md`
- `wiki-education/concepts/test-design-techniques.md`
- `wiki-education/concepts/test-doubles-and-dependency-injection.md`
- `wiki-education/concepts/test-driven-development.md`
- `wiki-education/concepts/threat-modeling.md`
- `wiki-education/concepts/token-standards-erc20-erc721.md`
- `wiki-education/concepts/web-fundamentals.md`
- `wiki-education/concepts/web-security-and-devops.md`
- `wiki-education/concepts/whitebox-testing-techniques.md`
- `wiki-education/concepts/workload-identification.md`
- `wiki-education/entities/accenture-pte-ltd.md`
- `wiki-education/entities/graphrag-microsoft.md`
- `wiki-education/entities/llmlingua.md`
- `wiki-education/examples/hedera-account-creation-js.md`
- `wiki-education/examples/hedera-hts-hcs-batch-js.md`
- `wiki-education/examples/hedera-lecture4-voting-contract.md`
- `wiki-education/examples/hedera-local-ledger-js.md`
- `wiki-education/examples/ict2216-lab1-docker-compose.md`
- `wiki-education/examples/ict2216-lab11-zap-burp.md`
- `wiki-education/examples/ict2216-lab2-securityrat.md`
- `wiki-education/examples/ict2216-lab4-owasp-threat-dragon.md`
- `wiki-education/examples/ict2216-lab5-github-actions.md`
- `wiki-education/examples/ict2216-lab6-owasp-dependency-check.md`
- `wiki-education/examples/ict2216-lab7-automated-testing.md`
- `wiki-education/examples/ict2216-lab8-static-code-analysis.md`
- `wiki-education/examples/ict2216-lab9-sonarqube.md`
- `wiki-education/examples/ict2216-practical-test-secure-webapp.md`
- `wiki-education/examples/ict2216-project-deployment-phases-9-12.md`
- `wiki-education/examples/ict2216-project-phase4-auth.md`
- `wiki-education/examples/ict2216-project-vite-refactor.md`
- `wiki-education/examples/ict3112-assignment2-verification-loop.md`
- `wiki-education/examples/ict3112-frama-c-assignment1-leaderboard.md`
- `wiki-education/examples/ict3112-frama-c-lab0-installation.md`
- `wiki-education/examples/ict3112-frama-c-lab1-first-steps.md`
- `wiki-education/examples/ict3112-frama-c-lab2-loops.md`
- `wiki-education/examples/ict3112-frama-c-lab3-loops-run.md`
- `wiki-education/examples/ict3112-frama-c-lab3-pointers-run.md`
- `wiki-education/examples/ict3112-frama-c-labs-0-2.md`
- `wiki-education/examples/ict3112-hoare-exercises-worked.md`
- `wiki-education/examples/ict3112-lab1-nunit-tdd-calculator.md`
- `wiki-education/examples/ict3112-lab2-reqnroll-bdd.md`
- `wiki-education/examples/ict3112-lab3-ci-and-dependencies.md`
- `wiki-education/examples/ict3112-lab4-selenium-browser-testing.md`
- `wiki-education/examples/ict3113-a1-ticket-triage-service.md`
- `wiki-education/examples/ict3113-lab-wk11-load-stress-build-c.md`
- `wiki-education/examples/ict3113-lab-wk12-slow-endpoint-worked.md`
- `wiki-education/examples/ict3113-lab1-profiling.md`
- `wiki-education/examples/ict3113-lab2-jmeter-testing.md`
- `wiki-education/examples/inf2005-acw1-stego-verification.md`
- `wiki-education/examples/inf2005-acw3-mod-dav-fs-proppatch-dos.md`
- `wiki-education/examples/learnix-encrypted-env-build.md`
- `wiki-education/examples/learnix-fontsize-and-srl-pacing.md`
- `wiki-education/examples/learnix-hci-caching-and-loading-session.md`
- `wiki-education/examples/learnix-usage-graph-and-fast-theme-session.md`
- `wiki-education/learning/claude-cli-tool-use-and-frama-c-zero-goals.md`
- `wiki-education/learning/customtkinter-after-teardown.md`
- `wiki-education/learning/customtkinter-fast-theme-rebuild.md`
- `wiki-education/learning/customtkinter-scaling-clipped-window.md`
- `wiki-education/learning/customtkinter-scaling-clips-fixed-widths.md`
- `wiki-education/learning/customtkinter-subclass-method-collision.md`
- `wiki-education/learning/docker-compose-build-context.md`
- `wiki-education/learning/docker-named-volume-stale-content.md`
- `wiki-education/learning/docker-ro-mount-chmod-fails.md`
- `wiki-education/learning/docker-volume-host-dir-created-as-root.md`
- `wiki-education/learning/docker-windows-crlf.md`
- `wiki-education/learning/frama-c-wp-sum-numof-lambda-unsupported.md`
- `wiki-education/learning/frama-c-wsl-install-gotchas.md`
- `wiki-education/learning/git-amend-remove-sensitive-push.md`
- `wiki-education/learning/gitea-act-runner-dood-networking.md`
- `wiki-education/learning/hoare-logic-bottom-up-proof-method.md`
- `wiki-education/learning/ict3112-lab3-tooling-gotchas.md`
- `wiki-education/learning/ict3113-fib-memoisation-off-by-one.md`
- `wiki-education/learning/learnix-srl-keyword-detection-pitfalls.md`
- `wiki-education/learning/mixin-type-checking-pylance.md`
- `wiki-education/learning/n-plus-one-remote-queries-token-usage.md`
- `wiki-education/learning/research-software-testing.md`
- `wiki-education/learning/ssh-stdout-known-hosts-warning.md`
- `wiki-education/learning/vite-react-spa-migration.md`
- `wiki-education/learning/windows-openssl-strawberry-broken.md`
- `wiki-education/resources/fake-indexeddb.md`
- `wiki-education/resources/frama-c.md`
- `wiki-education/resources/gitea-and-act-runner.md`
- `wiki-education/resources/hoare-logic-notation-cheatsheet.md`
- `wiki-education/resources/hoare-logic-workbench.md`
- `wiki-education/resources/microsoft-threat-modeling-tool.md`
- `wiki-education/resources/owasp-dependency-check.md`
- `wiki-education/resources/owasp-threat-dragon.md`
- `wiki-education/resources/pyarmor.md`
- `wiki-education/resources/securityrat.md`
- `wiki-education/resources/vite.md`
- `wiki-education/sources/ICT2216-lecture6-secure-implementation.md`
- `wiki-education/sources/acon-context-compression-agents.md`
- `wiki-education/sources/factory-ai-compression-evaluation-2025.md`
- `wiki-education/sources/fowler-practical-test-pyramid.md`
- `wiki-education/sources/ict3112-assignment1-leaderboard-brief.md`
- `wiki-education/sources/ict3112-frama-c-lab1-lab2-pointers-slides.md`
- `wiki-education/sources/ict3112-frama-c-lab3-loops.md`
- `wiki-education/sources/ict3112-hoare-arrays.md`
- `wiki-education/sources/ict3112-hoare-exercises.md`
- `wiki-education/sources/ict3112-hoare-logic-core.md`
- `wiki-education/sources/ict3112-loop-invariants.md`
- `wiki-education/sources/ict3112-svv-l1.md`
- `wiki-education/sources/ict3112-svv-l2.md`
- `wiki-education/sources/ict3112-svv-l3.md`
- `wiki-education/sources/ict3112-svv-l4.md`
- `wiki-education/sources/ict3112-svv-l5-0.md`
- `wiki-education/sources/ict3112-svv-l5-1.md`
- `wiki-education/sources/ict3112-svv-l5-2.md`
- `wiki-education/sources/ict3112-svv-l5-3.md`
- `wiki-education/sources/ict3112-svv-l6-0.md`
- `wiki-education/sources/ict3112-svv-l6-1.md`
- `wiki-education/sources/ict3112-svv-l6-2.md`
- `wiki-education/sources/ict3112-svv-lab4.md`
- `wiki-education/sources/ict3113-pod-l1.md`
- `wiki-education/sources/ict3113-pod-l2.md`
- `wiki-education/sources/ict3113-pod-l3.md`
- `wiki-education/sources/ict3113-pod-l4.md`
- `wiki-education/sources/ict3113-pod-l7.md`
- `wiki-education/sources/ict3113-pod-lab-wk11-load-stress.md`
- `wiki-education/sources/ict3113-pod-lab-wk12-slow-endpoint.md`
- `wiki-education/sources/inf2005-csf-access-control.md`
- `wiki-education/sources/inf2005-csf-crypto1.md`
- `wiki-education/sources/inf2005-csf-crypto2.md`
- `wiki-education/sources/inf2005-csf-ethical-hacking.md`
- `wiki-education/sources/inf2005-csf-social-engineering.md`
- `wiki-education/sources/inf2005-csf-steganography.md`
- `wiki-education/sources/istqb-ctfl-v4.md`
- `wiki-education/sources/kv-cache-compression-review-2025.md`
- `wiki-education/sources/opencv-docs.md`
- `wiki-education/synthesis/research-accenture-pte-ltd.md`
- `wiki-education/synthesis/research-ai-workflows.md`
- `wiki-education/synthesis/research-bitcoin-history.md`
- `wiki-education/synthesis/research-blockchain-microcredentials.md`
- `wiki-education/synthesis/research-blockchain-technology.md`
- `wiki-education/synthesis/research-browser-extensions.md`
- `wiki-education/synthesis/research-context-compression-llm.md`
- `wiki-education/synthesis/research-distributed-ledger-technology.md`
- `wiki-education/synthesis/research-hedera-network.md`
- `wiki-education/synthesis/research-prompt-injection.md`
- `wiki-education/synthesis/research-rag.md`
- `wiki-education/synthesis/research-social-engineering.md`
- `wiki-education/synthesis/research-sorting-algorithms.md`
- `wiki-finance/concepts/candlestick-charts-and-patterns.md`
- `wiki-finance/concepts/order-book-and-execution-costs.md`
- `wiki-finance/concepts/perpetual-dex-landscape.md`
- `wiki-finance/concepts/perpetual-futures.md`
- `wiki-finance/concepts/technical-indicators-and-risk-sizing.md`
- `wiki-finance/sources/trading-autoresearch-2026-11-19.md`
- `wiki-job-interview/areas/aptitude.md`
- `wiki-job-interview/areas/coding-problems.md`
- `wiki-job-interview/areas/company-research.md`
- `wiki-job-interview/areas/data-science.md`
- `wiki-job-interview/areas/database.md`
- `wiki-job-interview/areas/dsa.md`
- `wiki-job-interview/areas/programming.md`
- `wiki-job-interview/areas/security-testing.md`
- `wiki-job-interview/areas/web.md`
- `wiki-job-interview/concepts/Abstract Pattern Sequences.md`
- `wiki-job-interview/concepts/Array Rotation Reversal Algorithm.md`
- `wiki-job-interview/concepts/Balanced Binary Search Trees.md`
- `wiki-job-interview/concepts/Business Intelligence Tools.md`
- `wiki-job-interview/concepts/Classification Metrics and Loss.md`
- `wiki-job-interview/concepts/Digital Key and CCC Standard.md`
- `wiki-job-interview/concepts/Distributed Scheduling Makespan.md`
- `wiki-job-interview/concepts/Frontend HTML CSS and JavaScript.md`
- `wiki-job-interview/concepts/Graph Representations.md`
- `wiki-job-interview/concepts/Greedy Counting Problems.md`
- `wiki-job-interview/concepts/Hash Tables.md`
- `wiki-job-interview/concepts/Java and C++ Concurrency and Generics.md`
- `wiki-job-interview/concepts/Model Diagnostics and Regularisation.md`
- `wiki-job-interview/concepts/Number Sequences.md`
- `wiki-job-interview/concepts/Numerical Reasoning.md`
- `wiki-job-interview/concepts/PostgreSQL Set-Returning Functions.md`
- `wiki-job-interview/concepts/Prime Factorisation Bugs.md`
- `wiki-job-interview/concepts/Probability and Statistics.md`
- `wiki-job-interview/concepts/Python Debugging Lessons.md`
- `wiki-job-interview/concepts/Python Language Behaviours.md`
- `wiki-job-interview/concepts/Python Performance on Online Judges.md`
- `wiki-job-interview/concepts/REST API Fundamentals.md`
- `wiki-job-interview/concepts/SQL Permissions Joins and Window Functions.md`
- `wiki-job-interview/concepts/Security and Test Automation.md`
- `wiki-job-interview/concepts/Software-Defined Vehicle.md`
- `wiki-job-interview/concepts/Sorting Algorithms.md`
- `wiki-job-interview/concepts/Tabular ML Pipeline.md`
- `wiki-job-interview/concepts/Tree Hashing for Unique Subtrees.md`
- `wiki-job-interview/concepts/Verbal Reasoning Antonyms.md`
- `wiki-job-interview/concepts/Zone Control Units and Server-Zone Architecture.md`
- `wiki-job-interview/entities/AUMOVIO Germany.md`
- `wiki-job-interview/entities/AUMOVIO Singapore.md`
- `wiki-job-interview/entities/AUMOVIO-NTU Corporate Lab.md`
- `wiki-job-interview/entities/AUMOVIO.md`
- `wiki-job-interview/entities/Continental AG.md`
- `wiki-job-interview/entities/DBS Bank.md`
- `wiki-job-interview/entities/Elektrobit.md`
- `wiki-job-interview/entities/HackerEarth.md`
- `wiki-job-interview/entities/Qlik Sense.md`
- `wiki-job-interview/entities/Tableau.md`
- `wiki-job-interview/entities/XGBoost.md`
- `wiki-job-interview/learning/AUMOVIO Interview Preparation.md`
- `wiki-job-interview/learning/DBS Interview Preparation.md`
- `wiki-job-interview/learning/Job Interview Study Notes.md`
- `wiki-job-interview/sources/AUMOVIO Careers and Values Pages.md`
- `wiki-job-interview/sources/AUMOVIO FY2025 Results Press Release.md`
- `wiki-job-interview/sources/AUMOVIO Order Wins and News 2026.md`
- `wiki-job-interview/sources/AUMOVIO Q3 2026 Results.md`
- `wiki-job-interview/sources/AUMOVIO R&D Restructuring January 2026.md`
- `wiki-job-interview/sources/AUMOVIO Software and Cloud Products.md`
- `wiki-job-interview/sources/Continental Automotive Singapore R&D Expansions 2012-2018.md`
- `wiki-job-interview/sources/DBS AI and Technology Strategy.md`
- `wiki-job-interview/sources/DBS Financial Results 2025-2026.md`
- `wiki-job-interview/sources/DBS PRIDE Values.md`
- `wiki-job-interview/sources/DBS Technology Internship and Interview Reviews.md`
- `wiki-job-interview/sources/DBS Technology Resilience 2023 Outages.md`
- `wiki-job-interview/sources/EDB NTU AUMOVIO Corporate Lab Phase 2 Release.md`
- `wiki-job-interview/sources/Glassdoor Continental Singapore Interview Reviews.md`
- `wiki-job-interview/sources/Technical Assessment Practice Set 2026-12-07.md`
- `wiki-job-interview/synthesis/Assessment Traps and Patterns.md`
- `wiki-job-interview/synthesis/Research AUMOVIO Singapore and Germany.md`
- `wiki-job-interview/synthesis/Research DBS Bank Technology Internship.md`

</details>

<details><summary>No created date and no address (96)</summary>

- `wiki-claude/sources/anthropic-building-effective-agents.md`
- `wiki-claude/sources/anthropic-mcp-launch-2024.md`
- `wiki-claude/sources/claude-code-mods-announcement.md`
- `wiki-claude/sources/claude-code-mods-docs.md`
- `wiki-claude/sources/mcp-first-year-2025.md`
- `wiki-claude/sources/mcp-spec-2025-11-25.md`
- `wiki-education/areas/agile-project-management.md`
- `wiki-education/areas/computer-architecture.md`
- `wiki-education/areas/computer-science.md`
- `wiki-education/areas/database-systems.md`
- `wiki-education/areas/hci.md`
- `wiki-education/areas/machine-learning.md`
- `wiki-education/areas/mathematics.md`
- `wiki-education/areas/mobile-development.md`
- `wiki-education/areas/operating-systems.md`
- `wiki-education/areas/secure-software-development.md`
- `wiki-education/areas/software-engineering.md`
- `wiki-education/areas/web-development.md`
- `wiki-education/concepts/convolutional-neural-networks.md`
- `wiki-education/concepts/digital-image-processing.md`
- `wiki-education/concepts/ml-evaluation-metrics.md`
- `wiki-education/concepts/transfer-learning-and-domain-adaptation.md`
- `wiki-education/entities/nick-szabo.md`
- `wiki-education/entities/satoshi-nakamoto.md`
- `wiki-education/entities/vitalik-buterin.md`
- `wiki-education/examples/ict2216-lab3-threat-modeling-tool.md`
- `wiki-education/examples/stock-prediction-neural-network.md`
- `wiki-education/learning/agent-verification-loop-unguarded-paths.md`
- `wiki-education/learning/dotnet-locked-exe-msb3021.md`
- `wiki-education/learning/github-actions-version-deprecations.md`
- `wiki-education/learning/ict1012-operating-systems-study-notes.md`
- `wiki-education/learning/inf1005-web-systems-study-notes.md`
- `wiki-education/learning/inf1008-data-structures-algorithms-study-notes.md`
- `wiki-education/learning/inf2003-database-systems-study-notes.md`
- `wiki-education/learning/prompt-injection-in-lab-handout-pdf.md`
- `wiki-education/learning/psm1-cheatsheet-study-notes.md`
- `wiki-education/learning/scrum-master-exam-study-notes.md`
- `wiki-education/learning/scrum-open-assessment-study-notes.md`
- `wiki-education/learning/textbook-rsa-64-bit-modulus.md`
- `wiki-education/learning/webdav-proppatch-namespace-overflow.md`
- `wiki-education/sources/ICT1011-computer-organisation-architecture.md`
- `wiki-education/sources/ICT1012-operating-systems.md`
- `wiki-education/sources/ICT2112-software-design.md`
- `wiki-education/sources/ICT2113-software-modelling.md`
- `wiki-education/sources/ICT2216-secure-software-development.md`
- `wiki-education/sources/INF1003-mathematics-1.md`
- `wiki-education/sources/INF1004-mathematics-2.md`
- `wiki-education/sources/INF1005-web-systems-technologies.md`
- `wiki-education/sources/INF1008-data-structures-algorithms.md`
- `wiki-education/sources/INF1009-object-oriented-programming.md`
- `wiki-education/sources/INF2002-human-computer-interaction.md`
- `wiki-education/sources/INF2003-database-systems.md`
- `wiki-education/sources/INF2007-mobile-app-development.md`
- `wiki-education/sources/INF2008-machine-learning.md`
- `wiki-education/sources/atlantic-council-cbdc-tracker-2026.md`
- `wiki-education/sources/aws-agentic-ai-patterns-2025.md`
- `wiki-education/sources/chainalysis-crypto-crime-report-2025.md`
- `wiki-education/sources/cpython-listsort-timsort-powersort.md`
- `wiki-education/sources/hacken-smart-contract-vulnerabilities-2025.md`
- `wiki-education/sources/hedera-lecture-1-bitcoin-wallets.md`
- `wiki-education/sources/hedera-lecture-2-blockchain-hashing.md`
- `wiki-education/sources/hedera-lecture-3-ethereum-solidity.md`
- `wiki-education/sources/hedera-lecture-4-hapi-tokens.md`
- `wiki-education/sources/humanloop-rag-architectures-2025.md`
- `wiki-education/sources/ict3112-lecture-w4-sec2-intro-transcript.md`
- `wiki-education/sources/ict3113-pod-lec11-12-kubernetes-docker.md`
- `wiki-education/sources/inf2005-csf-digital-forensics.md`
- `wiki-education/sources/inf2005-csf-malware-introduction.md`
- `wiki-education/sources/inf2005-csf-network-security-attacks.md`
- `wiki-education/sources/inf2005-csf-network-security-defence.md`
- `wiki-education/sources/inf2005-csf-system-security.md`
- `wiki-education/sources/layer2-scaling-comparison-2025.md`
- `wiki-education/sources/ml-summer-school-lec1.md`
- `wiki-education/sources/ml-summer-school-lec2.md`
- `wiki-education/sources/ml-summer-school-lec2a.md`
- `wiki-education/sources/ml-summer-school-lec2b.md`
- `wiki-education/sources/ml-summer-school-lec3.md`
- `wiki-education/sources/ml-summer-school-lec4a.md`
- `wiki-education/sources/ml-summer-school-lec4b.md`
- `wiki-education/sources/ml-summer-school-lec5.md`
- `wiki-education/sources/ml-summer-school-lec6.md`
- `wiki-education/sources/pdqsort-peters-2021.md`
- `wiki-education/sources/pinecone-rag-guide.md`
- `wiki-education/sources/scrum-guide-2020.md`
- `wiki-education/sources/solidity-advanced-patterns-sources.md`
- `wiki-education/sources/solidity-docs-0.8.36.md`
- `wiki-education/sources/sorting-lower-bound-decision-tree.md`
- `wiki-education/sources/vqsort-vectorized-quicksort-2022.md`
- `wiki-education/synthesis/data-mapper-repository-room-retrofit.md`
- `wiki-education/synthesis/dip-hilt-dependency-injection.md`
- `wiki-education/synthesis/ict1011-ict1012-architecture-bridge.md`
- `wiki-education/synthesis/maths-to-ml-bridge.md`
- `wiki-education/synthesis/re-elicitation-cia-aaa-security-requirements.md`
- `wiki-education/synthesis/re-elicitation-hci-needfinding.md`
- `wiki-education/synthesis/rest-api-cross-stack.md`
- `wiki-education/synthesis/web-security-ssdlc-bridge.md`

</details>

## 11. Other Checks

- **Empty sections:** `wiki-education/examples/ict2216-lab2-securityrat.md` (Part 2 — OWASP SecurityRAT). The next heading sits at the same level, so this is a heading-level slip.
- **Long pages:** 58 pages exceed the 300-line guide. The longest is `wiki-education/concepts/hedera-network.md` at 926 lines.
- **Filenames:** unique apart from the standard index files. `[[hot]]` is ambiguous because each wiki has one; use `[[wiki-education/hot|...]]`.
- **Naming convention:** the skill asks for Title Case filenames, but this vault uses kebab-case throughout. Not counted as an error.
- **Semantic tiling:** skipped with exit code 10 (Ollama not reachable).

## 12. Limits

Style, unlinked mentions and stale claims were sampled, not read in full across all pages.
