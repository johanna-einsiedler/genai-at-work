#!/usr/bin/env python3
"""The plain-English task and outcome descriptions the page shows in its tooltips, as a sidecar of the release:
dashboard/data/<release>/descriptions.json = {"tasks": {"<title, lower case>|<task id>": {desc, sample}}, "outcomes":
{"<title, lower case>|<outcome id>": {how}}}, from the pass-2 file of each paper in the release
(labeling/split/<rid>/estimands.json: a task's description and sample, an outcome's how_measured). js/load.js reads it
when it is there. build.py runs it after the study sidecar; run it alone after a re-extraction.

    python3 -m scripts.dashboard.descriptions [--release DIR]
"""
import argparse
import json
import sys
from pathlib import Path

if __package__ in (None, ""):
    sys.path.insert(0, str(Path(__file__).resolve().parents[2]))
    __package__ = "scripts.dashboard"

from ..paths import ROOT  # noqa: E402

DATA = ROOT / "dashboard" / "data"
SPLIT = ROOT / "labeling" / "split"


def add(folder):
    """Write folder/descriptions.json; returns (tasks, outcomes, papers without a pass-2 file)."""
    studies = json.loads((folder / "studies.json").read_text(encoding="utf-8")).get("studies", {})
    tasks, outcomes, missing = {}, {}, 0
    for rid, st in studies.items():
        f = SPLIT / rid / "estimands.json"
        if not f.exists():
            missing += 1
            continue
        es, title = json.loads(f.read_text(encoding="utf-8")), str(st.get("title") or "").strip().lower()
        for t in es.get("tasks") or []:
            d = {"desc": " ".join(str(t.get("description") or "").split()), "sample": " ".join(str(t.get("sample") or "").split())}
            if d["desc"] or d["sample"]:
                tasks[f"{title}|{t.get('task_id')}"] = d
        for o in es.get("outcomes") or []:
            how = " ".join(str(o.get("how_measured") or "").split())
            if how:
                outcomes[f"{title}|{o.get('outcome_id')}"] = {"how": how}
    (folder / "descriptions.json").write_text(json.dumps({"tasks": tasks, "outcomes": outcomes}, ensure_ascii=False), encoding="utf-8")
    return len(tasks), len(outcomes), missing


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--release", help="release folder (default: dashboard/data/<config.release>)")
    a = ap.parse_args()
    folder = Path(a.release) if a.release else DATA / json.loads((DATA / "config.json").read_text())["release"]
    t, o, m = add(folder)
    print(f"descriptions.json: {t} tasks, {o} outcomes" + (f"; {m} papers without a pass-2 file" if m else "") + f" -> {folder / 'descriptions.json'}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
