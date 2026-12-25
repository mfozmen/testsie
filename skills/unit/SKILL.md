---
name: unit
description: Write unit tests that catch real bugs, cover 100% of the code in scope, and prove themselves with mutation testing. Use when asked to write, add or complete unit tests, or to raise coverage.
argument-hint: "[path | git range]"
---

# Unit tests

Scope: `$ARGUMENTS`

Read `${CLAUDE_PLUGIN_ROOT}/references/rules.md` first and follow its steps. This file adds what is special to unit tests.

A unit is a behaviour, not a class. Use real collaborators unless they are slow,
random or outside the process.

## Coverage: 100% of the scope

After writing tests for the behaviours, measure line coverage, and branch
coverage where the tool has it. Take each uncovered line or branch in turn:

- **A behaviour was missed.** Write its test, starting from the bug it catches.
- **Nothing can reach it.** Report it as dead code to delete. Show why: which
  check or which callers rule it out.
- **Only another level can reach it**, such as a process entry point or a real
  network call. Name the command that should cover it.

Never add an ignore marker, never bend a test to touch a line. Below 100%, the
report lists every remaining line with its reason. A true 94% beats a fake 100%.

## Mutation check

Coverage proves the lines ran, not that anyone would notice them break. Now
follow `${CLAUDE_PLUGIN_ROOT}/references/mutation.md` for the scope. The command is not finished until it has
run, or until the report says plainly that it did not and why.

## Report

```
unit: N tests in M files
coverage: lines X% (before Y%), branches X% (before Y%)
mutation: score X%, K killed, S survived, R rounds, <tool or by hand>

not covered:
- file:line  dead code | other level  why
survivors left:
- file:line  change  equivalent | not worth a test  why
bugs found:
- file:line  expected, actual
```

Leave out empty sections.
