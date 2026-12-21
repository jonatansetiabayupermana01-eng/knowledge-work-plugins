# Checkpoints and speed changes

Read when saving or reloading a model, or trying to make training faster.

Carried over from the fork's own version of this skill (used until 2026-12-20). No failure has been recorded yet, so each entry is ranked Needs a case.

## Save what inference needs and prove the reload

**Type:** rule

**Rule:** For inference, save the state dictionary with the architecture settings, feature transforms and label map. Save the selected checkpoint when it is selected, reload trusted files in a fresh instance, and compare outputs on a fixed batch within an agreed tolerance.

**Reason:** SKILL.md > Save and Load Checkpoints saves training state but not the transforms and label map needed to use the model, and never checks the reload.

**Trigger case:** none yet.

**Evidence:** none yet.

## One optimization at a time

**Type:** rule

**Rule:** Profile first, then test one change at a time, such as loader workers, mixed precision or activation checkpointing. Measure warm and cold runs apart, check numerical behavior, and report peak memory and throughput with quality, keeping executed checks apart from suggested ones.

**Reason:** SKILL.md > Performance Optimization lists techniques without a way to tell which one helped.

**Trigger case:** none yet.

**Evidence:** none yet.
