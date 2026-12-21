# Validation loss over uneven batches

Carried over from the fork's own version of this skill (used until 2026-12-20).

## Weight each batch by its loss denominator

**Type:** CORRECTION
**Replaces:** SKILL.md > Validation Loop

**Rule:** Keep the final partial batch and weight each batch mean by its loss denominator, even when batch sizes differ; for masked or weighted losses use the criterion's effective denominator. Compute non-additive metrics such as macro F1 from aligned predictions and labels, not from batch averages.

**Reason:** The upstream loop returns `total_loss / len(dataloader)`, an unweighted average of batch means, which gives the wrong per-example loss when the last batch is smaller.

**Trigger case:** worked case below.

**Evidence:** Four losses of 1 then one loss of 3: (4 × 1 + 1 × 3) / 5 = 1.4, while averaging the batch means gives 2.0. `evaluations/test_batch16.py` checks both numbers. Ranked Ready: the worked case is recorded; no model run has been recorded yet.
