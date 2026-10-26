#!/usr/bin/env python3
"""Verification pass over the extraction + classification output.

1. Every classification record is internally consistent (yes_count matches the
   Yes scores; label is Complex iff yes_count >= 3).
2. Every page-cited quote actually appears on the page it cites, checked against
   paper.txt with whitespace/punctuation/ligature normalization.

Tolerates a partially processed corpus: workspaces missing paper.txt or with
malformed records are reported as skips/problems, never crashes. That matters
because the whole point of batching is being able to audit a run in progress.

    python3 scripts/audit.py                      # human-readable
    python3 scripts/audit.py --json results/audit.json
"""

import argparse
import glob
import json
import sys
from pathlib import Path

from textnorm import norm, page_map

import sys
sys.path.insert(0, str(Path(__file__).resolve().parent.parent))
from scripts.paths import LABELING_ARCHIVE  # noqa: E402
ROOT = LABELING_ARCHIVE
DIMS = (
    "knowledge_education",
    "goal_path_specification",
    "interdependence",
    "resources_context",
)


def check_consistency():
    """Recompute yes_count and label from the scores; report any that disagree."""
    path = ROOT / "results" / "tasks.json"
    if not path.exists():
        return {"n_records": 0, "problems": ["results/tasks.json not found — run aggregate.py"]}
    try:
        recs = json.loads(path.read_text())
    except json.JSONDecodeError as e:
        return {"n_records": 0, "problems": [f"results/tasks.json is unparseable: {e}"]}

    bad = []
    for r in recs:
        tid = r.get("task_id", "<no task_id>")
        dims = r.get("dimensions")
        c = r.get("classification")
        if not isinstance(dims, dict) or not isinstance(c, dict):
            bad.append(f"{tid}: missing dimensions or classification block")
            continue
        missing = [k for k in DIMS if k not in dims]
        if missing:
            bad.append(f"{tid}: missing dimension(s) {', '.join(missing)}")
            continue
        y = sum(1 for k in DIMS if (dims[k] or {}).get("score") == "Yes")
        if y != c.get("yes_count"):
            bad.append(f"{tid}: yes_count {c.get('yes_count')} but {y} Yes scores")
        if (c.get("label") == "Complex") != (y >= 3):
            bad.append(f"{tid}: label {c.get('label')} with yes_count {y}")
    return {"n_records": len(recs), "problems": bad}


def check_quotes():
    """Check each page-cited quote against its cited page, +/-1 for page-break spans."""
    total = ok = 0
    fails, skipped = [], []
    for f in sorted(glob.glob(str(ROOT / "workspaces" / "*" / "extraction.json"))):
        ws = Path(f).parent
        txt = ws / "paper.txt"
        if not txt.exists():
            skipped.append(f"{ws.name}: no paper.txt")
            continue
        try:
            ext = json.loads(Path(f).read_text())
        except json.JSONDecodeError as e:
            skipped.append(f"{ws.name}: extraction.json unparseable ({e})")
            continue

        pmap = page_map(txt.read_text(encoding="utf-8", errors="replace"))
        for t in ext.get("tasks", []):
            lit = t.get("task_literal") or {}
            pairs = [
                (q.get("quote"), q.get("page"))
                for q in (lit.get("verbatim_instructions") or [])
            ]
            pairs += [(r.get("quote"), r.get("page")) for r in (t.get("results") or [])]
            for quote, page in pairs:
                if not quote or not page:
                    continue
                total += 1
                window = "".join(pmap.get(p, "") for p in (page - 1, page, page + 1))
                if norm(quote)[:100] in window:
                    ok += 1
                else:
                    fails.append(f"{ws.name} p{page}: {quote[:70]}")
    return {
        "total": total,
        "ok": ok,
        "rate": round(ok / total, 4) if total else None,
        "fails": fails,
        "skipped": skipped,
    }


def main() -> int:
    ap = argparse.ArgumentParser(description=__doc__)
    ap.add_argument("--json", metavar="PATH", help="also write structured results here")
    args = ap.parse_args()

    cons = check_consistency()
    quo = check_quotes()

    n, probs = cons["n_records"], cons["problems"]
    print(f"consistency: {n} records, {'all OK' if not probs else str(len(probs)) + ' PROBLEMS'}")
    for b in probs:
        print("  ", b)

    rate = f"{quo['rate']:.1%}" if quo["rate"] is not None else "n/a"
    print(f"quotes: {quo['ok']}/{quo['total']} ({rate}) verified on their cited page "
          f"(+/-1 for sentences spanning a page break)")
    for x in quo["fails"][:15]:
        print("   MISS", x)
    if len(quo["fails"]) > 15:
        print(f"   ... and {len(quo['fails']) - 15} more")
    for s in quo["skipped"]:
        print("   SKIP", s)

    if args.json:
        out = Path(args.json).resolve()
        out.parent.mkdir(parents=True, exist_ok=True)
        out.write_text(json.dumps({
            "consistency_ok": not probs,
            "n_records": n,
            "consistency_problems": probs,
            "quotes_total": quo["total"],
            "quotes_ok": quo["ok"],
            "quotes_rate": quo["rate"],
            "quotes_failed": quo["fails"],
            "skipped": quo["skipped"],
        }, indent=2) + "\n")
        try:
            shown = out.relative_to(ROOT)
        except ValueError:
            shown = out
        print(f"wrote {shown}")

    return 0 if (not probs and not quo["fails"]) else 1


if __name__ == "__main__":
    sys.exit(main())
