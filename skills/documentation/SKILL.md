---
name: documentation
description: Document code changes after session goals are met. Use a scratch log during the session, write final docs once. Invoke when updating README, API docs, or CHANGELOG.
disable-model-invocation: true
---

# Documentation: scratch log -> final doc

## When to invoke

This skill is **manual** (`disable-model-invocation: true`): it never auto-fires.
Always invoke it explicitly with `/skill:documentation` when you are about to:

- edit `README.md`, `API.md`, or `CHANGELOG.md`;
- record what changed after a coding task;
- the user asks you to document something.

## At session start (before any code work)

1. **Read `AGENTS.md`** - it is the load contract for this repo. It names the global rules,
   the layer map, the boundaries, and the pointers. An unknown frontmatter field in
   `AGENTS.md` is a load error; do not ignore it. The shape of `AGENTS.md` and the other
   shared artifacts (`.dev/STATE.md`, `.dev/adr/`, install locations) is declared in
   `.dev/CONTRACTS.md`; read that contract before writing `AGENTS.md`, and never invent a
   form or copy a template from another skill's directory.
2. **Read `.dev/STATE.md`** if it exists - current state, tech debt, unverified items.
3. **Read `.dev/scratch/SESSION_LOG.md`** if it exists - decision history and what still
   needs documentation.
4. **Verify the file tree** - list `src/`, `tests/`, `agents/`, `prompts/`, `skills/` and
   confirm every file `AGENTS.md`, `.dev/STATE.md`, or the scratch log mentions actually
   exists. If a file was added, removed, or renamed, update `AGENTS.md` (and `.dev/STATE.md`
   if it tracks LOC or file lists) before writing code. `AGENTS.md` must match the real
   tree; the agent must not work with a stale map of the repo.

## During the session

- Do **not** edit `README.md`, `API.md`, or `CHANGELOG.md` directly while the session is ongoing.
- ADRs and the glossary are the exception: they record a decision, not a description, so write
  them the moment the decision is made. This skill does not own them.
- Append to `.dev/scratch/SESSION_LOG.md` (or TODO comments in code): every change, every decision, every item still needing documentation.
- The scratch log is your external memory; it protects decisions from being lost in a long context.
- `.dev/` is agent-facing and gitignored - the scratch log never ships to the public tree.
- **Keep `AGENTS.md` in sync with the code.** If you create, delete, or rename a file that
  `AGENTS.md` references (modules, agents, prompts, skills, tests, config), update `AGENTS.md`
  in the same session. Do not let `AGENTS.md` describe files that no longer exist, and do not
  let new files go undocumented there.

## After session goals are met

- Freeze the code.
- Read `.dev/scratch/SESSION_LOG.md`.
- **Verify `AGENTS.md` still matches the final file tree** - every file it lists must exist,
  and every new file created during the session must be reflected there. If `AGENTS.md`
  drifted, update it before writing final docs.
- Write the final documentation **once** from the scratch log and the current code, in English.
  Before writing `README.md` or `CHANGELOG.md`, compare the current file contents with what
  the scratch log would produce; if they are identical, do not touch the file and do not make
  an empty commit.
- Use `skills/documentation/references/final-doc-checklist.md`.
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

## Example invocation

```
User: Session goals are met. Write the final documentation from the scratch log.
Agent: /skill:documentation
```

What the skill does:

1. Reads `AGENTS.md` (the load contract) and verifies it matches the current file tree.
2. Reads `.dev/scratch/SESSION_LOG.md` (changes, decisions, items still to document).
3. Reads the current code / files that changed.
4. Writes the final documentation **once**: README, API docs, or CHANGELOG - whichever the scratch log lists. Before writing, compares with the current file contents and skips the write if nothing changed (no empty commit).
5. Adds the date and version of last update.
6. Removes references to deleted code.
7. Does **not** edit `README.md`, `API.md`, or `CHANGELOG.md` during the session - only after goals are met. ADRs are out of scope: they are written when the decision is made.

The skill is manual: it never auto-fires. If no scratch log exists, it reports that and asks the user to create one first.
