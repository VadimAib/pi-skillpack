---
name: harness-retro
description: Review this session for harness gaps - friction a skill, rule or extension would prevent. Proposes ranked fixes with evidence, target and scope; changes nothing.
disable-model-invocation: true
---

# Harness retro

A **harness gap** is session friction the harness can prevent: a missing tool, a rule that was not there, a procedure the agent re-derived. This skill finds them, ranks them and recommends one. It is analysis only: no edits, no tests, no installs.

## 1. Scan the session

Read the conversation for friction. Signals:

- a command that failed, was blocked, or needed a workaround;
- the same command or file read repeated;
- the human correcting the agent, or re-explaining a constraint;
- a step done by hand that a procedure would fix;
- a rule obeyed in one project and forgotten in another.

Quote the exact command, error or correction. A friction without a quote is a feeling, not evidence.

Completion: every friction has a quote and a count (how many times, or how many turns it cost).

## 2. Keep only harness gaps

For each friction, ask two questions:

- **Recurrence**: did it happen more than once this session, or will any session of this kind hit it?
- **Ownership**: does the fix live in the harness (a rule, a skill, an extension), not in the project's code, config or docs?

Both yes -> a harness gap. Otherwise drop it and say why: a project bug, a one-off, a missing doc. A one-off typo is not a gap; a blocked command that will block again is.

Completion: every friction is either a gap or dropped with a reason.

## 3. Pick the target

Climb the ladder; stop at the lowest rung that works.

| Rung | Target | Use when |
|---|---|---|
| 1 | **Rule** - a line in `AGENTS.md` | a constraint the agent must obey every turn, stated in one sentence |
| 2 | **Skill** - a procedure | steps the agent follows on a trigger, too long for a rule |
| 3 | **Extension** - code | behaviour the prompt cannot enforce: a hook, a tool, a guard, a deterministic transform |

A rule is paid every turn; a skill only when it fires; an extension is code to maintain. Prefer the cheaper rung. An extension is justified only when the behaviour must be deterministic or the prompt cannot see the event.

Completion: every gap has one target and one line saying why the rung below is insufficient.

## 4. Pick the scope

| Scope | Where it lives | Test |
|---|---|---|
| **Project** | the project's `AGENTS.md` or `.dev/` | the wording names this project's paths or conventions |
| **Global** | `~/.pi/agent/AGENTS.md` or global skills | true for any project on this machine |
| **Pack** | this repo's `skills/`, README row, version | universal and worth publishing to strangers |

A local rule or skill that recurred in two or more projects is a **promotion** candidate: name the projects and the recurrence. Promotion is a proposal, not a move - the human decides.

Completion: every gap has one scope; every promotion names its evidence.

## 5. Cost and risk

For each gap, state:

- **Saves**: turns, tokens or failed commands, counted from the session - not invented;
- **Costs**: always-on tokens (a rule or description is paid every turn; a manual skill is 0), or code to maintain;
- **Failure mode**: the rule fires too broadly, the skill never fires, the extension breaks on another OS.

A proposal without a failure mode is a sales pitch.

Completion: every gap has a saving, a cost and a failure mode.

## 6. Rank and recommend

Order by saving x confidence / cost. Output one table, then one recommendation:

| # | Gap (evidence) | Target | Scope | Saves | Costs | Verdict |

Verdict: **do**, **defer** or **drop**. Recommend exactly one to do next and say what to drop. If the session had no harness gap, say so - an invented gap is worse than none.

Completion: the table is complete and exactly one row is recommended.

## 7. Stop

No edits, no tests, no installs, no version bumps. The output is the proposal. Ask which one to implement; then hand off. A skill named below may not be installed: name it as a suggestion, not a requirement.

- a new or edited skill or rule -> `skill-creator`;
- a problem to record in the owner's state file -> `session-wrap-up`;
- an extension -> the extension's own repo, with the evidence above.

Do not start implementing in the same turn.

Completion: nothing on disk changed and the human has the ranked list.
