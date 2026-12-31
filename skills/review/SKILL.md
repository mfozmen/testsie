---
name: review
description: Scan the existing tests of a repo, or of one change, for ones that are wrong, weak or worthless and write a report, without changing any test. For a git range it also lists the missing cases and the coverage of the change. Use when asked to review, audit or check the quality of tests.
argument-hint: "[path | git range] [--mutate]"
---

# Test review

Scope: `$ARGUMENTS`. With none, every test in the repo. With a git range such as
`main..HEAD`, the tests the range touches plus the tests of the code it touches.
`--mutate` adds a mutation run.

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
7. With a git range, also check what the tests leave out:
   - **Missing cases.** List the behaviours of the changed code as in step 4 of
     `rules.md`, and look for a test of each. No test: a missing case. Name the bug
     it would let through; no such bug, no missing case.
   - **Coverage of the change.** Measure line and branch coverage with the command in
     the language file, and look only at lines the range added or changed. Give each
     uncovered one a reason: missing case, dead code (show what rules it out), or
     other level (name the command that covers it). If the coverage tool is not in the
     project, say so; do not add it.
     The tool measures the files on disk, so the end of the range must be the commit
     that is checked out, with no uncommitted changes in the files it touches. If not,
     leave coverage out and say why; check nothing out yourself. Send the tool's output
     to a temporary folder; if it cannot write elsewhere, run it in a temporary copy of
     the project. A coverage folder that is already there may be the user's.
8. Write `testsie-report.md` in the repo root, or beside an existing one if that is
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

## Missing cases
- file:line  case  the bug it would let through

## Coverage of the change
Lines X%, branches X% (or "not measured by this tool"), of the lines the range touched.
- file:line  missing case | dead code | other level  why

## Not reviewed
```

The two sections about the change appear only with a git range.

The same problem in many tests is one finding with a list of places. Praise and
general advice stay out. If the tests are good, say so in one line.
