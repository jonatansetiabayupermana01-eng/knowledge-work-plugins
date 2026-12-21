---
name: data-visualization
description: Select, critique or explain charts. Use for visual storytelling, dashboard annotations, accessibility and Python plotting patterns. For chart specifications alone, describe the design without generating a file.
user-invocable: false
---

# Data Visualization Skill

For a critique or specification, describe the design and stop before rendering. For a rendered chart, use [create-viz](../create-viz/SKILL.md). Respect the user's currency and locale. Keep source units when unspecified. Leave an unknown currency prefix empty. Require a dated exchange rate before conversion.

## Chart Selection Guide

### Choose by Data Relationship

| What You're Showing | Best Chart | Alternatives |
|---|---|---|
| **Trend over time** | Line chart | Area chart (if showing cumulative or composition) |
| **Comparison across categories** | Vertical bar chart | Horizontal bar (many categories), lollipop chart |
| **Ranking** | Horizontal bar chart | Dot plot, slope chart (comparing two periods) |
| **Part-to-whole composition** | Stacked bar chart | Treemap (hierarchical), waffle chart |
| **Composition over time** | Stacked area chart | 100% stacked bar (for proportion focus) |
| **Distribution** | Histogram | Box plot (comparing groups), violin plot, strip plot |
| **Correlation (2 variables)** | Scatter plot | Bubble chart (add 3rd variable as size) |
| **Correlation (many variables)** | Heatmap (correlation matrix) | Pair plot |
| **Geographic patterns** | Choropleth for rates | Symbols for counts, hex map to equalize area |
| **Flow / process** | Sankey diagram | Funnel chart (sequential stages) |
| **Relationship network** | Network graph | Chord diagram |
| **Performance vs. target** | Bullet chart | Gauge (single KPI only) |
| **Multiple KPIs at once** | Small multiples | Dashboard with separate charts |

### When NOT to Use Certain Charts

- **Pie charts**: Avoid unless <6 categories and exact proportions matter less than rough comparison. Humans are bad at comparing angles. Use bar charts instead.
- **3D charts**: Never. They distort perception and add no information.
- **Dual-axis charts**: Prefer aligned panels for different units. Dual scales can imply spurious correlation.
- **Stacked bar (many categories)**: Hard to compare middle segments. Use small multiples or grouped bars instead.
- **Donut charts**: Restrict to a single share of a whole.

Use points for irregular observations. Sort ranks unless order matters. Start with a 2:1 to 3:1 canvas for time series. Never sum rates. Convert dates to the reporting zone before grouping.

## Design Principles

### Telling the story

- State the finding in a plain-language title. Keep monitoring and exploration titles neutral. Label values. Tailor captions to the audience, adding only missing context or a caveat ("Sales elsewhere fell, offsetting part of the gain"). Keep plotting instructions out of reader copy.
- Show both periods for changes, plus source, filters and units. Use local number formats. Mark simulations on each view. Omit third-party branding.
- Preserve reversals, gaps and partial periods. Label first and last comparable dates and values. Use solid actuals, dashed forecasts. Label last actual, final estimate, interval type, level and bounds. Note uncertain targets. For any estimate, show relevant uncertainty with labeled intervals or bands when available.
- Start bars at zero. Use nonzero line baselines only for meaningful ranges. Align scales across panels. Wrap labels. Declutter. Label directly. Highlight one comparison. If hue identifies groups, use weight or labels. Judge direction by metric. Keep category colors and symbols stable. Use sequential lightness for magnitude and diverging hues around meaningful centers.
- Clear stale claims while loading. Ignore late responses. Update chart, title, alt text, table and export together. Show empty states explicitly. Block stale downloads.

### Before delivery

- [ ] Supply alt text with the finding and a data table. Use descriptive titles (≥12 pt) and labels (≥10 pt). Check units, signs, conflicts, clipping and legend placement at thumbnail and final size.
- [ ] Use high contrast and redundant markers or labels. Prefer blue/orange over red/green alone. Check grayscale and simulated color blindness (e.g. Coblis or Sim Daltonism).
- [ ] Inspect glyphs and layout manually. Optional checks require Pillow for PNG, PyPNG for 16-bit color or transparency and PyMuPDF 1.24.3+ for PDF. Set SKILL_DIR to this skill's absolute directory.

```sh
python "$SKILL_DIR/scripts/check_export.py" bar_chart.png --size 1500 900
python "$SKILL_DIR/scripts/check_export.py" report.pdf --pages 1 --expect "Net growth"
```

Size means actual PNG pixels or PDF points. Use --allow-empty only for intentional PNG/PDF placeholders. Use a font covering all characters. For searchable CJK text keep PDF fonttype 42. Report only completed checks. For design advice, stop here.

## Python Visualization Code Patterns

1. Run [setup](knowledge-base/my-reference/setup.md) and [number formatting](knowledge-base/my-reference/number-format.md) first. Set the unit, currency and separators consistently across charts, tables and hovers.
2. For trends, build the [period grid](knowledge-base/my-reference/time-series.md), then choose [lines and small multiples](knowledge-base/my-reference/line-charts.md). Otherwise choose [bars, histograms and heatmaps](knowledge-base/my-reference/static.md) or [interactive Plotly charts](knowledge-base/my-reference/interactive.md).
3. Keep styles stable across filters. Set cadence from the source. Only fill absent combinations with zero when complete event coverage confirms it. Explicit nulls remain gaps.

Inspired by [Storytelling with Data](https://www.storytellingwithdata.com/).
