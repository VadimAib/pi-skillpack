# AGENTS.md template

Replace every `<...>`. Delete a section rather than leaving a placeholder. Target 60-100
lines; if it grows past that, the extra content belongs in a skill or in `.dev/`.

```markdown
# <project> - one line: what this is

## Commands

- `<install>` - install dependencies
- `<scoped test>` - one test file
- `<check>` - the full check before commit

## Layer map

- `<layer>` -> `<layer>` -> `<layer>`; reverse calls are not allowed
- All external access goes through `<path>`

## Boundaries

- Never write `<generated path>`, `<secrets path>`, `<prod config path>`

## Pointers

- Decisions: `.dev/adr/`
- Open tasks: `.dev/STATE.md`
- Deploy: `<path or skill>`

## Done

- `<check>` passes; report anything you could not run
```

## What does not belong

- A folder tree. The agent can run `ls`.
- A tech-stack description. The agent can read `package.json`.
- Generic advice ("write clean code", "be careful").
- Secrets, tokens, personal paths.
- A procedure longer than three lines. That is a skill.
