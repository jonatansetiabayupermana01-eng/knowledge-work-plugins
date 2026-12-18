---
name: data-visualization
description: Select, critique or explain charts. Use for visual storytelling, dashboard annotations, accessibility and Python plotting patterns. Skip rendering for specifications.
user-invocable: false
---

# Data visualization

## Choose by task

- Time: lines, cumulative area or stacked shares. Align panels instead of dual axes. Show irregular observations as points.
- Compare or rank: bars, dots or slopes. Sort by value unless order matters. Use stacked bars for composition, 100% for shares. Reserve pies for rough comparisons under six slices.
- Distribution: histogram, box, violin or strip. Relationships: scatter, sized bubbles or correlation heatmap.
- Geography: rates by area, counts by symbol. Flow: Sankey or funnel. Networks: nodes and links. Target: bullet chart. Multiple KPIs: aligned panels. Avoid 3D.

### Telling the story

- State the finding in a plain-language title. Keep monitoring and exploration titles neutral. Label values. Tailor captions to the audience, adding only missing context or a caveat ("Sales elsewhere fell, offsetting part of the gain"). Keep plotting instructions out of reader copy.
- Show both periods for changes, plus source, filters and units. Use local number formats. Mark simulations on each view. Omit third-party branding.
- Preserve reversals, gaps and partial periods. Label first and last comparable dates and values. Use solid actuals, dashed forecasts. Label last actual, final estimate, interval type, level and bounds. Note uncertain targets.
- Start bars at zero. Use nonzero line baselines only for meaningful ranges. Align scales across panels. Wrap labels. Declutter. Label directly. Highlight one comparison. If hue identifies groups, use weight or labels. Judge direction by metric. Keep category colors and symbols stable. Use sequential lightness for magnitude and diverging hues around meaningful centers.
- Clear stale claims while loading. Ignore late responses. Update chart, title, alt text, table and export together. Show empty states explicitly. Block stale downloads.
- Provide descriptive alt text and a table. Use high contrast, redundant cues, labels ≥10pt and titles ≥12pt. Inspect thumbnail, final size, grayscale and colorblind rendering. Check rendered text for collisions and clipping. Optional PNG/PDF check: `python scripts/check_export.py --help`. Text matching cannot verify meaning or position. Report only completed checks.

For design advice, stop here.

### Setup and Style

Run setup first. Convert timestamps to the reporting timezone before grouping. Use ISO dates or timestamps. Validate currency, units and precision before plotting.

```python
import matplotlib.pyplot as plt
import seaborn as sns
import pandas as pd
import numpy as np

plt.style.use('seaborn-v0_8-whitegrid')
plt.rcParams.update({'figure.figsize': (10, 6), 'figure.dpi': 150, 'font.size': 11})
PALETTE_CATEGORICAL = sns.color_palette('colorblind', 6).as_hex()

def numbers(s):
    if s.dtype.kind in 'bcmM' or any(isinstance(v, (bool, np.bool_)) for v in s.dropna()):
        raise ValueError('Expected numeric measures')
    x = pd.to_numeric(s)
    if x.dtype.kind == 'c' or (x.astype(float).abs() >= 2**53).any():
        raise ValueError('Check precision, units and finite values')
    return x.astype(float)

def no_data(path):
    fig, ax = plt.subplots()
    ax.set_axis_off()
    ax.text(.5, .5, 'No data', ha='center', va='center')
    fig.savefig(path)
    plt.close(fig)
```

### Shared series and time axis

Build once before filtering. For monthly lines and panels require one record per series and month. Adapt the grid to the known cadence. Stop export on invalid input.

```python
import unicodedata

cats = df['category']
keys = sorted(cats.dropna().unique(), key=str)
labels = {unicodedata.normalize('NFC', str(k).strip()) for k in keys}
if '' in labels or len(labels) != len(keys) or len(keys) > 6 or len(set(map(type, cats.dropna()))) > 1:
    raise ValueError('Use up to six distinct, consistently typed series')
styles = dict(zip(keys, zip(PALETTE_CATEGORICAL, 'os^Dvp')))

def monthly(view):
    dates = view['date'].astype(str)
    if not view['category'].isin(styles).all() or not dates.str.match(r'^\d{4}-\d{2}(?:-|$)').all():
        raise ValueError('Check category and ISO date')
    ts = pd.to_datetime(dates, format='ISO8601')
    if not pd.api.types.is_datetime64_any_dtype(ts):
        raise ValueError('Align timezones')
    months = ts.dt.to_period('M')
    wide = view.assign(month=months, value=numbers(view.value)).pivot(
        index='month', columns='category', values='value')
    if wide.dropna(how='all').empty:
        return wide.iloc[:0]
    grid = pd.period_range(months.min(), months.max(), freq='M')
    return wide.reindex(grid).set_axis(grid.to_timestamp())

def draw(ax, name, values):
    color, marker = styles[name]
    ax.plot(values.index, values, label=str(name), color=color, marker=marker)
```

### Line Chart (Time Series)

Use filtered rows here. Recompute `series` for each selection, including panels and Plotly.

```python
series = monthly(df)
if series.empty:
    no_data('trend_chart.png')
else:
    fig, ax = plt.subplots()
    for name, values in series.items():
        draw(ax, name, values)
    ax.set(title='Metric Trend by Category', xlabel='Month', ylabel='Value')
    ax.legend(ax.lines, list(map(str, series.columns)))
    fig.autofmt_xdate()
    fig.savefig('trend_chart.png', bbox_inches='tight')
```

### Bar Chart (Comparison)

```python
rank = df.assign(metric=numbers(df.metric)).dropna(subset=['metric']).sort_values('metric')
if rank.empty:
    no_data('bar_chart.png')
else:
    fig, ax = plt.subplots()
    bars = ax.barh(range(len(rank)), rank['metric'], tick_label=rank['category'])
    ax.bar_label(bars, labels=[f'{v:,.15g}' for v in rank['metric']], padding=4)
    ax.margins(x=.15)
    ax.set(title='Metric by Category', xlabel='Value')
    fig.savefig('bar_chart.png', bbox_inches='tight')
```

### Histogram (Distribution)

```python
values = numbers(df.value).dropna()
if values.empty:
    no_data('histogram.png')
else:
    fig, ax = plt.subplots()
    ax.hist(values, bins=30, color=PALETTE_CATEGORICAL[0])
    for name, x, style in [('Mean', values.mean(), '--'), ('Median', values.median(), ':')]:
        ax.axvline(x, color='black', linestyle=style, label=f'{name} {x:,.6g}')
    ax.set(title='Distribution of Values', xlabel='Value', ylabel='Frequency')
    ax.legend()
    fig.savefig('histogram.png', bbox_inches='tight')
```

### Heatmap

```python
# Sum additive measures only. Missing cells remain blank.
dims = ['row_dim', 'col_dim']
if df[dims].isna().any().any():
    raise ValueError('Resolve missing dimensions')
totals = df.assign(metric=numbers(df.metric)).groupby(dims, observed=True).metric.sum(min_count=1)
if totals.count():
    fig, ax = plt.subplots()
    sns.heatmap(totals.unstack(), annot=True, fmt=',.15g', cmap='YlOrRd', ax=ax)
    ax.set_title('Metric totals (blank = no data)')
    fig.savefig('heatmap.png', bbox_inches='tight')
else:
    no_data('heatmap.png')
```

### Small Multiples

```python
if series.empty:
    no_data('small_multiples.png')
else:
    n = len(series.columns)
    cols = min(3, n)
    rows = (n + cols - 1) // cols
    fig, axes = plt.subplots(rows, cols, squeeze=False, sharex=True, sharey=True,
                             figsize=(5 * cols, 4 * rows), layout='constrained')
    for ax, (name, values) in zip(axes.flat, series.items()):
        draw(ax, name, values)
        ax.set_title(str(name))
        ax.tick_params(axis='x', labelrotation=45)
    for ax in axes.ravel()[n:]:
        ax.set_visible(False)
    fig.suptitle('Trends by Category')
    fig.savefig('small_multiples.png', bbox_inches='tight')
```

### Number Formatting Helpers

Use `fraction` for 0.125 and `percent` for 12.5 to show 12.5%. Keep enough precision to distinguish nonzero changes.

```python
def format_number(val, format_type='number'):
    if pd.isna(val) or not np.isfinite(val):
        return '—'
    if format_type in ('percent', 'fraction'):
        pct = float(f'{val * 100:.14g}') if format_type == 'fraction' else val
        return f'{pct:.1f}%' if pct == round(pct, 1) else f'{pct:.12g}%'
    prefix = '$' if format_type == 'currency' else ''
    for scale, suffix in [(1e9, 'B'), (1e6, 'M'), (1e3, 'K')]:
        if abs(val) >= scale and round(abs(val)/scale, 1) < 1000:
            return f'{prefix}{val/scale:.1f}{suffix}'
    return f'{prefix}{val:,.15g}'
```

### Interactive Charts with Plotly

```python
import plotly.express as px

style = dict(color='category', symbol='category', category_orders={'category': list(map(str, keys))},
             color_discrete_map={str(k): v[0] for k, v in styles.items()})
if not {'date', 'value'} <= set(df):
    pass  # Scatter only
elif series.empty:
    from pathlib import Path
    Path('interactive_chart.html').write_text('<!doctype html><title>No data</title><p>No data</p>')
else:
    long = pd.concat([pd.DataFrame(dict(date=y.index, category=str(k), value=y.to_numpy()))
                      for k, y in series.items()], ignore_index=True)
    fig = px.line(long, x='date', y='value', markers=True, **style)
    fig.update_traces(connectgaps=False)
    fig.update_layout(hovermode='x unified')
    fig.write_html('interactive_chart.html')

# Optional scatter plot using the same categories.
if {'metric_a', 'metric_b'} <= set(df) and not df.empty:
    fig = px.scatter(df.assign(category=df['category'].astype(str)),
                     x='metric_a', y='metric_b', size='size_metric' if 'size_metric' in df else None,
                     hover_data=[c for c in ['name', 'detail_field'] if c in df], **style)
    fig.show()
```

Inspired by [Storytelling with Data](https://www.storytellingwithdata.com/).
