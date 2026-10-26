#!/usr/bin/env python3
"""Collect the coders' exports and build the two sheets adjudicate.py compares.

    python3 -m scripts.screening.collect_labels [--exports screening/abstract/labelling/exports]

Reads every JSON or CSV export the labelling pages produced (any file name; the
labeler comes from the content), keeps the newest change per (labeler, record),
and writes:

  screening/abstract/labels_long_raw.csv  one row per label, exactly as exported
  screening/abstract/labels_long.csv      the same after the stop-at-first-false rule:
                                        within a tier that holds a false, every other
                                        criterion is blanked (NA). The coders were told
                                        to stop at the first unmet criterion; this copy
                                        makes the labelling consistent with that rule.
  screening/abstract/labels_A.csv         coder_a's labels per record (labels_assignment.csv),
  screening/abstract/labels_B.csv         coder_b's; from the rule-applied copy

A record counts as labelled when every tier that retrieved it is labelled: all
criteria filled, or at least one false. (The labelling page stamps `labelled_at`
only when every criterion is filled, so stopped records carry no stamp; the stamp
is taken from `last_changed` here.) Records a coder has not exported yet stay
blank in the sheet, so adjudicate.py counts them as not yet labelled. Then:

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

from .common import (ALL_CRITERIA, LABEL_COLS, SCREEN, apply_stop_rule, read_csv,  # noqa: E402
                     record_labelled, reference_agg, row_tiers, tri, write_csv)

EXPORTS = SCREEN / "labelling" / "exports"
LONG_COLS = ["record_id", "labeler", "labelled_at", "last_changed", "tiers", "complete"] + LABEL_COLS \
    + ["flag", "notes"]
SHEET_COLS = ["record_id", "title", "abstract", "link", "tiers"] + LABEL_COLS + ["notes", "flag", "labeler",
                                                                             "labelled_at"]


def rows_from(path):
    path = Path(path)
    if path.suffix.lower() == ".json":
        d = json.loads(path.read_text(encoding="utf-8"))
        coder = d.get("coder") or ""
        return [dict(r, labeler=r.get("labeler") or coder) for r in d.get("records", [])]
    return read_csv(path)


def collect(exports):
    """{(labeler, record_id): newest export row} over every export file."""
    files = sorted(p for p in Path(exports).glob("*") if p.suffix.lower() in (".json", ".csv"))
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
    return files, latest


def long_row(r, tiers, stop_rule):
    agg = reference_agg(r)
    if stop_rule:
        agg = apply_stop_rule(agg, tiers)
    complete = record_labelled(agg, tiers)
    row = {c: (r.get(c) if r.get(c) is not None else "") for c in LONG_COLS}
    row.update({c: agg.get(c, "") for c in ALL_CRITERIA})
    row["tiers"] = "|".join(tiers)
    row["complete"] = int(complete)
    if complete and not row["labelled_at"]:
        row["labelled_at"] = r.get("last_changed") or ""
    return row


def main() -> int:
    ap = argparse.ArgumentParser(description=__doc__,
                                 formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--exports", default=str(EXPORTS))
    a = ap.parse_args()
    files, latest = collect(a.exports)
    if not files:
        print(f"no exports under {a.exports}", file=sys.stderr)
        return 1
    sample = {r["record_id"]: r for r in read_csv(SCREEN / "labels_sample.csv")}
    tiers_of = lambda r: row_tiers({"tiers": sample.get(r["record_id"], {}).get("tiers") or r.get("tiers")})
    raw = sorted((long_row(r, tiers_of(r), False) for r in latest.values()),
                 key=lambda r: (r["record_id"], r["labeler"]))
    rule = sorted((long_row(r, tiers_of(r), True) for r in latest.values()),
                  key=lambda r: (r["record_id"], r["labeler"]))
    write_csv(SCREEN / "labels_long_raw.csv", raw, LONG_COLS)
    write_csv(SCREEN / "labels_long.csv", rule, LONG_COLS)
    blanked = Counter()
    for x, y in zip(raw, rule):
        blanked[x["labeler"]] += sum(1 for c in ALL_CRITERIA if x[c] and not y[c])

    assignment = read_csv(SCREEN / "labels_assignment.csv")
    by = {(r["labeler"], r["record_id"]): r for r in rule}
    sheets = {"A": [], "B": []}
    missing, done = Counter(), Counter()
    for asg in assignment:
        rid = asg["record_id"]
        s = sample.get(rid, {})
        for side, coder in (("A", asg["coder_a"]), ("B", asg["coder_b"])):
            r = by.get((coder, rid), {})
            if not r or not int(r.get("complete") or 0):
                missing[coder] += 1
            else:
                done[coder] += 1
            row = {"record_id": rid, "title": s.get("title", ""), "abstract": "", "link": s.get("link", ""),
                   "tiers": s.get("tiers", ""), "labeler": coder, "labelled_at": r.get("labelled_at", ""),
                   "notes": r.get("notes", ""), "flag": r.get("flag", "")}
            row.update({c: r.get(c, "") for c in LABEL_COLS})
            sheets[side].append(row)
    for side in ("A", "B"):
        write_csv(SCREEN / f"labels_{side}.csv", sheets[side], SHEET_COLS)
    print(f"{len(files)} export files; labels kept per coder: {dict(Counter(r['labeler'] for r in rule))}"
          f" -> labels_long_raw.csv, labels_long.csv")
    print(f"stop rule: cells blanked per coder (non-false answers in a tier with a false): {dict(blanked)}")
    print(f"sheets written for {len(assignment)} records; complete per coder: {dict(done)}; "
          f"still missing: {dict(missing) or 'none'}")
    print("next: python3 -m scripts.screening.adjudicate")
    return 0


if __name__ == "__main__":
    sys.exit(main())
