---
name: session-debt
description: Record the problems this session hit as open tasks, tech debt or decisions in the owning project's dev file. Asks where the debt belongs when the problem is in another repo. Invoke at the end of a session.
disable-model-invocation: true
---

# Session debt

A problem that cost time, tokens or a step this session will cost them again.
Record it where the owner will see it, not where the session happened to run.

## 1. Collect

A problem is anything that cost time, tokens or a step, or that will recur. The
list below is examples, not a closed set:

- a command that failed, was blocked, or needed a workaround;
- a wrong assumption about the setup: paths, tools, who owns what;
- a missing, stale or wrong document;
- an ambiguous requirement that caused rework;
- a skill or rule that did not fire, or fired wrongly;
- an environment quirk: encoding, shell, permissions, line endings;
- a process gap: a step that should have run and did not;
- a design question that needs a decision.

Show the list and ask which ones matter. A one-off typo is not debt; a blocked
command that will block again is.

Completion: the user confirmed the list.

## 2. Classify

Each problem is one of three, and the kind picks the section:

| Kind | Test | Goes to |
|---|---|---|
| Task | known fix, do it next | `## Next steps` |
| Tech debt | known limitation, no fix yet | `## Open questions / tech debt` |
| Decision | two options, needs a choice | `## Open questions`, or an ADR if the project keeps them |

If the project has no such sections, add them; do not invent a new file.

Completion: every problem has a kind and a section.

## 3. Find the owner

For each problem, name the project that owns it. The session's cwd is not the
answer by default: the failing file, extension or package may live in another
repo. Signals: the path in the error, the package name, the repo the file came
from.

If the owner is not the current project, say so and ask for its path. Do not
write into the current repo because it is open.

Completion: every problem has one owner path.

## 4. Find the owner's record

Check in this order, stop at the first that exists:

1. `<owner>/.dev/STATE.md` — append under the section from step 2.
2. `<owner>/.dev/` docs — read `.dev/INDEX.md` for where notes live.
3. The project's issue tracker, if the user wants it public.
4. A TODO file the project already uses.

If none exists, ask: create a dev workspace with `/skill:dev-workspace`, open an
issue, or skip. Never invent a new tracker.

Completion: every problem has one destination, or an explicit skip.

## 5. Write the entry

One entry per problem, shaped by its kind:

```markdown
### <short title> — <date>

<what happened, with the exact command, path or quote>

<why it recurs and what it costs>

Next: <the action, for a task>
Proposal: <the fix, for tech debt>
Options: <A vs B, for a decision>

Acceptance: <a command or check that proves it is done>
```

Rules:

- Reference existing artifacts by path or URL; do not restate a spec, a plan or a
  commit message.
- Keep the exact command or quote: it is the reproduction.
- No secrets, tokens, personal paths or names. Redact them.
- Append; never rewrite the section or regenerate the file.

Completion: every entry has a reproduction, a kind line and an acceptance check.

## 6. Verify

Show the diff of each file you changed. Confirm the file is local-only (`.dev/`
is gitignored) or, for an issue, that the URL is right. Do not commit without an
explicit request.

Completion: the user has seen every change.

## Ask, don't guess

Ask before writing when:

- the owner is ambiguous or outside the current project;
- the record location is unknown;
- the problem might be a one-off;
- the entry would land in a repo you did not open this session.

A wrong entry in the wrong repo is worse than a question.
