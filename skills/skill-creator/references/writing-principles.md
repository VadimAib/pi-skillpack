# Writing principles

Reference for drafting a skill body or an AGENTS.md rule. Consulted while writing, not a step.

Use these when drafting any skill or rule body.

### Context pointers

A **context pointer** names out-of-context material and encodes when to reach it. A skill's description is one; a line in `AGENTS.md` naming a doc is the same object. Its wording, not its target, decides whether the agent reaches the material.

A pointer states what the material is and lists the **branches** that should trigger it. Every word costs on every turn, so prune harder than the body:

- Front-load the leading word.
- One trigger per branch; collapse synonyms.
- Cut identity the body already carries.

### The two loads

- **Context load**: always-loaded material (a skill description, an `AGENTS.md` line) - tokens and attention every turn.
- **Cognitive load**: the human remembering which documents exist and when to reach them. Not a cost to minimise; spend it where human judgement matters.

Material behind a pointer escapes context load at the price of the pointer's line; material with no pointer rides entirely on cognitive load.

### Information hierarchy

Two content types: **steps** (ordered actions) and **reference** (consulted on demand). Rank each piece:

1. **In-file step** - what the agent does, in order.
2. **In-file reference** - consulted on demand; a flat peer-set is fine.
3. **Disclosed reference** - a separate file behind a pointer, loaded only when it fires.

**Progressive disclosure** moves material down the ladder so the top stays legible. Branching is the test: inline what every branch needs, disclose what only some reach. **Co-location** keeps a concept's definition, rules, and caveats under one heading. **Sprawl** - a document too long even when every line is live - is cured by the ladder and by splitting by branch or sequence.

### Steps and completion criteria

Every step ends on a **completion criterion**:

- **Clarity**: can the agent tell done from not-done? Vague bounds ("understanding reached") invite premature completion. Sharpen the bound first; hide later steps only if it stays fuzzy and you observe the rush.
- **Demand**: how much it requires. "Every modified model accounted for" forces legwork where "produce a change list" does not.

The strongest criteria are checkable and exhaustive.

### Leading words

A **leading word** is a compact concept already in the model's pretraining that the agent thinks with (_lesson_, _fog of war_, _tracer bullets_). Repeated as a token, never a sentence, it anchors behaviour in few tokens. Prefer a pretrained word over a coined one.

Refactor restatements into leading words: "fast, deterministic, low-overhead" -> _tight_; "a loop you believe in" -> _red_.

**Negation** is the failure mode: steering by prohibition makes the forbidden behaviour more available. Prompt the positive target; keep a prohibition only as a hard guardrail, paired with the positive.

### Pruning

- One **source of truth per skill**; duplication inside a skill costs tokens and inflates
  prominence. Across skills, duplication is deliberate - see Independence in `SKILL.md`.
- The **environment** is a source of truth too (`package.json`, config, `--help`). A document restating it is a cache: keep only what the agent cannot look up.
- Check every line for **relevance**; without pruning, stale layers settle (**sediment**).
- Hunt **no-ops**: an instruction the model already obeys by default pays load to say nothing. Delete the whole sentence, not words from it. A leading word too weak to beat the default (_be thorough_) is a no-op; use a stronger one (_relentless_).

### Token efficiency

**All skills and rules must use ASCII only.** Non-ASCII characters (em dash, bullets, arrows, emoji) cost 2-3 tokens each vs 1 for `-`, `->`, `[OK]`. This applies to:

- Descriptions (always-loaded, paid every turn)
- Skill bodies (loaded on invocation)
- `AGENTS.md` rules
- Any document the agent reads

Replace before committing: em dash and en dash to `-`, bullets to `-`, arrows to `->`, emoji to bracketed tags (`[?]`, `[OK]`, `[X]`). Check:

```bash
grep -rn "[^[:print:][:space:]]" . || echo clean
```

