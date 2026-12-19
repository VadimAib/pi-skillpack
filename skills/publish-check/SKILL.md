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

Is the remote public? Three ways down, cheapest first:

```sh
gh repo view --json visibility                                  # if gh is installed
curl -s https://api.github.com/repos/OWNER/REPO | grep -m1 '"private"'
git remote -v                                                   # then ask once
```

`"private": false` is public. `404` means private **or** nonexistent - GitHub does not
distinguish them without auth - so ask rather than assuming either. With no answer, treat
"unknown" as public.

## 1. Scope - what actually leaves

1. the diff - the working tree plus the commits the remote does not have
2. the history - everything that ships with the push, deleted files included
3. the artifacts - images, PDFs, build outputs, logs, screenshots, the clipboard

```sh
git status --porcelain
git log --oneline --not --remotes      # works with no upstream, also on the first push
git remote -v
```

## 2. The allowed identity

From the human in this session, or from a local notes file that is not part of the published
tree - an ignored `AGENTS.md` is fine. A file inside the repository cannot whitelist itself:
what it "allows" is still a question. With no list, nothing personal is allowed.

## 3. Patterns from the machine

Built here, never remembered:

```sh
me="${USER:-$USERNAME}"    # $USER is empty in Git Bash, $USERNAME is not; the reverse on Linux and macOS
pc="$(hostname)"
name="$(git config --get user.name)"
mail="$(git config --get user.email)"
[ -n "$me" ] && [ -n "$pc" ] && [ -n "$name" ] && [ -n "$mail" ] ||
    echo "a pattern is empty: set it before grepping"
```

An empty `-e ""` matches every line: on this repository it returned 986 of them, burying the
real hit. Unset values do the same. Add from the local notes: private project names, client
names, colleague names, internal hosts.

## 4. Tree and history, both

```sh
git grep --untracked -n -I -F -e "$me" -e "$pc" -e "$name" -e "$mail" -- .
```

`--untracked` matters: plain `git grep` reads tracked files only, so a new file leaks while
the report says "tree checked".

The same patterns over every commit:

```sh
revs="$(git rev-list --all)"
[ -n "$revs" ] && printf '%s\n' "$revs" |
    xargs -n 50 git grep -n -I -F -e "$me" -e "$pc" -e "$name" -e "$mail"
```

`xargs` batches instead of building one command line, which Windows rejects near 800 commits.
The `[ -n "$revs" ]` guard keeps the report honest: on empty input `xargs` still runs the
command once, and `git grep` with no revision then scans the worktree instead of the history.

Shapes, because machine strings miss other people's data:

```sh
git grep --untracked -n -I -E \
    -e '[A-Za-z0-9._%+-]+@[A-Za-z0-9.-]+\.[A-Za-z]{2,}' \
    -e '[A-Za-z]:\\Users\\|/home/|/Users/' \
    -e '://[^/ ]+:[^/ ]+@' \
    -e '\b(10|192\.168|172\.(1[6-9]|2[0-9]|3[01]))\.[0-9]' -- .
```

Credentials that are not a private key, over the tree and then over `git rev-list --all`:

```sh
git grep --untracked -n -I -E \
    -e 'AKIA[0-9A-Z]{16}' -e 'gh[pousr]_[A-Za-z0-9]{20,}' -e 'sk-[A-Za-z0-9]{20,}' \
    -e 'eyJ[A-Za-z0-9_-]{10,}\.' -e 'BEGIN [A-Z ]*PRIVATE KEY' \
    -e '[?&](token|key|sig|X-Amz-Signature|access_token)=' \
    -e '(password|passwd|pwd)\s*[:=]' -- .
```

Metadata - the leak no content grep sees:

```sh
git log --all --format='%h %an <%ae>' | sort -u
```

A real name, a corporate address or a timezone in an unpushed commit is a finding. Amend it
while it is local (`git commit --amend --reset-author`); after a push it needs a yes.

Ignored and deleted:

```sh
git ls-files -o -i --exclude-standard --directory   # ignored paths present; nothing printed = none
git log --all --diff-filter=D --name-only --format='' | sort -u   # deleted, still in history
git show <rev>:<path>                                  # read what it held
```

`-o -i` is the leak risk: an ignored file sitting in the worktree. `-c -i` instead lists
*tracked* files that match an ignore pattern - a config smell, not a leak, and it stays silent
about the untracked file that actually ships in a screenshot or a `zip -r`. `--directory`
collapses an ignored folder to one line; without it a repo with a large `.dev/` prints hundreds.

Binaries and media, which no content grep reads:

```sh
git ls-files -z | xargs -0 -n 50 grep -IL ''           # files with no text line: binary or empty
```

Empty files land in that list too - glance, do not report them. Whatever this prints is what
the report calls "not examined": a screenshot with a face, a tab or a taskbar name, a PDF
author, EXIF, absolute paths inside a binary.

Beyond the patterns: third-party data in fixtures, session dumps and costs.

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

```sh
git rev-parse HEAD
git ls-remote origin HEAD    # equal after the push, or it is not published yet
```

## Related skills

`arch-review` reviews structure; this check reviews what leaves the repo. They cover different surfaces and neither replaces the other.
