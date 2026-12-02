#!/usr/bin/env python3
"""Whether a study is published in a peer-reviewed venue, as a study field of the release (the user, 30 Nov 2026).

    python3 -m scripts.dashboard.peer_reviewed [--release DIR]

Writes fields.peer_reviewed = {"value": "yes" | "no", "venue": the venue it rests on} for every study of
dashboard/data/<release>/studies.json, from the pool record's venues and document types (scripts/extraction/merge.py
peer_reviewed): yes for a journal article or a conference paper, no for a preprint, a working paper, a report or a thesis.
It is what the bibliographic databases held at the search, so a working paper published since counts as not reviewed until
the pool is updated. A journal on the pool's list of questionable publishers counts as a journal here: the page says
where a study appeared, not what the journal is worth. The page reads the field for the comparison "peer reviewed vs
not peer reviewed" and the sample chart of the same name (js/calc/corpus.js valueOf.peer_reviewed).
"""
import argparse
import json
import sys
from collections import Counter
from pathlib import Path

if __package__ in (None, ""):
    sys.path.insert(0, str(Path(__file__).resolve().parents[2]))
    __package__ = "scripts.dashboard"

from ..extraction.merge import _reviewed_venue, peer_reviewed  # noqa: E402
from ..paths import ROOT  # noqa: E402

DATA = ROOT / "dashboard" / "data"


def add(folder):
    folder = Path(folder)
    f = folder / "studies.json"
    d = json.loads(f.read_text(encoding="utf-8"))
    pool = {}
    for line in (ROOT / "data" / "abstracts" / "pool.jsonl").open(encoding="utf-8"):
        r = json.loads(line)
        if r["record_id"] in d["studies"]:
            pool[r["record_id"]] = r
    n = Counter()
    for rid, s in d["studies"].items():
        e = pool.get(rid)
        v = peer_reviewed(e) if e else None
        value = None if v is None else "yes" if v in ("yes", "predatory_journal") else "no"
        venue = next((x for x in ([e.get("venue")] + list(e.get("venues") or []) if e else []) if x and (_reviewed_venue(x) if value == "yes" else True)), None)
        s.setdefault("fields", {})["peer_reviewed"] = {"value": value, "venue": venue}
        n[value] += 1
    f.write_text(json.dumps(d, indent=1, ensure_ascii=False), encoding="utf-8")
    return dict(n)


def main() -> int:
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--release")
    a = ap.parse_args()
    folder = Path(a.release) if a.release else DATA / json.loads((DATA / "config.json").read_text())["release"]
    print(f"peer_reviewed -> {folder / 'studies.json'}: {add(folder)}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
