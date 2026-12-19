# Reconcile two reports

Start with a specific decision and the two original observations. Keep each source label, value and location intact. Compare six fields side by side.

| Field | Check |
|---|---|
| Metric | Name and formula, including numerator and denominator |
| Grain | One row per order, line, user or other entity |
| Period | Time zone and inclusive or exclusive boundaries |
| Population | Filters, statuses, exclusions and segments |
| Unit | Count, currency, conversion basis, taxes and fees |
| Snapshot | Extraction time, late arrivals and last refresh |

If definitions differ, identify the owner of the business rule and the system that records the underlying event. Explain whether the totals can be compared. For a rate, reconcile the underlying counts before recomputing the rate.

## Account for the difference

Start with report A. Change one rule at a time to match B, recalculating on the remaining population to avoid counting a record twice. Show each signed change with the query, filter or record IDs that reproduce it. Keep references free of personal data. Set tolerance from the unit and documented rounding rule before comparing.

For example, save these synthetic counts as `bridge.json`.

```json
{
  "metric": "orders",
  "period": "2026-11 UTC",
  "opening": {"system": "export", "value": 105},
  "closing": {"system": "dashboard", "value": 100},
  "items": [
    {"item": "Exclude tests", "amount": -4, "evidence": "Export rows 1-4 have test=true"},
    {"item": "Remove duplicate", "amount": -1, "evidence": "Rows 5 and 6 share order ID A12"}
  ],
  "tolerance": 0
}
```

From the skill directory, run the [local arithmetic check](../scripts/bridge_check.py) with Python 3.

```sh
python3 scripts/bridge_check.py bridge.json
```

The residual is A plus signed changes minus B. This example gives zero. The checker uses exact decimal arithmetic, with zero tolerance unless supplied. Exit 0 means the arithmetic balances within tolerance. Exit 1 with `UNEXPLAINED` means a residual remains. Exit 1 with `invalid bridge` means the input needs correction. Usage errors exit 2.

Check evidence and source freshness separately. Leave any unexplained amount visible and specify the missing evidence. Report which definition fits the decision and who can confirm it. To detect later drift, rebuild the comparison from fresh inputs.
