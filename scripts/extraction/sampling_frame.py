#!/usr/bin/env python3
"""The sampling frame of the human validation: which paper is in which stratum, with what
probability it was drawn for blind labelling, and which coder has it.

    python3 -m scripts.extraction.sampling_frame            # draw once; refuses to redraw
    python3 -m scripts.extraction.sampling_frame --topup    # extend to papers extracted since
    python3 -m scripts.extraction.sampling_frame --status

Strata, over the extracted papers (search/extraction/model/, meets_criteria not false):
  T  the 20-paper test set of the workbook (list_paper_test_set), labelled blind by two authors
  R  routed to a human by the checks (human_review = 1 in extractions.csv), correction mode
  U  the rest; a seeded uniform draw of N_BLIND of them is labelled blind by one coder each,
     DOUBLE of those by a second coder; pi = N_BLIND / |U| for every U paper
Papers in T or R have pi = 1 (labelled in full). The draw is one seeded random order of U:
the first N_BLIND are the sample, the next RESERVE the reserve, used only for a sampled paper
no coder can process (decided before labelling and recorded in `replaces`). A top-up draws
from the new U papers at the same rate, so the frame stays a probability sample.

Writes search/extraction/sampling_frame.csv: record_id, stratum, pi, sampled, order, primary,
second, replaces, title, added_in. The coders are dealt in rotation; T papers go to coder1 and
coder2 (the two authors of the manuscript's test set).
"""

import argparse
import csv
import json
import random
import sys
import time
from pathlib import Path

if __package__ in (None, ""):
    sys.path.insert(0, str(Path(__file__).resolve().parents[2]))
    __package__ = "scripts.extraction"

from ..screening.common import read_csv  # noqa: E402
from . import taxonomy as T  # noqa: E402
from .extract import SUMMARY_CSV, load_model

FRAME = T.EXTRACTION / "sampling_frame.csv"
TEST_SET = T.EXTRACTION / "test_set.csv"          # record_id, author, title: the workbook's list, matched to the pool
SEED = 20261022
N_BLIND, RESERVE, DOUBLE = 40, 10, 10
CODERS = ["coder1", "coder2", "coder3"]
COLS = ["record_id", "stratum", "pi", "sampled", "order", "primary", "second", "replaces", "title", "added_in"]


def population():
    """{record_id: {"title", "routed"}} of extracted papers that meet the criteria."""
    out = {}
    if not SUMMARY_CSV.exists():
        return out
    for r in read_csv(SUMMARY_CSV):
        if r.get("status") != "done" or r.get("meets_criteria") == "0":
            continue
        out[r["record_id"]] = {"title": r.get("title") or "", "routed": r.get("human_review") == "1"}
    return out


def test_set_ids():
    if not TEST_SET.exists():
        return set()
    return {r["record_id"] for r in read_csv(TEST_SET) if r.get("record_id")}


def load_frame():
    return {r["record_id"]: r for r in read_csv(FRAME)} if FRAME.exists() else {}


def draw(pop, tset, existing, batch):
    """Assign strata and draw the blind sample among new U papers at the frame's rate."""
    rows = dict(existing)
    new = [rid for rid in pop if rid not in rows]
    n_u_old = sum(1 for r in rows.values() if r["stratum"] == "U")
    n_s_old = sum(1 for r in rows.values() if r["stratum"] == "U" and r["sampled"] == "1")
    rate = (n_s_old / n_u_old) if n_u_old else None
    new_u = [rid for rid in new if rid not in tset and not pop[rid]["routed"]]
    rng = random.Random(f"{SEED}:{batch}")
    order = list(new_u)
    rng.shuffle(order)
    n_draw = N_BLIND if rate is None else round(rate * len(new_u))
    sampled = set(order[:n_draw])
    reserve = order[n_draw:n_draw + (RESERVE if rate is None else max(1, n_draw // 4))]
    # coders in rotation over the sampled papers, a second coder for the first DOUBLE (or the same share)
    k = n_s_old
    n_double = DOUBLE if rate is None else round(DOUBLE / N_BLIND * n_draw)
    for i, rid in enumerate(order):
        rows[rid] = {"record_id": rid, "stratum": "U", "pi": "", "sampled": int(rid in sampled), "order": i + 1,
                     "primary": "", "second": "", "replaces": "", "title": pop[rid]["title"], "added_in": batch}
        if rid in sampled:
            rows[rid]["primary"] = CODERS[(k + i) % 3]
            if i < n_double:
                rows[rid]["second"] = CODERS[(k + i + 1) % 3]
        elif rid in reserve:
            rows[rid]["order"] = f"reserve {reserve.index(rid) + 1}"
    for rid in new:
        if rid in tset:
            rows[rid] = {"record_id": rid, "stratum": "T", "pi": 1.0, "sampled": 1, "order": "", "primary": "coder1",
                         "second": "coder2", "replaces": "", "title": pop[rid]["title"], "added_in": batch}
        elif pop[rid]["routed"]:
            rows[rid] = {"record_id": rid, "stratum": "R", "pi": 1.0, "sampled": 1, "order": "",
                         "primary": CODERS[len(rows) % 3], "second": "", "replaces": "", "title": pop[rid]["title"], "added_in": batch}
    # pi of every U paper: the sampling rate of the frame
    n_u = sum(1 for r in rows.values() if r["stratum"] == "U")
    n_s = sum(1 for r in rows.values() if r["stratum"] == "U" and str(r["sampled"]) == "1")
    for r in rows.values():
        if r["stratum"] == "U":
            r["pi"] = round(n_s / n_u, 6) if n_u else ""
    return rows


def write_frame(rows):
    with FRAME.open("w", newline="", encoding="utf-8") as f:
        w = csv.DictWriter(f, fieldnames=COLS)
        w.writeheader()
        for r in sorted(rows.values(), key=lambda r: (r["stratum"], str(r["order"]), r["record_id"])):
            w.writerow(r)


def status(rows):
    pop = population()
    by = {}
    for r in rows.values():
        by.setdefault(r["stratum"], []).append(r)
    print(f"frame: {len(rows)} papers; population now {len(pop)}; not in the frame: "
          f"{sum(1 for rid in pop if rid not in rows)} (run --topup)")
    for s in ("T", "U", "R"):
        rs = by.get(s, [])
        samp = [r for r in rs if str(r["sampled"]) == "1"]
        print(f"   {s}: {len(rs)} papers, {len(samp)} to label" + (f", pi {rs[0]['pi']}" if rs and s == "U" else "")
              + (f", second coder on {sum(1 for r in samp if r['second'])}" if s == "U" else ""))
    bad = [r["record_id"] for r in rows.values() if r["stratum"] == "U" and (pop.get(r["record_id"]) or {}).get("routed")]
    if bad:
        print(f"   {len(bad)} U papers were routed after the draw (they stay U; their human labels are correction-mode and "
              f"excluded from the rectifier unless relabelled blind): {' '.join(bad[:8])}")
    for c in CODERS:
        n1 = sum(1 for r in rows.values() if r["primary"] == c and str(r["sampled"]) == "1")
        n2 = sum(1 for r in rows.values() if r["second"] == c)
        print(f"   {c}: {n1} as primary, {n2} as second")


def main() -> int:
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--topup", action="store_true")
    ap.add_argument("--status", action="store_true")
    ap.add_argument("--batch", default=time.strftime("%Y-%m-%d"))
    a = ap.parse_args()
    existing = load_frame()
    if a.status:
        status(existing)
        return 0
    if existing and not a.topup:
        raise SystemExit("the frame exists; --topup adds the papers extracted since, --status shows it")
    pop = population()
    if not pop:
        raise SystemExit("no extracted papers yet (extract.py writes extractions.csv)")
    rows = draw(pop, test_set_ids(), existing, a.batch)
    write_frame(rows)
    print(f"frame -> {FRAME.relative_to(T.ROOT)} ({len(rows) - len(existing)} papers added in batch {a.batch})")
    status(rows)
    return 0


if __name__ == "__main__":
    sys.exit(main())
