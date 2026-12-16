---
name: base-ui
description: Builds accessible React components with Base UI (@base-ui/react), the unstyled library. Use to add, style, animate, compose or debug its parts. Not for shadcn/ui wrappers or Radix migrations.
---

# Base UI

Base UI is an unstyled, accessible React component library. It supplies behaviour, focus management and ARIA; the project supplies every style.

This skill was written for the Arcane-Index vault from the `mui/base-ui` repository (commit f4b2a21) and the documentation shipped in version 1.9.0. It is not published by the Base UI team.

## Before writing code

1. Read `package.json` for the installed version, the package manager and the styling approach.
2. **Read the documentation inside the package.** It matches the installed version: start at `node_modules/@base-ui/react/docs/index.md`, then open `docs/react/components/<name>.md`. If the folder is missing, use `https://base-ui.com/llms.txt`. Trust these over memory.
3. If the project has `components.json`, it uses shadcn/ui. Edit its wrappers with the `shadcn` skill. To leave Radix, use `migrate-radix-to-base`.
4. Import from `@base-ui/react/<name>`. The older `@base-ui-components/react` name is obsolete.

## Setup

```bash
npm install @base-ui/react
```

Wrap the app in an element that creates a stacking context, so portalled popups always sit on top without `z-index`:

```css
.root { isolation: isolate; }    /* the app's layout root */
body { position: relative; }     /* lets absolute backdrops cover the page in iOS 26+ Safari */
```

## Anatomy

Popups follow one structure. Positioning props go on `Positioner`; visual styles go on `Popup`.

```tsx
import { Popover } from "@base-ui/react/popover";

<Popover.Root>
  <Popover.Trigger>Details</Popover.Trigger>
  <Popover.Portal>
    <Popover.Positioner side="bottom" sideOffset={8}>
      <Popover.Popup className="Popup">
        <Popover.Title>Details</Popover.Title>
        <Popover.Description>Last updated today.</Popover.Description>
      </Popover.Popup>
    </Popover.Positioner>
  </Popover.Portal>
</Popover.Root>
```

`Dialog` and `AlertDialog` have no `Positioner`: use `Portal`, then `Backdrop` and `Popup`.

## Rules

- **Change the element with `render`, not `asChild`:** `<Dialog.Trigger render={<MyButton />}>Open</Dialog.Trigger>`. The custom component must forward its ref and spread its props.
- **Add `nativeButton={false}`** when a button part renders something other than a `<button>`.
- **Style states with data attributes:** `data-open`, `data-checked`, `data-highlighted`, `data-disabled`. `className` and `style` also accept a function of the state.
- **Use the provided variables:** `--transform-origin`, `--anchor-width` and `--available-height`.
- **Change handlers take `(value, eventDetails)`.** Check `eventDetails.reason`, and call `eventDetails.cancel()` to refuse a change.
- **Stay uncontrolled unless the state is needed elsewhere.** Then pair `open` with `onOpenChange`, or `value` with `onValueChange`.
- **Name every control.** Use `Field.Label` for inputs, checkboxes, radios and switches, `Select.Label` for selects and `Slider.Label` for sliders. Without a visible label, put `aria-label` on the control itself.
- **Give `Select.Root` an `items` array** so that `Select.Value` shows labels rather than raw values.

## Patterns

```tsx
// Validated field
<Form onFormSubmit={(values) => save(values)}>
  <Field.Root name="email">
    <Field.Label>Email</Field.Label>
    <Field.Control type="email" required />
    <Field.Error match="valueMissing">Enter your email address.</Field.Error>
    <Field.Error match="typeMismatch">Enter a valid email address.</Field.Error>
  </Field.Root>
  <button type="submit">Save</button>
</Form>

// Select
<Select.Root items={modules}>
  <Select.Label>Module</Select.Label>
  <Select.Trigger>
    <Select.Value placeholder="Choose a module" />
  </Select.Trigger>
  <Select.Portal>
    <Select.Positioner sideOffset={4}>
      <Select.Popup>
        <Select.List>
          {modules.map(({ label, value }) => (
            <Select.Item key={value} value={value}>
              <Select.ItemText>{label}</Select.ItemText>
            </Select.Item>
          ))}
        </Select.List>
      </Select.Popup>
    </Select.Positioner>
  </Select.Portal>
</Select.Root>
```

## Animation

Prefer CSS transitions, because they reverse smoothly when interrupted:

```css
.Popup {
  transform-origin: var(--transform-origin);
  transition: transform 150ms ease-out, opacity 150ms ease-out;
}
.Popup[data-starting-style],
.Popup[data-ending-style] {
  opacity: 0;
  transform: scale(0.95);
}
@media (prefers-reduced-motion: reduce) {
  .Popup { transition: opacity 150ms ease-out; }
  .Popup[data-starting-style],
  .Popup[data-ending-style] { transform: none; }
}
```

With Motion, control `open`, wrap the portal in `AnimatePresence`, set `keepMounted` on `Portal` and pass `motion.div` to `Popup` through `render`. Include `opacity`, so that Base UI can detect the end of the exit animation. See `docs/react/handbook/animation.md`.

## Common problems

- **A popup appears behind content:** the layout root lacks `isolation: isolate`.
- **A custom trigger does nothing:** it does not forward its ref or spread its props.
- **A popup disappears without an exit animation:** `data-ending-style` has no transition, or `keepMounted` is missing with Motion.
- **An import fails:** the website and repository can be ahead of npm. `password-field` is documented in the repository but absent from 1.9.0.
