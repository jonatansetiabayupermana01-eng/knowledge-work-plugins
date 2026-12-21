---
overrides: "Use LLM to fix low-confidence extractions."
overrides: "return corrected_item"
source: case
---
## Review ambiguous records before any model call

**Replaces:** SKILL.md > 3. LLM Validator (Edge Cases Only)

**Rule:** Review ambiguous records against the source. Use a model only when that is authorized, and then send only the necessary redacted excerpts and the schema, never whole documents. Require evidence for each correction, repeat the checks, and leave unresolved fields unknown.

**Reason:** The upstream validator sends the original text to an external model and returns `corrected_item`, which the sketch never defines, so running it as written fails and shares unredacted data. Its confidence threshold and the rates in SKILL.md > Real-World Metrics come from one quiz pipeline; calibrate on labeled examples of your own.

**Evidence:** none yet (carried over from the fork; Needs a case).
