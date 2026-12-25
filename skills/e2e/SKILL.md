---
name: e2e
description: Write a small set of end-to-end tests for the critical user journeys, through the real UI or public API. Use when asked for e2e, end-to-end, browser, Playwright or Cypress tests.
argument-hint: "[journey | url | path]"
---

# End-to-end tests

Scope: `$ARGUMENTS`

Read `${CLAUDE_PLUGIN_ROOT}/references/rules.md` first and follow its steps. This file adds what is special to end-to-end tests.

They are the slowest tests and the first to turn flaky, so there are few. List
the journeys whose failure would cost the business (sign in, pay, the one thing
the product is for), propose three to five, and say why each is there. Anything
a lower level can check goes there.

## Rules

- Use the tool in the repo. New project with a web UI: Playwright. API or CLI
  only: drive the running server or the built binary.
- Do what a user does and check what a user sees.
- Find elements by role, label or visible text, then by test id. Never by CSS
  class or XPath.
- Use assertions that wait: `await expect(locator).toBeVisible()`, never
  `expect(await locator.isVisible()).toBe(true)`.
- No fixed waits. Wait for the element, the response or the URL.
- Each test starts clean, with its own data and session, and passes alone. Set up
  data through the API, not by clicking.
- Sign in through the UI in one test. Elsewhere reuse a saved session.
- Do not test other people's sites. Stub payment and social login at the network,
  or use the provider's sandbox.
- No secrets in the test files; read them from the environment.
- Keep the trace or screenshot of a failure. Retries on CI only, and a test that
  passes on retry is flaky: report it.

Start the app and run the tests against it. A test you did not see pass is not
done. Then run the new tests five times in a row; if one fails, fix the cause.
Prove each test by breaking its journey once.
