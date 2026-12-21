# Planning a staged release

Read when planning release stages, promotion limits or rollback for a change that touches shared state.

Carried over from the fork's own version of this skill (used until 2026-12-20). No failure has been recorded yet, so each entry is ranked Needs a case.

## Plan only, with explicit gates

**Type:** rule

**Rule:** Produce a plan; do not trigger a pipeline, switch traffic or roll back a running system. For each stage record owner, entry evidence, cohort, observation window, promotion and stop conditions, and recovery action, using agreed limits and baseline data. Mark thresholds nobody provided as pending and leave promotion unresolved; a quiet canary with too few requests needs more evidence, not promotion.

**Reason:** SKILL.md > Canary Deployment says "if metrics look good" without saying who decides, on what numbers, or how many requests are enough.

**Trigger case:** none yet.

**Evidence:** none yet.

## Find the last safe rollback point

**Type:** example

**Rule:** When a release changes shared state, name the last point where restarting the old artifact still works, and plan data recovery or a forward fix for everything after it. Rehearse that a failed health check stops promotion and that the previous version still completes a business operation against the migrated state.

**Reason:** SKILL.md > Rollback Checklist assumes rollback stays possible if migrations are backward-compatible, without saying when it stops being possible.

A release renames a database field used by old and new workers: add a compatible schema, migrate and reconcile data, move readers and writers in stages, and retire the old field only after the recovery window closes.

**Trigger case:** none yet.

**Evidence:** none yet.
