---
name: load
description: Write load and performance tests with clear pass or fail limits, from smoke to stress, spike and soak. Use when asked for load, performance, stress or k6 tests.
argument-hint: "[endpoint | path]"
---

# Load tests

Scope: `$ARGUMENTS`

Read `${CLAUDE_PLUGIN_ROOT}/references/rules.md` first and follow its steps. This file adds what is special to load tests.

A load test without a limit is a demo. Get the numbers first: expected traffic,
and the slowest acceptable response at p95 and error rate. Take them from an SLO,
from monitoring or from the user. If nobody knows, propose numbers, mark them as
guesses and ask.

**Never send load to production or to a service someone else owns without the
user's clear yes for that exact address.** Default to localhost.

| Kind | Question | Shape |
|---|---|---|
| Smoke | does the script work? | a few users, a minute |
| Average | do we meet the limit on a normal day? | ramp up, hold 5 to 60 minutes, ramp down |
| Stress | and on a bad day? | the same script, 50 to 100% more load |
| Spike | and when everyone arrives at once? | very short ramp to a very high load |
| Soak | does it leak? | average load for hours |

Write smoke and average. Add the others only for a risk the user named, and only
after average passes.

## Rules

- Use the tool in the repo; otherwise k6. For one function, use the language's
  benchmark tool instead.
- Put the limits in the script as thresholds, so that a miss exits with an error.
- Check the responses too: a fast error page is not a pass.
- Vary the data, or you measure the cache. Add realistic pauses.
- Look at percentiles, never at the average alone.
- Say what machine and data size the numbers came from. A laptop result is not a
  capacity plan.

Run the smoke test and show its output. Leave the long runs to the user, with the
command. Prove the threshold works by setting it impossibly low once, in the copy.
