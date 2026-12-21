# Migration facts, backfill limits and recovery claims

Read when planning a migration on a live database, running a backfill, or describing recovery.

Carried over from the fork's own version of this skill (used until 2026-12-20). No failure has been recorded yet, so each entry is ranked Needs a case.

## Gather the facts first, and plan without running

**Type:** rule

**Rule:** Before planning, find the engine and exact version, the migration framework, current schema, table size, write rate and the application versions still running. When asked for a plan, give the plan and do not apply anything.

**Reason:** SKILL.md > Migration Safety Checklist asks for lock review but not for the facts that decide lock behavior, and nothing separates a planning request from a deployment.

**Trigger case:** none yet.

**Evidence:** none yet.

## Set limits for a running backfill

**Type:** rule

**Rule:** During a backfill, record row counts, sample errors and replication lag, and throttle or pause when an agreed limit is passed. Rehearse an interrupted backfill and its restart on a disposable database with nulls, duplicates and concurrent writes.

**Reason:** SKILL.md > Renaming a Column (Zero-Downtime) covers committed ranges and retries but sets no limit that stops a backfill from hurting replicas.

**Trigger case:** none yet.

**Evidence:** none yet.

## State what recovery can and cannot do

**Type:** rule

**Rule:** Keep rolling back application code apart from restoring deleted data, name who approves the irreversible step, and list recovery assumptions that were not tested.

**Reason:** SKILL.md > Core Principles says rollbacks are new forward migrations, which cannot bring back a dropped column's data.

**Trigger case:** none yet.

**Evidence:** none yet.
