---
name: session-wrap-up
description: "Switch the session into wrap-up mode: record open questions, tasks and tech debt into the project's dev file, refresh specs and tickets, and end with a handoff snapshot. Manual - invoke at the end of a session."
disable-model-invocation: true
---

# Session wrap-up mode

This skill switches the session into wrap-up mode. Stop deciding; record instead. The goal is to leave the project's state file current and the next session able to continue without re-discovering what is open.

## 1. Stop deciding; record instead

A decision that can wait is written as an open question for the next session, not settled now. Do not resolve open questions in wrap-up mode - inventory them and defer.

## 2. Inventory everything open

Scan the whole conversation and list every open question, task, tech debt item and deferred decision, including the ones the user did not name explicitly. Sources: the chat, any specs or plans produced this session, any ADRs or glossary entries drafted, any tickets broken down.

If nothing is open, say so and stop.

## 3. Classify each item

Classify each open item by kind and map to the section:

| Kind | Test | Section |
|---|---|---|
| Task | known fix, do it next | `## Next steps` |
| Tech debt | known limitation, no fix yet | `## Open questions / tech debt` |
| Decision | two options, needs a choice | `## Open questions` |

Use the same entry shape as the owner's state file: each entry carries a short title, a reproduction (exact command, path or quote), a kind line, and an acceptance check.

## 4. Find the owner's record

For each item, name the project that owns it. The session's cwd is not the answer by default - the failing file, extension or package may live in another repo. Signals: the path in the error, the package name, the repo the file came from.

Check in this order, stop at the first that exists:

1. `<owner>/.dev/STATE.md` - append under the section from step 3.
2. `<owner>/.dev/` docs - read `.dev/INDEX.md` for where notes live.
3. The project's issue tracker, if the user wants it public.
4. A TODO file the project already uses.

If none exists, ask: create `<owner>/.dev/STATE.md` (gitignored, agent-facing), open an issue, or skip. Never invent a new tracker.

If the owner is not the current project, say so and ask for its path. Do not write into the current repo because it happens to be open.

## 5. Write the entries

Append one entry per problem to the owner's record. Never rewrite a section or regenerate the file.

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

- Reference existing artifacts by path or URL; do not restate a spec, a plan or a commit message.
- Keep the exact command or quote: it is the reproduction.
- No secrets, tokens, personal paths or names. Redact them.
- Append; never rewrite the section or regenerate the file.

## 6. Prune what is closed

Before adding, remove what is already done. Read the owner's state file and check every item
under `## In progress`, `## Next steps` and `## Open questions / tech debt`: is it still open? A shipped task, a
fixed bug or a superseded decision is not state - it is history.

- Move a closed item to `## Done` as one line: what closed, the date, the commit or version.
- Delete an item that no longer matters, and say so in the chat.
- Never delete an item you cannot verify as closed. Ask instead.

Append is for new entries. The state file is a working set, not an archive: a file that only
grows stops being read.

Completion: every item left in the state file is still open, and each removal is named.

## 7. Refresh specs and tickets

If this session produced a spec (via `spec-draft`) or a ticket breakdown (via
`ticket-breakdown`), refresh them so they reflect the current state of the plan. Tell the user
the paths. Those skills may not be installed; if they are not, skip this step and say so.

## 8. End with a handoff snapshot

Write a handoff snapshot summarising this session so a fresh session can continue with far
less context. Print it in the chat as a single fenced markdown block, ready to copy and
paste. Do not write a file and do not save it into the workspace.

Start it with the date and time, and tell the next agent that every claim was true then but
may have moved on: check any state (branches, PRs, issues) before acting on it. Include a
"suggested skills" section naming which skills the next agent should invoke via `/skill:name`.
Do not duplicate content already captured in specs, plans, ADRs or commits - reference them by
path. Redact secrets, tokens and personal data.

This is a one-shot snapshot, not a project state file. Durable state (open tasks, tech debt,
decisions) belongs in the project's own state file, not here.

## 9. Never commit without an explicit request

Do not commit, tag or push anything. If the user wants the changes persisted, they will ask.

## Ask, don't guess

Ask before writing when:

- the owner is ambiguous or outside the current project;
- the record location is unknown;
- the entry would land in a repo you did not open this session.

A wrong entry in the wrong repo is worse than a question.