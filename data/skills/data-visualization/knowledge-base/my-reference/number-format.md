# Number formatting

Read when formatting numbers, currency or units.

Run [setup](setup.md) first. With Rp, 2,500,000 renders as Rp2,5 jt.

### Number Formatting Helpers

Fractions scale by 100 (`format_number(1/3, 'fraction')` gives 33.33%); percentages are already scaled. Keep exact values in tables. Without a known unit, leave the prefix empty.

```python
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
