---
name: number-flow
description: Adds animated number transitions with NumberFlow in React, Vue, Svelte or plain JavaScript. Use for counters, prices, statistics, countdowns and other changing numbers, or to debug number-flow.
---

# NumberFlow

NumberFlow formats a number with `Intl.NumberFormat` and animates its digits whenever the value changes.

This skill was written for the Arcane-Index vault from the `barvian/number-flow` repository (commit c5906cf, version 0.6.2). It is not published by the library's author.

## Choose the package

| Framework | Package | Custom element |
|---|---|---|
| React 18 or 19 | `@number-flow/react` | `number-flow-react` |
| Vue | `@number-flow/vue` | `number-flow-vue` |
| Svelte | `@number-flow/svelte` | `number-flow-svelte` |
| Plain JavaScript or TypeScript | `number-flow` | `number-flow` |

Check `package.json` for the installed version first. The library is below 1.0, so minor versions can break: 0.6.0 replaced `--number-flow-char-height` with `line-height`.

## Decide whether to animate

Animate a number when the change itself matters, such as a price after a plan switch. Use plain text with `font-variant-numeric: tabular-nums` for values that people must read while they change rapidly, or that change on every keystroke.

## React

```tsx
import NumberFlow, { NumberFlowGroup, continuous } from "@number-flow/react";

// Currency: pass a number and let Intl format it
<NumberFlow
  value={price}
  locales="en-SG"
  format={{ style: "currency", currency: "SGD", trailingZeroDisplay: "stripIfInteger" }}
  suffix="/mo"
/>

// Percentage: pass 0.124 for 12.4%
<NumberFlow value={change} format={{ style: "percent", maximumFractionDigits: 1 }} />

// Numbers that shift each other: keep their transitions in step
<NumberFlowGroup>
  <NumberFlow value={price} />
  <NumberFlow value={change} />
</NumberFlowGroup>

// Countdown seconds: 59 rolls to 00, always downwards
<NumberFlow value={seconds} trend={-1} format={{ minimumIntegerDigits: 2 }} digits={{ 1: { max: 5 } }} />

// Pass through the numbers in between
<NumberFlow value={total} plugins={[continuous]} />
```

## Plain JavaScript

```html
<number-flow></number-flow>
<script type="module">
  import "number-flow";
  const flow = document.querySelector("number-flow");
  flow.format = { notation: "compact" };
  flow.update(1200); // first call sets the value; later calls animate
</script>
```

Here the affixes are named `numberPrefix` and `numberSuffix`.

## Main props

| Prop | Purpose | Default |
|---|---|---|
| `format`, `locales` | Options for `Intl.NumberFormat` | browser locale |
| `prefix`, `suffix` | Text around the number | none |
| `trend` | `1` always up, `-1` always down, `0` each digit its own way; or a function | sign of the change |
| `transformTiming`, `spinTiming`, `opacityTiming` | `{ duration, easing }` for layout, digits and fades | built in |
| `animated` | `false` turns animation off | `true` |
| `respectMotionPreference` | Honours the reduced-motion setting; leave it on | `true` |
| `isolate` | Separates the transition from other layout changes in the same update | `false` |
| `willChange` | For numbers that change constantly; costs memory | `false` |

## Styling

- Set `font-variant-numeric: tabular-nums` to stop digits shifting.
- `line-height` controls the space between spinning digits.
- `--number-flow-mask-height` and `--number-flow-mask-width` control the faded edges.
- Style pieces through parts: `number-flow-react::part(suffix) { font-size: 0.75em; }`.

## Common problems

- **No animation:** the value never changes after mounting, the user prefers reduced motion, or the component remounts because its `key` changes.
- **Wrong text:** a formatted string was passed. Pass the raw number and use `format`.
- **`continuous` has no effect:** `trend` is `0`.
- **`digits` does not update:** it is not reactive.
- **Unsupported:** scientific and engineering notation, non-Latin digits and right-to-left locales.
- **Backgrounds and borders jump:** NumberFlow does not animate its own box. Use Motion layout animations on a wrapper.
- **Blocked by a Content Security Policy:** pass `nonce`.
