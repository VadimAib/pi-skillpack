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
| `project-init` | manual | Set up the agent-facing layer: a thin `AGENTS.md`, a `.dev/` workspace, and a guard extension for protected paths. Asks before every write |
| `project-migrate` | manual | Bring an old project to the same architecture: analysis, a bounded interview, section accounting, per-item consent. Relocates, never deletes; refuses to run without git |
| `arch-review` | manual | Measure a project's structure on six dimensions and return a verdict - no change or at most 3 findings with options, route and cost; writes one ADR only when the decision is hard to reverse |
| `deep-dive` | manual | Relentless design-tree interview to sharpen a plan |
| `domain-model` | manual | Build the project's domain model: glossary of canonical terms and ADRs for hard-to-reverse decisions |
| `documentation` | manual | Document code changes after session goals are met. Use a scratch log during the session, write final docs once. |
| `session-snapshot` | manual | Compact the conversation into a handoff snapshot to paste into a fresh session; the cheap way out of a long, expensive one |
| `spec-draft` | manual | Turn the conversation into a spec, saved to `.dev/specs/` (agent-facing, gitignored) |
| `ticket-breakdown` | manual | Break a plan into tracer-bullet tickets with blocking edges, saved to `.dev/specs/` |
| `harness-retro` | manual | Review a session for harness gaps: friction a skill, rule or extension would prevent; proposes ranked fixes, changes nothing |
| `fork-verify` | manual | Test the open forks in a roadmap or decision log: write a test that pins current behaviour, run it, and mark each fork resolved or still a human decision |
| `session-debt` | manual | Turn a session's problems into open tasks and tech debt in the owning project's .dev/STATE.md. Asks before writing when the owner is ambiguous |
| `session-wrap-up` | manual | Wrap-up mode: stop deciding, inventory every open item, classify it, prune what is closed, append what is open, end with a session snapshot |
| `publish-check` | manual | What becomes readable by strangers before a push, a PR, a screenshot: personal paths, names, secrets, git metadata |
| `research-collect` | manual | Collect sources on a topic across multiple languages into a research folder; writes directly into the current working directory (where the agent is launched) |
| `skill-creator` | manual | Create, edit or delete a skill or a rule: trigger, cost, routing test, install, release |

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
