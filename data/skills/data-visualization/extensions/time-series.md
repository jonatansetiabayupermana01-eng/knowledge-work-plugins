# Time series and panels

Run [setup](setup.md) first. Supply a DataFrame named `df` with `category`, `date` and `value`. For panels or an interactive trend, compute `cadence` and `series` from the line example. Skip saving the line chart if unnecessary.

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
