"""Offline, synthetic CLI checks for structured text and metric reconciliation."""
import json
from pathlib import Path
import re
import subprocess
import sys
from tempfile import TemporaryDirectory
import unittest

SKILLS = Path(__file__).resolve().parents[1] / 'data' / 'skills'
BRIDGE = SKILLS / 'validate-data'
EXTRACT = SKILLS / 'structured-text-extraction' / 'scripts' / 'extract_orders.py'


def run(script, *args, source=''):
    return subprocess.run(
        [sys.executable, '-I', '-B', str(script), *args],
        input=source, capture_output=True, text=True, timeout=10,
    )


class StructuredText(unittest.TestCase):
    def extract(self, source):
        result = run(EXTRACT, source=source)
        self.assertEqual(result.returncode, 0, result.stderr)
        return json.loads(result.stdout)

    def test_valid_ambiguous_and_unmatched(self):
        rows = self.extract('Order 001 | Rp 2500000\n\nOrder 002 | Rp 2,5\nunknown')
        self.assertEqual([row['line'] for row in rows], [1, 3, 4])
        self.assertEqual([row['status'] for row in rows], ['accepted', 'review', 'review'])
        self.assertEqual([row['amount_idr'] for row in rows], [2500000, None, None])
        self.assertEqual(rows[0]['id'], '001')
        self.assertEqual(rows[1]['flags'], ['invalid_amount_or_layout'])
        self.assertEqual(rows[2]['flags'], ['unknown_layout'])

    def test_duplicate_in_malformed_row_flags_both(self):
        rows = self.extract('Order 12 | Rp 5000\nOrder 12 | Rp invalid\n')
        for row in rows:
            self.assertIn('duplicate_id', row['flags'])
            self.assertEqual(row['status'], 'review')

    def test_empty_and_extra_text(self):
        self.assertEqual(self.extract('  \n'), [])
        rows = self.extract('Order 01 | Rp 99 ignore this\nOrder 02 | Rp 0')
        self.assertEqual(rows[0]['status'], 'review')
        self.assertEqual(rows[1]['amount_idr'], 0)


class Reconciliation(unittest.TestCase):
    def setUp(self):
        tmp = TemporaryDirectory()
        self.addCleanup(tmp.cleanup)
        self.path = Path(tmp.name) / 'bridge.json'
        guide = (BRIDGE / 'references/metric-reconciliation.md').read_text()
        self.data = json.loads(re.search(r'```json\n(.*?)\n```', guide, re.S)[1])

    def check(self, source=None, args=()):
        self.path.write_text(json.dumps(self.data) if source is None else source)
        return run(BRIDGE / 'scripts/bridge_check.py', str(self.path), *args)

    def test_example_and_unexplained_gap(self):
        result = self.check()
        self.assertEqual(result.returncode, 0, result.stderr)
        self.assertIn('BALANCED', result.stdout)
        self.data['items'].pop()
        result = self.check()
        self.assertEqual(result.returncode, 1)
        self.assertIn('residual 1 (tolerance 0): UNEXPLAINED', result.stdout)

    def test_invalid_evidence(self):
        self.data['items'][0]['evidence'] = ' '
        result = self.check()
        self.assertEqual(result.returncode, 1)
        self.assertIn('invalid bridge:', result.stderr)
        self.assertNotIn('BALANCED', result.stdout)

    def test_exact_precision_and_explicit_tolerance(self):
        self.data['opening']['value'] = '123456789012345678901234567890.01'
        self.data['closing']['value'] = '123456789012345678901234567885.00'
        del self.data['tolerance']
        result = self.check()
        self.assertEqual(result.returncode, 1)
        self.assertIn('residual 0.01', result.stdout)
        self.assertEqual(self.check(args=('--tolerance', '0.01')).returncode, 0)

    def test_duplicate_fields_and_invalid_values(self):
        for override in ['"value": 1, "value": 105', '"value": true', '"value": "Infinity"',
                         '"value": null', '"value": 1e-3000']:
            with self.subTest(override=override):
                result = self.check(json.dumps(self.data).replace('"value": 105', override))
                self.assertEqual(result.returncode, 1)
                self.assertIn('invalid bridge:', result.stderr)
                self.assertNotIn('Traceback', result.stderr)


if __name__ == '__main__':
    unittest.main()
