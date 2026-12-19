---
name: machine-learning
description: Train, tune or compare machine learning models for classification, regression, forecasting or clustering. Build baselines and run cross-validation on tabular data. Assess whether an existing rule needs a predictive model. Route independent audits to validate-model.
---

# Machine learning

1. Define the prediction unit, target or clustering objective, prediction time and intended population. Agree on one primary metric, direction, minimum useful gain, baseline and budget before fitting. Ask only for missing decisions that would change the experiment.
2. Reuse existing data preparation and splits when appropriate. Reserve final test data before exploration. Use only features available at prediction time. Exclude identifiers, target proxies and post-outcome fields. Fit every learned transform inside the training fold.
3. Choose a split that reflects deployment. Compare a simple baseline with a small set of candidates on identical folds. Tune only within development data. Keep the baseline if nothing improves on it. Prefer the simpler option when evidence is weak.
4. Report training and validation scores, their gaps, fold variation, the decision and important error slices in the user's language. Label selection scores as development estimates. Freeze the full recipe before any final test. Record the test use and do not tune against that result.
5. Deliver runnable code and the requested model or comparison. Preserve the split, predictions, metric definition, seed, feature list and versions for independent review. Keep sensitive artifacts local. If training did not run, label the plan as unexecuted.

## Load only what the task needs

- [ML adoption](references/adoption.md) when deciding whether to add prediction to an existing application or defining a fallback.
- [Development errors](references/models.md#from-errors-to-experiments) when deciding which change to test next.
- [Model choices](references/models.md) for objectives, candidate families, tuning, interpretation or clustering.
- [Splits](references/splits.md) for repeated entities, delayed outcomes, time or nested evaluation.
- [Local comparison](references/runner.md) for the optional supervised CSV runner. Run `python scripts/compare.py --help` from this directory. Use custom code if its assumptions do not fit.

For a standalone audit, stop before fitting. Hand existing evidence to `validate-model` if available. No other skill is required for training.
