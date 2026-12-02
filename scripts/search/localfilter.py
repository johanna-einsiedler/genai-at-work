#!/usr/bin/env python3
"""Exact local Boolean refinement and result storage, shared by every source.

Engines stem and tokenize differently, so the search is enforced here instead:
each source downloads a superset of candidates, and this one filter decides.
That gives a single filter definition for the whole review, applied the same
way whichever database a record came from.

Matching rules (also written into every output JSON):
  * case-insensitive; a term must not be embedded in a longer word
  * hyphen and whitespace are interchangeable inside a phrase
  * the final word may take a plural s/es ("AI tool" matches "AI tools");
    that is the only inflection allowed, so "developer" does not match "develop"
  * '*' in a term matches '*', '-', a space or nothing (O*NET, O-NET, O NET, ONET)
"""

import json
import re
from collections import Counter
from datetime import date, datetime, timezone
from pathlib import Path

from .render import variant_groups

ROOT = Path(__file__).resolve().parents[2]
from ..paths import SEARCH_RESULTS  # noqa: E402
OUT = SEARCH_RESULTS
MATCHING = ("exact, case-insensitive, word-bounded; hyphen and space interchangeable; "
            "optional plural s/es on the final word; '*' matches '*', '-', space or nothing")


def term_pattern(term):
    """Regex source for one term: exact, case-insensitive, word-bounded."""
    words = [w for w in re.split(r"[\s\-]+", term.strip()) if w]
    parts = []
    for i, w in enumerate(words):
        p = re.escape(w).replace(r"\*", r"[\*\s\-]?")
        if i == len(words) - 1 and w[-1:].isalpha():
            p += r"(?:s|es)?"
        parts.append(p)
    return r"(?<![A-Za-z0-9])" + r"[\s\-]+".join(parts) + r"(?![A-Za-z0-9])"


def term_regex(term):
    return re.compile(term_pattern(term), re.IGNORECASE)


def _norm_text(r):
    # `or ""`: a missing abstract must not become the literal text "None".
    t = f"{r.get('title') or ''} \n {r.get('abstract') or ''}"
    return re.sub(r"[\u2010-\u2015\u2212]", "-", t)


def _key(term):
    """Longest alphanumeric token, lowercased: a substring every match must contain."""
    toks = re.findall(r"[a-z0-9]+", term.lower())
    return max(toks, key=len) if toks else ""


def refine(records, groups, exclude=()):
    """Keep records satisfying every row; record which terms matched in each.

    Speed: each term carries a cheap literal key (its longest token) that any
    match must contain. A C-speed substring test on the lowercased text skips
    the regex for almost every term/record pair; the regex still decides.
    """
    excl = {e.lower() for e in exclude}
    rows = [[t for t in g if t.lower() not in excl] for g in groups]
    compiled = [[(t, _key(t), term_regex(t)) for t in row] for row in rows]
    kept, cumulative = [], [0] * len(rows)
    for r in records:
        text = _norm_text(r)
        low = text.lower()
        matched = {}
        for i, row in enumerate(compiled):
            hits = [t for t, k, rx in row if k in low and rx.search(text)]
            if not hits:
                break
            cumulative[i] += 1
            matched[f"row{i + 1}"] = hits
        else:
            kept.append(dict(r, matched=matched))
    return kept, cumulative, rows


def in_window(record, d1, key="date"):
    """True unless the record is dated after the window's end.

    Sources that cannot filter by day in the query (Semantic Scholar by year,
    whole-series downloads) are cut here instead, so every source shares one
    closed window. A record with only a year is kept if the year is in range;
    an undated record is kept and left to screening.
    """
    v = str(record.get(key) or "")
    if len(v) >= 10:
        return v[:10] <= str(d1)
    if len(v) >= 7 and v[:4].isdigit() and v[4] in "-/" and v[5:7].isdigit():
        return (int(v[:4]), int(v[5:7])) <= (d1.year, d1.month)      # a year and a month: kept up to the month the window ends in ("2026-11" passed a window ending 4 Oct 2026 until 30 Nov 2026)
    if len(v) >= 4 and v[:4].isdigit():
        return int(v[:4]) <= d1.year
    return True


def store(source, variant, blocks, records, broad_info, d0, d1, exclude=(),
          sort_key="date", unverified=None):
    """Refine `records` with `variant`, write the result JSON, print a summary.

    `unverified`: optional list of records that could not be checked locally
    (no abstract) but that the source's own engine matched on the full
    variant. They are kept, separately and flagged, never silently dropped.
    """
    groups = variant_groups(variant, blocks)
    kept, cumulative, used = refine(records, groups, exclude)
    kept_ids = {id(r) for r in kept}
    kept.sort(key=lambda r: r.get(sort_key) or "", reverse=True)

    term_hits = {}
    for i in range(len(groups)):
        c = Counter(t for r in kept for t in r["matched"].get(f"row{i + 1}", []))
        term_hits[f"row{i + 1}"] = dict(c.most_common())

    spec = blocks["variants"][variant]
    out = {
        "source": source,
        "variant": variant,
        "variant_label": spec["label"],
        "blocks_version": blocks["version"],
        "blocks_frozen": blocks.get("frozen", False),
        "run_at": datetime.now(timezone.utc).isoformat(timespec="seconds"),
        "window": [str(d0), str(d1)],
        "broad_query": broad_info,
        "filter": {
            "fields": "title + abstract",
            "matching": MATCHING,
            "rows": [{"row": i + 1, "block": spec["groups"][i], "terms": used[i]}
                     for i in range(len(groups))],
            "excluded_terms": sorted(exclude),
        },
        "counts": {"broad": len(records),
                   **{f"after_row{i + 1}": n for i, n in enumerate(cumulative)},
                   "final": len(kept)},
        "term_hits_in_final": term_hits,
        "records": kept,
    }
    if unverified is not None:
        out["counts"]["unverified_engine_matched"] = len(unverified)
        out["unverified_note"] = (
            "Records with no abstract from the source, whose title alone does not "
            "satisfy every row. Kept for screening, not verified by the local filter. "
            "Why each is kept is in its `engine_matched` / `unverified_reason` field.")
        out["unverified"] = unverified

    OUT.mkdir(parents=True, exist_ok=True)
    path = OUT / f"{source}_{variant}_{date.today()}.json"
    path.write_text(json.dumps(out, indent=1, ensure_ascii=False) + "\n")

    print(f"\n{variant}  ({spec['label']})")
    print(f"   broad {len(records):>8,}")
    for i, n in enumerate(cumulative):
        print(f"   + row {i + 1:<3}{n:>8,}   ({spec['groups'][i]})")
    print(f"   final {len(kept):>8,}   -> {path.relative_to(ROOT)}")
    if unverified is not None:
        print(f"   + {len(unverified):,} unverified (no abstract), kept separately")
    for i in range(len(groups)):
        top = list(term_hits[f"row{i + 1}"].items())[:5]
        if top:
            print(f"   row {i + 1} carried by: " + ", ".join(f"{t} {n}" for t, n in top))
    return path, kept
