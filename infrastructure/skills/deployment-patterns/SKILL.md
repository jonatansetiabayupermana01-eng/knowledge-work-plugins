---
name: deployment-patterns
description: Design a deployment strategy, CI/CD promotion flow or recovery plan for a service release. Use for choosing how to deliver a change. Leave a routine pre-release checklist to the existing deploy-checklist skill when available.
---

# Release design

Identify the deployable artifact, current healthy version, traffic pattern, stateful dependencies, available capacity, acceptable interruption and team responsible for recovery. Produce a plan only. Do not trigger a pipeline, switch traffic or roll back a running system.

## Choose a strategy

| Strategy | Suitable conditions | What to confirm |
|---|---|---|
| Rolling | Old and new instances can coexist | Capacity during replacement, graceful drain and compatibility |
| Blue-green | Two environments fit the budget | Both environments can use current state and traffic can return safely |
| Canary | Comparable control traffic and meaningful volume exist | Cohort selection, minimum observations, guardrails and abort path |
| Maintenance window | An unavoidable exclusive migration or interruption is accepted | Restore rehearsal, downtime estimate, owner and communication plan |

Promote the same identified artifact across environments. Keep environment configuration separate. Define readiness checks, a representative business operation and an observable failure signal. Use agreed limits and baseline data. Mark unprovided thresholds as pending decisions and leave promotion unresolved. A quiet canary with too few requests warrants more evidence.

## Example

A release renames a database field used by old and new workers. Introduce a compatible schema, migrate and reconcile data, move readers and writers in stages, then retire the old field only after the recovery window closes. Identify the last point where restarting the old artifact still works. After that point, plan data recovery or a forward fix separately.

## Deliverable

For each stage record owner, entry evidence, cohort, observation window, promotion condition, stop condition and recovery action. Verify that a failed health check halts promotion in a rehearsal and that the previous version can still complete the business operation against the migrated state.
