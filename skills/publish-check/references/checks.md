# publish-check command reference

POSIX `sh` commands. They run unchanged in Git Bash, Linux and macOS. Each section
names its own check.

## Remote visibility

```sh
gh repo view --json visibility                                  # if gh is installed
curl -s https://api.github.com/repos/OWNER/REPO | grep -m1 '"private"'
git remote -v                                                   # then ask once
```

`"private": false` is public. `404` means private **or** nonexistent - GitHub does not
distinguish them without auth - so ask rather than assuming either. With no answer, treat
"unknown" as public.

## Scope - what actually leaves

```sh
git status --porcelain
git log --oneline --not --remotes      # works with no upstream, also on the first push
git remote -v
```

## Patterns from the machine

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

## Tree and history, both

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

## Shapes - machine strings miss other people's data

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

## Metadata - the leak no content grep sees

```sh
git log --all --format='%h %an <%ae>' | sort -u
```

A real name, a corporate address or a timezone in an unpushed commit is a finding. Amend it
while it is local (`git commit --amend --reset-author`); after a push it needs a yes.

## Ignored and deleted

```sh
git ls-files -o -i --exclude-standard --directory   # ignored paths present; nothing printed = none
git log --all --diff-filter=D --name-only --format='' | sort -u   # deleted, still in history
git show <rev>:<path>                                  # read what it held
```

`-o -i` is the leak risk: an ignored file sitting in the worktree. `-c -i` instead lists
*tracked* files that match an ignore pattern - a config smell, not a leak, and it stays silent
about the untracked file that actually ships in a screenshot or a `zip -r`. `--directory`
collapses an ignored folder to one line; without it a repo with a large `.dev/` prints hundreds.

## Binaries and media

```sh
git ls-files -z | xargs -0 -n 50 grep -IL ''           # files with no text line: binary or empty
```

Empty files land in that list too - glance, do not report them. Whatever this prints is what
the report calls "not examined": a screenshot with a face, a tab or a taskbar name, a PDF
author, EXIF, absolute paths inside a binary.

## Local-only references

```sh
grep -v '^#' .gitignore | grep -v '^!' | sed 's:/$::' > /tmp/ignored-patterns.txt
git grep -n -I -F -f /tmp/ignored-patterns.txt -- .
```

Patterns come from .gitignore, not from the worktree, so a deleted .dev/ still counts.
 -F treats them literally: named paths like .dev and AGENTS.md match, globs like
 *.log do not. A hit is a tracked file naming a path the repo does not ship.

## Report, then publish

```sh
git rev-parse HEAD
git ls-remote origin HEAD    # equal after the push, or it is not published yet
```
