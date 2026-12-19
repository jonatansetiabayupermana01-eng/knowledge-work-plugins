---
name: eval-harness
description: Design evaluation cases, graders and acceptance criteria for LLM features, prompts or skills. Use for new capabilities, regression suites and reliability questions. For results already collected, use agent-eval.
---

# Design a reproducible evaluation

Define the user-visible outcome and one costly failure before writing prompts. Separate cases used during development from a reserved evaluation set. Keep near-duplicates together. Freeze inputs, tool permissions, expected outputs, budgets and scoring before evaluating.

## Specify cases

For each case record a stable ID, capability, input or fixture, allowed actions, required evidence, forbidden effects and failure criteria. Include ordinary, boundary and ambiguous tasks, plus a case that should leave the skill inactive. Keep reference answers out of the tested prompt.

Example for invoice extraction: a two-line invoice with values 12 and 8 and no tax must produce total 20 in the stated currency. A missing currency must remain unknown. Check the parsed fields and verify no write was attempted.

## Grade outcomes

Prefer executable checks for schemas, arithmetic and state changes. Use a rubric with contrasting examples for subjective criteria. Calibrate reviewers on a shared sample and resolve disagreement explicitly. Keep model grades separate from human labels and check grader bias by hiding variant names and reversing presentation order.

Choose the reliability question in advance. For groups of k fresh attempts on each case, pass@k is the share of complete cases with at least one success. Pass^k is the share where all k succeeded. With three attempts, results [pass, fail, pass] meet the first criterion only. Report incomplete groups separately. Track critical failures independently of mean scores.

Deliver the case table, scoring procedure, thresholds, holdout policy and what the evaluation cannot establish. A plan contains no observed results.
