#!/usr/bin/env python3
"""OCR for kept PDFs without a text layer (status.csv text_ok = 0).

    python3 -m scripts.screening.ocr_scanned WORKDIR RID [RID ...]

Each page is rendered with pdftoppm at 200 dpi into WORKDIR/<rid>/ and read by tesseract (eng);
the pages are written to data/pdfs/txt/<rid>.txt with the pipeline's "=== PAGE n ===" markers,
so the judge's quote check works page by page as for any other paper. The paper's status.csv
row is updated (pages, chars, text_ok, note "OCR (tesseract, 200 dpi)") and WORKDIR/ocr_ids.txt
lists the ids, ready for `fulltext_judge --ids`. First used on 1 Nov 2026 for seven papers.
"""

import csv, subprocess, sys, os, glob
from datetime import datetime, timezone
from pathlib import Path
ROOT = str(Path(__file__).resolve().parents[2])
WORK = sys.argv[1]; ids = sys.argv[2:]
rows = list(csv.DictReader(open(f"{ROOT}/data/pdfs/status.csv"))); hdr = list(rows[0].keys())
by = {r["rid"]: r for r in rows}
for rid in ids:
    d = f"{WORK}/{rid}"; os.makedirs(d, exist_ok=True)
    for f in glob.glob(f"{d}/*.png"): os.remove(f)
    subprocess.run(["pdftoppm", "-r", "200", "-png", f"{ROOT}/data/pdfs/pdf/{rid}.pdf", f"{d}/p"], check=True)
    pngs = sorted(glob.glob(f"{d}/p-*.png"), key=lambda p: int(p.rsplit("-", 1)[1][:-4]))
    out, chars = [], 0
    for i, png in enumerate(pngs, 1):
        txt = subprocess.run(["tesseract", png, "-", "-l", "eng"], capture_output=True, text=True).stdout
        out.append(f"=== PAGE {i} ===\n{txt}\n"); chars += len(txt)
    open(f"{ROOT}/data/pdfs/txt/{rid}.txt", "w", encoding="utf-8").write("".join(out))
    r = by[rid]; pages = len(pngs)
    r.update(pages=str(pages), chars=str(chars), chars_per_page=str(round(chars / pages) if pages else 0),
             text_ok=str(int(pages > 0 and chars / pages >= 200)), note="OCR (tesseract, 200 dpi)",
             at=datetime.now(timezone.utc).isoformat(timespec="seconds"))
    print(f"{rid}: {pages} pages, {chars:,} chars, text_ok={r['text_ok']}", flush=True)
with open(f"{ROOT}/data/pdfs/status.csv", "w", newline="") as f:
    w = csv.DictWriter(f, fieldnames=hdr); w.writeheader(); w.writerows(rows)
open(f"{WORK}/ocr_ids.txt", "w").write("\n".join(ids) + "\n")
