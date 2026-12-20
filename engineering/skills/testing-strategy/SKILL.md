---
name: testing-strategy
description: Design test plans, select coverage, apply test-driven development (TDD) or verify a change before a pull request. Use python-testing for concrete pytest fixtures and failing Python tests.
---

# Testing Strategy

Design effective testing strategies balancing coverage, speed, and maintenance.

## Testing Pyramid

```
        /  E2E  \         Few, slow, high confidence
       / Integration \     Some, medium speed
      /    Unit Tests  \   Many, fast, focused
```

## Strategy by Component Type

- **API endpoints**: Unit tests for business logic, integration tests for HTTP layer, contract tests for consumers
- **Data pipelines**: Input validation, transformation correctness, idempotency tests
- **Frontend**: Component tests, interaction tests, visual regression, accessibility
- **Infrastructure**: Smoke tests, chaos engineering, load tests

## What to Cover

Focus on: business-critical paths, error handling, edge cases, security boundaries, data integrity.

Skip: trivial getters/setters, framework code, one-off scripts.

## Test one behavior at a time

Exercise a public interface. Derive expected values independently from a specification or hand-worked example. For a 10% discount on 50, assert 45. Calling the same pricing helper on both sides can hide a defect. Match external mocks to documented contracts or sanitized real examples.

When implementing TDD, link each requirement to a test and observe the intended failure before writing the smallest change that passes. Missing dependencies or unrelated setup errors leave the behavior untested. Recheck after refactoring. Report the failed assertion, successful rerun and remaining gaps. Follow the project's coverage and commit policies. For planning requests, describe the checks without editing code.

## Verify a change before a PR

For a verification request, identify the base revision and inspect the proposed diff. Use the repository's own CI and contributor guide to select the applicable build, type, lint, test and security checks in dependency order. Confirm which files each check covers. A working tree can differ from the staged patch or PR head.

Record the command, revision or working state, result and any skipped cases. When a check fails, isolate the first relevant failure. After a fix, repeat the failed check and any dependent checks. A missing tool, an empty test selection or an unavailable service leaves verification incomplete. Report required checks that failed or remain blocked. Track any target-environment test separately with its own evidence.

Separate cached results from tests executed now. Report both counts when available. A cached failure stays unresolved until a fresh run of the affected suite passes. A cache hit cannot confirm current external service behavior. If the intended suite did not run, report the gap and use the project’s standard check within the approved scope.

## Output

For planning, give the behaviors, test types, coverage targets, examples and gaps. For verification, return the check results, unresolved risks and next action.
