#!/usr/bin/env python3
"""The task-complexity positions for the dashboard: dashboard/data/<release>/complexity.json, from a pairwise run's fit
(labeling/complexity/pairwise/<run>/ranking.csv and scores.json), the four dimensions' definitions as the judge read them
(pairwise.rubric(), from labeling/complexity_rubric.md) and each card's "what was done" (cards_neutral/).

    python3 -m scripts.dashboard.complexity_data [--run full_neon]
"""
import argparse
import csv
import json
import sys
from pathlib import Path

if __package__ in (None, ""):
    sys.path.insert(0, str(Path(__file__).resolve().parents[2]))
    __package__ = "scripts.dashboard"

from ..extraction.pairwise import DIMS, OUT as PAIRWISE, rubric  # noqa: E402
from ..extraction.task_card import OUT as CARDS  # noqa: E402
from ..paths import ROOT  # noqa: E402


# one line per dimension for the page's summary (the user, 27 Nov 2026); the full rubric text stays in the fold
SHORT = {
    "K": "the task needs specialised knowledge, beyond what a first-year university student brings",
    "G": "the way to a good result is hard to see, and a wrong route makes the task fail",
    "I": "the task combines different kinds of work, and an early mistake is hard to spot and costly to undo",
    "R": "the task needs much more than what is handed to the person: large materials to work through, special tools or context-specific knowledge",
}


def build(run):
    d = PAIRWISE / run
    rows = list(csv.DictReader((d / "ranking.csv").open(encoding="utf-8")))
    scores = json.loads((d / "scores.json").read_text(encoding="utf-8"))
    rub = rubric()
    cards = {}
    for rid in {r["id"].split(":")[0] for r in rows}:
        f = CARDS / f"{rid}.json"
        if f.exists():
            for c in json.loads(f.read_text(encoding="utf-8"))["cards"]:
                cards[f"{rid}:{c['task_id']}"] = c
    tasks = []
    for r in rows:
        rid, tid = r["id"].split(":", 1); c = cards.get(r["id"], {})
        t = {"rid": rid, "task": tid, "name": c.get("name") or r["task"], "what": c.get("what_was_done") or "", "who": c.get("who_did_it") or "",
             "rank": int(r["rank"]), "mean": float(r["mean_theta"])}
        for code, _, _ in DIMS:
            t[code] = float(r[f"{code}_theta"]); t[f"{code}_se"] = float(r[f"{code}_se"])
        tasks.append(t)
    med = lambda xs: sorted(xs)[len(xs) // 2]
    obj = {"note": f"task complexity from pairwise judgments (labeling/complexity/pairwise/{run}/); outside the release",
           "run": run, "model": "gemini-4-neon", "judged_at": "2026-11-27",
           "dims": [{"code": code, "title": rub[code]["title"], "short": SHORT[code], "more": rub[code]["more"], "less": rub[code]["less"],
                     "comparisons": int(scores[code]["judgments"]), "position_agreement": round(scores[code]["position_agreement"], 3),
                     "median_se": round(med([t[f"{code}_se"] for t in tasks]), 3)} for code, _, _ in DIMS],
           "papers": len({t["rid"] for t in tasks}), "tasks": tasks}
    cfg = json.loads((ROOT / "dashboard" / "data" / "config.json").read_text())
    out = ROOT / "dashboard" / "data" / cfg["release"] / "complexity.json"
    out.write_text(json.dumps(obj, indent=1, ensure_ascii=False), encoding="utf-8")
    print(f"complexity.json: {len(tasks)} tasks of {obj['papers']} papers -> {out.relative_to(ROOT)}")


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--run", default="full_neon")
    build(ap.parse_args().run)
    return 0


if __name__ == "__main__":
    sys.exit(main())
