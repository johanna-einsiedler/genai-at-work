#!/usr/bin/env python3
"""The second full-text pass against gold v2: agreement per criterion, the verdict on criteria 1, 2 and 4,
and the exclusion cut.

    python3 -m scripts.screening.pass2_eval                      # other_criteria/fulltext_scores.csv (pass 2, t1v3)
    python3 -m scripts.screening.pass2_eval --scores screening/fulltext/T1/fulltext_scores.csv --label t1v2

Per criterion: the judge's probability (mean over its runs) against the gold cell, decided at 0.5; cells the gold
leaves empty are not counted. Verdict: include when every criterion is true in the gold, exclude when one is
false; the judge's score is the minimum over criteria 1, 2 and 4 of its probability. The cut: for each
candidate threshold, how many gold excludes fall below it (caught) and how many gold includes (lost), on all
gold papers and on those the sample-size gate passes or routes (the papers this pass will actually see).
"""
import argparse
import csv
import sys
from collections import Counter
from pathlib import Path

if __package__ in (None, ""):
    sys.path.insert(0, str(Path(__file__).resolve().parents[2]))
    __package__ = "scripts.screening"

from ..paths import ROOT  # noqa: E402

T1 = ROOT / "screening" / "fulltext" / "T1"
GOLD = T1 / "other_criteria" / "calibration" / "labels_reference.csv"
SCORES = T1 / "other_criteria" / "fulltext_scores.csv"
GATE = T1 / "sample_size" / "n_first_routing.csv"
CRITS = ["t1_ai_treatment", "t1_work_outcome", "t1_design"]
SHORT = {"t1_ai_treatment": "1 AI treatment", "t1_work_outcome": "2 work outcome", "t1_design": "4 design"}


def load(scores, gold_file=GOLD):
    gold = {r["record_id"]: r for r in csv.DictReader(Path(gold_file).open())}
    sc = {r["record_id"]: r for r in csv.DictReader(Path(scores).open()) if r["status"] == "done"}
    v2 = GATE.with_name("n_first_routing_v2.csv")
    if v2.exists():                                       # the gate's second rule
        surv = {r["record_id"] for r in csv.DictReader(v2.open()) if r["verdict_v2"] != "exclude"}
    else:
        gate = {r["record_id"]: r for r in csv.DictReader(GATE.open())} if GATE.exists() else {}
        surv = {rid for rid, g in gate.items() if g["route"] == "1" or g["verdict"] == "true"}
    return gold, sc, surv


def minscore(s):
    return min(float(s[f"{c}_judge"]) for c in CRITS)


def table(rows, head):
    w = [max(len(str(x[i])) for x in [head] + rows) for i in range(len(head))]
    out = ["  ".join(str(x).ljust(w[i]) for i, x in enumerate(head))]
    out += ["  ".join(str(x).ljust(w[i]) for i, x in enumerate(r)) for r in rows]
    return "\n".join(out)


def main() -> int:
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--scores", default=str(SCORES)); ap.add_argument("--label", default="pass 2 (t1v3)")
    ap.add_argument("--gold", default=str(GOLD), help="the gold file (default calibration/labels_reference.csv, gold v2.2)")
    a = ap.parse_args()
    gold, sc, surv = load(a.scores, a.gold)
    both = [rid for rid in gold if rid in sc]
    print(f"{a.label}: {len(both)} of {len(gold)} gold papers scored; {sum(r in surv for r in both)} of them survive the gate")
    rows = []
    for c in CRITS:
        cm = Counter()
        for rid in both:
            g = gold[rid][c]
            if g not in ("true", "false"):
                continue
            j = float(sc[rid][f"{c}_judge"]) >= 0.5
            cm[(g, "true" if j else "false")] += 1
        n = sum(cm.values()); agree = cm[("true", "true")] + cm[("false", "false")]
        tp, fn, fp, tn = cm[("true", "true")], cm[("true", "false")], cm[("false", "true")], cm[("false", "false")]
        rows.append([SHORT[c], n, f"{agree / n:.2f}" if n else "-", f"{tp}/{tp + fn}" if tp + fn else "-", f"{tn}/{tn + fp}" if tn + fp else "-",
                     fn, fp])
    print(table(rows, ["criterion", "cells", "agree", "true found", "false found", "gold true, judge false", "gold false, judge true"]))
    # verdict on criteria 1, 2, 4
    def verdict(rid):
        v = [gold[rid][c] for c in CRITS]
        return "exclude" if "false" in v else "include" if all(x == "true" for x in v) else "open"
    print()
    for name, ids in (("all gold", both), ("gate survivors", [r for r in both if r in surv])):
        inc = sorted(minscore(sc[r]) for r in ids if verdict(r) == "include")
        exc = sorted(minscore(sc[r]) for r in ids if verdict(r) == "exclude")
        print(f"{name}: includes {len(inc)}, excludes {len(exc)}, open {sum(verdict(r) == 'open' for r in ids)}")
        print(f"  include scores, lowest five: {inc[:5]}   exclude scores, highest five: {exc[-5:]}")
        cut_rows = [[t, f"{sum(e < t for e in exc)}/{len(exc)}", f"{sum(i < t for i in inc)}/{len(inc)}"] for t in (0.05, 0.1, 0.2, 0.3, 0.5)]
        print("  " + table(cut_rows, ["cut", "excludes caught", "includes lost"]).replace("\n", "\n  "))
        if inc:
            k = max(0, int(0.05 * (len(inc) + 1)) - 1)       # conformal, alpha 0.05: the floor(alpha (n+1))-th smallest include score
            print(f"  conformal cut at alpha 0.05 from {len(inc)} includes: {inc[k] if int(0.05 * (len(inc) + 1)) >= 1 else 'trivial (0)'}")
    # the misses, named
    print()
    for rid in both:
        v = verdict(rid); s = minscore(sc[rid])
        if (v == "include" and s < 0.5) or (v == "exclude" and s >= 0.5):
            wrong = [SHORT[c] for c in CRITS if gold[rid][c] in ("true", "false") and (float(sc[rid][f"{c}_judge"]) >= 0.5) != (gold[rid][c] == "true")]
            print(f"  {rid} gold {v:7s} score {s:.2f} {'gate survivor' if rid in surv else 'gate excluded':13s} wrong on {wrong} | {gold[rid]['title'][:60]}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
