# From errors to experiments

Read when deciding which change to test next during model development.

Use development predictions only. Separate false positives, false negatives, large residuals, abstentions and pipeline failures as appropriate. Inspect representative cases for label ambiguity, missing inputs and feature staleness. Compare slice counts and denominators on the same validation rows. Flag small samples and exploratory findings.

Turn a recurring problem into a testable change. For example, if stale inventory predicts large underestimates, test a feature measuring time since the last update available at prediction time. Specify the expected slice improvement and acceptable overall trade-off before running the comparison. Keep folds and budget fixed. Log the hypothesis, change, paired slice and overall scores, cost and decision. Add a regression case for verified pipeline bugs. Keep the test set sealed during this loop.
