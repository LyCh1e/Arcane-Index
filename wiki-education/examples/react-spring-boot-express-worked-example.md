---
type: example
title: "Worked Example: One React Client, Two Back Ends"
domain: web-development
address: c-000265
status: established
created: 2026-12-27
updated: 2026-12-27
source: "[[research-nodejs-react-java-spring-boot]]"
tags: [example, react, express, spring-boot, tanstack-query, zustand, rest-api]
related:
  - "[[react-frontend-libraries]]"
  - "[[nodejs-backend-frameworks]]"
  - "[[spring-boot-fundamentals]]"
  - "[[rest-api-cross-stack]]"
  - "[[REST API Fundamentals]]"
---

# Worked Example: One React Client, Two Back Ends

A small task list shows how the pieces fit. The React client depends only on the HTTP contract, so the back end can be Express or Spring Boot.

> [!note] What was tested
> The Express API and the React client were run together in an automated test: list, filter, add, reload and three error cases. The client also passed the TypeScript strict check. Versions: Node.js 22.24, Express 5.3.0, React 19.3.1, TanStack Query 5.108.10, Zustand 5.1.1, TypeScript 7.1.2.
>
> **The Spring Boot version was not compiled**, because the Maven repository could not be reached.

## The Contract

| Request | Success | Failure |
|---|---|---|
| `GET /api/tasks` | 200 with an array of `{ id, title, done }` | 500 |
| `POST /api/tasks` with `{ title }` | 201 with the task and a `Location` header | 400 if the title is blank |

## React Client

```tsx
import { useState, type FormEvent } from 'react';
import { useMutation, useQuery, useQueryClient } from '@tanstack/react-query';
import { create } from 'zustand';

type Task = { id: number; title: string; done: boolean };

// Client state: belongs to this browser only.
type Filter = { hideDone: boolean; toggle: () => void };
const useFilter = create<Filter>()((set) => ({
  hideDone: false,
  toggle: () => set((s) => ({ hideDone: !s.hideDone })),
}));

async function request<T>(url: string, init?: RequestInit): Promise<T> {
  const res = await fetch(url, init);
  if (!res.ok) throw new Error(`HTTP ${res.status}`); // fetch does not reject on 4xx or 5xx
  return res.json() as Promise<T>;
}

export function Tasks() {
  const queryClient = useQueryClient();
  const [title, setTitle] = useState(''); // local state
  const hideDone = useFilter((s) => s.hideDone);
  const toggle = useFilter((s) => s.toggle);

  // Server state: a cached copy of data the API owns.
  const tasks = useQuery({
    queryKey: ['tasks'],
    queryFn: () => request<Task[]>('/api/tasks'),
  });

  const addTask = useMutation({
    mutationFn: (newTitle: string) =>
      request<Task>('/api/tasks', {
        method: 'POST',
        headers: { 'Content-Type': 'application/json' },
        body: JSON.stringify({ title: newTitle }),
      }),
    onSuccess: () => {
      setTitle('');
      return queryClient.invalidateQueries({ queryKey: ['tasks'] });
    },
  });

  function submit(event: FormEvent) {
    event.preventDefault();
    addTask.mutate(title);
  }

  if (tasks.isPending) return <p>Loading…</p>;
  if (tasks.isError) return <p role="alert">Could not load tasks.</p>;

  // Derived data is computed during render, not stored in state.
  const visible = hideDone ? tasks.data.filter((t) => !t.done) : tasks.data;

  return (
    <>
      <form onSubmit={submit}>
        <label>
          Title <input value={title} onChange={(e) => setTitle(e.target.value)} />
        </label>
        <button disabled={addTask.isPending}>Add</button>
      </form>
      {addTask.isError && <p role="alert">Could not add the task.</p>}
      <label>
        <input type="checkbox" checked={hideDone} onChange={toggle} /> Hide done
      </label>
      <ul>{visible.map((t) => <li key={t.id}>{t.title}</li>)}</ul>
    </>
  );
}
```

Wrap the application in `<QueryClientProvider client={queryClient}>` once, at the root.

The example separates three kinds of state: the text box is local, the filter is shared client state in Zustand, and the tasks are server state in TanStack Query.

## Back End A: Express 5

```js
import express from 'express';

export function createApp(tasks = [{ id: 1, title: 'Read the wiki', done: false }]) {
  const app = express();
  app.use(express.json());

  app.get('/api/tasks', (req, res) => res.json(tasks));

  app.post('/api/tasks', async (req, res) => {
    const title = req.body?.title;
    if (typeof title !== 'string' || title.trim() === '') {
      return res.status(400).json({ error: 'title is required' });
    }
    const task = { id: tasks.length + 1, title: title.trim(), done: false };
    tasks.push(task);
    res.status(201).location(`/api/tasks/${task.id}`).json(task);
  });

  app.get('/api/fail', async () => { throw new Error('boom'); });

  // Four parameters mark an error handler; it is registered last.
  app.use((err, req, res, next) => {
    res.status(err.status ?? 500).json({ error: 'unexpected error' });
  });
  return app;
}
```

Start it with `createApp().listen(3000)`. The tasks live in memory, so they are lost on restart.

## Back End B: Spring Boot 4

The Spring version of the same API is in the "Example: a Task API" section of [[spring-boot-fundamentals]]. A blank title fails `@Valid`, and Spring returns 400. Its error body differs from the Express one, but the client reads only the status code.

## Side by Side

| Concern | Express | Spring Boot |
|---|---|---|
| Routing | `app.get(path, handler)` | `@GetMapping` |
| Validation | Written by hand or with Zod | `@Valid` and annotations |
| Wiring | Function arguments and imports | Dependency injection |
| Persistence | Choose a library | Spring Data JPA |
| Errors | One four-parameter handler, last | `@RestControllerAdvice` |

## Connecting Them in Development

The client uses relative URLs. A Vite proxy forwards them, so CORS is not needed in development:

```js
// vite.config.js
export default {
  server: { proxy: { '/api': 'http://localhost:8080' } }, // Spring Boot; use 3000 for Express
};
```

In production, serve both from one origin behind a reverse proxy, or allow the front end's exact origin in the CORS settings.
