#!/usr/bin/env python3
"""Add a second batch of labelled records to one stratum without touching the first.

    python3 -m scripts.screening.topup_sample --stratum T3 --n 100 --batch 2

The first sample (sample_labels.py) is never redrawn once it holds labels. A top-up
draws N further records of the stratum by simple random sampling from the records not
yet sampled, with its own seed, so the stratum stays a simple random sample of its pool.
Records are split as the first batch was (half test; of the tuning half, the design's
dev share held out), appended to labels_sample.csv with a `batch` column, and the
weights of every stratum are recomputed (pool share over sample share). Strata not in
--strata (the exposure-measures stratum, T2, which is curated by hand) get weight 0.

Coders: rotating pairs within (stratum, split), as assign_coders.py does, appended to
labels_assignment.csv; then one labelling page per coder with only the new records,
under screening/abstract/labelling/batch<k>/ (the exports go to the usual exports folder).
"""

import argparse
import json
import random
import sys
from collections import Counter
from pathlib import Path

if __package__ in (None, ""):
    sys.path.insert(0, str(Path(__file__).resolve().parents[2]))
    __package__ = "scripts.screening"

from .assign_coders import assign  # noqa: E402
from ..paths import CRITERIA_FILE  # noqa: E402
from .common import SCREEN, load_pool, read_csv, write_csv  # noqa: E402

SAMPLE_COLS = ["record_id", "stratum", "weight", "split", "tiers", "sources", "title", "link", "batch"]
ORDER = ["T1", "T3"]                      # first match wins, as in the first draw (T2 dropped)


def stratum_of(e, strata):
    return next((s for s in strata if s in e.get("retrieved_by", [])), None)


def main() -> int:
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--stratum", required=True)
    ap.add_argument("--n", type=int, help="records to draw at random from the stratum (not with --ids)")
    ap.add_argument("--ids", help="a file of record ids: take exactly these records, no draw (an update batch labelled as a holdout); "
                                  "the stratum is then a label of your choice, with weight 0")
    ap.add_argument("--split", help="with --ids: the split every record gets, e.g. holdout (default: the design's shares)")
    ap.add_argument("--batch", type=int, required=True)
    ap.add_argument("--strata", default="T1,T3", help="strata the review reports (others get weight 0)")
    ap.add_argument("--seed", type=int, help="default: the design seed + batch")
    ap.add_argument("--design", default=str(SCREEN / "sample_design.json"))
    a = ap.parse_args()
    strata = [s.strip() for s in a.strata.split(",")]
    design = json.loads(Path(a.design).read_text()) if Path(a.design).exists() else None
    if design is None and (a.seed is None or not a.split):
        ap.error(f"no design file at {a.design}: give --seed and, with --ids, --split")
    seed = a.seed if a.seed is not None else design["seed"] + a.batch
    sample = read_csv(SCREEN / "labels_sample.csv")
    for r in sample:
        r.setdefault("batch", "1")
        r["batch"] = r.get("batch") or "1"
    if any(r["batch"] == str(a.batch) for r in sample):
        raise SystemExit(f"batch {a.batch} already exists in labels_sample.csv; it is never redrawn")
    pool = load_pool()
    taken = {r["record_id"] for r in sample}
    rng = random.Random(seed)
    if a.ids:
        wanted = [x for x in Path(a.ids).read_text(encoding="utf-8").split() if x]
        missing = [x for x in wanted if x not in pool]
        if missing:
            raise SystemExit(f"{len(missing)} ids are not in the pool: {', '.join(missing[:5])}")
        already = [x for x in wanted if x in taken]
        if already:
            raise SystemExit(f"{len(already)} ids are already in labels_sample.csv: {', '.join(already[:5])}")
        pick = [pool[x] for x in wanted]
        members = pick
    else:
        if a.n is None:
            ap.error("--n or --ids")
        members = sorted([e for e in pool.values() if stratum_of(e, strata) == a.stratum and e["record_id"] not in taken],
                         key=lambda e: e["record_id"])
        pick = rng.sample(members, a.n)
    rng.shuffle(pick)
    n_test = round(len(pick) * design["split"]["test_share"]) if design else 0
    n_dev = round((len(pick) - n_test) * design["split"]["dev_share_of_tuning"]) if design else 0
    new = []
    for i, e in enumerate(pick):
        split = a.split if a.split else "test" if i < n_test else "tune_dev" if i < n_test + n_dev else "tune_seen"
        new.append({"record_id": e["record_id"], "stratum": a.stratum, "weight": 0, "split": split,
                    "tiers": "|".join(e.get("retrieved_by", [])), "sources": "|".join(e.get("sources") or []),
                    "title": e.get("title"), "link": f"https://doi.org/{e['doi']}" if e.get("doi") else (e.get("url") or ""),
                    "batch": str(a.batch)})
    rows = sample + new
    # weights: pool share over sample share, over the reported strata only
    pool_n = Counter(stratum_of(e, strata) for e in pool.values())
    samp_n = Counter(r["stratum"] for r in rows if r["stratum"] in strata)
    P, N = sum(pool_n[s] for s in strata), sum(samp_n.values())
    for r in rows:
        s = r["stratum"]
        r["weight"] = round((pool_n[s] / P) / (samp_n[s] / N), 4) if s in strata and samp_n[s] else 0
    write_csv(SCREEN / "labels_sample.csv", rows, SAMPLE_COLS)

    coders = ["coder1", "coder2", "coder3"]
    asg_new = assign(new, coders, seed)
    asg = read_csv(SCREEN / "labels_assignment.csv") + asg_new
    write_csv(SCREEN / "labels_assignment.csv", asg, ["record_id", "coder_a", "coder_b"])

    from .label_ui import build
    out = SCREEN / "labelling" / f"batch{a.batch}"
    out.mkdir(parents=True, exist_ok=True)
    protocol = (CRITERIA_FILE).read_text(encoding="utf-8")
    pages = []
    for c in coders:
        html, n = build(c, asg_new, pool, protocol, seed)
        p = out / f"{c}.html"
        p.write_text(html, encoding="utf-8")
        pages.append((c, n))
    per_coder = Counter(x for r in asg_new for x in (r["coder_a"], r["coder_b"]))
    per_pair = Counter(tuple(sorted((r["coder_a"], r["coder_b"]))) for r in asg_new)
    print(f"batch {a.batch}: {len(pick)} {a.stratum} records " + (f"taken from {a.ids}" if a.ids else f"drawn from {len(members):,} not yet sampled") + f" (seed {seed}); "
          f"splits {dict(Counter(r['split'] for r in new))}")
    print("weights:", {s: next(r["weight"] for r in rows if r["stratum"] == s) for s in strata},
          "| sample per reported stratum:", dict(samp_n))
    print("labels per coder:", dict(per_coder), "| per pair:", {"+".join(k): v for k, v in per_pair.items()})
    print("pages:", ", ".join(f"{out.relative_to(SCREEN.parent.parent)}/{c}.html ({n} records)" for c, n in pages))
    return 0


if __name__ == "__main__":
    sys.exit(main())
