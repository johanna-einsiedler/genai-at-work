#!/usr/bin/env python3
"""The task types and labels of team_notes/task_labels.md (26 Nov 2026) for the dashboard, as a sidecar of the release:
dashboard/data/<release>/task_types.json. The analysis page reads it at load time and puts each task's new label in
place of the release's (load.js), so the page shows the new labels before the next release is cut.

    python3 -m scripts.dashboard.task_types                    # from labeling/split/<rid>/task_labels.json (the current prompt only)
    python3 -m scripts.dashboard.task_types --from DIR         # from DIR/<rid>.json (a trial run's output), for a preview

A task's entry is {entry_type, task_label, components, settled_by}: a single task carries one label; a bundle or general work
no label but the labels of its parts; an entry that is no task neither. A pooled entry carries `counts_for`, the kinds of
outcome (finding types) for which the paper has no estimate at the level of a task: for those its estimates count, as a
bundle of the paper's tasks (the user, 1 Dec 2026); estimates.py and js/load.js read the list. Papers without a current label file are listed as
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
from ..extraction.task_card import OUT as CARDS  # noqa: E402
from ..paths import ROOT  # noqa: E402

SPLIT = ROOT / "labeling" / "split"


def _v(x):
    return x.get("value") if isinstance(x, dict) else x


QUOTE_FIELDS = ("task_label", "knowledge_education", "goal_path_specification", "interdependence", "resources_context", "soc_major_group", "task_structure", "task_embodiment")


def quotes_of(es_task, rec_task, card):
    """Every passage the task carries, each with what it was read for: the estimands pass's sentence for the task, the design
    pass's quote behind each task field, the neutral card's verified passages. The same passage once, with its uses joined."""
    out, seen = [], {}
    def add(text, page, use):
        text = " ".join(str(text or "").split())
        if not text:
            return
        k = text.lower()[:160]
        if k in seen:
            if use not in seen[k]["for"]:
                seen[k]["for"].append(use)
            return
        seen[k] = {"text": text, "page": page, "for": [use]}; out.append(seen[k])
    add(es_task.get("quote"), es_task.get("page"), "the task, as the estimands pass read it")
    for f in QUOTE_FIELDS:
        c = rec_task.get(f)
        if isinstance(c, dict) and c.get("quote"):
            add(c["quote"], c.get("page"), T.field(f, "task")["label"].replace(" (evidence)", "").lower())
    for p in card.get("passages") or []:
        add(p.get("text"), p.get("page"), "the neutral card")
    return out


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
        rf = SPLIT / rid / "record.json"
        rtasks = {_v(t.get("task_id")): t for t in (json.loads(rf.read_text(encoding="utf-8")).get("record") or {}).get("tasks") or []} if rf.exists() else {}
        cf = CARDS / f"{rid}.json"
        ccards = {c["task_id"]: c for c in (json.loads(cf.read_text(encoding="utf-8")).get("cards") or [])} if cf.exists() else {}
        # a pooled entry (the paper's results over all its tasks together) is no task of its own, so its estimates stay out
        # where the tasks carry theirs. Where a paper has no task-level estimate of a kind of outcome, the pooled entry is the
        # only place that kind lives, and it counts there, as a bundle of the paper's tasks (the user, 1 Dec 2026).
        kinds = {}
        for tid, t in rtasks.items():
            kinds[tid] = {str(_v(x.get("finding_type")) or _v(x.get("outcome_class")) or "other") for x in t.get("results") or [] if _v(x.get("vs_arm"))}
        work = set(T.TASK_TYPES)
        at_task_level = set().union(*[kinds.get(tid, set()) for tid, r in d["tasks"].items() if r.get("entry_type") in work]) if d["tasks"] else set()
        parts = sorted({r.get("adopted") for r in d["tasks"].values() if r.get("entry_type") in work and r.get("adopted")}
                       | {c for r in d["tasks"].values() if r.get("entry_type") in work for c in (r.get("components") or [])})
        for tid, r in d["tasks"].items():
            # the reason of a run that gave the adopted answer (the card, not one quote, decides the label)
            key = (r.get("entry_type"), r.get("adopted"))
            why = next((a.get("reason") for a in (r.get("runs") or {}).values() if (a.get("entry_type"), (a.get("task_label") or "").strip() or None) == key), "")
            tasks[f"{rid}|{tid}"] = {"entry_type": r.get("entry_type"), "task_label": r.get("adopted"), "components": r.get("components") or [],
                                     "proposed": r.get("proposed") or "", "settled_by": r.get("settled_by"), "reason": why or "",
                                     "description": (desc.get(tid) or {}).get("description") or "", "sample": (desc.get(tid) or {}).get("sample") or "",
                                     "quotes": quotes_of(desc.get(tid) or {}, rtasks.get(tid) or {}, ccards.get(tid) or {})}
            if r.get("entry_type") == "pooled":
                only_here = sorted(kinds.get(tid, set()) - at_task_level)
                if only_here:
                    tasks[f"{rid}|{tid}"].update({"counts_for": only_here, "components": tasks[f"{rid}|{tid}"]["components"] or parts})
    obj = {"note": "task types and labels of team_notes/task_labels.md (26 Nov 2026), from scripts/extraction/task_label.py; outside the release",
           "prompt": prompt, "model": None, "task_types": list(T.TASK_TYPES),
           "labels": {o["code"]: o["label"] for o in T.TASK_LABELS},
           "entry_types": {o["code"]: o["label"] for o in T.ENTRY_TYPES},
           "papers": len(rids) - len(pending), "pending": pending, "tasks": tasks}
    (out / "task_types.json").write_text(json.dumps(obj, indent=1, ensure_ascii=False), encoding="utf-8")
    counted = [k for k, t in tasks.items() if t.get("counts_for")]
    print(f"task_types.json: {len(tasks)} tasks of {len(rids) - len(pending)} papers; {len(pending)} papers pending; {len(counted)} pooled entries of "
          f"{len({k.split('|')[0] for k in counted})} papers count for a kind of outcome no task of the paper has -> {(out / 'task_types.json').relative_to(ROOT)}")


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--from", dest="src")
    build(ap.parse_args().src)
    return 0


if __name__ == "__main__":
    sys.exit(main())
