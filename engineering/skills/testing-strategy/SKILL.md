---
name: testing-strategy
description: Design test strategies and test plans, including test-driven development (TDD). Trigger with "how should we test", "test strategy for", "write tests for", "test plan", "what tests do we need", or when the user needs help with testing approaches, coverage, or test architecture. For concrete pytest fixtures or failing Python tests, use python-testing.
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

## Output

Produce a test plan with: what to test, test type for each area, coverage targets, and example test cases. Identify gaps in existing coverage.
