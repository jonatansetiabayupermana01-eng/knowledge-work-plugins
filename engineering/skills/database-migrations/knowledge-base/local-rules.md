---
name: database-migrations
description: Plan or implement database schema changes, data backfills and index rollouts. Use for "rename this column without downtime" or "resume an interrupted backfill". Include mixed-version compatibility, lock risks, recovery and verification.
---

# Change a database safely

Identify the database engine and exact version, migration framework, current schema, table size, write rate and supported application versions. Determine which changes may block writes, rewrite rows or run outside a transaction. Follow that engine's documented semantics. Planning and deployment are separate requests.

## Example of a staged rename

Suppose a service must replace `full_name` with `display_name` while old clients still run.

1. **Expand.** Add the nullable column in a new migration. Keep the old field authoritative while legacy writers exist. Confirm both old and new code can run against the expanded schema.
2. **Synchronize.** Update every write path or use an appropriate database mechanism to keep the new field in sync. Check concurrent edits. A fallback on null alone misses stale values.
3. **Backfill.** Process bounded key ranges with checkpoints and safe retries. Record counts, error samples and replication lag. Throttle or pause when agreed limits are exceeded.
4. **Verify.** After legacy writers retire, reconcile again before changing readers. Example for PostgreSQL when both fields must match exactly:

```sql
SELECT count(*) AS mismatches
FROM customers
WHERE display_name IS DISTINCT FROM full_name;
```

5. **Switch.** Move readers to the new field after reconciliation. Retain synchronized old data through the rollback window. Check downstream reports, exports and scheduled jobs.
6. **Contract.** Drop the old field in a separate reviewed migration only after all readers have moved and recovery is proven.

## Evidence

Rehearse on a disposable database with representative nulls, duplicates and concurrent writes. Test an interrupted backfill and its restart. Report ordered revisions, compatibility checks, lock observations, recovery steps and who can approve the irreversible step. Distinguish rolling back application code from restoring deleted data. Leave untested recovery assumptions explicit.
