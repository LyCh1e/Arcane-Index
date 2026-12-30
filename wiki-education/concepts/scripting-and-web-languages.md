---
type: concept
title: "Scripting and Web Languages"
domain: programming-fundamentals
complexity: medium
address: c-000211
status: established
created: 2026-12-17
updated: 2026-12-27
tags: [concept, programming-fundamentals, programming-languages, javascript, typescript, python, php, ruby, bash]
related:
  - "[[programming-language-classification]]"
  - "[[javascript-fundamentals]]"
  - "[[python-fundamentals]]"
  - "[[server-side-web-development]]"
sources:
  - "[[stack-overflow-developer-survey-2026]]"
  - "[[github-octoverse-2026]]"
  - "[[programming-language-reference-digest-2026]]"
  - "[[programming-languages-code-quality-studies]]"
---

# Scripting and Web Languages

These languages favour speed of writing over speed of execution. Most are dynamically typed and need no separate build step; TypeScript is the main exception.

> [!note] Evidence
> Statements with a source link were checked in this session. The other strengths and weaknesses are well-established language characteristics recorded from general knowledge, at medium confidence.

## Comparison

| Language | Strengths | Weaknesses | Main uses |
|---|---|---|---|
| **JavaScript** | The only language every browser runs natively; also runs on servers; vast npm ecosystem | Surprising type conversions; errors appear at run time; dependency sprawl | Web front ends, Node.js back ends |
| **TypeScript** | JavaScript with static types; better refactoring and editor support | Extra build step; types vanish at run time; `any` weakens the checks | Large web front ends and back ends |
| **Python** | Readable; quick to learn; leading libraries for data and machine learning | Slow for pure-Python computation; threads limited by the GIL in the standard build; awkward packaging | Machine learning, data analysis, automation, back ends, teaching |
| **PHP** | Easy hosting; mature web frameworks; runs WordPress | Inconsistent standard library; old insecure code is common | Websites and content management |
| **Ruby** | Expressive; Rails makes web apps quickly | Slow execution; shrinking share | Web start-ups, scripting |
| **Perl** | Powerful text processing; present on most Unix systems | Hard to read; declining use | Older scripts, text processing |
| **Lua** | Tiny, fast to embed and easy to learn | Small standard library; arrays start at 1 | Game scripting, plug-ins, Neovim configuration |
| **Bash** | Always available on Linux; joins other programs well | Fragile quoting and error handling; poor for large programs | Automation, deployment, CI steps |
| **PowerShell** | Passes objects rather than text; deep Windows and cloud integration | Verbose; less common on Linux | Windows and Azure administration |
| **GDScript** | Simple; tightly integrated with the Godot engine | Little use outside Godot | Godot games |

HTML and CSS are markup and style languages, not general-purpose programming languages. Surveys count them, while TIOBE excludes them. See [[html-and-css]].

## Key Points

- **The front end is JavaScript's territory.** Other languages reach the browser by compiling to JavaScript or WebAssembly.
- **TypeScript leads on GitHub** by monthly contributors, ahead of Python and JavaScript (Source: [[github-octoverse-2026]]).
- **TypeScript 7.0 made compiling about ten times faster**, not the running program (Source: [[programming-language-reference-digest-2026]]).
- **Types help quality more clearly than they reduce bugs** (Source: [[programming-languages-code-quality-studies]]).
- **Python hides its slowness well.** NumPy and similar libraries do the heavy work in C, C++ or Fortran. The experimental JIT in Python 3.15 adds only about 7% to 8% on x86-64 Linux (Source: [[programming-language-reference-digest-2026]]).

## Where to Go in This Vault

- Python: [[python-fundamentals]], [[python-functions-and-modules]], [[python-profiling]]
- JavaScript: [[javascript-fundamentals]], [[web-fundamentals]]
- Back ends: [[server-side-web-development]], [[nodejs-runtime-and-event-loop]], [[nodejs-backend-frameworks]]
- React: [[react-fundamentals]], [[react-frontend-libraries]]
