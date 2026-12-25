# Rust

| Need | Use |
|---|---|
| Runner | `cargo test`; unit tests in a `#[cfg(test)]` module, public API tests in `tests/` |
| Coverage | `cargo llvm-cov` (`cargo install cargo-llvm-cov`); `--branch` needs nightly |
| Mutation | `cargo install cargo-mutants` |
| Architecture | crate boundaries and visibility first; `cargo-deny` for banned crates |
| Integration | testcontainers |
| Property | proptest |
| Contract | pact_consumer |

## Mutation

```
cargo mutants -f src/cart.rs
git diff main > d.patch && cargo mutants --in-diff d.patch
```

- Survivors: `mutants.out/missed.txt`. The changes: `mutants.out/diff/`.
- Killing tests are only visible in `mutants.out/log/`. Run a suspect alone with
  `cargo mutants -f src/cart.rs -- name_of_test`: all missed means it proves nothing.
- `unviable` mutants did not compile and do not count.

## Traps

- A bare `#[should_panic]` accepts any panic. Add `expected = "..."`.
- `assert!(r.is_err())` accepts the wrong error. Match the variant.
- Do not test what the type system already forbids.
- Tests share one process and run in parallel: no shared environment variables or files.
