---
name: session-snapshot
description: Compact the current conversation into a handoff snapshot the user can paste into a fresh session. Arguments describe what the next session will focus on. Use when the session is long or expensive.
disable-model-invocation: true
---

Write a handoff snapshot summarising the current conversation so a fresh session can continue the work with far less context. Print it in the chat as a single fenced markdown block, ready to copy and paste. Do not write a file and do not save it into the workspace.

Never rewrite or compact the conversation to save tokens: it drops the prompt cache and the next request is billed in full. The snapshot is the cheap way out - start a fresh session with it.

Start the document with the date and time you wrote it, and tell the next agent that every claim was true then but may have moved on: check any state (branches, PRs, issues) before acting on it.

Include a "suggested skills" section in the document, naming which skills the next agent should invoke via /skill:name.

Do not duplicate content already captured in other artifacts (specs, plans, ADRs, issues, commits, diffs). Reference them by path or URL instead.

Redact any sensitive information, such as API keys, passwords, or personally identifiable information.

If the user passed arguments, treat them as a description of what the next session will focus on and tailor the doc accordingly.

This is a one-shot snapshot, not a project state file. Durable state (open tasks, tech debt, decisions) belongs in the project's own state file, not here.

## Completion

The snapshot is done when:

- it opens with the date and time and the warning that claims may have moved on;
- it names what the next session focuses on and which skills to invoke;
- it references specs, plans, ADRs and commits by path instead of restating them;
- it contains no secrets, tokens or personal data;
- it is printed as one fenced block and no file was written.
