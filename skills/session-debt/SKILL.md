---
name: session-debt
description: Record the problems this session hit as open tasks or tech debt in the owning project's dev file. Asks where the debt belongs when the problem is in another repo. Invoke at the end of a session.
disable-model-invocation: true
---

# Session debt

A problem that cost steps this session will cost them again. Record it where the
owner will see it, not where the session happened to run.

## 1. Collect

List the problems the session hit: blocked commands, failed attempts, workarounds,
surprises, anything that cost an extra step. Show the list and ask which ones
matter. A one-off typo is not debt; a blocked command that will block again is.

Completion: the user confirmed the list.

## 2. Find the owner

For each problem, name the project that owns it. The session's cwd is not the
answer by default: the failing file, extension or package may live in another
repo. Signals: the path in the error, the package name, the repo the file came
from.

If the owner is not the current project, say so and ask for its path. Do not
write into the current repo because it is open.

Completion: every problem has one owner path.

## 3. Find the owner's record

Check in this order, stop at the first that exists:

1. `<owner>/.dev/STATE.md` — append under `## Open questions / tech debt` or
   `## Next steps`.
2. `<owner>/.dev/` docs — read `.dev/INDEX.md` for where notes live.
3. The project's issue tracker, if the user wants it public.
4. A TODO file the project already uses.

If none exists, ask: create a dev workspace with `/skill:dev-workspace`, open an
issue, or skip. Never invent a new tracker.

Completion: every problem has one destination, or an explicit skip.

## 4. Write the entry

One entry per problem:

```markdown
### <short title> — <date>

<what happened, with the exact command that failed or the workaround used>

<why it recurs and what it costs>

Proposal: <the fix, one or two sentences>

Acceptance: <a command or check that proves it is fixed>
```

Rules:

- Reference existing artifacts by path or URL; do not restate a spec, a plan or a
  commit message.
- Keep the exact command: it is the reproduction.
- No secrets, tokens, personal paths or names. Redact them.
- Append; never rewrite the section or regenerate the file.

Completion: every entry has a reproduction, a proposal and an acceptance check.

## 5. Verify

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
