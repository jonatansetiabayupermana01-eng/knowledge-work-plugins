# Replay development scores

Use Python 3.10+ and pandas 2.x. Run from this skill directory with the exact original development CSV and a local tabular-cv-1 evidence file.

```sh
python scripts/replay.py development.csv run-01/evidence.json
```

Exit 0 means the checked records agree. A nonzero result means a mismatch or missing input. Read the reason before classifying the claim. Do not rewrite evidence to make it pass. Keep the input files private.

The JSON declares the source SHA-256, row count, target, features, task, metric, optional group or time column, gap, folds, scores and selected candidate. Each fold supplies zero-based train and valid positions plus baseline, linear and forest predictions aligned to valid positions. Classification labels are strings. Regression predictions are numeric.

Recompute macro F1 with global classes and zero for undefined terms, or MAE, from the original labels. Check the prior class or training median, unweighted fold means, population SD and best recorded mean. Time mode uses expanding windows of distinct timestamps with an initial training period. Other modes require every row in validation exactly once.

The file records declared partitions. It cannot prove which rows the estimator actually saw, whether labels were available, or whether predictions were edited. Verify those separately. For other formats follow the audit checks directly, preserving their own split and metric conventions.
