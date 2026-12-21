# Filling a top-K list safely

Read when designing eligibility, scoring or the final top-K selection.

Carried over from the fork's own version of this skill (used until 2026-12-20). No failure has been recorded yet, so each entry is ranked Needs a case.

## Never relax access to fill the list

**Type:** example

**Rule:** Exclude items whose mandatory permissions are unresolved, return at most K distinct eligible items, and rank with a deterministic tie-breaker. Define score direction and how missing or non-finite scores are handled; with several outcomes, document units and calibration before weighting them. If too few items remain, return fewer rather than loosening eligibility.

**Reason:** SKILL.md > The six-stage framework has the Selector "sort by final score, return top K" with no tie-break and no rule against backfilling with ineligible items.

For K = 2 with A at 0.9, restricted B at 1.0, C at 0.9 and a duplicate A, ascending ID as tie-breaker gives A then C. If C expires, return A alone unless another independently eligible item exists. Also test a cold start, K = 0, missing metadata and a failed source.

**Trigger case:** none yet.

**Evidence:** none yet.
