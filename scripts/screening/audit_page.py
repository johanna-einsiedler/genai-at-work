#!/usr/bin/env python3
"""The exclusion audit for Work experiments: a labelling page, and reading its labels back.

    python3 -m scripts.screening.audit_page             # write the page
    python3 -m scripts.screening.audit_page --collect   # exports -> queues/audit_excludes.csv
    python3 -m scripts.screening.evaluate --elusion     # then: misses and recall of the abstract stage

The records are the audit draw that `evaluate --pool` wrote to queues/audit_excludes.csv: a
seeded random sample of the screener's Work experiments exclusions that have an abstract and
are not in the labelled sample. The page is the coders' usual labelling page (label_ui.py)
with the four Work experiments criteria only, and it says nothing about the screener: the
reader labels the abstracts as in the labelled sample (true / false / unclear, stop at the
first false).

Exports (JSON or CSV, from the page's buttons) go to search/screening/labelling/audit/exports/,
not to labelling/exports/, which collect_labels.py reads for the labelled sample. --collect
keeps the newest label per record and writes the criteria, t1_n, notes, flag and labeler into
the audit sheet; it can be rerun at any time, and must be rerun if `evaluate --pool` redraws
the sheet.
"""

import argparse
import csv
import json
import sys
from pathlib import Path

if __package__ in (None, ""):
    sys.path.insert(0, str(Path(__file__).resolve().parents[2]))
    __package__ = "scripts.screening"

from .common import CRITERIA, LABEL_COLS, SCREEN, decide, load_pool, read_csv, record_labelled, \
    reference_agg, tri, write_csv  # noqa: E402
from .label_ui import build  # noqa: E402

SHEET = SCREEN / "queues" / "audit_excludes.csv"
OUT = SCREEN / "labelling" / "audit"
CODER = "audit_T1"
SEED = 20261020
TIER = "T1"


def rel(path):
    try:
        return path.relative_to(SCREEN.parent.parent)
    except ValueError:
        return path


def write_page():
    ids = [r["record_id"] for r in read_csv(SHEET)]
    pool = load_pool()
    protocol = (SCREEN / "criteria.md").read_text(encoding="utf-8")
    html, n = build(CODER, [{"record_id": i, "coder_a": CODER, "coder_b": ""} for i in ids],
                    pool, protocol, SEED, only=[TIER])
    html = (html.replace("<title>Labelling — audit_T1</title>", "<title>Work experiments: audit sample</title>")
                .replace("<b>Labelling</b>", "<b>Work experiments: audit sample</b>"))
    OUT.mkdir(parents=True, exist_ok=True)
    (OUT / "exports").mkdir(exist_ok=True)
    page = OUT / f"{CODER}.html"
    page.write_text(html, encoding="utf-8")
    print(f"{n} records -> {rel(page)}")
    if n != len(ids):
        print(f"   {len(ids) - n} audit records not in the pool", file=sys.stderr)
    return 0


def read_exports(folder):
    """{record_id: row} with the newest last_changed per record over every export."""
    best = {}
    for f in sorted(Path(folder).glob("*")):
        if f.suffix.lower() == ".json":
            try:
                recs = json.loads(f.read_text()).get("records") or []
            except (json.JSONDecodeError, AttributeError):
                print(f"   {f.name}: not a page export; skipped", file=sys.stderr)
                continue
        elif f.suffix.lower() == ".csv":
            recs = list(csv.DictReader(f.open(newline="", encoding="utf-8")))
        else:
            continue
        for r in recs:
            rid, t = r.get("record_id"), r.get("last_changed") or ""
            if rid and t and (rid not in best or t > (best[rid].get("last_changed") or "")):
                best[rid] = r
    return best


def collect():
    rows = read_csv(SHEET)
    got = read_exports(OUT / "exports")
    crits = CRITERIA[TIER]
    cols = ["record_id", "title", "abstract", "link"] + LABEL_COLS + ["notes", "flag", "labeler", "labelled_at"]
    n_done, relevant = 0, []
    for r in rows:
        g = got.get(r["record_id"])
        if not g:
            continue
        for c in crits:
            r[c] = tri(g.get(c)) or ""
        t1_n = g.get("t1_n")
        r["t1_n"] = "" if t1_n in (None, "") else t1_n
        r["notes"] = (g.get("notes") or "").replace("\n", " ")
        r["flag"] = int(str(g.get("flag") or "0") in ("1", "true", "True"))
        r["labeler"] = g.get("labeler") or ""
        r["labelled_at"] = g.get("labelled_at") or ""
        agg = reference_agg(r)
        if record_labelled(agg, [TIER]):
            n_done += 1
            if not decide(agg, [TIER])["excluded"]:
                relevant.append(r)
    write_csv(SHEET, rows, cols)
    print(f"{len(got)} labels read from {rel(OUT / 'exports')}; "
          f"{n_done} of {len(rows)} audit records labelled -> {rel(SHEET)}")
    print(f"   kept by the reader (no criterion false): {len(relevant)}")
    for r in relevant:
        vals = " ".join(f"{c[3:]}={r[c] or '-'}" for c in crits)
        print(f"   {r['record_id']}  {vals}  {(r['title'] or '')[:70]}")
    return 0


def main() -> int:
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--collect", action="store_true", help="read the exports into the audit sheet")
    a = ap.parse_args()
    return collect() if a.collect else write_page()


if __name__ == "__main__":
    sys.exit(main())
