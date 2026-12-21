---
name: machine-learning
description: Train, tune or compare machine learning models for classification, regression, forecasting or clustering. Build baselines and run cross-validation on tabular data. Assess whether an existing rule needs a predictive model. Route independent audits to validate-model.
---

# Machine learning

1. Define the unit, population, prediction time and target or clustering objective. Before fitting, agree on the primary metric, direction, minimum useful gain, baseline and budget. Ask only what changes the experiment.
2. Reuse valid preparation and splits. Reserve final test data before exploration. Use only features available at prediction time. Exclude identifiers, target proxies and post-outcome fields. Fit every learned transform inside the training fold.
3. Match splits to deployment. Compare a simple baseline and a few candidates on identical folds. Tune only within development data. Prefer the baseline unless gains justify added complexity.
4. Report training and validation scores, their gaps, fold variation, the decision and important error slices in the user's language. Label selection scores as development estimates. Freeze the full recipe before any final test. Record the test use and do not tune against that result.
5. Deliver runnable code and the requested model or comparison. Preserve the split, predictions, metric definition, seed, feature list and versions for independent review. Keep sensitive artifacts local. If training did not run, label the plan as unexecuted.

For deployment, check training and serving parity. Document fallback, monitoring and rollback. Block promotion if a required metric is missing, non-finite or outside its agreed limit.

## Load only what the task needs

- [ECC’s MLE workflow](references/ecc-mle-workflow.md) for pipeline design, error costs and deployment. Adapt the examples to project thresholds and hash the full configuration. No ECC tools are required.
- [ML adoption](references/adoption.md) for deciding whether to add prediction or use a fallback.
- [Development errors](knowledge-base/my-reference/experiment-rules.md) when deciding which change to test next.
- [Model choices](references/models.md) for objectives, candidate families, tuning, interpretation or clustering.
- [Splits](references/splits.md) for repeated entities, delayed outcomes, time or nested evaluation.
- [Local comparison](references/runner.md) for supervised CSVs. Run `python scripts/compare.py --help` from this directory. Use custom code if its assumptions do not fit.

For a standalone audit, stop before fitting. Use `validate-model` if available.
