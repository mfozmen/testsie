# testsie

A Claude Code plugin that writes tests worth having, and finds the ones that are not.

AI-written tests often exist only to raise coverage. They run the code, assert
something trivial, or check that a class deleted last month is still deleted.
testsie starts every test from one question: **which bug would make this fail?**
No such bug, no test.

## Install

```
/plugin marketplace add mfozmen/devkit
/plugin install testsie@devkit
```

## Commands

| Command | What it does |
|---|---|
| `/testsie:unit` | Unit tests with 100% coverage of the code in scope, then checked with mutation testing |
| `/testsie:integration` | Tests against a real database, queue, filesystem or HTTP service |
| `/testsie:e2e` | A few critical user journeys, through the real UI or API |
| `/testsie:arch` | Rules for layers, cycles and forbidden dependencies |
| `/testsie:contract` | Keeps separately deployed services in agreement about an API |
| `/testsie:property` | Checks a rule over many generated inputs |
| `/testsie:characterize` | Pins what legacy code does today, before you change it |
| `/testsie:load` | Load tests with pass or fail limits |
| `/testsie:mutate` | The mutation check alone, on code and tests you already have |
| `/testsie:review` | Scans existing tests and writes `testsie-report.md`. Changes no test. With a git range, also lists the missing cases and the coverage of the change |

Give a path or a git range: `/testsie:unit src/cart.ts`, `/testsie:mutate main..HEAD`.
With no argument, `review` reads every test, and the others use the code you
changed against the default branch.

## What 100% coverage means here

The goal is 100%, reached with tests that check behaviour. When a line is left,
testsie does not invent a test and does not hide the line. It tells you why: dead
code to delete, or code that only another kind of test can reach.

## The mutation check

After writing unit tests, testsie breaks the code on purpose, one small change at
a time, and sees whether a test goes red.

- A change nobody notices is a missing test. testsie writes it.
- A change that makes no difference to any input is reported, not tested.
- A test that never catches anything is checked alone, then rewritten or reported.

## Languages

JavaScript and TypeScript, Python, Java and Kotlin, C#, Go, Rust, PHP and Ruby have
their own tools, commands and traps in
[`references/languages`](references/languages). Other languages get the general
rules.

| Language | Mutation tool |
|---|---|
| JS/TS, C# | Stryker |
| Python | mutmut |
| Java/Kotlin | PIT |
| Go | gremlins |
| Rust | cargo-mutants |
| PHP | Infection |
| Ruby | mutant (paid for commercial code, no Windows) |

testsie asks before adding a tool to your project. If you say no, or none fits, it
makes the changes by hand in a temporary copy. The mutation report script needs
Python 3.

## What it will not do without asking

Change production code, delete tests that were already there, add dependencies, or
send load to anything but localhost. When a test exposes a bug, you get a report,
not a test that approves the wrong result.

## Development

```
python -m unittest discover tests
claude plugin validate --strict .
```

`evals/` holds small projects with planted problems, and `evals/expected.json` says
what the plugin should find. The comparison is done by eye. Copy one outside this repo, install its
dependencies, and run the command there with `claude --plugin-dir <this repo>`.

## Releasing

Set the same version in `package.json` and `.claude-plugin/plugin.json`, merge, then
`gh release create vX.Y.Z --generate-notes`. The `publish` workflow tests the tag and
publishes it to npm.

## Licence

MIT
