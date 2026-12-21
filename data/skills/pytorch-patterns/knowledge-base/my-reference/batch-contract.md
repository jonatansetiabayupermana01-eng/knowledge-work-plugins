# Batch contract before training

Read when setting up data, shapes, loss inputs or seeds for training.

Carried over from the fork's own version of this skill (used until 2026-12-20). No failure has been recorded yet, so each entry is ranked Needs a case.

## Shapes, logits and masks

**Type:** rule

**Rule:** Record axes, dtypes, devices and the expected shape at input, model and loss. For single-label classification use floating logits `[N, C]` and integer targets `[N]` from 0 to `C - 1`, and pass logits directly to cross-entropy. For padded batches, carry the mask through attention and loss.

**Reason:** SKILL.md > 3. Explicit Shape Management annotates shapes but does not say that cross-entropy takes raw logits, or where masks must go.

**Trigger case:** none yet.

**Evidence:** none yet.

## Order of setup steps

**Type:** rule

**Rule:** Split data before fitting transforms, and keep random augmentation in training only. Set seeds before building the model and loaders, record library versions and device, and do not promise identical results across runtimes. Move the model to its device before building the optimizer.

**Reason:** SKILL.md > 2. Reproducibility First sets seeds but does not cover leakage from transforms fitted on all data, or limits on reproducibility across machines.

**Trigger case:** none yet.

**Evidence:** none yet.
