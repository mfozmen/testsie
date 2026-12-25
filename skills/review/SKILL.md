---
name: review
description: Scan the existing tests of a repo for ones that are wrong, weak or worthless and write a report, without changing any test. Use when asked to review, audit or check the quality of tests.
argument-hint: "[path] [--mutate]"
---

# Test review

Scope: `$ARGUMENTS`. With none, every test in the repo. `--mutate` adds a mutation
run.

Read `${CLAUDE_PLUGIN_ROOT}/references/rules.md` for the bad-test list, and the project's language file in
`${CLAUDE_PLUGIN_ROOT}/references/languages/` for its traps. **Change nothing** but the report file.

## Steps

1. List every test file in scope and what kind each is: unit, integration, e2e,
   architecture, contract, property, load. Judge each by the rules of its kind; for
   any kind but unit, read `${CLAUDE_PLUGIN_ROOT}/skills/<kind>/SKILL.md`. An
   architecture test may assert that something is absent; a unit test may not.
2. Run the suite once if it runs without setup. Note failures, skipped tests and
   the slowest ones. If it does not run, say so and go on reading.
3. Read each test **together with the code it tests**. A test cannot be judged
   alone: open the code to see whether the class still exists, whether the value
   comes from a stub, whether the formula is copied.
4. For each test ask: which bug would turn this red? If there is none, it is
   broken. Be fair: a test that looks odd but catches a real bug is not a finding.
   When you cannot tell, change the code by hand in a temporary copy and see.
5. In a large repo, work folder by folder, starting with the code that changes most
   (`git log`). Say how far you got. Never call unread files clean.
6. With `--mutate`, follow `${CLAUDE_PLUGIN_ROOT}/references/mutation.md` and add the gaps and the tests that
   catch nothing.
7. Write `testsie-report.md` in the repo root, or beside an existing one if that is
   not from this command. Then give the user the summary and the worst findings.

## Report

```
# Test review

Read R of T test files. Suite: P passed, F failed, S skipped, or why it did not run.
Broken B, weak W, nit N.

What to do first: two or three sentences.

## Broken

### path/to/test:line  test name
Problem: what it does, in one sentence.
Why it matters: the bug that would get through.
Fix: delete | rewrite as ... | move to /testsie:<command>

## Weak
## Nit
## Not reviewed
```

The same problem in many tests is one finding with a list of places. Praise and
general advice stay out. If the tests are good, say so in one line.
