---
name: integration
description: Write integration tests for the places where code meets a real database, queue, filesystem or HTTP service. Use when asked for integration tests, repository or DAO tests, API endpoint tests or Testcontainers.
argument-hint: "[path | git range]"
---

# Integration tests

Scope: `$ARGUMENTS`

Read `${CLAUDE_PLUGIN_ROOT}/references/rules.md` first and follow its steps. This file adds what is special to integration tests.

They answer one question: does our code agree with the thing on the other side?
Find the boundaries first (queries, migrations, serialisation, queue messages,
files, HTTP clients and endpoints) and test those. A calculation that needs no
boundary belongs in `/testsie:unit`; say so and leave it out.

## Rules

- One boundary per test: the code that talks to it, and the real thing.
- Use the same engine and version as production. An in-memory stand-in (H2,
  SQLite for Postgres, EF in-memory) hides the bugs these tests exist for.
- Start it with Testcontainers when `docker info` works. Otherwise use the
  service the repo already sets up (compose file, CI service). If there is
  neither, say what is missing and stop. Never point a test at production or at
  a shared environment.
- On a service that was already running, create a new database or schema for the
  tests and use only that. Never migrate, clean or alter the one the app is
  configured to use: it may hold the developer's data.
- Services you do not own: a fake HTTP server at the network edge, not a mock of
  your own client class. `/testsie:contract` keeps that fake honest.
- Apply the real migrations, not a schema written for the tests.
- Each test creates its own data. Isolate with a rolled-back transaction or a
  clean-up before the test, not after it.
- Wait for a condition with a timeout. Never sleep.
- Test what only the real thing can show: constraints, null handling, time zones,
  text encoding, transactions and rollback, paging order, duplicate delivery,
  timeouts and error responses.

Keep them apart from unit tests the way the repo or its runner does (folder, tag
or name), so the fast suite stays fast.

Prove each test by breaking the boundary once, in the copy and against the test
database: a wrong column, a dropped constraint, a renamed field.
