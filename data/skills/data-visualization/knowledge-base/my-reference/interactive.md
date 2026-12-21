# Interactive HTML

Read when building interactive Plotly charts.

Run [setup](setup.md) and [shared styles](time-series.md#shared-series-and-time-axis) first. For trends, compute `series` from the [line example](line-charts.md#line-chart-time-series). Scatter plots require `category`, `metric_a` and `metric_b`.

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
