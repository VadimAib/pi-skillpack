---
name: publish-check
description: "Before a push, a PR, an issue, a screenshot, a published page, or an answer carrying someone else's data: check what becomes readable by strangers - personal paths and usernames, names and emails, hostnames, private project and client names, third-party data, session dumps, git author metadata, secrets in the deleted history. Not for a local commit, a private branch or a push only you can read."
disable-model-invocation: true
---

# publish-check - nothing private reaches a public surface

Verified 2026-12-10 on Windows with Git Bash and `git` 2.56. Commands are POSIX `sh`: they run
unchanged in Git Bash, Linux and macOS. Each section names its own check.

## 0. When this runs

Before the surface becomes readable by strangers: a push to a remote they can read (a first
push publishes every commit), a pull request, an issue, a comment, a published page, a pasted
screenshot, an answer carrying someone else's data. Not for a local commit, a private branch,
or a push only you can read.

Is the remote public? Three ways down, cheapest first - see
`references/checks.md` # Remote visibility.

`"private": false` is public. `404` means private **or** nonexistent - GitHub does not
distinguish them without auth - so ask rather than assuming either. With no answer, treat
"unknown" as public.

## 1. Scope - what actually leaves

1. the diff - the working tree plus the commits the remote does not have
2. the history - everything that ships with the push, deleted files included
3. the artifacts - images, PDFs, build outputs, logs, screenshots, the clipboard

See `references/checks.md` # Scope - what actually leaves.

## 2. The allowed identity

From the human in this session, or from a local notes file that is not part of the published
tree - an ignored `AGENTS.md` is fine. A file inside the repository cannot whitelist itself:
what it "allows" is still a question. With no list, nothing personal is allowed.

## 3. Patterns from the machine

Built here, never remembered - see `references/checks.md` # Patterns from the machine.

An empty `-e ""` matches every line: on this repository it returned 986 of them, burying the
real hit. Unset values do the same. Add from the local notes: private project names, client
names, colleague names, internal hosts.

## 4. Tree and history, both

See `references/checks.md` # Tree and history, both.

Shapes, because machine strings miss other people's data - see
`references/checks.md` # Shapes.

Credentials that are not a private key, over the tree and then over `git rev-list --all` -
see `references/checks.md` # Credentials.

Metadata - the leak no content grep sees - see `references/checks.md` # Metadata.

A real name, a corporate address or a timezone in an unpushed commit is a finding. Amend it
while it is local (`git commit --amend --reset-author`); after a push it needs a yes.

Ignored and deleted - see `references/checks.md` # Ignored and deleted.

Binaries and media, which no content grep reads - see `references/checks.md` # Binaries and media.

Empty files land in that list too - glance, do not report them. Whatever this prints is what
the report calls "not examined": a screenshot with a face, a tab or a taskbar name, a PDF
author, EXIF, absolute paths inside a binary.

Beyond the patterns: third-party data in fixtures, session dumps and costs.

## 4b. Local-only references

A tracked file that points at a gitignored path is a dead pointer for anyone who clones
the repo: the file it names is not there. The fact may be fine; the pointer is not.

See `references/checks.md` # Local-only references.

Report every hit as file:line and ask whether it is intentional. A README line that says
"`.dev/` is local-only" is intentional; a code comment that says "see
`.dev/ARCHITECTURE.md`" is not, because the reader cannot.

## 5. What no command decides

- **Linkability.** Name the two details that together point at one employer, city or account,
  or say none - this is the anonymity check.
- **Removing a leak.** Unpushed commit: amend or reset, re-scan, push. Pushed commit: the
  rewrite breaks every clone, so get a yes. Third-party data: removing it is the owner's call.
- **Copyright against anonymity.** A real name in `LICENSE` is a public signature; decide once
  and check that nothing silently replaces it.

## 6. Report, then publish

- what was checked: tree with untracked, all N commits, metadata, and the binary list by name
  - or state "binaries and media not examined"
- the hit: file, line, category
- a hit stops the push until the human answers; "clean, checked tree and N commits" is a valid
  answer - say it rather than inventing a finding

See `references/checks.md` # Report, then publish.

## Related skills

`arch-review` reviews structure; this check reviews what leaves the repo. They cover different surfaces and neither replaces the other.
