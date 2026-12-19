---
name: skill-creator
description: Create, edit or delete a skill or a rule for pi. Covers writing principles, the four levers, routing test, install and release.
disable-model-invocation: true
---

# Skill and rule lifecycle

A skill is a directory with `SKILL.md`; a rule is a line in `AGENTS.md`. Same levers, different packaging. This skill is the procedure and the reference; there is no separate writing skill.

## The four levers

Every create, edit and delete answers the same four questions:

- **Trigger** - the words that make it fire. Front-load the leading word; one trigger per branch.
- **Always-on cost** - what it adds to every request. A description or a rule is paid every turn.
- **Duplication** - what the system prompt or another skill already says. One source of truth.
- **Invocation** - manual costs 0 tokens and needs the human to remember; auto costs its description every turn and must fire on the right branch.

## Writing principles

Drafting rules for a skill body or an `AGENTS.md` rule - context pointers, the two loads,
information hierarchy, completion criteria, leading words, pruning, token efficiency:
`references/writing-principles.md`. Read it before writing a body, not during a run.

## Independence

A skill must work when installed alone. That constrains what it may point at:

- No file from another skill's directory. Inline what you need, even when another skill
  holds a better copy.
- No `/skill:name` delegation to another skill - that is a hard dependency: the skill cannot run without the other skill installed. Inline the instruction instead.
- A handoff suggestion such as next, try `/skill:X` if it is installed is allowed: it names an optional next step, never a dependency, and says the skill may not be installed.
- No path into this pack's dev workspace (`.dev/tools/...`). A stranger does not have it.

Duplication across skills is the price of independence. Keep the copies consistent, not
shared. "One source of truth" applies inside a skill, not across the pack.

## Invocation choice

Manual (`disable-model-invocation: true`) unless the agent must reach it on its own or another skill must. Manual is the default for a deliberate human action.

Split off a model-invoked skill when you have a distinct leading word that should trigger it on its own, or another skill must reach it. You pay context load for the new description, so independent reach must be worth it.

When user-invoked skills multiply past what you can remember, a **router skill** - one user-invoked skill naming the others and when to reach for each - collapses that cognitive load to one entry. It can only hint, never fire them.

## Create

1. **Decide invocation.** Manual unless the agent must reach it on its own or another skill must.
2. **Write `SKILL.md`.** Frontmatter `name` + `description`; body of steps, each with a completion criterion. Follow the writing principles above. A rule is the same content as one line in `AGENTS.md`, with no frontmatter and no validator.
3. **Validate.** `python skills/skill-creator/scripts/quick_validate.py skills/<name>`.
4. **Install.** In a development setup where the repo holds the skill, junction `~/.pi/agent/skills/<name>` to `skills/<name>` so edits are picked up by `/reload`. On a plain install there is nothing to do: the skill is already where pi loads it from.
5. **Test.** Routing test and outcome test, below.
6. **README row and version.** Add the row; bump `package.json` if the pack is released.

Completion: the validator passes, the routing test fires, the outcome test passes, and the README row exists.

## Edit

1. **Read the current body** and the tests that covered it.
2. **Diff the behaviour** the edit changes.
3. **Re-run the tests** that covered it; a description or rule edit needs the routing test again.
4. **Keep the description's trigger intact** unless the trigger is the thing you are changing.

Completion: the old tests still pass, the new behaviour has a test, and the description still fires.

## Delete

1. **Prove it is a no-op** - the model already obeys it, or nothing reaches it.
2. **Remove the directory, the junction, the README row.** For a rule, remove the line and check nothing points to it.
3. **Version** - a removal is a breaking change for anyone who installed it.

Completion: no file, junction or README row remains, and the version reflects the removal.

## Test

### Routing test

Does the description fire on the right branch?

1. Write one prompt per branch the description claims.
2. Run each in a fresh session with the skill installed. A scenario is a prompt plus an
   expected outcome, run N times, scored on a checklist, not on the transcript's tone.
3. Count how many load the skill.

A description with four branches fired 0/3; single-branch descriptions with the trigger front-loaded fired 3/3. Split the description or front-load the trigger until each branch fires.

### Cost measurement

Always-on cost is measurable:

```bash
pi --agent-dir <agent-dir-with-skill> --print --mode json --no-session "hi" > with.jsonl
pi --agent-dir <agent-dir-with-skill> --print --mode json --no-session -ns "hi" > without.jsonl
```

The difference in `usage.input` is the context load. `-ns` drops every skill, so isolate one by pointing `--agent-dir` at a directory that holds only it. For a rule, compare with and without `-nc` (`--no-context-files`). A manual skill adds 0.

### Outcome test

Run the skill on a realistic prompt and check the result on the fixture, not on the transcript. One run is a smoke test; a decision the skill exists to make needs several runs and more than one model.

## Install and release

Junction (development loop):

```powershell
New-Item -ItemType Junction -Path '~/.pi/agent/skills/<name>' -Target '<repo>/skills/<name>'
Remove-Item '~/.pi/agent/skills/<name>'   # to remove; never rm -rf
```

Release a pack version: bump `package.json`, `git push --follow-tags`, `npm publish --access public`. Commits need an explicit human request - do not commit or push without it. No GitHub release: tags are the record. A removal is a breaking change; bump major.

Share one skill: `python -m scripts.package_skill <skill-dir>` from this directory.

## Report

For every create, edit or delete, state: the trigger, the always-on cost, the test that covers it, and the install/release step.
