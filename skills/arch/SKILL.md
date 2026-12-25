---
name: arch
description: Write architecture tests, automated rules for layers, dependency cycles, forbidden dependencies and naming. Use when asked for architectural tests, ArchUnit, dependency rules or fitness functions.
argument-hint: "[path | rule in words]"
---

# Architecture tests

Scope: `$ARGUMENTS`

Read `${CLAUDE_PLUGIN_ROOT}/references/rules.md` first and follow its steps. This file adds what is special to architecture tests.

They keep a decision true after everyone has forgotten it. So the decision comes
first: collect the rules from the docs, ADRs, CLAUDE.md, the folder structure and
the import graph as it is today. Show the user the proposed rules, each with the
decision behind it and its current number of violations, and ask which are real.
Folder names suggest rules, they do not prove them.

## Worth a rule

- Direction: the domain does not depend on the web layer or the database.
- Cycles between modules.
- Forbidden dependencies: only the payment module uses the payment SDK.
- Boundaries: modules talk through their public entry point.
- Naming or placement, only when something relies on it.

A class that was deleted needs no rule. "Nothing may bring back that kind of
dependency" can be one: write it about the dependency, not about the name of the
dead class.

## Rules

- Use the tool from the language file and run it with the normal test command or
  as a step in CI.
- **A rule that matches nothing passes and guards nothing.** ArchUnit fails on an
  empty match by default; leave that on. For every tool, prove each rule: add one
  violation in the temporary copy and see it fail.
- Existing violations: freeze them so that only new ones fail
  (`FreezingArchRule` in ArchUnit, `--baseline` with `--ignore-known` in
  dependency-cruiser, or the tool's own list of exceptions). Never loosen the
  rule to make it pass. Report how many were frozen and where.
- The failure message states the reason: `because(...)` or the tool's comment
  field.
- Test code and generated code stay out of the scan.
