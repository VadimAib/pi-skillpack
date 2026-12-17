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

Use these when drafting any skill or rule body.

### Context pointers

A **context pointer** names out-of-context material and encodes when to reach it. A skill's description is one; a line in `AGENTS.md` naming a doc is the same object. Its wording, not its target, decides whether the agent reaches the material.

A pointer states what the material is and lists the **branches** that should trigger it. Every word costs on every turn, so prune harder than the body:

- Front-load the leading word.
- One trigger per branch; collapse synonyms.
- Cut identity the body already carries.

### The two loads

- **Context load**: always-loaded material (a skill description, an `AGENTS.md` line) - tokens and attention every turn.
- **Cognitive load**: the human remembering which documents exist and when to reach them. Not a cost to minimise; spend it where human judgement matters.

Material behind a pointer escapes context load at the price of the pointer's line; material with no pointer rides entirely on cognitive load.

### Information hierarchy

Two content types: **steps** (ordered actions) and **reference** (consulted on demand). Rank each piece:

1. **In-file step** - what the agent does, in order.
2. **In-file reference** - consulted on demand; a flat peer-set is fine.
3. **Disclosed reference** - a separate file behind a pointer, loaded only when it fires.

**Progressive disclosure** moves material down the ladder so the top stays legible. Branching is the test: inline what every branch needs, disclose what only some reach. **Co-location** keeps a concept's definition, rules, and caveats under one heading. **Sprawl** - a document too long even when every line is live - is cured by the ladder and by splitting by branch or sequence.

### Steps and completion criteria

Every step ends on a **completion criterion**:

- **Clarity**: can the agent tell done from not-done? Vague bounds ("understanding reached") invite premature completion. Sharpen the bound first; hide later steps only if it stays fuzzy and you observe the rush.
- **Demand**: how much it requires. "Every modified model accounted for" forces legwork where "produce a change list" does not.

The strongest criteria are checkable and exhaustive.

### Leading words

A **leading word** is a compact concept already in the model's pretraining that the agent thinks with (_lesson_, _fog of war_, _tracer bullets_). Repeated as a token, never a sentence, it anchors behaviour in few tokens. Prefer a pretrained word over a coined one.

Refactor restatements into leading words: "fast, deterministic, low-overhead" -> _tight_; "a loop you believe in" -> _red_.

**Negation** is the failure mode: steering by prohibition makes the forbidden behaviour more available. Prompt the positive target; keep a prohibition only as a hard guardrail, paired with the positive.

### Pruning

- One **source of truth** per meaning; duplication costs tokens and inflates prominence.
- The **environment** is a source of truth too (`package.json`, config, `--help`). A document restating it is a cache: keep only what the agent cannot look up.
- Check every line for **relevance**; without pruning, stale layers settle (**sediment**).
- Hunt **no-ops**: an instruction the model already obeys by default pays load to say nothing. Delete the whole sentence, not words from it. A leading word too weak to beat the default (_be thorough_) is a no-op; use a stronger one (_relentless_).

### Token efficiency

**All skills and rules must use ASCII only.** Non-ASCII characters (em dash, bullets, arrows, emoji) cost 2-3 tokens each vs 1 for `-`, `->`, `[OK]`. This applies to:

- Descriptions (always-loaded, paid every turn)
- Skill bodies (loaded on invocation)
- `AGENTS.md` rules
- Any document the agent reads

Replace before committing: em dash and en dash to `-`, bullets to `-`, arrows to `->`, emoji to bracketed tags (`[?]`, `[OK]`, `[X]`). Check:

```bash
grep -rn "[^[:print:][:space:]]" . || echo clean
```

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
2. Run each in a fresh session with the skill installed. An automated harness: `.dev/tools/abtest/harness-retro-test.py` (a scenario is a prompt plus an expected outcome, run N times, scored on a checklist, not on the transcript's tone).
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

Release a pack version: bump `package.json`, `git push --follow-tags`, `npm publish --access public`, then a GitHub release from the tag. A removal is a breaking change; bump major.

Share one skill: `python -m scripts.package_skill <skill-dir>` from this directory.

## Report

For every create, edit or delete, state: the trigger, the always-on cost, the test that covers it, and the install/release step.
