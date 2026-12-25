# Python

| Need | Use |
|---|---|
| Runner | pytest; `unittest` if the repo uses it |
| Coverage | `pytest --cov=<package> --cov-branch --cov-report=term-missing` (pytest-cov) |
| Mutation | mutmut |
| Architecture | import-linter (`lint-imports`) |
| Integration | testcontainers-python; the framework's test client |
| E2E | Playwright for Python |
| Property | Hypothesis |
| Contract | pact-python |

## Mutation

```toml
[tool.mutmut]
source_paths = ["src/"]
only_mutate = ["src/shop/cart.py"]
```

```
mutmut run
mutmut results        # survivors
mutmut show <mutant>  # the change
```

- mutmut 3.10.0 does not say which test killed a mutant. The project README
  describes `record_all_killers`; that release ignores it. For a suspect test,
  set `pytest_add_cli_args_test_selection = ["tests/test_cart.py::test_x"]`,
  delete `mutants/` and rerun: no kills means the test proves nothing. "Could
  not find any test case for any mutant" means it never touches the code.
- Put this configuration back as it was when done.
- mutmut writes a copy of the tests to `mutants/`. Delete it, or a plain `pytest`
  fails with "import file mismatch".

## Traps

- `pytest.raises(Exception)` also accepts a typo's `NameError`. Name the type and
  use `match=`.
- Keep only the raising call inside the `with pytest.raises` block; later lines
  never run.
- `mock.assert_called_once` without parentheses checks nothing. Use
  `autospec=True` so a mock rejects calls the real object would reject.
- Patch where the name is used, not where it is defined.
- `assert (x, "message")` is a non-empty tuple and always passes.
- Use `tmp_path` and `monkeypatch`, not shared files or `os.environ`.
- Floats: `pytest.approx`.
