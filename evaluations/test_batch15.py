"""Local integration invariants for single-source guides."""
import hashlib
import re
import sys
import json
from pathlib import Path
import unittest

ROOT = Path(__file__).resolve().parents[1]
META = ROOT / 'metadata'
sys.path.insert(0, str(ROOT / 'scripts' / 'kb'))
import check_kb  # noqa: E402


class InstalledGuides(unittest.TestCase):
    def assert_pointers(self, folder):
        """SKILL.md carries no pointer lines: the plugin hook delivers knowledge-base/.
        Every knowledge-base file passes the skill-knowledge-base checker."""
        text = (folder/'SKILL.md').read_text()
        self.assertNotIn('local-rules.md', text)
        self.assertNotIn('knowledge-base/', text)
        self.assertNotRegex(text, r'(?i)take precedence|before answering')
        for path in sorted((folder/'knowledge-base').rglob('*.md')):
            self.assertEqual(check_kb.check_file(path), [], path.relative_to(folder).as_posix())

    def test_pointer_and_source(self):
        lock = json.loads((META / 'upstream-lock.json').read_text())
        sources = (ROOT / 'SKILL-SOURCES.md').read_text()
        seen = set()
        for path in (META / 'integrations').glob('*.json'):
            for key, rule in json.loads(path.read_text()).items():
                plugin, slug = key.split('/')
                folder = ROOT / plugin / 'skills' / slug
                guide = folder / 'SKILL.md'
                self.assertFalse(any('knowledge-base' in Path(k).parts for k in rule['managed']))
                source = rule['managed'].get('SKILL.md','')
                if not source.startswith(('affaan-m/ECC/', 'mattpocock/skills/')):
                    continue
                with self.subTest(skill=key):
                    seen.add(slug)
                    self.assertEqual(lock['skills'][key][0],source)
                    # copy: verbatim upstream (the split guides); patch: upstream plus a stored patch.
                    self.assertIn(rule['mode'], ('copy', 'patch'))
                    if rule['mode'] == 'copy':
                        self.assertFalse((ROOT / 'patches' / plugin / slug).exists(), key)
                    self.assert_pointers(folder)
                    a,b,rel=source.split('/',2)
                    repo=a+'/'+b
                    revision=lock.get('revisions',{}).get(source,lock['repositories'][repo]['commit'])
                    self.assertIn('https://github.com/'+repo+'/blob/'+revision+'/'+rel,sources)
                    for relative, original in rule['managed'].items():
                        if relative != 'SKILL.md':
                            self.assertEqual(hashlib.sha256((folder/relative).read_bytes()).hexdigest(),lock['files'][original])
        self.assertTrue({'scholar-evaluation','skill-stocktake','decision-interview',
                         'handoff','teach','to-questionnaire'} <= seen)

    def test_fork_invocation(self):
        handoff = (ROOT/'productivity/skills/handoff/SKILL.md').read_text()
        self.assertNotIn('disable-model-invocation: true',handoff.split('---',2)[1])
        self.assertIn('Reply inline unless a file is requested.',handoff)
        stocktake = (ROOT/'cowork-plugin-management/skills/skill-stocktake/SKILL.md').read_text()
        self.assertIn('disable-model-invocation: true',stocktake.split('---',2)[1])
        pins = json.loads((META/'upstream-lock.json').read_text())['skills']
        self.assertTrue(pins['productivity/decision-interview'][0].endswith('/grilling/SKILL.md'))
        self.assertEqual(len(list((ROOT/'productivity/skills/teach').glob('*-FORMAT.md'))),3)
