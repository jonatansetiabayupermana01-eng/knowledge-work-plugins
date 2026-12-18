---
name: create-viz
description: Create, revise or code publication-quality Python charts from query results, CSV or DataFrames. Use for static plots, presentations and interactive charts with hover or zoom. Route text-only captions to analyze.
argument-hint: "<data source> [chart type]"
---

# /create-viz <data source> [chart type]

Reuse data, filters, audience and purpose from the conversation or analysis. Ask one brief question only if missing context changes the chart. Query a [warehouse](../../CONNECTORS.md) only as needed. Check types, grain, denominators, mix and cadence. Preserve gaps and zeros.

Honor sound requests. When choosing or changing a chart, briefly explain how it answers the question.

| Task | Start with |
|---|---|
| Trend | [Line](../data-visualization/SKILL.md#line-chart-time-series) |
| Rank or compare | [Horizontal bars](../data-visualization/SKILL.md#bar-chart-comparison) |
| Composition | Stacked bars |
| Distribution | Histogram or box plot |
| Relationship | Scatter plot or heatmap |

Apply [storytelling](../data-visualization/SKILL.md#telling-the-story) and [shared styles](../data-visualization/SKILL.md#shared-series-and-time-axis). For interactive HTML use Plotly. Test supported controls, empty states and exports. Route full dashboards to `build-dashboard`.

## Static example

```python
import matplotlib.pyplot as plt

with plt.style.context('default'):
    fig, ax = plt.subplots(figsize=(10, 6), layout='constrained')
    ax.bar(['April', 'May'], [40, 48], color='#126789')
    ax.set(xlabel='Month', ylabel='Orders')
    ax.set_title('Simulated orders rose 20% from April to May', fontsize=14, weight='bold')
    ax.spines[['top', 'right']].set_visible(False)
    fig.savefig('chart_name.png', dpi=150)
```

Inspect at delivery size and in grayscale. Check units, precision, signs, scale and clipping. If a negative label overlaps a category, move it beside zero or widen the left margin. Recheck the export.

Show the chart, deliver named files and code in the requested or current folder, and suggest a useful variation when relevant.

**Examples and tips**

- `/create-viz Rank products by returns for a board slide` — enlarge labels and increase contrast.
- `/create-viz Plot monthly orders with hover details` — export interactive HTML.
