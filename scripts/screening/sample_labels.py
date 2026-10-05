#!/usr/bin/env python3
"""Draw the human-labelled sample and write the two labellers' sheets.

    python3 -m scripts.screening.sample_labels [--design search/screening/sample_design.json]

Relevant papers are a minority of the pool, so a simple random sample of 200
would hold too few includes to tune on or to measure how many the screener
loses. Records are therefore drawn from strata (search/screening/sample_design.json
names them and gives each its allocation; the rules are defined below), and each
record carries a weight (pool share / sample share of its stratum) that turns
sample metrics back into pool-level estimates.

Three-way split, per stratum: half tuning, half test. Within tuning, 70% is
shown to the prompt-tuning agent ("tune_seen") and 30% is held out from it
("tune_dev") to pick the prompt. The test half is scored once, at the end.

Writes:
  labels_sample.csv   record_id, stratum, weight, split, tiers, sources, title, link
                      (the design; not given to the labellers)
  labels_A.csv        the sheet for labeller A: title, abstract, link, one column
  labels_B.csv        per criterion of every tier (T / F / U), t1_n, participants,
                      notes. Byte-identical, same row order.
Never overwrites a sheet that already holds labels.
"""

import argparse
import json
import random
import re
import sys
from pathlib import Path

if __package__ in (None, ""):
    sys.path.insert(0, str(Path(__file__).resolve().parents[2]))
    __package__ = "scripts.screening"

from .common import (ALL_CRITERIA, LABEL_COLS, SCREEN, load_pool, read_csv,  # noqa: E402
                     write_csv)

MED = re.compile(r"\b(clinic\w*|patient\w*|medic\w*|health\w*|nurs\w*|surg\w*|hospital\w*|"
                 r"physician\w*|dental|radiolog\w*|diagnos\w*|oncolog\w*)", re.I)
GENERIC = {"participant", "participants", "study participants", "human participants",
           "experiment participants", "team", "teams"}
PRODUCTIVITY = {"productivity", "worker productivity", "labor productivity", "productivity gains",
                "completion time", "time savings", "task completion"}
SHEET_COLS = ["record_id", "title", "abstract", "link"] + LABEL_COLS + ["notes"]


def _rows(e, tier):
    m = (e.get("matched") or {}).get(tier) or {}
    return {k: set(x.lower() for x in (m.get(k) or [])) for k in ("row1", "row2", "row3", "row4")}


def t1_keyword(e):
    """Where the T1 includes are expected to sit (a judgement, not a finding)."""
    if "T1" not in e.get("retrieved_by", []):
        return False
    r = _rows(e, "T1")
    text = f"{e.get('title') or ''} {e.get('abstract') or ''}"
    return (bool(r["row2"] - GENERIC) and not MED.search(text)) \
        or bool(r["row3"] & PRODUCTIVITY) \
        or bool({"ssrn", "nber"} & set(e.get("sources") or []))


def rule(name):
    if name == "t1_keyword":
        return t1_keyword
    if name.startswith("in_tier:"):
        tier = name.split(":", 1)[1]
        return lambda e: tier in e.get("retrieved_by", [])
    raise SystemExit(f"unknown stratum rule {name!r}")


def stratify(pool, design):
    rules = [(s["name"], rule(s["rule"])) for s in design["strata"]]
    by = {s["name"]: [] for s in design["strata"]}
    for e in pool.values():
        for name, fn in rules:
            if fn(e):
                by[name].append(e)
                break
    return by


def allocate(by, design):
    """Planned sizes, capped at what each stratum holds; shortfall goes to strata with room."""
    alloc = {s["name"]: s["n"] for s in design["strata"]}
    n = sum(alloc.values())
    size = {s: min(len(by[s]), alloc[s]) for s in alloc}
    while sum(size.values()) < n:
        room = {s: alloc[s] for s in alloc if size[s] < len(by[s])}
        if not room:
            break
        s = max(room, key=lambda s: room[s] / (size[s] + 1))
        size[s] += 1
    return size


def main() -> int:
    ap = argparse.ArgumentParser(description=__doc__,
                                 formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--design", default=str(SCREEN / "sample_design.json"))
    ap.add_argument("--pool", help="pool file (default: pool.jsonl, else T1_pool.jsonl)")
    a = ap.parse_args()
    design = json.loads(Path(a.design).read_text())
    pool = load_pool(a.pool)

    for name in ("labels_A.csv", "labels_B.csv", "labels_reference.csv"):
        p = SCREEN / name
        if p.exists() and any((r.get(c) or "").strip() for r in read_csv(p) for c in LABEL_COLS):
            print(f"{name} already holds labels — refusing to redraw the sample. "
                  "Delete the sheets deliberately if you really want a new draw.", file=sys.stderr)
            return 3

    by = stratify(pool, design)
    size = allocate(by, design)
    n = sum(size.values())
    rng = random.Random(design["seed"])
    test_share = design["split"]["test_share"]
    dev_share = design["split"]["dev_share_of_tuning"]
    sample = []
    print(f"{'stratum':<14}{'pool':>7}{'sampled':>9}{'weight':>8}{'seen':>6}{'dev':>5}{'test':>6}")
    for s in design["strata"]:
        name = s["name"]
        members = sorted(by[name], key=lambda e: e["record_id"])
        k = size[name]
        pick = rng.sample(members, k) if k else []
        rng.shuffle(pick)
        weight = (len(members) / len(pool)) / (k / n) if k else 0
        n_test = round(k * test_share)
        n_dev = round((k - n_test) * dev_share)
        counts = {"tune_seen": 0, "tune_dev": 0, "test": 0}
        for i, e in enumerate(pick):
            split = "test" if i < n_test else "tune_dev" if i < n_test + n_dev else "tune_seen"
            counts[split] += 1
            sample.append({"record_id": e["record_id"], "stratum": name,
                           "weight": round(weight, 4), "split": split,
                           "tiers": "|".join(e.get("retrieved_by", [])),
                           "sources": "|".join(e.get("sources") or []),
                           "title": e.get("title"),
                           "link": (f"https://doi.org/{e['doi']}" if e.get("doi")
                                    else (e.get("url") or "")),
                           "abstract": e.get("abstract") or ""})
        print(f"{name:<14}{len(members):>7,}{k:>9}{weight:>8.2f}{counts['tune_seen']:>6}"
              f"{counts['tune_dev']:>5}{counts['test']:>6}")
    rng.shuffle(sample)                   # the labellers must not see strata in blocks

    write_csv(SCREEN / "labels_sample.csv", sample,
              ["record_id", "stratum", "weight", "split", "tiers", "sources", "title", "link"])
    sheet = [{**{c: "" for c in SHEET_COLS}, **{k: r[k] for k in ("record_id", "title",
                                                                  "abstract", "link")}}
             for r in sample]
    for name in ("labels_A.csv", "labels_B.csv"):
        write_csv(SCREEN / name, sheet, SHEET_COLS)
    print(f"{len(sample)} records -> labels_sample.csv, labels_A.csv, labels_B.csv "
          f"(seed {design['seed']}; {len(ALL_CRITERIA)} criteria + t1_n + participants per record)")
    return 0


if __name__ == "__main__":
    sys.exit(main())
