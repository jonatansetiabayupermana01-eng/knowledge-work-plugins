"""Check PNG pixels (Pillow, plus PyPNG for 16-bit color/alpha) or PDF text
and page dimensions (PyMuPDF >= 1.24.3). Review rendering manually too.
"""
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
        # Preserve the sign even when a currency separates it from the digits.
        # Python lookbehinds must each have a fixed width.
        for currency in (r"[$€£¥₹]", "rp"):
            for before in ("", " "):
                for after in ("", " "):
                    left += rf"(?<![+-]{before}{currency}{after})"
        if re.match(r"\d{3}(?!\d)", value):
            left += r"(?<!\d )"
    elif re.match(r"(?:[$€£¥₹]|rp) ?\d", value):
        left = r"(?<![+-])(?<![+-] )"
    if value[-1].isdigit():
        right = r"(?!\w|[.,]\d| ?[%‰]| \d{3}(?!\d))"
    elif value[-1] in "%‰":
        right = r"(?!\d)"
    return re.compile(left + re.escape(value) + right)


def uniform_png(path, im):
    """Compare visible samples before quantization. Pillow truncates multichannel 16-bit PNGs."""
    from PIL import Image
    if im.mode in ("I", "I;16", "I;16B") and "transparency" not in im.info:
        low, high = im.getextrema()
        return low == high
    with path.open("rb") as source:
        header = source.read(26)
        if header[24] == 16:
            try:
                import png
            except ImportError as exc:
                raise ValueError("Install pypng to check this 16-bit PNG") from exc
            source.seek(0)
            _, _, rows, info = png.Reader(file=source).asDirect()
            channels, alpha = info["planes"], info["alpha"]
            first = None
            for row in rows:
                for j in range(0, len(row), channels):
                    pixel = row[j:j+channels]
                    # Compare exact 16-bit colors composited over white, scaled by 65535.
                    color = tuple((65535 - value) * pixel[-1] for value in pixel[:-1]) if alpha else tuple(pixel)
                    if first is None:
                        first = color
                    elif first != color:
                        return False
            return True
    if im.mode == "RGB" and "transparency" not in im.info:
        visible = im
    else:
        rgba = im.convert("RGBA")
        visible = Image.new("RGBA", im.size, "white")
        visible.alpha_composite(rgba)
    return all(lo == hi for lo, hi in visible.getextrema())


def text_runs(blocks):
    """Join nearby blocks in reading order. Never bridge columns or pages intentionally."""
    parts, prev = [], None
    for x0, y0, x1, y1, text, *_ in blocks:
        text = clean(text)
        if not text:
            continue
        if prev:
            left, top, right, bottom, height = prev
            h = max(height, y1 - y0)
            same_line = abs(y0 - top) <= .4*h and -.2*h <= x0 - right <= 2*h
            wrapped = -.3*h <= y0 - bottom <= 2*h and x0 <= right and x1 >= left
            if not (same_line or wrapped):
                yield " ".join(parts)
                parts = []
        parts.append(text)
        prev = x0, y0, x1, y1, y1 - y0
    if parts:
        yield " ".join(parts)


def zero_slot_defined(page, font):
    # Type 3 codes may start at zero. Require an actual drawing for that slot.
    doc = page.parent
    for ref, _, kind, base, *_ in page.get_fonts():
        if kind != "Type3" or base.split("+")[-1] != font:
            continue
        differences = doc.xref_get_key(ref, "Encoding/Differences")[1]
        match = re.match(r"\[\s*0\s*/([\w.-]+)(?=[\s/\]])", differences)
        if match and match[1] != ".notdef":
            key = doc.xref_get_key(ref, "CharProcs/" + match[1])
            if key[0] == "xref" and doc.xref_is_stream(int(key[1].split()[0])):
                return True
    return False


def missing_glyph(page):
    # Type 42 may retain valid Unicode while drawing .notdef. Type 3 can draw
    # missing characters as named Form XObjects absent from extracted text.
    for span in page.get_texttrace():
        # Matplotlib 3.11 can encode readable Unicode with nonzero fallback glyphs.
        # Inspect drawn spans only. A font listed in page resources may be unused.
        fallback = re.match(r"^(?:[A-Z]{6}\+)?Last[ _-]?Resort(?:HE)?(?:[- ,]|$)",
                            span["font"], re.I)
        visible = [gid for code, gid, *_ in span["chars"] if not chr(code).isspace()]
        if (visible and fallback) or (0 in visible and not zero_slot_defined(page, span["font"])):
            return True
    names = [name for _, name, *_ in page.get_xobjects() if ".notdef" in name]
    if names:
        contents = page.read_contents()
        return any(re.search(rb"/" + re.escape(name.encode()) + rb"\s+Do\b", contents)
                   for name in names)
    return False


def check(path, size=None, pages=None, expected=(), allow_empty=False):
    path = Path(path)
    errors, dimensions = [], []
    if path.suffix.lower() == ".png":
        from PIL import Image
        with Image.open(path) as im:
            if im.format != "PNG":
                raise ValueError("Expected PNG content")
            if getattr(im, "is_animated", False):
                errors.append("Animated PNG requires frame-by-frame inspection")
            im.load()
            dimensions.append(list(im.size))
            if im.info.get("DataStatus") == "empty" and not allow_empty:
                errors.append("No-data placeholder")
            if uniform_png(path, im):
                errors.append("Uniform image on white")
        if expected:
            errors.append("PNG text needs manual inspection")
    elif path.suffix.lower() == ".pdf":
        import pymupdf
        missing = {phrase: phrase_pattern(phrase) for phrase in expected}
        with pymupdf.open(path) as doc:
            if not doc.is_pdf or doc.needs_pass or not doc.page_count:
                raise ValueError("Expected a readable, nonempty PDF")
            # New exports use standard Keywords. v4.4 wrote a custom Info key.
            tags = re.split(r"[,;\s]+", doc.metadata.get("keywords") or "")
            empty = ("DataStatus=empty" in tags or
                     doc.xref_get_key(-1, "Info/DataStatus") == ("string", "empty"))
            if empty and not allow_empty:
                errors.append("No-data placeholder")
            for page in doc:
                dimensions.append([round(page.rect.width, 2), round(page.rect.height, 2)])
                blocks = [b for b in page.get_text("blocks", flags=pymupdf.TEXTFLAGS_TEXT, sort=True)
                          if b[6] == 0]
                runs = list(text_runs(blocks))
                if not runs or any("\ufffd" in t for t in runs):
                    errors.append(f"Page {page.number+1} has missing or unreadable text")
                if missing_glyph(page) or any(re.search(r"[□▯]{2,}", t) for t in runs):
                    errors.append(f"Page {page.number+1} has possible missing glyphs")
                missing = {
                    phrase: pattern for phrase, pattern in missing.items()
                    if not any(pattern.search(t) for t in runs)
                }
                preview = page.get_pixmap(matrix=pymupdf.Matrix(.5, .5))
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
    parser.add_argument("--expect", action="append", default=[], help="expected phrase in adjacent PDF text blocks on one page. Use --expect=-10%% for negative values")
    parser.add_argument("--allow-empty", action="store_true", help="permit marked no-data PNGs and PDFs")
    args = parser.parse_args()
    try:
        result = check(args.file, args.size, args.pages, args.expect, args.allow_empty)
    except Exception as exc:
        result = {"ok": False, "errors": [str(exc)]}
    print(json.dumps(result, ensure_ascii=False))
    return 0 if result["ok"] else 1


if __name__ == "__main__":
    sys.exit(main())
