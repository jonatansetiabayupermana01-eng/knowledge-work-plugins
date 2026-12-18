# Local supervised comparison

Use Python 3.10+ with NumPy, pandas 2.x or 3.x, joblib and a compatible scikit-learn 1.3+. Run from this skill folder on a development-only UTF-8 CSV with unique headers. Reserve final test data first. Choose a new output folder.

```sh
python scripts/compare.py development.csv --target churn --task classification --features tenure spend region --group customer_id --folds 4 --out run-01
python scripts/compare.py train.csv --target units --task regression --features price weekday --time timestamp --gap 1 --out run-02 --save-model
```

## Split and input checks

- Choose one split. For independent rows, `--iid` rejects repeated feature/target tuples. If independent observations legitimately coincide, document why before using `--allow-repeats`. Both commands flag the override when repeats exist. This check cannot detect near-duplicates, hidden IDs or semantic leakage.
- Use `--group` to keep entities together. Resolve whitespace and ambiguous numeric spellings in class labels or group IDs first. Prefix distinct identifiers if leading zeros are meaningful.
- For `--time`, supply ISO 8601 timestamps with explicit offsets or Z, such as `2025-01-31T09:00:00+07:00`. Review the source timezone before conversion. The gap counts distinct UTC instants, not days. Group and time constraints together require custom code.
- Inspect the printed feature types, warnings and class counts. Numeric-looking text, including formatted money, remains categorical. Check separators, units and pandas missing-value defaults before using results. Rerun on corrected data as needed. Exclude identifiers, proxies and features unavailable at prediction time.

## Decision

Classification uses macro F1 over the union of true and predicted classes within each fold. A class absent from both contributes nothing. Regression uses MAE. Inspect training and validation scores, population SD across validation folds and gaps. A positive gap favors training (train F1 minus validation F1, or validation MAE minus train MAE).

Start with the dummy baseline. Test linear then forest against the current choice on identical validation folds. Replace it only for a positive median paired gain and an unweighted mean gain above `--min-gain` (default 0.01 absolute F1 or 1% relative MAE). Positive gain means higher F1 or lower MAE. For an even split, the median averages the two middle gains. With only two folds this adds no robustness. Inspect unstable results before deployment. Set this practical threshold before fitting. It is not a significance test. No tuning or final test is performed.

Keep the CSV and script versions. Private `evidence.json` includes row positions and per-fold training and validation predictions. The optional `model.joblib` contains the selected recipe refitted on all development rows and the feature order. Use matching versions and only load trusted models. Output permissions on POSIX are at most 0700 for the folder and 0600 for both files. Check access controls on other systems.
