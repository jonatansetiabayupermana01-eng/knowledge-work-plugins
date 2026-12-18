# Replay development scores

Use Python 3.10+ with pandas 2.x or 3.x. Run from this skill folder with the unchanged UTF-8 development CSV and private evidence.

```sh
python scripts/replay.py development.csv run-01/evidence.json
```

Exit 0 means the checked records agree. Inspect warnings and unresolved checks. A nonzero exit indicates missing or inconsistent evidence. Keep the original files intact.

## What replay checks

- Both formats bind the CSV by SHA-256. Verify zero-based row positions, disjoint partitions, group separation, class support, the training prior or median baseline, per-fold predictions and unweighted score summaries. Expanding windows use ISO timestamps with explicit offsets or Z and a gap in distinct UTC instants. Otherwise each row must appear in validation once.
- `tabular-cv-2` checks feature treatment and class counts. Repeated IID feature/target tuples require an explicit, recorded override and remain a warning. Check the justification independently.
- For classification, average F1 over labels present in truth or predictions for each fold. For regression, use MAE. Starting from the dummy, compare linear then forest with the current choice. Require a positive median of paired fold gains and a mean gain above the recorded minimum (absolute F1 or relative MAE).
- Recompute training and validation scores plus each signed gap. Positive means training performed better. Compare the size and consistency of gaps to sampling noise, distribution shifts and a practical tolerance. Check whether the class mix or set of scored labels differs across partitions before interpreting a gap. A large gap alone cannot prove overfitting.
- Legacy `tabular-cv-1` reports use their original global class set with zero for absent classes and best mean selection. Replay warns that training gaps cannot be verified. Ambiguous keys, timestamps and repeated IID rows still fail. Preserve old reports and generate a separate development run if a new comparison is needed.

Records alone cannot prove actual fit history, label availability, independence, authentic predictions, the chosen gain threshold or test isolation. Verify each claim separately. For other evidence formats follow the audit checks and their stated metric conventions.
