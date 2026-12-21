# Choose the model from the decision

## Classification

Compare a prior-only predictor and regularized logistic regression with a tree ensemble. Use macro F1 for equal class emphasis, or choose a deployment-specific loss. For rare events, inspect precision and recall at a feasible review volume, a precision-recall curve and the event prevalence. For probabilities, score log loss or Brier loss and check calibration. Set the positive label explicitly. Learn thresholds and calibration on inner development predictions only. Report class counts and a confusion matrix.

## Regression

Choose MAE for absolute error or RMSE for disproportionate large-error costs. Pair MAE with a median baseline and RMSE with a mean baseline. Start with ridge and a nonlinear candidate. Check signed residuals by prediction range, time and meaningful segments. For transformed targets score on the requested scale. Explain any inverse-transform correction. For forecasts compare to a seasonal naive model with the same horizon and feature cutoff.

## Tuning and interpretation

- Set a trial or wall-time cap. Tune a few meaningful parameters such as regularization, tree depth and minimum leaf size. Keep folds and budgets comparable. Record failed runs and early stopping rules.
- Use sparse encoding for wide nominal features. Consider hashing or native categorical methods for high cardinality. Cross-fit target encoders inside training folds. Avoid opaque identifiers as shortcuts.
- Judge improvements on paired folds. Inspect whether a gain is concentrated in one fold or segment. Do not treat overlapping training folds as independent trials.
- Examine held-out permutation importance or model-specific explanations when requested. Identify correlated substitutes and unstable rankings. Describe associations only.
- For an existing saved model use its exact fitted transformation and feature schema. Load serialized objects only from trusted sources.

## From errors to experiments

See [from errors to experiments](../knowledge-base/my-reference/experiment-rules.md).

## Clustering

Use a separate unsupervised workflow. Remove identifiers and outcome proxies. Justify the distance measure, scale and missing-value treatment. For numeric features, compare a small range of k-means solutions across seeds with an alternative such as agglomerative clustering. Check stability on overlapping resamples with adjusted Rand index on shared rows. Inspect sizes, business meaning and silhouette where defined. Report noise and unassigned points separately. Do not select k from a single internal score. Allow the conclusion that no stable grouping is supported.
