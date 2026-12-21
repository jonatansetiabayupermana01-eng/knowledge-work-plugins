# Grading and reliability

Read when choosing graders, a rubric or a pass@k measure.

Carried over from the fork's own version of this skill (used until 2026-12-20). No failure has been recorded yet, so each entry is ranked Needs a case.

## Calibrate graders and check their bias

**Type:** rule

**Rule:** For subjective criteria, use a rubric with contrasting examples and calibrate reviewers on a shared sample. Keep model grades apart from human labels, and check grader bias by hiding variant names and reversing presentation order.

**Reason:** SKILL.md > 2. Model-Based Grader scores 1 to 5 with no calibration, so two graders can disagree without anyone noticing.

**Trigger case:** none yet.

**Evidence:** none yet.

## Count pass@k on complete groups

**Type:** example

**Rule:** Choose pass@k or pass^k before running. Compute either over cases with all k attempts, report incomplete groups separately, and track critical failures apart from mean scores. A plan contains no observed results.

**Reason:** SKILL.md > Metrics defines both measures but not what to do with missing attempts.

With three attempts, [pass, fail, pass] meets pass@3 but not pass^3.

**Trigger case:** none yet.

**Evidence:** none yet.
