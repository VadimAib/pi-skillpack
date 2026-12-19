---
name: fork-verify
description: Test the open forks in a roadmap or decision log - write a test that pins current behaviour, run it, and mark each fork resolved or still a human decision. Manual - invoke when a roadmap lists forks.
disable-model-invocation: true
---

# Fork verify: turn open decisions into measured answers

A **fork** is an open decision with two or more options: a row in a roadmap, a
question in `.dev/STATE.md`, a "we will decide later" in a decision log. Many of
them are not decisions at all - the code already behaves one way, and a test can
say so. This skill finds the testable ones, pins them with a test, and leaves
only the genuine judgement calls for the human.

The rule that makes it honest: **a test documents current behaviour; it never
changes production code to pass.** If the test fails, the fork is real - report
it, do not fix it.

## When to invoke

`/skill:fork-verify <roadmap path or "from context">`

Manual skill: always-on cost 0. Invoke when a roadmap, state file or decision
log lists forks and you want to know which ones still need a human.

## Step 1. Inventory the forks

Read the named source, or the conversation when the argument is "from context".
Collect every open decision with its options and its current recommendation.

Sources, in order: the roadmap's fork register, `.dev/STATE.md`
`## Open questions / tech debt`, the decision log's open rows, the conversation.

For each fork record: id, question, options, what the code does today, and the
recommendation already written.

Completion: every open fork has an id, a question and a stated current behaviour.

## Step 2. Classify by testability

| Class | Test | Example |
|---|---|---|
| **Pinned** | the code already answers it; a test can assert the answer | "does compaction reset the budget?" - assert restore |
| **Absent** | the feature does not exist; a test can assert it is absent | "do we emit lifecycle events?" - assert no emit |
| **Config** | the answer is a file or flag, checkable without running code | "is CI configured?" - assert the workflow file |
| **Judgement** | value call, external dependency, or no consumer to design against | "which version to publish", "build an API nobody calls" |
| **Blocked** | needs a real environment, a provider, or a human credential | "does a real Pi child spawn?" |

Only Pinned, Absent and Config are candidates. Judgement and Blocked stay open
and are named as such - do not invent a test for them.

Completion: every fork has one class and a one-line reason.

## Step 3. Write the test

One test file per fork or per small group of related forks. Put it where the
project already keeps tests; if there is no test directory, ask before creating
one.

Rules:

- Assert the behaviour that exists, not the behaviour you would prefer.
- Name the fork in the file header and in each test title, so the link survives.
- Use the project's existing test runner and helpers. No new dependency.
- For an Absent fork, assert the absence directly (no emit, no file, no call) -
  a negative assertion is the evidence.
- For a Config fork, assert the file's content, not that it exists.

Completion: the test file exists, names its fork, and uses only the project's
existing tooling.

## Step 4. Run and classify the result

Run the project's check command, then the new test.

| Result | Meaning | Verdict |
|---|---|---|
| passes | the code already answers the fork | **RESOLVED** - record the answer |
| fails | the code does not match the assumption | **OPEN** - the fork is real; report the diff, do not fix |
| cannot run | missing environment, provider or credential | **BLOCKED** - say what is missing |

Then prove the test is not a no-op: break the behaviour deliberately (or invert
the assertion), confirm the test fails, and restore it. A test that cannot fail
is not evidence.

Completion: every new test has a verdict, and each RESOLVED test was shown to
fail when the behaviour is broken.

## Step 5. Record the answers

Write the result where the forks live, not in a new document:

- roadmap fork register: add a "resolved by test" column or a short section;
- `.dev/STATE.md`: move a closed question to `## Done`, one line with the test
  path and the date;
- decision log: only if the human approves a new row - a test result is
  evidence, not a decision.

Never rewrite the fork's options or the recommendation; append the measured
answer next to them.

Completion: every fork has its verdict recorded in the source that listed it,
and no decision-log row was written without approval.

## Step 6. Stop

No production code changed. No dependency added. No commit, tag or push.

Report one table:

| Fork | Class | Test | Verdict | Answer or what is missing |

Then state how many forks moved from "needs a decision" to "answered", and list
the ones that genuinely still need the human. A fork left open is a success of
the skill, not a failure - the point is to stop guessing.

Completion: the table is complete, the count is stated, and nothing outside
tests and the fork's own record changed.

## Ask, don't guess

Ask before writing when:

- the fork's source is ambiguous or lives in another repository;
- a test would need a new dependency or a new test directory;
- the "current behaviour" is a bug rather than a choice - fixing it is a
  separate task, not this skill's verdict;
- the fork is Judgement or Blocked: do not write a test that pretends to decide
  it.
