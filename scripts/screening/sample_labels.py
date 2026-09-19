#!/usr/bin/env python3
"""Draw the human-labelled set for tuning (train) and validating (test) the LLM screener.

    python3 -m scripts.screening.sample_labels --tier T1 --n 200 --seed 20260919

Relevant papers are a minority of the pool, so a simple random sample of 200 would
hold too few includes to estimate sensitivity. Records are therefore drawn from
strata defined by cheap signals, oversampling the likely-relevant ones, and each
carries a weight (pool share / sample share of its stratum). Weighting the
confusion matrix by it turns sample metrics back into pool-level estimates.

Strata, assigned in this order (first match wins):
  econ_wp          came from SSRN or NBER
  no_abstract      no abstract available — judged from the title
  medical          clinical / health vocabulary
  participant_only row 2 met only through participant(s)/team — no work term
  work_term        everything else (row 2 met through a work term)

Each stratum is split 50/50 into train and test. Writes <tier>_labels.csv with
empty label columns to fill in; never overwrites labels already entered.
"""

import argparse
import csv
import json
import random
import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
SCREEN = ROOT / "search" / "screening"
MED = re.compile(r"\b(clinic\w*|patient\w*|medic\w*|health\w*|nurs\w*|surg\w*|hospital\w*|"
                 r"physician\w*|dental|radiolog\w*|diagnos\w*|oncolog\w*)", re.I)
GENERIC = {"participant", "participants", "study participants", "human participants",
           "experiment participants", "team", "teams"}
ALLOC = {"econ_wp": 40, "work_term": 60, "medical": 35, "participant_only": 45,
         "no_abstract": 20}
LABEL_COLS = ["label_include", "label_tier", "label_exclusion_code", "label_n", "label_notes"]


def stratum(e):
    if {"ssrn", "nber"} & set(e.get("sources") or []):
        return "econ_wp"
    if not e.get("abstract"):
        return "no_abstract"
    if MED.search(f"{e.get('title') or ''} {e.get('abstract') or ''}"):
        return "medical"
    row2 = set(((e.get("matched") or {}).get("row2")) or [])
    if row2 and row2 <= GENERIC:
        return "participant_only"
    return "work_term"


def main() -> int:
    ap = argparse.ArgumentParser(description=__doc__,
                                 formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--tier", default="T1")
    ap.add_argument("--n", type=int, default=200)
    ap.add_argument("--seed", type=int, default=20260919)
    a = ap.parse_args()

    pool = [json.loads(l) for l in (SCREEN / f"{a.tier}_pool.jsonl").open()]
    out = SCREEN / f"{a.tier}_labels.csv"
    prior = {}
    if out.exists():
        prior = {r["record_id"]: r for r in csv.DictReader(out.open())}
        if any(any((r.get(c) or "").strip() for c in LABEL_COLS) for r in prior.values()):
            print(f"{out.name} already holds labels — refusing to redraw the sample. "
                  "Delete it deliberately if you really want a new draw.", file=sys.stderr)
            return 3

    by = {}
    for e in pool:
        by.setdefault(stratum(e), []).append(e)
    scale = a.n / sum(ALLOC.values())
    rng = random.Random(a.seed)
    rows = []
    # Planned sizes, capped at what each stratum holds; any shortfall (a stratum
    # smaller than its allocation) is handed to the strata that still have room,
    # in proportion to their allocation, so the sample reaches --n.
    size = {s: min(len(by.get(s, [])), round(w * scale)) for s, w in ALLOC.items()}
    while sum(size.values()) < a.n:
        room = {s: ALLOC[s] for s in ALLOC if size[s] < len(by.get(s, []))}
        if not room:
            break
        s = max(room, key=lambda s: room[s] / (size[s] + 1))
        size[s] += 1
    print(f"{'stratum':<18}{'pool':>7}{'sampled':>9}{'weight':>9}")
    for s in ALLOC:
        members = sorted(by.get(s, []), key=lambda e: e["record_id"])
        k = size[s]
        pick = rng.sample(members, k) if k else []
        weight = (len(members) / len(pool)) / (k / a.n) if k else 0
        print(f"{s:<18}{len(members):>7,}{k:>9}{weight:>9.2f}")
        for i, e in enumerate(pick):
            link = f"https://doi.org/{e['doi']}" if e.get("doi") else (e.get("url") or "")
            rows.append({"record_id": e["record_id"], "split": "train" if i % 2 == 0 else "test",
                         "stratum": s, "weight": round(weight, 4), "title": e.get("title"),
                         "abstract": e.get("abstract") or "", "link": link,
                         **{c: "" for c in LABEL_COLS}})
    rng.shuffle(rows)                    # so the labeller does not see strata in blocks
    with out.open("w", newline="") as f:
        w = csv.DictWriter(f, fieldnames=list(rows[0].keys()))
        w.writeheader()
        w.writerows(rows)
    print(f"{len(rows)} records -> {out.relative_to(ROOT)} "
          f"({sum(r['split'] == 'train' for r in rows)} train / "
          f"{sum(r['split'] == 'test' for r in rows)} test), seed {a.seed}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
