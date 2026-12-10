# Skill mechanics

The skill-specific branch of [`writing-for-agents`](SKILL.md). Everything else is in `SKILL.md`.

## Invocation

Two choices, trading the two loads:

- **Model-invoked**: keeps a `description`, so the agent can fire it and other skills can reach it. The description is an always-loaded context pointer: permanent context load for discoverability. Omit `disable-model-invocation`; write a model-facing description carrying the trigger branches.
- **User-invoked**: set `disable-model-invocation: true`. The description becomes human-facing (a one-line summary, no trigger lists). Zero context load, but the human must remember it exists.

Pick model-invocation only when the agent must reach the skill on its own, or another skill must. Otherwise make it user-invoked and pay no context load.

Shared reference needed by two user-invoked skills lives in neither: put it in a plain file outside the skill system.

## Splitting by invocation

Split off a model-invoked skill when you have a distinct leading word that should trigger it on its own, or another skill must reach it. You pay context load for the new description, so independent reach must be worth it.

## Router skills

When user-invoked skills multiply past what you can remember, a **router skill** — one user-invoked skill naming the others and when to reach for each — collapses that cognitive load to one entry. It can only hint, never fire them.
