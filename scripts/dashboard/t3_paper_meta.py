#!/usr/bin/env python3
"""Fill the authors, publication date and link of the labour-market studies from the screening pool.

    python3 scripts/dashboard/t3_paper_meta.py [--pool data/abstracts/T3_pool.jsonl]

labeling/t3/genai_enriched_papers.csv carries authors, pub_date and url for the page's study cards. The screening pool
(data/abstracts/T3_pool.jsonl) holds them for every record, but that file is kept out of the repository (it is large), so
the enrichment had them for 38 of the 112 studies only and the other cards showed a title alone. This script fills the
empty cells from the pool, by record_id, and leaves a filled cell as it is. Run it where the pool file is, then
scripts/dashboard/build_labor_market_data.py.
"""
import argparse
import csv
import json
import os

ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), "..", ".."))
PAPERS_CSV = os.path.join(ROOT, "labeling", "t3", "genai_enriched_papers.csv")


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--pool", default=os.path.join(ROOT, "data", "abstracts", "T3_pool.jsonl"))
    a = ap.parse_args()
    if not os.path.exists(a.pool):
        raise SystemExit(f"no pool file at {a.pool}: it is not in the repository; run this where the screening data is")
    pool = {}
    with open(a.pool, encoding="utf-8") as f:
        for line in f:
            if line.strip():
                e = json.loads(line)
                pool[e["record_id"]] = e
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
