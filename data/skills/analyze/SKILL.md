---
name: analyze
description: Answer data questions, compare groups, investigate trends and write reports, captions, slide titles or dashboard summaries. Handle text here.
argument-hint: "<question>"
---

# /analyze <question>

For prose with sufficient data, stay here. Reuse the conversation’s audience, purpose, definitions, periods and filters. Latest corrections and scope take precedence. Ask one brief question only if missing context would change the answer. Otherwise use plain language.

## Evidence

- Establish row meaning, metric and population. Inspect [connected](../../CONNECTORS.md) schemas, query, check results and retry errors. Otherwise use pasted data, CSV, Excel or schemas with `sql-queries`.
- Investigate trends, drivers and outliers. Verify keys, counts, joins, nulls, gaps, magnitudes and totals. Resolve overlaps by ID in numerator and denominator.
- Align units, populations and elapsed periods. Require dated exchange rates. Pool disjoint counts before calculating rates. Check mix and exposure for reversals. For pending outcomes, show successes over both decided and eligible totals, then the final range.
- Distinguish zero, undefined rates and missing reports. Round last. Default to two decimals for fractional percentages, more for small differences. Give rate differences in percentage points. Use absolute changes across signs or from zero. Relative growth from zero is undefined.
- Check multiple comparisons. If a difference interval spans zero, show both directions. Separate association from cause and proposals from findings.

## Delivery

Answer first. Keep the decisive comparison, counterevidence, units, periods and uncertainty. Respect requested detail. For follow-ups, give only what changes the reader's understanding. Stop once the question is answered.

Use the reader's vocabulary. Managers need consequences, engineers need the fix. Leave calculations, code samples and process notes out of copy unless requested. Define necessary jargon once.

For decisions, give the supported action and what could change it. Document methods and queries in full analyses. Formal reports include summary, sources and recommendations.

Sequence slides from question to comparison, exception and decision. Mark each simulated slide. Check titles alone and keep scales stable. Clear stale dashboard claims and block exports while loading, empty or failed.

Use [visual guidance](../data-visualization/SKILL.md#telling-the-story) for design. Reserve audits for requested reviews.

Edit once. Delete repeated numbers, irrelevant context and sentences whose removal costs no meaning.
