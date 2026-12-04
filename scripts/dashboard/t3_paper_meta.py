#!/usr/bin/env python3
"""Fill the authors, publication date and link of the labour-market studies from the screening pool.

    python3 scripts/dashboard/t3_paper_meta.py [--pool data/abstracts/T3_pool.jsonl]
    python3 scripts/dashboard/t3_paper_meta.py --v3 [--pool …]      # labeling/t3/v3_paper_meta.csv, for the v3 page

labeling/t3/genai_enriched_papers.csv carries authors, pub_date and url for the page's study cards. The screening pool
(data/abstracts/T3_pool.jsonl) holds them for every record, but that file is kept out of the repository (it is large), so
the enrichment had them for 38 of the 112 studies only and the other cards showed a title alone. This script fills the
empty cells from the pool, by record_id, and leaves a filled cell as it is. Run it where the pool file is, then
scripts/dashboard/build_labor_market_data.py.

--v3 (4 Dec 2026): the page is built from the v3 record, which codes as generative AI some papers that v2 did not, so they
are no rows of the table above and their cards had a title alone. With --v3 the script writes labeling/t3/v3_paper_meta.csv
instead: record_id, doi, authors, pub_date and url of every generative-AI record of v3 (labeling/t3/v3/papers.csv), as the
pool has them. The build reads it after the two older tables and takes from it only what they leave empty. The other table
is not touched in this mode. No network call: the pool file is the only source.
"""
import argparse
import csv
import json
import os

ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), "..", ".."))
PAPERS_CSV = os.path.join(ROOT, "labeling", "t3", "genai_enriched_papers.csv")
V3_PAPERS = os.path.join(ROOT, "labeling", "t3", "v3", "papers.csv")
V3_META_CSV = os.path.join(ROOT, "labeling", "t3", "v3_paper_meta.csv")


def v3_meta(pool):
    """labeling/t3/v3_paper_meta.csv: the pool's bibliographic fields of the generative-AI records of v3."""
    with open(V3_PAPERS, newline="", encoding="utf-8") as f:
        ids = sorted(r["record_id"] for r in csv.DictReader(f) if r["ai_scope"] == "generative_ai")
    cols = ["record_id", "doi", "authors", "pub_date", "url"]
    rows, unknown = [], []
    for rid in ids:
        e = pool.get(rid)
        if e is None:
            unknown.append(rid)
            continue
        rows.append({"record_id": rid, "doi": e.get("doi") or "", "authors": "; ".join(a for a in (e.get("authors") or []) if a),
                     "pub_date": e.get("date") or "", "url": e.get("url") or ""})
    with open(V3_META_CSV, "w", newline="", encoding="utf-8") as f:
        w = csv.DictWriter(f, fieldnames=cols, lineterminator="\n")
        w.writeheader()
        w.writerows(rows)
    have = lambda k: sum(1 for r in rows if r[k])
    print(f"{os.path.relpath(V3_META_CSV, ROOT)}: {len(rows)} of {len(ids)} generative-AI records of v3; with authors {have('authors')}, "
          f"date {have('pub_date')}, link {have('url')}, DOI {have('doi')}" + (f"; not in the pool: {', '.join(unknown)}" if unknown else ""))


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--pool", default=os.path.join(ROOT, "data", "abstracts", "T3_pool.jsonl"))
    ap.add_argument("--v3", action="store_true", help="write labeling/t3/v3_paper_meta.csv for the v3 page; the other table is not touched")
    a = ap.parse_args()
    if not os.path.exists(a.pool):
        raise SystemExit(f"no pool file at {a.pool}: it is not in the repository; run this where the screening data is")
    pool = {}
    with open(a.pool, encoding="utf-8") as f:
        for line in f:
            if line.strip():
                e = json.loads(line)
                pool[e["record_id"]] = e
    if a.v3:
        v3_meta(pool)
        return
    with open(PAPERS_CSV, newline="", encoding="utf-8") as f:
        raw = f.read()
    newline = "\r\n" if "\r\n" in raw else "\n"
    rows = list(csv.DictReader(raw.splitlines(keepends=True)))
    cols = list(rows[0].keys())
    filled = {"authors": 0, "pub_date": 0, "url": 0}
    unknown = []
    for r in rows:
        e = pool.get(r["record_id"])
        if e is None:
            unknown.append(r["record_id"])
            continue
        new = {"authors": "; ".join(a for a in (e.get("authors") or []) if a), "pub_date": e.get("date") or "", "url": e.get("url") or ""}
        for k, v in new.items():
            if not (r.get(k) or "").strip() and v:
                r[k] = v
                filled[k] += 1
    with open(PAPERS_CSV, "w", newline="", encoding="utf-8") as f:
        w = csv.DictWriter(f, fieldnames=cols, lineterminator=newline)
        w.writeheader()
        w.writerows(rows)
    still = sum(1 for r in rows if not (r.get("authors") or "").strip())
    print(f"{len(rows)} records: filled authors {filled['authors']}, pub_date {filled['pub_date']}, url {filled['url']}; "
          f"{still} still without authors" + (f"; not in the pool: {', '.join(unknown)}" if unknown else ""))


if __name__ == "__main__":
    main()
