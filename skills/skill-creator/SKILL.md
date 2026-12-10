---
name: skill-creator
description: Create or improve a skill for pi. Use when the user wants a new skill, to edit an existing one, or to test/iterate a skill. Covers drafting, testing via manual runs, and iterative improvement.
---

# Skill Creator (pi-adapted)

A skill is a directory with `SKILL.md` (frontmatter + instructions) plus optional scripts/references/assets. Pi loads only name+description at startup; full body loads on `/skill:name` or model trigger.

## Core loop

1. **Understand intent** — what should the skill enable, when trigger, outputs, test cases.
2. **Draft** — write `SKILL.md` with concise frontmatter (`name`, `description`; optional `disable-model-invocation`). Body: steps + reference, in pi terms (tools: `read`, `grep`, `bash`, `edit`, `write`; no subagents/Skill tool/trackers).
3. **Test** — run the skill manually on 2–3 realistic prompts; inspect outputs; note failures.
4. **Improve** — generalize from failures, keep lean, explain the why, remove dead weight.
5. **Repeat** until the test prompts pass without failures, or the remaining gaps are documented as out of scope.

## Writing principles (pi)

- Keep always-loaded cost low: short description, short body; push detail behind pointers.
- Use pi tools only; avoid Claude-Code-only features (subagents, Skill tool, eval viewer, trackers) unless available.
- Completion criteria must be clear; avoid vague "understanding reached".
- Front-load the description's trigger words.

## Testing in pi

- Invoke with `/skill:name <prompt>` and observe.
- For each test case, note pass/fail and why; iterate.
- No automated grader required; manual review is enough for most skills.

## Improving

- Generalize, don't overfit to examples.
- Remove instructions that don't change behavior.
- Explain reasoning rather than rigid MUST/NEVER where possible.
- Split long skills: router + separate files reached by pointers.

## Validate and package

- Validate: `python scripts/quick_validate.py <skill-dir>` (checks frontmatter, name, description).
- Package: `python -m scripts.package_skill <skill-dir> [out-dir]` (zip for sharing). Run from the skill-creator directory.

Skills live in `~/.pi/agent/skills/<name>/` or `~/.agents/skills/<name>/`. `/reload` picks up edits.