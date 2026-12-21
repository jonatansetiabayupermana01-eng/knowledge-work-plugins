# Line charts

Read when drawing line charts or small multiples for a trend.

Run [setup](setup.md) and [time series](time-series.md) first. Skip saving the line chart if unnecessary.

### Line Chart (Time Series)

Recompute series for each filter before panels or Plotly. Set `df.attrs['cadence']` to M (default), Q, Y or D. For quarterly labels use `2025Q1` with Q, for years use `2025` with Y. Set `df.attrs['additive'] = True` only for counts or amounts. Only set `df.attrs['complete_events'] = True` when full event coverage guarantees zero for absent combinations within the observed span. Explicit nulls remain gaps. For missing boundaries or entire series, supply the confirmed calendar and categories with zeros for verified absences before plotting.

```python
cadence = df.attrs.get('cadence', 'M')
series = period_grid(df, cadence, df.attrs.get('complete_events', False), df.attrs.get('additive', False))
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
