---
name: docling-chapter-notes
description: Use when writing notes from Docling output.
---

# Docling chapter notes

User spec: attachment `Catatan-Hermes-Docling.md` (Jonatan). Reply in Indonesian.

## Rules
- Sole source = Docling `raw/<ID>/<ver>/document.json`. Never open original PDF/DOCX, no web fill-in, no embeddings, no keyword lists, no whole-chapter copies, no closing summary repeating points.
- Before writing, locate the JSON: `find / -name document.json`. If absent, report Blocked and ask for the path or permission to install/convert (`docling` pip install needs approval). Do not invent content; the guide's Bab 3 example is illustrative only.
- One file per chapter: `notes/<ID>/<ver>/bab-NN.md`. Header: Dokumen, Versi ekstraksi, Halaman, File raw, Versi baca.
- Per topic: 1-2 core sentences (extractive), `Poin inti` bullets with `concept - pages`, named formula in `$$ $$` plus symbol meaning, then `Blok sumber #/texts/N` and explanation/example refs.
- Order = Docling reading order via child refs, not raw array order. Keep `prov` page_no; do not shift printed page numbers.
- Doubtful formula/heading/page: mark **Perlu verifikasi**; no guessing. Discussion notes go in `annotations/`, never into raw or notes.
- Drop formula sections for non-math material; use events/impact, idea/evidence, etc.
