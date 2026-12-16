---
name: documentation
description: Document code changes after session goals are met. Use a scratch log during the session, write final docs once. Invoke when updating README, API docs, CHANGELOG, or ADR.
disable-model-invocation: true
---

# Documentation: scratch log → final doc

## When to invoke

Call `/skill:documentation` when you are about to:

- edit `README.md`, `API.md`, `CHANGELOG.md`, or any ADR;
- record what changed after a coding task;
- the user asks you to document something.

## During the session

- Do **not** edit `README.md`, `API.md`, `CHANGELOG.md`, or ADRs directly while the session is ongoing.
- Append to `.dev/scratch/SESSION_LOG.md` (or TODO comments in code): every change, every decision, every item still needing documentation.
- The scratch log is your external memory; it protects decisions from being lost in a long context.
- `.dev/` is agent-facing and gitignored - the scratch log never ships to the public tree.

## After session goals are met

- Freeze the code.
- Read `.dev/scratch/SESSION_LOG.md`.
- Write the final documentation **once** from the scratch log and the current code.
- Use `references/final-doc-checklist.md`.
- Add date and version of last update.
- Remove references to deleted code.

## Master vs snapshot

- Master document = current normative state (README, API docs), updated once after the session.
- Scratch log = decision history (`.dev/scratch/SESSION_LOG.md`), not edited after creation.

## How to start

Tell the agent at the beginning of a coding session:

> Keep a scratch log in `.dev/scratch/SESSION_LOG.md` for everything you change and decide. Do not touch the main documentation until I say the session goals are met.

Then, when the goals are met:

> Session goals are met. Write the final documentation from the scratch log.
