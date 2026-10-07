#!/usr/bin/env python3
"""Collect the coders' exports and build the two sheets adjudicate.py compares.

    python3 -m scripts.screening.collect_labels [--exports search/screening/labelling/exports]

Reads every JSON or CSV export the labelling pages produced (any file name; the
labeler comes from the content), keeps the newest change per (labeler, record),
and writes:

  search/screening/labels_long.csv     one row per label: labeler, timestamps, labels
  search/screening/labels_A.csv        coder_a's labels per record (labels_assignment.csv)
  search/screening/labels_B.csv        coder_b's labels per record

Records a coder has not exported yet are left blank in the sheet, so
adjudicate.py counts them as not yet labelled. Then:

    python3 -m scripts.screening.adjudicate
"""

import argparse
import json
import sys
from collections import Counter
from pathlib import Path

if __package__ in (None, ""):
    sys.path.insert(0, str(Path(__file__).resolve().parents[2]))
    __package__ = "scripts.screening"

from .common import ALL_CRITERIA, LABEL_COLS, SCREEN, read_csv, write_csv  # noqa: E402

EXPORTS = SCREEN / "labelling" / "exports"
LONG_COLS = ["record_id", "labeler", "labelled_at", "last_changed"] + LABEL_COLS + ["flag", "notes"]
SHEET_COLS = ["record_id", "title", "abstract", "link", "tiers"] + LABEL_COLS + ["notes", "flag", "labeler",
                                                                             "labelled_at"]


def rows_from(path):
    path = Path(path)
    if path.suffix.lower() == ".json":
        d = json.loads(path.read_text(encoding="utf-8"))
        coder = d.get("coder") or ""
        return [dict(r, labeler=r.get("labeler") or coder) for r in d.get("records", [])]
    return read_csv(path)


def main() -> int:
    ap = argparse.ArgumentParser(description=__doc__,
                                 formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--exports", default=str(EXPORTS))
    a = ap.parse_args()
    files = sorted(p for p in Path(a.exports).glob("*") if p.suffix.lower() in (".json", ".csv"))
    if not files:
        print(f"no exports under {a.exports}", file=sys.stderr)
        return 1
    latest = {}
    for f in files:
        for r in rows_from(f):
            if not r.get("record_id") or not r.get("labeler"):
                continue
            if not any((r.get(c) or "") for c in ALL_CRITERIA):
                continue                                  # untouched record in an export
            k = (r["labeler"], r["record_id"])
            if k not in latest or (r.get("last_changed") or "") > (latest[k].get("last_changed") or ""):
                latest[k] = r
    long_rows = [{c: (r.get(c) if r.get(c) is not None else "") for c in LONG_COLS} for r in latest.values()]
    long_rows.sort(key=lambda r: (r["record_id"], r["labeler"]))
    write_csv(SCREEN / "labels_long.csv", long_rows, LONG_COLS)

    assignment = read_csv(SCREEN / "labels_assignment.csv")
    sample = {r["record_id"]: r for r in read_csv(SCREEN / "labels_sample.csv")}
    by = {(r["labeler"], r["record_id"]): r for r in long_rows}
    sheets = {"A": [], "B": []}
    missing = Counter()
    for asg in assignment:
        rid = asg["record_id"]
        s = sample.get(rid, {})
        for side, coder in (("A", asg["coder_a"]), ("B", asg["coder_b"])):
            r = by.get((coder, rid), {})
            if not r:
                missing[coder] += 1
            row = {"record_id": rid, "title": s.get("title", ""), "abstract": "", "link": s.get("link", ""),
                   "tiers": s.get("tiers", ""), "labeler": coder, "labelled_at": r.get("labelled_at", ""),
                   "notes": r.get("notes", ""), "flag": r.get("flag", "")}
            row.update({c: r.get(c, "") for c in LABEL_COLS})
            sheets[side].append(row)
    for side in ("A", "B"):
        write_csv(SCREEN / f"labels_{side}.csv", sheets[side], SHEET_COLS)
    coders = Counter(r["labeler"] for r in long_rows)
    print(f"{len(files)} export files; labels kept: {dict(coders)} -> labels_long.csv")
    print(f"sheets written for {len(assignment)} records; still missing per coder: {dict(missing) or 'none'}")
    print("next: python3 -m scripts.screening.adjudicate")
    return 0


if __name__ == "__main__":
    sys.exit(main())
