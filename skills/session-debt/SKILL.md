---
name: session-debt
description: "Turn a session's problems into open tasks and tech debt in the owning project's .dev/STATE.md. Manual - invoke at the end of a session. Ask before writing when the owner is ambiguous or outside the current project."
disable-model-invocation: true
---

# Session debt: record problems into the project's state file

Converts the problems surfaced during a session into durable open items:
tasks under `## Next steps`, tech debt and decisions under
`## Open questions / tech debt`, in the owning project's `.dev/STATE.md`.

The skill's whole value is the **ask-before-write** decision. When the owner is
ambiguous or the problem lives outside the current project, it stops and asks -
it never guesses where to write.

## When to invoke

Invoke at the end of a session, once the work is done:

`/skill:session-debt <what went wrong, in free form>`

Manual skill: always-on cost 0.

## Step 1. Inventory what is open

Read the conversation and list every open question, task, tech debt item and
deferred decision - including the ones not named explicitly. Sources: the chat,
specs or plans produced this session, ADRs or glossary entries drafted, tickets
broken down.

If nothing is open, say so and stop.

## Step 2. Classify each item

| Kind | Test | Section |
|---|---|---|
| Task | known fix, do it next | `## Next steps` |
| Tech debt | known limitation, no fix yet | `## Open questions / tech debt` |
| Decision | two options, needs a choice | `## Open questions / tech debt` |

Each entry carries: short title, exact reproduction (command, path or quote), a
kind line, and an acceptance check.

## Step 3. Find the owner's record

For each item, name the project that owns it. The session's cwd is not the
answer by default - the failing file, extension or package may live in another
repo. Signals: the path in the error, the package name, the repo the file came
from.

Check in this order, stop at the first that exists:

1. `<owner>/.dev/STATE.md` - append under the section from step 2.
2. `<owner>/.dev/` docs - read `.dev/INDEX.md` for where notes live.
3. The project's issue tracker, if the user wants it public.
4. A TODO file the project already uses.

If none exists, ask: create `<owner>/.dev/STATE.md` (gitignored, agent-facing),
open an issue, or skip. Never invent a new tracker.

If the owner is not the current project, say so and ask for its path. Do not
write into the current repo because it happens to be open.

## Step 4. Write the entries

Append one entry per problem to the owner's record. Never rewrite a section or
regenerate the file.

Shape:

```markdown
### <short title> - <date>

<what happened, with the exact command, path or quote>

<why it recurs and what it costs>

Next: <the action, for a task>
Proposal: <the fix, for tech debt>
Options: <A vs B, for a decision>

Acceptance: <a command or check that proves it is done>
```

Rules:

- Reference existing artifacts by path or URL; do not restate a spec, a plan or
  a commit message.
- Keep the exact command or quote: it is the reproduction.
- No secrets, tokens, personal paths or names. Redact them.
- Append; never rewrite the section or regenerate the file.

## Step 5. Never commit without an explicit request

Do not commit, tag or push anything. If the user wants the changes persisted,
they will ask.

## Ask, don't guess

Ask before writing when:

- the owner is ambiguous or outside the current project;
- the record location is unknown;
- the entry would land in a repo you did not open this session.

A wrong entry in the wrong repo is worse than a question.

## Completion

Every open item is either recorded in the correct owner's state file under the
correct section, or explicitly deferred with a question to the user. No secrets
were written. Nothing was committed.
