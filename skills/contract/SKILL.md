---
name: contract
description: Write contract tests that keep a service and its consumers in agreement about an API or a message format. Use when asked for contract tests or Pact, or when separately deployed services share an API.
argument-hint: "[path | git range]"
---

# Contract tests

Scope: `$ARGUMENTS`

Read `${CLAUDE_PLUGIN_ROOT}/references/rules.md` first and follow its steps. This file adds what is special to contract tests.

They fit when the two sides are deployed separately. If both sides ship together,
an integration test is enough: say so and stop. For a public API with unknown
consumers, check the responses against its OpenAPI schema instead.

Say which side this repo is, consumer or provider. A contract that only one side
checks protects nobody: name what the other side has to run.

## Consumer side

- Call the real client class, never a hand-made HTTP request.
- One interaction per test, with its own description and provider state.
- Include only the fields this consumer reads.
- Match by type. Match an exact value only where the consumer depends on it, such
  as an enum it branches on.
- Cover the error responses the consumer handles: 404, 409, validation errors.
- Fixed example values, so the contract file does not change on every run. No real
  tokens or personal data in it.

## Provider side

- Verify against the running provider with real routing and serialisation; stub
  only what lies behind it.
- Each provider state sets up its own data.
- Do not test the provider's business rules here.

Prove it by renaming one field the consumer reads: the check must fail.
Mention `can-i-deploy` if the repo uses a broker.
