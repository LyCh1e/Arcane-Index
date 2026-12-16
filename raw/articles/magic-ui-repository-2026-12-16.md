---
source_url: https://github.com/magicuidesign/magicui
fetched: 2026-12-16
commit: 6874efdc42dec5d5d52005743abc69bf0e8c9fe7
license: MIT
---

<!-- ===== README.md ===== -->

<img alt="Magic UI - UI Library for Design Engineers" src="https://cdn.magicui.design/bento-grid.gif" width="100%">
<h3 align="center">Magic UI</h3>
<p align="center">
    UI Library for Design Engineers
</p>
<div align="center">
  <a href="https://github.com/magicuidesign/magicui/stargazers"><img alt="GitHub Repo stars" src="https://img.shields.io/github/stars/magicuidesign/magicui"></a>
  <a href="https://twitter.com/magicuidesign"><img alt="Twitter Follow" src="https://img.shields.io/twitter/follow/magicuidesign"></a>
  <a href="https://github.com/magicuidesign/magicui/blob/main/LICENSE.md"><img alt="License" src="https://img.shields.io/badge/License-MIT-yellow.svg"></a>
  <a href="https://discord.com/invite/87p2vpsat5"><img alt="Discord" src="https://img.shields.io/discord/1151315619246002176"></a>
  
</div>

## Documentation

Visit https://magicui.design/docs to view the documentation.

## Contributing

Visit our [contributing guide](https://github.com/magicuidesign/magicui/blob/main/CONTRIBUTING.md) to learn how to contribute. It only takes ~5 minutes to add your own!

## Community

Have questions, comments or feedback? [Join our discord](http://magicui.design/discord).

## Authors

<a href="https://github.com/magicuidesign/magicui/graphs/contributors">
  <img src="https://contrib.rocks/image?repo=magicuidesign/magicui" />
</a>

## Stats

![Alt](https://repobeats.axiom.co/api/embed/38b63c4514a8a4cd7d1307985af2889c78d67bcc.svg "Repobeats analytics image")

## Star History

[![Star History Chart](https://api.star-history.com/svg?repos=magicuidesign/magicui&type=Date)](https://www.star-history.com/#magicuidesign/magicui&Date)

## License

Licensed under the [MIT license](https://github.com/magicuidesign/magicui/blob/main/LICENSE.md).

<!-- ===== apps/www/content/docs/installation/index.mdx ===== -->

---
title: Installation
description: How to install dependencies and structure your app.
date: 2024-09-16
---

<Callout>

**Note:** We have the exact same installation process as [shadcn/ui](https://ui.shadcn.com/docs/installation/).

</Callout>

<Steps>

### Create project

Run the `init` command to create a new Next.js project or to setup an existing one:

```bash
npx shadcn@latest init
```

### Add components

You can now start adding components to your project.

```bash
npx shadcn@latest add @magicui/globe
```

### Import component

The command above will add the `Globe` component to your project. You can then import it like this:

```tsx {1,6} showLineNumbers
import { Globe } from "@/components/ui/globe"

export default function Home() {
  return <Globe />
}
```

</Steps>

<!-- ===== apps/www/content/docs/mcp.mdx ===== -->

---
title: Magic UI MCP Server
description: Learn how to use the Model Context Protocol with Magic UI.
date: 2025-04-16
---

Magic UI now has an official MCP server 🎉.

[MCP](https://modelcontextprotocol.com/) is an open protocol that standardizes how applications provide context to LLMs.

This is useful for Magic UI because you can now give your AI-assisted IDE direct access to all Magic UI components so that it can generate code with minimal errors.

<Tabs defaultValue="cli">

<TabsList>
  <TabsTrigger value="cli">CLI</TabsTrigger>
  <TabsTrigger value="manual">Manual</TabsTrigger>
</TabsList>

<TabsContent value="cli">

<Steps>

<Step>Installation</Step>

<Tabs defaultValue="cursor">
  <TabsList>
    <TabsTrigger value="cursor">Cursor</TabsTrigger>
    <TabsTrigger value="windsurf">Windsurf</TabsTrigger>
    <TabsTrigger value="claude">Claude</TabsTrigger>
    <TabsTrigger value="cline">Cline</TabsTrigger>
    <TabsTrigger value="roo-cline">Roo-Cline</TabsTrigger>
    <TabsTrigger value="antigravity">Antigravity</TabsTrigger>
  </TabsList>
  <TabsContent value="cursor">

    ```bash
    npx @magicuidesign/cli@latest install cursor
    ```

  </TabsContent>
  <TabsContent value="windsurf">
  
    ```bash
    npx @magicuidesign/cli@latest install windsurf
    ```

  </TabsContent>
  <TabsContent value="claude">

    ```bash
    npx @magicuidesign/cli@latest install claude
    ```

  </TabsContent>
  <TabsContent value="cline">

    ```bash
    npx @magicuidesign/cli@latest install cline
    ```

  </TabsContent>
  <TabsContent value="roo-cline">
  
    ```bash
    npx @magicuidesign/cli@latest install roo-cline
    ```

  </TabsContent>
  <TabsContent value="antigravity">

    ```bash
    npx @magicuidesign/cli@latest install antigravity
    ```

  </TabsContent>
</Tabs>

<Step>Restart your IDE</Step>

</Steps>

</TabsContent>
<TabsContent value="manual">

<Steps>

<Step>Add the following to your MCP config file:</Step>

```json
{
  "mcpServers": {
    "magicuidesign-mcp": {
      "command": "npx",
      "args": ["-y", "@magicuidesign/mcp@latest"]
    }
  }
}
```

<Step>Restart your IDE</Step>

</Steps>

</TabsContent>

</Tabs>

## Use the shadcn MCP server

You can also use the [shadcn MCP server](https://ui.shadcn.com/docs/mcp) with the Magic UI registry.

<Steps>

<Step>Add the `@magicui` registry to your `components.json`:</Step>

```json
{
  "registries": {
    "@magicui": "https://magicui.design/r/{name}.json"
  }
}
```

<Step>Add the following to your MCP config file (Claude Code, Cursor):</Step>

For other clients, see the [shadcn MCP configuration](https://ui.shadcn.com/docs/mcp#configuration).

```json
{
  "mcpServers": {
    "shadcn": {
      "command": "npx",
      "args": ["shadcn@latest", "mcp"]
    }
  }
}
```

<Step>Restart your IDE</Step>

</Steps>

## Usage

You can now ask your IDE to use any Magic UI component. Here are some examples:

- "Add a blur fade text animation"
- "Add a grid background"
- "Add a vertical marquee of logos"

<!-- ===== apps/www/public/llms.txt ===== -->

# Magic UI

> Beautifully designed landing page components built with React & Tailwind CSS.

This file provides LLM-friendly entry points to documentation and examples.

## Components

- [Android](https://magicui.design/docs/components/android): A mockup of an Android device.
- [Animated Beam](https://magicui.design/docs/components/animated-beam): An animated beam of light which travels along a path. Useful for showcasing the integration features of a website.
- [Animated Circular Progress Bar](https://magicui.design/docs/components/animated-circular-progress-bar): Animated Circular Progress Bar is a component that displays a circular gauge with a percentage value.
- [Animated Gradient Text](https://magicui.design/docs/components/animated-gradient-text): An animated gradient background which transitions between colors for text.
- [Animated Grid Pattern](https://magicui.design/docs/components/animated-grid-pattern): A animated background grid pattern made with SVGs, fully customizable using Tailwind CSS.
- [Animated List](https://magicui.design/docs/components/animated-list): A list that animates each item in sequence with a delay. Used to showcase notifications or events on your landing page.
- [Animated Shiny Text](https://magicui.design/docs/components/animated-shiny-text): A light glare effect which pans across text making it appear as if it is shimmering.
- [Theme Toggler](https://magicui.design/docs/components/animated-theme-toggler): Theme toggle with View Transitions and animated clip-path masks (circle, polygons, star), optional viewport-centered origin.
- [Aurora Text](https://magicui.design/docs/components/aurora-text): A beautiful aurora text effect
- [Avatar Circles](https://magicui.design/docs/components/avatar-circles): Overlapping circles of avatars.
- [Backlight](https://magicui.design/docs/components/backlight): A backlight glow effect for videos, images, and SVGs.
- [Bento Grid](https://magicui.design/docs/components/bento-grid): Bento grid is a layout used to showcase the features of a product in a simple and elegant way.
- [Blur Fade](https://magicui.design/docs/components/blur-fade): Blur fade in and out animation. Used to smoothly fade in and out content.
- [Border Beam](https://magicui.design/docs/components/border-beam): An animated beam of light which travels along the border of its container.
- [Client Tweet Card](https://magicui.design/docs/components/client-tweet-card): A client-side version of the tweet card that displays a tweet with the author's name, handle, and profile picture.
- [Code Comparison](https://magicui.design/docs/components/code-comparison): A component which compares two code snippets.
- [Comic Text](https://magicui.design/docs/components/comic-text): Comic text animation
- [Confetti](https://magicui.design/docs/components/confetti): Confetti animations are best used to delight your users when something special happens
- [Cool Mode](https://magicui.design/docs/components/cool-mode): Cool mode effect for buttons, links, and other DOMs
- [Dia Text Reveal](https://magicui.design/docs/components/dia-text-reveal): A horizontal color band sweeps across text, revealing a gradient shine before settling on the base color.
- [Dither](https://magicui.design/docs/components/dither): An animated WebGL2 layer of Bayer-dithered square dots that fills its parent. Pick one of 17 patterns, dither an image or a video, or write your own GLSL field. Set `colors` to one color or a list of stops, and `interactive` to brighten the dots under the pointer.
- [Dock](https://magicui.design/docs/components/dock): An implementation of the MacOS dock using react + tailwindcss + motion
- [Dot Pattern](https://magicui.design/docs/components/dot-pattern): A background dot pattern made with SVGs, fully customizable using Tailwind CSS.
- [Dotted Map](https://magicui.design/docs/components/dotted-map): A component with a dotted map.
- [File Tree](https://magicui.design/docs/components/file-tree): A component used to showcase the folder and file structure of a directory.
- [Flickering Grid](https://magicui.design/docs/components/flickering-grid): A flickering grid background made with SVGs, fully customizable using Tailwind CSS.
- [Floating 3D Particles](https://magicui.design/docs/components/floating-3d-particles): A canvas-based pseudo-3D particle field with perspective projection, continuous rotation and buoyant drift.
- [Glare Hover](https://magicui.design/docs/components/glare-hover): A diagonal glare on hover using a ::before gradient and CSS variables (angle, size, duration, color).
- [Globe](https://magicui.design/docs/components/globe): An autorotating, interactive, and highly performant globe made using WebGL.
- [Glyph Matrix](https://magicui.design/docs/components/glyph-matrix): An animated grid of subtly shifting glyphs with fade effect and theme support.
- [Grid Pattern](https://magicui.design/docs/components/grid-pattern): A background grid pattern made with SVGs, fully customizable using Tailwind CSS.
- [Hero Video Dialog](https://magicui.design/docs/components/hero-video-dialog): A hero video dialog component.
- [Hexagon Pattern](https://magicui.design/docs/components/hexagon-pattern): A background hexagon pattern made with SVGs, fully customizable using Tailwind CSS.
- [Highlighter](https://magicui.design/docs/components/highlighter): A text highlighter that mimics the effect of a human-drawn marker stroke.
- [Hyper Text](https://magicui.design/docs/components/hyper-text): A text animation that scrambles letters before revealing the final text.
- [Icon Cloud](https://magicui.design/docs/components/icon-cloud): An interactive 3D tag cloud component
- [Interactive Grid Pattern](https://magicui.design/docs/components/interactive-grid-pattern): A interactive background grid pattern made with SVGs, fully customizable using Tailwind CSS.
- [interactive-hover-button](https://magicui.design/docs/components/interactive-hover-button): The interactive-hover-button component.
- [iPhone](https://magicui.design/docs/components/iphone): A mockup of the iPhone
- [Kinetic Text](https://magicui.design/docs/components/kinetic-text): A text component that animates font weight of characters on hover.
- [Lens](https://magicui.design/docs/components/lens): A interactive component that enables zooming into images, videos and other elements.
- [Light Rays](https://magicui.design/docs/components/light-rays): A component with animated light rays which shine down from above.
- [Line Shadow Text](https://magicui.design/docs/components/line-shadow-text): A text component with a moving line shadow.
- [Magic Card](https://magicui.design/docs/components/magic-card): A spotlight effect that follows your mouse cursor and highlights borders on hover.
- [Marquee](https://magicui.design/docs/components/marquee): An infinite scrolling component that can be used to display text, images, or videos.
- [Meteors](https://magicui.design/docs/components/meteors): A meteor shower effect.
- [Morphing Text](https://magicui.design/docs/components/morphing-text): A dynamic text morphing component for Magic UI.
- [Neon Gradient Card](https://magicui.design/docs/components/neon-gradient-card): A beautiful neon card effect
- [Noise Texture](https://magicui.design/docs/components/noise-texture): An SVG fractal noise layer using feTurbulence, desaturation, and contrast controls for subtle texture overlays.
- [Number Ticker](https://magicui.design/docs/components/number-ticker): Animate numbers to count up or down to a target number
- [Orbiting Circles](https://magicui.design/docs/components/orbiting-circles): A collection of circles which move in orbit along a circular path
- [Particles](https://magicui.design/docs/components/particles): Particles are a fun way to add some visual flair to your website. They can be used to create a sense of depth, movement, and interactivity.
- [Pixel Image](https://magicui.design/docs/components/pixel-image): A component that displays an image with a pixelated effect, creating a retro aesthetic.
- [Pointer](https://magicui.design/docs/components/pointer): A component that displays a pointer when hovering over an element
- [Progressive Blur](https://magicui.design/docs/components/progressive-blur): The Progressive Blur component adds a smooth blur gradient effect to scrollable content, indicating more content below or above.
- [Pulsating Button](https://magicui.design/docs/components/pulsating-button): An animated pulsating button useful for capturing attention of users.
- [Rainbow Button](https://magicui.design/docs/components/rainbow-button): An animated button with a rainbow effect.
- [Retro Grid](https://magicui.design/docs/components/retro-grid): An animated scrolling retro grid effect
- [Ripple](https://magicui.design/docs/components/ripple): An animated ripple effect typically used behind elements to emphasize them.
- [Ripple Button](https://magicui.design/docs/components/ripple-button): An animated button with ripple useful for user engagement.
- [Safari](https://magicui.design/docs/components/safari): A safari browser mockup to showcase your website.
- [Scroll Based Velocity](https://magicui.design/docs/components/scroll-based-velocity): Scrolling text whose speed changes based on scroll speed
- [Scroll Progress](https://magicui.design/docs/components/scroll-progress): Animated Scroll Progress for your pages
- [Shimmer Button](https://magicui.design/docs/components/shimmer-button): A button with a shimmering light which travels around the perimeter.
- [Shine Border](https://magicui.design/docs/components/shine-border): Shine border is an animated background border effect.
- [Shiny Button](https://magicui.design/docs/components/shiny-button): A shiny button component with dynamic styles in the dark mode or light mode.
- [smooth-cursor](https://magicui.design/docs/components/smooth-cursor): A customizable, physics-based smooth cursor animation component with spring animations and rotation effects
- [Sparkles Text](https://magicui.design/docs/components/sparkles-text): A dynamic text that generates continuous sparkles with smooth transitions, perfect for highlighting text with animated stars.
- [Spinning Text](https://magicui.design/docs/components/spinning-text): The Spinning Text component animates text in a circular motion with customizable speed, direction, color, and transitions for dynamic and engaging effects.
- [Striped Pattern](https://magicui.design/docs/components/striped-pattern): A background striped pattern made with SVGs, fully customizable using Tailwind CSS.
- [Terminal](https://magicui.design/docs/components/terminal): A terminal component
- [Text 3D Flip](https://magicui.design/docs/components/text-3d-flip): A text effect that flips each letter in 3D with a staggered animation on hover.
- [Text Animate](https://magicui.design/docs/components/text-animate): A text animation component that animates text using a variety of different animations.
- [Text Reveal](https://magicui.design/docs/components/text-reveal): Fade in text as you scroll down the page.
- [Tweet Card](https://magicui.design/docs/components/tweet-card): A card that displays a tweet with the author's name, handle, and profile picture.
- [Typing Animation](https://magicui.design/docs/components/typing-animation): Characters appearing in typed animation
- [Video Text](https://magicui.design/docs/components/video-text): A component that displays text with a video playing in the background.
- [Warp Background](https://magicui.design/docs/components/warp-background): A card with a time warping background effect.
- [Word Rotate](https://magicui.design/docs/components/word-rotate): A vertical rotation of words

## Examples

- [Magic Card Demo](https://github.com/magicuidesign/magicui/blob/main/apps/www/registry/example/magic-card-demo.tsx): Example usage
- [Magic Card Demo 2](https://github.com/magicuidesign/magicui/blob/main/apps/www/registry/example/magic-card-demo2.tsx): Example usage
- [Android Demo](https://github.com/magicuidesign/magicui/blob/main/apps/www/registry/example/android-demo.tsx): Example usage
- [Android Demo 2](https://github.com/magicuidesign/magicui/blob/main/apps/www/registry/example/android-demo-2.tsx): Example usage
- [Android Demo 3](https://github.com/magicuidesign/magicui/blob/main/apps/www/registry/example/android-demo-3.tsx): Example usage
- [Warp Background Demo](https://github.com/magicuidesign/magicui/blob/main/apps/www/registry/example/warp-background-demo.tsx): Example usage
- [Line Shadow Text Demo](https://github.com/magicuidesign/magicui/blob/main/apps/www/registry/example/line-shadow-text-demo.tsx): Example usage
- [Aurora Text Demo](https://github.com/magicuidesign/magicui/blob/main/apps/www/registry/example/aurora-text-demo.tsx): Example usage
- [Morphing Text Demo](https://github.com/magicuidesign/magicui/blob/main/apps/www/registry/example/morphing-text-demo.tsx): Example usage
- [Scroll Progress Demo](https://github.com/magicuidesign/magicui/blob/main/apps/www/registry/example/scroll-progress-demo.tsx): Example usage
- [Lens Demo](https://github.com/magicuidesign/magicui/blob/main/apps/www/registry/example/lens-demo.tsx): Example usage
- [Lens Demo 2](https://github.com/magicuidesign/magicui/blob/main/apps/www/registry/example/lens-demo-2.tsx): Example usage
- [Lens Demo 3](https://github.com/magicuidesign/magicui/blob/main/apps/www/registry/example/lens-demo-3.tsx): Example usage
- [Pointer Demo 1](https://github.com/magicuidesign/magicui/blob/main/apps/www/registry/example/pointer-demo-1.tsx): Example usage
- [smooth-cursor-demo](https://github.com/magicuidesign/magicui/blob/main/apps/www/registry/example/smooth-cursor-demo.tsx): Example usage
- [Progressive Blur Demo](https://github.com/magicuidesign/magicui/blob/main/apps/www/registry/example/progressive-blur-demo.tsx): Example usage
- [Neon Gradient Card Demo](https://github.com/magicuidesign/magicui/blob/main/apps/www/registry/example/neon-gradient-card-demo.tsx): Example usage
- [Noise Texture Demo](https://github.com/magicuidesign/magicui/blob/main/apps/www/registry/example/noise-texture-demo.tsx): Example usage
- [Noise Texture Demo (newsletter card)](https://github.com/magicuidesign/magicui/blob/main/apps/www/registry/example/noise-texture-demo-2.tsx): Example usage
- [Noise Texture Demo (button)](https://github.com/magicuidesign/magicui/blob/main/apps/www/registry/example/noise-texture-demo-3.tsx): Example usage
- [Noise Texture Demo (input)](https://github.com/magicuidesign/magicui/blob/main/apps/www/registry/example/noise-texture-demo-4.tsx): Example usage
- [Meteors Demo](https://github.com/magicuidesign/magicui/blob/main/apps/www/registry/example/meteors-demo.tsx): Example usage
- [Grid Pattern Demo](https://github.com/magicuidesign/magicui/blob/main/apps/www/registry/example/grid-pattern-demo.tsx): Example usage
- [Striped Pattern Demo](https://github.com/magicuidesign/magicui/blob/main/apps/www/registry/example/striped-pattern-demo.tsx): Example usage
- [Striped Pattern (Dashed)](https://github.com/magicuidesign/magicui/blob/main/apps/www/registry/example/striped-pattern-dashed.tsx): Example usage
- [Striped Pattern (Right)](https://github.com/magicuidesign/magicui/blob/main/apps/www/registry/example/striped-pattern-right.tsx): Example usage
- [Grid Pattern Linear Gradient](https://github.com/magicuidesign/magicui/blob/main/apps/www/registry/example/grid-pattern-linear-gradient.tsx): Example usage
- [Grid Pattern Dashed](https://github.com/magicuidesign/magicui/blob/main/apps/www/registry/example/grid-pattern-dashed.tsx): Example usage
- [Hexagon Pattern Demo](https://github.com/magicuidesign/magicui/blob/main/apps/www/registry/example/hexagon-pattern-demo.tsx): Example usage
- [Hexagon Pattern Linear Gradient](https://github.com/magicuidesign/magicui/blob/main/apps/www/registry/example/hexagon-pattern-linear-gradient.tsx): Example usage
- [Hexagon Pattern Dashed](https://github.com/magicuidesign/magicui/blob/main/apps/www/registry/example/hexagon-pattern-dashed.tsx): Example usage
- [Hexagon Pattern Spacing](https://github.com/magicuidesign/magicui/blob/main/apps/www/registry/example/hexagon-pattern-spacing.tsx): Example usage
- [Dot Pattern Demo](https://github.com/magicuidesign/magicui/blob/main/apps/www/registry/example/dot-pattern-demo.tsx): Example usage
- [Dot Pattern Linear Gradient](https://github.com/magicuidesign/magicui/blob/main/apps/www/registry/example/dot-pattern-linear-gradient.tsx): Example usage
- [Dot Pattern with glow effect](https://github.com/magicuidesign/magicui/blob/main/apps/www/registry/example/dot-pattern-with-glow-effect.tsx): Example usage
- [Flickering Grid Demo](https://github.com/magicuidesign/magicui/blob/main/apps/www/registry/example/flickering-grid-demo.tsx): Example usage
- [Flickering Grid Rounded Demo](https://github.com/magicuidesign/magicui/blob/main/apps/www/registry/example/flickering-grid-rounded-demo.tsx): Example usage
- [Hero Video Dialog Demo](https://github.com/magicuidesign/magicui/blob/main/apps/www/registry/example/hero-video-dialog-demo.tsx): Example usage
- [Hero Video Dialog Top In Bottom Out Demo](https://github.com/magicuidesign/magicui/blob/main/apps/www/registry/example/hero-video-dialog-demo-top-in-bottom-out.tsx): Example usage
- [Code Comparison Demo](https://github.com/magicuidesign/magicui/blob/main/apps/www/registry/example/code-comparison-demo.tsx): Example usage
- [Marquee Demo](https://github.com/magicuidesign/magicui/blob/main/apps/www/registry/example/marquee-demo.tsx): Example usage
- [Marquee Vertical Demo](https://github.com/magicuidesign/magicui/blob/main/apps/www/registry/example/marquee-demo-vertical.tsx): Example usage
- [Marquee Logos](https://github.com/magicuidesign/magicui/blob/main/apps/www/registry/example/marquee-logos.tsx): Example usage
- [Marquee 3D](https://github.com/magicuidesign/magicui/blob/main/apps/www/registry/example/marquee-3d.tsx): Example usage
- [Globe Demo](https://github.com/magicuidesign/magicui/blob/main/apps/www/registry/example/globe-demo.tsx): Example usage
- [Glyph Matrix Demo](https://github.com/magicuidesign/magicui/blob/main/apps/www/registry/example/glyph-matrix-demo.tsx): Example usage
- [Glare Hover Demo](https://github.com/magicuidesign/magicui/blob/main/apps/www/registry/example/glare-hover-demo.tsx): Example usage
- [Glare Hover Demo — CTA](https://github.com/magicuidesign/magicui/blob/main/apps/www/registry/example/glare-hover-demo-cta.tsx): Example usage
- [Glare Hover Demo — Alerts](https://github.com/magicuidesign/magicui/blob/main/apps/www/registry/example/glare-hover-demo-alert.tsx): Example usage
- [Tweet Card Demo](https://github.com/magicuidesign/magicui/blob/main/apps/www/registry/example/tweet-card-demo.tsx): Example usage
- [Tweet Card Images](https://github.com/magicuidesign/magicui/blob/main/apps/www/registry/example/tweet-card-images.tsx): Example usage
- [Tweet Card Meta Preview](https://github.com/magicuidesign/magicui/blob/main/apps/www/registry/example/tweet-card-meta-preview.tsx): Example usage
- [Shimmer Button Demo](https://github.com/magicuidesign/magicui/blob/main/apps/www/registry/example/shimmer-button-demo.tsx): Example usage
- [Bento Demo](https://github.com/magicuidesign/magicui/blob/main/apps/www/registry/example/bento-demo.tsx): Example usage
- [Bento Vertical Demo](https://github.com/magicuidesign/magicui/blob/main/apps/www/registry/example/bento-demo-vertical.tsx): Example usage
- [Number Ticker Demo](https://github.com/magicuidesign/magicui/blob/main/apps/www/registry/example/number-ticker-demo.tsx): Example usage
- [Number Ticker Demo 2](https://github.com/magicuidesign/magicui/blob/main/apps/www/registry/example/number-ticker-demo-2.tsx): Example usage
- [Number Ticker Decimal Demo](https://github.com/magicuidesign/magicui/blob/main/apps/www/registry/example/number-ticker-decimal-demo.tsx): Example usage
- [Ripple Demo](https://github.com/magicuidesign/magicui/blob/main/apps/www/registry/example/ripple-demo.tsx): Example usage
- [Retro Grid Demo](https://github.com/magicuidesign/magicui/blob/main/apps/www/registry/example/retro-grid-demo.tsx): Example usage
- [Animated List Demo](https://github.com/magicuidesign/magicui/blob/main/apps/www/registry/example/animated-list-demo.tsx): Example usage
- [Animated Shiny Text Demo](https://github.com/magicuidesign/magicui/blob/main/apps/www/registry/example/animated-shiny-text-demo.tsx): Example usage
- [Particles Demo](https://github.com/magicuidesign/magicui/blob/main/apps/www/registry/example/particles-demo.tsx): Example usage
- [Animated Grid Pattern Demo](https://github.com/magicuidesign/magicui/blob/main/apps/www/registry/example/animated-grid-pattern-demo.tsx): Example usage
- [Interactive Grid Pattern Demo](https://github.com/magicuidesign/magicui/blob/main/apps/www/registry/example/interactive-grid-pattern-demo.tsx): Example usage
- [Interactive Grid Pattern Demo 2](https://github.com/magicuidesign/magicui/blob/main/apps/www/registry/example/interactive-grid-pattern-demo-2.tsx): Example usage
- [Border Beam Demo](https://github.com/magicuidesign/magicui/blob/main/apps/www/registry/example/border-beam-demo.tsx): Example usage
- [Border Beam Demo](https://github.com/magicuidesign/magicui/blob/main/apps/www/registry/example/border-beam-demo-2.tsx): Example usage
- [Border Beam Demo 3](https://github.com/magicuidesign/magicui/blob/main/apps/www/registry/example/border-beam-demo-3.tsx): Example usage
- [Border Beam Demo 4](https://github.com/magicuidesign/magicui/blob/main/apps/www/registry/example/border-beam-demo-4.tsx): Example usage
- [Animated Beam Demo](https://github.com/magicuidesign/magicui/blob/main/apps/www/registry/example/animated-beam-demo.tsx): Example usage
- [Animated Beam Unidirectional](https://github.com/magicuidesign/magicui/blob/main/apps/www/registry/example/animated-beam-unidirectional.tsx): Example usage
- [Animated Beam Bidirectional](https://github.com/magicuidesign/magicui/blob/main/apps/www/registry/example/animated-beam-bidirectional.tsx): Example usage
- [Animated Beam Multiple Inputs](https://github.com/magicuidesign/magicui/blob/main/apps/www/registry/example/animated-beam-multiple-inputs.tsx): Example usage
- [Animated Beam Multiple Outputs](https://github.com/magicuidesign/magicui/blob/main/apps/www/registry/example/animated-beam-multiple-outputs.tsx): Example usage
- [Text Reveal Demo](https://github.com/magicuidesign/magicui/blob/main/apps/www/registry/example/text-reveal-demo.tsx): Example usage
- [Dia Text Reveal Demo](https://github.com/magicuidesign/magicui/blob/main/apps/www/registry/example/dia-text-reveal-demo.tsx): Example usage
- [Dia Text Reveal Demo 2](https://github.com/magicuidesign/magicui/blob/main/apps/www/registry/example/dia-text-reveal-demo-2.tsx): Example usage
- [Dia Text Reveal Demo 3](https://github.com/magicuidesign/magicui/blob/main/apps/www/registry/example/dia-text-reveal-demo-3.tsx): Example usage
- [Dia Text Reveal Demo 4](https://github.com/magicuidesign/magicui/blob/main/apps/www/registry/example/dia-text-reveal-demo-4.tsx): Example usage
- [Animated Gradient Text Demo](https://github.com/magicuidesign/magicui/blob/main/apps/www/registry/example/animated-gradient-text-demo.tsx): Example usage
- [Animated Gradient Text Demo 2](https://github.com/magicuidesign/magicui/blob/main/apps/www/registry/example/animated-gradient-text-demo-2.tsx): Example usage
- [Orbiting Circles Demo](https://github.com/magicuidesign/magicui/blob/main/apps/www/registry/example/orbiting-circles-demo.tsx): Example usage
- [Dock Demo](https://github.com/magicuidesign/magicui/blob/main/apps/www/registry/example/dock-demo.tsx): Example usage
- [Dock Demo 2](https://github.com/magicuidesign/magicui/blob/main/apps/www/registry/example/dock-demo-2.tsx): Example usage
- [Dock Demo 3](https://github.com/magicuidesign/magicui/blob/main/apps/www/registry/example/dock-demo-3.tsx): Example usage
- [Word Rotate Demo](https://github.com/magicuidesign/magicui/blob/main/apps/www/registry/example/word-rotate-demo.tsx): Example usage
- [Hyper Text Demo](https://github.com/magicuidesign/magicui/blob/main/apps/www/registry/example/hyper-text-demo.tsx): Example usage
- [Avatar Circles Demo](https://github.com/magicuidesign/magicui/blob/main/apps/www/registry/example/avatar-circles-demo.tsx): Example usage
- [Typing Animation Demo](https://github.com/magicuidesign/magicui/blob/main/apps/www/registry/example/typing-animation-demo.tsx): Example usage
- [Typing Animation Multiple Words](https://github.com/magicuidesign/magicui/blob/main/apps/www/registry/example/typing-animation-demo-2.tsx): Example usage
- [Typing Animation Custom Speed](https://github.com/magicuidesign/magicui/blob/main/apps/www/registry/example/typing-animation-demo-3.tsx): Example usage
- [Typing Animation Start on View](https://github.com/magicuidesign/magicui/blob/main/apps/www/registry/example/typing-animation-demo-4.tsx): Example usage
- [Typing Animation Without Cursor](https://github.com/magicuidesign/magicui/blob/main/apps/www/registry/example/typing-animation-demo-5.tsx): Example usage
- [Typing Animation Single Play](https://github.com/magicuidesign/magicui/blob/main/apps/www/registry/example/typing-animation-demo-6.tsx): Example usage
- [Typing Animation Cursor Blinking](https://github.com/magicuidesign/magicui/blob/main/apps/www/registry/example/typing-animation-demo-7.tsx): Example usage
- [Typing Animation Cursor Styles](https://github.com/magicuidesign/magicui/blob/main/apps/www/registry/example/typing-animation-demo-8.tsx): Example usage
- [Scroll Based Velocity Demo](https://github.com/magicuidesign/magicui/blob/main/apps/www/registry/example/scroll-based-velocity-demo.tsx): Example usage
- [Scroll Based Velocity Images](https://github.com/magicuidesign/magicui/blob/main/apps/www/registry/example/scroll-based-velocity-images-demo.tsx): Example usage
- [Sparkles Text Demo](https://github.com/magicuidesign/magicui/blob/main/apps/www/registry/example/sparkles-text-demo.tsx): Example usage
- [Spinning Text Demo](https://github.com/magicuidesign/magicui/blob/main/apps/www/registry/example/spinning-text-demo.tsx): Example usage
- [Spinning Text Demo 2](https://github.com/magicuidesign/magicui/blob/main/apps/www/registry/example/spinning-text-demo-2.tsx): Example usage
- [Comic Text Demo](https://github.com/magicuidesign/magicui/blob/main/apps/www/registry/example/comic-text-demo.tsx): Example usage
- [Icon Cloud Demo](https://github.com/magicuidesign/magicui/blob/main/apps/www/registry/example/icon-cloud-demo.tsx): Example usage
- [Icon Cloud Demo 2](https://github.com/magicuidesign/magicui/blob/main/apps/www/registry/example/icon-cloud-demo-2.tsx): Example usage
- [Icon Cloud Demo 3](https://github.com/magicuidesign/magicui/blob/main/apps/www/registry/example/icon-cloud-demo-3.tsx): Example usage
- [Text Animate Demo](https://github.com/magicuidesign/magicui/blob/main/apps/www/registry/example/text-animate-demo.tsx): Example usage
- [Text Animate Demo 2](https://github.com/magicuidesign/magicui/blob/main/apps/www/registry/example/text-animate-demo-2.tsx): Example usage
- [Text Animate Demo 3](https://github.com/magicuidesign/magicui/blob/main/apps/www/registry/example/text-animate-demo-3.tsx): Example usage
- [Text Animate Demo 4](https://github.com/magicuidesign/magicui/blob/main/apps/www/registry/example/text-animate-demo-4.tsx): Example usage
- [Text Animate Demo 5](https://github.com/magicuidesign/magicui/blob/main/apps/www/registry/example/text-animate-demo-5.tsx): Example usage
- [Text Animate Demo 6](https://github.com/magicuidesign/magicui/blob/main/apps/www/registry/example/text-animate-demo-6.tsx): Example usage
- [Text Animate Demo 7](https://github.com/magicuidesign/magicui/blob/main/apps/www/registry/example/text-animate-demo-7.tsx): Example usage
- [Text Animate Demo 8](https://github.com/magicuidesign/magicui/blob/main/apps/www/registry/example/text-animate-demo-8.tsx): Example usage
- [Text Animate Demo 9](https://github.com/magicuidesign/magicui/blob/main/apps/www/registry/example/text-animate-demo-9.tsx): Example usage
- [Shiny Button Demo](https://github.com/magicuidesign/magicui/blob/main/apps/www/registry/example/shiny-button-demo.tsx): Example usage
- [Animated Circular Progress Bar Demo](https://github.com/magicuidesign/magicui/blob/main/apps/www/registry/example/animated-circular-progress-bar-demo.tsx): Example usage
- [Shine Border Demo](https://github.com/magicuidesign/magicui/blob/main/apps/www/registry/example/shine-border-demo.tsx): Example usage
- [Shine Border Demo 2](https://github.com/magicuidesign/magicui/blob/main/apps/www/registry/example/shine-border-demo-2.tsx): Example usage
- [Confetti Demo](https://github.com/magicuidesign/magicui/blob/main/apps/www/registry/example/confetti-demo.tsx): Example usage
- [Confetti Basic Cannon](https://github.com/magicuidesign/magicui/blob/main/apps/www/registry/example/confetti-basic-cannon.tsx): Example usage
- [Confetti Random Direction](https://github.com/magicuidesign/magicui/blob/main/apps/www/registry/example/confetti-random-direction.tsx): Example usage
- [Confetti Fireworks](https://github.com/magicuidesign/magicui/blob/main/apps/www/registry/example/confetti-fireworks.tsx): Example usage
- [Confetti Stars](https://github.com/magicuidesign/magicui/blob/main/apps/www/registry/example/confetti-stars.tsx): Example usage
- [Confetti Side Cannons](https://github.com/magicuidesign/magicui/blob/main/apps/www/registry/example/confetti-side-cannons.tsx): Example usage
- [Confetti Custom Shapes](https://github.com/magicuidesign/magicui/blob/main/apps/www/registry/example/confetti-custom-shapes.tsx): Example usage
- [Confetti Emoji](https://github.com/magicuidesign/magicui/blob/main/apps/www/registry/example/confetti-emoji.tsx): Example usage
- [Cool Mode Demo](https://github.com/magicuidesign/magicui/blob/main/apps/www/registry/example/cool-mode-demo.tsx): Example usage
- [Cool Mode Custom](https://github.com/magicuidesign/magicui/blob/main/apps/www/registry/example/cool-mode-custom.tsx): Example usage
- [Pulsating Button Demo](https://github.com/magicuidesign/magicui/blob/main/apps/www/registry/example/pulsating-button-demo.tsx): Example usage
- [Pulsating Button Demo 2](https://github.com/magicuidesign/magicui/blob/main/apps/www/registry/example/pulsating-button-demo-2.tsx): Example usage
- [Ripple Button Demo](https://github.com/magicuidesign/magicui/blob/main/apps/www/registry/example/ripple-button-demo.tsx): Example usage
- [File Tree Demo](https://github.com/magicuidesign/magicui/blob/main/apps/www/registry/example/file-tree-demo.tsx): Example usage
- [Blur Fade Demo](https://github.com/magicuidesign/magicui/blob/main/apps/www/registry/example/blur-fade-demo.tsx): Example usage
- [Blur Fade Text Demo](https://github.com/magicuidesign/magicui/blob/main/apps/www/registry/example/blur-fade-text-demo.tsx): Example usage
- [Safari Demo](https://github.com/magicuidesign/magicui/blob/main/apps/www/registry/example/safari-demo.tsx): Example usage
- [Safari Demo 2](https://github.com/magicuidesign/magicui/blob/main/apps/www/registry/example/safari-demo-2.tsx): Example usage
- [Safari Demo 3](https://github.com/magicuidesign/magicui/blob/main/apps/www/registry/example/safari-demo-3.tsx): Example usage
- [Safari Demo 4](https://github.com/magicuidesign/magicui/blob/main/apps/www/registry/example/safari-demo-4.tsx): Example usage
- [iPhone Demo](https://github.com/magicuidesign/magicui/blob/main/apps/www/registry/example/iphone-demo.tsx): Example usage
- [iPhone Demo 2](https://github.com/magicuidesign/magicui/blob/main/apps/www/registry/example/iphone-demo-2.tsx): Example usage
- [iPhone Demo 3](https://github.com/magicuidesign/magicui/blob/main/apps/www/registry/example/iphone-demo-3.tsx): Example usage
- [Rainbow Button Demo](https://github.com/magicuidesign/magicui/blob/main/apps/www/registry/example/rainbow-button-demo.tsx): Example usage
- [Rainbow Button Demo 2](https://github.com/magicuidesign/magicui/blob/main/apps/www/registry/example/rainbow-button-demo-2.tsx): Example usage
- [Interactive Hover Button Demo](https://github.com/magicuidesign/magicui/blob/main/apps/www/registry/example/interactive-hover-button-demo.tsx): Example usage
- [Terminal Demo](https://github.com/magicuidesign/magicui/blob/main/apps/www/registry/example/terminal-demo.tsx): Example usage
- [Terminal Demo](https://github.com/magicuidesign/magicui/blob/main/apps/www/registry/example/terminal-demo-2.tsx): Example usage
- [Video Text Demo](https://github.com/magicuidesign/magicui/blob/main/apps/www/registry/example/video-text-demo.tsx): Example usage
- [Pixel Image Demo](https://github.com/magicuidesign/magicui/blob/main/apps/www/registry/example/pixel-image-demo.tsx): Example usage
- [Highlighter Demo](https://github.com/magicuidesign/magicui/blob/main/apps/www/registry/example/highlighter-demo.tsx): Example usage
- [Animated Theme Toggler Demo](https://github.com/magicuidesign/magicui/blob/main/apps/www/registry/example/animated-theme-toggler-demo.tsx): Example usage
- [Animated Theme Toggler — Square](https://github.com/magicuidesign/magicui/blob/main/apps/www/registry/example/animated-theme-toggler-square-demo.tsx): Example usage
- [Animated Theme Toggler — Diamond](https://github.com/magicuidesign/magicui/blob/main/apps/www/registry/example/animated-theme-toggler-diamond-demo.tsx): Example usage
- [Animated Theme Toggler — Rectangle](https://github.com/magicuidesign/magicui/blob/main/apps/www/registry/example/animated-theme-toggler-rectangle-demo.tsx): Example usage
- [Animated Theme Toggler — Hexagon](https://github.com/magicuidesign/magicui/blob/main/apps/www/registry/example/animated-theme-toggler-hexagon-demo.tsx): Example usage
- [Animated Theme Toggler — Triangle](https://github.com/magicuidesign/magicui/blob/main/apps/www/registry/example/animated-theme-toggler-triangle-demo.tsx): Example usage
- [Animated Theme Toggler — Star](https://github.com/magicuidesign/magicui/blob/main/apps/www/registry/example/animated-theme-toggler-star-demo.tsx): Example usage
- [Animated Theme Toggler — next-themes](https://github.com/magicuidesign/magicui/blob/main/apps/www/registry/example/animated-theme-toggler-next-themes-demo.tsx): Example usage
- [light-rays-demo](https://github.com/magicuidesign/magicui/blob/main/apps/www/registry/example/light-rays-demo.tsx): Example usage
- [Dotted Map Demo](https://github.com/magicuidesign/magicui/blob/main/apps/www/registry/example/dotted-map-demo.tsx): Example usage
- [Dotted Map Demo 2](https://github.com/magicuidesign/magicui/blob/main/apps/www/registry/example/dotted-map-demo-2.tsx): Example usage
- [Dotted Map Demo 3](https://github.com/magicuidesign/magicui/blob/main/apps/www/registry/example/dotted-map-demo-3.tsx): Example usage
- [backlight-video-demo](https://github.com/magicuidesign/magicui/blob/main/apps/www/registry/example/backlight-video-demo.tsx): Example usage
- [backlight-image-demo](https://github.com/magicuidesign/magicui/blob/main/apps/www/registry/example/backlight-image-demo.tsx): Example usage
- [backlight-svg-demo](https://github.com/magicuidesign/magicui/blob/main/apps/www/registry/example/backlight-svg-demo.tsx): Example usage
- [kinetic-text-demo](https://github.com/magicuidesign/magicui/blob/main/apps/www/registry/example/kinetic-text-demo.tsx): Example usage
- [Text 3D Flip Demo](https://github.com/magicuidesign/magicui/blob/main/apps/www/registry/example/text-3d-flip-demo.tsx): Example usage
- [Text 3D Flip Demo 2](https://github.com/magicuidesign/magicui/blob/main/apps/www/registry/example/text-3d-flip-demo-2.tsx): Example usage
- [Floating 3D Particles Demo](https://github.com/magicuidesign/magicui/blob/main/apps/www/registry/example/floating-3d-particles-demo.tsx): Example usage
- [Floating 3D Particles Demo 2](https://github.com/magicuidesign/magicui/blob/main/apps/www/registry/example/floating-3d-particles-demo-2.tsx): Example usage
- [Dither Demo](https://github.com/magicuidesign/magicui/blob/main/apps/www/registry/example/dither-demo.tsx): Example usage
- [Dither Card Demo](https://github.com/magicuidesign/magicui/blob/main/apps/www/registry/example/dither-card-demo.tsx): Example usage
- [Dither Text Demo](https://github.com/magicuidesign/magicui/blob/main/apps/www/registry/example/dither-text-demo.tsx): Example usage
- [Dither Image Demo](https://github.com/magicuidesign/magicui/blob/main/apps/www/registry/example/dither-image-demo.tsx): Example usage
- [Dither Pointer Demo](https://github.com/magicuidesign/magicui/blob/main/apps/www/registry/example/dither-pointer-demo.tsx): Example usage
- [Dither Patterns Demo](https://github.com/magicuidesign/magicui/blob/main/apps/www/registry/example/dither-patterns-demo.tsx): Example usage
- [Dither Shader Demo](https://github.com/magicuidesign/magicui/blob/main/apps/www/registry/example/dither-shader-demo.tsx): Example usage

## Optional

- [Repository](https://github.com/magicuidesign/magicui): Source code and issues
- [Sitemap](https://magicui.design/sitemap.xml): Indexable pages
<!-- ===== skills/magic-ui/SKILL.md ===== -->

---
name: magic-ui
description: Use this skill when users want to add, customize, or troubleshoot Magic UI components in React/Next.js projects. It covers component selection, shadcn registry installation (`@magicui/*`), integration patterns, and practical quality checks for accessibility and maintainability.
metadata:
  short-description: Build and customize UIs with Magic UI components
---

# Magic UI

Use this skill when the task involves Magic UI components, animated UI sections, or converting static sections into interactive UI using the Magic UI registry.

## When To Apply

Apply this skill when users ask to:

- Add a Magic UI component (for example: marquee, globe, blur-fade, shiny-button)
- Build a section with Magic UI effects (hero, testimonials, CTA, feature grid)
- Replace custom animation code with Magic UI components
- Troubleshoot installation/import issues for `@magicui/*`

## Core Workflow

1. Define the UI outcome first.
  - Identify section type, tone, motion intensity, and responsive behavior.
  - Keep motion intentional; avoid stacking many high-motion effects in one viewport.

2. Confirm project prerequisites.
  - Project should be React/Next.js with Tailwind CSS.
  - shadcn must be initialized before adding registry components:
```bash
npx shadcn@latest init
```

3. Install the selected component(s).
```bash
npx shadcn@latest add @magicui/<component-slug>
```
Example:
```bash
npx shadcn@latest add @magicui/magic-card
```

4. Integrate into the target section.
  - Import from the generated path (typically `@/components/ui/<component-slug>`).
  - Keep component APIs intact; prefer prop/className customization over rewriting internals.
  - If docs mention extra dependencies or CSS keyframes, add them during integration.

5. Validate quality before finishing.
  - Accessibility: semantic HTML, keyboard access, meaningful labels/text.
  - Responsiveness: check mobile layout and overflow behavior.
  - Performance: avoid unnecessary client-only wrappers and heavy animation stacking.
  - Maintainability: keep new code modular and consistent with existing project conventions.

## References To Load On Demand

- For component choice, install shape, and dependency expectations:
  - Read `references/components.md`
- For section-level implementation patterns:
  - Read `references/recipes.md`

## Quick Component Selection Heuristics

- Social proof/logo rails: `marquee`, `avatar-circles`
- Hero visual impact: `globe`, `warp-background`, `animated-grid-pattern`
- Text animation: `blur-fade`, `text-animate`, `word-rotate`, `sparkles-text`
- CTA emphasis: `shiny-button`, `shimmer-button`, `rainbow-button`
- Ambient backgrounds: `grid-pattern`, `dot-pattern`, `particles`, `flickering-grid`, `dither`

Start with 1 core component + 1 supporting effect, then expand only if needed.

## Troubleshooting

- `components.json` or registry init error:
  - Run `npx shadcn@latest init` in the project root.
- Import path mismatch (`@/` alias not configured):
  - Use the project's alias style or relative imports.
- Visual mismatch after install:
  - Check for required global CSS/keyframes listed in the component docs.
- Missing package errors:
  - Install dependencies listed in the component's manual installation steps.

## Reference Links

- Magic UI docs: `https://magicui.design/docs`
- Component docs: `https://magicui.design/docs/components`
- Installation: `https://magicui.design/docs/installation`
- MCP setup (optional, for AI IDE workflows): `https://magicui.design/docs/mcp`

<!-- ===== skills/magic-ui/references/components.md ===== -->

# Magic UI Component Reference

## Purpose

Use this document to choose the right Magic UI component and avoid integration mistakes before implementation.

## Install Contract

- Initialize shadcn once per project:
```bash
npx shadcn@latest init
```
- Add components via registry:
```bash
npx shadcn@latest add @magicui/<component-slug>
```
- Default import path is usually:
```tsx
import { ComponentName } from "@/components/ui/<component-slug>"
```

If the project does not use `@/` aliases, adapt import paths to local conventions.

## Families

### Layout And Social Proof

- `marquee`
- `avatar-circles`
- `bento-grid`

Use for logo rails, testimonial movement, and feature grids.

### Hero And Visual Anchors

- `globe`
- `warp-background`
- `animated-grid-pattern`
- `retro-grid`

Use one primary visual anchor per hero to keep hierarchy clear.

### Text Motion

- `blur-fade`
- `text-animate`
- `word-rotate`
- `sparkles-text`
- `typing-animation`

Use when product messaging needs motion emphasis.

### Buttons And CTA Emphasis

- `shiny-button`
- `shimmer-button`
- `rainbow-button`
- `ripple-button`

Keep CTA style consistent within one page section.

### Ambient Effects

- `particles`
- `flickering-grid`
- `dot-pattern`
- `grid-pattern`
- `light-rays`
- `dither`

Use these as supporting layers, not primary content.

## Integration Notes

- Some components require additional dependencies (for example `cobe`, `motion` for `globe` patterns).
- Some components require global CSS keyframes (for example `marquee` variants).
- Prefer prop-level customization before editing generated source.
- If customization grows large, wrap the component in a local section component rather than editing registry output directly.

## Quality Checks

- Accessibility: interactive controls remain keyboard-accessible.
- Readability: animated backgrounds do not reduce text contrast.
- Responsiveness: no horizontal overflow on small screens.
- Performance: avoid stacking multiple expensive animated backgrounds in one viewport.

<!-- ===== skills/magic-ui/references/recipes.md ===== -->

# Magic UI Recipes

## Purpose

Use these recipes when the user asks for concrete UI sections rather than a single component.

## Recipe 1: Hero With Visual Depth

### Goal

Create a hero section with strong visual identity and clear CTA hierarchy.

### Suggested Stack

- Primary visual: `warp-background` or `animated-grid-pattern`
- Heading entrance: `blur-fade`
- CTA: `shiny-button`

### Steps

1. Install components:
```bash
npx shadcn@latest add @magicui/warp-background @magicui/blur-fade @magicui/shiny-button
```
2. Wrap hero content in the background component.
3. Animate heading and subheading with subtle stagger.
4. Keep one primary CTA and one secondary action.

### Guardrails

- Keep animations under control: avoid combining more than two high-motion effects in hero.
- Preserve text contrast over animated backgrounds.

## Recipe 2: Testimonial And Logo Trust Rail

### Goal

Show social proof without static blocks.

### Suggested Stack

- `marquee`
- `avatar-circles` (optional for compact profile clusters)

### Steps

1. Install:
```bash
npx shadcn@latest add @magicui/marquee @magicui/avatar-circles
```
2. Use horizontal marquee for desktop and reduced density on mobile.
3. If using avatar clusters, add concise labels and accessible alt text.

### Guardrails

- Ensure auto-scrolling content can pause on hover/focus for usability.
- Do not overload with long testimonial paragraphs in moving rails.

## Recipe 3: Feature Grid With Motion Highlights

### Goal

Present product capabilities in an interactive but readable grid.

### Suggested Stack

- `bento-grid`
- One text motion component per card group (`text-animate` or `word-rotate`)

### Steps

1. Install:
```bash
npx shadcn@latest add @magicui/bento-grid @magicui/text-animate
```
2. Keep card copy short and scannable.
3. Use motion for emphasis on only 1-2 cards.

### Guardrails

- Maintain consistent card heights where possible.
- Avoid running simultaneous animations in every card.

## Final Validation Checklist

- Layout works at mobile and desktop breakpoints.
- Interactive elements are reachable with keyboard navigation.
- Motion supports content hierarchy instead of competing with it.
- Added components compile with the current path alias setup.
