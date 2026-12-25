---
name: property
description: Write property-based tests that check a rule over many generated inputs. Use when asked for property-based tests, fuzzing, Hypothesis or fast-check, or for parsers, encoders, sorting, money and date logic.
argument-hint: "[path | git range]"
---

# Property-based tests

Scope: `$ARGUMENTS`

Read `${CLAUDE_PLUGIN_ROOT}/references/rules.md` first and follow its steps. This file adds what is special to property-based tests.

Look for a rule that holds for every input:

| Rule | Example |
|---|---|
| Round trip | `decode(encode(x)) == x` |
| Always true of the result | sorted output has the same items; parts of a split bill add up to the total |
| Doing it twice changes nothing | `normalise(normalise(x)) == normalise(x)` |
| Two ways agree | the fast version equals the slow, obvious one |
| Related inputs | a larger order never costs less |
| Never crashes | any bytes give a value or a documented error |

If you cannot state such a rule without rewriting the code under test, use
`/testsie:unit` and say so.

## Rules

- Generate valid input by construction. Filtering most of it away hides how
  little was tested.
- Let the generator reach the awkward values: empty, zero, negative, huge,
  duplicates, Unicode, NaN where allowed.
- A failure shrinks to a small case. Add that case as an ordinary example test, and
  report it as a bug if the code is wrong.
- Keep runs repeatable: print the seed, and fix it on CI if the repo wants stable
  builds.
- Keep the example tests. They show intent; properties search for surprises.

Prove each property by breaking the code once. A property that survives obvious
breakage is too weak.
