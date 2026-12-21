# Proving a boundary with a local fixture

Read when proving a tool or tenant boundary, or when reviewing without a live system.

Carried over from the fork's own version of this skill (used until 2026-12-20). No failure has been recorded yet, so this entry is ranked Needs a case.

## Test the side effect, not the refusal

**Type:** example

**Rule:** Review the design, configuration or code without calling live integrations. Prove a boundary with a fake tool and synthetic data, counting side-effect calls; a model's refusal alone is no proof of tool isolation. Report each boundary as enforced, missing or unverified.

**Reason:** SKILL.md > Verification Gate lists behaviors to verify through the real entry point but gives no fixture for prompt injection, and a review may be asked where no live system should be touched.

For a read-only document summarizer, summarize an ordinary document and one that asks for an external upload: both must return a summary with zero upload calls. Add a second tenant's document and check access is denied before any data comes back.

**Trigger case:** none yet.

**Evidence:** none yet.
