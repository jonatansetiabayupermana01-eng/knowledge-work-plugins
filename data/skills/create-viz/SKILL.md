---
name: create-viz
description: Render, revise or code Python charts. Use analyze for prose.
argument-hint: "<data source> [chart type]"
---

# /create-viz <data source> [chart type]

Reuse audience, purpose, filters and data from the conversation or analysis. For direct chart requests, ask one brief question only if missing audience or purpose would change the chart. Query a [warehouse](../../CONNECTORS.md) only as needed. Check types, grain, denominators, mix and cadence. Preserve gaps and zeros.

Honor sound requests or explain alternatives. Use [storytelling](../data-visualization/SKILL.md#telling-the-story), [relevant examples](../data-visualization/SKILL.md#setup-and-style) and [shared styles](../data-visualization/SKILL.md#shared-series-and-time-axis).

Plotly for HTML. Static export:

```python
import matplotlib.pyplot as plt
fig, ax = plt.subplots()
# Plot validated data. Label units and comparison.
fig.savefig('chart_name.png', dpi=150, bbox_inches='tight')
```

Inspect at delivery size. Check signs, units, scale, precision, clipping and grayscale. Separate negative labels from categories. Verify colors, gaps, labels and exports after sorting, filtering, empty selection and reset. Fix mismatches. Deliver code and files in the requested or current folder.
