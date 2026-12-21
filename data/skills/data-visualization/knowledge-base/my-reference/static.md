# Static charts

Read when drawing bars, histograms or heatmaps.

Run [setup](setup.md) first. For each example, supply a DataFrame named `df` with the columns the example uses. Bars require `metric` and `category`, histograms require `value`, and heatmaps require `row_dim`, `col_dim` and an additive `metric`.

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
