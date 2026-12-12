# pi-skillpack

A growing pack of minimal, pi-native skills for the coding agent.

Each skill is a plain `SKILL.md` (plus optional supporting files) written for
[pi](https://github.com/earendil-works/pi): built-in tools only, no Claude Code
dependencies, no subagent or issue-tracker assumptions.

## Install

```bash
pi install npm:pi-skillpack
```

Or from git:

```bash
pi install git:github.com/VadimAib/pi-skillpack
```

Or try it for one run:

```bash
pi -e npm:pi-skillpack
```

## Skills

| Skill | Invocation | What it does |
|---|---|---|
| `grill-me` | manual | Relentless design-tree interview to sharpen a plan |
| `grill-with-docs` | manual | The same interview, writing glossary and ADRs as you go |
| `handoff` | manual | Compact the conversation into a handoff snapshot to paste into a fresh session |
| `dev-workspace` | manual | Local-only dev workspace: `.dev/`, `AGENTS.md`, `STATE.md`, gitignore block, npm `files` |
| `to-spec` | manual | Turn the conversation into a spec, saved locally |
| `to-tickets` | manual | Break a plan into tracer-bullet tickets with blocking edges |
| `context-budget` | manual | Keep a long session cheap: grep before reading, one heavy check per batch, never rewrite the conversation |
| `session-debt` | manual | Record the problems a session hit as open tasks or tech debt in the owning project's dev file; asks when the owner is another repo |
| `publish-check` | auto | What becomes readable by strangers before a push, a PR, a screenshot: personal paths, names, secrets, git metadata |
| `writing-for-agents` | auto | Reference for writing skills, `AGENTS.md`, and agent docs |
| `skill-creator` | auto | Draft, test, validate, and package a skill |

Manual skills run only via `/skill:<name>`; automatic ones can also be picked by
the model from their description.

## Layout

```
skills/
  <name>/
    SKILL.md          # frontmatter + instructions
    ...               # optional references, scripts, assets
```

## Adding a skill

1. Create `skills/<name>/SKILL.md` with `name` and `description` frontmatter.
2. Validate: `python skills/skill-creator/scripts/quick_validate.py skills/<name>`
3. Run `/reload` in pi and try `/skill:<name>`.

## License

MIT. See [LICENSE](LICENSE) and [THIRD-PARTY-NOTICES.md](THIRD-PARTY-NOTICES.md).
