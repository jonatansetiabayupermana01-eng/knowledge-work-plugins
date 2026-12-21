import sys
from pathlib import Path
import unittest

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT/'scripts'))
from build import difference, merge, rules
from audit import load, LOCK, REG, META, sha


class Build(unittest.TestCase):
    path = 'data/skills/test/SKILL.md'
    old = b'old\n2\n3\n4\n5\n6\n7\n8\n9\nend\n'

    def test_three_way(self):
        local = self.old.replace(b'old', b'local')
        upstream = self.old.replace(b'end', b'new')
        patch = difference(self.path, self.old, local)
        result = merge(self.path, self.old, upstream, patch)
        self.assertEqual(result, local.replace(b'end', b'new'))
        again = difference(self.path, upstream, result)
        self.assertEqual(merge(self.path, upstream, upstream, again), result)

    def test_conflict(self):
        patch = difference(self.path, self.old, b'local\n')
        with self.assertRaises(ValueError):
            merge(self.path, self.old, b'incoming\n', patch)
        with self.assertRaises(ValueError):
            merge('other', self.old, self.old, patch)

    def test_rules(self):
        policy = rules()
        registry = load(REG)
        pins = load(LOCK)
        for item in registry['skills']:
            key = item['skill']
            if key not in policy:
                continue
            for name, source in policy[key]['managed'].items():
                self.assertIn(source, pins['skills'][key])
                if name.startswith('references/ecc-'):
                    self.assertEqual(sha((ROOT/item['path']).with_name('SKILL.md').parent.joinpath(name).read_bytes()),
                                     pins['files'][source])
        self.assertEqual(set(load(META/'skill-baseline.json')['skills']), set(pins['skills']))

    def test_non_optional_rules(self):
        for name, terms in {
            'machine-learning': ['do not tune against that result', 'inside the training fold'],
            'validate-model': ['Never train or tune', 'Never execute untrusted'],
            'data-visualization': ['unknown currency prefix empty', 'dated exchange rate'],
            'create-viz': ['Block stale downloads', 'omit unknown currency prefixes'],
            'analyze': ['Avoid causal claims', 'growth from zero is undefined'],
            'pytorch-patterns': ['finite gradients', 'logits directly', 'loss denominator'],
            'structured-text-extraction': ['redacted excerpts', 'Review ambiguous records'],
        }.items():
            body = (ROOT/'data'/'skills'/name/'SKILL.md').read_text().split('---', 2)[2]
            if name in ('pytorch-patterns','structured-text-extraction'):
                # The data plugin's hook delivers knowledge-base/ (rules every run,
                # my-reference/ by its "Read when" line), so no link is needed.
                for path in sorted((ROOT/'data'/'skills'/name/'knowledge-base').rglob('*.md')):
                    body += '\n' + path.read_text()
            for term in terms:
                self.assertIn(term, body, name)
