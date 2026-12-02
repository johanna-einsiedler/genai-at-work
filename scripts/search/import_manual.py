#!/usr/bin/env python3
"""Import hand-searched results and run them through the same filter as every other source.

Some databases cannot be searched by script (licensed interfaces, sites whose
terms or robots.txt forbid it). A person runs the search there and exports the
results; this script does the rest:

    python3 -m scripts.search.import_manual --variant T1.primary

It reads every export under  data/search/manual/exports/<tier>/<source>/  where <source> is
the directory name (scopus, wos, ...),
in any of these formats, detected by extension:

    .ris          Scopus, Web of Science, Zotero
    .bib          BibTeX exports
    .csv          Scopus CSV or the hand-filled template
                  (columns: title, authors, year, url, doi, abstract)

Each record then gets exactly the treatment a scripted source gets: the frozen
window, the exact local filter on title + abstract, and — where the export has
no abstract (Google Scholar never does) — a place on the flagged `unverified`
list if its title matches the technology row. Results are written as
data/search/results/<source>_<variant>_<date>.json, so build_pool.py merges them
like any other source, and the script reports how many papers each manual
source contributed that no other source had.
"""

import argparse
import csv
import hashlib
import json
import re
import sys
from datetime import date
from pathlib import Path

if __package__ in (None, ""):
    sys.path.insert(0, str(Path(__file__).resolve().parents[2]))
    __package__ = "scripts.search"

from .localfilter import in_window, refine, store, term_regex  # noqa: E402
from .render import frozen_window, load_blocks, manual_key, variant_groups  # noqa: E402

# databases whose own search covers the abstract (TITLE-ABS-KEY, TS=)
ENGINE_MATCHED = {"scopus", "wos"}

ROOT = Path(__file__).resolve().parents[2]
from ..paths import ABSTRACTS, SEARCH_MANUAL  # noqa: E402
EXPORTS = SEARCH_MANUAL / "exports"
POOL = ABSTRACTS


# ------------------------------------------------------------------ parsers

def parse_ris(text):
    recs, cur, last = [], {}, None
    for line in text.splitlines():
        m = re.match(r"^([A-Z][A-Z0-9])  - ?(.*)$", line)
        if m:
            tag, val = m.group(1), m.group(2).strip()
            if tag == "ER":
                if cur:
                    recs.append(cur)
                cur, last = {}, None
                continue
            cur.setdefault(tag, []).append(val)
            last = tag
        elif last and line.strip():           # continuation of a long field
            cur[last][-1] += " " + line.strip()
    if cur:
        recs.append(cur)
    first = lambda r, *tags: next((r[t][0] for t in tags if r.get(t)), None)
    out = []
    for r in recs:
        year = first(r, "PY", "Y1", "DA") or ""
        out.append({"title": first(r, "TI", "T1"), "abstract": first(r, "AB", "N2"),
                    "doi": first(r, "DO"), "date": (re.search(r"\d{4}", year) or [None])[0],
                    "authors": r.get("AU", []) + r.get("A1", []),
                    "venue": first(r, "JO", "JF", "T2", "BT"), "url": first(r, "UR", "L2")})
    return out


def parse_bib(text):
    out = []
    for m in re.finditer(r"@\w+\s*\{", text):
        i, depth, start = m.end(), 1, m.end()
        while i < len(text) and depth:            # find the entry's closing brace
            depth += {"{": 1, "}": -1}.get(text[i], 0)
            i += 1
        body, fields, j = text[start:i - 1], {}, 0
        for fm in re.finditer(r"(\w+)\s*=\s*", body):
            if fm.start() < j:
                continue
            k = fm.end()
            if k >= len(body):
                break
            if body[k] == "{":
                d, e = 1, k + 1
                while e < len(body) and d:
                    d += {"{": 1, "}": -1}.get(body[e], 0)
                    e += 1
                val = body[k + 1:e - 1]
            elif body[k] == '"':
                e = body.find('"', k + 1) + 1
                val = body[k + 1:e - 1]
            else:
                e = body.find(",", k)
                e = len(body) if e < 0 else e
                val = body[k:e]
            fields[fm.group(1).lower()] = " ".join(val.replace("{", "").replace("}", "").split())
            j = e
        if fields.get("title"):
            out.append({"title": fields.get("title"), "abstract": fields.get("abstract"),
                        "doi": fields.get("doi"), "date": fields.get("year"),
                        "authors": [a.strip() for a in (fields.get("author") or "").split(" and ")
                                    if a.strip()],
                        "venue": fields.get("journal") or fields.get("booktitle"),
                        "url": fields.get("url")})
    return out


def parse_csv(text):
    rows = list(csv.DictReader(text.splitlines()))
    out = []
    for r in rows:
        low = {(k or "").strip().lower(): (v or "").strip() for k, v in r.items()}
        pick = lambda *names: next((low[n] for n in names if low.get(n)), None)
        year = pick("year", "publication year", "date") or ""
        out.append({"title": pick("title", "document title", "article title"),
                    "abstract": pick("abstract"),
                    "doi": pick("doi"),
                    "date": (re.search(r"\d{4}(-\d{2}-\d{2})?", year) or [None])[0]
                    if year else None,
                    "authors": [a.strip() for a in re.split(r";|,(?=\s*[A-Z][a-z]+\s[A-Z])",
                                                            pick("authors", "author") or "")
                                if a.strip()],
                    "venue": pick("source title", "source", "publication", "venue", "journal"),
                    "url": pick("url", "link", "articleurl", "article url")})
    return [r for r in out if r["title"]]


PARSERS = {".ris": parse_ris, ".bib": parse_bib, ".csv": parse_csv, ".txt": parse_ris}


def norm_title(t):
    return re.sub(r"[^a-z0-9]", "", (t or "").lower())[:90]


def load_source(sdir):
    recs, files = {}, []
    for f in sorted(sdir.iterdir()):
        if f.suffix.lower() not in PARSERS or f.name.startswith("."):
            continue
        parsed = PARSERS[f.suffix.lower()](f.read_text(encoding="utf-8-sig", errors="replace"))
        files.append({"file": f.name, "records": len(parsed)})
        for r in parsed:
            doi = (r.get("doi") or "").lower().replace("https://doi.org/", "").strip() or None
            key = doi or norm_title(r["title"])
            if not key:
                continue
            r.update(doi=doi, id=hashlib.sha1(key.encode()).hexdigest()[:12],
                     title=" ".join((r["title"] or "").split()),
                     abstract=" ".join((r.get("abstract") or "").split()) or None,
                     source_series=sdir.name)
            recs.setdefault(key, r)
    return list(recs.values()), files


def main() -> int:
    ap = argparse.ArgumentParser(description=__doc__,
                                 formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--variant", default="T1.primary")
    ap.add_argument("--blocks")
    a = ap.parse_args()

    blocks = load_blocks(a.blocks)
    groups = variant_groups(a.variant, blocks)
    fz = frozen_window(a.variant, blocks)
    d0 = date.fromisoformat(fz[0] if fz else blocks["date_from"])
    d1 = date.fromisoformat(fz[1]) if fz else date.today()
    tier = a.variant.split(".")[0]
    tech = [term_regex(t) for t in groups[0]]
    exports = EXPORTS / manual_key(a.variant)                   # exports/T1 for T1.primary, exports/T1_wide for T1.wide

    if not exports.exists() or not any(exports.iterdir()):
        print(f"nothing to import: put exports under {exports.relative_to(ROOT)}/<source>/")
        return 0

    pool_keys = set()
    pool_file = POOL / f"{tier}_pool.jsonl"
    if pool_file.exists():
        for line in pool_file.open():
            p = json.loads(line)
            if "manual" in str(p.get("sources")):
                continue
            pool_keys.update(k for k in ((p.get("doi") or "").lower(), norm_title(p.get("title")))
                             if k)

    for sdir in sorted(d for d in exports.iterdir() if d.is_dir()):
        records, files = load_source(sdir)
        if not records:
            continue
        dated = [r for r in records
                 if in_window(r, d1) and (not r.get("date") or str(r["date"])[:4] >= str(d0.year))]
        kept, _, _ = refine(dated, groups)
        kept_ids = {r["id"] for r in kept}
        # Scopus and Web of Science match the string on title, abstract and keywords
        # themselves, so an export without abstracts is engine-matched like an
        # OpenAlex record whose abstract is withheld: every such record is kept as
        # unverified and checked once the pool backfill finds its abstract. Other
        # exports (Google Scholar matches full text) keep the title rule.
        engine = sdir.name in ENGINE_MATCHED
        unverified = [dict(r, unverified_reason=(
                          "no abstract in the export; matched by the database's own search" if engine
                          else "no abstract in the export; title matches the technology row"))
                      for r in dated if not r["abstract"] and r["id"] not in kept_ids
                      and (engine or any(rx.search(r["title"]) for rx in tech))]
        info = {"route": "manual export", "files": files, "exported_records": len(records),
                "in_window": len(dated),
                "with_abstract": sum(1 for r in dated if r["abstract"])}
        print(f"\n######## {sdir.name}  ({len(files)} file(s), {len(records):,} exported records)")
        store(sdir.name, a.variant, blocks, dated, info, d0, d1, sort_key="date",
              unverified=unverified)
        new = [r for r in kept + unverified
               if not ({(r.get("doi") or "").lower(), norm_title(r["title"])} & pool_keys)]
        print(f"   not found by any other source: {len(new):,} of {len(kept) + len(unverified):,}")
        for r in new[:8]:
            print(f"      + {r['title'][:84]}")
    print("\nnow rebuild the pool:  python3 -m scripts.screening.build_pool "
          f"--variant {a.variant} --backfill")
    return 0


if __name__ == "__main__":
    sys.exit(main())
