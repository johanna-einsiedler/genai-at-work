"""The extracted record of a paper, whichever extractor produced it: the four-pass record under labeling/split/
(preferred) or the older one-shot record under labeling/model/. Every reader of records goes through here.

    from scripts.extraction.records import load_record, all_records, SPLIT, MODEL_DIR
"""
import json
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
SPLIT = ROOT / "labeling" / "split"
MODEL_DIR = ROOT / "labeling" / "model"


def record_path(rid, run=None):
    """The record file of a paper; with run, that run's record under labeling/split/<rid>/runs/<run>/."""
    if run:
        return SPLIT / rid / "runs" / run / "record.json"
    p = SPLIT / rid / "record.json"
    return p if p.exists() else MODEL_DIR / f"{rid}.json"


def load_record(rid, run=None):
    """The model file ({record_id, status, record, quotes, issues, …}) or None."""
    p = record_path(rid, run)
    if not p.exists():
        return None
    return json.loads(p.read_text(encoding="utf-8"))


def all_records(status="done"):
    """{rid: model file} over both folders, the split record winning; only those with the given status."""
    out = {}
    for f in sorted(MODEL_DIR.glob("*.json")):
        d = json.loads(f.read_text(encoding="utf-8"))
        if d.get("status", "done") == status or status is None:
            out[d.get("record_id") or f.stem] = d
    for d in sorted(SPLIT.iterdir()):
        f = d / "record.json"
        if f.exists():
            m = json.loads(f.read_text(encoding="utf-8"))
            if m.get("status", "done") == status or status is None:
                out[m.get("record_id") or d.name] = m
    return out


def runs_of(rid):
    """The tags of the extra runs of a paper."""
    d = SPLIT / rid / "runs"
    return sorted(x.name for x in d.iterdir() if (x / "record.json").exists()) if d.exists() else []
