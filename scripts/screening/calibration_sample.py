#!/usr/bin/env python3
"""Draw the T1 calibration sample for the full-text stage and assign it to the coders.

    python3 -m scripts.screening.calibration_sample            # draw once; refuses to redraw
    python3 -m scripts.screening.calibration_sample --status   # PDFs present, what to download

The population is every record the abstract screener kept for T1, drawn before PDF
retrieval is complete so that the sample is not limited to open-access papers. The
draw is one seeded random order of that population: the first N records are the
sample, the next R the reserve. A sampled paper whose full text cannot be retrieved at
all is replaced by the first unused reserve paper, in order; such a paper cannot be
screened from its full text in the run either, so the replacement keeps the sample
exchangeable with the papers the thresholds are applied to.

Coders: each sampled paper gets one primary coder, dealt in rotation within strata
(the abstract-stage call: every criterion true, or some unclear) so that the three
coders see the same mix; DOUBLE papers, an equal number per coder pair and spread over
the strata, get a second coder who labels independently. With N = 150 and DOUBLE = 30,
each coder labels 50 papers as primary and 10 as second coder.

Writes search/fulltext/calibration_T1.csv and three download lists (via export_bibtex), in
search/screening/zotero/: T1_calibration_sample_missing_pdf.bib (download first),
T1_calibration_reserve_missing_pdf.bib, and T1_t1_kept_missing_pdf.bib (every other kept T1
record without a PDF). --status refreshes all three after new PDFs arrive.
"""

import argparse
import csv
import json
import os
import random
import subprocess
import sys
from pathlib import Path

if __package__ in (None, ""):
    sys.path.insert(0, str(Path(__file__).resolve().parents[2]))
    __package__ = "scripts.screening"

from .common import SCREEN  # noqa: E402

ROOT = Path(__file__).resolve().parents[2]
OUT = ROOT / "search" / "fulltext" / "calibration_T1.csv"
PDF = ROOT / "search" / "fulltext" / "pdf"
SEED = 20261019
N, RESERVE, DOUBLE = 150, 30, 30
CODERS = ["coder1", "coder2", "coder3"]
PAIRS = [("coder1", "coder2"), ("coder2", "coder3"), ("coder1", "coder3")]
COLS = ["order", "record_id", "role", "stratum", "primary", "second", "pdf", "title", "doi", "link",
        "predatory_list"]


def population():
    pool = {json.loads(l)["record_id"]: json.loads(l) for l in (SCREEN / "T1_pool.jsonl").open()}
    dec = [json.loads(l) for l in (SCREEN / "decisions.jsonl").open()]
    out = []
    for d in dec:
        if d["record_id"] in pool and d["status"] == "kept":
            e = pool[d["record_id"]]
            out.append({"record_id": d["record_id"], "title": e.get("title") or "", "doi": e.get("doi") or "",
                        "link": f"https://doi.org/{e['doi']}" if e.get("doi") else (e.get("url") or ""),
                        "predatory_list": e.get("predatory_list") or "",
                        "stratum": "all_true" if "T1" in (d.get("included_tiers") or "") else "unclear"})
    return sorted(out, key=lambda r: r["record_id"])


def draw():
    pop = population()
    rng = random.Random(SEED)
    rng.shuffle(pop)
    rows = []
    for i, r in enumerate(pop[:N + RESERVE], 1):
        rows.append({**r, "order": i, "role": "sample" if i <= N else "reserve"})
    # primary coder: rotation within strata, in draw order (reserve papers inherit the coder of
    # the paper they replace when used; until then they carry the next coder in their stratum)
    for s in ("all_true", "unclear"):
        k = 0
        for r in rows:
            if r["stratum"] == s:
                r["primary"] = CODERS[k % 3]
                k += 1
    # double-coded: DOUBLE sample papers, DOUBLE/3 per pair, alternating strata
    # each pair takes half its papers from each member's primaries, so every coder is second
    # coder on DOUBLE/3 papers; within that, the strata in proportion to the sample
    half = DOUBLE // len(PAIRS) // 2
    share_unclear = sum(1 for r in rows if r["role"] == "sample" and r["stratum"] == "unclear") / N
    for a, b in PAIRS:
        for prim, sec in ((a, b), (b, a)):
            cands = [r for r in rows if r["role"] == "sample" and r["primary"] == prim and "second" not in r]
            n_unclear = round(half * share_unclear)
            chosen = ([r for r in cands if r["stratum"] == "unclear"][:n_unclear]
                      + [r for r in cands if r["stratum"] == "all_true"][:half - n_unclear])
            for r in chosen:
                r["second"] = sec
    for r in rows:
        r.setdefault("second", "")
        r["pdf"] = int((PDF / f"{r['record_id']}.pdf").exists())
    return rows


def _bib(ids, stem):
    path = ROOT / "search" / "screening" / "zotero" / f"{stem}.txt"
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text("\n".join(ids) + "\n")
    subprocess.run([sys.executable, "-m", "scripts.screening.export_bibtex", "--ids", str(path)], cwd=ROOT,
                   check=True, stdout=subprocess.DEVNULL)
    return f"search/screening/zotero/T1_{stem}.bib"


def write_missing_bib(rows):
    """Three download lists: the calibration sample first, its reserve, then every other kept
    T1 record still without a PDF (the general list, without the calibration papers)."""
    sample = [r["record_id"] for r in rows if r["role"] == "sample" and not r["pdf"]]
    reserve = [r["record_id"] for r in rows if r["role"] == "reserve" and not r["pdf"]]
    cal = {r["record_id"] for r in rows if r["role"] == "sample"}
    miss_csv = ROOT / "search" / "fulltext" / "missing_pdf.csv"
    rest = [r["rid"] for r in csv.DictReader(miss_csv.open()) if r["rid"] not in cal] if miss_csv.exists() else []
    old = ROOT / "search" / "screening" / "zotero" / "T1_calibration_T1_missing_pdf.bib"
    old.unlink(missing_ok=True)
    (ROOT / "search" / "screening" / "zotero" / "calibration_T1_missing_pdf.txt").unlink(missing_ok=True)
    return {"calibration sample": (len(sample), _bib(sample, "calibration_sample_missing_pdf")),
            "calibration reserve": (len(reserve), _bib(reserve, "calibration_reserve_missing_pdf")),
            "all other kept T1 records": (len(rest), _bib(rest, "t1_kept_missing_pdf"))}


def status(rows):
    for r in rows:
        r["pdf"] = int((PDF / f"{r['record_id']}.pdf").exists())
    s = [r for r in rows if r["role"] == "sample"]
    print(f"sample {len(s)}: PDF present {sum(r['pdf'] for r in s)}, missing {sum(1 - r['pdf'] for r in s)}; "
          f"reserve {len(rows) - len(s)}: PDF present {sum(r['pdf'] for r in rows if r['role'] == 'reserve')}")
    for c in CODERS:
        prim = [r for r in s if r["primary"] == c]
        sec = [r for r in s if r["second"] == c]
        print(f"   {c}: primary {len(prim)} (all true {sum(r['stratum'] == 'all_true' for r in prim)}), "
              f"second {len(sec)}; PDFs ready {sum(r['pdf'] for r in prim + sec)} of {len(prim) + len(sec)}")


def main() -> int:
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--status", action="store_true")
    a = ap.parse_args()
    if a.status or OUT.exists():
        if not OUT.exists():
            raise SystemExit("no sample drawn yet")
        rows = [dict(r, order=int(r["order"])) for r in csv.DictReader(OUT.open())]
        if not a.status:
            print(f"{OUT.relative_to(ROOT)} exists: the sample is drawn once and never redrawn")
        status(rows)
        with OUT.open("w", newline="") as f:
            w = csv.DictWriter(f, fieldnames=COLS)
            w.writeheader()
            w.writerows(rows)
        for what, (n, path) in write_missing_bib(rows).items():
            print(f"to download, {what}: {n} -> {path}")
        return 0
    rows = draw()
    with OUT.open("w", newline="") as f:
        w = csv.DictWriter(f, fieldnames=COLS)
        w.writeheader()
        w.writerows(rows)
    print(f"drew {N} + {RESERVE} reserve from {len(population())} kept T1 records (seed {SEED}) -> "
          f"{OUT.relative_to(ROOT)}")
    status(rows)
    for what, (n, path) in write_missing_bib(rows).items():
        print(f"to download, {what}: {n} -> {path}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
