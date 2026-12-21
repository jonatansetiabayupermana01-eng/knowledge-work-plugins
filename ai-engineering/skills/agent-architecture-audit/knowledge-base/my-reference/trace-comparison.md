# Tracing one faulty response

Read when the audit starts from one bad response, or when collecting or replaying traces.

Carried over from the fork's own version of this skill (used until 2026-12-20). No failure has been recorded yet, so each entry is ranked Needs a case.

## Compare a failing request with a good one

**Type:** example

**Rule:** Start from one failing request and one comparable good request, and find the earliest point where they diverge with evidence. For each plausible cause, propose one controlled check that could disprove it, and keep unknown layers apart from verified ones.

**Reason:** SKILL.md > Phase 2: Evidence Collection searches the codebase for anti-patterns but does not pin a symptom to the layer where it first appears.

If the raw answer cites three documents but the interface shows two, compare the parser output with the rendered list before changing retrieval. A parser that drops one ID needs a fixture with that ID and a test at the display boundary.

**Trigger case:** none yet.

**Evidence:** none yet.

## Handle traces as private evidence

**Type:** rule

**Rule:** Keep traces local and remove secrets and personal data. Replay only redacted fixtures, do not call live tools that change state, and do not call a proposed fix verified until its check has run.

**Reason:** SKILL.md > Phase 2: Evidence Collection reads session logs and memory archives without saying how to protect them or what replay may touch.

**Trigger case:** none yet.

**Evidence:** none yet.
