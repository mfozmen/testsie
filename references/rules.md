# Rules every testsie command follows

## The rule

Before writing a test, name the bug that would make it fail: "if someone
changes X to Y, this fails". No such bug, no test. Coverage shows what is
untested; it is never the reason a test exists.

## Steps for the commands that write tests

1. **Scope.** Use the path or git range in the arguments. With none, use the
   code changed against the default branch, uncommitted work included. If
   nothing changed, ask which code.
2. **Stack.** Read the manifest, the existing tests and the CI file. Use the
   runner, folders, naming and helpers already there. Then read the file for
   the language in `languages/`, next to this file: `js-ts`,
   `python`, `java-kotlin`, `csharp`, `go`, `rust`, `php`, `ruby`. For another
   language, apply these rules and look up its tools in their official docs.
   With no test runner in the project, propose one and ask.
3. **Baseline.** Run the existing tests. If they already fail, report it and
   stop: results on top of a red suite mean nothing.
4. **Behaviours.** List what the code promises its callers, each with the bug
   its test would catch: normal cases, boundaries (at, just below, just above),
   empty and invalid input, error paths. Take the promise from the callers,
   docs, types and names, not from what the code happens to do.
5. **Write and run** the tests.
6. **Prove each test can fail.** `unit` does this with the mutation check. In
   every other command, break the behaviour once and see the test go red, in a
   temporary copy of the project set up as in "By hand" in `mutation.md`, next to
   this file. The user's own files, uncommitted work included, stay untouched:
   never break code there, and never use `git checkout`, `git restore`,
   `git stash` or `git reset` on them.
7. **Report** what was written, what was not, and why.

Ask before adding a dependency to the project. Never change production code,
never delete a test that existed before, unless the user asks.

**A test that exposes a bug.** If the code contradicts its own promise, do not
write a test that approves the wrong result, and do not fix the code. Leave
that test out of the suite and put it in the report with the actual result.

## Writing them well

- Test through the public interface, as a caller would. Never make something
  public, or reach into privates, only to test it.
- Check the result or the state, not which internal calls were made. Check a
  call only when the call is the behaviour: an email sent, a payment taken.
- Use real objects. Replace only what is slow, random or outside the process:
  network, clock, randomness. Never mock the unit under test.
- One behaviour per test, named after it: `rejects a negative total`, not
  `test_shipping_2`. Everything the reader needs is visible in the test.
- No branches or loops in a test. Many inputs for one rule: the runner's table
  or parametrised form.
- Write expected values out. Never compute them with the formula under test.
- For an error, check its type and the part of the message or code that callers
  rely on.
- Tests pass alone, in any order and in parallel. No sleeps, no real clock, no
  shared mutable state.

## Bad tests

**Broken**: cannot catch a real bug in what it claims to test.

| Test | Tell |
|---|---|
| Tests history | Asserts that a deleted class, function, file or field is still gone. It guards an old commit, not a behaviour. Delete it. If it stands for a lasting rule ("nothing may depend on X"), it belongs in `/testsie:arch` |
| Always true | `expect(true)`, a value compared with itself, an assertion that never runs: after a return, in an uncalled callback, in an un-awaited promise, in a `catch` that may never be entered |
| Tests the mock | The asserted value comes straight from a stub in the same test |
| Tests the language or framework | A constant equals itself, a getter returns the field, the ORM saves |
| Swallows failure | `try` with an empty `catch` around the assertion |

**Weak**: catches some bugs, misses or invents others.

| Test | Tell |
|---|---|
| No assertion | Only runs the code, so it checks at most "does not throw". Fine when not throwing is the documented promise, as for a validator |
| Copies the formula | Expected value computed the way the code computes it, so a mistake in the formula is in both |
| Change detector | Breaks when the code is refactored and the behaviour is the same: call order, private state, exact internal calls |
| Written for coverage | Executes many lines and asserts one trivial thing about them (`not null`, `is defined`) |
| Flaky by design | Sleep, real clock, randomness without a seed, real network, dependence on order or on another test's data |
| Snapshot nobody reads | Large snapshot standing in for a named expectation |
| Wrong level | A unit test that needs a database, an e2e test that checks a calculation |
| Disabled | Skipped with no reason, or with a reason that no longer holds |

**Nit**: vague name, duplicate of another test, noisy setup.
