# Jobs and CronJobs that run twice or not at all

Read when a Job or CronJob repeats, skips or loses its output.

Carried over from the fork's own version of this skill (used until 2026-12-20), first in `references/object-checks.md`. No failure has been recorded yet, so this entry is ranked Needs a case.

## Retries, overlap and idempotent writes

**Type:** example

**Rule:** Check that Job retries cannot duplicate durable writes, and keep failure evidence before history limits or cleanup remove it. For a CronJob, compare scheduled and actual start times and check time zone, suspension, start deadline and overlap policy. Protect each reporting period with an idempotent write even when overlap is forbidden.

**Reason:** SKILL.md > Jobs and CronJobs sets `backoffLimit` and `concurrencyPolicy: Forbid` without their side effects.

A 15-minute run on a 10-minute schedule with `Forbid` skips the next start while the previous Job is still active.

**Trigger case:** none yet.

**Evidence:** none yet.
