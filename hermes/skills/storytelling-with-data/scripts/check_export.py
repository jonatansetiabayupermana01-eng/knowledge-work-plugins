"""Check a PNG or PDF before delivery.

Pemeriksaan teknis saja: ia tidak menilai apakah angka benar, pesan jelas, atau gambar bagus.
Kesalahan (errors) menggagalkan; peringatan (warnings) perlu dilihat orang. --strict menjadikan
peringatan sebagai kegagalan. PNG: butuh Pillow (dan numpy untuk pemeriksaan visual).
PDF: butuh PyMuPDF (fitz).
"""
from argparse import ArgumentParser
import colorsys
import json
from pathlib import Path
import sys
import unicodedata


def clean(text):
    return " ".join(unicodedata.normalize("NFKC", text).split()).casefold()


def lum(rgb):
    def f(c):
        c /= 255
        return c / 12.92 if c <= 0.03928 else ((c + 0.055) / 1.055) ** 2.4
    r, g, b = rgb
    return 0.2126 * f(r) + 0.7152 * f(g) + 0.0722 * f(b)


def contrast(a, b):
    la, lb = lum(a), lum(b)
    hi, lo = max(la, lb), min(la, lb)
    return (hi + 0.05) / (lo + 0.05)


def hexc(rgb):
    return "#%02x%02x%02x" % tuple(int(v) for v in rgb)


def check_png_visual(im, warnings, notes, metrics):
    try:
        import numpy as np
    except ImportError:
        notes.append("numpy tidak ada: pemeriksaan visual PNG dilewati")
        return
    rgb = im.convert("RGB")
    a = np.asarray(rgb).astype(np.int16)
    h, w, _ = a.shape
    corners = np.array([a[0, 0], a[0, -1], a[-1, 0], a[-1, -1]])
    vals, counts = np.unique(corners, axis=0, return_counts=True)
    bg = vals[counts.argmax()]
    metrics["latar"] = hexc(bg)
    ink = (np.abs(a - bg).sum(axis=2) > 24)
    cov = float(ink.mean())
    metrics["isi_persen"] = round(cov * 100, 1)
    if cov < 0.005:
        warnings.append("Hampir kosong: isi hanya %.2f%% dari gambar" % (cov * 100))
    elif cov > 0.45:
        warnings.append("Terlalu padat: isi %.0f%% dari gambar; kurangi elemen" % (cov * 100))
    # Isi menyentuh tepi (terpotong atau tanpa margin)
    band = max(2, int(min(h, w) * 0.01))
    edges = {"atas": ink[:band, :], "bawah": ink[-band:, :], "kiri": ink[:, :band], "kanan": ink[:, -band:]}
    touched = [n for n, m in edges.items() if m.mean() > 0.002]
    if touched:
        warnings.append("Isi menyentuh tepi (%s): kemungkinan terpotong atau tanpa margin" % ", ".join(touched))
    # Warna dominan (kuantisasi 32 tingkat)
    px = a[ink]
    if len(px) == 0:
        return
    q = (px // 32).astype(np.int32)
    key = q[:, 0] * 64 + q[:, 1] * 8 + q[:, 2]
    uniq, cnt = np.unique(key, return_counts=True)
    order = cnt.argsort()[::-1]
    total = float(len(px))
    dominant = []
    for i in order[:12]:
        sel = px[key == uniq[i]]
        c = sel.mean(axis=0)
        dominant.append((tuple(c), cnt[i] / total))
    # Nada beraksen: kelompokkan warna jenuh menurut rona (12 kotak), hitung yang >= 3% dari isi
    hues = {}
    for c, share in dominant:
        r, g, b = [v / 255 for v in c]
        hh, ss, vv = colorsys.rgb_to_hsv(r, g, b)
        if ss > 0.25 and vv > 0.2:
            hues[int(hh * 12) % 12] = hues.get(int(hh * 12) % 12, 0) + share
    strong = [k for k, v in hues.items() if v >= 0.03]
    metrics["rona_beraksen"] = len(strong)
    if len(strong) > 3:
        warnings.append("Banyak warna beraksen (%d rona berbeda): perhatian terpecah; satu aksen biasanya cukup" % len(strong))
    # Kontras isi gelap terhadap latar
    darkest = min((c for c, s in dominant if s >= 0.02), key=lum, default=None)
    if darkest is not None:
        cr = contrast(darkest, tuple(bg))
        metrics["kontras_isi_tergelap"] = round(cr, 1)
        if cr < 4.5:
            warnings.append("Kontras isi terkuat terhadap latar hanya %.1f:1 (<4,5:1)" % cr)
    # Bisakah warna beraksen berbeda rona dibedakan dalam hitam putih? (teks gelap sewarna diabaikan)
    def hsv(c):
        return colorsys.rgb_to_hsv(*[v / 255 for v in c])
    accents = [c for c, s in dominant if s >= 0.01 and hsv(c)[1] > 0.2 and hsv(c)[2] > 0.35]
    lows = []
    for i in range(len(accents)):
        for j in range(i + 1, len(accents)):
            dh = abs(hsv(accents[i])[0] - hsv(accents[j])[0])
            dh = min(dh, 1 - dh) * 360
            if dh >= 25 and abs(lum(accents[i]) - lum(accents[j])) < 0.06:
                lows.append("%s~%s" % (hexc(accents[i]), hexc(accents[j])))
    if lows:
        warnings.append("Warna berbeda rona tetapi sama terangnya (sulit dibedakan di hitam putih): "
                        + ", ".join(lows[:3]) + ". Pastikan ada penanda lain (bentuk, label langsung)")
    # Ketahanan saat diperkecil (thumbnail): berapa banyak isi bertahan
    small = rgb.resize((max(1, w // 4), max(1, h // 4)))
    s = np.asarray(small).astype(np.int16)
    s_ink = (np.abs(s - bg).sum(axis=2) > 60).mean()
    metrics["isi_tersisa_saat_diperkecil_persen"] = round(float(s_ink) * 100, 1)
    if cov > 0 and s_ink < cov * 0.35:
        warnings.append("Sebagian besar isi hilang saat diperkecil 4x: garis atau teks terlalu tipis atau kecil")
    notes.append("Teks dalam PNG tidak dibaca (tanpa OCR): ukuran huruf, salah ketik, dan arti angka harus dilihat orang")


def check(path, size=None, pages=None, expected=(), min_font=9.0, strict=False):
    errors, warnings, notes, metrics, dimensions, texts = [], [], [], {}, [], []
    if path.suffix.lower() == ".png":
        from PIL import Image
        with Image.open(path) as im:
            if im.format != "PNG":
                raise ValueError("Expected PNG content")
            im.load()
            dimensions.append(list(im.size))
            rgba = im.convert("RGBA")
            background = Image.new("RGBA", im.size, "white")
            if all(lo == hi for lo, hi in Image.alpha_composite(background, rgba).getextrema()):
                errors.append("Uniform image on white")
            else:
                check_png_visual(im, warnings, notes, metrics)
        if expected:
            errors.append("PNG text needs manual inspection")
    elif path.suffix.lower() == ".pdf":
        import fitz
        with fitz.open(path) as doc:
            if not doc.is_pdf or doc.needs_pass or not doc.page_count:
                raise ValueError("Expected a readable, nonempty PDF")
            smallest, lowc = None, []
            for page in doc:
                dimensions.append([round(page.rect.width, 2), round(page.rect.height, 2)])
                text = page.get_text()
                texts.append(text)
                if not text.strip() or "�" in text:
                    errors.append(f"Page {page.number+1} has missing or unreadable text")
                for block in page.get_text("dict")["blocks"]:
                    for line in block.get("lines", []):
                        for sp in line["spans"]:
                            if not sp["text"].strip():
                                continue
                            smallest = sp["size"] if smallest is None else min(smallest, sp["size"])
                            c = sp["color"]
                            rgb = ((c >> 16) & 255, (c >> 8) & 255, c & 255)
                            if sp["size"] < 18 and contrast(rgb, (255, 255, 255)) < 4.5:
                                lowc.append(hexc(rgb))
                page.get_pixmap(matrix=fitz.Matrix(.5, .5))
            if smallest is not None:
                metrics["huruf_terkecil_pt"] = round(smallest, 1)
                if smallest < min_font:
                    warnings.append("Huruf terkecil %.1f pt (< %.1f pt)" % (smallest, min_font))
            if lowc:
                warnings.append("Teks kecil berkontras rendah terhadap putih: " + ", ".join(sorted(set(lowc))[:4]))
        for phrase in expected:
            if not any(clean(phrase) in clean(t) for t in texts):
                errors.append("Missing text: " + phrase)
        notes.append("Kontras PDF dihitung terhadap latar putih; latar berwarna tidak dinilai")
    else:
        raise ValueError("Use a PNG or PDF")
    notes.append("Tidak memeriksa: kebenaran angka, kejelasan pesan, kualitas desain, respons pembaca")
    if pages is not None and len(dimensions) != pages:
        errors.append("Unexpected page count")
    if size and any(list(size) != dim for dim in dimensions):
        errors.append("Unexpected size")
    if strict and warnings:
        errors.extend("(strict) " + w for w in warnings)
    return {"file": path.name, "dimensions": dimensions, "errors": errors, "warnings": warnings,
            "metrics": metrics, "notes": notes, "ok": not errors}


def main():
    parser = ArgumentParser(description=__doc__)
    parser.add_argument("file", type=Path)
    parser.add_argument("--size", type=float, nargs=2, help="width height in PNG pixels or PDF points")
    parser.add_argument("--pages", type=int)
    parser.add_argument("--expect", action="append", default=[], help="repeat for each expected PDF phrase")
    parser.add_argument("--min-font", type=float, default=9.0, help="huruf PDF terkecil yang diterima (pt)")
    parser.add_argument("--strict", action="store_true", help="peringatan dianggap gagal")
    args = parser.parse_args()
    try:
        result = check(args.file, args.size, args.pages, args.expect, args.min_font, args.strict)
    except Exception as exc:
        result = {"ok": False, "errors": [str(exc)]}
    print(json.dumps(result, ensure_ascii=False))
    return 0 if result["ok"] else 1


if __name__ == "__main__":
    sys.exit(main())
