---
name: context-budget
description: Keep a long pi session cheap. Grep before reading, one heavy check per batch, never rewrite the conversation. Invoke manually when a session gets long.
disable-model-invocation: true
---

# Context budget

Every turn re-sends the whole conversation. The bill is the context, not the answer.

## Before you read

- `grep` first; read only the region you need, in slices (`offset`/`limit`).
- Keep the anchor you need for the edit; do not re-read a file just to edit it.
- Give a skill only the fragment it needs, never the whole project.

## Before a heavy command

- A full build, test suite or long command runs once per finished batch of edits.
- Between iterations use a cheap check: one test, a type check, or lint on one file.

## Before compacting or rewriting

- Do not rewrite or compact the conversation to save tokens: it drops the prompt cache and the next request is billed in full.
- Prefer a new session with a handoff snapshot.
