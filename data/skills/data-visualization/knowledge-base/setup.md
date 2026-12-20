# Chart setup and numbers

### Setup and Style

Run setup once. Match the user’s requested currency and locale. For confirmed units, examples include `unit, currency = 'Revenue (USD)', '$'` or `'Revenue (IDR)', 'Rp'`. Otherwise leave currency empty. Set decimal_comma=True for Indonesian readers. With Rp, 2,500,000 renders as Rp2,5 jt and 2,500,000,000 as Rp2,5 M. Convert timestamps to the reporting zone before grouping. Adjust titles, periods and labels to the audience. Fixed canvases preserve pixel dimensions. Check exported files after resizing.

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

### Number Formatting Helpers

Fractions scale by 100. Percentages are already scaled. Keep exact values in the table. Use rb/jt/M/T for rupiah and K/M/B/T/Q for other units. Leave the currency prefix empty when the unit is unknown.

```python
format_number(1/3, 'fraction')  # 33.33% with decimal_comma=False
```
