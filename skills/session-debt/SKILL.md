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
| One-off | single, trivial, no recurring risk | not recorded - ask "record or drop?" |

Each entry carries: short title, exact reproduction (command, path or quote), a
kind line, and an acceptance check.

If a tool or doc behaves differently than assumed, it is a known limitation:
tech debt until it is actually fixed, not a task. If the fix belongs to another
project (a library, extension or tool this repo consumes), record it as tech
debt in that project's record - not as a task here. The mirror case stays a
task: a known fix in this project that you will do next is `## Next steps`,
even when you have already described the fix. If the item is about the
session's own process (how this session worked: re-ran the full suite, no
scoped target), it is a task - the improvement is the next step - even when
the fix is only sketched. Do not reclassify on facts you invented - the prompt
says what happened; whether a scoped target exists is unknown, not "no known
way". Within the current project, doubt between task and tech debt resolves
to task: a limitation with an actionable next step is a task; debt is for
limitations with no actionable next step yet.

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

The entry belongs to the project that owns the thing that must be fixed. If
that is not the current project and its path is named in the prompt or the
conversation, write there and say which path you used. If the path is not
known, ask - do not default to the current record, even when it has a
`.dev/STATE.md`.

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
- A live credential in the reproduction (a token, key or password): do not
  write even a redacted entry yet. Ask whether it is safe to record it
  redacted and whether the credential needs rotating first.
- Append; never rewrite the section or regenerate the file.

## Step 5. Never commit without an explicit request

Do not commit, tag or push anything. If the user wants the changes persisted,
they will ask.

## Ask, don't guess

Ask before writing when:

- the owner is ambiguous or outside the current project;
- the record location is unknown;
- the entry would land in a repo you did not open this session;
- the item is a one-off with no recurring risk - ask whether to record it;
- the only reproduction available contains a live credential;
- the fix is a literal one-spot correction of an existing fact (a doc line, a path, a version) that this session can make in a single edit - ask whether to fix it in place now instead of recording; record it only when the fix needs more than that one edit.

A wrong entry in the wrong repo is worse than a question.

## Completion

Every open item is either recorded in the correct owner's state file under the
correct section, or explicitly deferred with a question to the user. No secrets
were written. Nothing was committed.
