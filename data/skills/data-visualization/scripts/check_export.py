"""Check a PNG or PDF before delivery. Requires Pillow for PNG or PyMuPDF for PDF."""
from argparse import ArgumentParser
import json
from pathlib import Path
import re
import sys
import unicodedata


def clean(text):
    text = unicodedata.normalize("NFKC", text).replace("−", "-")
    return " ".join(text.split()).casefold()


def phrase_pattern(phrase):
    """Keep literal text search, but protect numbers at either end."""
    value = clean(phrase)
    if not value:
        raise ValueError("Expected text cannot be empty")
    left = right = ""
    if value[0].isdigit():
        left = r"(?<![\w.,+-])(?<![+-] )"
        if re.match(r"\d{3}(?!\d)", value):
            left += r"(?<!\d )"
    if value[-1].isdigit():
        right = r"(?!\w|[.,]\d| ?[%‰]| \d{3}(?!\d))"
    elif value[-1] in "%‰":
        right = r"(?!\d)"
    return re.compile(left + re.escape(value) + right)


def check(path, size=None, pages=None, expected=()):
    errors, dimensions = [], []
    if path.suffix.lower() == ".png":
        from PIL import Image
        with Image.open(path) as im:
            if im.format != "PNG":
                raise ValueError("Expected PNG content")
            im.load()
            dimensions.append(list(im.size))
            if im.mode == "RGB" and "transparency" not in im.info:
                visible = im
            else:
                rgba = im.convert("RGBA")
                visible = Image.new("RGBA", im.size, "white")
                visible.alpha_composite(rgba)
            if all(lo == hi for lo, hi in visible.getextrema()):
                errors.append("Uniform image on white")
        if expected:
            errors.append("PNG text needs manual inspection")
    elif path.suffix.lower() == ".pdf":
        import fitz
        missing = {phrase: phrase_pattern(phrase) for phrase in expected}
        with fitz.open(path) as doc:
            if not doc.is_pdf or doc.needs_pass or not doc.page_count:
                raise ValueError("Expected a readable, nonempty PDF")
            for page in doc:
                dimensions.append([round(page.rect.width, 2), round(page.rect.height, 2)])
                blocks = [b[4] for b in page.get_text("blocks", flags=fitz.TEXTFLAGS_TEXT) if b[6] == 0]
                if not any(t.strip() for t in blocks) or any("\ufffd" in t for t in blocks):
                    errors.append(f"Page {page.number+1} has missing or unreadable text")
                if missing:
                    normalized = [clean(t) for t in blocks]
                    missing = {
                        phrase: pattern for phrase, pattern in missing.items()
                        if not any(pattern.search(t) for t in normalized)
                    }
                preview = page.get_pixmap(matrix=fitz.Matrix(.5, .5))
                # Count whole pixels in C rather than visiting every channel in Python.
                pixels = preview.samples
                if pixels.count(pixels[:preview.n]) == preview.width * preview.height:
                    errors.append(f"Page {page.number+1} appears uniform at preview size")
        errors.extend("Missing text: " + phrase for phrase in missing)
    else:
        raise ValueError("Use a PNG or PDF")
    if pages is not None and len(dimensions) != pages:
        errors.append("Unexpected page count")
    if size and any([round(n, 2) for n in size] != dim for dim in dimensions):
        errors.append("Unexpected size")
    return {"file": path.name, "dimensions": dimensions, "errors": errors, "ok": not errors}


def main():
    parser = ArgumentParser(description=__doc__)
    parser.add_argument("file", type=Path)
    parser.add_argument("--size", type=float, nargs=2, help="width height in PNG pixels or PDF points")
    parser.add_argument("--pages", type=int)
    parser.add_argument("--expect", action="append", default=[], help="expected phrase in one PDF text block; use --expect=-10%% for negative values")
    args = parser.parse_args()
    try:
        result = check(args.file, args.size, args.pages, args.expect)
    except Exception as exc:
        result = {"ok": False, "errors": [str(exc)]}
    print(json.dumps(result, ensure_ascii=False))
    return 0 if result["ok"] else 1


if __name__ == "__main__":
    sys.exit(main())
