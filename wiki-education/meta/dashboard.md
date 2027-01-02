---
type: meta
status: established
title: "Dashboard"
updated: 2027-01-02
tags: [meta, dashboard]
---

# Wiki Dashboard

## Recent Activity

```dataview
TABLE type, status, updated FROM ("wiki-education" or "wiki-finance" or "wiki-claude" or "wiki-job-interview") SORT updated DESC LIMIT 15
```

## Seed Pages (Need Development)

```dataview
LIST FROM ("wiki-education" or "wiki-finance" or "wiki-claude" or "wiki-job-interview") WHERE status = "seed" SORT updated ASC
```

## Entities Missing Sources

```dataview
LIST FROM ("wiki-education/entities" or "wiki-finance/entities" or "wiki-claude/entities" or "wiki-job-interview/entities") WHERE !sources OR length(sources) = 0
```

## Research Syntheses

```dataview
TABLE status, updated FROM ("wiki-education/synthesis" or "wiki-finance/synthesis" or "wiki-claude/synthesis" or "wiki-job-interview/synthesis") WHERE contains(file.name, "research-") SORT updated DESC
```

## Pages Missing Address (DragonScale)

```dataview
LIST FROM ("wiki-education" or "wiki-finance" or "wiki-claude" or "wiki-job-interview") WHERE !address AND type != "meta" AND type != "index" SORT created DESC LIMIT 20
```

## Active Learning Notes

```dataview
TABLE module, skill, status FROM ("wiki-education/learning" or "wiki-finance/learning" or "wiki-claude/learning" or "wiki-job-interview/learning") WHERE status = "active" SORT updated DESC
```

## Concepts by Domain

```dataview
TABLE domain, complexity FROM ("wiki-education/concepts" or "wiki-finance/concepts" or "wiki-claude/concepts" or "wiki-job-interview/concepts") SORT domain ASC
```
