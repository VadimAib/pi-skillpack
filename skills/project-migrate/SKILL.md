---
name: project-migrate
description: Bring an old project to the agent-facing architecture - thin AGENTS.md, .dev/ workspace, Pi-readable skills - without losing knowledge. Manual. Trigger words restructure repo, migrate old project, move docs to .dev, clean up agent files, make this repo pi-ready.
disable-model-invocation: true
---

# Project migrate: relocate, do not delete

Brings an existing project to the architecture this pack assumes: a thin `AGENTS.md`, a
`.dev/` workspace, skills in a path Pi reads, and a guard. It moves and splits; it does not
delete, and it does not rewrite from scratch.

Not this skill: creating the layer in a project that has none (`project-init`), deciding what
is wrong with the architecture (`arch-review`), writing a new skill (`skill-creator`).

## The three rules

1. **Analysis before questions.** Facts come from commands. A question is asked only where a
   command cannot answer.
2. **Relocate, do not delete.** A 384-line `AGENTS.md` is hard-won knowledge, not clutter.
   Every section gets a destination. Deletion is a separate decision, made after the
   migration, with the old file still in git.
3. **Consent per item.** Not "migrate the project" but "move this file there". A blanket yes
   is a signed blank cheque.

## Step 0. Safety net

Check for a git repository. If there is none, stop and ask where it is: migration without
history is a copy, and a copy cannot be reverted.

If there is one: require a clean tree, and make a commit before touching anything. The whole
migration then becomes one diff that reverts with one command.

Completion: a git repository exists, the tree is clean, and a pre-migration commit exists.

## Step 1. Analysis

Bounded: at most 20 commands. Inventory, not quality assessment - do not measure layer
boundaries, change amplification or feedback loop; that is `arch-review`.

| Block | What to look at |
|---|---|
| Structure | tree to depth 2; file count and size per top-level directory |
| Git | repository, branch, clean or dirty, last commit date, tracked files |
| Agent files | `AGENTS.md`, `CLAUDE.md`, `GEMINI.md`, `.cursorrules`, `.clinerules/`, `.opencode/`, `.pi/`, `.agents/`, `copilot-instructions.md`, `docs/`, `ARCHITECTURE.md`, `PROJECT*.md`, `GLOSSARY.md`, `DECISIONS.md`, `adr/` |
| Signals | sections named state / current / status / next steps inside `AGENTS.md`; reading order; references to other files |
| Foreign skills | skills under `.opencode/`, `.clinerules/`, other harness directories: name, description, size, scripts, tests |
| Duplication | headings that appear in both `AGENTS.md` and `PROJECT*.md` |
| Staleness | paths named in `AGENTS.md` that do not exist on disk |
| Language | share of non-ASCII lines |

Stop at 20 commands. If the picture is still incomplete, record the gap in `.dev/STATE.md`
and go to the questions with what you have.

Completion: every block has a fact or is marked `unverified`.

## Step 2. Evidence table

Show the human what was found before asking anything:

| File | Lines | Bytes | Git | Signal |
|---|---|---|---|---|

Completion: the table is shown and the human has seen it.

## Step 3. Decision frontier

From the evidence, list which of the eight decisions are open. A decision is closed when the
analysis answered it - do not ask a closed one.

| # | Decision | Open when |
|---|---|---|
| 1 | Source of truth | two copies exist |
| 2 | Git | no repository, or repository exists but tree is dirty |
| 3 | Map vs depth | `AGENTS.md` over 150 lines, or a `PROJECT*.md` exists |
| 4 | Skills | a foreign harness directory exists |
| 5 | Data vs docs | a directory over 1 MB or over 100 files |
| 6 | State | state lives inside `AGENTS.md` |
| 7 | History | completed plans or a changelog exist |
| 8 | Language | over 25% non-ASCII lines |

Plus scope: which paths this run may touch. Always open.

Question wording for each decision: `references/decisions.md`.

Completion: the open list is shown, and each closed decision names the fact that closed it.

## Step 4. Interview

One round. At most 8 questions plus scope. Each question carries a recommendation and the
fact it rests on, worded so "yes" accepts the recommendation. A question without a
recommendation is work handed to the human.

Ask at most once per decision. If a decision is still open after the answer, record it in
`.dev/STATE.md` and move on - do not re-ask in this run.

Completion: every open decision has an answer or is recorded as open.

## Step 5. Target tree

Show the current tree next to the target one. Name every move, split and new file. Nothing
executes before this is approved.

Completion: the human approved the target tree.

## Step 6. Section accounting

List every section of the old `AGENTS.md` and give each a destination: the new map, a doc in
`.dev/`, a skill, a rule, or `discard` with a reason. The number of destinations must equal
the number of sections.

This is the step that stops the migration from destroying the most valuable part - the
pitfalls and the hard rules.

Completion: every section has a destination and the counts match.

## Step 7. Execute

Per item, with consent:

- move with `git mv`, never copy and delete - history is the only undo;
- update every reference to a moved file: `AGENTS.md`, code, CI, other docs;
- split `AGENTS.md` by the accounting table, do not regenerate it;
- port skills into `.pi/skills/<name>/SKILL.md`, keeping their scripts and references;
- write `.pi/extensions/guard.ts` for the protected paths;
- update `.gitignore`.

Never move a file that is referenced somewhere until the reference is updated. Never touch a
directory classified as data.

Completion: every planned item is done or explicitly skipped with a reason.

## Step 8. Verify

- every path named in `AGENTS.md` exists;
- the check command runs;
- `git status` shows only the expected moves;
- no file was left unreferenced in `.dev/` without a reason.

Completion: all four pass, or the failure is reported with the exact error.

## Step 9. Report

What moved, what was split, what was left in place, what is still open. Name every file
touched and every file deliberately not touched.

Completion: the report covers every row of the target tree.

## Discipline

- Never delete in this run. Deletion is a later decision.
- Never touch a directory classified as data.
- Never rewrite `AGENTS.md` from scratch; assemble it from accounted sections.
- Never move without consent for that item.
- ASCII-only. English in the skill body; the project's own docs keep their language.
