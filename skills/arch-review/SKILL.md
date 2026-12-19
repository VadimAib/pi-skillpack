---
name: arch-review
description: "Review a project's structure and decide what to change. Manual. Trigger words: review architecture, audit project structure, why is this hard to change, architecture check, where is the friction."
disable-model-invocation: true
---

# Arch review: measure, decide, hand off

## When to invoke

Manual skill, always-on cost 0. Invoke with `/skill:arch-review <scope>`:

- `/skill:arch-review src/`
- `/skill:arch-review whole repo`
- `/skill:arch-review src/billing boundaries`

Not this skill: code style (linter), harness friction (harness-retro),
what leaks before a push (publish-check), recording a change (documentation).

## What this skill produces

A decision, not a report. This skill creates no measurement file and no audit table. It writes one ADR in `.dev/adr/` only when the verdict is hard to reverse - all three criteria: hard to reverse, surprising without context, real trade-off (see ADR-FORMAT.md).

| Verdict | What remains after the session |
|---|---|
| No change | Nothing |
| Change, reversible | Nothing. Hand off and do it |
| Change, hard to reverse | One ADR in `.dev/adr/` |

No audit file, no measurements table on disk, no entry in INDEX.md. Numbers
live in the conversation and, if an ADR is written, in its Context section -
only the numbers the decision rests on.

## Step 0. Scope

Parse the request into a scope: a path, the whole repo, or one named
dimension. If the scope is missing, or it is "everything" on a repo large
enough that the review cannot finish, ask once and stop.

Completion: the scope is a concrete path or a named dimension.

## Step 1. Orient

Read `AGENTS.md` and `README.md`. Find the single command that proves a
change is safe. Note the language(s), the top-level layout, and the entry
points.

Completion: you can name the check command and the top-level layout.

## Step 2. Measure

Measure, do not impressionise. For each dimension run a command and record
the number with its source. If a dimension cannot be measured, write
`unverified` and say why. Never guess.

| Dimension | Command | Red zone |
|---|---|---|
| Boundaries | grep imports across top-level dirs | a cycle, or UI imports DB |
| Change amplification | `git log --stat -50` -> median files per commit | median > 5 on small changes |
| Feedback loop | time the scoped test command | > 60s for one file |
| Discoverability | count entry points; list names for one concept | 3+ equal homes for one concept |
| Generated vs hand-written | find generated dirs, headers, ignore rules | generated edited by hand |
| Context surfaces | `wc -l AGENTS.md`; dead paths; duplicate rules | stale paths, >120 lines, rule in 3+ files |

Stop after 20 measurements, or when the top 3 findings stop changing.

Completion: every dimension has a number or `unverified`.

## Step 3. Decide

Rank by pain x frequency / cost. Keep at most 3 findings. Everything else
goes to `Rejected` with a reason.

If no dimension is in the red zone, the verdict is `No change` and the
review ends here. That is a valid, expected outcome, not a failure.

Completion: a verdict, and at most 3 findings, each with a number behind it.

## Step 4. Options

For each finding give 2-3 options with trade-offs, a recommendation that
names the fact it rests on, and the option "do nothing" with its cost.

Never recommend a rewrite where a test would do.

Completion: each finding has options, a recommendation, and a do-nothing line.

## Step 5. Route

Route each fix to exactly one surface:

- code change
- test (the invariant is checkable)
- linter rule (style or structure is checkable)
- AGENTS.md rule (non-obvious, not checkable)
- skill (a procedure)
- extension (must never happen)
- doc (a decision, a why)

Completion: every finding names one surface.

## Step 6. Record

- `No change` -> write nothing.
- Reversible change -> write nothing. Hand off.
- Hard to reverse -> write one ADR only when all three hold (hard to reverse, surprising without context, real trade-off - see ADR-FORMAT.md): `.dev/adr/NNNN-<slug>.md`, a title, 1-3 sentences of context, the decision, and the consequences. Create `.dev/` and its `.gitignore` line lazily if absent. Context = the numbers, Decision = what, Consequences = cost and risk. Before creating `.dev/adr/`, read `.dev/INDEX.md`: if the project declares its decision record there, append to it instead of starting a second journal.

Completion: nothing was written, or exactly one ADR path is named.

## Step 7. Hand off

Do not implement. Do not edit code, tests, rules, or `AGENTS.md`. Do not
commit. A skill named below may not be installed: name it as a suggestion,
not a requirement.

- a spec -> `/skill:spec-draft`
- tickets -> `/skill:ticket-breakdown`
- a decision record -> `/skill:domain-model`
- harness friction found on the way -> `/skill:harness-retro`

Completion: the next skill is named, or the review ends with `No change`.

## Output in chat

At most 10 lines:

```
Verdict: change | no change
F1 <dimension>: <number> (<command>)
   A: ... B: ... C: ...
   Recommend: A, because <fact>
   Route: <surface>. Cost: S | M | L
Rejected: <idea> - <reason>
Next: /skill:<name>
```

## Map delta

The review does not edit `AGENTS.md`. When a recommended change invalidates
the map, emit the exact lines to change:

```
Map delta (apply with the change):
- AGENTS.md: src/billing -> src/modules/billing
```

The implementer applies it in the same change, not as a follow-up.

## Discipline

- Every finding carries file:line, a command, and a number with units.
- No score. A single architecture score is fake precision and invites gaming.
- Do not review outside the declared scope.
- Do not restate what the linter, typechecker, or formatter already enforces.
- Unfamiliar is not wrong. A pattern you would not choose is not a finding
  unless it costs something measurable.
- The output must be shorter than the code it describes.
- ASCII-only. English.

## Pitfalls

- Reviewing everything at once and returning six shallow findings.
- Finding something because the skill exists. `No change` is allowed.
- Recommending a rewrite where a test would do.
- Writing a report. The artifact is a decision.
- Treating a pattern you dislike as a defect.
- Measuring with a command you did not run.

## Completion

The review is done when one of these is true:

- `No change`, with every dimension measured or marked `unverified`;
- at most 3 findings, each with evidence, options, a recommendation, a
  surface, and a cost;
- the next skill is named and nothing was implemented.
