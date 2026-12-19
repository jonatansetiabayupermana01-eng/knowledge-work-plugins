"""Run with python3 evaluations/test_ml_edges.py. No data downloads."""
from argparse import Namespace
from contextlib import redirect_stdout
import hashlib
import importlib.util
from io import StringIO
import json
from pathlib import Path
import tempfile
import unittest


def load(folder, name):
    path = Path(__file__).resolve().parents[1] / 'data' / 'skills' / folder / 'scripts' / (name + '.py')
    spec = importlib.util.spec_from_file_location(name, path)
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return module


compare = load('machine-learning', 'compare').compare
replay = load('validate-model', 'replay').replay


class EvidenceChecks(unittest.TestCase):
    def setUp(self):
        tmp = tempfile.TemporaryDirectory()
        self.addCleanup(tmp.cleanup)
        root = Path(tmp.name)
        self.source = root / 'input.csv'
        self.out = root / 'run'
        self.report = self.out / 'evidence.json'
        self.cfg = Namespace(csv=self.source, out=self.out, task='classification', target='y',
                             features=['x', 'b'], time=None, group=None, seed=42, folds=3,
                             iid=True, gap=0, save_model=False)
        self.rows = [f'{i},{bool(i % 3)},{i % 2}\n' for i in range(12)]

    def run_comparison(self, rows):
        self.source.write_text('x,b,y\n' + ''.join(rows), encoding='utf-8')
        with redirect_stdout(StringIO()):
            compare(self.cfg)

    def test_boolean_alias_of_numeric_label(self):
        with self.assertRaisesRegex(ValueError, 'target copy'):
            self.run_comparison([f'{i},{bool(i % 2)},{i % 2}\n' for i in range(12)])
        self.assertFalse(self.out.exists())

    def test_wrong_column_count(self):
        for rows in [['extra,' + row for row in self.rows], [*self.rows[:-1], '9,True\n']]:
            with self.subTest(row=rows[-1]), self.assertRaisesRegex(ValueError, 'field count'):
                self.run_comparison(rows)

    def test_replay_rejects_shifted_rows_even_with_matching_hash(self):
        self.run_comparison(self.rows)
        self.assertEqual(replay(self.source, self.report)['evaluated_rows'], 12)
        self.source.write_text('x,b,y\n' + ''.join('extra,' + row for row in self.rows), encoding='utf-8')
        evidence = json.loads(self.report.read_text())
        evidence['csv_sha256'] = hashlib.sha256(self.source.read_bytes()).hexdigest()
        self.report.write_text(json.dumps(evidence))
        with self.assertRaisesRegex(ValueError, 'field count'):
            replay(self.source, self.report)

    def test_bad_metadata(self):
        self.run_comparison(self.rows)
        original = self.report.read_text()
        for key in ['seed', 'dtype']:
            evidence = json.loads(original)
            if key == 'seed':
                evidence[key] = 'abc'
            else:
                evidence['profile']['feature_types']['x'][key] = 'NONSENSE'
            self.report.write_text(json.dumps(evidence))
            with self.subTest(key=key), self.assertRaisesRegex(ValueError, key):
                replay(self.source, self.report)

    def test_valid_quoted_multiline_fields(self):
        self.run_comparison([f'{i},"a,b\nc",{i % 2}\n' for i in range(12)])
        self.assertEqual(replay(self.source, self.report)['evaluated_rows'], 12)


if __name__ == '__main__':
    unittest.main()
