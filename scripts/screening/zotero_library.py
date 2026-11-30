#!/usr/bin/env python3
"""Pick up every PDF stored in the local Zotero library and bring it into the pipeline.

    python3 -m scripts.screening.zotero_library            # then: calibration_sample --status

No export needed. The script copies the Zotero database (never touching the original,
which Zotero keeps open), lists every item with a stored PDF and matches it to a pool
record: by the rid:<record_id> tag or note the BibTeX round trip carries, else by DOI,
else by normalised title. So a PDF saved with the Zotero Connector from a landing page,
which creates a new item without our tag, is matched as well.

The matched rows are written in Zotero's CSV export vocabulary and handed to
zotero_import.py, which copies each PDF to data/pdfs/pdf/<record_id>.pdf, extracts
its page-marked text and rewrites status.csv and missing_pdf.csv for --set.
"""

import argparse
import csv
import json
import re
import shutil
import sqlite3
import subprocess
import sys
import tempfile
from pathlib import Path

if __package__ in (None, ""):
    sys.path.insert(0, str(Path(__file__).resolve().parents[2]))
    __package__ = "scripts.screening"

from ..paths import ABSTRACTS, PDF_DIR  # noqa: E402
from .common import SCREEN, load_pool  # noqa: E402
from .zotero_import import index_pool, match_row  # noqa: E402

ROOT = Path(__file__).resolve().parents[2]
ZOTERO = Path.home() / "Zotero"

QUERY = """
SELECT parent.itemID, att.key, ia.path,
  (SELECT v.value FROM itemData d JOIN fields f ON f.fieldID = d.fieldID JOIN itemDataValues v ON v.valueID = d.valueID
   WHERE d.itemID = parent.itemID AND f.fieldName = 'title'),
  (SELECT v.value FROM itemData d JOIN fields f ON f.fieldID = d.fieldID JOIN itemDataValues v ON v.valueID = d.valueID
   WHERE d.itemID = parent.itemID AND f.fieldName = 'DOI'),
  (SELECT v.value FROM itemData d JOIN fields f ON f.fieldID = d.fieldID JOIN itemDataValues v ON v.valueID = d.valueID
   WHERE d.itemID = parent.itemID AND f.fieldName = 'url'),
  (SELECT group_concat(t.name, '; ') FROM itemTags it JOIN tags t ON t.tagID = it.tagID WHERE it.itemID = parent.itemID),
  (SELECT group_concat(n.note, ' ') FROM itemNotes n WHERE n.parentItemID = parent.itemID)
FROM itemAttachments ia
JOIN items att ON att.itemID = ia.itemID
JOIN items parent ON parent.itemID = ia.parentItemID
WHERE ia.contentType = 'application/pdf'
  AND att.itemID NOT IN (SELECT itemID FROM deletedItems)
  AND parent.itemID NOT IN (SELECT itemID FROM deletedItems)
"""


def library_rows():
    with tempfile.TemporaryDirectory() as tmp:
        for name in ("zotero.sqlite", "zotero.sqlite-wal", "zotero.sqlite-shm"):
            if (ZOTERO / name).exists():
                shutil.copy2(ZOTERO / name, Path(tmp) / name)
        con = sqlite3.connect(Path(tmp) / "zotero.sqlite")
        rows = con.execute(QUERY).fetchall()
        con.close()
    out = []
    for _, key, path, title, doi, url, tags, notes in rows:
        if not path:
            continue
        p = ZOTERO / "storage" / key / path[len("storage:"):] if path.startswith("storage:") else Path(path)
        if not p.exists():
            continue
        rids = re.findall(r"rid:([0-9a-f]{12})", f"{tags or ''} {notes or ''}")
        out.append({"Key": key, "Title": title or "", "DOI": doi or "", "Url": url or "",
                    "Manual Tags": "; ".join(f"rid:{r}" for r in rids), "Automatic Tags": "",
                    "File Attachments": str(p)})
    return out


def main() -> int:
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--set", help="CSV with a record_id column: the records that need full text "
                                  "(default: every kept T1 record)")
    ap.add_argument("--dry-run", action="store_true")
    a = ap.parse_args()
    pool = load_pool()
    na = ABSTRACTS / "pool_no_abstract.jsonl"
    if na.exists():
        for line in na.open():
            e = json.loads(line)
            pool.setdefault(e["record_id"], e)
    idx = index_pool(pool)
    rows, how = [], {}
    for r in library_rows():
        rid, h = match_row(r, idx)
        if rid:
            rows.append({**r, "Manual Tags": f"rid:{rid}"})
            how[h] = how.get(h, 0) + 1
    tmpdir = Path(tempfile.mkdtemp())
    if a.set:
        set_file = Path(a.set)
        wanted = {r["record_id"] for r in csv.DictReader(set_file.open())}
    else:                                 # every record the abstract screener kept for T1
        t1 = {json.loads(l)["record_id"] for l in (ABSTRACTS / "T1_pool.jsonl").open()}
        wanted = {json.loads(l)["record_id"] for l in (SCREEN / "decisions.jsonl").open()
                  if json.loads(l)["status"] == "kept"} & t1
        set_file = tmpdir / "kept_T1.csv"
        set_file.write_text("record_id\n" + "".join(f"{r}\n" for r in sorted(wanted)))
    rows = [r for r in rows if r["Manual Tags"][4:] in wanted]
    have = {p.stem for p in PDF_DIR.glob("*.pdf")}
    new = {r["Manual Tags"][4:] for r in rows} - have
    print(f"Zotero items with a stored PDF matched to the records wanted: {len(rows)} (by {how}, all records); "
          f"new to the pipeline: {len(new)}")
    if a.dry_run or not rows:
        return 0
    out = tmpdir / "zotero_library.csv"
    with out.open("w", newline="") as f:
        w = csv.DictWriter(f, fieldnames=list(rows[0].keys()))
        w.writeheader()
        w.writerows(rows)
    cmd = [sys.executable, "-m", "scripts.screening.zotero_import", "--csv", str(out), "--set", str(set_file)]
    return subprocess.run(cmd, cwd=ROOT).returncode


if __name__ == "__main__":
    sys.exit(main())
