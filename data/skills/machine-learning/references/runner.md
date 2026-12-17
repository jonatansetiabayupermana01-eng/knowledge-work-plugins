# Local supervised comparison

Use Python 3.10+, NumPy, pandas 2.x, joblib and scikit-learn 1.3+. Run from the skill folder on a development-only UTF-8 CSV with unique headers. Exclude any final test partition first. Use a new output directory.

```sh
python scripts/compare.py development.csv --target churn --task classification --features tenure spend region --group customer_id --folds 4 --out run-01
python scripts/compare.py train.csv --target units --task regression --features price weekday --time date --gap 1 --out run-02 --save-model
```

Select exactly one split. Use `--iid` only after confirming independent rows. For `--time`, use ISO timestamps with explicit time zones or UTC. The gap counts distinct timestamps, not calendar days. Group and time constraints together require custom code. Check inferred feature types, pandas missing-value defaults, time cutoffs and class counts. Pass only approved features. Remove duplicates and proxies first. A simple copy check cannot detect semantic leakage.

The runner fits a dummy, a linear estimator and a random forest on identical folds. Classification uses macro F1 over the global label set with zero for undefined terms. Regression uses MAE. The best unweighted fold mean wins, with ties resolved in the listed order. SD is the population standard deviation of fold scores. Inspect variability before recommending a model. No tuning, threshold search or final test is performed.

Keep the source CSV unchanged. Local evidence.json contains zero-based training and validation positions and predictions in validation order. Keep it private. Optional model.joblib contains the feature order and selected estimator refitted on development data. Use compatible package versions. Load only trusted artifacts and predict with the recorded columns in order. Preserve the script version with the experiment.
