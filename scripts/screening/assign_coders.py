#!/usr/bin/env python3
"""Assign every sampled record to two of three coders, in rotating pairs, with equal workload.

    python3 -m scripts.screening.assign_coders [--coders coder1,coder2,coder3]

Within each (stratum, split) group the records are shuffled with the design seed
and dealt to the three pairs (1-2, 2-3, 1-3) in turn, alternating which coder of
the pair comes first, so every pair and every coder gets the same share of each
tier and split (within one record per group). 360 records -> 120 per pair, 240
per coder. Deterministic: the same sample gives the same assignment.

Writes screening/abstract/labels_assignment.csv: record_id, coder_a, coder_b.
"""

import argparse
import itertools
import json
import random
import sys
from collections import Counter
from pathlib import Path

if __package__ in (None, ""):
    sys.path.insert(0, str(Path(__file__).resolve().parents[2]))
    __package__ = "scripts.screening"

from .common import SCREEN, read_csv, write_csv  # noqa: E402


def assign(sample, coders, seed):
    pairs = [(coders[0], coders[1]), (coders[1], coders[2]), (coders[0], coders[2])]
    rng = random.Random(seed)
    groups = {}
    for r in sample:
        groups.setdefault((r["stratum"], r["split"]), []).append(r["record_id"])
    out, turn = [], 0
    for key in sorted(groups):
        ids = sorted(groups[key])
        rng.shuffle(ids)
        for rid in ids:
            a, b = pairs[turn % 3]
            if (turn // 3) % 2:                    # alternate who is listed first
                a, b = b, a
            out.append({"record_id": rid, "coder_a": a, "coder_b": b})
            turn += 1
    return out


def main() -> int:
    ap = argparse.ArgumentParser(description=__doc__,
                                 formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--coders", default="coder1,coder2,coder3")
    ap.add_argument("--design", default=str(SCREEN / "sample_design.json"))
    a = ap.parse_args()
    coders = [c.strip() for c in a.coders.split(",")]
    if len(coders) != 3:
        ap.error("exactly three coders")
    seed = json.loads(Path(a.design).read_text()).get("seed", 0)
    sample = read_csv(SCREEN / "labels_sample.csv")
    out = assign(sample, coders, seed)
    write_csv(SCREEN / "labels_assignment.csv", out, ["record_id", "coder_a", "coder_b"])

    per_coder = Counter(c for r in out for c in (r["coder_a"], r["coder_b"]))
    per_pair = Counter(tuple(sorted((r["coder_a"], r["coder_b"]))) for r in out)
    strat = {r["record_id"]: r["stratum"] for r in sample}
    print(f"{len(out)} records -> labels_assignment.csv")
    print("per coder:", dict(per_coder))
    print("per pair:", {"+".join(k): v for k, v in per_pair.items()})
    for c in coders:
        mix = Counter(strat[r["record_id"]] for r in out if c in (r["coder_a"], r["coder_b"]))
        print(f"   {c}: {dict(sorted(mix.items()))}")
    assert all(r["coder_a"] != r["coder_b"] for r in out)
    assert max(per_coder.values()) - min(per_coder.values()) <= 2
    return 0


if __name__ == "__main__":
    sys.exit(main())
