---
name: project-init
description: Set up the agent-facing layer of a project - a thin AGENTS.md, a .dev/ workspace, and a guard extension. Manual. Trigger words set up agent instructions, create AGENTS.md, initialise project for pi, add a guard, project init.
disable-model-invocation: true
---

# Project init: the agent-facing layer

Creates the files an agent needs to work in a project well: a thin `AGENTS.md`, a local
`.dev/` workspace, and a guard extension for paths that must never be touched. It writes
files, so it asks before every write and never overwrites.

## What it creates

| File | Purpose |
|---|---|
| `AGENTS.md` | the map: identity, commands, layer boundaries, pointers, definition of done |
| `.dev/INDEX.md` | what lives where in the local workspace |
| `.dev/STATE.md` | open tasks, tech debt, decisions |
| `.pi/extensions/guard.ts` | blocks writes to protected paths |
| `.gitignore` lines | keeps `.dev/` (and `AGENTS.md`, if local-only) out of the public tree |

It does not create `.pi/skills/` or `.pi/prompts/` empty. Those appear when there is a first
skill or prompt to put in them.

Templates: `references/agents-md-template.md`, `references/guard.ts`.

## Step 0. Consent and scope

Ask two things and stop until answered:

1. New project or existing one?
2. May I create the files above, or only some of them?

If `AGENTS.md` already exists, do not touch it. Read it, report what is missing, and offer to
add sections instead of rewriting.

Do not run `git commit` or `git push` - commits need explicit human request.

Completion: the user has named the files this run may create.

## Step 1. Discover

Read what the project already says about itself: `package.json`, `pyproject.toml`, `go.mod`,
`Cargo.toml`, `README.md`, `Makefile`, CI config, `.gitignore`. Find the single command that
proves a change is safe. Note the language, the top-level layout, and the entry points.

Completion: you can name the check command and the top-level layout, or you know they are
missing.

## Step 2. Ask the four questions

Ask only what discovery did not answer:

1. **Identity** - one line: what is this project?
2. **Check command** - the exact command that proves a change is safe, plus a scoped variant
   for one file if it exists.
3. **Boundaries** - paths the agent must never write: generated code, secrets, production
   config, migrations.
4. **AGENTS.md visibility** - committed (team, contributors, CI) or local-only (public repo
   where internal rules must not ship)?

Recommend committed for a team project and local-only for a public library. State the reason.

Completion: all four are answered, each with the user's choice, not your guess.

## Step 3. Write AGENTS.md

Thin: 60-100 lines. Follow `references/agents-md-template.md` exactly - all 6 sections in
order, no section skipped without a reason. Only what the agent cannot discover by reading
the code.

1. One-line identity.
2. Commands, exact, with flags; the scoped test command first.
3. Layer map - which layer may call which, not a folder list.
4. Boundaries - the never-touch list from step 2.
5. Pointers - what is where and when to read it.
6. Definition of done - what must pass before "done".

Do not include: a folder tree, a tech-stack description, generic advice, secrets, or a
procedure longer than three lines (that is a skill).

Completion: every section is present or deliberately omitted with a reason; no line restates
what `package.json` or `ls` already says; the file is between 60 and 100 lines.

## Step 4. Write the .dev/ workspace

`INDEX.md` - a table of what lives where, including the root `AGENTS.md` if it is local-only.
`STATE.md` - exactly these sections, in order: Goal / Context, In progress, Next steps, Open
questions / tech debt, Done. Empty sections are fine; a state file that starts empty is better than
one that starts wrong.

Completion: both files exist and `INDEX.md` names every path the workspace will use.

## Step 5. Write the guard

`.pi/extensions/guard.ts` blocks `write` and `edit` on the protected paths from step 2. Start
from `references/guard.ts` and replace only the `PROTECTED` list. Use the same API:
`import { type ExtensionAPI, isToolCallEventType } from "@earendil-works/pi-coding-agent"`;
check `isToolCallEventType("write", event)` or `isToolCallEventType("edit", event)`; read
`event.input.path`; return `{ block: true, reason: "..." }` where the reason names the
alternative, not just refuses.

Completion: the file exists, the protected list matches step 2, every path in it is a real
path in this project, and the API matches `references/guard.ts`.

## Step 6. Update .gitignore

Add `.dev/`. Add `AGENTS.md` only if step 2 chose local-only. Do not remove existing lines.

Completion: `git status --short` shows no `.dev/` entry, and `AGENTS.md` appears only when it
should.

## Step 7. Verify

- Run the check command. It must pass before you claim the setup works.
- Confirm every path named in `AGENTS.md` exists.
- Confirm the guard's protected paths exist.

Completion: the check command passed, or its failure is reported with the exact error.

## Step 8. Report

State what was created, what was skipped and why, and what the user must do next: review
`AGENTS.md`, run `/reload` in pi, add the first skill or prompt when needed. Do not commit.

Completion: the report names every file touched and every file deliberately not touched.

## Discipline

- Ask before writing. Never overwrite an existing file.
- Do not run `git commit` or `git push` - commits need explicit human request.
- Never invent a check command. If none exists, say so and leave the section out.
- Never put secrets, tokens or personal paths in `AGENTS.md`.
- ASCII-only. English.
- Do not create empty directories.
