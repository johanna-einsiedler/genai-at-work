#!/usr/bin/env python3
"""Export pool records as BibTeX, for import into Zotero (PDF retrieval).

    python3 -m scripts.screening.export_bibtex --tier T1                    # the whole pool
    python3 -m scripts.screening.export_bibtex --tier T1 --missing-abstract # records with no abstract
    python3 -m scripts.screening.export_bibtex --ids screening/abstract/fulltext_set.csv
                                                 # a CSV with a record_id column, or ids one per line

Writes data/abstracts/zotero/<tier>_<what>.bib. In Zotero: File > Import, then
select the imported items and choose "Find Available PDF".

Every entry carries its record id twice: as the citation key (rid_<id>) and as a
tag (rid:<id>, from the keywords field). Zotero rewrites citation keys when it
exports, but tags survive in both its BibTeX and its CSV export, so retrieved
PDFs can be matched back to pool records exactly rather than by title.
"""

import argparse
import re
import sys
from pathlib import Path

if __package__ in (None, ""):
    sys.path.insert(0, str(Path(__file__).resolve().parents[2]))
    __package__ = "scripts.screening"

from ..paths import ABSTRACTS  # noqa: E402
from .common import SCREEN, load_pool, read_csv  # noqa: E402

ROOT = Path(__file__).resolve().parents[2]
OUT = ABSTRACTS / "zotero"


def tex(s):
    """Plain text made safe inside a braced BibTeX field."""
    s = re.sub(r"<[^>]+>", " ", s or "")                 # stray markup from the indexes
    s = re.sub(r"[{}\\]", "", s)
    s = re.sub(r"([&%#$_])", r"\\\1", s)
    return " ".join(s.split())


def entry(p, tiers):
    arxiv = re.sub(r"v\d+$", "", str(p.get("arxiv_id") or ""))
    doi = p.get("doi") or ""
    url = (f"https://doi.org/{doi}" if doi else f"https://arxiv.org/abs/{arxiv}" if arxiv
           else (p.get("url") or ""))
    year = (re.search(r"\d{4}", str(p.get("date") or "")) or [""])[0]
    venue = p.get("venue") or ""
    fields = [("title", tex(p.get("title"))),
              ("author", " and ".join(tex(a) for a in (p.get("authors") or []) if a)),
              ("year", year),
              ("journal", tex(venue)),
              ("doi", doi), ("url", url),
              ("eprint", arxiv), ("archiveprefix", "arXiv" if arxiv else ""),
              ("abstract", tex(p.get("abstract"))),
              ("keywords", ", ".join([f"rid:{p['record_id']}"] + [f"tier:{t}" for t in tiers]))]
    body = ",\n".join(f"  {k} = {{{v}}}" for k, v in fields if v)
    return f"@{'article' if venue else 'misc'}{{rid_{p['record_id']},\n{body}\n}}\n"


def main() -> int:
    ap = argparse.ArgumentParser(description=__doc__,
                                 formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--tier", default="T1", help="only used to name the output when no --ids")
    ap.add_argument("--pool", help="pool file (default: pool.jsonl, else <tier>_pool.jsonl)")
    g = ap.add_mutually_exclusive_group()
    g.add_argument("--missing-abstract", action="store_true")
    g.add_argument("--ids", help="CSV with a record_id column, or a file with one id per line")
    a = ap.parse_args()

    pool_path = a.pool or ((ABSTRACTS / "pool.jsonl") if (ABSTRACTS / "pool.jsonl").exists()
                           else SCREEN / f"{a.tier}_pool.jsonl")
    pool = list(load_pool(pool_path).values())
    what = "pool"
    if a.missing_abstract:
        pool, what = [p for p in pool if not p.get("abstract")], "missing_abstract"
    elif a.ids:
        if Path(a.ids).suffix.lower() == ".csv":
            want = {r["record_id"] for r in read_csv(a.ids)}
        else:
            want = {x.strip() for x in Path(a.ids).read_text().split() if x.strip()}
        unknown = want - {p["record_id"] for p in pool}
        if unknown:
            print(f"{len(unknown)} ids are not in the {a.tier} pool, e.g. {sorted(unknown)[:3]}",
                  file=sys.stderr)
        pool, what = [p for p in pool if p["record_id"] in want], Path(a.ids).stem
    OUT.mkdir(parents=True, exist_ok=True)
    out = OUT / f"{a.tier}_{what}.bib"
    out.write_text("\n".join(entry(p, p.get("retrieved_by") or [a.tier])
                             for p in sorted(pool, key=lambda p: p["record_id"])),
                   encoding="utf-8")
    n_doi = sum(1 for p in pool if p.get("doi"))
    n_arx = sum(1 for p in pool if p.get("arxiv_id") and not p.get("doi"))
    print(f"{len(pool):,} records -> {out.relative_to(ROOT)}  "
          f"({n_doi:,} with a DOI, {n_arx:,} arXiv only, {len(pool) - n_doi - n_arx:,} with neither)")
    return 0


if __name__ == "__main__":
    sys.exit(main())
