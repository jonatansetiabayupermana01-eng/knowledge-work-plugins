"""Standalone edge tests for check_export.py. Run with Python 3, Pillow and PyMuPDF."""
from importlib.util import module_from_spec, spec_from_file_location
from pathlib import Path
from tempfile import TemporaryDirectory
import unittest

from PIL import Image
import pymupdf

PATH = Path(__file__).resolve().parents[1] / "data/skills/data-visualization/scripts/check_export.py"
spec = spec_from_file_location("check_export", PATH)
export = module_from_spec(spec)
spec.loader.exec_module(export)


class ExportEdges(unittest.TestCase):
    def setUp(self):
        directory = TemporaryDirectory()
        self.addCleanup(directory.cleanup)
        self.root = Path(directory.name)

    def pdf(self, *pages, keywords=""):
        path = self.root / "report.pdf"
        with pymupdf.open() as document:
            for text in pages:
                page = document.new_page(width=320, height=160)
                page.insert_text((20, 60), text)
            document.set_metadata({"keywords": keywords})
            document.save(path)
        return path

    def test_keywords_with_additional_tags(self):
        path = self.pdf("No data", keywords="chart, DataStatus=empty; archived")
        self.assertIn("No-data placeholder", export.check(path)["errors"])
        self.assertTrue(export.check(path, allow_empty=True)["ok"])

    def test_partial_keyword_is_not_placeholder(self):
        path = self.pdf("Net gain 10%", keywords="DataStatus=emptyish")
        self.assertTrue(export.check(path, expected=["10%"])["ok"])

    def test_currency_sign_is_part_of_value(self):
        path = self.pdf("Loss -$123.45")
        self.assertFalse(export.check(path, expected=["$123.45"])["ok"])
        self.assertTrue(export.check(path, expected=["-$123.45"])["ok"])

    def test_currency_amount_preserves_sign(self):
        path = self.pdf("Loss -$123.45")
        self.assertFalse(export.check(path, expected=["123.45"])["ok"])

    def test_spaced_rupiah_preserves_sign(self):
        path = self.pdf("Loss - Rp 123")
        self.assertFalse(export.check(path, expected=["Rp 123"])["ok"])
        self.assertFalse(export.check(path, expected=["123"])["ok"])
        self.assertTrue(export.check(path, expected=["- Rp 123"])["ok"])

    def test_unsigned_currency_is_accepted(self):
        path = self.pdf("Sales $123.45")
        self.assertTrue(export.check(path, expected=["$123.45", "123.45"])["ok"])

    def test_page_boundaries(self):
        path = self.pdf("Net", "growth")
        self.assertFalse(export.check(path, expected=["Net growth"])["ok"])
        self.assertTrue(export.check(path, expected=["Net", "growth"], pages=2)["ok"])

    def test_transparent_pixels_over_white(self):
        path = self.root / "empty.png"
        image = Image.new("RGBA", (2, 1), (255, 255, 255, 255))
        image.putpixel((1, 0), (0, 0, 0, 0))
        image.save(path)
        self.assertFalse(export.check(path)["ok"])

    def test_static_checker_rejects_animated_png(self):
        path = self.root / "animated.png"
        frame = Image.new("RGB", (8, 8), "white")
        frame.putpixel((1, 2), (10, 15, 30))
        frame.save(path, save_all=True, append_images=[Image.new("RGB", frame.size, "white")],
                   duration=100, loop=0)
        self.assertFalse(export.check(path)["ok"])


if __name__ == "__main__":
    unittest.main()
