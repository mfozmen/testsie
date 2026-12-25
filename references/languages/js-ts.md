# JavaScript and TypeScript

| Need | Use |
|---|---|
| Runner | The one in the repo: Vitest, Jest, Mocha, `node --test`. New project: Vitest |
| Coverage | `npx vitest run --coverage --coverage.include='src/**'` (needs `@vitest/coverage-v8`); `npx jest --coverage` |
| Mutation | StrykerJS: `@stryker-mutator/core` plus the runner package, such as `@stryker-mutator/vitest-runner` |
| Architecture | dependency-cruiser, or ArchUnitTS inside the runner |
| Integration | Testcontainers for Node; `msw` for third-party HTTP |
| E2E | Playwright |
| Property | fast-check |
| Contract | Pact JS |

## Mutation

```
npx --no-install stryker run --testRunner vitest --reporters clear-text,json --disableBail -m "src/cart.js"
```

- Keep `--no-install`: without the package in the project, `npx stryker` downloads
  the abandoned `stryker` package and crashes.
- Lines: `-m "src/cart.js:10-40"`. A range cannot be combined with a glob.
- Report: `reports/mutation/mutation.json`. Kill list is complete with `--disableBail`.
- One test file against the mutants: `--testFiles tests/cart.test.js`.
- The `command` runner cannot say which test killed what. `node --test` needs it,
  or a run by hand.

## Traps

- Line coverage of 100% can hide half the branches: `return a ? b : c` is one
  line. Read the branch column.
- `expect(promise).rejects.toThrow()` needs `await` or `return`. Vitest 4 fails the
  test without it; Jest and older Vitest pass silently. An assertion inside
  `.then` or `.catch` of a promise nobody awaits is never guaranteed to run.
- `expect(() => f()).toThrow()` needs the arrow; `expect(f()).toThrow()` does not
  test it.
- `toBeTruthy` and `toBeDefined` accept almost anything. Assert the value.
- `vi.mock` and `jest.mock` are hoisted and shared by the file. Prefer passing
  the dependency in.
- Reset fake timers and mocks in `afterEach`.
- Types vanish at run time: do not test what `tsc` already rejects.
