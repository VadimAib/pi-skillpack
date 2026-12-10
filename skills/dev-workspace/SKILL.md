---
name: dev-workspace
description: Set up and maintain the local-only development workspace of a project — .dev/ folders, local AGENTS.md, .dev/STATE.md, .gitignore block, npm files whitelist. Works at any stage of a project and is safe to re-run. Use when a project is heading to GitHub or npm and its local dev material is scattered or missing.
disable-model-invocation: true
---

# dev-workspace

Gives a project one local-only workspace for dev material, excluded from git and npm. Re-runnable at any stage: each run applies what applies now, asks where the filesystem cannot answer, and leaves everything else alone.

## Canon

| Path | Purpose | Committed? |
|---|---|---|
| `.dev/docs/` | dev notes, design docs, journals | no |
| `.dev/tools/` | local scripts and helpers | no |
| `.dev/tmp/` | scratch files | no |
| `.dev/experiments/` | throwaway prototypes | no |
| `.dev/trash/` | things to delete later | no |
| `.dev/STATE.md` | durable state: open tasks, tech debt, decisions | no |
| `.dev/README.md` | generated index of what exists | no |
| `AGENTS.md` (root) | stable pointer to `.dev/` | no |
| `.pi/skills/` | local skills (pi discovers natively) | no |

Nothing here is ever committed or published.

## Two things that must not merge

- **`.dev/STATE.md`** — durable, curated, edited incrementally. Open tasks, tech debt, decisions, where we stopped. Read at session start, updated before ending.
- **`/skill:handoff`** — one-shot snapshot printed to chat, pasted into a fresh session. Never a file.

Never regenerate `STATE.md` wholesale: that destroys accumulated tech debt.

## Stages

Detect what applies, then ask only where the filesystem cannot answer.

| Signal | Unambiguous? | Action |
|---|---|---|
| `.git` exists | yes | write the ignore block |
| `.git` missing | **no** | ask once: will this project be under git? |
| `package.json` exists | yes | propose `files` |
| `package.json` missing | **no** | ask once: will this be published to npm? |

A "yes" writes the file now, before `git init` / `npm init`: `.gitignore` is harmless without git and correct the moment git exists.

Never run `git init` or `npm init`. Initialising a repository decides the project's fate, not a detail of the local workspace. Prepare the files and name the command to run next.

Re-running is the normal case: folders come and go, `README.md` is regenerated, everything else is left alone.

## Workflow

1. **Detect.** `ls -a`, check `.git`, `package.json`, existing `.dev/`. Read `.gitignore` and `package.json` when present. Ask only where the filesystem cannot answer. Completion: every applicable step known, no ambiguity left.

2. **Choose what to create.** Arguments name folders: `/skill:dev-workspace docs tmp` creates exactly those, no questions. Without arguments, ask once with a single compact checklist. Never create the whole tree by default. Completion: the set of folders is known.

3. **Create folders.** `mkdir -p` each chosen `.dev/<name>`. Never overwrite an existing file. Completion: each chosen folder exists.

4. **`.gitignore` block** — automatic whenever the project is or will be under git, never a checkbox. Static, written once, never touched again when folders come and go:
   ```
   # BEGIN pi-dev-workspace
   .dev/
   AGENTS.md
   .pi/skills/
   # END pi-dev-workspace
   ```
   If the markers exist, replace only what is between them. If the patterns exist without markers, adopt them: remove those three lines from wherever they sit, then write one block. Also drop now-redundant entries (`docs-dev/`, `DEV.md`, `DEVELOPMENT.md`, `.agent-docs.md`, `HANDOFF.md`) and any comment line left orphaned above them. Completion: exactly one block, no duplicate patterns anywhere in the file.

5. **`AGENTS.md`** — create once if absent, then never regenerate. Stable pointer, no folder enumeration, so it cannot go stale:
   ```
   # Local agent instructions (not committed)

   Local dev material lives in `.dev/` — read `.dev/README.md` before starting work.

   ## Rules
   - `.dev/` is local-only: never commit or publish it.
   - Read `.dev/STATE.md` at session start if it exists.
   - Update `.dev/STATE.md` before ending a session.
   ```
   Completion: file exists and names no folder that could disappear.

6. **`.dev/README.md`** — regenerate on every run from the folders that actually exist. Disposable, so a full rewrite is correct here:
   ```
   # Local dev workspace

   Local-only. Never committed or published.

   | Path | Purpose |
   |---|---|
   | `docs/` | dev notes, design docs, journals |
   | `STATE.md` | durable project state |
   ```
   Completion: every existing entry listed, no removed folder listed.

7. **`.dev/STATE.md`** — create once if absent:
   ```
   # State

   ## Goal / Context
   ## Done
   ## In progress
   ## Next steps
   ## Open questions / tech debt
   ## How to verify
   ```
   `Done` is pruned periodically; `Next steps` and `Open questions / tech debt` accumulate. Completion: file exists, never overwritten.

8. **`package.json` `files`** — only when the project will be published to npm. Show the proposed list, apply after one confirmation, never silently drop an existing array:
   - pi extension: `["<entry>.ts", "README.md", "LICENSE"]`, or `["src", ...]` for multi-file
   - pi skill pack: `["skills", "README.md", "LICENSE", "THIRD-PARTY-NOTICES.md"]`
   - generic node/ts: `["dist", "README.md", "LICENSE"]`
   Completion: `files` present and `.dev` absent from it.

9. **Verify** — run only what applies, and show the output rather than summarising it away:
   ```bash
   git check-ignore -v .dev/STATE.md AGENTS.md   # only when git is in play
   npm pack --dry-run                            # only when npm is in play
   ```
   `git status --short` must show no `.dev/` and no `AGENTS.md`. `npm pack` must not list `.dev/`. Completion: every applicable command shown, every one clean.

## Migration

Confirm per file:

| from | to |
|---|---|
| `docs-dev/` | `.dev/docs/` |
| `DEV.md`, `DEVELOPMENT.md`, `.agent-docs.md` | `.dev/docs/` |
| `HANDOFF.md` (a durable one) | `.dev/STATE.md` |

## Pitfalls

- Creating the full tree when the user asked for one folder.
- Overwriting an existing `AGENTS.md`, `STATE.md`, or any file.
- Enumerating folders in `AGENTS.md` — it goes stale the moment a folder is removed.
- Regenerating `STATE.md` from scratch and losing accumulated tech debt.
- Adding a `.gitignore` line per folder — `.dev/` already covers everything inside.
- Leaving duplicate or orphaned ignore entries after adoption.
- Editing `package.json` `files` without showing the proposed list first.
- Assuming a committed `AGENTS.md` exists — in this convention it never does.
- Running `git init` or `npm init` — prepare the files, name the command, let the user decide.
- Skipping the ignore block because `.git` is absent — ask instead of guessing.
