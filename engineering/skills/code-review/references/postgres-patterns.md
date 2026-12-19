# PostgreSQL review

Trace the actual query, predicates, sort order, expected cardinality and representative data distribution. Check existing indexes and constraints before recommending another index.

For a query using `WHERE account_id = $1 ORDER BY created_at DESC, id DESC LIMIT 20`, consider a B-tree on `(account_id, created_at DESC, id DESC)`. Check whether an existing index supports the same access path. Compare query plans and write overhead on representative data. Small tables can be faster with a sequential scan.

Check explicit time zones, decimal precision and how nullable fields affect uniqueness and comparisons. Exercise tenant permissions under the application's real database role in a safe test environment. Distinguish estimated plans from measurements. `EXPLAIN ANALYZE` executes the statement, so avoid it on unapproved or mutable production workloads.
