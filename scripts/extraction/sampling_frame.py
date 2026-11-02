#!/usr/bin/env python3
"""The sampling frame of the human validation, at the level of the task × outcome × subgroup unit.

    python3 -m scripts.extraction.sampling_frame --status                 # the population and the frame as they stand
    python3 -m scripts.extraction.sampling_frame --draw 60 [--batch TAG]  # draw once; a later --draw with a new batch tops up
    python3 -m scripts.extraction.sampling_frame --draw 60 --dry          # show a draw without writing the frame

The population is every unit (paper, task, outcome, subgroup) that has at least one contrast estimate in the extracted
records (labeling/split/ preferred, labeling/model/ otherwise; scripts/extraction/records.py). Strata:
  T  the workbook's test set (labeling/test_set.csv): every unit sampled, labelled in full by two authors, pi = 1
  U  the rest: a seeded simple random sample of units, stratified by kind of outcome (finding_type) with proportional
     allocation so every kind gets a few; pi = n_s / N_s within a kind. The paper is the cluster: several units of one
     paper may be drawn, and all sampled units of a paper go to the same coder (the coder builds the paper once).
DOUBLE_SHARE of the sampled papers get a second coder. A top-up (--draw with a new --batch) draws from units not yet
in the frame at the batch's rate and keeps the earlier draw. Writes labeling/sampling_frame.csv:
record_id, task_id, outcome_id, subgroup, finding_type, n_estimates, stratum, pi, sampled, order, primary, second,
batch, title. The paper-level strata (T/U, a paper counts as labelled when any of its units is verified) are what
ppi.py reads; the unit rows are what the --frame import and the two-stage estimator read.
"""
import argparse
import csv
import json
import random
import sys
import time
from collections import defaultdict
from pathlib import Path

if __package__ in (None, ""):
    sys.path.insert(0, str(Path(__file__).resolve().parents[2]))
    __package__ = "scripts.extraction"

from ..screening.common import read_csv  # noqa: E402
from . import taxonomy as T  # noqa: E402
from .records import all_records  # noqa: E402

FRAME = T.EXTRACTION / "sampling_frame.csv"
TEST_SET = T.EXTRACTION / "test_set.csv"
SEED = 20261102
DOUBLE_SHARE = 0.25
CODERS = ["coder1", "coder2", "coder3"]
COLS = ["record_id", "task_id", "outcome_id", "subgroup", "finding_type", "n_estimates", "stratum", "pi", "sampled", "order", "primary", "second", "batch", "title"]


def val(x):
    return x.get("value") if isinstance(x, dict) else x


def population():
    """[{record_id, title, task_id, outcome_id, subgroup, finding_type, n_estimates}] over the extracted records."""
    out = []
    for rid, m in all_records().items():
        rec = m.get("record") or {}
        units = {}
        for t in rec.get("tasks") or []:
            tid = val(t.get("task_id"))
            for r in t.get("results") or []:
                if r.get("role") == "reference" or (r.get("vs_arm") in (None, "") and r.get("role") is None):
                    continue
                key = (tid, str(val(r.get("outcome")) or val(r.get("measure")) or ""), " ".join(str(val(r.get("subgroup")) or "full sample").split()).lower())
                u = units.setdefault(key, {"record_id": rid, "title": m.get("title") or "", "task_id": tid, "outcome_id": key[1], "subgroup": key[2],
                                           "finding_type": str(val(r.get("finding_type")) or val(r.get("outcome_class")) or "other"), "n_estimates": 0})
                u["n_estimates"] += 1
        out.extend(units.values())
    return out


def test_set_ids():
    if not TEST_SET.exists():
        return set()
    return {r["record_id"] for r in read_csv(TEST_SET) if r.get("record_id")}


def load_frame():
    """The unit rows of the frame (an older paper-level frame, without task_id, is ignored)."""
    return [r for r in read_csv(FRAME) if r.get("task_id")] if FRAME.exists() else []


def ukey(r):
    return (r["record_id"], str(r["task_id"]), str(r["outcome_id"]), str(r["subgroup"]))


def draw(pop, tset, existing, n, batch, rng):
    """Rows for the units not yet in the frame: T units all sampled; a stratified SRS of n units among U."""
    have = {ukey(r) for r in existing}
    new = [u for u in pop if ukey(u) not in have]
    rows = []
    t_units = [u for u in new if u["record_id"] in tset]
    u_units = [u for u in new if u["record_id"] not in tset]
    for u in t_units:
        rows.append({**u, "stratum": "T", "pi": 1.0, "sampled": 1, "order": 0, "primary": "coder1", "second": "coder2", "batch": batch})
    by_kind = defaultdict(list)
    for u in u_units:
        by_kind[u["finding_type"]].append(u)
    N = len(u_units)
    picked = []
    for kind, units in sorted(by_kind.items()):
        k = round(n * len(units) / N) if N else 0
        k = min(len(units), max(1 if n and len(units) else 0, k))
        order = list(range(len(units))); rng.shuffle(order)
        pi = k / len(units) if units else 0.0
        for rank, i in enumerate(order):
            u = units[i]
            rows.append({**u, "stratum": "U", "pi": round(pi, 6), "sampled": int(rank < k), "order": rank + 1, "primary": "", "second": "", "batch": batch})
            if rank < k:
                picked.append(rows[-1])
    # coders by paper, in rotation; every sampled unit of a paper goes to the same coder
    papers = sorted({r["record_id"] for r in picked}); rng.shuffle(papers)
    k0 = len({r["record_id"] for r in existing if r.get("sampled") in (1, "1") and r.get("stratum") == "U"})
    for i, rid in enumerate(papers):
        pri = CODERS[(k0 + i) % 3]; sec = CODERS[(k0 + i + 1) % 3] if (i % max(1, round(1 / DOUBLE_SHARE))) == 0 else ""
        for r in picked:
            if r["record_id"] == rid:
                r["primary"], r["second"] = pri, sec
    return rows


def write_frame(rows):
    with FRAME.open("w", newline="", encoding="utf-8") as f:
        w = csv.DictWriter(f, fieldnames=COLS); w.writeheader()
        for r in rows:
            w.writerow({k: r.get(k, "") for k in COLS})


def status(pop, rows, tset):
    by = defaultdict(int)
    for u in pop:
        by[u["finding_type"]] += 1
    papers = {u["record_id"] for u in pop}
    print(f"population: {len(pop)} units in {len(papers)} papers ({sum(1 for u in pop if u['record_id'] in tset)} units of {len(papers & tset)} test-set papers); by kind: " + ", ".join(f"{k} {v}" for k, v in sorted(by.items(), key=lambda x: -x[1])))
    if not rows:
        print("frame: not drawn"); return
    sampled = [r for r in rows if str(r.get("sampled")) == "1"]
    print(f"frame: {len(rows)} units, {len(sampled)} sampled ({sum(1 for r in sampled if r['stratum'] == 'T')} T, {sum(1 for r in sampled if r['stratum'] == 'U')} U) in {len({r['record_id'] for r in sampled})} papers; "
          f"coders: " + ", ".join(f"{c} {sum(1 for r in sampled if r.get('primary') == c)} units" for c in CODERS) + f"; {sum(1 for r in sampled if r.get('second'))} double-coded")
    have = {ukey(r) for r in rows}
    missing = [u for u in pop if ukey(u) not in have]
    if missing:
        print(f"   {len(missing)} units extracted since the last draw are not in the frame (top up with --draw N --batch <new tag>)")


def main() -> int:
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--draw", type=int, help="number of U units to sample (the T units are always in)")
    ap.add_argument("--batch", default=time.strftime("%Y-%m-%d"))
    ap.add_argument("--dry", action="store_true"); ap.add_argument("--status", action="store_true")
    a = ap.parse_args()
    pop, tset, existing = population(), test_set_ids(), load_frame()
    if a.status or not a.draw:
        status(pop, existing, tset); return 0
    batches = {r.get("batch") for r in existing}
    if existing and a.batch in batches and not a.dry:
        print(f"batch {a.batch} is already in the frame; give --batch a new tag to top up"); return 1
    rng = random.Random(f"{SEED}:{a.batch}")
    rows = draw(pop, tset, existing, a.draw, a.batch, rng)
    if a.dry:
        s = [r for r in rows if r["sampled"]]
        print(f"dry draw: {len(s)} sampled units ({sum(1 for r in s if r['stratum'] == 'T')} T, {sum(1 for r in s if r['stratum'] == 'U')} U) in {len({r['record_id'] for r in s})} papers")
        for r in s[:12]:
            print(f"   {r['stratum']} {r['record_id']} {r['task_id']} {r['outcome_id'][:30]:30s} {r['subgroup'][:18]:18s} {r['finding_type']:22s} pi {r['pi']} {r['primary']} {r['second']}")
        return 0
    write_frame(existing + rows)
    status(pop, existing + rows, tset)
    print(f"-> {FRAME.relative_to(T.ROOT)}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
