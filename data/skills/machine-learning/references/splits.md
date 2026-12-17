# Match the split to future use

| Deployment question | Development split | Check before fitting |
|---|---|---|
| New independent examples | Shuffled K-fold, stratified for classification | Collapse duplicate records or keep related rows together. Check minority class counts. |
| New people, stores or accounts | Grouped folds by independent unit | Require disjoint groups. Inspect class support per fold. |
| Later observations | Expanding or rolling windows of unique prediction times | Keep equal times together. Purge labels unavailable at the next forecast origin. |
| Future unseen entities | Custom blocked group and time split | Enforce both constraints. Report excluded rows and changes to the evaluation population. |

If predicting at Monday morning, a label finalized Monday evening is still unavailable. Use actual label availability timestamps when a fixed gap cannot express the delay. Compute rolling features from history available at each origin. Never use future backfills or centered windows.

Preserve official train, validation and test partitions. In competitions keep unlabeled scoring rows out of development. For unbiased estimates after extensive model selection use nested CV or a fresh untouched test. Perform preprocessing, selection, resampling, tuning, early stopping and threshold choice inside each outer training partition. Refit the frozen recipe on eligible development data before scoring a final test once. If a test influenced choices, disclose it and obtain fresh evidence before making a final claim.
