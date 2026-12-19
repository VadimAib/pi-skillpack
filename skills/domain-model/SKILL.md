---
name: domain-model
description: "Build the project's domain model: glossary of canonical terms and ADRs for hard-to-reverse decisions. Use during or after design, when terms need sharpening or decisions need recording."
disable-model-invocation: true
---

# Domain model

Actively build and sharpen the project's domain model as you design. Challenge terms, invent edge-case scenarios, and write the glossary and decisions down the moment they crystallise.

## File structure

Agent-facing dev material lives in `.dev/` (gitignored), never in the public tree.
The project root keeps only `AGENTS.md`.

Most repos have a single bounded context:

```
/dev/
|-- GLOSSARY.md
`-- adr/
    `-- NNNN-<slug>.md
```

If a `.dev/GLOSSARY-MAP.md` exists, the repo has multiple contexts; the map points to where each one lives. Create files lazily: only when you have something to write. Create `.dev/` (and a `.gitignore` line for it, if absent) on first use.

## During the session

- **Challenge against the glossary**: when the user uses a term conflicting with `.dev/GLOSSARY.md`, call it out.
- **Sharpen fuzzy language**: propose precise canonical terms for vague/overloaded words.
- **Discuss concrete scenarios**: stress-test domain relationships with specific edge cases.
- **Cross-reference with code**: when the user states how something works, check whether the code agrees; surface contradictions.
- **Update the glossary inline**: when a term is resolved, update `.dev/GLOSSARY.md` right there, in English. It must be devoid of implementation details. Format: [GLOSSARY-FORMAT.md](./GLOSSARY-FORMAT.md).
- **Offer ADRs sparingly**: only when all three are true - hard to reverse, surprising without context, result of a real trade-off. Use `.dev/adr/NNNN-<slug>.md`. Format: [ADR-FORMAT.md](./ADR-FORMAT.md). Write glossary entries and ADRs in English, ASCII-only. Before creating `.dev/adr/`, read `.dev/INDEX.md`: if the project declares its decision record there (for example Q1-Q44 rows in `.dev/ARCHITECTURE.md`), append to that record instead of starting a second journal.

## Pitfalls

- Declaring a term canonical before the code agrees with it - cross-check against the codebase first.
- Recording an ADR for a decision that is easy to reverse - apply the three-bar rule first.
- Glossary entries that describe implementation - a glossary states what a term means, not how it is built.
- Skipping the scenario step - edge cases are where the model breaks.
- Waiting until the end of the session to write entries - capture glossary and ADR items as they crystallise.
- Forcing one bounded context when the project has several - check `.dev/GLOSSARY-MAP.md` first.
- Translating canonical terms - keep the glossary in English; run the interview in the user's language.
