# Mod Pattern Skeletons

API snippets for common building blocks, distilled from the Claude Code docs. They are not designs to pick from: design the mod from the user's job story, then use whichever snippets it needs. Check every event name and prop against the type declarations for the installed Claude Code build before relying on it; versions change quickly.

## 0. Files Every Mod Needs

`.claude-plugin/plugin.json`
```json
{
  "name": "my-mod",
  "version": "0.1.0",
  "description": "One sentence: what it shows or changes.",
  "author": { "name": "Chiyung" },
  "keywords": ["mods"],
  "userConfig": {
    "mode": { "type": "string", "title": "Mode", "description": "…", "default": "auto", "options": ["auto", "off"] }
  }
}
```

`hooks/hooks.json`
```json
{ "modules": ["./register.js"] }
```

`hooks/register.js` exports `register(on, options)`; `options` holds the `userConfig` values with defaults filled in.

## 1. Add to Something Claude Code Draws

From the docs' first mod. It counts tool calls and shows the count beside the spinner.

```javascript
let calls = 0

export function register(on) {
  on('tool.call', async ($, e, next) => {
    calls += 1
    $.ui.invalidate('ui.render')   // ask for a redraw
    return next(e)                  // observe only
  })

  on('ui.render', { component: 'Spinner' }, async ($, e, next) => {
    return next({ ...e, props: { ...e.props, suffix: ' · tool calls: ' + calls + '…' } })
  })
}
```

## 2. A Row Above the Prompt

Draw your row and keep other mods' rows beneath it, so the mod coexists with others without depending on them.

```tsx
export function register(on) {
  on('ui.render', { component: 'AbovePrompt' }, async ($, e, next) => {
    if (!active) return next(e)
    const drawn = await Promise.resolve(next(e)).catch(() => null)
    const below = drawn && typeof drawn === 'object' && drawn.type !== 'engine' ? drawn : null
    const { Box, Text, Button } = $.ui.resolve(e)
    const width = e.props.bodyColumns
    return (
      <Box flexDirection="column">
        <Box flexDirection="row" gap={1}>
          <Text>{label}</Text>
          <Button label="✕" plain role="dismiss" onPress={() => { active = false; $.ui.invalidate('ui.render') }} />
        </Box>
        {below}
      </Box>
    )
  })
}
```

Check `e.surface` to draw differently per app, for example an `Svg` on Desktop and `Text` in the terminal.

## 3. A Pane Opened by a Command

The docs' `hello-tabs` shape: a `/command` opens the pane, and `ui.render` fills it.

```tsx
const PANE = 'my-pane'
let count = 0

export function register(on) {
  on('session.start', async ($, e, next) => {
    const started = await next(e)
    await $.command.register({ name: 'my-pane', description: 'Show the pane' })
    return started
  })

  on('command.run', { command: 'my-pane' }, async ($, e) => {
    await $.ui.open({ id: PANE, title: 'My pane', focus: true, closeOnEscape: true })
    return {}                       // print nothing in the transcript
  })

  on('ui.render', { component: 'Pane' }, async ($, e, next) => {
    if (e.requestId !== PANE) return next(e)   // leave other mods' panes alone
    const { Box, Text, Button } = $.ui.resolve(e)
    const redraw = () => $.ui.invalidate('ui.render')
    return (
      <Box flexDirection="column">
        <Text>Pressed {count} times</Text>
        <Button label="Press" onPress={() => { count += 1; redraw() }} />
      </Box>
    )
  })
}
```

This skeleton uses JSX, so save it as `hooks/register.tsx` and point `hooks.json` at it. A hooks module has no element globals: always destructure the elements from `$.ui.resolve(e)` first. Give Claude a tool from `session.start` with `$.tool.register({ name, description, inputSchema, isDeferred })` and handle it with `on('tool.call', { tool: 'mcp__<plugin>__<name>' }, …)`.

Sizing: draw to `e.props.bodyColumns`; a docked pane has `e.props.scroll.bodyRows` rows.

## 4. Hold a Tool Call Until the User Decides

```javascript
let held = null

export function register(on) {
  on('tool.call', { tool: 'Bash' }, async ($, e, next) => {
    if (!isRisky(String(e.command ?? ''))) return next(e)
    held = { decision: null }
    const opened = await $.ui.open({ id: 'guard', title: 'Check', focus: true })
    // if (!opened.isPlaced) draw in AbovePrompt instead
    $.ui.invalidate('ui.render')
    const started = await $.clock.now()
    while (held.decision === null) {
      if (next.signal.aborted) { held.decision = 'interrupted'; break }
      if ((await $.clock.now()) - started > 10 * 60 * 1000) { held.decision = 'timeout'; break }
      await $.process.run(['sleep', '0.25'], { timeoutMs: 5000 })  // waiting in $ is free
    }
    const d = held.decision
    held = null
    await $.ui.close({ id: 'guard' })
    return d === 'proceed' ? next(e) : { deny: 'The user cancelled this command. Do not retry unless asked.' }
  })
  // ui.render for Pane 'guard': Cancel (autoFocus, safe default) and Proceed buttons set held.decision
}
```

## 5. Tests

Using `claude-code/testing`:

```tsx
import { expect, mock, test } from 'claude-code/testing'

test('band shows the title', async ($, on) => {
  mock.clock(on, { now: Date.parse('2026-12-05T00:00:00Z') })
  await $.session.start({ source: 'startup', cwd: '/repo', surface: 'terminal', isInteractive: true } as never)
  const ui = await $.ui.mount({ plugin: 'my-mod', surface: 'terminal', component: 'AbovePrompt', props: { bodyColumns: 100 } as never })
  expect((await ui.findAll({ type: 'Text', text: /title/ })).length).toBe(1)
  await ui.unmount()
})
```

Run with `claude plugin test mods/my-mod`, then `claude plugin validate mods/my-mod`.
