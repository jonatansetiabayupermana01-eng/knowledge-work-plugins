#!/usr/bin/env python3
"""Tambah satu entri ke SATU file catatan riset: /opt/data/riset/catatan.md (terbaru di atas).
Pakai: python3 tambah_catatan.py --judul "Riset pagi" [--file /jalur/detail.md] [--status Done|Partial|Blocked] <<'T'
isi entri (markdown)
T
Entri dengan judul + tanggal yang sama diganti, bukan digandakan. Maks 60 entri (yang lama hanya hilang dari catatan; file detail tetap ada)."""
import argparse, sys, os, re, datetime, zoneinfo
P = "/opt/data/riset/catatan.md"
H = "# Catatan riset\n\nSatu file, terbaru di atas. Detail lengkap ada di file yang ditautkan tiap entri.\n"
ap = argparse.ArgumentParser()
ap.add_argument("--judul", required=True)
ap.add_argument("--file", default="")
ap.add_argument("--status", default="")
a = ap.parse_args()
body = sys.stdin.read().strip()
if not body:
    sys.exit("isi entri kosong (kirim lewat stdin)")
now = datetime.datetime.now(zoneinfo.ZoneInfo("Asia/Jakarta"))
tgl = now.strftime("%Y-%m-%d")
head = f"## {tgl} {now.strftime('%H:%M')} — {a.judul}"
extra = []
if a.status: extra.append(f"Status: {a.status}")
if a.file: extra.append(f"Detail: {a.file}")
entry = head + "\n\n" + body + ("\n\n" + "\n".join(extra) if extra else "")
os.makedirs(os.path.dirname(P), exist_ok=True)
text = open(P).read() if os.path.exists(P) else H
first, *entries = re.split(r"\n(?=## \d{4}-\d{2}-\d{2} )", text)
if not first.startswith("# Catatan riset"): first = H.rstrip("\n")
key = re.compile(r"^## " + tgl + r" \d{2}:\d{2} — " + re.escape(a.judul) + r"\s*$", re.M)
entries = [e for e in entries if not key.search(e.split("\n", 1)[0])]
entries = [entry] + entries
entries = entries[:60]
tmp = P + ".tmp"
open(tmp, "w").write(first.rstrip("\n") + "\n\n" + "\n\n".join(e.rstrip("\n") for e in entries) + "\n")
os.replace(tmp, P)
print("ok:", P, len(entries), "entri")
