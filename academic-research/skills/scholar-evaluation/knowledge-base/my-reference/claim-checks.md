# Judging claims against the evidence supplied

Read when judging whether the evidence supports a claim, or when the train and test split may share entities.

Carried over from the fork's own version of this skill (used until 2026-12-20). No failure has been recorded yet, so each entry is ranked Needs a case.

## Say what was checked and what was only missing

**Type:** rule

**Rule:** Classify each central claim as supported, partly supported, contradicted or unresolved. State which checks you actually reproduced, keep a missing explanation apart from a demonstrated defect, and with only an abstract, limit the appraisal to what the abstract says.

**Reason:** SKILL.md > Rubric scores dimensions from 1 to 5, and a score alone does not tell the author whether a problem was shown or merely not ruled out.

**Trigger case:** none yet.

**Evidence:** none yet.

## Repeated entities across a random split

**Type:** example

**Rule:** When observations of the same entity can fall into both training and test sets, a random split supports only performance on returning entities; a claim about unseen entities needs an entity-held-out evaluation. If entity IDs are missing, report the overlap as an unresolved risk.

**Reason:** SKILL.md > 3. Methodology asks whether the method answers the question but does not name leakage through the unit of analysis.

**Trigger case:** none yet.

**Evidence:** none yet.
