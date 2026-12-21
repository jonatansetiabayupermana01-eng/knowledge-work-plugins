# Time series

Run [setup](setup.md) first. Supply `df` with `category`, `date` and `value`.

### Shared series and time axis

Build styles on the unfiltered frame. Above six groups, prefer panels or combine the smallest additive totals as a disclosed “Other”. Never sum rates. Set cadence from the source; missing months can resemble quarters. Use ISO dates in one reporting zone or explicit period labels. Several rows for one series and period raise an error unless `additive=True` confirms summable counts.

```python
import unicodedata

cats = df['category']
keys = sorted(cats.dropna().unique(), key=str)
labels = {unicodedata.normalize('NFC', str(k).strip()) for k in keys}
if '' in labels or len(labels) != len(keys) or len(set(map(type, cats.dropna()))) > 1:
    raise ValueError('Use distinct, consistently typed series')
symbols = dict(zip('os^Dvp', ['circle','square','triangle-up','diamond','triangle-down','pentagon']))
styles = {k:(PALETTE_CATEGORICAL[i%6], list(symbols)[(i+i//6)%6]) for i,k in enumerate(keys)}

def period_grid(view, freq='M', complete_events=False, additive=False):
    if not isinstance(complete_events, bool) or not isinstance(additive, bool):
        raise ValueError('Set complete_events and additive to booleans')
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
    frame = view.assign(period=periods, value=numbers(view.value))
    if frame.duplicated(['period', 'category']).any():
        if not additive:
            raise ValueError('Several rows per series and period: sum counts, never rates')
        frame = frame.groupby(['period', 'category'], observed=True).value.sum(min_count=1).reset_index()
    wide = frame.pivot(index='period', columns='category', values='value')
    if wide.dropna(how='all').empty:
        return wide.iloc[:0]
    grid = pd.period_range(periods.min(), periods.max(), freq=freq)
    aligned = wide.reindex(grid)
    if complete_events:
        present = frame.assign(seen=True).pivot(
            index='period', columns='category', values='seen')
        aligned = aligned.where(present.reindex(grid).notna(), 0)
    return aligned.set_axis(grid.to_timestamp())

def monthly(view):
    return period_grid(view)

def draw(ax, name, values):
    color, marker = styles[name]
    ax.plot(values.index, values, label=str(name), color=color, marker=marker)
```

