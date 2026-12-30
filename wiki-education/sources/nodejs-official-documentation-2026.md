---
type: source
title: "Node.js Official Documentation and Releases (2026)"
domain: web-development
address: c-000252
status: established
created: 2026-12-27
updated: 2026-12-27
source_type: documentation
author: Node.js project
date_published: 2026
url: https://nodejs.org
confidence: high
tags: [source, nodejs, javascript, runtime]
related:
  - "[[nodejs-runtime-and-event-loop]]"
  - "[[research-nodejs-react-java-spring-boot]]"
---

# Node.js Official Documentation and Releases (2026)

## Summary

This page groups the official Node.js material used for [[nodejs-runtime-and-event-loop]]: the release schedule announcement, the releases page, the event loop guide, the guide on blocking and selected release notes. All were read as search extracts, not as full pages.

## Key Claims

| Claim | Confidence |
|---|---|
| Node.js moves to one major release a year from version 27 (April 2027), and every major version then becomes LTS | high |
| The new cycle is six months of Alpha, six of Current and 30 of LTS | high |
| Versions 22, 24 and 26 are the LTS lines listed on the releases page | high |
| Production applications should run only an Active or Maintenance LTS release | high |
| JavaScript callbacks run on one event loop thread, while a libuv worker pool handles file system calls and some cryptography | high |
| Since libuv 1.45 (Node.js 20), timers run only after the poll phase | high |
| The permission model became stable in 22.13 | high |
| TypeScript type stripping is stable in Node.js 26 | medium: secondary reports |

> [!contradiction] Release date of Node.js 26
> The schedule announcement planned 26.0.0 for April 2026. The release post is dated 5 May 2026, so the May date is used here.

## Links

- Schedule: https://nodejs.org/en/blog/announcements/evolving-the-nodejs-release-schedule
- Releases: https://nodejs.org/en/about/previous-releases
- Event loop: https://nodejs.org/en/learn/asynchronous-work/event-loop-timers-and-nexttick
- Blocking: https://nodejs.org/en/learn/asynchronous-work/dont-block-the-event-loop
- Version 26.0.0: https://nodejs.org/en/blog/release/v26.0.0
- Type stripping (secondary): https://byteiota.com/nodejs-26-lts-stable-typescript-temporal-api/
