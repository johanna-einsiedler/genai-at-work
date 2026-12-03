#!/usr/bin/env python3
"""The bibliographic record of the widened search's papers that go on to a release: authors, venue, type.

    python3 -m scripts.screening.widened_meta --ids FILE          # look the papers up, write release_meta.jsonl
    python3 -m scripts.screening.widened_meta --status

The widened search's own records (screening/scopes/no_design/wider_kept.jsonl) hold a title, an abstract, a DOI and a
date, which is what screening needs. The steps after the extraction (the import into Metalens, the study pages, the
study's name on the dashboard) also need the authors, the venue and the kind of document, which the first pool's records
carry. This script looks each paper up in OpenAlex, by its DOI, by its arXiv number, or by its title (accepted only when
the title found is nearly the same), and writes one entry per paper in the pool's shape to

    screening/scopes/no_design/release_meta.jsonl

which scripts.screening.common.load_papers() reads together with the pool. A paper OpenAlex does not know keeps its
own fields and an empty author list; --status lists those, to be filled in by hand in the file (it is not overwritten
for a paper that already has authors, unless --force). Only the DOI, the arXiv number or the title is sent; the
project's OpenAlex key is sent when the environment has one.
"""
import argparse
import difflib
import json
import os
import re
import sys
import time
import urllib.parse
from pathlib import Path

if __package__ in (None, ""):
    sys.path.insert(0, str(Path(__file__).resolve().parents[2]))
    __package__ = "scripts.screening"

from .common import read_jsonl, write_jsonl  # noqa: E402
from .fetch_pdfs import get_json  # noqa: E402

ROOT = Path(__file__).resolve().parents[2]
ND = ROOT / "screening" / "scopes" / "no_design"
META = ND / "release_meta.jsonl"
SELECT = "id,doi,display_name,publication_date,type,authorships,primary_location"
norm = lambda t: re.sub(r"[^a-z0-9 ]", "", (t or "").lower())


def _key():
    k = os.environ.get("OPENALEX_API_KEY", "").strip()
    return f"&api_key={k}" if k else ""


def lookup(e):
    """(the OpenAlex work or None, how it was found)."""
    tries = []
    if e.get("doi"):
        tries.append(("doi", f"https://api.openalex.org/works/doi:{urllib.parse.quote(e['doi'])}?select={SELECT}"))
    if e.get("arxiv_id"):
        tries.append(("arxiv", f"https://api.openalex.org/works/doi:{urllib.parse.quote('10.48550/arxiv.' + str(e['arxiv_id']))}?select={SELECT}"))
    for how, url in tries:
        try:
            o = get_json(url + _key())
            if o and o.get("authorships"):
                return o, how
        except Exception:  # noqa: BLE001
            pass
    title = re.sub(r"[,:|]", " ", e.get("title") or "")[:200]
    if title.strip():
        try:
            rs = (get_json(f"https://api.openalex.org/works?filter=title.search:{urllib.parse.quote(title)}&per-page=5&select={SELECT}" + _key()) or {}).get("results") or []
        except Exception:  # noqa: BLE001
            rs = []
        best = max(rs, key=lambda o: difflib.SequenceMatcher(None, norm(o.get("display_name")), norm(e.get("title"))).ratio(), default=None)
        if best and difflib.SequenceMatcher(None, norm(best.get("display_name")), norm(e.get("title"))).ratio() >= 0.92 and best.get("authorships"):
            return best, "title"
    return None, ""


def entry(e, o, how):
    src = (((o or {}).get("primary_location") or {}).get("source") or {})
    doi = e.get("doi") or ((o or {}).get("doi") or "").replace("https://doi.org/", "") or None
    return {"record_id": e["record_id"], "title": e.get("title"), "abstract": e.get("abstract"), "abstract_source": e.get("abstract_source"),
            "date": e.get("date") or (o or {}).get("publication_date"), "doi": doi, "dois": [doi] if doi else [], "arxiv_id": e.get("arxiv_id"),
            "url": f"https://doi.org/{doi}" if doi else (f"https://arxiv.org/abs/{e['arxiv_id']}" if e.get("arxiv_id") else None),
            "venue": src.get("display_name"), "venues": [src["display_name"]] if src.get("display_name") else [],
            "authors": [a["author"]["display_name"] for a in (o or {}).get("authorships") or [] if (a.get("author") or {}).get("display_name")],
            "doc_types": [o["type"]] if (o or {}).get("type") else [], "sources": [f"widened:{e.get('source')}"], "retrieved_by": ["T1"], "matched": {"T1": None},
            "scope": "no_design", "meta_from": f"openalex ({how})" if o else "the search record only", "meta_at": time.strftime("%Y-%m-%d")}


def main() -> int:
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--ids"); ap.add_argument("--status", action="store_true"); ap.add_argument("--force", action="store_true")
    a = ap.parse_args()
    have = {e["record_id"]: e for e in read_jsonl(META)} if META.exists() else {}
    if a.ids:
        try:
            from dotenv import load_dotenv
            load_dotenv(ROOT / ".env")                                # OPENALEX_API_KEY, never printed
        except Exception:  # noqa: BLE001
            pass
        kept = {e["record_id"]: e for e in read_jsonl(ND / "wider_kept.jsonl")}
        ids = [x for x in Path(a.ids).read_text().split() if x.strip()]
        for i, rid in enumerate(ids, 1):
            if rid in have and have[rid].get("authors") and not a.force:
                continue
            if rid not in kept:
                print(f"   {rid}: not among the widened search's kept records"); continue
            o, how = lookup(kept[rid])
            have[rid] = entry(kept[rid], o, how)
            if i % 20 == 0:
                print(f"   {i} of {len(ids)}")
            time.sleep(0.15)
        write_jsonl(META, [have[k] for k in sorted(have)])
    if not (a.ids or a.status):
        ap.error("--ids or --status")
    none = [e for e in have.values() if not e.get("authors")]
    print(f"{len(have)} papers in {META.relative_to(ROOT)}: {sum(1 for e in have.values() if e.get('authors'))} with authors, {sum(1 for e in have.values() if e.get('venue'))} with a venue; "
          f"found by {dict((h, sum(1 for e in have.values() if e.get('meta_from') == h)) for h in sorted({e.get('meta_from') for e in have.values()}))}")
    for e in none:
        print(f"   no authors: {e['record_id']}  {str(e.get('title'))[:90]}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
