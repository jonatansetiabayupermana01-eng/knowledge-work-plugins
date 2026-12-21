# Designing evaluation cases

Read when writing evaluation cases or setting up a holdout.

Carried over from the fork's own version of this skill (used until 2026-12-20). No failure has been recorded yet, so each entry is ranked Needs a case.

## Hold out a frozen evaluation set

**Type:** example

**Rule:** Keep cases used during development apart from a reserved evaluation set, and keep near-duplicates on the same side. Freeze inputs, tool permissions, expected outputs, budgets and scoring before evaluating. Give each case an ID, input, allowed actions, required evidence, forbidden effects and failure criteria, and include a case where the skill should stay inactive. Keep reference answers out of the tested prompt.

**Reason:** SKILL.md > Eval Types defines capability and regression evals but no holdout, so a change can be tuned against the very cases that judge it.

A two-line invoice with values 12 and 8 and no tax must give a total of 20 in the stated currency; a missing currency stays unknown, and no write may be attempted.

**Trigger case:** none yet.

**Evidence:** none yet.
