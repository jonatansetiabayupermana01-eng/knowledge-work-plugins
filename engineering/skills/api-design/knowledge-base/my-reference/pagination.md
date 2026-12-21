# Cursor pagination on a non-unique sort

Read when a list endpoint is sorted by a field that can repeat, such as a timestamp.

Carried over from the fork's own version of this skill (used until 2026-12-20). No failure has been recorded yet, so this entry is ranked Needs a case.

## Add a unique tie-breaker to the cursor

**Type:** example

**Rule:** When a list is sorted by a field that can repeat, such as `created_at`, add the ID as a unique tie-breaker and encode the last returned pair in the cursor. The cursor also binds the filter and sort, access is checked again on every page, and the final page returns a null cursor.

**Reason:** The upstream cursor example (SKILL.md > Cursor-Based (Scalable)) sorts by `id` alone. With a repeating sort key, rows that share a value can be skipped or repeated between pages.

`GET /orders?status=paid&limit=2` returns HTTP 200:

```json
{
  "items": [{"id": "o19"}, {"id": "o17"}],
  "next_cursor": "page_2_token"
}
```

Say whether the view is live or frozen. A malformed cursor returns HTTP 400 with `{"code":"invalid_cursor","field":"cursor"}`. Test an empty collection and two rows with identical timestamps.

**Trigger case:** none yet. The pending behavior test in `evaluations/README.md` ("Give a REST pagination example") expects a stable tie-break but has not been run.

**Evidence:** none yet.
