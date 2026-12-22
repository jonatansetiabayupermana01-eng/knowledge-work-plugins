---
name: edit-from-original
description: Produce a deliverable (Word, Excel, PowerPoint, notebook, PDF form) by copying the user's original file and editing the copy in place, never by rewriting it from scratch. Use whenever the user sends a file and says do/fill/finish/fix/continue it.
version: 1.0.0
platforms: [linux]
metadata:
  hermes:
    tags: [docx, doc, xlsx, pptx, ipynb, template, assignment, tugas, edit, copy]
    category: productivity
    related_skills: [microsoft-office, pdf, ocr-and-documents, jupyter-live-kernel]
---

# Edit from the original

The user's file is the specification. Its layout, headings, numbering, tables, fonts, header/footer, instructions and wording of the questions are part of the answer. Your result must look like the same document, completed.

## Rule 1: copy first, edit the copy
1. Locate the original (attachment cache, /opt/data/uploads, the path the user gave). Never modify it.
2. `cp original.ext /opt/notebooks/<name>-selesai.ext` (or your output folder). All work happens on the copy.
3. Never create the result with a blank `Document()` / new workbook / new deck and retype the content. That drops styles, tables, numbering and headers. If you catch yourself doing it, stop and go back to the copy.

## Rule 2: read the whole original before writing
- Dump every paragraph, table cell, header/footer, comment, text box. Find: the task list, rubric, page/word limits, naming rules, deadlines, language.
- List the required sections and questions as a checklist. Each one must appear in the result, in the original order and with the original numbering.
- Anything you cannot read (image, scanned page, equation object): say so. Do not guess.

## Rule 3: edit in place
- Word: use the `microsoft-office` skill scripts (`docx_template.py`, comments/tracked changes). Replace or insert text at run level so formatting survives: write into the existing paragraph's first run, delete the other runs. Insert new paragraphs by copying the neighbouring paragraph's style, not by calling add_paragraph with defaults. Fill tables cell by cell. Keep images, headers, page numbers.
- Excel: openpyxl on the copy; keep formulas (do not paste computed values over them), number formats, merged cells, column widths.
- PowerPoint: python-pptx on the copy; reuse the existing layouts and placeholders.
- Notebook (.ipynb): nbformat on the copy: keep the original markdown cells and instructions, add or fill code/markdown cells after them, run the cells, keep real outputs. No fake outputs.
- `.doc` / `.xls` / `.ppt`: convert once with `soffice --headless --convert-to docx|xlsx|pptx --outdir <dir> file`, then follow the rules above. Deliver docx if the user cannot get the old format back; mention it.

## Rule 4: content quality
- Answer exactly what the document asks, with the original's wording as headings. No generic essay filler.
- Facts, numbers, citations must come from a source you opened (the user's files, /opt/cadangan, web with the date). Label assumptions. Use Indonesian unless the document is in another language.
- Data work: run the code, report real results. Charts: produce them from the data and insert as images or native charts.
- Never invent a name, student ID, date, grade or signature. Leave a marked placeholder `[ISI: ...]` and list it in your reply.

## Rule 5: verify before sending (do not skip)
1. Reopen the saved file with the same library and print its text structure; compare with the original: same headings and order, nothing left empty, no leftover `{{ }}` tokens or `[ISI` placeholders you did not report.
2. Render and look: `soffice --headless --convert-to pdf --outdir /tmp/check file`, then `pdftoppm -r 60 -png file.pdf /tmp/check/p`; open a few pages with the vision tool. Check tables, images, page breaks, fonts.
3. Compare to the original render: if the look changed, you rebuilt instead of edited. Redo from the copy.
4. Run notebooks top to bottom; zero errors.

## Rule 6: deliver
- Save as `<original-name>-selesai.<ext>` next to your other output, never overwrite the original.
- Send with `MEDIA:/absolute/path` on its own line (see the Slack file rules). If sending fails, give the path.
- Reply result-first: what is done, what is placeholder, what you could not verify, where the file is. Short.

## Quick recipe (docx)
```bash
cp "$ORIG" "$OUT"
python - <<'PY'
import docx
d = docx.Document("$OUT")
for i,p in enumerate(d.paragraphs): print(i, p.style.name, repr(p.text[:90]))
for ti,t in enumerate(d.tables):
    for ri,r in enumerate(t.rows): print("T",ti,ri,[c.text[:25] for c in r.cells])
PY
```
Then edit those paragraphs and cells, save, and run Rule 5.
