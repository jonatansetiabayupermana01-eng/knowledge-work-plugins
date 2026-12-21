---
name: validate-model
description: Audit existing models, experiments, notebooks and predictions. Check overfitting, train-validation gaps, leakage, split validity, metric errors, test reuse, training-serving discrepancies and performance claims. Skip training and tuning.
---

# Validate a model

1. Identify the claim, target, population, cutoff, evaluation set and metric. Ask only for evidence that affects the verdict.
2. Use [audit checks](references/audit.md) to trace splits, feature availability, fit boundaries and selection history in code and logs. Flag final tests used for tuning as compromised. For live claims, check [serving parity](knowledge-base/my-reference/serving-parity.md) from existing evidence only. Never execute untrusted notebooks or load untrusted models.
3. Recompute the claimed metric from aligned held-out predictions and labels. Match aggregation, weights, thresholds and class order. Compare against the stated baseline on the same cases. Never train or tune a replacement as part of this audit.
4. To check overfitting, compare training and validation scores on the same folds and metric. Look for large, persistent gaps favoring training. Consider shift and noise. Without comparable training scores, report insufficient evidence.
5. Report each claim as **supported**, **contradicted** or **insufficient evidence**. Include the observed value, expected value, sample size, evidence location, practical impact and smallest corrective action. Separate numerical agreement from methodological validity. State unverified checks explicitly.

For the optional local evidence format, see [replay](references/replay.md) and run `python scripts/replay.py --help` from this directory. Review other experiments directly. Automated checks alone cannot establish validity.
