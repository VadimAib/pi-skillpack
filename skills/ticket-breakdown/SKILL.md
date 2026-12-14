---
name: ticket-breakdown
description: Break a plan, spec, or the current conversation into a set of tracer-bullet tickets, each declaring its blocking edges, saved as one file per ticket locally.
disable-model-invocation: true
---

# To Tickets

## Process

### 0. Analyse and propose options (when the subject is unknown)

If the user has not specified what to break down into tickets (no spec path, no issue, no clear subject in the conversation), do not ask "what CLI tool?" in isolation. Instead:

1. **Analyse the context.** Scan the conversation for the problem to solve, the tech stack, the target audience, and any existing artefacts (specs, drafts, code).
2. **Propose all viable options.** Offer 3–7 options for what could be built. For each option state:
   - **Name** and **purpose** – what it is and what problem it solves.
   - **Pros** – the facts that make this option win.
   - **Cons** – the costs, trade-offs, and limitations.
   - **Nuances** – the deciding facts that tip the balance one way or another.
   - **Recommendation** – which option to pick and the exact fact it rests on.
3. **Ask the user to choose.** Present the options and ask: "Which option do you want to proceed with?" or "Propose your own variant."
4. **Only after a choice is made** proceed to step 1 (Gather context) with the chosen subject.

### 1. Gather context

Work from what is already in context. If the user passes a reference (spec path, issue number or URL), fetch it and read its full body and comments.

### 2. Explore the codebase

Use the project's domain glossary vocabulary and respect ADRs in the area. Look for prefactoring opportunities: "make the change easy, then make the easy change."

### 3. Draft vertical slices

Break the work into **tracer bullet** tickets.

<vertical-slice-rules>

- Each slice cuts a narrow but COMPLETE path through every layer (schema, API, UI, tests): vertical, NOT a horizontal slice of one layer.
- A completed slice is demoable or verifiable on its own.
- Each slice fits in a single fresh context window.
- Prefactoring comes first.

</vertical-slice-rules>

Give each ticket its **blocking edges**: the other tickets that must complete first. A ticket with no blockers can start immediately.

**Wide refactors are the exception.** A wide refactor is one mechanical change (rename a column, retype a shared symbol) whose blast radius fans across the codebase, so no vertical slice can land green. Sequence it as **expand-contract**: expand (add the new form beside the old), migrate call sites in batches sized by blast radius (each batch its own ticket blocked by the expand), then contract (delete the old form, blocked by every migrate batch). When batches can't stay green alone, let them share an integration branch that all block a final integrate-and-verify ticket.

### 4. Quiz the user

Present the breakdown as a numbered list. For each ticket show:

- **Title**: short descriptive name
- **Blocked by**: which tickets must complete first
- **What it delivers**: the end-to-end behaviour this ticket makes work

Ask: is the granularity right? Are the blocking edges correct? Should any tickets be merged or split? Iterate until approved.

### 5. Save the tickets

Write one file per ticket under `.dev/specs/<feature-slug>/issues/<NN>-<slug>.md` (create the directory; ensure `.dev/` is in `.gitignore` - it is agent-facing, and the public tree gets only `AGENTS.md`), numbered from `01` in dependency order (blockers first). Use the template below: one ticket per file, never a single combined file.

<local-ticket-template>

# <NN>: <Ticket title>

**What to build:** the end-to-end behaviour this ticket makes work, from the user's perspective, not a layer-by-layer implementation list.

**Blocked by:** the numbers/titles of the tickets that gate this one, or "None (can start immediately)".

**Status:** ready-for-agent

- [ ] Acceptance criterion 1
- [ ] Acceptance criterion 2

</local-ticket-template>

Avoid file paths or code snippets - they go stale. Exception: a prototype snippet that encodes a decision more precisely than prose (state machine, reducer, schema, type shape) may be inlined and noted as from a prototype.
