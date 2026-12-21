# Serving parity

Read when a claim is about the model as served live.

Use existing, trusted offline and serving evidence. Pair records by request ID, cutoff, model and transformation versions. Report matched, missing and duplicate counts before comparisons. If versions differ, identify the mismatch before attributing a discrepancy to model behavior.

Compare raw values and timestamps, transformed features, class order, full-precision scores within the declared tolerance, thresholds and final decisions. Locate the first divergence. Separate timed-out requests and fallback responses from model outputs. If both paths score 0.62 but apply thresholds 0.50 and 0.70, the decisions differ at the policy step. An offline score alone leaves parity unresolved. Do not send live requests, retrain or adjust thresholds to settle the claim.
