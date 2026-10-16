#!/usr/bin/env python3
"""Apply post-hoc corrections to an adjudication export, keeping the original.

    python3 -m scripts.screening.correct_adjudication [--export <file>] [--corrections adjudication_corrections.csv]

Reads the newest adjudication export (CSV or JSON), applies every row of
adjudication_corrections.csv (record_id, field, old, new, why; `old` is checked
when given) and writes <export>_corrected.json next to it with `last_changed`
of the corrected records set to now, so that adjudicate_ui.py --collect and the
page's JSON import take the corrected values over the original. The original
export is never modified.
"""

import argparse
import csv
import json
import sys
from datetime import datetime, timezone
from pathlib import Path

if __package__ in (None, ""):
    sys.path.insert(0, str(Path(__file__).resolve().parents[2]))
    __package__ = "scripts.screening"

from .adjudicate_ui import EXPORTS  # noqa: E402
from .common import SCREEN, read_csv  # noqa: E402


def main() -> int:
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--export", help="export to correct (default: newest adjudication_* in the exports dir)")
    ap.add_argument("--corrections", default=str(SCREEN / "adjudication_corrections.csv"))
    a = ap.parse_args()
    if a.export:
        src = Path(a.export)
    else:
        cands = sorted(p for p in Path(EXPORTS).glob("adjudication_*") if "_corrected" not in p.name)
        if not cands:
            raise SystemExit("no adjudication export found")
        src = cands[-1]
    rows = read_csv(src) if src.suffix.lower() == ".csv" else json.loads(src.read_text())["records"]
    by = {r["record_id"]: dict(r) for r in rows}
    now = datetime.now(timezone.utc).isoformat(timespec="milliseconds").replace("+00:00", "Z")
    changed = set()
    for c in read_csv(a.corrections):
        r = by.get(c["record_id"])
        if not r:
            raise SystemExit(f"{c['record_id']} not in {src.name}")
        cur = r.get(c["field"]) or ""
        if cur == c["new"]:
            continue                                  # already carries the correction
        if c["old"] and cur != c["old"]:
            raise SystemExit(f"{c['record_id']}.{c['field']}: expected {c['old']!r}, found {cur!r}")
        if cur != c["new"]:
            r[c["field"]] = c["new"]
            changed.add(c["record_id"])
    for rid in changed:
        by[rid]["last_changed"] = now
        by[rid]["resolved"] = "1"
    out = src.with_name(src.stem + "_corrected.json")
    out.write_text(json.dumps({"adjudication": True, "corrected_from": src.name, "corrections": a.corrections,
                               "exported_at": now, "records": list(by.values())}, indent=1, ensure_ascii=False))
    print(f"{src.name} + {Path(a.corrections).name}: {len(changed)} records corrected -> {out.name}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
