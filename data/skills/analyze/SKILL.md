---
name: analyze
description: Answer metric lookups, investigate trends, compare groups or write stakeholder reports. Use for text-only captions, slide titles and dashboard summaries. Route chart rendering or plotting code to create-viz.
argument-hint: "<question>"
---

# /analyze - Answer Data Questions

> If you see unfamiliar placeholders or need to check which tools are connected, see [CONNECTORS.md](../../CONNECTORS.md).

Answer a data question, from a quick lookup to a full analysis to a formal report.

## Usage

```
/analyze <natural language question>
```

## Workflow

### 1. Understand the Question

Reuse the audience, purpose, definitions, periods and filters in the conversation. Latest corrections and scope take precedence. Ask one brief question only if missing context changes the answer. Default to plain language.

Parse the user's question and determine:

- **Complexity level**:
  - **Quick answer**: Single metric, simple filter, factual lookup (e.g., "How many users signed up last week?")
  - **Full analysis**: Multi-dimensional exploration, trend analysis, comparison (e.g., "What's driving the drop in conversion rate?")
  - **Formal report**: Comprehensive investigation with methodology, caveats, and recommendations (e.g., "Prepare a quarterly business review of our subscription metrics")
- **Data requirements**: Which tables, metrics, dimensions, and time ranges are needed
- **Output format**: Number, table, chart, narrative, or combination

### 2. Gather Data

Use supplied data directly when sufficient. Otherwise follow the applicable path below. For manual SQL, confirm the missing schema details or dialect.

**If a data warehouse MCP server is connected:**

1. Explore the schema to find relevant tables and columns
2. Write SQL query(ies) to extract the needed data
3. Execute the query and retrieve results
4. If the query fails, debug and retry (check column names, table references, syntax for the specific dialect)
5. If results look unexpected, run sanity checks before proceeding

**If no data warehouse is connected:**

1. Ask the user to provide data in one of these ways:
   - Paste query results directly
   - Upload a CSV or Excel file
   - Describe the schema so you can write queries for them to run
2. If writing queries for manual execution, use the `sql-queries` skill for dialect-specific best practices
3. Once data is provided, proceed with analysis

### 3. Analyze

- Calculate relevant metrics, aggregations, and comparisons
- Identify patterns, trends, outliers, and anomalies
- Compare across dimensions (time periods, segments, categories)
- For complex analyses, break the problem into sub-questions and address each

For comparisons, follow [rates, uncertainty and pending outcomes](knowledge-base/my-reference/comparisons.md). Match units, populations and elapsed periods. Require a dated exchange rate before combining currencies. Deduplicate both sides of a rate by ID and pool counts only for disjoint groups. Check exposure, mix and reversals. For pending decisions, give resolved and all-eligible rates and the bounds if all pending cases fail or succeed. Account for multiple comparisons. If an interval spans zero, show both directions. Distinguish missing reports from zero and undefined rates. Round only for display. Use percentage points for rates and absolute changes across zero. Relative growth from zero is undefined. Avoid causal claims from association.

### 4. Validate Before Presenting

Before sharing results, run through validation checks:

- **Row count sanity**: Does the number of records make sense?
- **Null check**: Are there unexpected nulls that could skew results?
- **Magnitude check**: Are the numbers in a reasonable range?
- **Trend continuity**: Do time series have unexpected gaps?
- **Aggregation logic**: Do subtotals sum to totals correctly?

Check row meaning, keys and join cardinality yourself. Use `validate-data` for a separate audit on request. If any check raises concerns, investigate and note caveats.

### 5. Present Findings

**For quick answers:**
- State the answer directly with the unit and period

**For full analyses:**
- Lead with the key finding or insight
- Support with data tables and/or visualizations
- Note methodology and any caveats
- Explain the next step and suggest a follow-up if it could change the decision

**For formal reports:**
- Executive summary with key takeaways
- Methodology section explaining approach and data sources
- Detailed findings with supporting evidence
- Caveats, limitations, and data quality notes
- Recommendations and suggested next steps

For every level, attach any SQL used in a separate code block or file. Keep code out of reader-facing copy. Explain consequences to managers and fixes to engineers. Preserve counterevidence and uncertainty. For decisions, explain what could change the recommendation. Drop irrelevant context and repetition.

For slides, sequence the question, comparison, exception and decision. Label each slide based on simulated data as “Simulated” in the reader's language. Check titles alone and keep scales stable.

### 6. Visualize Where Helpful

For prose alone, stop here. When a visual clarifies a comparison, use [create-viz](../create-viz/SKILL.md) to render it.

## Examples

**Quick answer:**
```
/analyze How many new users signed up in December?
```

**Full analysis:**
```
/analyze What's causing the increase in support ticket volume over the past 3 months? Break down by category and priority.
```

**Formal report:**
```
/analyze Prepare a data quality assessment of our customer table -- completeness, consistency, and any issues we should address.
```

## Tips

- Be specific about time ranges, segments, or metrics when possible
- If you know the table names, mention them to speed up the process
- For complex questions, Claude may break them into multiple queries
- Results are always validated before presentation -- if something looks off, Claude will flag it
