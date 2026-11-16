#!/usr/bin/env python3
"""The reference labels of one labelling batch from the coders' exports and the adjudication.

    python3 -m scripts.screening.batch_reference [--exports archive/screening/abstract/T3/batch2/labelling/batch2]
                                                 [--review archive/screening/abstract/T3/batch2/t3_label_review_batch2.csv]

Per record of the batch (labels_sample.csv, the batch and stratum given), the two coders' cells
are resolved into one row in the shape of labels_reference.csv:

1. a record on the review page with a decision — `decision` in the review file: `accept` takes
   `suggested_cells`, `coderN` that coder's cells, `other` the `decision_cells` written from the
   adjudicator's note;
2. otherwise the two coders' cells merged criterion by criterion: equal values stand, a blank
   (the coder stopped at an earlier false) takes the other's value, unclear against false gives
   unclear (the adjudicator's rule: a paper one coder could not decide on goes to full text),
   true against unclear gives true, true against false is a conflict and is reported;
3. a record on the page without a decision takes the suggestion, unless the merge of rule 2
   leaves no false at all — then the unclear-over-false rule wins and the record goes to full
   text.

In the output a tier with a false keeps its false cells and blanks the rest (as the collected
sheets do); a tier without one keeps every cell. Writes labels_reference_<batch>.csv next to the
review file, a resolution file (how each record was decided) and the review file with the
decisions filled in.
"""

import argparse
import csv
import glob
import json
import sys
from pathlib import Path

if __package__ in (None, ""):
    sys.path.insert(0, str(Path(__file__).resolve().parents[2]))
    __package__ = "scripts.screening"

from ..paths import ABSTRACT_T3, ARCHIVE  # noqa: E402
from .common import ALL_CRITERIA, CRITERIA, SCREEN, read_csv, tri  # noqa: E402

SYM = {"true": "t", "false": "f", "unclear": "u"}
WORD = {"t": "true", "f": "false", "u": "unclear"}


def newest_exports(folder):
    out = {}
    for f in sorted(glob.glob(str(Path(folder) / "labels_*.json"))):
        d = json.loads(Path(f).read_text(encoding="utf-8"))
        out[d.get("coder") or Path(f).stem.split("_")[1]] = {r["record_id"]: r for r in d["records"]}
    return out


def cells_of(rec, crits):
    return "".join(SYM.get(tri(rec.get(c)) or "", "-") for c in crits)


def merge(a, b):
    """Two coders' cells merged criterion by criterion; (cells, conflicts)."""
    out, conflicts = [], []
    for i, (x, y) in enumerate(zip(a, b)):
        if x == y or y == "-":
            out.append(x)
        elif x == "-":
            out.append(y)
        elif {x, y} == {"u", "f"}:
            out.append("u")
        elif {x, y} == {"t", "u"}:
            out.append("t")
        else:
            out.append("?")
            conflicts.append(i)
    return "".join(out), conflicts


def verdict(cells):
    if "f" in cells:
        return "exclude"
    return "include" if cells and all(ch in "tu" for ch in cells) else "incomplete"


def main() -> int:
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--exports", default=str(ARCHIVE / "screening" / "abstract" / "T3" / "batch2" / "labelling" / "batch2"))
    ap.add_argument("--review", default=str(ARCHIVE / "screening" / "abstract" / "T3" / "batch2" / "t3_label_review_batch2.csv"))
    ap.add_argument("--decisions", default=None, help="the page's CSV export (default: label_review_<tier>_<review stem>_decisions.csv beside the review file)")
    ap.add_argument("--tier", default="T3")
    ap.add_argument("--batch", default="2")
    a = ap.parse_args()
    crits = CRITERIA[a.tier]
    review = Path(a.review)
    dec_path = Path(a.decisions) if a.decisions else review.parent / f"label_review_{a.tier.lower()}_{review.stem}_decisions.csv"
    decisions = {r["record_id"]: r for r in read_csv(dec_path)} if dec_path.exists() else {}
    rows = read_csv(review)
    sugg = {r["record_id"]: r for r in rows}
    coders = newest_exports(a.exports)
    sample = {r["record_id"]: r for r in read_csv(SCREEN / "labels_sample.csv") if (r.get("batch") or "1") == a.batch and r["stratum"] == a.tier}
    ref, res, conflicts, flipped, incomplete = [], [], [], [], []
    for rid, s in sample.items():
        have = {c: cells_of(recs[rid], crits) for c, recs in coders.items() if rid in recs}
        if not have:
            incomplete.append(rid)
            continue
        (ca, A), (cb, B) = (list(have.items()) + [("", "----")])[:2]
        merged, conf = merge(A, B)
        r = sugg.get(rid)
        d = decisions.get(rid, {})
        choice = (d.get("decision") or "").strip()
        if r and not choice and (d.get("note") or r.get("decision_note") or "").strip():
            choice = "other"
        if r and choice == "accept":
            cells, how = r["suggested_cells"], "adjudicated: the suggestion"
        elif r and choice in have:
            cells, how = have[choice], f"adjudicated: {choice}'s labels"
        elif r and choice == "other":
            cells, how = (r.get("decision_cells") or "").strip(), "adjudicated: the note"
            if len(cells) != 4:
                incomplete.append(rid)
                continue
        elif r:
            if verdict(r["suggested_cells"]) == "exclude" and "f" not in merged and "?" not in merged:
                cells, how = merged, "unclear over false (rule 1) instead of the suggested exclusion"
                flipped.append(rid)
            else:
                cells, how = r["suggested_cells"], "the suggestion (no decision recorded)"
        else:
            cells, how = merged, "the coders' cells merged"
            if conf:
                conflicts.append((rid, A, B, conf))
        if "?" in cells:
            incomplete.append(rid)
            continue
        v = verdict(cells)
        shown = "".join(ch if ch == "f" else "-" for ch in cells) if v == "exclude" else cells
        note = (d.get("note") or "").strip() or (r.get("decision_note") or "").strip() if r else ""
        row = {"record_id": rid, "stratum": s["stratum"], "weight": s.get("weight", ""), "split": s.get("split", ""), "tiers": s.get("tiers", a.tier),
               "title": s.get("title", ""), "link": s.get("link", ""), **{c: "" for c in ALL_CRITERIA},
               **{c: WORD.get(ch, "") for c, ch in zip(crits, shown)}, "t1_n": "", "notes": how + (f"; {note}" if note else "")}
        ref.append(row)
        res.append({"record_id": rid, "split": s.get("split", ""), "title": s.get("title", "")[:90], "coder_a": ca, "cells_a": A, "coder_b": cb, "cells_b": B,
                    "merged": merged, "how": how, "final_cells": cells, "verdict": v,
                    "first_false": next((c for c, ch in zip(crits, cells) if ch == "f"), ""), "note": note})
        if r:
            r["decision"], r["decision_cells"], r["decision_note"] = choice or "accept (silence)", cells, note
    out_ref = SCREEN / f"labels_reference_batch{a.batch}.csv"        # beside labels_reference.csv: common.load_reference reads both
    out_res = review.parent / f"{review.stem}_resolution.csv"
    with out_ref.open("w", newline="", encoding="utf-8") as f:
        w = csv.DictWriter(f, fieldnames=list(ref[0].keys())); w.writeheader(); w.writerows(sorted(ref, key=lambda r: r["record_id"]))
    with out_res.open("w", newline="", encoding="utf-8") as f:
        w = csv.DictWriter(f, fieldnames=list(res[0].keys())); w.writeheader(); w.writerows(sorted(res, key=lambda r: r["record_id"]))
    fields = list(rows[0].keys()) + [k for k in ("decision", "decision_cells", "decision_note") if k not in rows[0]]
    with review.open("w", newline="", encoding="utf-8") as f:
        w = csv.DictWriter(f, fieldnames=fields); w.writeheader(); w.writerows(rows)
    vs = {v: sum(1 for r in res if r["verdict"] == v) for v in ("include", "exclude")}
    print(f"{len(res)} records -> {out_ref} ({vs['include']} to full text, {vs['exclude']} excluded); resolution in {out_res}; decisions written into {review}")
    print("how:", {h: sum(1 for r in res if r["how"] == h) for h in sorted(set(r["how"] for r in res))})
    for rid in flipped:
        print(f"  rule 1 over the suggestion: {rid} -> {sugg[rid]['suggested_cells']} became {next(r['final_cells'] for r in res if r['record_id'] == rid)}")
    for rid, A, B, conf in conflicts:
        print(f"  ! true against false on {[crits[i] for i in conf]}: {rid} {A} vs {B}")
    for rid in incomplete:
        print(f"  ! not resolved: {rid}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
