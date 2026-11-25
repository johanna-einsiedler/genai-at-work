#!/usr/bin/env python3
"""Candidate pairs of records that may report one experiment: the duplicate check at the extraction level (the user,
25 Nov 2026; the task-label review of 24 Nov found seven such pairs by hand, with shared authors, equal samples and
matching numbers). The screening stage merges copies of a paper (identity.py: DOI, title, abstract); this one looks
at the extracted records, where a working paper and its article, or two papers on one trial, show the same people.

    python3 -m scripts.extraction.same_study_check [--min-signals 2] [--ids FILE]

Signals per pair of records (each 1 point): two or more shared author surnames; the same study sample size; two or
more arm sizes in common; two or more identical headline effect values (|value| ≥ 0.05, main rows); the same
preregistration id; the paper's own pointer (also_reported_in) naming the other; titles alike (ratio ≥ 0.55).
Pairs with --min-signals or more are listed, strongest first, with the evidence, to labeling/split/same_study_candidates.csv.
Pairs already in same_study.SAME_STUDY are marked. Nothing is merged here: the user confirms a pair into same_study.py.
"""

import argparse
import csv
import difflib
import json
import re
import sys
from itertools import combinations
from pathlib import Path

if __package__ in (None, ""):
    sys.path.insert(0, str(Path(__file__).resolve().parents[2]))
    __package__ = "scripts.extraction"

from ..paths import ROOT  # noqa: E402
from .same_study import SAME_STUDY  # noqa: E402

SPLIT = ROOT / "labeling" / "split"
POOL = ROOT / "data" / "abstracts" / "pool.jsonl"
OUT = SPLIT / "same_study_candidates.csv"

val = lambda x: x.get("value") if isinstance(x, dict) else x  # noqa: E731


def surnames(authors):
    out = set()
    for a in authors or []:
        s = str(a).strip()
        if not s:
            continue
        name = s.split(",")[0].strip() if "," in s else s.split()[-1]
        name = re.sub(r"[^A-Za-zÀ-ÿ'\-]", "", name).lower()
        if len(name) >= 3:
            out.add(name)
    return out


def norm_title(t):
    return re.sub(r"[^a-z0-9 ]", "", (t or "").lower())


def features(rid, pool):
    p = json.loads((SPLIT / rid / "record.json").read_text(encoding="utf-8"))
    rec = p.get("record") or p
    st = rec.get("study") or {}
    arms_n, effects = set(), set()
    for t in rec.get("tasks") or []:
        for a in t.get("arms") or []:
            n = val(a.get("n_arm"))
            if isinstance(n, (int, float)) and n > 0:
                arms_n.add(int(n))
        for r in t.get("results") or []:
            if r.get("role") in ("main", "treatment") or val(r.get("is_main")):
                v = val(r.get("effect_value"))
                if isinstance(v, (int, float)) and abs(v) >= 0.05:
                    effects.add(round(float(v), 3))
    e = pool.get(rid, {})
    return {"rid": rid, "title": p.get("title") or e.get("title") or "", "authors": surnames(e.get("authors")),
            "n": val(st.get("sample_size")), "arms_n": arms_n, "effects": effects,
            "prereg": (val(st.get("preregistration_id")) or "").strip().lower() or None,
            "also": (val(st.get("also_reported_in")) or "").strip().lower() or None,
            "year": str(e.get("date") or "")[:4]}


def compare(a, b):
    sig = []
    sa = a["authors"] & b["authors"]
    if len(sa) >= 2:
        sig.append(f"authors {', '.join(sorted(sa))}")
    if a["n"] and b["n"] and a["n"] == b["n"]:
        sig.append(f"sample {a['n']}")
    an = a["arms_n"] & b["arms_n"]
    if len(an) >= 2:
        sig.append(f"arm sizes {', '.join(str(x) for x in sorted(an)[:4])}")
    ef = a["effects"] & b["effects"]
    if len(ef) >= 2:
        sig.append(f"effects {', '.join(str(x) for x in sorted(ef)[:4])}")
    if a["prereg"] and a["prereg"] == b["prereg"]:
        sig.append(f"preregistration {a['prereg']}")
    for x, y in ((a, b), (b, a)):
        if x["also"] and (norm_title(y["title"])[:40] in norm_title(x["also"]) or any(s in x["also"] for s in list(y["authors"])[:2])):
            sig.append("the paper names the other"); break
    r = difflib.SequenceMatcher(None, norm_title(a["title"]), norm_title(b["title"])).ratio()
    if r >= 0.55:
        sig.append(f"titles alike ({r:.2f})")
    return sig


def main() -> int:
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--min-signals", type=int, default=2)
    ap.add_argument("--ids", help="a file of record ids (default: every record under labeling/split)")
    a = ap.parse_args()
    rids = [x for x in Path(a.ids).read_text().split() if x] if a.ids else sorted(d.name for d in SPLIT.iterdir() if (d / "record.json").exists())
    pool = {}
    for l in POOL.open(encoding="utf-8"):
        e = json.loads(l)
        if e["record_id"] in set(rids):
            pool[e["record_id"]] = e
    feats = [features(r, pool) for r in rids]
    pairs = []
    for x, y in combinations(feats, 2):
        sig = compare(x, y)
        if len(sig) >= a.min_signals:
            known = SAME_STUDY.get(x["rid"]) == y["rid"] or SAME_STUDY.get(y["rid"]) == x["rid"]
            pairs.append((len(sig), x, y, sig, known))
    pairs.sort(key=lambda p: (-p[0], p[1]["rid"]))
    with OUT.open("w", newline="", encoding="utf-8") as f:
        w = csv.writer(f); w.writerow(["record_a", "title_a", "record_b", "title_b", "signals", "evidence", "known_same_study"])
        for n, x, y, sig, known in pairs:
            w.writerow([x["rid"], x["title"][:90], y["rid"], y["title"][:90], n, "; ".join(sig), "yes" if known else ""])
    print(f"{len(feats)} records, {len(pairs)} candidate pairs with {a.min_signals}+ signals -> {OUT.relative_to(ROOT)}")
    for n, x, y, sig, known in pairs:
        print(f"  [{n}]{' (known)' if known else ''} {x['rid']} {x['title'][:48]!r} ~ {y['rid']} {y['title'][:48]!r}: {'; '.join(sig)}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
