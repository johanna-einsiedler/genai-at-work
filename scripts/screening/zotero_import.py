#!/usr/bin/env python3
"""Bring the PDFs Zotero retrieved back into the pipeline, with page-marked text.

    python3 -m scripts.screening.zotero_import --csv ~/Downloads/zotero.csv [--link] [--force]
    python3 -m scripts.screening.zotero_import --scan            # PDFs dropped by hand into pdf/
    python3 -m scripts.screening.zotero_import --csv ~/Downloads/zotero.csv --abstracts
                                                                 # only copy abstracts into manual_abstracts.csv
    python3 -m scripts.screening.zotero_import --csv export.ris --abstracts   # a RIS export works too

The round trip: export_bibtex.py writes a .bib whose entries carry a tag
rid:<record_id>; Zotero imports it, "Find Available PDF" fetches what it can,
and File > Export Library as CSV gives one row per item with the tag in
"Manual Tags" and the stored file path in "File Attachments". This script maps
each row back to its pool record by that tag (falling back to DOI, arXiv id or
normalised title if the tag was lost), copies the PDF to
data/pdfs/pdf/<rid>.pdf and extracts its text with "=== PAGE n ===" markers
to data/pdfs/txt/<rid>.txt — the same layout the quote checker expects.

Writes screening/fulltext/T1/status.csv (one row per record seen) and
screening/fulltext/T1/missing_pdf.csv (records of the requested set without a PDF,
for hand retrieval).

With --abstracts, the export's "Abstract Note" column is copied into
screening/abstract/manual_abstracts.csv for the matching records (only where the
sheet's abstract is still empty), and nothing else is touched; the next
build_pool run picks them up and re-filters those records.
"""

import argparse
import re
import shutil
import sys
from datetime import datetime, timezone
from pathlib import Path

if __package__ in (None, ""):
    sys.path.insert(0, str(Path(__file__).resolve().parents[2]))
    __package__ = "scripts.screening"

from ..paths import ABSTRACTS, FULLTEXT_T1  # noqa: E402
from .common import SCREEN, load_pool, read_csv, write_csv  # noqa: E402

ROOT = Path(__file__).resolve().parents[2]
from ..paths import FULLTEXT_T1 as FULL, PDFS, PDF_DIR, TXT_DIR  # noqa: E402
PDF, TXT = PDF_DIR, TXT_DIR
STATUS_COLS = ["rid", "pdf_found", "pdf_path", "pages", "chars", "chars_per_page", "text_ok",
               "zotero_key", "match", "note", "at"]


def norm_title(t):
    import unicodedata
    return re.sub(r"[^a-z0-9]", "", unicodedata.normalize("NFKD", t or "").lower())[:90]


def norm_doi(d):
    d = (d or "").strip().lower()
    return re.sub(r"^https?://(dx\.)?doi\.org/", "", d) or None


def page_text(pdf_path):
    """Text with '=== PAGE n ===' markers, as scripts/build_workspaces.py writes it."""
    from pypdf import PdfReader
    reader = PdfReader(str(pdf_path))
    out = []
    for i, page in enumerate(reader.pages, start=1):
        out.append(f"\n=== PAGE {i} ===\n")
        out.append(page.extract_text() or "")
    return "".join(out), len(reader.pages)


def rids_from_tags(row):
    tags = (row.get("Manual Tags") or "") + ";" + (row.get("Automatic Tags") or "")
    return [t.strip()[4:] for t in tags.split(";") if t.strip().startswith("rid:")]


def read_export(path):
    """Rows of a Zotero export in the CSV column vocabulary, from CSV or RIS."""
    path = Path(path)
    if path.suffix.lower() != ".ris":
        return read_csv(path)
    import re
    from ..search.import_manual import parse_ris
    text = path.read_text(encoding="utf-8-sig", errors="replace")
    chunks = [c for c in re.split(r"^ER  -.*$", text, flags=re.M) if c.strip()]
    rows = []
    for rec, raw in zip(parse_ris(text), chunks):
        kws = re.findall(r"^KW  - (.*)$", raw, re.M)
        # the rid may also sit in a note ("N1  - <p>rid:...</p>") when the tag was not kept
        kws += [f"rid:{m}" for m in re.findall(r"rid:([0-9a-f]{12})", "\n".join(re.findall(r"^N1  - (.*)$", raw, re.M)))]
        urls = re.findall(r"^(?:UR|L1|L2)  - (.*)$", raw, re.M)
        rows.append({"Key": "", "Title": rec.get("title") or "", "DOI": rec.get("doi") or "",
                     "Url": rec.get("url") or (urls[0] if urls else ""),
                     "Abstract Note": rec.get("abstract") or "",
                     "Manual Tags": "; ".join(kws), "Automatic Tags": "",
                     "File Attachments": "; ".join(u for u in urls if u.lower().endswith(".pdf"))})
    return rows


def index_pool(pool):
    by_doi, by_arxiv, by_title = {}, {}, {}
    for rid, e in pool.items():
        for d in (e.get("dois") or ([e["doi"]] if e.get("doi") else [])):
            by_doi[norm_doi(d)] = rid
        if e.get("arxiv_id"):
            by_arxiv[re.sub(r"v\d+$", "", str(e["arxiv_id"]).lower())] = rid
        t = norm_title(e.get("title"))
        if len(t) > 20:
            by_title[t] = rid
    return by_doi, by_arxiv, by_title


def match_row(row, idx):
    """(record_id, how) for a Zotero CSV row."""
    rids = rids_from_tags(row)
    if rids:
        return rids[0], "tag"
    by_doi, by_arxiv, by_title = idx
    d = norm_doi(row.get("DOI"))
    if d and d in by_doi:
        return by_doi[d], "doi"
    m = re.search(r"arxiv\.org/(?:abs|pdf)/(\d{4}\.\d{4,5})", row.get("Url") or "")
    if m and m.group(1) in by_arxiv:
        return by_arxiv[m.group(1)], "arxiv"
    t = norm_title(row.get("Title"))
    if t in by_title:
        return by_title[t], "title"
    return None, None


def attachments(row):
    paths = [Path(p.strip()) for p in (row.get("File Attachments") or "").split(";") if p.strip()]
    pdfs = [p for p in paths if p.suffix.lower() == ".pdf" and p.exists()]
    return sorted(pdfs, key=lambda p: -p.stat().st_size)


def place(src, rid, link, force):
    dst = PDF / f"{rid}.pdf"
    if dst.exists() and not force:
        return dst, False
    from .common import rejected_pdfs, sha256_bytes
    if (rid, sha256_bytes(Path(src).read_bytes())) in rejected_pdfs():
        print(f"   {rid}: {Path(src).name} is on the rejected list (wrong document); skipped")
        return None, False
    if dst.exists() or dst.is_symlink():
        dst.unlink()
    if link:
        dst.symlink_to(src.resolve())
    else:
        shutil.copy2(src, dst)
    return dst, True


def extract(rid, force):
    pdf, txt = PDF / f"{rid}.pdf", TXT / f"{rid}.txt"
    if txt.exists() and not force:
        text = txt.read_text(encoding="utf-8", errors="replace")
        return text.count("=== PAGE "), len(text), ""
    try:
        text, pages = page_text(pdf)
    except Exception as e:  # noqa: BLE001 — encrypted or broken PDFs are reported, not fatal
        return 0, 0, f"{type(e).__name__}: {e}"[:120]
    # a lone surrogate from a math font would stop the write: replace it, keep the page
    txt.write_text(text.encode("utf-8", "replace").decode("utf-8"), encoding="utf-8")
    return pages, len(text), ""


def import_abstracts(csv_path, pool):
    """Zotero's 'Abstract Note' -> manual_abstracts.csv, for records still without one."""
    sheet = ABSTRACTS / "manual_abstracts.csv"
    rows = read_csv(sheet) if sheet.exists() else []
    by_id = {r["record_id"]: r for r in rows}
    idx = index_pool(pool)
    filled, seen = 0, 0
    for row in read_export(csv_path):
        ab = " ".join((row.get("Abstract Note") or "").split())
        if not ab:
            continue
        rid, _how = match_row(row, idx)
        if not rid:
            continue
        seen += 1
        r = by_id.get(rid)
        if r is None:
            if pool.get(rid, {}).get("abstract"):
                continue                        # already has one from the search
            r = {"record_id": rid, "tier": "|".join(pool[rid].get("retrieved_by", [])),
                 "title": pool[rid].get("title"), "link": "", "why_missing": "", "abstract": ""}
            rows.append(r)
            by_id[rid] = r
        if not (r.get("abstract") or "").strip():
            r["abstract"] = ab
            filled += 1
    write_csv(sheet, rows, ["record_id", "tier", "title", "link", "why_missing", "abstract"])
    print(f"{seen} Zotero rows with an abstract matched the pool; {filled} abstracts written to "
          f"{sheet.relative_to(ROOT)}. Next: python3 -m scripts.screening.build_pool "
          "--variants T1.primary,T2.primary,T3.primary")
    return 0


def main() -> int:
    ap = argparse.ArgumentParser(description=__doc__,
                                 formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--csv", help="Zotero CSV export")
    ap.add_argument("--scan", action="store_true", help="only pick up PDFs already in pdf/")
    ap.add_argument("--pool", help="pool file (default: pool.jsonl, else T1_pool.jsonl)")
    ap.add_argument("--set", default=str(FULLTEXT_T1 / "fulltext_set.csv"),
                    help="CSV with a record_id column: the records that need full text")
    ap.add_argument("--link", action="store_true", help="symlink into Zotero storage instead of copying")
    ap.add_argument("--force", action="store_true", help="re-copy and re-extract")
    ap.add_argument("--abstracts", action="store_true",
                    help="with --csv: copy abstracts into manual_abstracts.csv and stop")
    a = ap.parse_args()
    if not a.csv and not a.scan:
        ap.error("give --csv <zotero export> or --scan")
    if a.abstracts:
        # records set aside for want of an abstract are exactly the ones this fills
        pool = load_pool(a.pool)
        na = ABSTRACTS / "pool_no_abstract.jsonl"
        if na.exists() and not a.pool:
            import json
            for line in na.open():
                e = json.loads(line)
                pool.setdefault(e["record_id"], e)
        return import_abstracts(a.csv, pool)
    PDF.mkdir(parents=True, exist_ok=True)
    TXT.mkdir(parents=True, exist_ok=True)
    pool = load_pool(a.pool)
    idx = index_pool(pool)
    status = {r["rid"]: r for r in read_csv(PDFS / "status.csv")} if (PDFS / "status.csv").exists() else {}
    for r in status.values():                      # CSV text "0" must not read as found
        r["pdf_found"] = int(str(r.get("pdf_found") or "0").strip() or 0)
    now = datetime.now(timezone.utc).isoformat(timespec="seconds")

    unmatched, no_file = [], 0
    if a.csv:
        for row in read_export(a.csv):
            rid, how = match_row(row, idx)
            if not rid or rid not in pool:
                unmatched.append(row.get("Title", "")[:80])
                continue
            pdfs = attachments(row)
            if not pdfs:
                no_file += 1
                status.setdefault(rid, {"rid": rid})
                status[rid].update(pdf_found=0, zotero_key=row.get("Key", ""), match=how,
                                   note="no PDF attached in Zotero", at=now)
                continue
            dst = None
            for src in pdfs:                      # the first attachment that is not a rejected file
                dst, _ = place(src, rid, a.link, a.force)
                if dst:
                    break
            if not dst:
                status.setdefault(rid, {"rid": rid})
                status[rid].update(pdf_found=0, zotero_key=row.get("Key", ""), match=how,
                                   note="attached PDF rejected (wrong document)", at=now)
                continue
            pages, chars, note = extract(rid, a.force)
            status[rid] = {"rid": rid, "pdf_found": 1, "pdf_path": str(dst.relative_to(ROOT)),
                           "pages": pages, "chars": chars,
                           "chars_per_page": round(chars / pages) if pages else 0,
                           "text_ok": int(pages > 0 and chars / pages >= 200),
                           "zotero_key": row.get("Key", ""), "match": how, "note": note, "at": now}
    for pdf in sorted(PDF.glob("*.pdf")):          # anything placed by hand, or by --link earlier
        rid = pdf.stem
        if rid in pool and (rid not in status or not status[rid].get("pdf_found")
                            or not (TXT / f"{rid}.txt").exists()):
            pages, chars, note = extract(rid, a.force)
            status[rid] = {"rid": rid, "pdf_found": 1, "pdf_path": str(pdf.relative_to(ROOT)),
                           "pages": pages, "chars": chars,
                           "chars_per_page": round(chars / pages) if pages else 0,
                           "text_ok": int(pages > 0 and chars / pages >= 200),
                           "zotero_key": "", "match": "hand", "note": note, "at": now}
    # the PDFs of papers excluded at full text were moved to the external drive to free the disk (3 Dec 2026): they were
    # retrieved and read, their text is here, and they are not missing
    MOVED = "PDF moved to the external drive (excluded at full text: fulltext/T1/pdfs_moved_out_*.csv)"
    moved = {r["record_id"] for f in sorted((ROOT / "screening" / "fulltext" / "T1").glob("pdfs_moved_out_*.csv")) for r in read_csv(f)}
    for rid, st in status.items():                 # a PDF removed since (e.g. rejected) is missing again
        if rid in moved and not (PDF / f"{rid}.pdf").exists():
            if st.get("note") != MOVED:
                st.update(pdf_found=1, note=MOVED, at=now)
        elif st.get("pdf_found") and str(st.get("pdf_found")) == "1" and not (PDF / f"{rid}.pdf").exists():
            st.update(pdf_found=0, note="PDF removed (see rejected_pdfs.csv)", at=now)
    write_csv(PDFS / "status.csv", sorted(status.values(), key=lambda r: r["rid"]), STATUS_COLS)

    wanted = [r["record_id"] for r in read_csv(a.set)] if Path(a.set).exists() else list(pool)
    missing = [{"rid": rid, "title": pool[rid].get("title"), "doi": pool[rid].get("doi"),
                "url": pool[rid].get("url"), "tiers": "|".join(pool[rid].get("retrieved_by", []))}
               for rid in wanted if rid in pool and str(status.get(rid, {}).get("pdf_found") or "0") != "1"]   # "0" read back from the file is a string, and true
    write_csv(PDFS / "missing_pdf.csv", missing, ["rid", "title", "doi", "url", "tiers"])
    found = sum(1 for rid in wanted if status.get(rid, {}).get("pdf_found"))
    bad = sum(1 for rid in wanted if status.get(rid, {}).get("pdf_found")
              and not int(status[rid].get("text_ok") or 0))
    print(f"requested set: {len(wanted):,} records; PDF present {found:,} "
          f"(text too thin — likely scanned — {bad:,}); missing {len(missing):,} -> missing_pdf.csv")
    if a.csv:
        print(f"Zotero rows: unmatched {len(unmatched):,}, matched without a PDF {no_file:,}")
        for t in unmatched[:5]:
            print(f"   unmatched: {t}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
