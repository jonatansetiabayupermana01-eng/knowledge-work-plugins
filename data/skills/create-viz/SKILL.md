---
name: create-viz
description: Create, revise or code publication-quality Python charts from query results, CSV or DataFrames. Use for static plots, presentations and interactive charts with hover or zoom. Route text-only captions to analyze.
argument-hint: "<data source> [chart type]"
---

# /create-viz - Create Visualizations

> If you see unfamiliar placeholders or need to check which tools are connected, see [CONNECTORS.md](../../CONNECTORS.md).

Create publication-quality data visualizations using Python. Generates charts from data with best practices for clarity, accuracy, and design.

## Usage

```
/create-viz <data source> [chart type] [additional instructions]
```

## Workflow

### 1. Understand the Request

For text-only captions use [analyze](../analyze/SKILL.md). Route full dashboards to `build-dashboard`. Reuse data, filters, audience and purpose from the conversation. Ask one brief question only if missing context changes the chart.

Determine:

- **Data source**: Query results, pasted data, CSV/Excel file, or data to be queried
- **Chart type**: Explicitly requested or needs to be recommended
- **Purpose**: Exploration, presentation, report, dashboard component
- **Audience**: Technical team, executives, external stakeholders

### 2. Get the Data

**If data warehouse is connected and data needs querying:**
1. Write and execute the query
2. Load results into a pandas DataFrame

**If data is pasted or uploaded:**
1. Parse the data into a pandas DataFrame
2. Clean and prepare as needed (type conversions, null handling)

**If data is from a previous analysis in the conversation:**
1. Reference the existing data

Check types, grain, denominators, mix and cadence. Preserve gaps and zeros.

### 3. Select Chart Type

If the user didn't specify a chart type, recommend one based on the data and question:

| Data Relationship | Recommended Chart |
|---|---|
| Trend over time | Line chart |
| Comparison across categories | Bar chart (horizontal if many categories) |
| Part-to-whole composition | Stacked bar or area chart (avoid pie charts unless <6 categories) |
| Distribution of values | Histogram or box plot |
| Correlation between two variables | Scatter plot |
| Two-variable comparison over time | Aligned panels or grouped bars in common units |
| Geographic data | Choropleth for rates, symbols for counts |
| Ranking | Horizontal bar chart |
| Flow or process | Sankey diagram |
| Matrix of relationships | Heatmap |

Honor sound requests. Briefly explain any choice or change using the comparison it makes visible.

### 4. Generate the Visualization

Write Python code using one of these libraries based on the need:

- **matplotlib + seaborn**: Best for static, publication-quality charts. Default choice.
- **plotly**: Best for interactive charts or when the user requests interactivity.

Apply [storytelling](../data-visualization/SKILL.md#telling-the-story) and use the [chart patterns](../data-visualization/SKILL.md#python-visualization-code-patterns) for shared series, time axes, number formatting and interactive views. Start with the [static example](knowledge-base/my-reference/static-example.md) for a simple bar chart.

Use the user's requested currency and locale. When unspecified, keep the source unit and omit unknown currency prefixes. Require a dated exchange rate for conversion. Match units and precision across axes, labels and hover text. Label simulated data on each view. Preserve uncertainty and supply alt text and a table.

### 5. Apply Design Best Practices

**Color:**
- Use a consistent, colorblind-friendly palette
- Use color meaningfully (not decoratively)
- Highlight the key data point or trend with a contrasting color
- Grey out less important reference data

**Typography:**
- State the finding in the title. Use neutral titles for monitoring and exploration.
- Readable axis labels (not rotated 90 degrees if avoidable)
- Data labels on key points when they add clarity

**Layout:**
- Appropriate whitespace and margins
- Legend placement that doesn't obscure data
- Sorted categories by value (not alphabetically) unless there's a natural order

**Accuracy:**
- Y-axis starts at zero for bar charts
- No misleading axis breaks without clear notation
- Consistent scales when comparing panels
- Appropriate precision (don't show 10 decimal places)

### 6. Save and Present

Inspect at delivery size and in grayscale. Check units, precision, signs, scale and clipping. If a negative label overlaps a category, move it beside zero or widen the left margin. Recheck the export.
Follow the [export checks](../data-visualization/SKILL.md#before-delivery). Test interactive controls, empty states and exports. Block stale downloads.

1. Save a named PNG, interactive HTML or requested format in the requested or current folder
2. Display the chart to the user
3. Provide the code used so they can modify it
4. When useful, suggest variations (different chart type, different grouping, zoomed time range)

## Examples

```
/create-viz Show monthly revenue for the last 12 months as a line chart with the trend highlighted
```

```
/create-viz Here's our NPS data by product: [pastes data]. Create a horizontal bar chart ranking products by score.
```

```
/create-viz Query the orders table and create a heatmap of order volume by day-of-week and hour
```

## Tips

- If you want interactive charts (hover, zoom, filter), mention "interactive" and Claude will use plotly
- Specify "presentation" if you need larger fonts and higher contrast
- You can request multiple charts at once (e.g., "create a 2x2 grid of charts showing...")
