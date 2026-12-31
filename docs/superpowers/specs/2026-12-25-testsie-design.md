# testsie design

A Claude Code plugin that writes tests worth having, proves unit tests with
mutation testing, and reviews the tests a repo already has.

## Why

AI-written tests often exist only to raise coverage. The example that started
this: a unit test asserting that a deleted class does not come back. It tests
the repo's history, not the code's behaviour, and can never catch a real bug.

Coverage cannot see this. In Meta's study, 277 of 571 useful generated tests
would have been thrown away if judged by line coverage alone
(https://arxiv.org/html/2501.12862v1).

## The rule

Before writing a test, name the bug that would make it fail. No such bug, no
test. Everything else in the plugin serves this rule.

## Goals

- One command per kind of test, each with its own researched rules.
- 100% line coverage of the code in scope, and 100% branch coverage where the
  language's tool measures branches.
- Unit tests are checked by mutation testing before the command finishes.
- Existing tests can be scanned and reported on without being changed.
- Works in any language; dedicated rules for the popular ones.

## Anti-goals

- A test written only to reach a coverage number.
- Hiding uncovered code with ignore pragmas.
- Changing production code, or deleting existing tests, without being asked.

## Commands

Each is a skill, `/testsie:<name>`. Arguments are a path or a git range. With
no argument, writing commands use the code changed against the default branch
and ask if there is none.

| Skill | Job |
|---|---|
| `unit` | Unit tests, 100% coverage of the scope, then the mutation check |
| `integration` | Real database, queue, filesystem or HTTP boundary; Testcontainers where Docker is available |
| `e2e` | A few critical user journeys through the real UI or API |
| `arch` | Layers, cycles, forbidden dependencies, naming |
| `contract` | API agreement between separately deployed services |
| `property` | Invariants checked over generated inputs |
| `characterize` | Pins what legacy code does today, before a change |
| `load` | Smoke, average-load, stress, spike and soak scripts |
| `mutate` | The mutation check alone, on existing code and tests |
| `review` | Scans existing tests and writes a report. Changes no test |

A command says so and stops when its kind of test does not fit, for example
`contract` for two modules in one deployable.

## Shared steps for the writing commands

1. Detect language, runner and conventions from the repo. Follow them.
2. Run the existing suite. If it is already failing, report and stop.
3. List the behaviours to test, each with the bug it would catch.
4. Write the tests and run them.
5. Prove each test can fail: for `unit` the mutation check does this; for the
   others, break the behaviour once in a temporary copy and see the test fail.
6. Report what was written, what was not, and why.

If a test exposes a production bug, report it with the failing test. Do not
fix the code, and do not write a test that approves the wrong behaviour.

## `unit`: coverage

Coverage is a map of what is untested, never the reason for a test. For each
uncovered line or branch:

- a behaviour is missing: write its test;
- the code cannot be reached: report it as dead code to delete;
- it can only be reached at another level (process entry point, real network):
  report which command should cover it.

The report gives the real number. Below 100% it lists every remaining line
with its reason. Go's own tool measures statements only, so there the target
is statements and the mutation check covers the branches.

## `unit` and `mutate`: the mutation check

Scope is the code under test, not the whole repo.

- **Surviving mutant, real gap**: write the missing test, then rerun.
- **Surviving mutant, equivalent** (behaviour is unchanged): report it with the
  reason. Never write a test for it.
- **Test that kills nothing**: a suspicion, not a verdict. Tools stop at the
  first failing test, so other tests can look useless. Get the full kill list
  first, or run the suspect test alone. If it still kills nothing, read it.
  In `unit`, rewrite or delete it when this run created it. Otherwise report it.

At most three rounds; what is left goes in the report.

| Language | Tool | Full list of killing tests |
|---|---|---|
| JS/TS | StrykerJS | `disableBail` |
| C# | Stryker.NET | `disable-bail` |
| Python | mutmut | in the README, but ignored by 3.10.0; run suspects alone |
| Java/Kotlin | PIT | `fullMutationMatrix` with XML, partially supported |
| Go | gremlins | first killer per package only; run suspects alone |
| Rust | cargo-mutants | not documented; run suspects alone |
| PHP | Infection | not documented as a field; run suspects alone |
| Ruby | mutant | not documented; paid for commercial use, no Windows support listed |

If the tool is missing, ask before adding it to the project. If the answer is
no, or no tool fits, Claude makes the mutations by hand in a temporary copy of
the project, never in the working tree.

## `arch`

- "This must never depend on that" belongs here, not in a unit test. A class
  that was merely deleted needs no rule at all.
- A rule that matches no code must fail. ArchUnit does this by default; for
  other tools, prove the rule by adding a violation once and removing it.
- Existing violations are frozen where the tool supports a baseline, and
  listed in the report.

## `review`

Reads the tests in scope (default: all) and checks them against the rules of
their own kind. Runs the suite once; runs mutation only when asked with
`--mutate`, because it can take long.

What it looks for: no assertion or an always-true one, tests of deleted or
absent code, tests of mocks, tests tied to implementation details, tests
written for coverage, swallowed errors, disabled tests, sleeps, order or
shared-state dependence, unreviewed large snapshots, tests at the wrong level.

With a git range it reads the tests the range touches and the tests of the code it
touches, and also reports the missing cases and the coverage of the touched lines.
Coverage is measured only when the end of the range is checked out.

The report goes to `testsie-report.md` in the repo root. Each finding has
`file:line`, the problem, why it matters, the fix (delete, rewrite or move)
and a severity: **broken** (cannot catch a bug), **weak**, or **nit**. It
states how many test files were read out of how many exist.

## Layout

| Path | Role |
|---|---|
| `skills/<command>/SKILL.md` | The ten commands |
| `references/rules.md` | The rule, the shared steps, the bad-test list |
| `references/mutation.md` | The mutation check |
| `references/languages/*.md` | js-ts, python, java-kotlin, csharp, go, rust, php, ruby: runner, coverage, mutation, architecture and integration tools, exact commands, traps |
| `scripts/mutation_report.py` | Stdlib. Reads Stryker JSON or PIT XML; prints score, survivors and tests that killed nothing |
| `tests/` | Tests for the script |
| `evals/` | A small project with planted bad tests, the deleted-class test among them, and the findings expected from `review` |

## Done when

- `claude plugin validate --strict` passes and the script's tests pass in CI.
- `review` finds every planted bad test in the eval project and does not flag
  the good ones.
- `unit` runs end to end on a small JS and a small Python project: real
  coverage and mutation numbers, no planted dead code covered by a fake test.
- `devkit` lists testsie in `marketplace.json` and in its README.

## Decided by the user

Separate repo, listed in devkit; separate commands for unit, integration, e2e
and architectural tests plus other useful kinds; 100% coverage; mutation check
after unit tests; review of existing tests with a report; many languages,
popular ones first; the name.

## Builder's calls

- The eight languages, and the four extra kinds: contract, property,
  characterize, load.
- `review` never edits, and runs mutation only with `--mutate`.
- Three mutation rounds.
- Public MIT repo, like the other plugins.
- Claude Code only at first. OpenCode, npm and release automation can follow.
