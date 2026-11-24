#!/usr/bin/env python3
"""Add one source's new records to the screening pool without rebuilding it: the update path of the living review.

    python3 -m scripts.screening.pool_update --source openalex_snowball_terms --batch update1
        [--variants T1.primary,T2.primary,T3.primary] [--keep-no-abstract] [--backfill]

Why not build_pool alone: a full rebuild from the result files on disk no longer reproduces the pool screened in
October 2026 (checked 24 Nov 2026: 814 records would enter, 552 would change, mostly T2 records of an OpenAlex file
the October build did not take), so the pool is a record that an update appends to. This script runs build_pool's
whole merge (de-duplication by DOI, arXiv id and title, identity.py's versions of one paper, the predatory-journal
flag, the per-tier projection) in a sandbox copy of the pool files, with the October flags, and copies out only what
the named source added: records whose id did not exist before. A source record that merged into a paper already in
the pool, or was dropped as a duplicate of one, is logged and not added; nothing else in the real files changes.

Writes:
  data/abstracts/pool.jsonl, <tier>_pool.jsonl   the new records appended, each with batch=<batch> and added_at
  data/abstracts/updates/<batch>.csv             one row per source record: outcome added | in pool as <id> | duplicate of <id>
  data/abstracts/updates/<batch>_ids.txt         the new record ids, for llm_screen --ids
Then: python3 -m scripts.screening.llm_screen --prompt t1v0 --no-check --ids data/abstracts/updates/<batch>_ids.txt --runs 5
      python3 -m scripts.screening.evaluate --prompt t1v0 --effort default --pool --no-check --audit 0 --audit-title-only 0
(the user, 24 Nov 2026: the 32 snowball candidates that match the search terms are the first update)
"""

import argparse
import csv
import json
import shutil
import sys
import tempfile
from datetime import datetime, timezone
from pathlib import Path

if __package__ in (None, ""):
    sys.path.insert(0, str(Path(__file__).resolve().parents[2]))
    __package__ = "scripts.screening"

from ..paths import ABSTRACTS  # noqa: E402
from . import build_pool, identity  # noqa: E402

UPDATES = ABSTRACTS / "updates"


def load(p):
    if not p.exists():
        return {}
    return {json.loads(l)["record_id"]: json.loads(l) for l in p.open(encoding="utf-8") if l.strip()}


def append(p, rows):
    with p.open("a", encoding="utf-8") as f:
        for r in rows:
            f.write(json.dumps(r, ensure_ascii=False) + "\n")


def main() -> int:
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--source", required=True, help="the source name of the result file, e.g. openalex_snowball_terms")
    ap.add_argument("--batch", required=True, help="the update's name, e.g. update1")
    ap.add_argument("--variants", default="T1.primary,T2.primary,T3.primary")
    ap.add_argument("--keep-no-abstract", action="store_true", help="do not pass --drop-no-abstract to the sandbox build")
    ap.add_argument("--backfill", action="store_true", help="pass --backfill to the sandbox build (network)")
    a = ap.parse_args()
    variants = [v.strip() for v in a.variants.split(",")]
    tiers = [v.split(".")[0] for v in variants]
    if not build_pool.latest(a.source, variants[0]) and not any(build_pool.latest(a.source, v) for v in variants):
        raise SystemExit(f"no result file for source {a.source!r} under {build_pool.RESULTS}")
    log = UPDATES / f"{a.batch}.csv"
    if log.exists():
        raise SystemExit(f"{log} exists; an update batch is applied once")

    before = load(ABSTRACTS / "pool.jsonl")
    before_tier = {t: load(ABSTRACTS / f"{t}_pool.jsonl") for t in tiers}
    with tempfile.TemporaryDirectory(dir=ABSTRACTS, prefix=".sandbox_") as td:      # inside the repo: build_pool prints paths relative to ROOT
        tmp = Path(td)
        for f in list(ABSTRACTS.glob("*.jsonl")) + [ABSTRACTS / "manual_abstracts.csv", ABSTRACTS / "abstract_backfill.json",
                                                      ABSTRACTS / "predatory_journals.csv", ABSTRACTS / "predatory_exceptions.csv"]:
            if f.exists():
                shutil.copy(f, tmp / f.name)
        # the sandbox: every path build_pool and identity write to
        build_pool.OUT = tmp
        build_pool.MANUAL = tmp / "manual_abstracts.csv"
        build_pool.BACKFILL = tmp / "abstract_backfill.json"
        build_pool.PREDATORY = tmp / "predatory_journals.csv"
        build_pool.PREDATORY_EXCEPTIONS = tmp / "predatory_exceptions.csv"
        build_pool.ABSTRACT = tmp
        identity.BORDERLINE = tmp / "identity_borderline.csv"
        argv = sys.argv
        sys.argv = ["build_pool", "--variants", a.variants] + ([] if a.keep_no_abstract else ["--drop-no-abstract"]) + (["--backfill"] if a.backfill else [])
        print(f"sandbox build in {tmp} …", file=sys.stderr)
        try:
            rc = build_pool.main()
        finally:
            sys.argv = argv
        if rc:
            raise SystemExit(f"the sandbox build failed ({rc})")
        after = load(tmp / "pool.jsonl")
        dropped = load(tmp / "pool_dropped.jsonl")
        after_tier = {t: load(tmp / f"{t}_pool.jsonl") for t in tiers}

    has = lambda e: a.source in (e.get("sources") or [])  # noqa: E731
    new = sorted((e for e in after.values() if has(e) and e["record_id"] not in before), key=lambda e: e["record_id"])
    merged = sorted((e for e in after.values() if has(e) and e["record_id"] in before), key=lambda e: e["record_id"])
    dups = sorted((e for e in dropped.values() if has(e)), key=lambda e: e["record_id"])
    stamp = datetime.now(timezone.utc).isoformat(timespec="seconds")
    for e in new:
        e["batch"] = a.batch; e["added_at"] = stamp
    new_ids = {e["record_id"] for e in new}
    assert not (new_ids & set(before)), "a new id collides with the pool"
    append(ABSTRACTS / "pool.jsonl", new)
    per_tier = {}
    for t in tiers:
        rows = [dict(r, batch=a.batch, added_at=stamp) for rid, r in after_tier[t].items() if rid in new_ids and rid not in before_tier[t]]
        append(ABSTRACTS / f"{t}_pool.jsonl", rows)
        per_tier[t] = len(rows)
    UPDATES.mkdir(parents=True, exist_ok=True)
    with log.open("w", newline="", encoding="utf-8") as f:
        w = csv.writer(f); w.writerow(["record_id", "title", "doi", "date", "tiers", "outcome", "added_at"])
        for e in new:
            w.writerow([e["record_id"], e.get("title"), e.get("doi"), e.get("date"), "|".join(e.get("retrieved_by") or []), "added", stamp])
        for e in merged:
            w.writerow([e["record_id"], e.get("title"), e.get("doi"), e.get("date"), "|".join(e.get("retrieved_by") or []), f"in pool as {e['record_id']}", stamp])
        for e in dups:
            why = next(iter((e.get("dropped_tiers") or {}).values()), e.get("drop_reason") or "duplicate")
            w.writerow([e["record_id"], e.get("title"), e.get("doi"), e.get("date"), "|".join(e.get("retrieved_by") or []), str(why), stamp])
    (UPDATES / f"{a.batch}_ids.txt").write_text("".join(r + "\n" for r in sorted(new_ids)), encoding="utf-8")
    print(f"{a.batch} from {a.source}: {len(new)} records added to the pool ({per_tier}); {len(merged)} already in the pool as another version; "
          f"{len(dups)} dropped as duplicates -> {log.relative_to(ABSTRACTS.parent.parent)}")
    print(f"next: python3 -m scripts.screening.llm_screen --prompt t1v0 --no-check --ids {UPDATES.relative_to(ABSTRACTS.parent.parent)}/{a.batch}_ids.txt --runs 5 --effort default")
    return 0


if __name__ == "__main__":
    sys.exit(main())
