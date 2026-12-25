# Go

| Need | Use |
|---|---|
| Runner | `go test`, table-driven with `t.Run` |
| Coverage | `go test -coverprofile=c.out ./...`, then `go tool cover -func=c.out` |
| Mutation | gremlins: `go install github.com/go-gremlins/gremlins/cmd/gremlins@latest` |
| Architecture | arch-go |
| Integration | testcontainers-go, `net/http/httptest` |
| E2E | the built binary, or Playwright for a web UI |
| Property | `pgregory.net/rapid`; `go test -fuzz` for parsers |
| Contract | pact-go |

## Mutation

```
gremlins unleash -o gremlins.json ./internal/cart
gremlins unleash --diff main -o gremlins.json
```

- The kill list names the first failing test of each package only. Run a suspect
  alone: make the change by hand in a copy, then `go test -run '^TestX$'`.
- `TIMED OUT` and `RUN TIMED OUT` are not kills. Rerun that mutant alone with
  `--mutant <id>` before believing it.
- gremlins mutates conditions, arithmetic and logic, not returned values, so a
  100% score is weaker here than in other languages. Mutate the returned values
  by hand.

## Traps

- `go tool cover` counts statements. Aim for 100% of them; check branches with the
  mutation run. There is no built-in branch figure to quote.
- `t.Fatal` from another goroutine does not stop the test. Use `t.Error` there.
- Check both `err` and the value; use `errors.Is`, not the error string.
- `t.Helper()` in helpers, `t.TempDir()` and `t.Cleanup()` instead of `defer` chains.
- Run with `-race` when the code uses goroutines, and `-shuffle=on` once.
