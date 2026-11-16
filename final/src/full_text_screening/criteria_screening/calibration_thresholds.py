"""Where to draw the line for human review: the judge's paper score against the gold standard.

    python3 -m scripts.screening.calibration_thresholds [--alpha 0.05 --alpha 0.10]

The judge's score of a paper is the mean over its runs of the smallest of the four criterion
probabilities (fulltext_judge). On the gold papers with a settled verdict (calibration_gold.csv),
split-conformal thresholds: papers below t_lo are excluded without a human, where t_lo is the
alpha-quantile of the score among gold-included papers (so, under exchangeability, at most about
alpha of the included papers are lost); papers above t_hi are included without a human, t_hi the
(1 - alpha)-quantile among gold-excluded papers; the band between goes to the coders. Prints, per
alpha, the thresholds, the errors they make on the gold papers, the band, and how the whole pool
(fulltext_scores.jsonl) would split. The judge's own human_review flag (quotes not found, no
convergence) is shown beside it.
"""
import argparse
import csv
import json
import math
import sys
from collections import Counter
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(ROOT))
from scripts.screening.calibration_collect import CRITS, FULL   # noqa: E402


def quantile_low(xs, a):
    """The conformal lower cut: the floor(a (n+1))-th smallest value (0 when that is none)."""
    xs = sorted(xs)
    k = math.floor(a * (len(xs) + 1)) - 1
    return xs[k] if k >= 0 else 0.0


def quantile_high(xs, a):
    xs = sorted(xs)
    k = math.ceil((1 - a) * (len(xs) + 1)) - 1
    return xs[k] if k < len(xs) else 1.0


def main() -> int:
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--alpha", type=float, action="append")
    a = ap.parse_args()
    alphas = a.alpha or [0.02, 0.05, 0.10]
    gold = {r["record_id"]: r for r in csv.DictReader((FULL / "calibration_gold.csv").open(encoding="utf-8"))}
    scores = {}
    for line in (FULL / "fulltext_scores.jsonl").open():
        j = json.loads(line)
        if j.get("status") == "done":
            scores[j["record_id"]] = j
    rows = [(rid, g["verdict"], scores[rid]["score"], scores[rid]["human_review"], scores[rid]["human_review_why"])
            for rid, g in gold.items() if rid in scores and g["verdict"] in ("include", "exclude")]
    inc = [s for _, v, s, _, _ in rows if v == "include"]
    exc = [s for _, v, s, _, _ in rows if v == "exclude"]
    pool = [j["score"] for j in scores.values()]
    print(f"gold papers with a verdict and a score: {len(rows)} (include {len(inc)}, exclude {len(exc)}); pool scored: {len(pool)}")
    print(f"the judge's own flag on the gold papers: {sum(1 for r in rows if r[3])} flagged, reasons {dict(Counter(r[4] for r in rows if r[3]))}")
    agree = sum(1 for _, v, s, _, _ in rows if (s >= 0.5) == (v == "include"))
    print(f"verdict at score >= 0.5: {agree} of {len(rows)} agree with the gold; gold-included papers scored under 0.25: {sum(1 for s in inc if s < 0.25)}, gold-excluded over 0.5: {sum(1 for s in exc if s > 0.5)}")
    print()
    print("alpha  exclude below  lost includes  include above  let-in excludes  human band (gold)  pool: auto-exclude / human / auto-include")
    for al in alphas:
        t_lo, t_hi = quantile_low(inc, al), quantile_high(exc, al)
        lost = sum(1 for s in inc if s < t_lo)
        let_in = sum(1 for s in exc if s > t_hi)
        band = sum(1 for _, _, s, _, _ in rows if t_lo <= s <= t_hi)
        p_lo = sum(1 for s in pool if s < t_lo)
        p_hi = sum(1 for s in pool if s > t_hi)
        print(f"{al:5.2f}  {t_lo:13.3f}  {lost:3d} of {len(inc):3d}     {t_hi:13.3f}  {let_in:3d} of {len(exc):3d}       {band:4d} of {len(rows):3d}         "
              f"{p_lo:4d} / {len(pool) - p_lo - p_hi:4d} / {p_hi:4d}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
