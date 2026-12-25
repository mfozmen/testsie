# Ruby

Not tried on a real project while writing this file. Check commands against the
tools' docs.

| Need | Use |
|---|---|
| Runner | RSpec or Minitest, whichever the repo has |
| Coverage | SimpleCov with `enable_coverage :branch` |
| Mutation | mutant |
| Architecture | packwerk |
| Integration | request specs against the real database |
| E2E | Capybara, Playwright |
| Contract | pact-ruby |

## Mutation

```
mutant run --use rspec --usage opensource --require ./lib/person 'Person#adult?'
```

- **Licence**: free for public open source only. Commercial code needs a paid
  subscription. Tell the user before adding it, and use `--usage opensource` only
  when that is true.
- It supports Linux and macOS. Elsewhere, or without a licence, mutate by hand.

## Traps

- `expect { }.not_to raise_error` alone proves little.
- `allow_any_instance_of` and stubbing the object under test. Pass a double in.
- Use `instance_double`, so a stub of a missing method fails.
- `let!` and shared contexts can hide what a test needs. Keep it in the example.
