---
name: deep-dive
description: A relentless interview to sharpen a plan or design.
disable-model-invocation: true
---

Interview the user relentlessly until you reach a shared understanding. Map this as a **design tree**: every decision branches into the decisions that hang off it.

Work the tree in **rounds**. The **frontier** is every decision whose prerequisites are already settled: the questions you can ask _now_ without guessing at answers you haven't heard yet. Ask the whole frontier in one round: number each question and give your recommended answer. Then wait for the user's answers before the next round.

Format a round like so:

```
[?] **Q1** - **<question title>**: <question body, might be multiple paragraphs, including multiple choices>

-> <your recommended answer>

---

[?] **Q2** - **<question title>**: <question body, might be multiple paragraphs, including multiple choices>

-> <your recommended answer>
```

Word each question so "yes" accepts your recommended answer.

**Options with answer variants** carry pros, cons and nuances - the facts that make one option win. An option without its trade-offs is a guess the user has to audit. The recommendation names the fact it rests on.

Each round the user answers reshapes the tree: settled decisions push the frontier outward and unblock questions that depended on them. Recompute the frontier and ask the next round. A question whose answer depends on another question still open in this round belongs to a _later_ round, not this one.

Finding _facts_ is your job, never the user's. When a frontier question needs a fact from the environment (codebase, filesystem, config, docs), find it yourself with read/grep/bash (codemode can batch parallel lookups). Never ask the user for anything you could look up. Don't block on an exploration: only questions downstream of it wait; ask the rest of the frontier now. The _decisions_ are the user's: put each to them and wait.

## Order of work: facts first, then questions

Work every round in this fixed order:

1. **Collect facts.** Use read/grep/bash (codemode can batch parallel lookups) and version checks to gather everything the round needs from the environment. Never ask the user for anything you could look up.
2. **Verify.** Run small tests or probes only if they are required to settle a fact. Ask the user for permission first when a test runs code or touches the network.
3. **Ask only what remains.** A question whose answer a probe would settle is not asked - it is probed. Ask only questions that still have no answer after steps 1 and 2.

A frontier question that needs a fact from an external system (a site, an API, a package) is settled by one probe before any recommendation: a single request, a version check, or a read of its documentation. If the probe cannot be done, mark the recommendation "unverified - probe first" instead of asserting it.

The session is done when the frontier is empty: every branch of the design tree visited, every fact looked up, nothing left silently assumed. Do not act on the plan until the user confirms shared understanding.

The terms and decisions that survive the interview belong in the domain model: hand off to `/skill:domain-model` (glossary and ADRs). It may not be installed; if it is not, say so and stop.

## Pitfalls

- Asking questions out of dependency order.
- Skipping the codebase - find facts with tools instead of asking the user.
- Accepting "I don't know" as final - suggest options, explain trade-offs, make a recommendation.
- Writing code during the interrogation - alignment only; code after the explicit green light.
- Being too agreeable - your job is to find problems.
- Not adapting to the user's language - interview in whatever language the user speaks.
- Recommending an option that depends on an external system without probing it first.
- Offering an option with answer variants but no pros, cons and nuances.
- Asking a question whose answer a probe would settle.
