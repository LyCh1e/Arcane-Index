---
name: radix-themes
description: Builds and styles React interfaces with Radix Themes (the @radix-ui/themes package). Use when a project imports @radix-ui/themes, or when asked to install, theme, lay out, debug or customise Radix Themes components. Not for shadcn/ui projects or unstyled Radix Primitives.
---

# Radix Themes

Radix Themes is a pre-styled React component library, installed from npm and configured through props and design tokens. Components are imported, not copied into the project.

This skill was written for the Arcane-Index vault from the `radix-ui/themes` repository (commit 1faff10) and the official docs. It is not published by the Radix team.

## Before writing code

1. Read `package.json` and the lockfile for the installed `@radix-ui/themes` version and the package manager.
2. Confirm which library the project uses. `components.json` means shadcn/ui; `radix-ui` or `@radix-ui/react-*` alone means unstyled Primitives. This skill covers neither.
3. Find the root `Theme` and the stylesheet imports.
4. For any prop you are unsure of, read the type declarations in `node_modules/@radix-ui/themes/dist/esm/components/<name>.props.d.ts`, or the docs at `https://www.radix-ui.com/themes/docs/components/<name>`. Do not guess props.

## Setup

```bash
npm install @radix-ui/themes
```

```tsx
import "@radix-ui/themes/styles.css";
import { Theme } from "@radix-ui/themes";

export default function RootLayout({ children }: { children: React.ReactNode }) {
  return (
    <html lang="en">
      <body>
        <Theme accentColor="indigo" grayColor="auto" radius="medium" scaling="100%">
          {children}
        </Theme>
      </body>
    </html>
  );
}
```

Every component must sit inside `Theme`. Add `<ThemePanel />` inside the root `Theme` to try settings live during development, then remove it.

### Theme props

| Prop | Values | Default |
|---|---|---|
| `appearance` | `inherit`, `light`, `dark` | `inherit` |
| `accentColor` | 26 scales, such as `indigo`, `blue`, `jade`, `tomato`, `gray` | `indigo` |
| `grayColor` | `auto`, `gray`, `mauve`, `slate`, `sage`, `olive`, `sand` | `auto` |
| `panelBackground` | `solid`, `translucent` | `translucent` |
| `radius` | `none`, `small`, `medium`, `large`, `full` | `medium` |
| `scaling` | `90%`, `95%`, `100%`, `105%`, `110%` | `100%` |

Nest a second `Theme` to change settings for one section.

## Rules

- **Use props before CSS.** Reach for `size`, `variant`, `color`, `highContrast` and `radius` first. Heavy overriding suggests changing the theme or tokens, or building a custom component.
- **Lay out with layout components.** Use `Flex`, `Grid`, `Box`, `Section` and `Container` with `gap`, `p` and `m` props. Scale steps are strings: `gap="3"`, not `gap={3}`.
- **Use the space scale.** Steps `1` to `9` are 4, 8, 12, 16, 24, 32, 40, 48 and 64 px at 100% scaling.
- **`width` and `height` are CSS values.** Since 3.0 they do not map to the space scale: write `width="64px"` or `width="var(--space-9)"`.
- **Make props responsive with objects.** `size={{ initial: "2", md: "3" }}`. Breakpoints are `initial`, `xs` 520px, `sm` 768px, `md` 1024px, `lg` 1280px and `xl` 1640px. Not every prop is responsive.
- **Use dot notation for multi-part components.** `Dialog.Root`, `Select.Trigger`, `TextField.Root`. Flat names such as `DialogRoot` were dropped in 3.0.
- **Use `asChild` to change the element**, with exactly one child: `<Button asChild><a href="/docs">Docs</a></Button>`.
- **Use tokens in custom CSS.** `var(--accent-9)`, `var(--gray-11)`, `var(--space-3)`, `var(--radius-3)`. They follow the theme and dark mode.
- **Keep it accessible.** Give `Dialog.Content` a `Dialog.Title`, give `IconButton` an `aria-label`, and tie a label to every field.

## Patterns

```tsx
// Labelled field
<label>
  <Text as="div" size="2" mb="1" weight="bold">Email</Text>
  <TextField.Root type="email" placeholder="you@example.com" />
</label>

// Dialog
<Dialog.Root>
  <Dialog.Trigger>
    <Button>Edit profile</Button>
  </Dialog.Trigger>
  <Dialog.Content maxWidth="450px">
    <Dialog.Title>Edit profile</Dialog.Title>
    <Dialog.Description size="2" mb="4">Update your details.</Dialog.Description>
    <Flex gap="3" justify="end">
      <Dialog.Close>
        <Button variant="soft" color="gray">Cancel</Button>
      </Dialog.Close>
      <Dialog.Close>
        <Button>Save</Button>
      </Dialog.Close>
    </Flex>
  </Dialog.Content>
</Dialog.Root>

// Select: the placeholder goes on the trigger
<Select.Root>
  <Select.Trigger placeholder="Choose a module" />
  <Select.Content>
    <Select.Item value="ict3112">ICT3112</Select.Item>
  </Select.Content>
</Select.Root>

// Loading state
<Button loading>Save</Button>
```

## Choosing a component

| Need | Use |
|---|---|
| Action | `Button`, `IconButton` |
| Text | `Heading`, `Text`, `Link`, `Code`, `Quote`, `Blockquote`, `Kbd` |
| Form input | `TextField`, `TextArea`, `Select`, `Checkbox`, `CheckboxGroup`, `CheckboxCards`, `Radio`, `RadioGroup`, `RadioCards`, `Switch`, `Slider` |
| Switch between views | `Tabs`, `SegmentedControl`; `TabNav` for links |
| Overlay | `Dialog`, `AlertDialog` (confirmation), `Popover`, `HoverCard`, `Tooltip` |
| Menu | `DropdownMenu`, `ContextMenu` |
| Data | `Table`, `DataList`, `Card`, `Badge`, `Avatar` |
| Feedback | `Callout`, `Progress`, `Spinner`, `Skeleton` |

The package has no toast, date picker, combobox, accordion or chart. Say so and agree on another source rather than inventing an import.

## Common problems

- **Components look unstyled:** the stylesheet import is missing, or the component is outside `Theme`.
- **Custom CSS loses to component styles:** import the split files with your own CSS before the utilities: `tokens.css`, `components.css`, your CSS, then `utilities.css`.
- **Buttons lose their background with Tailwind:** Tailwind's preflight reset is winning. Load Tailwind's base before the Radix styles, or use CSS `@layer`s.
- **Content in a custom portal loses its tokens:** wrap it in another `Theme`. Built-in overlays already do this.
- **Stacking problems:** avoid `z-index` values other than `auto`, `0` or `-1`, and render stacked content in portals.
- **A documented variant is missing:** compare the installed version with the changelog. `ghost-offset` is listed under 3.4.0, while npm's latest was 3.3.0 on 16 December 2026.
