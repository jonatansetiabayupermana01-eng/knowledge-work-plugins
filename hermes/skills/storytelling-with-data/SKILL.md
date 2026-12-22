---
name: storytelling-with-data
description: Independent companion to Anthropic's Data skills. Use for audience-facing charts, executive slides, data stories, visual makeovers, dashboard summaries and standalone reports. Turn a validated finding into a focused narrative with readable comparisons and uncertainty. Skip for SQL, raw exploration and routine monitoring unless communication is requested.
---

# Storytelling with Data

## Plan, render and check

Use the user's language and intended medium. Keep planning notes out of the deliverable. Reuse upstream analysis, filters and code. With Anthropic Data, let analyze establish the evidence, use this guide before create-viz or data-visualization renders it, then check the export. Never assume a companion is installed. Work directly from supplied evidence when sufficient.

1. For new visuals, redesigns or cross-chart reviews, read [Design decisions](references/design-decisions.md). Reuse the brief. Choose colors by data meaning by default. Fill the project's team palette automatically from available evidence or propose an editable fallback. Skip routine color questions. Ask only about material conflicts, required standards you cannot verify or unresolved audience and decision priorities. Reuse settled choices across the project.
2. Check the unit, population, period, denominator and missingness. Compare the strongest competing interpretation. Return unresolved arithmetic to analysis or narrow the claim. Do not simulate missing evidence.
3. Write a working sentence linking a finding, proof and consequence. Test whether it still holds by segment, per unit and under uncertainty where relevant. If a qualification changes the decision, put it next to the claim.
4. For complex comparisons, unfamiliar conventions or competing focal points, look up a matching reference and compare feasible designs using [Design decisions](references/design-decisions.md). Give one visual priority. Lead with a short finding. Preserve the full observed shape, visibly label the first and last comparable periods **and their values**, and mark material breaks. For forecasts, label the last observation and final projection separately. Let the chart carry the numbers. Remove repeated prose before shrinking text.
5. Render from shared data and a single design specification. Inspect the full set side by side, at thumbnail and reading size. Test color assignments after reordering and filtering series. Correct and recheck any drift. Never claim a human response, test or deployment you did not observe.

## Load selectively

Start with the core. Read only the relevant sections for the current difficulty. Avoid loading the entire directory.

- [Context](references/context.md) for ambiguous briefs, roles or upstream handoffs.
- [Narrative](references/storytelling.md) for conflicting signals, decisions or unsupported explanations.
- [Chart refinement](references/chart-refinement.md) for temporal, distributional or multivariate choices.
- [Visual design](references/visual-design.md) for hierarchy, accessibility and dense layouts.
- [Presentation](references/presentation.md) for slides, briefings or multiple media.
- [Dashboard to story](references/dashboard-to-story.md) for filtered dashboards or recurring updates.
- [Evaluation](references/evaluation.md) for release checks, critique and revision. For local PDF or PNG checks, run `python scripts/check_export.py --help` when useful.

Treat this as independent guidance. Keep third-party branding out of deliverables.

## Cara pakai di profil ini (catatan pemasangan, bukan bagian skill asli)

Skill ini pendamping, bukan pengganti. Urutan kerja di profil data-scientist:
1. `analyze` (dan `statistical-analysis`, `ds-validation` bila ada model) menghitung dan menetapkan bukti. Angka tidak dihitung ulang di skill ini.
2. `validate-data` memeriksa metodologi dan angka sebelum dibagikan. Bila ia menemukan masalah, perbaiki di analisis, bukan di grafik.
3. **Skill ini** menentukan pesan, perbandingan, label, warna, dan caveat: baca `references/design-decisions.md` untuk visual baru, lalu hanya bagian lain yang relevan.
4. `create-viz` atau `data-visualization` menggambar sesuai spesifikasi dari langkah 3 (Python: matplotlib, seaborn, plotly).
5. Periksa hasil ekspor: `python3 scripts/check_export.py <berkas.png|pdf> [--size L T] [--pages N] [--expect "frasa"]`. Pakai Python yang punya PIL dan PyMuPDF (di Hermes natif: Python venv Hermes). Lulus skrip hanya berarti teknis beres, bukan bahwa gambarnya benar atau bagus.

Aturan tambahan di sini:
- Bahasa keluaran: Indonesia, format angka Indonesia (titik ribuan, koma desimal) kecuali pembaca meminta lain.
- Rujukan web di `design-decisions.md`: cari hanya dengan deskripsi umum, tanpa nama, angka, atau berkas pribadi. Catat tautan yang benar-benar dibuka; jangan mengutip yang tidak dibuka.
- Tulis di akhir jawaban: pesan utama, perbandingan yang dipilih dan alasannya, caveat yang mengubah keputusan, dan apa saja yang diperiksa (angka dilacak ke sumber, skrip ekspor, inspeksi visual). Katakan terus terang bila pembaca sungguhan belum menilai.
- Skill `data-storytelling` (format Konteks, Temuan, Tindakan untuk hasil model) dan `fokus-visual-narasi` (versi lama, duplikat) bukan pilihan utama untuk tugas grafik dan slide; pakai skill ini.
- Menggambar: matplotlib tidak ada di venv Hermes. Ia terpasang terpisah di `/opt/data/tools/pylib`. Jalankan skrip gambar dengan `PYTHONPATH=/opt/data/tools/pylib python3 skrip.py` dan `matplotlib.use("Agg")`. Pasang PYTHONPATH hanya untuk skrip gambar, jangan untuk analisis (folder itu membawa versi numpy dan dateutil sendiri yang bisa menimpa venv). Simpan PNG di dalam `/opt/data`, bukan `/tmp`.
- `scripts/check_export.py` versi diperluas (asli diarsipkan di `/opt/data/arsip-profil/check_export.py.asli`). Jalankan dari folder yang bersih dengan `python -I`; jangan dari `/tmp` (ada berkas `dis.py` yang menimpa pustaka standar). Hasil JSON punya `errors` (menggagalkan), `warnings` (perlu dilihat), `metrics`, dan `notes` (hal yang tidak diperiksa). PNG: isi menyentuh tepi, terlalu kosong atau padat, jumlah rona beraksen, kontras isi terhadap latar, warna berbeda rona tetapi sama terangnya, isi hilang saat diperkecil. PDF: huruf terkecil (`--min-font`, bawaan 9 pt) dan teks kecil berkontras rendah. `--strict` menganggap peringatan sebagai gagal. Tangani setiap peringatan: perbaiki, atau tulis di ringkasan kenapa diabaikan (misalnya warna sama terang tetapi sudah dibedakan dengan bentuk penanda). Lulus tanpa peringatan tetap bukan bukti bahwa grafiknya benar atau bagus; teks dalam PNG tidak dibaca.
