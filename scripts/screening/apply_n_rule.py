#!/usr/bin/env python3
"""Final inclusion lists: reviewer verdicts where given, the model's otherwise; the n rule in code.

    python3 -m scripts.screening.apply_n_rule

Reads search/fulltext/fulltext_decisions.jsonl and search/fulltext/review_queue.csv
(the reviewer columns, where filled). A paper's final verdict for a tier is the
reviewer's when the reviewer filled one in, else the model's; a paper the model
left uncertain and nobody reviewed is listed, not included.

The sample-size rule is applied here, from the recorded n (reviewer_n over the
model's t1_n): T1_includes_n100.csv is the primary list, T1_includes_n50.csv and
T1_includes_all.csv the sensitivity lists, T1_n_unknown.csv the papers whose n
is not stated anywhere (a hand check). T2 and T3 have no n rule.

summary.json carries the counts for the PRISMA flow and the methods section.
"""

import argparse
import json
import sys
from collections import Counter
from pathlib import Path

if __package__ in (None, ""):
    sys.path.insert(0, str(Path(__file__).resolve().parents[2]))
    __package__ = "scripts.screening"

from .common import TIERS, read_csv, read_jsonl, write_csv  # noqa: E402
from .fulltext_screen import FULL  # noqa: E402

FINAL = FULL / "final"
YES = ("y", "yes", "1", "true", "include", "t")


def main() -> int:
    ap = argparse.ArgumentParser(description=__doc__,
                                 formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--decisions", default=str(FULL / "fulltext_decisions.jsonl"))
    ap.add_argument("--review", default=str(FULL / "review_queue.csv"))
    a = ap.parse_args()
    decisions = read_jsonl(a.decisions)
    review = {r["record_id"]: r for r in read_csv(a.review)} if Path(a.review).exists() else {}

    final, unresolved, agree = [], [], Counter()
    for d in decisions:
        rv = review.get(d["record_id"], {})
        reviewed = (rv.get("reviewer_include") or "").strip() != ""
        verdicts = dict(d["verdicts"])
        if reviewed:
            inc = rv["reviewer_include"].strip().lower() in YES
            tiers = [t for t in (rv.get("reviewer_tier") or "").replace(",", "|").split("|")
                     if t.strip()] or d["tiers"]
            model_inc = bool(d["included_tiers"]) and not d["excluded"]
            agree["same" if inc == model_inc else "different"] += 1
            verdicts = {t: ("include" if inc and t in tiers else "exclude") for t in d["tiers"]}
        n = d.get("t1_n", -1)
        if (rv.get("reviewer_n") or "").strip():
            n = int(float(rv["reviewer_n"].replace(",", "")))
        row = {"record_id": d["record_id"], "title": d.get("title"), "doi": d.get("doi"),
               "url": d.get("url"), "tiers": "|".join(d["tiers"]), "n": n,
               "reviewed": int(reviewed),
               "included_tiers": "|".join(t for t, v in verdicts.items() if v == "include"),
               "first_false": "|".join(f"{t}:{c}" for t, c in (d.get("reasons") or {}).items()),
               "participants": d.get("participants"), "t3_design": d.get("t3_design")}
        if not reviewed and d["uncertain_tiers"]:
            unresolved.append(row)
        final.append(row)

    FINAL.mkdir(parents=True, exist_ok=True)
    cols = ["record_id", "title", "doi", "url", "tiers", "n", "reviewed", "included_tiers",
            "participants", "t3_design"]
    t1 = [r for r in final if "T1" in r["included_tiers"].split("|")]
    write_csv(FINAL / "T1_includes_n100.csv", [r for r in t1 if r["n"] >= 100], cols)
    write_csv(FINAL / "T1_includes_n50.csv", [r for r in t1 if r["n"] >= 50], cols)
    write_csv(FINAL / "T1_includes_all.csv", t1, cols)
    write_csv(FINAL / "T1_n_unknown.csv", [r for r in t1 if r["n"] < 0], cols)
    for t in ("T2", "T3"):
        write_csv(FINAL / f"{t}_includes.csv",
                  [r for r in final if t in r["included_tiers"].split("|")], cols)
    write_csv(FINAL / "unresolved.csv", unresolved, cols)
    excluded_by = Counter(r["first_false"] for r in final if not r["included_tiers"] and r["first_false"])
    summary = {"papers_screened": len(final),
               "included": {t: sum(1 for r in final if t in r["included_tiers"].split("|"))
                            for t in TIERS},
               "T1_by_threshold": {"n>=100": sum(1 for r in t1 if r["n"] >= 100),
                                   "n>=50": sum(1 for r in t1 if r["n"] >= 50),
                                   "all": len(t1), "n_unknown": sum(1 for r in t1 if r["n"] < 0)},
               "excluded_by_first_false": dict(excluded_by.most_common()),
               "reviewed": sum(r["reviewed"] for r in final),
               "reviewer_model_agreement": dict(agree),
               "unresolved_uncertain": len(unresolved)}
    (FINAL / "summary.json").write_text(json.dumps(summary, indent=1))
    print(json.dumps(summary, indent=1))
    print(f"-> {FINAL}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
