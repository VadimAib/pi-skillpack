---
name: spec-draft
description: "Turn the current conversation into a spec and save it locally: no interview, just synthesis of what you've already discussed."
disable-model-invocation: true
---

Take the current conversation context and codebase understanding and produce a spec. Do NOT interview the user; synthesize what you already know.

## Process

1. Explore the repo to understand the current state, if you haven't already. Use the project's domain glossary vocabulary and respect any ADRs in the area.

2. Sketch the seams at which you will test the feature. Prefer existing seams; use the highest seam possible. If new seams are needed, propose them at the highest point you can. Fewer seams is better - ideally one. Check with the user that these seams match their expectations.

3. Write the spec using the template below and save it to `.dev/specs/<feature-slug>/spec.md` (create the directory; ensure `.dev/` is in `.gitignore` - it is agent-facing, and the public tree gets only `AGENTS.md`). Tell the user the path.

<spec-template>

## Problem Statement

The problem the user is facing, from the user's perspective.

## Solution

The solution, from the user's perspective.

## User Stories

A long, numbered list. Format: `1. As an <actor>, I want a <feature>, so that <benefit>`. Cover all aspects of the feature.

## Implementation Decisions

- Modules built/modified
- Interfaces modified
- Technical clarifications
- Architectural decisions
- Schema changes
- API contracts
- Specific interactions

Do NOT include file paths or code snippets - they go stale. Exception: a prototype snippet that encodes a decision more precisely than prose (state machine, reducer, schema, type shape) may be inlined and noted as from a prototype.

## Testing Decisions

- What makes a good test (external behaviour only)
- Which modules will be tested
- Prior art for similar tests in the codebase

## Out of Scope

What is out of scope.

## Further Notes

Anything else.

</spec-template>
