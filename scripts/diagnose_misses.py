#!/usr/bin/env python3
"""Classify each quote-verification miss: wrong page, absent entirely, or off-by-N."""

import glob
import json
import re
import unicodedata
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
LIGATURES = {"ﬀ": "ff", "ﬁ": "fi", "ﬂ": "fl", "ﬃ": "ffi", "ﬄ": "ffl"}


def norm(s):
    for lig, rep in LIGATURES.items():
        s = s.replace(lig, rep)
    return re.sub(r"[^a-z0-9]", "", unicodedata.normalize("NFKD", s).lower())


kinds = {}
for f in sorted(glob.glob(str(ROOT / "workspaces" / "*" / "extraction.json"))):
    ws = Path(f).parent
    pmap = {}
    for blk in (ws / "paper.txt").read_text(encoding="utf-8").split("=== PAGE ")[1:]:
        num, _, body = blk.partition("===")
        pmap[int(num.strip())] = norm(body)
    whole = "".join(pmap.values())
    for t in json.loads(Path(f).read_text()).get("tasks", []):
        pairs = [(q.get("quote"), q.get("page")) for q in t["task_literal"].get("verbatim_instructions", [])]
        pairs += [(r.get("quote"), r.get("page")) for r in t.get("results", [])]
        for quote, page in pairs:
            if not quote or not page:
                continue
            n = norm(quote)[:100]
            if n in pmap.get(page, ""):
                continue
            # where is it, if anywhere?
            found = [p for p, body in pmap.items() if n in body]
            if found:
                kind = f"WRONG PAGE (cited {page}, found {found})"
            elif norm(quote)[:40] in whole:
                kind = "PARTIAL — opening 40 chars present, full string not contiguous"
            elif n in whole:
                kind = "SPANS PAGES"
            else:
                kind = "ABSENT from text layer"
            kinds.setdefault(ws.name, []).append((kind, page, quote[:65]))

for ws, items in kinds.items():
    print(f"\n=== {ws} ({len(items)}) ===")
    agg = {}
    for kind, page, q in items:
        agg.setdefault(kind.split(" (")[0], []).append((kind, page, q))
    for k, v in agg.items():
        print(f"  {k}: {len(v)}")
        for kind, page, q in v[:2]:
            print(f"     p{page} | {q}")
            if "WRONG PAGE" in kind:
                print(f"        -> {kind}")
