#!/usr/bin/env python3
"""Carry the coders' corrections across a change of the taxonomy schema.

    python3 -m scripts.extraction.migrations --status
    python3 -m scripts.extraction.migrations --apply

A correction file (pull.py) records the schema hash it was made under. When a field is
renamed or moved, RENAMES maps (level, old field) -> new field; a correction whose path
cannot be mapped goes to corrections/_orphaned.csv and the paper is marked for re-review in
corrections/_re_review.csv (merge.py and the dashboard read the mark). A paper is also marked
when a corrected cell's new model value differs from both the old model value and the coder's
value (the prompt changed what the model says there): the coder has to look again.
"""

import argparse
import csv
import json
import sys
from pathlib import Path

if __package__ in (None, ""):
    sys.path.insert(0, str(Path(__file__).resolve().parents[2]))
    __package__ = "scripts.extraction"

from . import taxonomy as T  # noqa: E402
from .checks import value_of  # noqa: E402
from .extract import load_model  # noqa: E402
from .pull import CORRECTIONS, plain  # noqa: E402

RENAMES = {("result", "arm_id"): "arm", ("result", "vs_arm_id"): "vs_arm"}   # history of field renames
ORPHANED = CORRECTIONS / "_orphaned.csv"
RE_REVIEW = CORRECTIONS / "_re_review.csv"
KNOWN = {(v["level"], v["field"]) for v in T.VARIABLES}


def level_of(path):
    if path.startswith("study"):
        return "study"
    if ".results[" in path:
        return "result"
    if ".arms[" in path:
        return "arm"
    return "task"


def migrate_file(c):
    """Rename fields in the diffs and the human record; return (changed, orphaned diffs)."""
    orphaned, changed = [], 0
    for d in c.get("diffs") or []:
        lvl, f = d.get("level") or level_of(d["path"]), d["field"]
        if (lvl, f) in KNOWN:
            continue
        new = RENAMES.get((lvl, f))
        if new:
            d["field"] = new
            d["path"] = d["path"].rsplit(".", 1)[0] + "." + new
            changed += 1
        else:
            orphaned.append(d)
    keep = [d for d in c.get("diffs") or [] if d not in orphaned]
    c["diffs"] = keep

    def rename(node, lvl):
        for (l, old), new in RENAMES.items():
            if l == lvl and old in node:
                node[new] = node.pop(old)
    h = c.get("human") or {}
    if h.get("study"):
        rename(h["study"], "study")
    for t in h.get("tasks") or []:
        rename(t, "task")
        for a in t.get("arms") or []:
            rename(a, "arm")
        for r in t.get("results") or []:
            rename(r, "result")
    c["schema_hash"] = T.schema_hash()
    return changed, orphaned


def drift(c):
    """Corrected cells whose current model value differs from both the value the coder saw and
    the coder's value."""
    m = load_model(c["record_id"])
    if not m:
        return []
    mp = plain(m["record"])
    out = []
    for d in c.get("diffs") or []:
        node = mp
        try:
            for seg in d["path"].replace("]", "").replace("[", ".").split("."):
                node = node[int(seg)] if seg.isdigit() else node[seg]
        except (KeyError, IndexError, TypeError):
            continue
        if node != d.get("model") and node != d.get("human") and str(node) != str(d.get("model")):
            out.append({"path": d["path"], "old_model": d.get("model"), "human": d.get("human"), "new_model": node})
    return out


def main() -> int:
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--apply", action="store_true")
    ap.add_argument("--status", action="store_true")
    a = ap.parse_args()
    files = sorted(p for p in CORRECTIONS.glob("*.json") if not p.name.startswith("_"))
    stale = []
    for p in files:
        c = json.loads(p.read_text(encoding="utf-8"))
        if c.get("schema_hash") != T.schema_hash():
            stale.append((p, c))
    print(f"{len(files)} correction files, {len(stale)} made under another schema (current {T.schema_hash()})")
    if not a.apply:
        return 0
    orphans, marks = [], []
    for p, c in stale:
        changed, orphaned = migrate_file(c)
        for d in orphaned:
            orphans.append({"record_id": c["record_id"], "coder": c["coder"], "path": d["path"], "field": d["field"],
                            "model": d.get("model"), "human": d.get("human")})
        if orphaned:
            marks.append({"record_id": c["record_id"], "coder": c["coder"], "why": f"{len(orphaned)} corrections could not be carried over"})
        p.write_text(json.dumps(c, indent=1, ensure_ascii=False), encoding="utf-8")
        print(f"   {p.name}: {changed} renamed, {len(orphaned)} orphaned")
    for p in files:
        c = json.loads(p.read_text(encoding="utf-8"))
        dr = drift(c)
        if dr:
            marks.append({"record_id": c["record_id"], "coder": c["coder"], "why": f"{len(dr)} corrected cells where the model now says something else"})
    if orphans:
        with ORPHANED.open("w", newline="", encoding="utf-8") as f:
            w = csv.DictWriter(f, fieldnames=["record_id", "coder", "path", "field", "model", "human"])
            w.writeheader()
            w.writerows(orphans)
    with RE_REVIEW.open("w", newline="", encoding="utf-8") as f:
        w = csv.DictWriter(f, fieldnames=["record_id", "coder", "why"])
        w.writeheader()
        w.writerows(marks)
    print(f"{len(orphans)} orphaned corrections, {len(marks)} papers marked for re-review -> {RE_REVIEW.relative_to(T.ROOT)}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
