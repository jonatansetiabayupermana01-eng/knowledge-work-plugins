"""Check that edits and missing resources really cause verification to fail."""
from pathlib import Path
import shutil
import subprocess
import sys
import tempfile
import unittest


class Integrity(unittest.TestCase):
    def test_mutations(self):
        source = Path(__file__).resolve().parents[1]
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp) / 'edition'
            import json
            registry = json.loads((source / 'metadata/skill-registry.json').read_text())
            for folder in [*registry['scope'], 'metadata', '.claude-plugin']:
                shutil.copytree(source / folder, root / folder, symlinks=True)
            verifier = root / 'evaluations/verify_knowledge.py'
            verifier.parent.mkdir()
            shutil.copyfile(Path(__file__).with_name(verifier.name), verifier)
            def verify():
                return subprocess.run([sys.executable, '-I', '-O', '-B', str(verifier)],
                                      capture_output=True, text=True)
            clean = verify()
            self.assertEqual(clean.returncode, 0, clean.stderr)
            for path, reason in [
                ('data/skills/data-visualization/SKILL.md', 'Changed:'),
                ('data/skills/data-visualization/scripts/check_export.py', 'Changed or extra:'),
                ('infrastructure/skills/docker-patterns/knowledge-base/my-reference/compose-checks.md', 'Changed or extra:'),
                ('enterprise-search/.mcp.json', 'MCP configuration'),
            ]:
                with self.subTest(path=path):
                    p = root / path
                    original = p.read_bytes()
                    try:
                        if reason.startswith('Changed'):
                            p.write_bytes(original + b'\n# edited\n')
                        else:
                            p.unlink()
                        result = verify()
                        self.assertNotEqual(result.returncode, 0)
                        self.assertIn(reason, result.stderr)
                    finally:
                        p.write_bytes(original)


if __name__ == '__main__':
    unittest.main()
