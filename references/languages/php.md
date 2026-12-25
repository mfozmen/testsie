# PHP

| Need | Use |
|---|---|
| Runner | PHPUnit; Pest if the repo uses it |
| Coverage | `XDEBUG_MODE=coverage vendor/bin/phpunit --coverage-text` (Xdebug or PCOV); `--path-coverage` adds branches, Xdebug only |
| Mutation | Infection: `composer require --dev infection/infection` |
| Architecture | Deptrac; `arch()` in Pest |
| Integration | the framework's test case against the real database |
| E2E | Playwright; Laravel Dusk |
| Contract | pact-php |

## Mutation

```
XDEBUG_MODE=coverage vendor/bin/infection src/Cart.php --threads=4 --no-progress --logger-text=php://stdout
XDEBUG_MODE=coverage vendor/bin/infection --git-diff-lines --git-diff-base=origin/main
```

- "Escaped" means survived. Infection does not list the killing tests.
- `--test-framework-options="--filter=X"` did not narrow the mutant runs when
  tried. Check a suspect test by hand in a copy.
- Threads need tests that do not share a database.

## Traps

- `assertEquals` compares loosely (`"1"` equals `1`). Use `assertSame`.
- `expectException` goes before the call, and nothing after the call runs.
- Mocking a `final` class or a value object: use the real one.
