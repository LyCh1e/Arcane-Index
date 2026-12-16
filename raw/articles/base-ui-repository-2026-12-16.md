---
source_url: https://github.com/mui/base-ui
fetched: 2026-12-16
commit: f4b2a21c6fd872ac9577b124934d8bd27ea7894c
license: MIT
---

<!-- ===== README.md ===== -->

# Base UI

From the creators of Radix, Floating UI, and Material UI, Base UI is an unstyled UI component library for building accessible user interfaces.

---

## Documentation

To get started, check out the [Base UI documentation](https://base-ui.com/react/overview/quick-start).

## Contributing

Read our [contributing guide](/CONTRIBUTING.md) to learn about our development process, how to propose bug fixes and improvements, and how to build and test your changes.

## Releases

To see the latest updates, check out the [releases](https://base-ui.com/react/overview/releases).

## Community

- **Discord** For community support, questions, and tips, join our [Discord](https://discord.gg/g6C3hUtuxz).
- **X** To stay up-to-date on new releases and announcements follow [Base UI on X](https://x.com/base_ui).
- **Bluesky** We're also on [Bluesky](https://bsky.app/profile/base-ui.com).

## Team

- **Colm Tuite** [@colmtuite](https://x.com/colmtuite)
- **Marija Najdova** [@marijanajdova](https://x.com/marijanajdova)
- **Flavien Delangle** [@flaviendelangle](https://github.com/flaviendelangle)
- **James Nelson** [@atomiksdev](https://x.com/atomiksdev)
- **Jenna Smith** [@jjenzz](https://x.com/jjenzz)
- **Michał Dudak** [@michaldudak](https://x.com/michaldudak)
- **Aarón García** [@aarongarciah](https://github.com/aarongarciah)

## License

This project is licensed under the terms of the [MIT license](/LICENSE).

<!-- ===== docs/src/app/(docs)/react/overview/about/page.mdx ===== -->

# About Base UI

<Subtitle>An open-source React component library for building accessible user interfaces.</Subtitle>
<Meta
  name="description"
  content="An overview of Base UI, providing information on its history, team, and goals."
/>

From the creators of Radix, Material UI, and Floating UI, Base UI is an unstyled React component library for building accessible user interfaces.
Our focus is on accessibility, performance, and developer experience.
Our goal is to provide a complete set of open-source UI components, with a delightful developer experience, in a sustainable way.

## Features

### Headless

Base UI components are unstyled, don't bundle CSS, and don't prescribe a styling solution.
You retain complete control over your application's CSS layer.
Base UI is compatible with Tailwind, CSS Modules, plain CSS, CSS-in-JS, or any other styling engine you prefer.

### Accessible

Poor accessibility can make your application difficult to navigate for all users, not just for users with disabilities.
Accessibility is our primary focus.
Base UI components adhere to [WAI-ARIA design patterns](https://www.w3.org/WAI/ARIA/apg/patterns/) and are tested on a wide range of platforms, devices, browsers, screen readers, and other environments.

### Composable

Component APIs are fully open, so you have direct access to each node, you can easily add or remove parts, and you can wrap them however you prefer.

## Team

- **Colm Tuite** [@colmtuite](https://x.com/colmtuite)
- **Marija Najdova** [@marijanajdova](https://x.com/marijanajdova)
- **Flavien Delangle** [@flaviendelangle](https://github.com/flaviendelangle)
- **James Nelson** [@atomiksdev](https://x.com/atomiksdev)
- **Jenna Smith** [@jjenzz](https://x.com/jjenzz)
- **Michał Dudak** [@michaldudak](https://x.com/michaldudak)
- **Aarón García** [@aarongarciah](https://github.com/aarongarciah)

## Browser support

Base UI supports all modern browsers that implement features marked as [Baseline Widely Available](https://web.dev/baseline) at the time of the last major version release.
This means the features we use have been supported across major browsers for at least 30 months, ensuring broad compatibility and stability.

For the full list of supported browsers, refer to our [.browserslistrc](https://github.com/mui/base-ui/blob/master/.browserslistrc).

## React versions

Base UI supports React 17 and newer versions.

## Bundler support

Base UI works with maintained versions of all popular bundlers, including Vite, webpack, Turbopack and Parcel.

## Community

Visit the [Community](/react/overview/community) page to learn more about ecosystem projects, support channels, and how to stay up to date and contribute.

export const metadata = {
  keywords: [
    'About Base UI',
    'Base UI Team',
    'Headless React Components',
    'Accessible React Library',
    'Open Source UI Components',
    'Base UI Community',
    'Base UI Overview',
    'Unstyled Components',
    'Component Library',
    'Headless UI Library',
    'React UI Toolkit',
    'MUI Team',
    'Radix Alternative',
  ],
};

<!-- ===== docs/src/app/(docs)/react/overview/quick-start/page.mdx ===== -->

# Quick start

<Subtitle>A quick guide to getting started with Base UI.</Subtitle>
<Meta name="description" content="A quick guide to getting started with Base UI." />

import { InstallationBlock } from 'docs/src/components/InstallationBlock';

## Install the library

Install Base UI using a package manager.

<InstallationBlock className="bui-mt-5 bui-mb-6" package="@base-ui/react" />

All components are included in a single package. Base UI is tree-shakable, so your app bundle will contain only the components that you actually use.

## Set up

### Portals

Base UI uses portals for components that render popups, such as Dialog and Popover.
To make portaled components always appear on top of the entire page, add the following style to your application layout root:

```tsx title="layout.tsx"
<body>
  <div className="root">
    {/* prettier-ignore */}
    {children}
  </div>
</body>
```

```css title="styles.css"
.root {
  isolation: isolate;
}
```

This style creates a separate stacking context for your application's `.root` element.
This way, popups always appear above the page contents, and any `z-index` property in your styles won't interfere with them.

### iOS 26+ Safari

Starting with iOS 26, Safari allows content beneath the UI chrome to be visible. Backdrops such as those used by dialogs must use `position: absolute` instead of `position: fixed` to cover the entire visual viewport. For this to work after the page is scrolled, the following style must be added to your global styles:

```css title="styles.css"
body {
  position: relative;
}
```

## Assemble a component

This demo shows you how to import a [Popover](/react/components/popover) component, assemble its parts, and apply styles.
There are examples for both Tailwind and CSS Modules below, but since Base UI is unstyled, you can use CSS-in-JS, plain CSS, or any other styling solution you prefer.

import { DemoPopoverHero } from '../../components/popover/demos/hero';

<DemoPopoverHero />

## Pre-styled components

[shadcn/ui](https://ui.shadcn.com/) is a great place to start if you need pre-styled components with higher-level abstractions. It uses Base UI as its unstyled foundation.

Take a look at the [Community](/react/overview/community) page to see more styled libraries powered by Base UI.

## Working with LLMs

For those of you working with LLMs, each docs page has a "View as Markdown" link at the top, which can be shared with AI chat assistants to help them understand Base UI concepts and component APIs.

Additionally, there is an ["llms.txt"](/llms.txt) link in the "Handbook" section of the navigation sidebar, which you can feed to AI chat assistants to help them navigate the docs.

## Next steps

This walkthrough outlines the basics of putting together a Base UI component.
Continue to the [Handbook](/react/handbook/styling) section for broader guidance on topics like styling, animation, and composition, or explore the [components](/react/components/accordion).

export const metadata = {
  keywords: [
    'Base UI Quick Start',
    'Install Base UI',
    'Base UI shadcn',
    'Base UI shadcn/ui',
    'React Portal Setup',
    'iOS Safari Backdrop Fix',
    'Popover Assembly Example',
    'llms.txt Link',
    'Getting Started Guide',
    'npm Install',
    'Setup Guide',
    'Installation Guide',
    'Getting Started Tutorial',
    'First Steps',
    'Beginner Guide',
  ],
};

<!-- ===== docs/src/app/(docs)/react/handbook/styling/page.mdx ===== -->

# Styling

<Subtitle>A guide to styling Base UI components with your preferred styling engine.</Subtitle>
<Meta
  name="description"
  content="Learn how to style Base UI components with your preferred styling engine."
/>

Base UI components are unstyled, don't bundle CSS, and are compatible with Tailwind, CSS Modules, CSS-in-JS, or any other styling solution you prefer.
You retain total control of your styling layer.

## Style hooks

### CSS classes

Components that render an HTML element accept a `className` prop to style the element with CSS classes.

```tsx title="switch.tsx"
<Switch.Thumb className="SwitchThumb" />
```

The prop can also be passed a function that takes the component's state as an argument.

```tsx title="switch.tsx"
<Switch.Thumb className={(state) => (state.checked ? 'checked' : 'unchecked')} />
```

### Data attributes

Components provide data attributes designed for styling their states. For example, [Switch](/react/components/switch) can be styled using its `[data-checked]` and `[data-unchecked]` attributes, among others.

```css title="switch.css"
.SwitchThumb[data-checked] {
  background-color: green;
}
```

### CSS variables

Components expose CSS variables to aid in styling, often containing dynamic numeric values to be used in sizing or transform calculations. For example, [Popover](/react/components/popover) exposes CSS variables on its `Popup` component like `--available-height` and `--anchor-width`.

```css title="popover.css"
.Popup {
  max-height: var(--available-height);
}
```

Check out each component's API reference for a complete list of available data attributes and CSS variables.

### Style prop

Components that render an HTML element accept a `style` prop to style the element with a CSS object.

```tsx title="switch.tsx"
<Switch.Thumb style={{ height: '100px' }} />
```

The prop also accepts a function that takes the component's state as an argument.

```tsx title="switch.tsx"
<Switch.Thumb style={(state) => ({ color: state.checked ? 'red' : 'blue' })} />
```

## Tailwind CSS

Apply Tailwind CSS classes to each part via the `className` prop.

```tsx title="menu.tsx"
import { Menu } from '@base-ui/react/menu';

export default function ExampleMenu() {
  return (
    <Menu.Root>
      <Menu.Trigger className="flex h-8 items-center justify-center rounded-md border border-neutral-950 bg-white px-3 text-sm text-neutral-950 select-none hover:bg-neutral-100 active:bg-neutral-200 data-pressed:bg-neutral-100 focus-visible:outline-2 focus-visible:-outline-offset-1 focus-visible:outline-neutral-950 dark:border-white dark:bg-neutral-950 dark:text-white dark:hover:bg-neutral-800 dark:active:bg-neutral-700 dark:data-pressed:bg-neutral-800 dark:focus-visible:outline-white">
        Song
      </Menu.Trigger>
      <Menu.Portal>
        <Menu.Positioner className="outline-hidden" sideOffset={8}>
          <Menu.Popup className="origin-(--transform-origin) border border-neutral-950 bg-white py-1 text-neutral-950 outline-hidden transition data-ending-style:scale-95 data-ending-style:opacity-0 data-starting-style:scale-95 data-starting-style:opacity-0 dark:border-white dark:bg-neutral-950 dark:text-white">
            <Menu.Item className="flex cursor-default py-2 pr-8 pl-4 text-sm leading-4 outline-hidden select-none data-highlighted:bg-neutral-950 data-highlighted:text-white dark:data-highlighted:bg-white dark:data-highlighted:text-neutral-950">
              Add to Library
            </Menu.Item>
            <Menu.Item className="flex cursor-default py-2 pr-8 pl-4 text-sm leading-4 outline-hidden select-none data-highlighted:bg-neutral-950 data-highlighted:text-white dark:data-highlighted:bg-white dark:data-highlighted:text-neutral-950">
              Add to Playlist
            </Menu.Item>
          </Menu.Popup>
        </Menu.Positioner>
      </Menu.Portal>
    </Menu.Root>
  );
}
```

## CSS Modules

Apply custom CSS classes to each part via the `className` prop.
Then style those classes in a CSS Modules file.

```tsx title="menu.tsx"
import { Menu } from '@base-ui/react/menu';
import styles from './menu.module.css';

export default function ExampleMenu() {
  return (
    <Menu.Root>
      <Menu.Trigger className={styles.Button}>Song</Menu.Trigger>
      <Menu.Portal>
        <Menu.Positioner className={styles.Positioner} sideOffset={8}>
          <Menu.Popup className={styles.Popup}>
            <Menu.Item className={styles.Item}>Add to Library</Menu.Item>
            <Menu.Item className={styles.Item}>Add to Playlist</Menu.Item>
          </Menu.Popup>
        </Menu.Positioner>
      </Menu.Portal>
    </Menu.Root>
  );
}
```

## CSS-in-JS

Wrap each component part and apply styles, then assemble your styled components.

```tsx title="menu.tsx"
import { Menu, MenuItemDataAttributes, MenuPositionerCssVariables } from '@base-ui/react/menu';
import styled from '@emotion/styled';

const StyledMenuTrigger = styled(Menu.Trigger)`
  // Button styles
`;

const StyledMenuPositioner = styled(Menu.Positioner)`
  // Positioner styles
`;

const StyledMenuPopup = styled(Menu.Popup)`
  max-height: var(${MenuPositionerCssVariables.availableHeight});
`;

const StyledMenuItem = styled(Menu.Item)`
  &[${MenuItemDataAttributes.highlighted}] {
    outline: 1px solid currentColor;
  }
`;

const MenuExample = () => (
  <Menu.Root>
    <StyledMenuTrigger>Song</StyledMenuTrigger>
    <Menu.Portal>
      <StyledMenuPositioner>
        <StyledMenuPopup>
          <StyledMenuItem>Add to Library</StyledMenuItem>
          <StyledMenuItem>Add to Playlist</StyledMenuItem>
        </StyledMenuPopup>
      </StyledMenuPositioner>
    </Menu.Portal>
  </Menu.Root>
);

export default MenuExample;
```

export const metadata = {
  keywords: [
    'Base UI Styling',
    'Tailwind Base UI',
    'CSS Modules Base UI',
    'CSS-in-JS Base UI',
    'Style Hooks Data Attributes',
    'Unstyled React Components',
    'Handbook Styling',
    'Headless UI Styling',
    'Theming',
    'Custom Styles',
    'Utility First CSS',
    'Headless Components Styling',
  ],
};

<!-- ===== docs/src/app/(docs)/react/handbook/composition/page.mdx ===== -->

# Composition

<Subtitle>A guide to composing Base UI components with your own React components.</Subtitle>
<Meta
  name="description"
  content="A guide to composing Base UI components with your own React components."
/>

## Composing custom React components

Use the `render` prop to compose a Base UI part with your own React components.

For example, most triggers render a `<button>` by default.
The code snippet below shows how to use a custom button instead.

```tsx title="index.tsx"
// prettier-ignore
<Menu.Trigger render={<MyButton size="md" />}>
  Open menu
</Menu.Trigger>
```

The custom component must forward the `ref`, and spread all the received props on its underlying DOM node.

## Composing multiple components

In situations where you need to compose multiple Base UI components with custom React components, `render` props can be nested as deeply as necessary.
Working with Tooltip is a common example.

```tsx title="index.tsx"
<Dialog.Root>
  <Tooltip.Root>
    <Tooltip.Trigger
      render={
        <Dialog.Trigger
          // prettier-ignore
          render={
            <Menu.Trigger render={<MyButton size="md" />}>
              Open menu
            </Menu.Trigger>
          }
        />
      }
    />
    <Tooltip.Portal>...</Tooltip.Portal>
  </Tooltip.Root>
  <Dialog.Portal>...</Dialog.Portal>
</Dialog.Root>
```

## How props are merged

When the `render` prop receives an element, the part's props and the element's props are merged onto a single element.
For example, this toolbar button renders a menu trigger:

```tsx title="index.tsx"
<Toolbar.Button
  className="toolbar-button"
  style={{ color: 'red', padding: 4 }}
  onClick={handleToolbarClick}
  ref={toolbarButtonRef}
  render={
    <Menu.Trigger
      className="menu-trigger"
      style={{ color: 'blue' }}
      onClick={handleMenuClick}
      ref={menuTriggerRef}
    />
  }
/>
```

The rendered `<button>` gets:

- `className="menu-trigger toolbar-button"`: class names are combined, starting with the render element's.
- `style={{ color: 'blue', padding: 4 }}`: style objects are merged, and the render element's values win.
- Both click handlers, starting with `handleMenuClick`. Calling [`event.preventBaseUIHandler()`](/react/handbook/customization#preventing-base-ui-from-handling-a-react-event) skips every handler that runs after it, so calling it in `handleMenuClick` also skips `handleToolbarClick`. Some parts call it internally.
- Both refs: `toolbarButtonRef` and `menuTriggerRef` point to the same element.

For other attributes set on both, such as `id` or `title`, the render element's value wins.
Component props like `disabled` are read by each part separately, so a value on the render element doesn't override the part's own.

The `render` prop merges props with [`mergeProps`](/react/utils/merge-props), except for refs: `mergeProps` keeps only the rightmost `ref`, while the `render` prop keeps all of them.

## Changing the default rendered element

You can also use the `render` prop to override the rendered element of the component.

For example, `<Accordion.Header>` renders an `<h3>` element by default.
The code snippet below shows how to render it as an `<h2>` element so that it fits the heading hierarchy of the page.

```tsx title="index.tsx"
import { Accordion } from '@base-ui/react/accordion';

export default () => (
  <Accordion.Root>
    <Accordion.Item>
      <Accordion.Header render={<h2 />}>
        <Accordion.Trigger>What is Base UI?</Accordion.Trigger>
      </Accordion.Header>
      <Accordion.Panel>Base UI is a library of unstyled React components.</Accordion.Panel>
    </Accordion.Item>
  </Accordion.Root>
);
```

Each Base UI component renders the most appropriate element by default, and in most cases, rendering a different element is recommended only on a case-by-case basis.

## Render function

If you are working in an extremely performance-sensitive application, you might want to pass a function to the `render` prop instead of a React element.

```tsx title="switch.tsx"
<Switch.Thumb
  render={(props, state) =>
    // prettier-ignore
    <span {...props}>
      {state.checked ? <CheckedIcon /> : <UncheckedIcon />}
    </span>
  }
/>
```

Using a function gives you complete control over spreading props and also allows you to render different content based on the component's state.

export const metadata = {
  keywords: [
    'Base UI Composition',
    'React Render Prop',
    'Compose Headless Components',
    'Custom Trigger Render',
    'Nested Render Props',
    'Composition Handbook',
    'Component Composition',
    'Render Props Pattern',
    'Compound Components',
    'Polymorphic Components',
    'As Prop',
    'Custom Elements',
    'Wrapper Components',
  ],
};

<!-- ===== docs/src/app/(docs)/react/handbook/animation/page.mdx ===== -->

# Animation

<Subtitle>A guide to animating Base UI components.</Subtitle>
<Meta name="description" content="A guide to animating Base UI components." />

Base UI components can be animated using CSS transitions, CSS animations, or JavaScript animation libraries. Each component provides a number of data attributes to target its states, as well as a few attributes specifically for animation.

## CSS transitions

Use the following Base UI attributes for creating transitions when a component becomes visible or hidden:

- `[data-starting-style]` corresponds to the initial style to transition from.
- `[data-ending-style]` corresponds to the final style to transition to.

Transitions are recommended over CSS animations, because a transition can be smoothly cancelled midway.
For example, if the user closes a popup before it finishes opening, with CSS transitions it will smoothly animate to its closed state without any abrupt changes.

```css title="popover.css"
.Popup {
  box-sizing: border-box;
  padding: 1rem 1.5rem;
  background-color: canvas;
  transform-origin: var(--transform-origin);
  transition:
    transform 150ms,
    opacity 150ms;

  /* @highlight-start */
  &[data-starting-style],
  &[data-ending-style] {
    opacity: 0;
    transform: scale(0.9);
  }
  /* @highlight-end */
}
```

## CSS animations

Use the following Base UI attributes for creating CSS animations when a component becomes visible or hidden:

- `[data-open]` corresponds to the style applied when a component becomes visible.
- `[data-closed]` corresponds to the style applied before a component becomes hidden.

```css title="popover.css"
@keyframes scaleIn {
  from {
    opacity: 0;
    transform: scale(0.9);
  }
  to {
    opacity: 1;
    transform: scale(1);
  }
}

@keyframes scaleOut {
  from {
    opacity: 1;
    transform: scale(1);
  }
  to {
    opacity: 0;
    transform: scale(0.9);
  }
}

.Popup[data-open] {
  animation: scaleIn 250ms ease-out;
}

.Popup[data-closed] {
  animation: scaleOut 250ms ease-in;
}
```

## JavaScript animations

JavaScript animation libraries such as [Motion](https://motion.dev) need the popup to stay rendered while its exit animation plays, and Base UI to know when that animation is over.

When a popup closes, `open` becomes `false` right away, but the popup stays rendered in a closing phase until its closing animation finishes.
Base UI detects animations on the popup element. CSS animations are always detected, and so are Motion animations that include `opacity`.
Once the animation ends, the popup is removed from the DOM, or hidden if the `<Portal>` has `keepMounted`, and `onOpenChangeComplete(false)` fires.

This leaves two choices:

- **Where does the popup go when closed?** Removed from the DOM with `<AnimatePresence>`, or kept in the DOM with `keepMounted`.
- **Who ends the closing phase?** Base UI, when it can detect the animation, or you, with [manual unmounting](#manual-unmounting).

The examples below animate `opacity`, so Base UI ends the closing phase on its own.

### Animating components unmounted from DOM when closed with Motion

Most popup components like Popover, Dialog, Tooltip, and Menu are removed from the DOM when they are closed by default. To animate them with Motion:

- Make the component controlled with the `open` prop so `<AnimatePresence>` can see the state as a child
- Specify `keepMounted` on the `<Portal>` part so Base UI doesn't remove it before the exit animation has played
- Use the `render` prop to compose the `<Popup>` with `motion.div`

import { DemoAnimatedPopoverMotionKeepMountedFalse } from './demos/animated-popover-motion-keep-mounted-false';

<DemoAnimatedPopoverMotionKeepMountedFalse />

```jsx title="animated-popover.tsx"
function App() {
  const [open, setOpen] = React.useState(false);

  return (
    <Popover.Root open={open} onOpenChange={setOpen}>
      <Popover.Trigger>Trigger</Popover.Trigger>
      <AnimatePresence>
        {open && (
          <Popover.Portal keepMounted> {/* @highlight-text "keepMounted" */}
            <Popover.Positioner>
              <Popover.Popup
                {/* @highlight-start */}
                render={
                  <motion.div
                    initial={{ opacity: 0, scale: 0.8 }}
                    animate={{ opacity: 1, scale: 1 }}
                    exit={{ opacity: 0, scale: 0.8 }}
                  />
                }
                {/* @highlight-end */}
              >
                Popup
              </Popover.Popup>
            </Popover.Positioner>
          </Popover.Portal>
        )}
      </AnimatePresence>
    </Popover.Root>
  );
}
```

### Animating components kept in DOM when closed with Motion

Components that specify `keepMounted` remain rendered in the DOM when they are closed. These elements need a different approach to be animated with Motion:

- Use the `render` prop to compose the `<Popup>` with `motion.div`
- Animate the properties based on the `open` state, avoiding `<AnimatePresence>`

import { DemoAnimatedPopoverMotionKeepMountedTrue } from './demos/animated-popover-motion-keep-mounted-true';

<DemoAnimatedPopoverMotionKeepMountedTrue />

```jsx title="animated-popover.tsx"
function App() {
  return (
    <Popover.Root>
      <Popover.Trigger>Trigger</Popover.Trigger>
      <Popover.Portal keepMounted> {/* @highlight-text "keepMounted" */}
        <Popover.Positioner>
          <Popover.Popup
            // @highlight-start
            render={(props, state) => (
              <motion.div
                {...(props as HTMLMotionProps<'div'>)}
                initial={false}
                animate={{
                  opacity: state.open ? 1 : 0,
                  scale: state.open ? 1 : 0.8,
                }}
              />
            )}
            {/* @highlight-end */}
          >
            Popup
          </Popover.Popup>
        </Popover.Positioner>
      </Popover.Portal>
    </Popover.Root>
  );
}
```

### Animating Select component with Motion

The Select component is removed from the DOM until its first interaction and stays in the DOM after that. To animate it with Motion, a mix of the two previous approaches is needed.

import { DemoAnimatedSelectMotion } from './demos/animated-select-motion';

<DemoAnimatedSelectMotion />

### Manual unmounting

Use this when Base UI can't detect your closing animation, for example when it doesn't animate `opacity`, or when the popup should stay in its closing phase until something other than an animation completes.

Call `eventDetails.preventUnmountOnClose()` in `onOpenChange` when the component closes, then call `unmount()` on the `actionsRef` passed to the `<Root>` once the animation finishes.
This ends the closing phase, and `onOpenChangeComplete(false)` fires. Whether the popup leaves the DOM is still decided by `keepMounted`.

If you need to wait for something before closing, control `open` and keep it `true` while you wait.
After the `await`, call `eventDetails.preventUnmountOnClose()` and then set `open` to `false`.
The request holds until the popup opens again, even if more close requests arrive while you wait, but not if you `cancel()` the close it belongs to.
Don't call it before the `await`: an open request that arrives while you wait clears it.
Only call it once you've decided to close: `cancel()` has no effect after an `await`, so if you keep the popup open instead, the request stays and the popup's next close won't unmount it.
Navigation Menu only accepts `preventUnmountOnClose()` synchronously, in `onValueChange`.

```jsx title="manual-unmount-after-await.tsx"
<Popover.Root
  open={open}
  onOpenChange={async (nextOpen, eventDetails) => {
    if (nextOpen) {
      setOpen(true);
      return;
    }
    await save();
    eventDetails.preventUnmountOnClose(); // @highlight-text "preventUnmountOnClose"
    setOpen(false);
  }}
  actionsRef={actionsRef}
>
```

```jsx title="manual-unmount.tsx"
function App() {
  const [open, setOpen] = React.useState(false);
  const actionsRef = React.useRef(null); // @highlight-text "actionsRef"

  return (
    <Popover.Root
      open={open}
      onOpenChange={(nextOpen, eventDetails) => {
        if (!nextOpen) {
          eventDetails.preventUnmountOnClose(); // @highlight-text "preventUnmountOnClose"
        }
        setOpen(nextOpen);
      }}
      actionsRef={actionsRef} // @highlight-text "actionsRef"
    >
      <Popover.Trigger>Trigger</Popover.Trigger>
      <AnimatePresence>
        {open && (
          <Popover.Portal keepMounted>
            <Popover.Positioner>
              <Popover.Popup
                render={
                  <motion.div
                    initial={{ scale: 0 }}
                    animate={{ scale: 1 }}
                    exit={{ scale: 0 }}
                    onAnimationComplete={() => {
                      if (!open) {
                        actionsRef.current.unmount(); // @highlight-text "actionsRef"
                      }
                    }}
                  />
                }
              >
                Popup
              </Popover.Popup>
            </Popover.Positioner>
          </Popover.Portal>
        )}
      </AnimatePresence>
    </Popover.Root>
  );
}
```

export const metadata = {
  keywords: [
    'Base UI Animation',
    'React Component Animations',
    'CSS Transition Guide',
    'Motion Framer Integration',
    'Animation Data Attributes',
    'Handbook Animation',
    'Spring Animations',
    'Enter Exit Animations',
    'Transition Hooks',
    'Animated Components',
    'Keyframe Animations',
  ],
};

<!-- ===== docs/src/app/(docs)/react/handbook/customization/page.mdx ===== -->

# Customization

<Subtitle>A guide to customizing the behavior of Base UI components.</Subtitle>
<Meta name="description" content="A guide to customizing the behavior of Base UI components." />

## Base UI events

Change events such as `onOpenChange`, `onValueChange`, and `onPressedChange` are custom to Base UI.
They can be emitted by various different DOM events, effects, or even during rendering.

```js title="Base UI event signatures"
onOpenChange: (open, eventDetails) => void
onValueChange: (value, eventDetails) => void
onPressedChange: (pressed, eventDetails) => void
```

The `eventDetails` property is passed as a second argument to Base UI event handlers.
This enables the event to be customized, and also allows you to conditionally run side effects based on the reason or DOM event that caused the change.

```tsx title="eventDetails object"
interface BaseUIChangeEventDetails {
  reason: string;
  event: Event;
  cancel: () => void;
  allowPropagation: () => void;
  isCanceled: boolean;
  isPropagationAllowed: boolean;
}
```

- `reason` is used to determine why the change event occurred, which can be useful to conditionally run certain side effects.
  Most IDEs show the possible string values after typing `reason === '`.
- `event` is the native DOM event that caused the change.
- `cancel` stops the component from changing its internal state.
- `allowPropagation` allows the DOM event to propagate in cases where Base UI stops the propagation.
- `isCanceled` indicates whether the change event has been canceled.
- `isPropagationAllowed` indicates whether the DOM event is allowed to propagate.

### Canceling a Base UI event

An event can be canceled with the `cancel()` method on `eventDetails`:

```tsx title="Prevent a tooltip from closing when pressing the trigger"
<Tooltip.Root
  onOpenChange={(open, eventDetails) => {
    if (eventDetails.reason === 'trigger-press') {
      // Stop the open change (false) from happening.
      eventDetails.cancel(); // @highlight-text "cancel"
    }
  }}
>
  ...
</Tooltip.Root>
```

This lets you leave the component uncontrolled as its internal state is prevented from updating.
This is an alternative to controlling the component with external state and guarding the state updates conditionally.
When the component is controlled, `cancel()` is still the way to decline a change: a request that is ignored instead stays pending until the `open` prop changes, so a later close is still reported.

### Allowing propagation of the DOM event

In most components, pressing the <kbd>Esc</kbd> key stops the propagation of the event so parent popups don't close simultaneously.
This can also be customized with the `allowPropagation()` method:

```tsx title="Allowing propagation of the event"
<Tooltip.Root
  onOpenChange={(open, eventDetails) => {
    if (eventDetails.reason === 'escape-key') {
      // Allow the DOM event to propagate.
      eventDetails.allowPropagation(); // @highlight-text "allowPropagation"
    }
  }}
>
  ...
</Tooltip.Root>
```

## Preventing Base UI from handling a React event

To prevent Base UI from handling a React event like `onClick`, you can use the `preventBaseUIHandler()` method on the event object:

```tsx title="Prevent Base UI's default behavior"
<NumberField.Input
  onPaste={(event) => {
    event.preventBaseUIHandler();
  }}
/>
```

This lets your handler take over the interaction, and pairs well with [controlled state](#controlling-components-with-state) to tailor a component's behavior to your app.
If the interaction triggers a change event, [canceling it](#canceling-a-base-ui-event) for a specific `reason` is more explicit.

In various cases, native events are used instead of React events, so `preventBaseUIHandler()` has no effect.

## Controlling components with state

Change event handlers enable a component to be controlled with your own external state.

Components are uncontrolled by default, meaning that they manage their own state internally.

```tsx title="Uncontrolled dialog"
<Dialog.Root>
  <Dialog.Trigger /> {/* Opens the dialog when clicked. */}
</Dialog.Root>
```

A component can be made controlled by passing external state to a prop, such as `open` or `value`, and the state's setter to its corresponding change handler, such as `onOpenChange` or `onValueChange`.

For instance, you can open [Dialog](/react/components/dialog) after a timeout, without a trigger:

```tsx title="Controlled dialog"
const [open, setOpen] = React.useState(false);

React.useEffect(() => {
  const timeout = setTimeout(() => {
    setOpen(true);
  }, 1000);
  return () => clearTimeout(timeout);
}, []);

return (
  <Dialog.Root open={open} onOpenChange={setOpen}>
    No trigger is needed in this case.
  </Dialog.Root>
);
```

This also allows you to read the state of the component outside of the root component.

export const metadata = {
  keywords: [
    'Base UI Customization',
    'React eventDetails',
    'Control Base UI State',
    'Cancel Base UI Events',
    'Allow Propagation Tooltip',
    'Customization Handbook',
    'Event Handlers',
    'Controlled Components',
    'Uncontrolled Components',
    'Component Behavior',
    'Event Callbacks',
    'State Management',
    'Component Props',
    'Override Behavior',
  ],
};

<!-- ===== docs/src/app/(docs)/react/handbook/forms/page.mdx ===== -->

# Forms

<Subtitle>A guide to building forms with Base UI components.</Subtitle>
<Meta name="description" content="A guide to building forms with Base UI components." />

Base UI form control components extend the native [constraint validation API](https://html.spec.whatwg.org/multipage/form-control-infrastructure.html#the-constraint-validation-api) so you can build forms for collecting user input or providing control over an interface. They also integrate seamlessly with third-party libraries like [React Hook Form](#react-hook-form) and [TanStack Form](#tanstack-form).

import { DemoBaseUIForm } from './demos/hero';

<DemoBaseUIForm />

## Naming form controls

Form controls must have an accessible name in order to be recognized by assistive technologies. Use the label strategy below for each control type.

### Input controls

Use `<Field.Label>` or a native `<label>` to label the following controls:

- `Input`
- `NumberField`
- `OTPField`
- `PasswordField`
- `Autocomplete`
- `Combobox` (input outside popup)
- `Checkbox`
- `Radio`
- `Switch`

You can implicitly label `<Checkbox>`, `<Radio>` and `<Switch>` components by enclosing them with `<Field.Label>`:

```tsx title="Implicitly labeling a switch"
import { Field } from '@base-ui/react/field';
import { Switch } from '@base-ui/react/switch';

<Field.Root>
  <Field.Label>
    <Switch.Root />
    Developer mode
  </Field.Label>
  <Field.Description>Enables extra tools for web developers</Field.Description>
</Field.Root>;
```

### Trigger-based controls

- `Select`, including a filterable Select: use `<Select.Label>`.
- `Slider`: use `<Slider.Label>`. For multi-thumb sliders, also add an `aria-label` on each
  `<Slider.Thumb>` to distinguish the thumbs.

### Fallback

If no visible label is rendered, provide `aria-label` on the actual form control.

### Describing the control

`<Field.Description>` automatically assigns an accessible description:

```tsx title="Labeling select and slider"
import { Form } from '@base-ui/react/form';
import { Field } from '@base-ui/react/field';
import { Select } from '@base-ui/react/select';
import { Slider } from '@base-ui/react/slider';

<Form>
  <Field.Root>
    <Select.Root>
      <Select.Label>Time zone</Select.Label>
      <Select.Trigger />
    </Select.Root>
    <Field.Description>Used for notifications and reminders</Field.Description>
  </Field.Root>

  <Field.Root>
    <Slider.Root defaultValue={50}>
      <Slider.Label>Zoom level</Slider.Label>
      <Field.Description>Adjust the size of the user interface</Field.Description>
      <Slider.Control>
        <Slider.Track>
          <Slider.Thumb />
        </Slider.Track>
      </Slider.Control>
    </Slider.Root>
  </Field.Root>
</Form>;
```

### Labeling control groups

Compose `<Fieldset>` when labeling a group of controls, such as a range slider with multiple thumbs or a section that combines several inputs. For checkbox and radio groups, keep the group label in `<Fieldset.Legend>` and wrap each option with `<Field.Item>`:

```tsx title="Composing range slider and radio group with fieldset"
import { Form } from '@base-ui/react/form';
import { Field } from '@base-ui/react/field';
import { Fieldset } from '@base-ui/react/fieldset';
import { Radio } from '@base-ui/react/radio';
import { RadioGroup } from '@base-ui/react/radio-group';
import { Slider } from '@base-ui/react/slider';

<Form>
  <Field.Root>
    {/* @highlight-start */}
    <Fieldset.Root render={<Slider.Root defaultValue={[25, 75]} />}>
      <Fieldset.Legend>Price range</Fieldset.Legend>
      {/* @highlight-end */}
      <Slider.Control>
        <Slider.Track>
          <Slider.Thumb index={0} aria-label="Minimum price" />
          <Slider.Thumb index={1} aria-label="Maximum price" />
        </Slider.Track>
      </Slider.Control>
      {/* @highlight */}
    </Fieldset.Root>
  </Field.Root>

  <Field.Root>
    {/* @highlight-start */}
    <Fieldset.Root render={<RadioGroup />}>
      <Fieldset.Legend>Storage type</Fieldset.Legend>
      {/* @highlight-end */}
      <Field.Item>
        <Field.Label>
          <Radio.Root value="ssd" />
          SSD
        </Field.Label>
      </Field.Item>
      <Field.Item>
        <Field.Label>
          <Radio.Root value="hdd" />
          HDD
        </Field.Label>
      </Field.Item>
      {/* @highlight */}
    </Fieldset.Root>
  </Field.Root>
</Form>;
```

`<Field.Item>` should enclose each checkbox or radio option so every control has its own label and description:

```tsx title="Explicitly labeling checkboxes in a checkbox group"
import { Form } from '@base-ui/react/form';
import { Field } from '@base-ui/react/field';
import { Fieldset } from '@base-ui/react/fieldset';
import { Checkbox } from '@base-ui/react/checkbox';
import { CheckboxGroup } from '@base-ui/react/checkbox-group';

<Field.Root>
  <Fieldset.Root render={<CheckboxGroup />}>
    <Fieldset.Legend>Backup schedule</Fieldset.Legend>
    {/* @highlight */}
    <Field.Item>
      <Checkbox.Root value="daily" />
      <Field.Label>Daily</Field.Label>
      <Field.Description>Daily at 00:00</Field.Description>
      {/* @highlight-start */}
    </Field.Item>
    <Field.Item>
      {/* @highlight-end */}
      <Checkbox.Root value="monthly" />
      <Field.Label>Monthly</Field.Label>
      <Field.Description>On the 5th of every month at 23:59</Field.Description>
      {/* @highlight */}
    </Field.Item>
  </Fieldset.Root>
</Field.Root>;
```

## Building form fields

Pass the `name` prop to `<Field.Root>` to include the wrapped control's value when a parent form is submitted:

```tsx title="Assigning field name to combobox"
import { Form } from '@base-ui/react/form';
import { Field } from '@base-ui/react/field';
import { Combobox } from '@base-ui/react/combobox';

<Form>
  {/* @highlight-start */}
  {/* @highlight-text "name" */}
  <Field.Root name="country">
    {/* @highlight-end */}
    <Field.Label>Country of residence</Field.Label>
    <Combobox.Root />
  </Field.Root>
</Form>;
```

## Submitting data

You can take over form submission using the native `onSubmit`, or custom `onFormSubmit` props:

```tsx title="Native submission using onSubmit"
import { Form } from '@base-ui/react/form';

<Form
  // @highlight-start
  onSubmit={async (event) => {
    // Prevent the browser's default full-page refresh
    event.preventDefault();
    // Create a FormData object
    const formData = new FormData(event.currentTarget);
    // Send the FormData instance in a fetch request
    // @highlight-end
    await fetch('https://api.example.com', {
      method: 'POST',
      body: formData,
    });
  }}
/>;
```

When using `onFormSubmit`, you receive form values as a JavaScript object, with `eventDetails` provided as a second argument. Additionally, `preventDefault()` is automatically called on the native submit event:

```tsx title="Submission using onFormSubmit"
import { Form } from '@base-ui/react/form';

<Form
  // @highlight-start
  onFormSubmit={async (formValues) => {
    const payload = {
      product_id: formValues.id,
      order_quantity: formValues.quantity,
    };
    await fetch('https://api.example.com', {
      // @highlight-end
      method: 'POST',
      body: JSON.stringify(payload),
    });
  }}
/>;
```

## Constraint validation

Base UI form components support native HTML validation attributes for many validation rules:

- `required` specifies a required field.
- `minLength` and `maxLength` specify a valid length for text fields.
- `pattern` specifies a regular expression that the field value must match.
- `step` specifies an increment that numeric field values must be an integral multiple of.

```tsx title="Defining constraint validation on a text field"
import { Field } from '@base-ui/react/field';

<Field.Root name="website">
  <Field.Control type="url" required pattern="https?://.*" />
  <Field.Error />
</Field.Root>;
```

Base UI form components use a hidden input to participate in native form submission and validation.
To anchor the hidden input near a control so the native validation bubble points to the correct area, ensure the component has been given a `name`, and wrap controls in a relatively positioned container for best results.

```tsx title="Positioning hidden inputs"
import { Field } from '@base-ui/react/field';
import { Select } from '@base-ui/react/select';

<Field.Root name="apple">
  <Select.Root>
    <Select.Label>Apple</Select.Label>
    <div className="relative">
      <Select.Trigger />
    </div>
  </Select.Root>
</Field.Root>;
```

## Custom validation

You can add custom validation logic by passing a synchronous or asynchronous validation function to the `validate` prop, which runs after native validations have passed.

Use the `validationMode` prop to configure when validation is performed:

- `onSubmit` (default) validates all fields when the containing `<Form>` is submitted, afterwards invalid fields revalidate when their value changes.
- `onBlur` validates the field when focus moves away.
- `onChange` validates the field when the value changes, for example, after each keypress in a text field or when a checkbox is checked or unchecked.

`validationDebounceTime` can be used to debounce the function in use cases such as asynchronous requests or text fields that validate `onChange`.

```tsx title="Text input using custom asynchronous validation"
import { Field } from '@base-ui/react/field';

<Field.Root
  name="username"
  {/* @highlight-start */}
  validationMode="onChange"
  validationDebounceTime={300}
  validate={async (value) => {
  // @highlight-end
    if (value === 'admin') {
      /* return an error message when invalid */
      return 'Reserved for system use.';
    }

    const result = await fetch(
      {/* prettier-ignore */},
      /* check the availability of a username from an external API */
    );

    if (!result) {
      return `${value} is unavailable.`;
    }

    /* return `null` when valid */
    return null;
  }}
>
  <Field.Control required minLength={3} />
  <Field.Error />
</Field.Root>;
```

## Server-side validation

You can pass errors returned by (post-submission) server-side validation to the `errors` prop, which will be merged into the client-side field state for display.

This should be an object with field names as keys, and an error string or array of strings as the value. Once a field's value changes, any corresponding error in `errors` will be cleared from the field state.

```tsx title="Displaying errors returned by server-side validation"
import { Form } from '@base-ui/react/form';
import { Field } from '@base-ui/react/field';

async function submitToServer(/* payload */) {
  return {
    errors: { {// @highlight-text "errors"
      promoCode: 'This promo code has expired',
    },
  };
}

const [errors, setErrors] = React.useState(); // @highlight-text "errors"

<Form
  errors={errors} { // @highlight-text "errors"
  onSubmit={async (event) => {
    event.preventDefault();
    const response = await submitToServer(/* data */);
    setErrors(response.errors); // @highlight-text "errors"
  }}
>
  <Field.Root name="promoCode" />
</Form>;
```

When using [Server Functions with Form Actions](https://react.dev/reference/rsc/server-functions#server-functions-with-use-action-state) you can return server-side errors from `useActionState` to the `errors` prop. A demo is available [here](/react/components/form#submit-with-a-server-function).

```tsx title="Returning errors from useActionState"
// app/form.tsx
/* prettier-ignore */
'use client';
import { Form } from '@base-ui/react/form';
import { Field } from '@base-ui/react/field';
import { login } from './actions';

// @highlight-text "state" "formAction"
const [state, formAction, loading] = React.useActionState(login, {});

// @highlight-text "state" "errors" "formAction"
<Form action={formAction} errors={state.errors}>
  <Field.Root name="password">
    <Field.Control />
    <Field.Error />
  </Field.Root>
</Form>;

// app/actions.ts
/* prettier-ignore */
'use server';
export async function login(formData: FormData) {
  const result = authenticateUser(formData);

  if (!result.success) {
    return {
      // @highlight-text "errors"
      errors: {
        password: 'Invalid username or password',
      },
    };
  }
  /* redirect on the server on success */
}
```

## Displaying errors

Use `<Field.Error>` without `children` to automatically display the field's native error message when invalid. The `match` prop can be used to customize the message based on the validity state, and manage internationalization from your application logic:

```tsx title="Customizing error message for a required field"
<Field.Error match="valueMissing">You must create a username</Field.Error>
```

## React Hook Form

[React Hook Form](https://react-hook-form.com) is a popular library that you can integrate with Base UI to externally manage form and field state for your existing components.

import { DemoReactHookForm } from './demos/react-hook-form';

<DemoReactHookForm />

### Initialize the form

Initialize the form with the `useForm` hook, assigning the initial value of each field by their name in the `defaultValues` parameter:

```tsx title="Initialize a form instance"
import { useForm } from 'react-hook-form';

const { control, handleSubmit } = useForm<FormValues>({
  defaultValues: {
    username: '',
    email: '',
  },
});
```

### Integrate components

Use the `<Controller>` component to integrate with any `<Field>` component, forwarding the `name`, `field`, and `fieldState` render props to the appropriate part:

```tsx title="Integrating the controller component with Base UI field"
import { useForm, Controller } from "react-hook-form";
import { Field } from '@base-ui/react/field';

const { control, handleSubmit} = useForm({
  defaultValues: {
    username: '',
  }
})

<Controller
  {/* @highlight-start */}
  name="username"
  control={control}
  render={({
    // @highlight-text "ref" "value" "onBlur" "onChange"
    field: { name, ref, value, onBlur, onChange },
    // @highlight-text "invalid" "isTouched" "isDirty" "error"
    fieldState: { invalid, isTouched, isDirty, error },
  }) => (
    {/* @highlight-text "invalid" "isTouched" "isDirty" */}
    <Field.Root name={name} invalid={invalid} touched={isTouched} dirty={isDirty}>
    {/* @highlight-end */}
      <Field.Label>Username</Field.Label>
      <Field.Description>
        May appear where you contribute or are mentioned. You can remove it at any time.
      </Field.Description>
      {/* @highlight-start */}
      <Field.Control
        placeholder="e.g. alice132"
        value={value} {/* @highlight-text "value" */}
        onBlur={onBlur} {/* @highlight-text "onBlur" */}
        onValueChange={onChange} {/* @highlight-text "onChange" */}
        ref={ref} {/* @highlight-text "ref" */}
      />
      {/* @highlight-end */}
      <Field.Error match={!!error}> {/* @highlight-text "error" */}
        {error?.message} {/* @highlight-text "error" */}
      </Field.Error>
    </Field.Root>
  )}
/>
```

For React Hook Form to focus invalid fields when performing validation, you must ensure that any wrapping components forward the `ref` to the underlying Base UI component. You can typically accomplish this using the `inputRef` prop, or directly as the `ref` for components that render an input element like `<NumberField.Input>`.

### Field validation

Specify `rules` on the `<Controller>` in the same format as [`register`](https://react-hook-form.com/docs/useform/register) options, and use the `match` prop to delegate control of the error rendering:

```tsx title="Defining validation rules and displaying errors"
import { Controller } from "react-hook-form";
import { Field } from '@base-ui/react/field';

<Controller
  {/* @highlight-start */}
  name="username"
  control={control}
  rules={{
    required: 'This is a required field',
    minLength: { value: 2, message: 'Too short' },
    validate: (value) => {
      if (/* custom logic */) {
        return 'Invalid'
      }
      return null;
    },
    {/* @highlight-end */}
  }}
  render={({
    field: { name, ref, value, onBlur, onChange },
    fieldState: { invalid, isTouched, isDirty, error },
  }) => (
    <Field.Root name={name} invalid={invalid} touched={isTouched} dirty={isDirty}>
      <Field.Label>Username</Field.Label>
      <Field.Description>
        May appear where you contribute or are mentioned. You can remove it at any time.
      </Field.Description>
      <Field.Control
        placeholder="e.g. alice132"
        value={value}
        onBlur={onBlur}
        onValueChange={onChange}
        ref={ref}
      />
      {/* @highlight-start */}
      <Field.Error match={!!error}>
        {error?.message}
      </Field.Error>
      {/* @highlight-end */}
    </Field.Root>
  )}
/>
```

### Submitting data

Wrap your submit handler function with `handleSubmit` to receive the form values as a JavaScript object for further handling:

```tsx title="Form submission handler"
import { useForm } from 'react-hook-form';
import { Form } from '@base-ui/react/form';

interface FormValues {
  username: string;
  email: string;
}

const { handleSubmit } = useForm<FormValues>();

async function submitForm(data: FormValues) {
  // transform the object and/or submit it to a server
  await fetch(/* ... */);
}

<Form onSubmit={handleSubmit(submitForm)} />;
```

## TanStack Form

[TanStack Form](https://tanstack.com/form/latest/docs/overview) is a form library with a function-based API for orchestrating validations that can also be integrated with Base UI.

import { DemoTanstackForm } from './demos/tanstack-form';

<DemoTanstackForm />

### Initialize the form

Create a form instance with the `useForm` hook, assigning the initial value of each field by their name in the `defaultValues` parameter:

```tsx title="Initialize a form instance"
import { useForm } from '@tanstack/react-form';

interface FormValues {
  username: string;
  email: string;
}

const defaultValues: FormValues = {
  username: '',
  email: '',
};

{/* @highlight-start */}
/* useForm returns a form instance */
const form = useForm<FormValues>({
{/* @highlight-end */}
  defaultValues,
});
```

### Integrate components

Use the `<form.Field>` component from the form instance to integrate with Base UI components using the `children` prop, forwarding the various `field` render props to the appropriate part:

```tsx title="Integrating TanStack Form with Base UI components"
import { useForm } from '@tanstack/react-form';
import { Field } from '@base-ui/react/field';

const form = useForm(/* defaultValues, other parameters */)

<form>
  {/* @highlight-start */}
  <form.Field
    name="username"
    children={(field) => (
    // @highlight-end
      <Field.Root
        {/* @highlight-start */}
        name={field.name} {/* @highlight-text "field.name" */}
        invalid={!field.state.meta.isValid} {/* @highlight-text "isValid" */}
        dirty={field.state.meta.isDirty} {/* @highlight-text "isDirty" */}
        touched={field.state.meta.isTouched} {/* @highlight-text "isTouched" */}
        {/* @highlight-end */}
      >
        <Field.Label>Username</Field.Label>
        <Field.Control
          {/* @highlight-start */}
          value={field.state.value} {/* @highlight-text "value" */}
          onValueChange={field.handleChange} {/* @highlight-text "handleChange" */}
          onBlur={field.handleBlur} {/* @highlight-text "handleBlur" */}
          {/* @highlight-end */}
          placeholder="e.g. bob276"
        />

        {/* @highlight-start */}
        <Field.Error match={!field.state.meta.isValid}> {/* @highlight-text "isValid" */}
        {/* @highlight-end */}
          {field.state.meta.errors.join(',')}
        </Field.Error>
      </Field.Root>
    )}
  />
</form>
```

The Base UI `<Form>` component is not needed when using TanStack Form.

### Form validation

To configure a native `<form>`-like validation strategy:

1. Use the additional `revalidateLogic` hook and pass it to `useForm`.
2. Pass a validation function to the `validators.onDynamic` prop on `<form.Field>` that returns an error object with keys corresponding to the field `name`s.

This validates all fields when the first submission is attempted, and revalidates any invalid fields when their values change again.

```tsx title="Form-level validators"
import { useForm, revalidateLogic } from '@tanstack/react-form'; // @highlight-text "revalidateLogic"

const form = useForm({
  defaultValues: {
    username: '',
    email: '',
  },
  {/* @highlight-start */}
  validationLogic: revalidateLogic({ {/* @highlight-text "revalidateLogic" */}
  {/* @highlight-end */}
    mode: 'submit',
    modeAfterSubmission: 'change',
  }),
  validators: {
    // @highlight-start
    onDynamic: ({ value: formValues }) => { // @highlight-text "onDynamic"
    // @highlight-end
      const errors = {};

      if (!formValues.username) {
        errors.username = 'Username is required.';
      } else if (formValues.username.length < 3) {
        errors.username = 'At least 3 characters.';
      }

      if (!formValues.email) {
        errors.email = 'Email is required.';
      } else if (!isValidEmail(formValues.email)) {
        errors.email = 'Invalid email address.';
      }

      return { form: errors, fields: errors };
    },
  },
});
```

### Field validation

You can pass additional validator functions to individual `<form.Field>` components to add validations on top of the form-level validators:

```tsx title="Field-level validators"
import { Field } from '@base-ui/react/field';
import { useForm } from '@tanstack/react-form';

const form = useForm();

<form.Field
  name="username"
  {/* @highlight-start */}
  validators={{
    onChangeAsync: async ({ value: username }) => {
      const result = await fetch(
        /* check the availability of a username from an external API */
      );

      return result.success ? undefined : `${username} is not available.`
    }
  }}
  {/* @highlight-end */}
  children={(field) => (
    <Field.Root name={field.name} /* forward the field props */ />
  )}
>
```

### Submitting data

To submit the form:

1. Pass a submit handler function to the `onSubmit` parameter of `useForm`.
2. Call `form.handleSubmit()` from an event handler such as form `onSubmit` or `onClick` on a button.

```tsx title="Form submission handler"
import { useForm } from '@tanstack/react-form';

const form = useForm({
  // @highlight-start
  onSubmit: async ({ value: formValues }) => {
    /* prettier-ignore */
    await fetch(/* POST the `formValues` to an external API */);
  },
  {/* @highlight-end */}
});

<form
  onSubmit={(event) => {
    event.preventDefault();
    // @highlight-start
    form.handleSubmit(); // @highlight-text "form.handleSubmit()"
    // @highlight-end
  }}
>
  {/* form fields */}
  {/* @highlight-start */}
  <button type="submit">Submit</button>
  {/* @highlight-end */}
</form>;
```

export const metadata = {
  keywords: [
    'Base UI Forms',
    'React Accessible Forms',
    'Field Validation Handbook',
    'React Hook Form Integration',
    'TanStack Form Guide',
    'Constraint Validation API',
    'Handbook Forms',
    'Form State',
    'Form Library',
    'Form Handling',
    'Input Validation',
    'Error Messages',
    'Form Submission',
    'Accessible Forms',
    'ARIA Forms',
  ],
};
