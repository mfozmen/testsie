# The mutation check

Break the code on purpose, one small change at a time, and see whether a test
goes red. A mutant that survives is a bug the tests would let through.

## Run it

1. Mutate only the code in scope. Commands and options per language are in
   `languages/`, next to this file.
2. If the tool is not in the project, ask before adding it. If the user says
   no, or no tool fits, mutate by hand (below).
3. Turn off bail where the table in the language file says it exists, so every
   killing test is recorded.
4. For Stryker (JS and .NET), PIT and gremlins, read the report with
   `python <plugin>/scripts/mutation_report.py < <report>`, `<plugin>` being the
   parent of this file's folder (`python3` where `python` is missing). PowerShell has no
   `<`: wrap the command in `cmd /c "..."`. Do not load the raw report.
   The other tools list survivors themselves.
5. Delete what this run created (reports, `mutants/`, sandboxes), git-ignored or
   not, and nothing that was there before. Never commit it.

Under `/testsie:review` and `/testsie:mutate` this check only reports: write no
test, and make any config change the tool needs in a temporary copy.

## Read the survivors

Look at each one and say what a user would see if that change shipped.

- **Real gap**: a wrong result nobody notices. Write the missing test, or
  sharpen a weak one.
- **Bug**: the mutant matches the documented behaviour and the code does not. The
  survivor is the fix. Report it; do not write a test that kills it.
- **Equivalent**: no input can show a difference, such as `>=` against `>`
  where both give the same value. Name the reason in the report. Never write a
  test for it and never add an ignore comment to the code.
- **Not worth a test**: log text, debug output. Say so in the report.

"Equivalent" needs an argument, not a feeling: try to find an input that tells
the two apart before using the word.

Then rerun. Stop after three rounds and report what is left.

## Read the tests that killed nothing

This is a suspicion, not a verdict.

- Tools stop at the first failing test, so a good test can look idle because
  another one ran first. When the script or the language file says the list is
  partial, run the suspect alone against the mutants, or mutate by hand.
- Two tests can kill the same mutants. That is overlap, not a broken test.
- A test of code outside the scope never runs mutated code, and that is normal. A
  test that imports the scoped code and still never runs it is a strong suspect:
  this is where "the deleted class is still gone" shows up.
- A test without assertions can still kill mutants that crash. A kill does not
  clear it; read it against the bad-test list.

If a suspect still kills nothing, read it. A test this run wrote: rewrite or
delete it. A test that was already there: report it.

## By hand

1. Copy the project to a temporary directory, installed dependencies and
   uncommitted files included. Never mutate the user's working tree.
2. Run the tests there first. They must pass. Then break one covered line in the
   copy and see a test go red. If none does, the copy is importing the original
   project (an editable Python install or a workspace link): install it again
   inside the copy.
3. Pick changes that a tired developer could make in the scoped code: flip a
   comparison, move a boundary by one, swap `and`/`or`, return a default,
   delete a call, drop an error, swap two arguments. At least one for each
   branch and each returned value.
4. Apply one, run the tests that cover it, note killed or survived and by
   which tests, restore the file, apply the next.
5. Delete the copy. Report the list, and say it was a hand-picked sample, not a
   full score.
