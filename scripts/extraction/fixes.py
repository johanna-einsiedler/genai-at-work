#!/usr/bin/env python3
"""Hand corrections to the model's split records, kept as records themselves: labeling/split/fixes.jsonl, one JSON
object per line, applied to labeling/split/<rid>/record.json by this script (idempotent; every applied fix leaves a
note in the row's result_notes) and read by headlines.py for the units that get no headline.

    python3 -m scripts.extraction.fixes --apply [--rid RID]      # apply the row fixes to the records
    python3 -m scripts.extraction.fixes --status                 # list the fixes and whether each is applied

Three kinds of line:
  {"kind": "arm", "rid", "arm", ["task"], "set": {field: value, …}, "quote", "page", "why", "by", "at"}
      sets the fields of one arm (in every task that has it, or in `task` alone): what a design pass got wrong about who
      had the AI. `quote` and `page` are the passage that says so, checked against the text layer and stored as the
      evidence of every field set. (1 Dec 2026: the arm of a ban study that lost the AI, coded as having it.)
  {"kind": "row", "rid", "estimate_id", "role", "set": {field: value, …}, "source", "quote", "page", "why", "by", "at"}
      sets the fields of one result row (a reference arm's mean, SD and n read from a printed table the extraction
      cited but did not transcribe; a contrast type); `quote` and `page` are the passage the values come from,
      checked against the text layer (the quote check of the screening judge) and stored as the row's evidence.
  {"kind": "unit", "rid", "task", "arm", "vs_arm", "why", "by", "at"}
      the arm pair gets no headline estimate in headlines.py (a comparison that is not an effect of the AI: two
      countries' arms, high against low usage within the treated, a subgroup-only variant contrast); its rows stay.

A re-extraction overwrites the records: run --apply again afterwards. The user, 24 Nov 2026.
"""

import argparse
import json
import sys
from pathlib import Path

if __package__ in (None, ""):
    sys.path.insert(0, str(Path(__file__).resolve().parents[2]))
    __package__ = "scripts.extraction"

from ..paths import ROOT  # noqa: E402
from ..screening.fulltext_judge import load_text, raw_pages  # noqa: E402

SPLIT = ROOT / "labeling" / "split"
FIXES = SPLIT / "fixes.jsonl"


def load(rid=None):
    if not FIXES.exists():
        return []
    out = [json.loads(l) for l in FIXES.read_text(encoding="utf-8").splitlines() if l.strip() and not l.startswith("#")]
    return [f for f in out if rid is None or f.get("rid") == rid]


def unit_overrides(rid):
    """{(task, arm, vs_arm): why} for one record."""
    return {(f["task"], f["arm"], f["vs_arm"]): f.get("why") or "" for f in load(rid) if f.get("kind") == "unit"}


def marker(f):
    return f"[fix {f.get('at', '')}: {f.get('why', '')}]"


def apply_row(rec, f, pages, rpages):
    """Returns 'applied', 'already' or 'no such row'."""
    from .split import check_passage
    for t in rec.get("tasks") or []:
        for r in t.get("results") or []:
            if r.get("estimate_id") != f["estimate_id"] or r.get("role") != f.get("role", r.get("role")):
                continue
            notes = str(r.get("result_notes") or "")
            if marker(f) in notes:
                return "already"
            for k, v in (f.get("set") or {}).items():
                cur = r.get(k)
                r[k] = {**cur, "value": v} if isinstance(cur, dict) and "value" in cur else v
            if f.get("quote"):
                obj = check_passage({"quote": f["quote"], "page": f.get("page")}, pages, rpages)
                r["stats_quote"], r["stats_page"] = obj["quote"], obj["page"]
                r["_quote_parts"] = [[obj["quote"], obj["page"]]]
                r["_fix_check"] = obj["check"]
            if f.get("source"):
                r["source"] = f["source"]
            r["result_notes"] = (notes + " " if notes else "") + marker(f)
            return "applied"
    return "no such row"


def apply_arm(rec, f, pages, rpages):
    """Returns 'applied', 'already' or 'no such arm'."""
    from .split import check_passage
    val = lambda x: x.get("value") if isinstance(x, dict) and "value" in x else x
    obj = check_passage({"quote": f["quote"], "page": f.get("page")}, pages, rpages) if f.get("quote") else None
    st = "no such arm"
    for t in rec.get("tasks") or []:
        if f.get("task") and val(t.get("task_id")) != f["task"]:
            continue
        for a in t.get("arms") or []:
            if val(a.get("arm_id")) != f["arm"]:
                continue
            if marker(f) in (a.get("_fixes") or []):
                st = "already" if st != "applied" else st
                continue
            for k, v in (f.get("set") or {}).items():
                cur = a.get(k)
                cell = {**cur, "value": v} if isinstance(cur, dict) and "value" in cur else v
                if obj and isinstance(cell, dict):                  # the passage the correction rests on, in place of the pass's
                    cell.update({"quote": obj["quote"], "page": obj["page"], "_check": obj["check"]})
                a[k] = cell
            a["_fixes"] = (a.get("_fixes") or []) + [marker(f)]
            st = "applied"
    return st + (f" quote {obj['check']}" if obj and st == "applied" else "")


def apply(rid=None):
    by_rid = {}
    for f in load(rid):
        if f.get("kind") in ("row", "arm"):
            by_rid.setdefault(f["rid"], []).append(f)
    for r, fixes in by_rid.items():
        p = SPLIT / r / "record.json"
        if not p.exists():
            print(f"{r}: no record"); continue
        doc = json.loads(p.read_text(encoding="utf-8"))
        rec = doc.get("record") or doc
        _, pages = load_text(r)
        _, rpages = raw_pages(r)
        done = []
        for f in fixes:
            if f.get("kind") == "arm":
                st = apply_arm(rec, f, pages, rpages)
                done.append(st.split()[0])
                print(f"  {r} arm {f['arm']:10} {st}  {json.dumps(f.get('set'))}")
                continue
            st = apply_row(rec, f, pages, rpages)
            done.append(st)
            chk = ""
            if st == "applied" and f.get("quote"):
                row = next(x for t in rec["tasks"] for x in t["results"] if x.get("estimate_id") == f["estimate_id"] and x.get("role") == f.get("role"))
                chk = f" quote {row.get('_fix_check')}"
            print(f"  {r} {f['estimate_id']:14} {f.get('role', ''):10} {st}{chk}  {json.dumps(f.get('set'))}")
        if "applied" in done:
            p.write_text(json.dumps(doc, indent=1, ensure_ascii=False), encoding="utf-8")
    units = [f for f in load(rid) if f.get("kind") == "unit"]
    if units:
        print(f"{len(units)} unit override(s) for headlines.py: " + ", ".join(f"{f['rid'][:6]} {f['task']} {f['arm']} vs {f['vs_arm']}" for f in units))


def status():
    for f in load():
        if f.get("kind") in ("row", "arm"):
            p = SPLIT / f["rid"] / "record.json"
            applied = p.exists() and json.dumps(marker(f), ensure_ascii=False)[1:-1] in p.read_text(encoding="utf-8")
            what = f"arm {f['arm']}" if f["kind"] == "arm" else f"{f['estimate_id']:14} {f.get('role', ''):10}"
            print(f"{f['kind']:4} {f['rid']} {what} {'applied' if applied else 'pending'}  {f.get('why', '')[:80]}")
        else:
            print(f"unit {f['rid']} {f['task']} {f['arm']} vs {f['vs_arm']}  {f.get('why', '')[:80]}")


def main() -> int:
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--apply", action="store_true")
    ap.add_argument("--status", action="store_true")
    ap.add_argument("--rid")
    a = ap.parse_args()
    if a.apply:
        apply(a.rid)
    elif a.status:
        status()
    else:
        ap.error("--apply or --status")
    return 0


if __name__ == "__main__":
    sys.exit(main())
