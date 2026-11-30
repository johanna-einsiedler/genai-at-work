#!/usr/bin/env python3
"""The paper draws of the validation's first round (the user, 18 Nov 2026): two independent seeded random samples of the
included papers (the records of labeling/split/ that survived the screening), the trial papers excluded — 20 for the
judgment workflow (both coders on every paper) and 20 for the extraction check (one coder each, alternating).

    python3 -m scripts.extraction.validation_draw --draw [--n 20] [--batch r1] [--exclude FILE] [--dry]
    python3 -m scripts.extraction.validation_draw --status

Writes labeling/metalens/validation_draw.csv (record_id, workflow, coders, batch, seed, title) and
labeling/metalens/draw_<workflow>_ids.txt for the import commands.
"""
import argparse
import csv
import random
import sys
from pathlib import Path

if __package__ in (None, ""):
    sys.path.insert(0, str(Path(__file__).resolve().parents[2]))
    __package__ = "scripts.extraction"

from ..screening.common import load_pool  # noqa: E402
from . import taxonomy as T  # noqa: E402

SPLIT = T.EXTRACTION / "split"
SURVIVORS = T.ROOT / "screening" / "fulltext" / "T1" / "other_criteria" / "survivor_ids.txt"
DRAW = T.EXTRACTION / "metalens" / "validation_draw.csv"
COLS = ["record_id", "workflow", "coders", "batch", "seed", "title"]
SEED = "validation-draw"


from .same_study import OUT_OF_ANALYSIS as SAME_PAPER   # other reports of an included study, and papers excluded on review (same_study.py)


def included():
    surv = {l.strip() for l in SURVIVORS.read_text().split()} if SURVIVORS.exists() else set()
    recs = {d.name for d in SPLIT.iterdir() if (d / "record.json").exists()} - SAME_PAPER
    return sorted(recs & surv) if surv else sorted(recs)


def has_cited_exhibit(rid):
    """Whether at least one estimate of the record reads from a table or figure (the check workflow needs one)."""
    from . import validation_imports as VI
    loaded = VI.load_all(rid)
    return bool(loaded and VI.cited_exhibits(loaded[0], loaded[1]))


def draw(n=20, batch="r1", exclude=(), drawn=None):
    """drawn: {workflow: the ids earlier batches drew for it}; a later batch draws among the papers its workflow has not had."""
    pool = [r for r in included() if r not in set(exclude)]
    drawn = drawn or {}
    titles = {k: (v.get("title") or "") for k, v in load_pool().items()}
    rows = []
    for wf in ("judgment", "check"):
        seed = f"{SEED}:{batch}:{wf}"
        wf_pool = [r for r in pool if r not in drawn.get(wf, ())]
        wf_pool = [r for r in wf_pool if has_cited_exhibit(r)] if wf == "check" else wf_pool
        picks = random.Random(seed).sample(wf_pool, min(n, len(wf_pool)))
        for i, rid in enumerate(sorted(picks)):
            coders = "coder1,coder2" if wf == "judgment" else ("coder1" if i % 2 == 0 else "coder2")
            rows.append({"record_id": rid, "workflow": wf, "coders": coders, "batch": batch, "seed": seed, "title": titles.get(rid, "")[:90]})
    return rows


def main() -> int:
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--draw", action="store_true"); ap.add_argument("--status", action="store_true"); ap.add_argument("--n", type=int, default=20)
    ap.add_argument("--batch", default="r1"); ap.add_argument("--exclude"); ap.add_argument("--dry", action="store_true")
    a = ap.parse_args()
    if a.status or not a.draw:
        rows = list(csv.DictReader(DRAW.open(encoding="utf-8"))) if DRAW.exists() else []
        print(f"included papers: {len(included())}; drawn: {len(rows)} rows" + (f" ({', '.join(sorted({r['workflow'] for r in rows}))})" if rows else ""))
        return 0
    exclude = [x for x in Path(a.exclude).read_text().split() if x] if a.exclude else []
    old = [r for r in csv.DictReader(DRAW.open(encoding="utf-8"))] if DRAW.exists() else []
    if any(r["batch"] == a.batch for r in old):
        print(f"batch {a.batch} already drawn; choose another --batch"); return 1
    drawn = {wf: {r["record_id"] for r in old if r["workflow"] == wf} for wf in ("judgment", "check")}     # a paper is drawn once per workflow
    rows = draw(a.n, a.batch, exclude, drawn)
    for wf in ("judgment", "check"):
        ids = [r["record_id"] for r in rows if r["workflow"] == wf]
        print(f"{wf}: {len(ids)} papers" + ("" if a.dry else f" -> {T.EXTRACTION / 'metalens' / f'draw_{wf}_ids.txt'}"))
        if not a.dry:
            (T.EXTRACTION / "metalens" / f"draw_{wf}_ids.txt").write_text("\n".join(ids) + "\n", encoding="utf-8")
    if not a.dry:
        DRAW.parent.mkdir(parents=True, exist_ok=True)
        with DRAW.open("w", newline="", encoding="utf-8") as f:
            w = csv.DictWriter(f, fieldnames=COLS); w.writeheader(); w.writerows(old + rows)
        print(f"{len(rows)} rows -> {DRAW.relative_to(T.ROOT)}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
