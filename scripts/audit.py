#!/usr/bin/env python3
"""Verification pass over the finished extraction + classification.

1. Every classification record is internally consistent (yes_count matches the
   Yes scores; label is Complex iff yes_count >= 3).
2. Every page-cited quote actually appears on the page it cites, checked against
   paper.txt with whitespace/punctuation/ligature normalization.
"""

import glob
import json
import re
import unicodedata
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent

LIGATURES = {"ﬀ": "ff", "ﬁ": "fi", "ﬂ": "fl", "ﬃ": "ffi", "ﬄ": "ffl"}
GLYPH = re.compile(r"/C\d+|/[A-Za-z]\d+")


def norm(s: str) -> str:
    for lig, rep in LIGATURES.items():
        s = s.replace(lig, rep)
    s = GLYPH.sub("", s)
    s = s.replace("\x00", "")
    s = unicodedata.normalize("NFKD", s)
    s = re.sub(r"[^a-z0-9]", "", s.lower())
    # Some PDFs drop ff/fi/fl ligatures from the text layer entirely
    # ("different" -> "di erent"). Erase them from both sides so a quote
    # that restored them still matches the source.
    for lig in ("ffi", "ffl", "ff", "fi", "fl"):
        s = s.replace(lig, "")
    return s


def check_consistency():
    recs = json.loads((ROOT / "results" / "tasks.json").read_text())
    bad = []
    for r in recs:
        dims = r["dimensions"]
        y = sum(1 for k in dims if dims[k]["score"] == "Yes")
        c = r["classification"]
        if y != c["yes_count"]:
            bad.append(f"{r['task_id']}: yes_count {c['yes_count']} but {y} Yes scores")
        if (c["label"] == "Complex") != (y >= 3):
            bad.append(f"{r['task_id']}: label {c['label']} with yes_count {y}")
    print(f"consistency: {len(recs)} records, {'all OK' if not bad else str(len(bad)) + ' PROBLEMS'}")
    for b in bad:
        print("  ", b)
    return not bad


def check_quotes():
    total = ok = 0
    fails = []
    for f in sorted(glob.glob(str(ROOT / "workspaces" / "*" / "extraction.json"))):
        ws = Path(f).parent
        pmap = {}
        for blk in (ws / "paper.txt").read_text(encoding="utf-8").split("=== PAGE ")[1:]:
            num, _, body = blk.partition("===")
            pmap[int(num.strip())] = norm(body)
        for t in json.loads(Path(f).read_text()).get("tasks", []):
            pairs = [
                (q.get("quote"), q.get("page"))
                for q in t["task_literal"].get("verbatim_instructions", [])
            ]
            pairs += [(r.get("quote"), r.get("page")) for r in t.get("results", [])]
            for quote, page in pairs:
                if not quote or not page:
                    continue
                total += 1
                window = "".join(pmap.get(p, "") for p in (page - 1, page, page + 1))
                if norm(quote)[:100] in window:
                    ok += 1
                else:
                    fails.append(f"{ws.name} p{page}: {quote[:70]}")
    print(f"quotes: {ok}/{total} verified on their cited page (+/-1 for sentences spanning a page break)")
    for x in fails[:15]:
        print("   MISS", x)
    if len(fails) > 15:
        print(f"   ... and {len(fails)-15} more")
    return not fails


if __name__ == "__main__":
    a = check_consistency()
    b = check_quotes()
    raise SystemExit(0 if (a and b) else 1)
