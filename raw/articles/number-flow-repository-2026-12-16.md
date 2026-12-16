---
source_url: https://github.com/barvian/number-flow
fetched: 2026-12-16
commit: c5906cf35c86583e756a6b91e043291c10b416e0
license: MIT
---

<!-- ===== README.md ===== -->

https://github.com/user-attachments/assets/fb49ac50-039e-41e6-a19b-64e74ebb5930

# NumberFlow

An animated number component for React, Vue, Svelte, and TS/JS.

[![NPM Version](https://img.shields.io/npm/v/number-flow.svg)](https://npmjs.com/package/number-flow)
[![Follow @mbarvian](https://img.shields.io/twitter/follow/mbarvian.svg?style=social&label=Follow)](https://x.com/mbarvian)

## Documentation

For full documentation, visit [number-flow.barvian.me](https://number-flow.barvian.me).

## You may also like

* [Torph](https://github.com/lochie/torph) - An animated text component by [Lochie Axon](https://x.com/lochieaxon).

<!-- ===== site/src/pages/[...framework]/index.mdx ===== -->

---
layout: './_Home.astro'
---
import Pre from '@/components/Pre.astro';
import NumberFlow from '@number-flow/react'
import TimingsDemo from './_demos/Timings'
import IsolateDemo from './_demos/Isolate'
import ContinuousDemo from './_demos/Continuous'
import Comp from '@/components/Comp.mdx'
import GroupComp from '@/components/GroupComp.mdx'
import SuffixDemo from './_demos/Suffix'
import TrendDemo from './_demos/Trend'
import StylingDemo from './_demos/Styling'
import Digits from './_Digits.astro'
import Match from '@/components/Match.astro'
import Meta from '@/components/Meta.astro'
import AnimationsOnTheWeb from '@/components/AnimationsOnTheWeb.astro'
import Type from '@/components/Type.astro'
import Heading from '@/components/Heading.astro'
import Union from '@/components/Union.astro'
import Link from '@/components/Link.astro'
import Note from '@/components/Note.astro'
import Group from './examples/_Group/index.astro'
import CSP from './_CSP.astro'

export { getStaticPaths } from '@/lib/framework'
export const components = {a: Link, pre: Pre}

{/* We need an empty match for a complicated reason related to async and collecting the TOC headers in order */}
<Match>
<Heading class="sr-only" value="Basic usage" />
</Match>

<div className='xl:pre-first-line:hidden first:*:mt-0'>
<Match react>
```jsx
// Basic usage
import NumberFlow from '@number-flow/react'

function Example() {
	return <NumberFlow value={123} />
}
```
</Match>
<Match vue>
```vue
<!-- Basic usage -->
<script setup>
import NumberFlow from '@number-flow/vue'
</script>
<template>
	<NumberFlow :value="123" />
</template>
```
</Match>
<Match svelte>
```svelte
<!-- Basic usage -->
<script>
import NumberFlow from '@number-flow/svelte'
</script>

<NumberFlow value={123} />
```
</Match>
<Match vanilla>
```html
<!-- Basic usage -->
<number-flow></number-flow>

<script type="module">
	import 'number-flow'
	// or, if not using a bundler:
	// import 'https://esm.sh/number-flow'

	const flow = document.querySelector('number-flow')
	// Sets the initial value:
	flow.update(123)
</script>
```
</Match>
</div>

<Match>
<Fragment slot="vanilla">
Subsequent calls to `.update()` will trigger animations.
</Fragment>
<Comp/> will automatically transition when the `value` prop changes.
</Match>

<AnimationsOnTheWeb />

<Match>
<Heading slot="vanilla" value="Properties" />
<Heading value="Props" />
</Match>

<h3 id="format">
	<code>format<Type>: <Link href="https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Global_Objects/Intl/NumberFormat/NumberFormat#options">Intl.NumberFormatOptions</Link></Type></code>
</h3>

Formatting options for the number.

<Match react>
```jsx
<NumberFlow format={{ notation: 'compact' }} value={value} />
```
</Match>
<Match vue>
```vue
<NumberFlow :format="{ notation: 'compact' }" :value />
```
</Match>
<Match svelte>
```svelte
<NumberFlow format={{ notation: 'compact' }} {value} />
```
</Match>
<Match vanilla>
```js
flow.format = { notation: 'compact' }
```
</Match>

<h3 id="locales">
<code>locales<Type>: <Link href="https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Global_Objects/Intl/NumberFormat/NumberFormat#locales">Intl.LocalesArgument</Link></Type></code>
</h3>

The locale(s) for the number.

<h3>
	<code><Match default="p" vanilla="numberP"/>refix<Type>: string</Type>, <Match default="s" vanilla="numberS"/>uffix<Type>: string</Type></code>
</h3>

A custom prefix or suffix for the number.

<SuffixDemo client:visible defaultValue='code'>
<Match react>
```jsx
<NumberFlow
	value={value}
	format={{ style: 'currency', currency: 'USD', trailingZeroDisplay: 'stripIfInteger' }}
	suffix="/mo"
/>
```
</Match>
<Match vue>
```vue
<NumberFlow
	:value
	:format="{ style: 'currency', currency: 'USD', trailingZeroDisplay: 'stripIfInteger' }"
	suffix="/mo"
/>
```
</Match>
<Match svelte>
```svelte
<NumberFlow
	{value}
	format={{ style: 'currency', currency: 'USD', trailingZeroDisplay: 'stripIfInteger' }}
	suffix="/mo"
/>
```
</Match>
<Match vanilla>
```js
flow.format = { style: 'currency', currency: 'USD', trailingZeroDisplay: 'stripIfInteger' }
flow.numberSuffix = "/mo"
```
</Match>
</SuffixDemo>

### Timings

There are three <Match vanilla="properties" default="props" /> to customize the animation timings. Each accept an [`EffectTiming`](https://developer.mozilla.org/en-US/docs/Web/API/AnimationEffect/getTiming#return_value) object:

<TimingsDemo client:visible defaultValue='code'>
<Match react>
```jsx
<NumberFlow
	// Used for layout-related transforms:
	transformTiming={{ duration: 750, easing: 'linear(...)' }}
	// Used for the digit spin animations.
	// Will fall back to `transformTiming` if unset:
	spinTiming={{ duration: 750, easing: 'linear(...)' }}
	// Used for fading in/out characters:
	opacityTiming={{ duration: 350, easing: 'ease-out' }}
/>
```
</Match>
<Match vue>
```vue
<NumberFlow
	:transformTiming="{
		// Used for layout-related transforms:
		duration: 750, easing: 'linear(...)'
	}"
	:spinTiming="{
		// Used for the digit spin animations.
		// Will fall back to `transformTiming` if unset:
		duration: 750, easing: 'linear(...)'
	}"
	:opacityTiming="{
		// Used for fading in/out characters:
		duration: 350, easing: 'ease-out'
	}"
/>
```
</Match>
<Match svelte>
```svelte
<NumberFlow
	transformTiming={{
		// Used for layout-related transforms:
		duration: 750, easing: 'linear(...)'
	}}
	spinTiming={{
		// Used for the digit spin animations.
		// Will fall back to `transformTiming` if unset:
		duration: 750, easing: 'linear(...)'
	}}
	opacityTiming={{
		// Used for fading in/out characters:
		duration: 350, easing: 'ease-out'
	}}
/>
```
</Match>
<Match vanilla>
```js
// Used for layout-related transforms:
flow.transformTiming = {
	duration: 700, easing: 'linear(...)'
}
// Used for the digit spin animations.
// Will fall back to `transformTiming` if unset:
flow.spinTiming = {
	duration: 700, easing: 'linear(...)'
}
// Used for fading in/out characters:
flow.opacityTiming = {
	duration: 350, easing: 'ease-out'
}
```
</Match>
</TimingsDemo>

For spring-based easings, I'd recommend [Kevin Grajeda's generator](https://www.kvin.me/css-springs)
or [easing.dev](https://www.easing.dev/).

<h3>
	<code>trend<Type>: <Union types={["number", "(oldValue: number, value: number) => number"]} /></Type></code>
	<Meta>Default: `(oldValue, value) => Math.sign(value - oldValue)`</Meta>
</h3>

Controls the direction of the digits. If `trend` is or returns

- `+1:` the digits always go up.
- `0:` each digit goes up if it increases and down if it decreases. This can be useful if you
want to animate number changes without conveying an overall trend ([example](https://x.com/pontusab/status/1825941664189526067)).
- `-1:` The digits always go down.

<TrendDemo client:visible />

<Match react>
<h3>
	<code>isolate<Type>: boolean</Type></code>
	<Meta>Default: `false`</Meta>
</h3>

If `isolate` is set, <Comp/>'s transitions are isolated from any other layout changes
that may occur in the same update. Has no effect when inside a [`<NumberFlowGroup>`](#grouping).

<IsolateDemo client:visible />
</Match>

<h3>
	<code>animated<Type>: boolean</Type></code>
	<Meta>Default: `true`</Meta>
</h3>

Can be set to `false` to disable all animations and finish any current ones.
<Match><Fragment slot="vanilla"/>See the [input example](/examples/#input) for a usage scenario.</Match>

<h3>
	<code>digits<Type>: Record{'<number, { max?: number }>'}</Type></code>
</h3>

Configure digits based on their position in the number (i.e. for 342.5, the positions are: <Digits />). This can be helpful for time-related displays,
to ensure e.g. 59 -> 00. See the [countdown example](/examples/#countdown) for a demo.

<Note>
`digits` is not reactive to save on bundle size.
If you need it to be reactive, please submit a [feature request](https://github.com/barvian/number-flow/discussions/new?category=ideas).
</Note>

<h3 id="respect-motion-preference">
	<code>respectMotionPreference<Type>: boolean</Type></code>
	<Meta>Default: `true`</Meta>
</h3>

Can be set to `false` to animate regardless of the user's reduced motion preference.

<h3>
	<code>plugins<Type>: Plugin[]</Type></code>
</h3>

Plugins to apply to the component. Currently there's only one plugin, `continuous`, which
makes the number transitions appear to pass through in-between numbers:

<ContinuousDemo client:visible>
<Match react>
```jsx
import NumberFlow, { continuous } from '@number-flow/react'

<NumberFlow
	plugins={[continuous]}
	value={value}
/>
```
</Match>
<Match vue>
```vue
<script setup>
import NumberFlow, { continuous } from '@number-flow/vue'
</script>
<template>
	<NumberFlow
		:plugins="[continuous]"
		:value="123"
	/>
</template>
```
</Match>
<Match svelte>
```svelte
<script>
import NumberFlow, { continuous } from '@number-flow/svelte'
</script>

<NumberFlow
	plugins={[continuous]}
	value={123}
/>
```
</Match>
<Match vanilla>
```js
import { continuous } from 'number-flow'

flow.plugins = [continuous]
```
</Match>
</ContinuousDemo>

This plugin has no effect if `trend` is `0`.

<Match>
<Fragment slot="vanilla">
---
<Heading value="Attributes"/>
<h3><code>data-will-change</code></h3>
</Fragment>
<h3>
	<code>willChange<Type>: boolean</Type></code>
	<Meta>Default: `false`</Meta>
</h3>
</Match>

If set, NumberFlow applies [`will-change` properties](https://developer.mozilla.org/en-US/docs/Web/CSS/will-change) to relevant elements.
This can be useful if:
* Your number is guaranteed to change frequently
* You experience unwanted repositioning when a transition completes

Note that "excessive use of `will-change` will result in excessive memory use" (source: [MDN](https://developer.mozilla.org/en-US/docs/Web/CSS/will-change)).

<Match vanilla>
```html
<number-flow data-will-change></number-flow>
```
</Match>

<h3>
	<code>nonce<Type>: string</Type></code>
</h3>

Passes a [CSP nonce](https://developer.mozilla.org/en-US/docs/Web/HTML/Reference/Global_attributes/nonce) through to NumberFlow's inline `<style>` elements<Match><Fragment slot='vanilla' /> during SSR and hydration</Match>.

<Match react>
```jsx
<NumberFlow value={123} nonce={myNonce} />
```
</Match>
<Match vue>
```vue
<NumberFlow :value="123" :nonce="myNonce" />
```
</Match>
<Match svelte>
```svelte
<NumberFlow value={123} nonce={myNonce} />
```
</Match>
<Match vanilla>
```html
<number-flow nonce="..." />
```
</Match>

<details>
<summary>Hash-based CSP instructions</summary>
NumberFlow exports its styles as strings so you can hash them
for your `Content-Security-Policy`. Here's an example:

<CSP />
</details>

<Match vue>
---
<Heading value="Emits"/>
</Match>
<Match svelte vanilla>
---
<Heading value="Events"/>
</Match>

<h3><code><Match react="onAnimationsStart" vue="animationsstart" default="animationsstart" /><Type>: (e: CustomEvent) => void</Type></code></h3>

Triggered when update animations start. <Match vue react vanilla>Not to be confused with the built-in
<Match react>`onAnimationStart`</Match><Match vue vanilla>[`animationstart` event](https://developer.mozilla.org/en-US/docs/Web/API/Element/animationstart_event)</Match>, which
would trigger for animations on the <Comp/> element itself.</Match>

<h3><code><Match react="onAnimationsFinish" vue="animationsfinish" default="animationsfinish" /><Type>: (e: CustomEvent) => void</Type></code></h3>

Triggered when update animations finish.

---

<Match>
<Heading value="Styling" />
</Match>

NumberFlow <Match svelte vue react>uses a [custom element](https://developer.mozilla.org/en-US/docs/Web/API/Web_components/Using_custom_elements) under the hood, and</Match> exposes [parts](https://developer.mozilla.org/en-US/docs/Web/CSS/::part)
for styling purposes:

<StylingDemo client:visible>
<Match react>
```css
number-flow-react::part(suffix) {
	margin-left: .0625em;
	font-weight: normal;
	font-size: 0.75em;
	color: var(--muted);
}
```
</Match>
<Match vue>
```css
number-flow-vue::part(suffix) {
	margin-left: .0625em;
	font-weight: normal;
	font-size: 0.75em;
	color: var(--muted);
}
```
</Match>
<Match svelte>
```css
number-flow-svelte::part(suffix) {
	margin-left: .0625em;
	font-weight: normal;
	font-size: 0.75em;
	color: var(--muted);
}
```
</Match>
<Match vanilla>
```css
number-flow::part(suffix) {
	margin-left: .0625em;
	font-weight: normal;
	font-size: 0.75em;
	color: var(--muted);
}
```
</Match>
</StylingDemo>

You can use your browser's inspector to see which [`part` attributes](https://developer.mozilla.org/en-US/docs/Web/HTML/Global_attributes/part)
are available to style. Note that changing the `font-size` of digits is difficult
due to the CSS techniques NumberFlow uses.

<Note class="mb-[2.7em]">
`::part` styles may cause a flash of unstyled content in [old browsers](https://caniuse.com/declarative-shadow-dom).
<details>
<summary>See workaround</summary>
You can use feature detection
to apply `::part` styles only to browsers that support [Declarative Shadow DOM](https://web.dev/articles/declarative-shadow-dom) (DSD). Add the following snippet to your `<head>`:

```html
<script>
	if (
		HTMLTemplateElement.prototype.hasOwnProperty('shadowRootMode') ||
		HTMLTemplateElement.prototype.hasOwnProperty('shadowRoot') // old Chrome/Edge
	)
		document.documentElement.setAttribute('data-supports-dsd', '')
</script>
```

Then ensure your `::part` styles use it:

<Match react>
```css
:root[data-supports-dsd] number-flow-react::part(suffix) {
	font-size: 0.75rem;
}
```
</Match>
<Match vue>
```css
:root[data-supports-dsd] number-flow-vue::part(suffix) {
	font-size: 0.75rem;
}
```
</Match>
<Match svelte>
```css
:root[data-supports-dsd] number-flow-svelte::part(suffix) {
	font-size: 0.75rem;
}
```
</Match>
If you're using Tailwind, you can do this with a custom variant:
```js
// tailwind.config.js
import plugin from 'tailwindcss/plugin'

export default {
	// ...
	plugins: [
		plugin(({ matchVariant }) => {
			matchVariant('part', (p) => `:root[data-supports-dsd] &::part(${p})`)
		})
	]
}
```

<Match react>
```tsx
<NumberFlow className="part-[suffix]:text-xs" />
```
</Match>
<Match vue>
```vue
<NumberFlow class="part-[suffix]:text-xs" />
```
</Match>
<Match svelte>
```svelte
<NumberFlow class="part-[suffix]:text-xs" />
```
</Match>
</details>
</Note>

There's also some CSS properties you can use to style the component:

<h3>
	<code>{'--'}number-flow-mask-[height|width]<Type>: {'<length>'}</Type></code>
	<Meta>Default: `.25em` | `.5em`</Meta>
</h3>

These adjust the height and width of the gradient fade-out masks at the edges of the number.
`--number-flow-mask-height` also gets used as the top and bottom padding for the number.

<h3>
	<code>line-height</code>
	<Meta>Default: `1`</Meta>
</h3>

Can be used to adjust the spacing between digits during spin animations.
The examples on this site all use `0.85`.

### <code>font-variant-numeric<span className="text-muted">:</span> tabular-nums</code>

Ensures all numbers are the same width, which can prevent digits from shifting during transitions.
See [MDN](https://developer.mozilla.org/en-US/docs/Web/CSS/font-variant-numeric#numeric-spacing-values) for more information.

{/* <TabularNumsDemo client:visible /> */}

---

<Heading value="Grouping"/>

If a <Comp/> affects another <Comp/>'s position, you can wrap them in a <GroupComp/> to properly sync their transitions<Match vanilla>. Make sure to `import 'number-flow/group'`</Match>:

<Group />

<Match svelte vue react>
<GroupComp/> doesn't render an element or accept any props.
</Match>
<Match vanilla>
<GroupComp/> syncs all descendant <Comp/>s, not just children.
</Match>

---

<Match>
<Heading slot="react" value="Hooks" />
<Heading slot="vue" value="Composables" />
<Heading slot="svelte" value="Stores" />
<Heading slot="vanilla" value="Utilities" />
</Match>

<Match vanilla>
<h3><code>renderInnerHTML<Type>: (value: Value, opts?: RenderOptions) => string</Type></code></h3>
Renders the inner HTML of a <Comp/> for SSR (server-side rendering). Here's a usage example with [Astro](https://astro.build):
```astro
---
import { renderInnerHTML } from 'number-flow'
---
<number-flow
	nonce="..."
	set:html={renderInnerHTML(123, {
		// Make sure to pass in the `locales`, `format`,
		// `numberPrefix`, and `numberSuffix`
		// properties you're using:
		locales: 'en-US',
		format: { notation: 'compact' },
		nonce: '...'
	})}
/>

<script>
	import 'number-flow'

	const flow = document.querySelector('number-flow')
	flow.locales = 'en-US'
	flow.format = { notation: 'compact' }
	
	// The first .update() call hydrates the component.
	// Make sure to pass the same value as you did in `renderInnerHTML()`:
	flow.update(123)
</script>
```

If you use `number-flow/lite`, `renderInnerHTML` also supports
`renderInnerHTML(data, { nonce })`.
</Match>

<Match as="h3">
<code slot="react">useCanAnimate(opts<Type>?: {'{'} respectMotionPreference?: boolean {'}'}</Type>)<Type>: boolean</Type></code>
<code slot="vue">useCanAnimate(opts<Type>?: {'{'} respectMotionPreference?: {'MaybeRefOrGetter<boolean> }'}</Type>)<Type>: {'ComputedRef<boolean>'}</Type></code>
<code slot="svelte">getCanAnimate(opts<Type>?: {'{'} respectMotionPreference?: boolean {'}'}</Type>)<Type>: {'Readable<boolean>'}</Type></code>
<code slot="vanilla">canAnimate<Type>: boolean</Type></code>
</Match>

<Match react>
Returns `true` if NumberFlow can animate, i.e. the browser supports the [required features](https://caniuse.com/mdn-css_types_mod)
and (optionally) the user is [okay with motion](https://developer.mozilla.org/en-US/docs/Web/CSS/@media/prefers-reduced-motion).
See the [Motion for React example](/examples#motion-for-react) for a usage scenario.
</Match>
<Match vue>
Returns a computed ref whose value is `true`  if NumberFlow can animate, i.e. the browser supports the [required features](https://caniuse.com/mdn-css_types_mod)
and (optionally) the user is [okay with motion](https://developer.mozilla.org/en-US/docs/Web/CSS/@media/prefers-reduced-motion).
</Match>
<Match svelte>
Returns a readable store whose value is `true` if NumberFlow can animate, i.e. the browser supports the [required features](https://caniuse.com/mdn-css_types_mod)
and (optionally) the user is [okay with motion](https://developer.mozilla.org/en-US/docs/Web/CSS/@media/prefers-reduced-motion).
</Match>
<Match vanilla>
`true` if NumberFlow can animate, i.e. the browser supports the supports the [required features](https://caniuse.com/mdn-css_types_mod).
```js
import { canAnimate } from 'number-flow'
```

<h3><code>prefersReducedMotion<Type>: <Link href="https://developer.mozilla.org/en-US/docs/Web/API/MediaQueryList">MediaQueryList</Link></Type></code></h3>
Whether the user prefers reduced motion.
```js
import { prefersReducedMotion } from 'number-flow'

if (prefersReducedMotion.matches) {
	// User prefers reduced motion
}
```
</Match>

---

<Match>
<Heading value="Limitations" />
</Match>

* [Scientific](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Global_Objects/Intl/NumberFormat/NumberFormat#scientific) and [engineering](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Global_Objects/Intl/NumberFormat/NumberFormat#engineering) notations aren't supported.
* [Non-Latin digits](https://github.com/barvian/number-flow/issues/8) and [RTL locales](https://github.com/barvian/number-flow/issues/93) aren't currently supported.
* Backgrounds and borders on <Comp/> won't scale smoothly during transitions.
<Match react>I'd recommend using [Motion for React](https://motion.dev/docs/react-quick-start) for these, as it's more composable than any built-in solution could be. See the Motion for React layout animations [example](/examples#motion-for-react).</Match>

<!-- ===== packages/react/CHANGELOG.md ===== -->

# @number-flow/react

## 0.6.2

### Patch Changes

- Updated dependencies [[`116b054`](https://github.com/barvian/number-flow/commit/116b054a681e53442262d0210f7f4cb2231d72d8)]:
  - number-flow@0.6.2

## 0.6.1

### Patch Changes

- Guard DOM globals in browser (see [#188](https://github.com/barvian/number-flow/issues/188)) ([`a73a383`](https://github.com/barvian/number-flow/commit/a73a38374191c73884a019fe9e6447920c81ab36))

- Updated dependencies [[`a73a383`](https://github.com/barvian/number-flow/commit/a73a38374191c73884a019fe9e6447920c81ab36)]:
  - number-flow@0.6.1

## 0.6.0

### Minor Changes

- Remove `--number-flow-char-height` CSS property in favor of `line-height` ([`e8a8904`](https://github.com/barvian/number-flow/commit/e8a890432ef7f78661fce88ce53ac8e277ba3aa6))

### Patch Changes

- Updated dependencies [[`e8a8904`](https://github.com/barvian/number-flow/commit/e8a890432ef7f78661fce88ce53ac8e277ba3aa6)]:
  - number-flow@0.6.0

## 0.5.14

### Patch Changes

- Updated dependencies [[`5cc3c9b`](https://github.com/barvian/number-flow/commit/5cc3c9b7f7c223719047b964b47dd9d3a42fa371)]:
  - number-flow@0.5.12

## 0.5.13

### Patch Changes

- Add CSP strategies (see [#170](https://github.com/barvian/number-flow/issues/170)) ([`a7b3b0b`](https://github.com/barvian/number-flow/commit/a7b3b0b581fc05b914ea9e1ab1441da75b30bb67))

- Updated dependencies [[`a7b3b0b`](https://github.com/barvian/number-flow/commit/a7b3b0b581fc05b914ea9e1ab1441da75b30bb67)]:
  - number-flow@0.5.11

## 0.5.12

### Patch Changes

- Updated dependencies [[`4a6c26e`](https://github.com/barvian/number-flow/commit/4a6c26efe13d6ffc1b84ea75accf511f63669eb9)]:
  - number-flow@0.5.10

## 0.5.11

### Patch Changes

- Updated dependencies [[`bdf8ce9`](https://github.com/barvian/number-flow/commit/bdf8ce92df67d6147d7f56998c625fc29e1b7571)]:
  - number-flow@0.5.9

## 0.5.10

### Patch Changes

- Fix "custom element already defined" bugs ([`a0d2a09`](https://github.com/barvian/number-flow/commit/a0d2a0901c06c647152654068163202e988d1f5d))

- Updated dependencies [[`a0d2a09`](https://github.com/barvian/number-flow/commit/a0d2a0901c06c647152654068163202e988d1f5d)]:
  - number-flow@0.5.8

## 0.5.9

### Patch Changes

- Updated dependencies [[`ee6a0a2`](https://github.com/barvian/number-flow/commit/ee6a0a2f2f09ba187b8df24cdfe0992ee7883192)]:
  - number-flow@0.5.7

## 0.5.8

### Patch Changes

- Updated dependencies [[`2539c4b`](https://github.com/barvian/number-flow/commit/2539c4b653fd4aaa17ef6b2ffd77b7a41454da08)]:
  - number-flow@0.5.6

## 0.5.7

### Patch Changes

- Updated dependencies [[`bc6476f`](https://github.com/barvian/number-flow/commit/bc6476f910ad58625491c23ed0a8768217f9ab57)]:
  - number-flow@0.5.5

## 0.5.6

### Patch Changes

- Release vanilla JS version ([`3929e33`](https://github.com/barvian/number-flow/commit/3929e33e8dcef03462593428639d66134f84c51d))

- Updated dependencies [[`3929e33`](https://github.com/barvian/number-flow/commit/3929e33e8dcef03462593428639d66134f84c51d)]:
  - number-flow@0.5.4

## 0.5.5

### Patch Changes

- Revert mask-image change due to <1em char heights ([`e5be284`](https://github.com/barvian/number-flow/commit/e5be2840dfd0858894463beb8e3ebcffefb48d5d))

- Updated dependencies [[`e5be284`](https://github.com/barvian/number-flow/commit/e5be2840dfd0858894463beb8e3ebcffefb48d5d)]:
  - number-flow@0.5.3

## 0.5.4

### Patch Changes

- Fix use within Server Components ([`1f27875`](https://github.com/barvian/number-flow/commit/1f278754acef7863fd81a27b22e739e2fdb009c0))

## 0.5.3

### Patch Changes

- Fix Next.js 15.1.4 build errors (see [#95](https://github.com/barvian/number-flow/issues/95)) ([`4244809`](https://github.com/barvian/number-flow/commit/42448099b1652e658b0d5e4cb1968185753a16b6))

## 0.5.2

### Patch Changes

- Improve `::selection` display and accessibility during transitions ([`301a755`](https://github.com/barvian/number-flow/commit/301a755edd8bde8ad8a6fe680c1882e8f6230393))

- Updated dependencies [[`301a755`](https://github.com/barvian/number-flow/commit/301a755edd8bde8ad8a6fe680c1882e8f6230393)]:
  - number-flow@0.5.2

## 0.5.1

### Patch Changes

- Add missing symbol part to SSR ([`34ea785`](https://github.com/barvian/number-flow/commit/34ea7856d6a75fba420bf379656dc3c8a7018948))

- Updated dependencies [[`34ea785`](https://github.com/barvian/number-flow/commit/34ea7856d6a75fba420bf379656dc3c8a7018948)]:
  - number-flow@0.5.1

## 0.5.0

### Minor Changes

- Move `continuous` prop into importable plugin ([`e40a15e`](https://github.com/barvian/number-flow/commit/e40a15e3df55727a196ba1dc9a1230139f4d69ff))

### Patch Changes

- Updated dependencies [[`e40a15e`](https://github.com/barvian/number-flow/commit/e40a15e3df55727a196ba1dc9a1230139f4d69ff)]:
  - number-flow@0.5.0

## 0.4.4

### Patch Changes

- Add symbol part for styling all symbols ([`46ab8bd`](https://github.com/barvian/number-flow/commit/46ab8bd96467b1e27383546ce67a9889263ad0eb))

- Use useSyncExternalStore for hooks ([`e626a3f`](https://github.com/barvian/number-flow/commit/e626a3fc3776f06ad3b92d8f1afdb8586bf66a13))

- Updated dependencies [[`46ab8bd`](https://github.com/barvian/number-flow/commit/46ab8bd96467b1e27383546ce67a9889263ad0eb)]:
  - number-flow@0.4.2

## 0.4.3

### Patch Changes

- Bump React peers ([`215a6bf`](https://github.com/barvian/number-flow/commit/215a6bf6f4d90a40114c5dd588fbf05c812b91f5))

## 0.4.2

### Patch Changes

- Reduce bundle size ([`efd355d`](https://github.com/barvian/number-flow/commit/efd355dda6c5005f5dec8bba0c4a0ff705144ee3))

- Fix group coming through as attribute ([`0efd6cd`](https://github.com/barvian/number-flow/commit/0efd6cd92af03d15e0010412b147d96eb30b1967))

- Updated dependencies [[`efd355d`](https://github.com/barvian/number-flow/commit/efd355dda6c5005f5dec8bba0c4a0ff705144ee3)]:
  - number-flow@0.4.1

## 0.4.1

### Patch Changes

- Fix useCanAnimate hydration ([`e775131`](https://github.com/barvian/number-flow/commit/e775131a09628b98724dd1ec905d06ba78d06e21))

## 0.4.0

### Minor Changes

- More flexible trend prop ([`6f53990`](https://github.com/barvian/number-flow/commit/6f539906a439f567d50667d9fe9d52de4e2a4bd0))

### Patch Changes

- Add digits prop ([`05423bb`](https://github.com/barvian/number-flow/commit/05423bbe4f0f4dab8caf442032fae9ecfccdbf94))

- Add `<NumberFlowGroup>` ([`228110c`](https://github.com/barvian/number-flow/commit/228110cf189e81fa030ffc61766290f02d273ff7))

- Fix cursor and improve text selection ([`8c1f922`](https://github.com/barvian/number-flow/commit/8c1f92232375bc35cf4a3b5f8136206c70918809))

- Updated dependencies [[`6f53990`](https://github.com/barvian/number-flow/commit/6f539906a439f567d50667d9fe9d52de4e2a4bd0), [`05423bb`](https://github.com/barvian/number-flow/commit/05423bbe4f0f4dab8caf442032fae9ecfccdbf94), [`8c1f922`](https://github.com/barvian/number-flow/commit/8c1f92232375bc35cf4a3b5f8136206c70918809)]:
  - number-flow@0.4.0

## 0.3.5

### Patch Changes

- Switch to TS private properties to reduce bundle size ([`765e43b`](https://github.com/barvian/number-flow/commit/765e43b4f2670ec532b5ef69b745d5d350f51bdd))

- Updated dependencies [[`765e43b`](https://github.com/barvian/number-flow/commit/765e43b4f2670ec532b5ef69b745d5d350f51bdd)]:
  - number-flow@0.3.10

## 0.3.4

### Patch Changes

- Expose parts for styling support ([`27156cc`](https://github.com/barvian/number-flow/commit/27156cc3d4750d06293b7022afca492024f4bea4))

- Updated dependencies [[`27156cc`](https://github.com/barvian/number-flow/commit/27156cc3d4750d06293b7022afca492024f4bea4)]:
  - number-flow@0.3.9

## 0.3.3

### Patch Changes

- Add prefix & suffix props ([`adcf50f`](https://github.com/barvian/number-flow/commit/adcf50f93eec1f6a469004ab58aae4b2799b3c14))

- Updated dependencies [[`9854f77`](https://github.com/barvian/number-flow/commit/9854f77e11561fe119bf9009ae1369389a64ba15), [`adcf50f`](https://github.com/barvian/number-flow/commit/adcf50f93eec1f6a469004ab58aae4b2799b3c14)]:
  - number-flow@0.3.8

## 0.3.2

### Patch Changes

- Updated dependencies [[`0fac2f6`](https://github.com/barvian/number-flow/commit/0fac2f69b239048054755c556afc3f0eb65767c9)]:
  - number-flow@0.3.7

## 0.3.1

### Patch Changes

- More defensive checks on browser globals (see [#58](https://github.com/barvian/number-flow/issues/58)) ([#59](https://github.com/barvian/number-flow/pull/59))

- Updated dependencies [[`13a66fb`](https://github.com/barvian/number-flow/commit/13a66fba336c53687664ad9b859ec705891fce2a)]:
  - number-flow@0.3.6

## 0.3.0

### Minor Changes

- Rename number-flow element to avoid conflicts between wrappers ([`19abcf8`](https://github.com/barvian/number-flow/commit/19abcf88f7d7bd34332f5e1c42e647a0e81725ac))

### Patch Changes

- fix animation handler types ([`7534f2e`](https://github.com/barvian/number-flow/commit/7534f2e35d6e871b1b13a008b8a923c23e1077e6))

- Updated dependencies [[`19abcf8`](https://github.com/barvian/number-flow/commit/19abcf88f7d7bd34332f5e1c42e647a0e81725ac)]:
  - number-flow@0.3.5

## 0.2.6

### Patch Changes

- Updated dependencies [[`ff966f4`](https://github.com/barvian/number-flow/commit/ff966f489eaeeacc72b35a8ee4c8cc13fe894eb6)]:
  - number-flow@0.3.4

## 0.2.5

### Patch Changes

- remove unused esm-env dep ([`46ffa56`](https://github.com/barvian/number-flow/commit/46ffa569d1a0fefec0219d0f5808be51b7f3f612))

## 0.2.4

### Patch Changes

- Updated dependencies [[`be3f7da`](https://github.com/barvian/number-flow/commit/be3f7da7ee88b6ab35f67736c98edcfb6909543d)]:
  - number-flow@0.3.3
