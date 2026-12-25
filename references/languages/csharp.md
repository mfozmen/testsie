# C#

| Need | Use |
|---|---|
| Runner | The one in the repo: xUnit, NUnit, MSTest |
| Coverage | `dotnet test --collect:"XPlat Code Coverage"` (coverlet), Cobertura XML in `TestResults/` |
| Mutation | Stryker.NET: `dotnet tool install dotnet-stryker` |
| Architecture | ArchUnitNET, NetArchTest |
| Integration | `WebApplicationFactory`, Testcontainers for .NET |
| E2E | Playwright for .NET |
| Property | FsCheck, CsCheck |
| Contract | PactNet |

## Mutation

Run in the test project:

```
dotnet stryker --disable-bail -r json -r cleartext -m "**/Cart.cs"
```

- Lines: `-m "**/Cart.cs{10..100}"`, a character span rather than line numbers.
- Changed code only: `--since:main`.
- Report: `StrykerOutput/<timestamp>/reports/mutation-report.json`. Kill list is
  complete with `--disable-bail`. The report does not record that flag, so the
  script always warns; ignore the warning when this run used it.

## Traps

- `async void` tests can pass before they finish. Return `Task` and await.
- `Assert.ThrowsAsync` must be awaited.
- EF Core's in-memory provider is not a relational database: no constraints, no
  transactions. Use the real engine for queries.
- `Assert.NotNull(result)` alone proves little. Assert the value.
- xUnit builds a new class per test; static fields are still shared.
- Inject `TimeProvider` instead of reading `DateTime.Now`.
