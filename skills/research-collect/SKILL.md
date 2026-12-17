---
name: research-collect
description: Collect sources on a topic across multiple languages into a research folder. Manual. Trigger words research topic X across languages, collect sources for X, build a research folder Y. Single free-form request.
disable-model-invocation: true
---

# Research collect: single request -> research folder

## When to invoke

Invoke with `/skill:research-collect <topic> <target folder> [optional hypothesis]`. Example:

`/skill:research-collect optimal project architecture .dev/researches/architecture`

Manual skill: always-on cost 0.

## Input

Single free-form request. Parse into:

- topic: what to research
- target folder: where to write (default `.dev/researches/<topic-slug>/`)
- optional working hypothesis: claim to test

## Step 1. Recommend categories

Analyze the conversation context and the topic. Propose a list of up to 5 categories from the fixed taxonomy:

- Academic & research
- Standards & official documentation
- Vendor engineering
- Expert & practitioner
- Community & local-language resources

Show the proposed list to the user and wait for confirmation or correction before searching.

Completion: user has confirmed or corrected the category list.

## Step 2. Search

Search EN first, then the confirmed languages in order. Try multiple engines, tolerate rate limits (HTTP 202 -> retry later or switch engine). Prefer primary sources over translations. Note mirrors and machine translations explicitly.

For each source create `sources/NN-slug.md`:

- `- Category:` line (one of the confirmed categories)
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

Completion: map names all files and the add-a-source rule.

## Discipline

- ASCII-only in the skill body and in all generated docs (except source titles, which keep their original language).
- Docs in English.
- Every figure carries units + the source it came from.
- Never modify an existing source note (append only).
- Update index + AGENTS.md map on every addition.

## Completion

Folder passes checklist: EN + at least 2 other languages; every source note has category/URL/takeaways (+relevance iff hypothesis); 00-overview index matches sources/ 1:1; AGENTS.md maps files and add-source rule; no full-page dumps; category names only when they occur.
