---
name: research-collect
description: Collect sources on a topic across multiple languages into a research folder. Manual. Trigger words research topic X across languages, collect sources for X, build a research folder Y. Single free-form request.
disable-model-invocation: true
---

# Research collect: single request -> research folder

## When to invoke

Invoke with `/skill:research-collect <topic> [optional hypothesis]`. Example:

`/skill:research-collect optimal project architecture`

Manual skill: always-on cost 0.

## Input

Single free-form request. Parse into:

- topic: what to research
- optional working hypothesis: claim to test

All output is written directly into the current working directory (where the agent is launched), no target folder and no topic subfolder:

- `sources/NN-slug.md` - one per source
- `00-overview.md` - synthesis
- `AGENTS.md` - local rules + map

## Step 1. Recommend categories

Analyze the conversation context and the topic. Recommend a list of up to 5 categories grounded in that context (not from a fixed list).

Show the proposed list to the user and wait for confirmation or correction before searching.

Completion: user has confirmed or corrected the category list.

## Step 2. Search

Search EN first, then the confirmed languages in order. Try multiple engines, tolerate rate limits (HTTP 202 -> retry later or switch engine). Prefer primary sources over translations. Note mirrors and machine translations explicitly.

For each source create `sources/NN-slug.md`:

- `- Category:` line (one of the recommended categories)
- URL
- language
- distilled key takeaways (bullets, no full-page dumps)
- "Relevance" section: only if a hypothesis was given; otherwise "general relevance to topic"

NN zero-padded, next free number. Append-only: never modify an existing source note.

Completion: every source note has category/URL/language/takeaways; relevance present iff hypothesis given.

## Step 3. Write 00-overview.md

Synthesis: verdict (only if hypothesis given), consensus vs disagreements (with numbers + sources), source index grouped by category.

Completion: index matches sources/ directory 1:1.

## Step 4. Write AGENTS.md

Local rules + map: what is where and for what, how to add a source, keep index in sync.

If `AGENTS.md` already exists in this folder, do not create a new one - read it,
report what is missing, and offer to add a sources-map section instead
(`project-init` Step 0 rule: never overwrite, add instead).

Completion: map names all files and the add-source rule; an existing AGENTS.md
was extended, never replaced.

## Discipline

- ASCII-only in the skill body and in all generated docs (except source titles, which keep their original language).
- Docs in English.
- Every figure carries units + the source it came from.
- Never modify an existing source note (append only).
- Update index + AGENTS.md map on every addition.

## Completion

Current directory passes checklist: EN + at least 2 other languages; every source note has category/URL/takeaways (+relevance iff hypothesis); 00-overview index matches sources/ 1:1; AGENTS.md maps files and add-source rule; no full-page dumps; categories come from context, not a fixed list.
