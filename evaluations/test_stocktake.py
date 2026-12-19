"""Run the read-only stocktake helper against temporary plugin fixtures."""
import json
from pathlib import Path
import subprocess
import sys
from tempfile import TemporaryDirectory
import unittest

SKILLS = Path(__file__).resolve().parents[1] / 'cowork-plugin-management' / 'skills'
SCAN = SKILLS / 'skill-stocktake' / 'scripts' / 'quick_scan.py'
DOC = '---\nname: demo\ndescription: Check one case.\n---\n# Check\n'


class Stocktake(unittest.TestCase):
    def setUp(self):
        tmp = TemporaryDirectory()
        self.addCleanup(tmp.cleanup)
        self.root = Path(tmp.name)
        self.folder = self.root / 'sample/skills/demo'
        self.folder.mkdir(parents=True)
        self.file = self.folder / 'SKILL.md'
        self.file.write_text(DOC)

    def scan(self, *paths, code=0):
        run = subprocess.run([sys.executable, '-I', '-B', str(SCAN), *paths],
                             cwd=self.root, capture_output=True, text=True)
        self.assertEqual(run.returncode, code, run.stdout + run.stderr)
        if code == 2:
            self.assertEqual(run.stdout, '')
            return None
        return json.loads(run.stdout)

    def test_scoped_and_read_only(self):
        other = self.root / 'sample/skills/other'
        other.mkdir()
        (other / 'SKILL.md').write_text('broken')
        before = {f: f.read_bytes() for f in self.root.rglob('*') if f.is_file()}
        result = self.scan('sample/skills/demo/scripts/check.py', 'sample/skills/demo/references/file.md')
        self.assertEqual(result, {'sample/skills/demo': []})
        after = {f: f.read_bytes() for f in self.root.rglob('*') if f.is_file()}
        self.assertEqual(before, after)

    def test_header_and_body(self):
        self.file.write_text('---\nname: other\ndescription: ""\ndisable-model-invocation: "true"\n---')
        output = self.scan('sample/skills/demo/SKILL.md', code=1)
        self.assertEqual(len(output['sample/skills/demo']), 4)

    def test_bad_yaml_redacted(self):
        self.file.write_text('---\nprivate: [sensitive\n---\n')
        result = self.scan('sample/skills/demo/SKILL.md', code=1)
        self.assertEqual(result, {'sample/skills/demo': ['Invalid UTF-8 or YAML']})

    def test_removed_skill(self):
        self.file.unlink()
        result = self.scan('sample/skills/demo/SKILL.md', code=1)
        self.assertEqual(result, {'sample/skills/demo': ['Missing SKILL.md']})

    def test_outside_scope(self):
        for name in ['../skills/demo/SKILL.md', '.claude/skills/demo/SKILL.md',
                     '/sample/skills/demo/SKILL.md', 'sample/skills/demo/../SKILL.md',
                     'sample/skills/demo/.private/data', r'sample\skills\demo\SKILL.md']:
            with self.subTest(path=name):
                self.scan(name, code=2)

    def test_symlink(self):
        (self.root / 'alias').symlink_to(self.root / 'sample', target_is_directory=True)
        result = self.scan('alias/skills/demo/SKILL.md', code=1)
        self.assertEqual(result, {'alias/skills/demo': ['Symlink refused']})


if __name__ == '__main__':
    unittest.main()
