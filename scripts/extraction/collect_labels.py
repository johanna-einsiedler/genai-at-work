#!/usr/bin/env python3
"""Gather the coders' labels for the evaluation: one row per cell per coder next to the
model's value, the change events, and the row alignment (rows added or deleted by a coder).

    python3 -m scripts.extraction.collect_labels

Reads search/extraction/corrections/<rid>.<coder>.json (pull.py), model/<rid>.json and
sampling_frame.csv; writes results/extraction/human_cells.csv, events.csv, row_alignment.csv
and papers_labelled.csv. results/extraction/compare.py computes the tables from these.
"""

import csv
import json
import sys
from pathlib import Path

if __package__ in (None, ""):
    sys.path.insert(0, str(Path(__file__).resolve().parents[2]))
    __package__ = "scripts.extraction"

from ..screening.common import read_csv  # noqa: E402
from . import taxonomy as T  # noqa: E402
from .extract import load_model  # noqa: E402
from .merge import cells_of  # noqa: E402
from .pull import CORRECTIONS, plain  # noqa: E402
from .sampling_frame import FRAME  # noqa: E402

OUT = T.ROOT / "results" / "extraction"


def _cell(x):
    if x is None:
        return ""
    if isinstance(x, bool):
        return int(x)
    if isinstance(x, (list, dict)):
        return json.dumps(x, ensure_ascii=False)
    return x


def write(path, rows, cols):
    with path.open("w", newline="", encoding="utf-8") as f:
        w = csv.DictWriter(f, fieldnames=cols, extrasaction="ignore")
        w.writeheader()
        for r in rows:
            w.writerow({k: _cell(r.get(k)) for k in cols})


def main() -> int:
    OUT.mkdir(parents=True, exist_ok=True)
    frame = {r["record_id"]: r for r in read_csv(FRAME)} if FRAME.exists() else {}
    cells, events, align, papers = [], [], [], []
    for p in sorted(CORRECTIONS.glob("*.json")):
        c = json.loads(p.read_text(encoding="utf-8"))
        rid, coder = c["record_id"], c["coder"]
        m = load_model(rid)
        if not m:
            continue
        fr = frame.get(rid) or {}
        base = {"record_id": rid, "coder": coder, "mode": c.get("mode"), "reviewed": int(bool(c.get("reviewed"))),
                "stratum": fr.get("stratum", ""), "pi": fr.get("pi", ""), "role": ("primary" if fr.get("primary") == coder else
                                                                               "second" if fr.get("second") == coder else "other")}
        papers.append({**base, "n_changed": c.get("n_changed"), "n_filled": c.get("n_filled"), "n_added": len(c.get("added") or []),
                       "n_deleted": len(c.get("deleted") or []), "study_read": int(bool(c.get("study_read"))), "export": c.get("export")})
        changed = {d["path"]: d for d in c.get("diffs") or []}
        mp = plain(m["record"])
        for path, field, level, val in cells_of(mp, rid):
            d = changed.get(path)
            v = T.field(field, level)
            cells.append({**base, "path": path, "field": field, "level": level, "type": v["type"], "open": int(v["open"]),
                          "filled": v["filled"], "model_value": val, "human_value": d["human"] if d else val,
                          "changed": int(bool(d and d["kind"] == "changed")), "filled_by_coder": int(bool(d and d["kind"] == "filled")),
                          "proposed": (d or {}).get("proposed")})
        for d in c.get("diffs") or []:
            events.append({**base, **{k: d.get(k) for k in ("path", "field", "level", "kind", "model", "human", "proposed", "editor", "at")}})
        for x in c.get("added") or []:
            align.append({**base, "what": "added", "level": x["level"], "task_id": x.get("task_id"), "path": x["path"],
                          "node": x["node"]})
        for x in c.get("deleted") or []:
            align.append({**base, "what": "deleted", "level": x["level"], "task_id": x.get("task_id"), "path": x["path"],
                          "node": x["node"]})
    write(OUT / "human_cells.csv", cells, ["record_id", "coder", "mode", "reviewed", "stratum", "pi", "role", "path", "field", "level",
                                            "type", "open", "filled", "model_value", "human_value", "changed", "filled_by_coder", "proposed"])
    write(OUT / "events.csv", events, ["record_id", "coder", "mode", "stratum", "path", "field", "level", "kind", "model", "human", "proposed", "editor", "at"])
    write(OUT / "row_alignment.csv", align, ["record_id", "coder", "mode", "stratum", "what", "level", "task_id", "path", "node"])
    write(OUT / "papers_labelled.csv", papers, ["record_id", "coder", "mode", "reviewed", "stratum", "pi", "role", "n_changed", "n_filled",
                                                 "n_added", "n_deleted", "study_read", "export"])
    print(f"{len(papers)} (paper, coder) pairs, {len(cells)} cells, {len(events)} events, {len(align)} row changes -> {OUT.relative_to(T.ROOT)}/")
    return 0


if __name__ == "__main__":
    sys.exit(main())
