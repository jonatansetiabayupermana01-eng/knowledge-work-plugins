---
name: implement
description: Implement an explicitly selected spec or set of tickets in the current workspace, test the changes and review the resulting diff.
disable-model-invocation: true
argument-hint: "<spec, ticket IDs or acceptance criteria>"
---

# Implement a spec

Work from the supplied spec or accessible tickets. Text pasted by the user is sufficient. If a ticket ID is ambiguous, resolve its project and title before editing.

## Map the work

Read project instructions, inspect the current changes and preserve unrelated work. For each requested outcome, identify an observable acceptance check and any prerequisite. Start with an unblocked item. If a dependency is unavailable or circular, record the blocker and continue independent work.

For example, when a report needs a new CSV field, settle its name and missing-value rule before changing the writer. A separate typo fix can proceed while the field contract is unresolved.

## Implement and verify

1. Follow [testing-strategy](../testing-strategy/SKILL.md). For a behavior change, reproduce the failure or add a focused test. Confirm the failure reaches the intended assertion.
2. Make the smallest change that meets the criterion. Rerun the check, refactor if useful and recheck. Use the result to decide which dependent item can proceed.
3. Run the applicable project checks against the combined changes. Inspect the diff using [code-review](../code-review/SKILL.md). Fix confirmed regressions and rerun the affected tests.

## Report

Map each ticket or criterion to changed files, evidence and remaining gaps. Distinguish a local test result from deployed behavior. Leave commits, pushes, PRs and tracker updates to explicit user instructions.
