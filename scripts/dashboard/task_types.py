#!/usr/bin/env python3
"""The task types and labels of team_notes/task_labels.md (26 Nov 2026) for the dashboard, as a sidecar of the release:
dashboard/data/<release>/task_types.json. The analysis page reads it at load time and puts each task's new label in
place of the release's (load.js), so the page shows the new labels before the next release is cut.

    python3 -m scripts.dashboard.task_types                    # from labeling/split/<rid>/task_labels.json (the current prompt only)
    python3 -m scripts.dashboard.task_types --from DIR         # from DIR/<rid>.json (a trial run's output), for a preview

A task's entry is {entry_type, task_label, components, settled_by}: a single task carries one label; a bundle or general work
no label but the labels of its parts; an entry that is no task neither. Papers without a current label file are listed as
pending and keep the release's label on the page.
"""
import argparse
import json
import sys
from pathlib import Path

if __package__ in (None, ""):
    sys.path.insert(0, str(Path(__file__).resolve().parents[2]))
    __package__ = "scripts.dashboard"

from ..extraction import taxonomy as T  # noqa: E402
from ..extraction import task_label as L  # noqa: E402
from ..paths import ROOT  # noqa: E402

SPLIT = ROOT / "labeling" / "split"


def build(src=None):
    cfg = json.loads((ROOT / "dashboard" / "data" / "config.json").read_text())
    rel = cfg["release"]; out = ROOT / "dashboard" / "data" / rel
    rids = sorted(json.loads((out / "studies.json").read_text())["studies"])
    tasks, pending, prompt = {}, [], L.phash()
    for rid in rids:
        f = (Path(src) / f"{rid}.json") if src else (SPLIT / rid / "task_labels.json")
        if not f.exists():
            pending.append(rid); continue
        d = json.loads(f.read_text(encoding="utf-8"))
        if d.get("prompt") != prompt:
            pending.append(rid); continue
        ef = SPLIT / rid / "estimands.json"
        desc = {t["task_id"]: t for t in (json.loads(ef.read_text(encoding="utf-8")).get("tasks") or [])} if ef.exists() else {}
        for tid, r in d["tasks"].items():
            # the reason of a run that gave the adopted answer (the card, not one quote, decides the label)
            key = (r.get("entry_type"), r.get("adopted"))
            why = next((a.get("reason") for a in (r.get("runs") or {}).values() if (a.get("entry_type"), (a.get("task_label") or "").strip() or None) == key), "")
            tasks[f"{rid}|{tid}"] = {"entry_type": r.get("entry_type"), "task_label": r.get("adopted"), "components": r.get("components") or [],
                                     "proposed": r.get("proposed") or "", "settled_by": r.get("settled_by"), "reason": why or "",
                                     "description": (desc.get(tid) or {}).get("description") or "", "sample": (desc.get(tid) or {}).get("sample") or ""}
    obj = {"note": "task types and labels of team_notes/task_labels.md (26 Nov 2026), from scripts/extraction/task_label.py; outside the release",
           "prompt": prompt, "model": None, "task_types": list(T.TASK_TYPES),
           "labels": {o["code"]: o["label"] for o in T.TASK_LABELS},
           "entry_types": {o["code"]: o["label"] for o in T.ENTRY_TYPES},
           "papers": len(rids) - len(pending), "pending": pending, "tasks": tasks}
    (out / "task_types.json").write_text(json.dumps(obj, indent=1, ensure_ascii=False), encoding="utf-8")
    print(f"task_types.json: {len(tasks)} tasks of {len(rids) - len(pending)} papers; {len(pending)} papers pending -> {(out / 'task_types.json').relative_to(ROOT)}")


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--from", dest="src")
    build(ap.parse_args().src)
    return 0


if __name__ == "__main__":
    sys.exit(main())
