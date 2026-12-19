"""Regression checks for the data skill ZIP packager. Requires PyYAML."""
import subprocess
import sys
import unittest
import zipfile
from pathlib import Path
from tempfile import TemporaryDirectory

SCRIPT = Path(__file__).resolve().parents[1] / "data/skills/data-context-extractor/scripts/package_data_skill.py"


class PackageTests(unittest.TestCase):
    def setUp(self):
        directory = TemporaryDirectory()
        self.addCleanup(directory.cleanup)
        self.root = Path(directory.name)
        self.source = self.root / ".claude/skills/demo"
        self.source.mkdir(parents=True)
        self.header = self.source / "SKILL.md"
        self.header.write_text("---\nname: demo\ndescription: >\n  Demo skill\n---\nBody\n")
        self.archive = self.source / "demo.zip"

    def package(self, success=True):
        result = subprocess.run(
            [sys.executable, "-I", "-B", str(SCRIPT), str(self.source)],
            cwd=self.source, capture_output=True, text=True,
        )
        self.assertEqual(result.returncode, 0 if success else 1, result.stdout + result.stderr)
        if not success:
            self.assertIn("Validation failed", result.stdout)

    def test_hidden_parent_and_repeated_in_place_packaging(self):
        for path in ["references/info.md", ".env", "scripts/__pycache__/file.pyc", "junk.pyc"]:
            file = self.source / path
            file.parent.mkdir(exist_ok=True, parents=True)
            file.write_text("example")
        self.package()
        self.package()
        with zipfile.ZipFile(self.archive) as archive:
            self.assertCountEqual(archive.namelist(), ["demo/SKILL.md", "demo/references/info.md"])
            self.assertEqual(archive.read("demo/SKILL.md"), self.header.read_bytes())

    def test_skip_symlinks(self):
        private = self.root / "outside"
        private.mkdir()
        (private / "note.md").write_text("private")
        try:
            (self.source / "file").symlink_to(private / "note.md")
            (self.source / "folder").symlink_to(private, target_is_directory=True)
        except OSError as error:
            self.skipTest(str(error))
        self.package()
        with zipfile.ZipFile(self.archive) as archive:
            self.assertEqual(archive.namelist(), ["demo/SKILL.md"])

    def test_invalid_headers(self):
        for body in ["---\nname: demo\n---\ndescription: body only", "---\nname: demo\ndescription: [\n---",
                     "---\nname: demo\ndescription: ' '\n---", "---\nname: demo\ndescription: missing end"]:
            with self.subTest(body=body):
                self.header.write_text(body)
                self.package(success=False)
                self.assertFalse(self.archive.exists())


if __name__ == "__main__":
    unittest.main()
