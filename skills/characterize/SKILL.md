---
name: characterize
description: Pin down what legacy code does today, before changing it, with characterization tests. Use before refactoring untested or poorly understood code, or when asked for golden master, approval or characterization tests.
argument-hint: "[path | git range]"
---

# Characterization tests

Scope: `$ARGUMENTS`

Read `${CLAUDE_PLUGIN_ROOT}/references/rules.md` first and follow its steps. Two rules change here. The expected value comes from what the code
**does**, not from what it should do. And behaviour that looks like a bug is pinned
too, not left out. These tests are a safety net for a change,
not a statement that the code is right.

## Steps

1. Ask what change is coming, if it is not clear. Pin the behaviour around it, not
   the whole system.
2. Find where the code can be called without editing it. If that is impossible,
   propose the smallest safe edit (extract a parameter, wrap a call) and ask.
3. Call it with a real input and a wrong expectation. Run, read the actual value,
   write it into the test.
4. Name the test after what you learned: `rounds half down for refunds`.
5. Pick inputs that reach the branches near the change; use coverage to find the
   ones you missed.
6. Fix the clock, random values and ids, so two runs give the same output.
7. For large output, keep an approved file, small enough for a person to read, with
   changing parts replaced.
8. Run the mutation check in `${CLAUDE_PLUGIN_ROOT}/references/mutation.md` on the lines about to change. A
   survivor there is a hole in the net.

Behaviour that looks wrong: pin it, mark it `suspicious` in the test name or a
comment, and list it in the report. Someone may depend on it, so the user decides.

Say in the report which of these tests to replace with ordinary ones once the
change is done.
