# Replay, logging and offline evaluation

Read when logging served items, replaying requests or measuring pipeline quality.

Carried over from the fork's own version of this skill (used until 2026-12-20). No failure has been recorded yet, so each entry is ranked Needs a case.

## Make a request replayable

**Type:** rule

**Rule:** Keep the point-in-time view of metadata for replay, and give a score that depends on neighboring candidates the same candidate set. Do not cache a personalized score by item ID alone. Log selection apart from actual exposure, and record each permitted event once with an idempotency key.

**Reason:** the SideEffect stage in SKILL.md > The six-stage framework fires events without deduplication, and SKILL.md > 2. Candidate isolation in scoring does not say what replay needs.

**Trigger case:** none yet.

**Evidence:** none yet.

## Evaluate retrieval and ranking apart

**Type:** rule

**Rule:** On historical replay, compare retrieval recall and final ranking quality separately against the same eligible baseline. State K, the relevance definition, how requests with no relevant item count, and the averaging unit. Logged interactions reflect earlier exposure, so they cannot show causal lift by themselves.

**Reason:** SKILL.md > Hard rules forbids invented benchmarks but gives no way to measure a pipeline.

**Trigger case:** none yet.

**Evidence:** none yet.
