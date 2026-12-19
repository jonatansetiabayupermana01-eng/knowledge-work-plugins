---
name: api-design
description: Design REST endpoints, HTTP semantics, pagination, filtering, retries and error responses. Use for "how should this collection paginate?" or "what should POST return?" For mismatched client and server schemas use contract-first.
---

# Design a REST API

1. Describe one caller's task, permissions and expected result. Inspect nearby endpoints for naming, versioning, identifier and error conventions. Prefer an existing operation if it already meets the need.
2. Select the resource, method and success status. Use GET for safe reads, POST for creation, PUT for replacement, PATCH for partial updates and DELETE for removal. Document which requests can be retried safely and how concurrent edits are detected.
3. Specify accepted fields, validation, omitted versus null values, units, timestamps and defaults. Check permission for the selected object and response fields. Bound list sizes and allow only known filters and sorts.
4. Give a realistic success example and one failure a caller can act on. Distinguish validation, access, conflict and throttling errors using the project's conventions. Keep error codes stable and private details out of responses.

## Example for an order history

`GET /orders?status=paid&limit=2` returns HTTP 200 with a JSON body.

```json
{
  "items": [{"id": "o19"}, {"id": "o17"}],
  "next_cursor": "page_2_token"
}
```

Sort by creation time descending with ID as the unique tie-breaker. A cursor identifies the last returned pair and binds the filter and sort. Recheck access on every page. Specify whether the view is live or frozen. Use a null cursor on the final page. A malformed cursor could yield HTTP 400 with `{"code":"invalid_cursor","field":"cursor"}`.

For retryable POST requests, specify how long an idempotency key lives, who owns it and what happens when the same key arrives with different input.

## Deliverable

Return endpoint definitions, examples and acceptance checks. Test an empty collection, identical timestamps, an invalid parameter, a disallowed object and a repeated write where applicable. Identify any breaking change and migration path.
