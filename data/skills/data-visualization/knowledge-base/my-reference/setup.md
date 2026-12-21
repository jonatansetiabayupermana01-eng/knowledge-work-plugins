# Chart setup

Read when preparing any chart, before choosing a chart type: units, currency, locale and shared imports.

Run once before any chart. Use only columns that exist in `df`. If a needed column, such as the counts behind a rate, is missing, say so instead of writing code for a guessed name.

### Setup and Style

Match the user's currency and locale, for example `unit, currency = 'Revenue (IDR)', 'Rp'`. Otherwise leave currency empty. Set decimal_comma=True for Indonesian readers. Then run [number formatting](number-format.md). Convert timestamps to the reporting zone before grouping. Fixed canvases preserve pixel dimensions; check exported files after resizing.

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
```
