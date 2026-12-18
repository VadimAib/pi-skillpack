# Decision templates

One question per open decision. Each carries a recommendation and the fact it rests on, and
is worded so "yes" accepts the recommendation. Replace every `<...>` with the measured value.

## 1. Source of truth

Two copies exist: `<A>` and `<B>`. Which is the source?

Recommend the copy that holds the agent material and the history. If only one is under git,
recommend that one as the source and the other as a published subset.

## 2. Git

No repository at `<path>`, or repository exists but tree is dirty. Where should it be?

Recommend initialising at the project root and committing the current state before any move.
If the tree is dirty, ask to commit or stash first. Migration without history cannot be reverted,
and a dirty tree cannot be reverted with one command.

## 3. Map vs depth

`AGENTS.md` is `<N>` lines and `<PROJECT*.md>` is `<M>` lines. What stays in the map?

Recommend: the map keeps identity, commands, layer boundaries, boundaries, pointers and the
definition of done. Depth moves to `.dev/` or a skill. A second map file is folded into the
first or becomes a doc behind a pointer.

## 4. Skills

`<N>` skills under `<foreign path>`. Pi reads `.pi/skills/`, `.agents/skills/`,
`~/.pi/agent/skills/` and `~/.agents/skills/` - not this path. Which to port?

Recommend porting every skill that still matches the code, and dropping the ones that do not.
Eval harnesses and iteration output are not skills: leave them in place or archive them.

## 5. Data vs docs

`<dir>` is `<size>` across `<N>` files. Data or documentation?

Recommend data when the directory holds corpora, PDFs, screenshots or generated output. Data
is never moved into `.dev/`; the map keeps a pointer to it.

## 6. State

State lives inside `AGENTS.md` (`<N>` lines). Where should it live?

Recommend `.dev/STATE.md`: Goal / Context, In progress, Next steps, Open questions. The map
keeps a pointer, not the state.

## 7. History

`<N>` completed plans and a changelog exist. What happens to them?

Recommend leaving them where they are and adding a pointer. Completed plans are history, not
state: they do not belong in the map and do not need moving.

## 8. Language

`<N>`% of lines are non-ASCII (threshold: over 25% means "many"). Normalise?

Recommend keeping the project's language and stripping only emoji and typographic dashes when
token cost matters. The ASCII rule is this pack's rule for its own skills, not for the
project's docs.

## Scope

Which paths may this run touch? Recommend the agent-facing files found in the analysis, and
nothing else. Data directories, build output and caches are out of scope by default.
