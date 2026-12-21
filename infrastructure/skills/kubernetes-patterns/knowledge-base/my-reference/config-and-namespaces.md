# Configuration changes and namespace limits

Read when a changed setting is not picked up, or when Pod creation fails in a namespace.

Carried over from the fork's own version of this skill (used until 2026-12-20), first in `references/object-checks.md`. No failure has been recorded yet, so each entry is ranked Needs a case.

## Trace a changed key to its consumer

**Type:** rule

**Rule:** Environment variables are fixed at container start. Projected files update after a delay, but a `subPath` mount never sees the update, and the application must reread the file. For stale settings, compare revision identifiers and start times without showing values.

**Reason:** SKILL.md > ConfigMaps and Secrets covers how to mount values, not why a changed value is not seen.

**Trigger case:** none yet.

**Evidence:** none yet.

## Namespace limits before scheduling

**Type:** rule

**Rule:** A Pod cannot mount a Secret from another namespace by naming it. If creation fails, look for an admission denial, an exhausted ResourceQuota or an incompatible LimitRange before diagnosing scheduling. For tenant separation, check effective role bindings and enforced network policies, not namespace names.

**Reason:** SKILL.md > Namespaces and Multi-Tenancy creates quotas but does not say how they show up as failures.

**Trigger case:** none yet.

**Evidence:** none yet.
