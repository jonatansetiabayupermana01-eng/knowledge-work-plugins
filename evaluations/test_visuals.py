"""Run the local chart examples on synthetic values in a temporary directory."""
import os
from pathlib import Path
import re
import tempfile
import unittest

import matplotlib
matplotlib.use('Agg')
import pandas as pd

examples = Path(__file__).resolve().parents[1] / 'data/skills/data-visualization/knowledge-base/my-reference'
doc = '\n'.join((examples / name).read_text(encoding='utf-8')
                for name in ('setup.md', 'number-format.md', 'time-series.md', 'line-charts.md',
                             'static.md', 'interactive.md'))


def example(title, state):
    section = doc.split('### ' + title, 1)[1]
    exec(re.search(r'^```python\n(.*?)^```', section, re.M | re.S)[1], state)


class Visuals(unittest.TestCase):
    def setUp(self):
        tmp = tempfile.TemporaryDirectory()
        self.addCleanup(tmp.cleanup)
        self.addCleanup(os.chdir, Path.cwd())
        os.chdir(tmp.name)
        self.ctx = {}
        example('Setup and Style', self.ctx)
        example('Number Formatting Helpers', self.ctx)
        self.addCleanup(self.ctx['plt'].close, 'all')
        self.ctx.update(currency='Rp', decimal_comma=True)

    def test_units(self):
        label = self.ctx['labels_for']
        self.assertEqual(label([2500, -1500000, 2500000000, 2500000000000, None]),
                         ['Rp2,5 rb', '-Rp1,5 jt', 'Rp2,5 M', 'Rp2,5 T', '—'])
        self.assertEqual(label([-1.11111, -1.11112]), ['-Rp1,11111', '-Rp1,11112'])
        self.assertEqual(label([2500000], ''), ['2,5M'])
        self.ctx.update(currency='$', decimal_comma=False)
        fmt = self.ctx['format_number']
        self.assertEqual(fmt(-1500000, 'currency'), '-$1.5M')
        self.assertEqual(fmt(.25, 'fraction'), '25.0%')
        self.ctx.update(currency='')
        self.assertEqual(fmt(2500000, 'currency'), '2.5M')

    def test_placeholders(self):
        for ext in ('svg', 'jpg', 'png', 'pdf'):
            with self.subTest(ext=ext):
                path = Path('none.' + ext)
                self.ctx['no_data'](path)
                self.assertGreater(path.stat().st_size, 100)

    def test_trend(self):
        try:
            import plotly.express
        except ImportError:
            self.skipTest('Install Plotly for the interactive example')
        self.ctx['df'] = pd.DataFrame(dict(category=['A','A'], date=['2025-01','2025-02'],
                                           value=[-1500000,2500000]))
        example('Shared series', self.ctx)
        example('Line Chart', self.ctx)
        scale = self.ctx['ax'].yaxis.get_major_formatter()
        self.assertEqual(scale(-1500000), '-Rp1,5 jt')
        example('Interactive Charts', self.ctx)
        fig = self.ctx['fig']
        self.assertEqual(list(fig.layout.yaxis.ticktext), scale.format_ticks(fig.layout.yaxis.tickvals))
        self.assertEqual(fig.data[0].customdata[0][0], '-Rp1500000')
        self.assertTrue(Path('interactive_chart.html').is_file())

    def test_duplicate_periods(self):
        self.ctx['df'] = pd.DataFrame(dict(category=['A', 'A', 'B'], date=['2025-01', '2025-01', '2025-03'],
                                           value=[2, 3, 7]))
        example('Shared series', self.ctx)
        grid = self.ctx['period_grid']
        with self.assertRaisesRegex(ValueError, 'never rates'):
            grid(self.ctx['df'])
        series = grid(self.ctx['df'], additive=True)
        self.assertEqual(series['A'].iloc[0], 5)
        self.assertTrue(pd.isna(series['A'].iloc[1]))
        self.assertEqual(series['B'].iloc[2], 7)
        filled = grid(self.ctx['df'], complete_events=True, additive=True)
        self.assertEqual(filled['A'].iloc[1], 0)


if __name__ == '__main__':
    unittest.main()
