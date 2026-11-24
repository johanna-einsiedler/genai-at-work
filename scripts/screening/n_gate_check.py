#!/usr/bin/env python3
"""What the abstract-stage sample-size gate (common.abstract_n_gate) would have done to the pool screened in October
2026: the abstract judge's t1_n per run against the full-text n gate (sample_size/n_first_routing_v2.csv) and the final
inclusion (the extracted records under labeling/split). The numbers quoted in screening/README.md come from here.

    python3 -m scripts.screening.n_gate_check [--cutoff 100]

The user, 24 Nov 2026: the gate goes into the decision rule for records screened from that day on, at the full-text
rule's 200 and with unanimity across the runs; this check is the record of the trade-off (the median rule would lose
two included papers whose abstract names a sub-sample, the all-runs rule one, a cut at 100 none).
"""

import argparse
import csv
import json
import statistics
import sys
from collections import Counter
from pathlib import Path

if __package__ in (None, ""):
    sys.path.insert(0, str(Path(__file__).resolve().parents[2]))
    __package__ = "scripts.screening"

from ..paths import ROOT  # noqa: E402
from .common import N_GATE_ABSTRACT, SCREEN, abstract_n_gate  # noqa: E402

GATE = ROOT / "screening" / "fulltext" / "T1" / "sample_size"
SPLIT = ROOT / "labeling" / "split"


def cat(n, cut):
    return "unk" if n is None or n < 0 else ("le" if n <= cut else "gt")


def table(title, rows, key, cut):
    print(f"\n== {title}")
    c = Counter((r["cat"], key(r)) for r in rows)
    cols = sorted({k for _, k in c}, key=str)
    print(f"{'abstract n':14}" + "".join(f"{str(x):>14}" for x in cols) + f"{'total':>8}")
    for a, lab in (("le", f"≤ {cut}"), ("gt", f"> {cut}"), ("unk", "not stated")):
        print(f"{lab:14}" + "".join(f"{c[(a, x)]:>14}" for x in cols) + f"{sum(v for (aa, _), v in c.items() if aa == a):>8}")


def main() -> int:
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--cutoff", type=int, default=200, help="the cut for the cross-tables (the gate's own cut is common.N_GATE_ABSTRACT)")
    a = ap.parse_args()
    dec = [json.loads(l) for l in (SCREEN / "decisions.jsonl").open(encoding="utf-8")]
    kept = [d for d in dec if d["status"] == "kept"]
    if not kept or "t1_n_runs" not in kept[0]:
        raise SystemExit("decisions.jsonl carries no t1_n_runs; regenerate it with evaluate.py --pool")
    gate = {r["record_id"]: r for r in csv.DictReader((GATE / "n_first_routing_v2.csv").open(encoding="utf-8"))}
    split = {p.name for p in SPLIT.iterdir() if (p / "record.json").exists()}
    rows = []
    for d in kept:
        g = gate.get(d["record_id"])
        nmax = max([int(g[k]) for k in ("n_max_r1", "n_max_r2") if g[k] not in ("", None)] or [-1]) if g else None
        rows.append({"rid": d["record_id"], "med": d["t1_n"], "runs": d["t1_n_runs"], "cat": cat(d["t1_n"], a.cutoff),
                     "in_ft": g is not None, "gate": g["verdict_v2"] if g else None, "gate_nmax": nmax,
                     "included": d["record_id"] in split, "title": (d.get("title") or "")[:70]})
    ft = [r for r in rows if r["in_ft"]]
    print(f"kept at the abstract: {len(rows)}; read at full text: {len(ft)}; extracted (included): {sum(1 for r in rows if r['included'])}")
    table(f"abstract n (median of the runs that state one) × read at full text", rows, lambda r: r["in_ft"], a.cutoff)
    table("abstract n × the full-text n gate's verdict", ft, lambda r: r["gate"], a.cutoff)
    table("abstract n × included", rows, lambda r: r["included"], a.cutoff)

    print("\n== rules over the kept records: what each drops, and the included papers it would have lost")
    for name, pred in [(f"median ≤ {a.cutoff}", lambda r: r["cat"] == "le"),
                       (f"every run ≤ {a.cutoff}" + (" (the gate)" if a.cutoff == N_GATE_ABSTRACT else ""), lambda r: abstract_n_gate(r["runs"], a.cutoff)),
                       ("median ≤ 100", lambda r: 0 <= r["med"] <= 100),
                       ("every run ≤ 100", lambda r: abstract_n_gate(r["runs"], 100))]:
        drop = [r for r in rows if pred(r)]
        read = [r for r in drop if r["in_ft"]]
        print(f"  {name:32} drops {len(drop):4} | read at full text {len(read):4}, of which failed the gate or routed "
              f"{sum(1 for r in read if r['gate'] != 'pass'):4} | included papers lost {sum(1 for r in drop if r['included']):2}")
    print("\n== included papers whose abstract n (median) is at or below the cut")
    for r in sorted(rows, key=lambda r: r["med"]):
        if r["included"] and r["cat"] == "le":
            print(f"  {r['rid']} runs {r['runs']} | full-text n_max {r['gate_nmax']} ({r['gate']}) | {r['title']}")
    both = [r for r in ft if r["cat"] != "unk" and r["gate_nmax"] is not None and r["gate_nmax"] >= 0]
    same = sum(1 for r in both if (r["med"] <= a.cutoff) == (r["gate_nmax"] <= a.cutoff))
    ratio = sorted(r["gate_nmax"] / r["med"] for r in both if r["med"] > 0)
    print(f"\n== both stages state a number: {len(both)} records; same side of {a.cutoff}: {same} ({same / len(both):.0%}); "
          f"full-text n / abstract n median {statistics.median(ratio):.2f}, within ±20%: {sum(1 for x in ratio if 0.8 <= x <= 1.25) / len(ratio):.0%}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
