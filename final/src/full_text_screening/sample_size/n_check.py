#!/usr/bin/env python3
"""A human check of the sample-size rule: a random sample of the papers dropped on size, plus every paper whose
recorded number counts something other than people.

    python3 -m scripts.screening.n_check --draw [--cutoff 200] [--seed 20261102]     # writes n_check.csv
    python3 -m scripts.screening.n_check --score                                     # once human_n is filled in

The draw: 40 papers from those the judge dropped on size (judge n under the cutoff, the unit pass says
people), 25 with n in [100, cutoff) and 15 under 100 (a misread bites near the cutoff), plus all papers the
unit pass (n_unit.csv) marked as not counting people. The CSV carries the judge's number, quote and page,
the unit pass's reading, the PDF path, and empty columns human_n, human_unit, human_study, note for the
coder. --score compares human_n with the judge's n: agreement, crossings of the cutoff in either direction,
and a one-sided 95% Clopper–Pearson bound on the share of dropped papers that cross upward.
"""
import argparse
import csv
import json
import random
import sys
from pathlib import Path

if __package__ in (None, ""):
    sys.path.insert(0, str(Path(__file__).resolve().parents[2]))
    __package__ = "scripts.screening"

from ..paths import PDF_DIR, ROOT  # noqa: E402

T1 = ROOT / "screening" / "fulltext" / "T1"                      # the judge's scores (fulltext_scores.jsonl) stay here
SS = ROOT / "screening" / "fulltext" / "T1" / "sample_size"             # everything of the sample-size gate
OUT = SS / "n_check.csv"
COLS = ["record_id", "title", "pdf", "judge_n", "judge_quote", "judge_page", "unit", "unit_is_people", "unit_people_n", "unit_note", "why_drawn", "human_n", "human_unit", "human_study", "note"]


def num(x):
    try:
        v = int(float(x)); return None if v < 0 else v
    except (TypeError, ValueError):
        return None


def draw(a):
    pool = {}
    for l in (ROOT / "data" / "abstracts" / "pool.jsonl").open():
        d = json.loads(l); pool[d["record_id"]] = d
    rows = [json.loads(l) for l in (T1 / "fulltext_scores.jsonl").open() if l.strip()]
    rows = {r["record_id"]: r for r in rows if r.get("status") == "done"}
    units = {r["record_id"]: r for r in csv.DictReader((SS / "n_unit.csv").open())} if (SS / "n_unit.csv").exists() else {}
    rng = random.Random(a.seed)
    dropped = [r for r in rows.values() if num(r.get("t1_n")) is not None and num(r["t1_n"]) < a.cutoff and units.get(r["record_id"], {}).get("is_people", "1") != "0"]
    near = sorted(r["record_id"] for r in dropped if num(r["t1_n"]) >= 100)
    low = sorted(r["record_id"] for r in dropped if num(r["t1_n"]) < 100)
    pick = rng.sample(near, min(25, len(near))) + rng.sample(low, min(15, len(low)))
    notp = sorted(k for k, u in units.items() if u.get("is_people") == "0" and k in rows)
    out = []
    for rid, why in [(k, f"random, dropped on size (n {rows[k]['t1_n']})") for k in pick] + [(k, "unit pass: the number does not count people") for k in notp if k not in pick]:
        r, u, p = rows[rid], units.get(rid, {}), pool.get(rid, {})
        out.append({"record_id": rid, "title": (p.get("title") or r.get("title") or "")[:140], "pdf": str(PDF_DIR / f"{rid}.pdf"), "judge_n": r.get("t1_n"), "judge_quote": (r.get("t1_n_quote") or "")[:300],
                    "judge_page": r.get("t1_n_page"), "unit": u.get("unit", ""), "unit_is_people": u.get("is_people", ""), "unit_people_n": u.get("people_n", ""), "unit_note": (u.get("note") or "")[:200],
                    "why_drawn": why, "human_n": "", "human_unit": "", "human_study": "", "note": ""})
    with OUT.open("w", newline="") as f:
        w = csv.DictWriter(f, fieldnames=COLS); w.writeheader(); w.writerows(out)
    print(f"{len(out)} papers: {len(pick)} random dropped ({len([k for k in pick if k in near])} in [100, {a.cutoff}), {len([k for k in pick if k in low])} under 100) + {len([x for x in out if x['why_drawn'].startswith('unit')])} not-people -> {OUT.relative_to(ROOT)}")
    print(f"frame: {len(dropped)} dropped on size ({len(near)} near the cutoff, {len(low)} under 100)")
    return 0


def cp_upper(k, n, conf=0.95):
    """One-sided Clopper–Pearson upper bound on a share with k events in n."""
    from scipy import stats
    return 1.0 if k >= n else stats.beta.ppf(conf, k + 1, n - k)


def score(a):
    rows = list(csv.DictReader(OUT.open()))
    done = [r for r in rows if num(r["human_n"]) is not None or (r["human_n"] or "").strip().lower() in ("unknown", "?")]
    rnd = [r for r in done if r["why_drawn"].startswith("random")]
    print(f"{len(done)} of {len(rows)} rows filled ({len(rnd)} of the random dropped)")
    agree = sum(1 for r in rnd if num(r["human_n"]) == num(r["judge_n"]))
    up = [r["record_id"] for r in rnd if num(r["human_n"]) is not None and num(r["human_n"]) >= a.cutoff]
    unk = [r["record_id"] for r in rnd if num(r["human_n"]) is None]
    print(f"random dropped: exact agreement {agree}/{len(rnd)}; crossing up to >= {a.cutoff}: {len(up)} {up}; human says unknown: {len(unk)}")
    if rnd:
        print(f"one-sided 95% upper bound on the share of dropped papers that belong above the cutoff: {cp_upper(len(up), len(rnd)):.3f}")
    notp = [r for r in done if r["why_drawn"].startswith("unit")]
    if notp:
        ok = sum(1 for r in notp if num(r["human_n"]) is not None and num(r["unit_people_n"]) is not None and num(r["human_n"]) == num(r["unit_people_n"]))
        print(f"not-people cases: {len(notp)} filled, the unit pass's people count confirmed in {ok}")
    return 0


def main() -> int:
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--draw", action="store_true"); ap.add_argument("--score", action="store_true")
    ap.add_argument("--cutoff", type=int, default=200); ap.add_argument("--seed", type=int, default=20261102)
    a = ap.parse_args()
    if a.draw:
        return draw(a)
    if a.score:
        return score(a)
    ap.print_help(); return 0


if __name__ == "__main__":
    sys.exit(main())
