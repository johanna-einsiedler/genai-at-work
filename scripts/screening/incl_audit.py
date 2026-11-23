#!/usr/bin/env python3
"""The inclusion audit: the included papers that the pass-2 judge (t1v3) asked a person to review (`human_review`) and
that no person has read against criteria 1, 2 and 4 (neither in the calibration gold nor in the exclusion audit), read
blind by one reader on the same page as the exclusion audit (the user, 22 Nov 2026).

    python3 -m scripts.screening.incl_audit --draw                  # -> other_criteria/incl_audit/labels_sample.csv (never shared)
    python3 -m scripts.screening.incl_audit --page --hosted DIR     # body-only index.html for the hosted page; DIR/pdfs is the set to upload
    python3 -m scripts.screening.incl_audit --score EXPORT.json     # the reader's export -> labels_reference.csv

The page shows criteria 1, 2 and 4 as t1v3 words them, the title, year and venue, the abstract and the PDF, nothing of
the judge, and says only that these are included papers no person has read against the criteria. A paper leaves the
review when the reader finds a criterion false; an unclear criterion sends it to a second reading.
"""
import argparse
import csv
import json
import random
import shutil
import sys
from collections import Counter
from pathlib import Path

if __package__ in (None, ""):
    sys.path.insert(0, str(Path(__file__).resolve().parents[2]))
    __package__ = "scripts.screening"

from ..paths import PDF_DIR  # noqa: E402
from ..search.paper_tables import POOL, flow_counts  # noqa: E402
from .excl_audit import (BUCKET, CRITS, CSS, E, GOLD, HOSTED_CSS, JS, MOBILE, PDF_URL, SCORES, T1, abstracts, criteria_text,  # noqa: E402
                         decision)
from .excl_audit import REFERENCE as AUDIT_REFERENCE  # noqa: E402

OUT = T1 / "other_criteria" / "incl_audit"
KEY = OUT / "labels_sample.csv"                 # the draw with the judge's scores (never shared)
REFERENCE = OUT / "labels_reference.csv"        # one row per paper: the reader's cells and decision
SEED = 22


def draw(a):
    inc = set(flow_counts()["included_ids"])
    read = {r["record_id"] for f in (GOLD, AUDIT_REFERENCE) for r in csv.DictReader(f.open())}
    sc = {r["record_id"]: r for r in csv.DictReader(SCORES.open()) if r["record_id"] in inc}
    title = {}
    for line in (POOL / "T1_pool.jsonl").open():
        d = json.loads(line)
        title[d["record_id"]] = (d.get("title") or "", d.get("doi") or "")
    rows = [r for rid, r in sc.items() if str(r.get("human_review")).lower() in ("1", "true") and rid not in read]
    OUT.mkdir(parents=True, exist_ok=True)
    with KEY.open("w", newline="") as fh:
        w = csv.writer(fh)
        w.writerow(["record_id", "c1_judge", "c2_judge", "c4_judge", "title", "doi"])
        for r in sorted(rows, key=lambda r: r["record_id"]):
            t, doi = title.get(r["record_id"], ("", ""))
            w.writerow([r["record_id"]] + [r[f"{c}_judge"] for c in CRITS] + [t[:160], doi])
    print(f"{len(inc)} included; {sum(1 for r in sc.values() if str(r.get('human_review')).lower() in ('1', 'true'))} carry the judge's human-review flag; "
          f"{len(rows)} of them read by no person on criteria 1, 2 and 4 -> {KEY}")
    return 0


def page(a):
    if not KEY.exists():
        print("no key yet: run --draw first"); return 1
    rows = list(csv.DictReader(KEY.open()))
    random.Random(SEED).shuffle(rows)
    missing = [r["record_id"] for r in rows if not (PDF_DIR / f"{r['record_id']}.pdf").exists()]
    if missing:
        print(f"no PDF for {', '.join(missing)}"); return 1
    abs_ = abstracts({r["record_id"] for r in rows})
    out = [f"<title>Inclusion Audit</title><style>{CSS}{MOBILE}{HOSTED_CSS}</style>",
           "<h1>Inclusion audit: criteria 1, 2 and 4 under t1v3</h1>",
           f"<p class='muted'>{len(rows)} papers in the review that no person has yet read against these criteria. For each, decide "
           "criteria 1, 2 and 4 as t1v3 words them, from the PDF. A paper leaves the review when a criterion is false; once you find one "
           "false you may leave the others blank. Mark a criterion unclear when the paper does not let you decide; such papers get a second reading.</p>",
           f"<div class='rule'>{criteria_text(with_c4=True)}</div>",
           "<div class='top'><label>Coder <input id='coder' placeholder='name' style='font:inherit;padding:3px 6px;border:1px solid #bbb;border-radius:4px'></label>"
           "<span id='need' class='muted'>type your name so your labels are kept under it</span><span id='prog' class='muted'></span>"
           "<button onclick='copyJson()'>Copy JSON</button><span id='copied' class='muted'></span>"
           "<span id='sync' class='muted hint'></span></div><textarea id='out' hidden></textarea>"]
    for i, r in enumerate(rows, 1):
        rid = r["record_id"]
        ab, year, venue = abs_.get(rid, ("", "", ""))
        out.append(f"<div class='paper' data-rid='{E(rid)}'><h2>{i}. {E(r['title'])}</h2>"
                   f"<div class='muted'>{E(' · '.join(x for x in (year, venue) if x))}{' · ' if year or venue else ''}{E(rid)} · "
                   f"<a href='{E(PDF_URL.format(rid=rid))}' target='_blank' rel='noopener'>open the PDF</a></div>"
                   + (f"<p class='abs'>{E(ab)}</p>" if ab else "<p class='abs muted'>No abstract on record.</p>") +
                   "<form onsubmit='return false'>"
                   "<label>1. AI as the treatment<select name='c1'><option value=''></option><option>true</option><option>false</option><option>unclear</option></select></label>"
                   "<label>2. A work outcome<select name='c2'><option value=''></option><option>true</option><option>false</option><option>unclear</option></select></label>"
                   "<label>4. An experimental or quasi-experimental design<select name='c4'><option value=''></option><option>true</option><option>false</option><option>unclear</option></select></label>"
                   "<label class='wide'>note<input name='note' placeholder='why, when it is not obvious'></label></form></div>")
    js = "\n".join(l for l in JS.splitlines() if not l.startswith(("function dl(", "function exportJson(")))   # no file offers on the hosted page
    out.append("<script>" + js.replace("excl_audit:", "incl_audit:") + "</script>")
    dest = Path(a.hosted); (dest / "pdfs").mkdir(parents=True, exist_ok=True)
    (dest / "index.html").write_text("\n".join(out), encoding="utf-8")
    for r in rows:
        shutil.copy2(PDF_DIR / f"{r['record_id']}.pdf", dest / "pdfs" / f"{r['record_id']}.pdf")
    print(f"{len(rows)} papers -> {dest / 'index.html'}; {len(rows)} PDFs in {dest / 'pdfs'} "
          f"({sum(p.stat().st_size for p in (dest / 'pdfs').iterdir()) / 1e6:.0f} MB) to upload to gs://{BUCKET}/audit/")
    return 0


def score(a):
    key = {r["record_id"]: r for r in csv.DictReader(KEY.open())}
    d = json.load(open(a.score)); lab = d["labels"]
    rows = []
    for rid, k in key.items():
        l = lab.get(rid, {})
        dec = decision(l) if any(l.get(c) for c in ("c1", "c2", "c4")) else "unlabelled"
        rows.append({"record_id": rid, "title": k["title"], "c1": l.get("c1", ""), "c2": l.get("c2", ""), "c4": l.get("c4", ""),
                     "reader_note": l.get("note", ""), "reader_decision": {"exclude": "exclude", "pass": "keep", "unsure": "second reading"}.get(dec, dec)})
    with REFERENCE.open("w", newline="") as fh:
        w = csv.DictWriter(fh, fieldnames=list(rows[0])); w.writeheader(); w.writerows(rows)
    c = Counter(r["reader_decision"] for r in rows)
    print(f"coder {d.get('coder') or '?'}: {dict(c)} -> {REFERENCE}")
    for r in rows:
        if r["reader_decision"] in ("exclude", "second reading"):
            print(f"  {r['record_id']} {r['reader_decision']:14s} {r['c1']}/{r['c2']}/{r['c4']} {r['reader_note']} | {r['title'][:60]}")
    return 0


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--draw", action="store_true")
    ap.add_argument("--page", action="store_true")
    ap.add_argument("--hosted", metavar="DIR", help="with --page: where index.html and pdfs/ go")
    ap.add_argument("--score", metavar="EXPORT.json")
    a = ap.parse_args()
    if a.draw:
        return draw(a)
    if a.page:
        if not a.hosted:
            ap.error("--page needs --hosted DIR")
        return page(a)
    if a.score:
        return score(a)
    ap.print_help()
    return 0


if __name__ == "__main__":
    sys.exit(main())
