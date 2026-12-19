---
name: data-visualization
description: Select, critique or explain charts. Use for visual storytelling, dashboard annotations, accessibility and Python plotting patterns. For chart specifications alone, describe the design without generating a file.
user-invocable: false
---

# Data visualization

## Choose by task

- Time: lines, cumulative area or stacked shares. Use points for irregular observations. Start with a 2:1 to 3:1 canvas. Align panels when units differ. Dual scales can suggest spurious correlation.
- Rank: bars, dots or lollipops. Sort unless order matters. Use slopes for two periods. For composition use stacks, 100% stacks for shares, treemaps for hierarchies or waffles for fractions. Separate middle segments when shifting baselines obscure differences. Angles impede precision, so restrict pies to rough shares under six slices and donuts to one share of a whole.
- Distribution: histogram, box, violin or strip. Association: scatter, bubbles, correlation heatmap or pair plot for several numeric features.
- Geography: rates by area, counts by symbol, hex maps to equalize area. Flow: Sankey or funnel. Networks: nodes and links, or chord diagrams for flows between groups. Targets: bullet charts, or a gauge for one bounded KPI. Multiple KPIs: aligned panels. Avoid 3D.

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

### Setup and Style

Run setup once. For money set `unit, currency = 'Revenue (USD)', '$'` or `'Revenue (IDR)', 'Rp'`. Otherwise leave currency empty. Set decimal_comma=True for Indonesian readers. With Rp, 2,500,000 renders as Rp2,5 jt and 2,500,000,000 as Rp2,5 M. Convert timestamps to the reporting zone before grouping. Adjust titles, periods and labels to the audience. Fixed canvases preserve pixel dimensions. Check exported files after resizing.

```python
import warnings
import matplotlib.pyplot as plt
import seaborn as sns
import pandas as pd
import numpy as np

plt.rcParams.update({'figure.figsize': (10, 6), 'figure.dpi': 150,
    'pdf.fonttype': 42, 'figure.constrained_layout.use': True, 'savefig.bbox': None, 'savefig.dpi': 'figure',
    'figure.titlesize': 16, 'xtick.labelsize': 10, 'ytick.labelsize': 10,
    'axes.titlesize': 14, 'axes.titleweight': 'bold', 'axes.labelsize': 11, 'legend.fontsize': 10, 'font.size': 11})
PALETTE_CATEGORICAL = sns.color_palette('colorblind', 6).as_hex()
PALETTE_SEQUENTIAL, PALETTE_DIVERGING = 'YlOrRd', 'RdBu_r'
unit, currency, decimal_comma = 'units', '', False

def numbers(s):
    if s.dtype.kind in 'bcmM' or any(isinstance(v, (bool, np.bool_)) for v in s.dropna()):
        raise ValueError('Expected numeric measures')
    x = pd.to_numeric(s)
    if x.dtype.kind == 'c':
        raise ValueError('Complex measure')
    x = x.astype(float)
    if x.isna().any():
        warnings.warn(f'{x.isna().sum()} missing values: check coverage before excluding')
    if (x.abs() >= 2**53).any():
        raise ValueError('Check precision, units and finite values')
    return x

def no_data(path):
    fig, ax = plt.subplots()
    ax.set_axis_off()
    ax.text(.5, .5, 'No data', ha='center', va='center')
    from pathlib import Path
    metadata = {'.pdf': {'Keywords': 'DataStatus=empty'}, '.png': {'DataStatus': 'empty'},
                '.svg': {'Description': 'DataStatus=empty'}}
    tags = metadata.get(Path(path).suffix.lower())
    try:
        fig.savefig(path, **({'metadata': tags} if tags else {}))
    finally:
        plt.close(fig)

def format_number(val, format_type='number', compact=True, *, prefix=None, exact=False):
    if pd.isna(val) or not np.isfinite(val):
        return '—'
    if prefix is None:
        prefix = currency if format_type == 'currency' else ''
    pct = format_type in ('fraction', 'percent')
    x = abs(float(val)) * (100 if format_type == 'fraction' else 1)
    suffix = '%' if pct else ''
    if exact:
        text = np.format_float_positional(x, trim='-')
    else:
        if compact and not pct:
            scales = ([(12,' T'), (9,' M'), (6,' jt'), (3,' rb')] if prefix == 'Rp'
                      else [(15,'Q'), (12,'T'), (9,'B'), (6,'M'), (3,'K')])
            for power, symbol in scales:
                if x >= 10**power:
                    x, suffix = x / 10**power, symbol
                    break
        places = 2 if pct else 1 if suffix else 3
        if 0 < x < .01:
            places = max(places, 1 - int(np.floor(np.log10(x))))
        text = f'{x:,.{places}f}'.rstrip('0').rstrip('.')
        if suffix and '.' not in text:
            text += '.0'
    if decimal_comma:
        text = text.translate(str.maketrans(',.', '.,'))
    return ('-' if val < 0 else '') + prefix + text + suffix

def labels_for(values, prefix=None):
    prefix = currency if prefix is None else prefix
    values = list(values)
    unique = {x for x in values if pd.notna(x) and np.isfinite(x)}
    for compact in (True, False):
        labels = [format_number(x, compact=compact, prefix=prefix) for x in values]
        if len(set(labels) - {'—'}) == len(unique):
            return labels
    return [format_number(x, prefix=prefix, exact=True) for x in values]

def ticks(axis, counts=False):
    if decimal_comma or (currency and not counts):
        from matplotlib.ticker import Formatter
        prefix = '' if counts else currency
        class Scale(Formatter):
            def __call__(self, x, pos=None):
                return format_number(x, prefix=prefix)

            def format_ticks(self, values):
                return labels_for(values, prefix)
        axis.set_major_formatter(Scale())
```

### Shared series and time axis

Build styles on the unfiltered frame. Above six groups, prefer panels or rank additive totals and combine the tail as “Other” with its membership disclosed. Never sum rates. Set cadence from the source, since missing months can resemble quarters. Use ISO dates in one reporting zone or explicit period labels. One row per series and period.

```python
import unicodedata

cats = df['category']
keys = sorted(cats.dropna().unique(), key=str)
labels = {unicodedata.normalize('NFC', str(k).strip()) for k in keys}
if '' in labels or len(labels) != len(keys) or len(set(map(type, cats.dropna()))) > 1:
    raise ValueError('Use distinct, consistently typed series')
symbols = dict(zip('os^Dvp', ['circle','square','triangle-up','diamond','triangle-down','pentagon']))
styles = {k:(PALETTE_CATEGORICAL[i%6], list(symbols)[(i+i//6)%6]) for i,k in enumerate(keys)}

def period_grid(view, freq='M', complete_events=False):
    if not isinstance(complete_events, bool):
        raise ValueError('Set complete_events to a boolean')
    if view.category.isna().any() or not view.category.isin(styles).all():
        raise ValueError('Unknown or empty series')
    dates = view.date.astype(str)
    if (freq == 'Y' and dates.str.fullmatch(r'\d{4}').all()) or (
        freq == 'Q' and dates.str.fullmatch(r'\d{4}-?Q[1-4]').all()):
        periods = pd.PeriodIndex(dates, freq=freq)
    else:
        if not dates.str.match(r'^\d{4}-\d{2}(?:-|$)').all():
            raise ValueError('Expected ISO dates or matching period labels')
        try:
            ts = pd.to_datetime(dates, format='ISO8601')
        except ValueError as exc:
            raise ValueError('Check ISO dates and consistent timezone offsets') from exc
        if not pd.api.types.is_datetime64_any_dtype(ts):
            raise ValueError('Convert mixed UTC offsets to one reporting zone first')
        periods = ts.dt.tz_localize(None).dt.to_period(freq)
    wide = view.assign(period=periods, value=numbers(view.value)).pivot(
        index='period', columns='category', values='value')
    if wide.dropna(how='all').empty:
        return wide.iloc[:0]
    grid = pd.period_range(periods.min(), periods.max(), freq=freq)
    aligned = wide.reindex(grid)
    if complete_events:
        present = view.assign(period=periods, seen=True).pivot(
            index='period', columns='category', values='seen')
        aligned = aligned.where(present.reindex(grid).notna(), 0)
    return aligned.set_axis(grid.to_timestamp())

def monthly(view):
    return period_grid(view)

def draw(ax, name, values):
    color, marker = styles[name]
    ax.plot(values.index, values, label=str(name), color=color, marker=marker)
```

### Line Chart (Time Series)

Recompute series for each filter before panels or Plotly. Set `df.attrs['cadence']` to M (default), Q, Y or D. For quarterly labels use `2025Q1` with Q, for years use `2025` with Y. Only set `df.attrs['complete_events'] = True` when full event coverage guarantees zero for absent combinations within the observed span. Explicit nulls remain gaps. For missing boundaries or entire series, supply the confirmed calendar and categories with zeros for verified absences before plotting.

```python
cadence = df.attrs.get('cadence', 'M')
series = period_grid(df, cadence, df.attrs.get('complete_events', False))
if series.empty:
    no_data('trend_chart.png')
else:
    fig, ax = plt.subplots(figsize=(12, 5))
    for name, values in series.items():
        draw(ax, name, values)
    ax.set(title='Metric Trend by Category', xlabel='Period', ylabel=unit)
    ax.legend(ax.lines, list(map(str, series.columns)))
    ax.tick_params(axis='x', labelrotation=30)
    ticks(ax.yaxis)
    fig.savefig('trend_chart.png')
```

### Bar Chart (Comparison)

```python
rank = df.assign(metric=numbers(df.metric)).dropna(subset=['metric']).sort_values('metric')
if rank.empty:
    no_data('bar_chart.png')
else:
    fig, ax = plt.subplots()
    bars = ax.barh(range(len(rank)), rank['metric'], tick_label=rank['category'])
    ax.bar_label(bars, labels=labels_for(rank.metric), padding=4)
    ax.margins(x=.28)
    ax.set(title='Metric by Category', xlabel=unit)
    ticks(ax.xaxis)
    fig.savefig('bar_chart.png')
```

### Histogram (Distribution)

```python
values = numbers(df.value).dropna()
if values.empty:
    no_data('histogram.png')
else:
    fig, ax = plt.subplots()
    ax.hist(values, bins=30, color=PALETTE_CATEGORICAL[0])
    stats = [values.mean(), values.median()]
    for name, x, style, label in zip(['Mean','Median'], stats, ['--',':'], labels_for(stats)):
        ax.axvline(x, color=plt.rcParams['text.color'], linestyle=style, label=f'{name} {label}')
    ax.set(title='Distribution of Values', xlabel=unit, ylabel='Frequency')
    ax.legend()
    ticks(ax.xaxis)
    ticks(ax.yaxis, counts=True)
    fig.savefig('histogram.png')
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
    matrix = totals.unstack()
    labels = np.array(labels_for(matrix.to_numpy().ravel())).reshape(matrix.shape)
    sns.heatmap(matrix, annot=labels, fmt='', cmap=PALETTE_SEQUENTIAL,
                cbar_kws={'label': unit}, ax=ax)
    ticks(ax.collections[0].colorbar.ax.yaxis)
    ax.set_title('Metric totals (blank = no data)')
    fig.savefig('heatmap.png')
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
        ticks(ax.yaxis)
        ax.set_title(str(name))
        ax.tick_params(axis='x', labelrotation=45)
    for ax in axes.ravel()[n:]:
        ax.set_visible(False)
    fig.suptitle('Trends by Category')
    fig.savefig('small_multiples.png')
```

### Number Formatting Helpers

Fractions scale by 100. Percentages are already scaled. Keep exact values in the table. Use rb/jt/M/T for rupiah and K/M/B/T/Q for other units. Leave the currency prefix empty when the unit is unknown.

```python
format_number(1/3, 'fraction')  # 33.33% with decimal_comma=False
```

### Interactive Charts with Plotly

The trend uses the same unit and tick labels as the static chart. For scatter plots, set each metric’s unit separately. Supply a prefix only for monetary axes.

```python
import plotly.express as px

style = dict(color='category', symbol='category', category_orders={'category': list(map(str, keys))},
             color_discrete_map={str(k): v[0] for k, v in styles.items()},
             symbol_map={str(k): symbols[v[1]] for k, v in styles.items()})
if not {'date', 'value'} <= set(df):
    pass  # Scatter only
elif series.empty:
    from pathlib import Path
    Path('interactive_chart.html').write_text('<!doctype html><title>No data</title><p>No data</p>')
else:
    long = pd.concat([pd.DataFrame(dict(date=y.index, category=str(k), value=y.to_numpy()))
                      for k, y in series.items()], ignore_index=True)
    from matplotlib.ticker import MaxNLocator
    long['label'] = [format_number(v, 'currency', exact=True) for v in long.value]
    fig = px.line(long, x='date', y='value', markers=True, custom_data=['label'], **style)
    fig.update_traces(connectgaps=False, hovertemplate='%{customdata[0]}<extra>%{fullData.name}</extra>')
    lo, hi = long.value.min(), long.value.max()
    if pd.notna(lo):
        vals = [lo] if lo == hi else MaxNLocator(6).tick_values(lo, hi)
        fig.update_yaxes(tickmode='array', tickvals=vals, ticktext=labels_for(vals))
    fig.update_layout(title='Metric Trend by Category', yaxis_title=unit,
                      separators=',.' if decimal_comma else '.,', hovermode='x unified')
    fig.write_html('interactive_chart.html')

# Optional scatter plot using the same categories.
if {'metric_a', 'metric_b'} <= set(df) and not df.empty:
    fig = px.scatter(df.assign(category=df['category'].astype(str)),
                     x='metric_a', y='metric_b', size='size_metric' if 'size_metric' in df else None,
                     hover_data=[c for c in ['name', 'detail_field'] if c in df], **style)
    # For two monetary metrics, set both prefixes to currency.
    for field, update, prefix in [('metric_a', fig.update_xaxes, ''), ('metric_b', fig.update_yaxes, '')]:
        data = numbers(df[field]).dropna()
        if prefix and not data.empty:
            from matplotlib.ticker import MaxNLocator
            vals = MaxNLocator(6).tick_values(data.min(), data.max())
            update(tickmode='array', tickvals=vals, ticktext=labels_for(vals, prefix))
    fig.update_layout(separators=',.' if decimal_comma else '.,')
    fig.show()
```

Inspired by [Storytelling with Data](https://www.storytellingwithdata.com/).
