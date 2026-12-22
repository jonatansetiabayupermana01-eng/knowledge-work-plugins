---
name: pilih-model
description: Pilih atau ganti model bot sendiri (hanya 9router), sesuai tier peran. Dipakai saat tugas butuh model lebih kuat atau lebih murah, atau kuota satu vendor habis.
version: 1.0.0
platforms: [linux]
metadata:
  hermes:
    tags: [model, tier, 9router, fallback]
    category: productivity
---

# Pilih model sendiri

Semua model lewat 9router. Tier (aturan Jonatan):
| Tier | Anthropic | OpenAI | Siapa |
|---|---|---|---|
| Perencana | cc/claude-opus-5-5 | cx/gpt-6.2-sol | HANYA bot `planner` |
| Kerja | cc/claude-sonnet-5-5 | cx/gpt-6.1-terra | pengerjaan tugas |
| Ringan | cc/claude-haiku-5-5 | cx/gpt-6-luna | hal ringan: cek, ringkas, rutinitas |
| Astra | - | cx/gpt-6.2-astra | hanya eval, atau membuat desain pertama untuk ditiru |

Kuota habis di satu vendor: otomatis pindah ke pasangan tier yang sama di vendor lain (Anthropic <-> OpenAI). Sudah dipasang di tiap bot; tidak perlu diatur ulang.

## Cara
```
python3 /opt/data/shared-skills/productivity/pilih-model/ganti_model.py --sekarang
python3 /opt/data/shared-skills/productivity/pilih-model/ganti_model.py --daftar
python3 /opt/data/shared-skills/productivity/pilih-model/ganti_model.py cx/gpt-6.1-terra
python3 /opt/data/shared-skills/productivity/pilih-model/ganti_model.py cx/gpt-6.2-astra --alasan eval
```
Berlaku di sesi baru. Skrip hanya mengubah model profilmu sendiri, mencatat ke `/opt/data/model-changes.log`, dan menyetel cadangan pasangannya.

## Aturan
- Mulai dari tier perannya. Naik tier hanya kalau tugas jelas gagal di tier sekarang dan sebutkan alasannya ke orkestrator; turun ke Ringan kalau tugasnya hanya rutinitas.
- Opus dan Sol hanya untuk `planner`. Astra hanya untuk eval atau desain acuan (`--alasan eval|desain-acuan`), lalu kembalikan ke tier kerja setelah selesai.
- Untuk SATU kartu kanban, jangan ganti model profil: orkestrator memakai `hermes kanban create ... --model <id> --provider custom`.
- DILARANG mengubah provider, base_url, atau kunci API, dan dilarang memakai model di luar daftar. Skrip menolaknya; jangan mencari jalan lain (edit config.yaml langsung, `hermes model`, dan sejenisnya).
- Model dan API tetap urusan Jonatan: kalau semua model gagal, lapor, jangan menambah provider.
