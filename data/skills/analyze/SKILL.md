---
name: analyze
description: Answer metric lookups, investigate trends, compare groups or write stakeholder reports. Use for text-only captions, slide titles and dashboard summaries. Route chart rendering or plotting code to create-viz.
argument-hint: "<question>"
---

# /analyze <question>

Reuse the audience, purpose, definitions, periods and filters in the conversation. Latest corrections and scope take precedence. Ask one brief question only if missing context changes the answer. Default to plain language.

## Evidence

1. Use sufficient supplied data directly. Otherwise inspect [connected](../../CONNECTORS.md) schemas and query the relevant tables. On failure, check names, syntax and dialect, fix the cause and retry. Without access, request pasted results or CSV/Excel. For manual SQL, request any missing schema or dialect and use `sql-queries`.
2. Break complex questions into subquestions. Investigate trends, drivers and outliers. Check row meaning, population, counts, keys, joins, nulls, gaps, magnitudes and totals. Resolve overlaps by ID in numerator and denominator. Always check your own results. Use `validate-data` for a separate audit when requested.
3. Align units, populations and elapsed periods. When combining currencies, require an exchange rate and its date. Pool disjoint counts before calculating rates. Check exposure and mix for reversals. For pending cases, show successes among resolved cases and among all eligible cases. Bound the final rate assuming all pending cases fail or all succeed.
4. Distinguish zero, undefined rates and missing reports. Round only for display. Keep enough precision to show meaningful differences. Give rate changes in percentage points. Use absolute changes when crossing zero. Relative growth from zero is undefined.
5. Check multiple comparisons. If a difference interval spans zero, show both directions. Separate association from cause and proposals from findings.

## Delivery

- **Quick lookup** — answer directly with the relevant unit and period.
- **Full analysis** — lead with the finding, then evidence, method, limits and next step. Suggest a follow-up question if it could change the decision.
- **Formal report** — summarize the decision, then document sources, methods, detailed results, limits and recommendations.

For every level, attach any SQL used in a separate code block or file. Keep code out of reader-facing copy. Explain consequences to managers and fixes to engineers. Preserve counterevidence and uncertainty. For decisions, explain what could change the recommendation. Drop irrelevant context and repetition.

For slides, sequence the question, comparison, exception and decision. Label each slide based on simulated data as “Simulated” in the reader's language. Check titles alone and keep scales stable. Clear stale dashboard claims and block exports while loading, empty or failed.

For prose alone, stop here. When a visual clarifies a comparison, use [create-viz](../create-viz/SKILL.md) to render it.

**Examples and tips**

- `/analyze How many orders shipped last week?` Specify the time zone if relevant.
- `/analyze Investigate the May returns spike by region.` Name the source table if known.
