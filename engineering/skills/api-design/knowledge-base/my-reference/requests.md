# Request fields, filters and retried writes

Read when defining accepted fields, filters or sorts, or a write that callers may retry.

Carried over from the fork's own version of this skill (used until 2026-12-20). No failure has been recorded yet, so each entry is ranked Needs a case.

## Field rules the upstream checklist leaves out

**Type:** rule

**Rule:** For each accepted field, state whether an omitted field and an explicit `null` mean different things, plus units, timestamp format and defaults. Check permission for the response fields as well as the object. Accept only known filter and sort fields, and cap the page size.

**Reason:** SKILL.md > API Design Checklist covers input validation and object ownership, but not null versus omitted, field-level access, or a filter allowlist. Each gap lets callers read or sort by data they should not see, or send ambiguous updates.

**Trigger case:** none yet.

**Evidence:** none yet.

## Retried writes and concurrent edits

**Type:** rule

**Rule:** For a POST that callers may retry, say how long an idempotency key lives, who owns it, and what happens when the same key arrives with different input. Say how concurrent edits to one resource are detected.

**Reason:** SKILL.md > Method Semantics marks POST as not idempotent but gives no retry or conflict design. Test a repeated write.

**Trigger case:** none yet.

**Evidence:** none yet.
