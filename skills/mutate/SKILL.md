---
name: mutate
description: Run mutation testing on existing code and tests, explain the surviving mutants and the tests that catch nothing. Use when asked to check test quality with mutation testing, or for Stryker, PIT, mutmut or cargo-mutants.
argument-hint: "[path | git range]"
---

# Mutation check

Scope: `$ARGUMENTS`. With none, the code changed against the default branch,
uncommitted work included.

Read `${CLAUDE_PLUGIN_ROOT}/references/mutation.md` and the project's language file in
`${CLAUDE_PLUGIN_ROOT}/references/languages/`. The bad-test list is in `${CLAUDE_PLUGIN_ROOT}/references/rules.md`.

Run the existing tests first; if they fail, stop. A large scope can take long: say
how many files are in scope and offer to narrow it before you start.

This command reports. It writes no tests unless the user asks; then close the real
gaps as `/testsie:unit` would.

```
mutation: score X%, K killed, S survived, <tool or by hand>

gaps, worst first:
- file:line  change  what a user would see, and the test that would catch it
equivalent:
- file:line  change  why no input can show it
tests that catch nothing:
- file:line  test  checked alone: yes | no  what to do
```
