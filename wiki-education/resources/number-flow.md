---
type: resource
status: established
address: c-000190
title: "NumberFlow"
domain: web-development
tags: [resource, tool, number-flow, animation, frontend]
created: 2026-12-16
updated: 2026-12-16
source: "[[number-flow-repository]]"
---

# NumberFlow

**Type:** Animated number component  
**Domain:** web-development, frontend  
**URL:** https://number-flow.barvian.me

## Use

```bash
npm install @number-flow/react
```

```tsx
import NumberFlow from "@number-flow/react";

<NumberFlow
  value={price}
  locales="en-SG"
  format={{ style: "currency", currency: "SGD" }}
/>
```

Other packages: `@number-flow/vue`, `@number-flow/svelte`, and `number-flow` for plain JavaScript.

## Key Facts

| Need | Option |
|---|---|
| Digits always roll down | `trend={-1}` |
| Countdown from 59 to 00 | `digits={{ 1: { max: 5 } }}` |
| Roll through the numbers in between | `plugins={[continuous]}` |
| Keep neighbouring numbers in step | Wrap them in `NumberFlowGroup` |
| Stop digits shifting | `font-variant-numeric: tabular-nums` |
| Turn animation off | `animated={false}` |

## Cautions

- Pass the raw number, not a formatted string.
- `digits` is not reactive, and `continuous` has no effect when `trend` is `0`.
- Scientific notation, non-Latin digits and right-to-left locales are unsupported.
- The version is below 1.0, so check the changelog before upgrading.

## Related

[[ui-animation-principles]] · [[magic-ui]] · [[ui-library-claude-skills]]
