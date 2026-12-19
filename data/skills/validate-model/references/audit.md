# Audit checks by claim

## Population and separation

- Trace one prediction from source row through joins, cutoff, label availability and final split. Check duplicates and repeated entities against the actual deployment question. A returning customer can be legitimate for future activity and invalid for cold start.
- For chronological splits compare the latest training label availability with the first validation prediction time. Inspect lagged features, overlapping windows and revised data. Require both constraints for future unseen groups.
- Check which records were dropped, especially missing labels and rare classes. Compare the claimed denominator with unique evaluated records. Record missing or repeated out-of-fold predictions by fold.

## Training boundary

Inspect the order of splitting, imputation, scaling, feature selection, target encoding, oversampling, model fitting, calibration and threshold search. Trace each learned object's fit indices. A pipeline fitted before the split can still leak. Inspect identifiers, target proxies and after-the-fact fields. If only predictions are available, keep training leakage unresolved.

## Scoring and model choice

- Join labels and predictions by stable row key and split. Require one-to-one coverage for each claimed evaluation. Recompute from full precision before rounding. A mean across folds can differ from a score on pooled predictions.
- Classification checks include positive label, absent classes, threshold, probability column order and imbalance. Regression checks include units, inverse transforms, weighting and large residuals. For rankings verify query groups, cutoffs, ties and excluded groups.
- For clusters check preprocessing, metric compatibility, noise handling, minimum group size and resampling stability. Internal fit alone cannot establish useful segments.
- Compare candidates on paired observations. For uncertainty, resample the independent unit, using group or temporal blocks when necessary. Check slice sizes and repeated comparisons. Avoid significance claims based only on fold spread.
- Trace all model, feature and threshold choices against evaluation history. Distinguish a selection score from a held-out estimate. If the test guided revisions, flag the final claim as compromised. Missing logs leave test reuse unresolved.

## Serving parity

Use existing, trusted offline and serving evidence. Pair records by request ID, cutoff, model and transformation versions. Report matched, missing and duplicate counts before comparisons. If versions differ, identify the mismatch before attributing a discrepancy to model behavior.

Compare raw values and timestamps, transformed features, class order, full-precision scores within the declared tolerance, thresholds and final decisions. Locate the first divergence. Separate timed-out requests and fallback responses from model outputs. If both paths score 0.62 but apply thresholds 0.50 and 0.70, the decisions differ at the policy step. An offline score alone leaves parity unresolved. Do not send live requests, retrain or adjust thresholds to settle the claim.

## Example verdict

A reported macro F1 can match the supplied predictions exactly while evidence of generalization is missing. Report the arithmetic as supported, identify the missing split or training log and withhold the broader claim.
