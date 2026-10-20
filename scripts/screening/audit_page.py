#!/usr/bin/env python3
"""The exclusion audit for Work experiments: labelling pages, and reading their labels back.

    python3 -m scripts.screening.audit_page             # draw the decoys once, write both pages
    python3 -m scripts.screening.audit_page --collect   # exports -> the audit and decoy sheets
    python3 -m scripts.screening.evaluate --elusion     # then: misses and recall of the abstract stage

The audit records are the draw that `evaluate --pool` wrote to queues/audit_excludes.csv: a
seeded random sample of the screener's Work experiments exclusions that have an abstract and
are not in the labelled sample. Mixed in with them, so that the reader cannot tell which
records the screener excluded, are DECOYS likely includes: kept records the full-text
reading scored 0.9 or higher (not flagged for review), outside the labelled sample and the
calibration sample. The decoys are drawn once (queues/audit_decoys.csv) and never redrawn.
They keep the reader from knowing that every record was excluded, and the share of them the
reader keeps estimates how often the reader catches an include.

Two pages carry the same records in random order, with the four Work experiments criteria and
nothing about the screener: the coders' usual labelling page (labelling/audit/audit_T1.html,
label_ui.py) and a page for phones (labelling/audit/audit_T1_mobile.html, audit_mobile.py),
which saves to the published artifact's store (read it into exports/artifact/ with the
store's list, one JSON file per record). Exports (JSON or CSV, the same shape from both
pages) go to search/screening/labelling/audit/exports/ (subfolders are read too), not to labelling/exports/, which
collect_labels.py reads for the labelled sample. --collect keeps the newest label per record
and writes audit records into the audit sheet and decoys into the decoy sheet; it can be rerun
at any time, and must be rerun if `evaluate --pool` redraws the audit sheet.
"""

import argparse
import csv
import json
import random
import sys
from pathlib import Path

if __package__ in (None, ""):
    sys.path.insert(0, str(Path(__file__).resolve().parents[2]))
    __package__ = "scripts.screening"

from .common import CRITERIA, LABEL_COLS, SCREEN, decide, load_pool, load_sample, read_csv, \
    record_labelled, reference_agg, tri, wilson, write_csv  # noqa: E402
from .label_ui import build  # noqa: E402

ROOT = SCREEN.parent.parent
FULL = ROOT / "search" / "fulltext"
SHEET = SCREEN / "queues" / "audit_excludes.csv"
DECOYS = SCREEN / "queues" / "audit_decoys.csv"
OUT = SCREEN / "labelling" / "audit"
CODER = "audit_T1"
SEED = 20261020
TIER = "T1"
N_DECOYS = 30
FT_MIN = 0.9
LABEL_EXTRA = ["notes", "flag", "labeler", "labelled_at"]


def rel(path):
    try:
        return path.relative_to(ROOT)
    except ValueError:
        return path


def draw_decoys():
    """The decoy records: drawn once with a fixed seed, then read from the sheet."""
    if DECOYS.exists():
        return [r["record_id"] for r in read_csv(DECOYS)]
    pool = load_pool()
    dec = {}
    for line in (SCREEN / "decisions.jsonl").open():
        r = json.loads(line)
        dec[r["record_id"]] = r
    labelled = set(load_sample())
    calibration = {r["record_id"] for r in read_csv(FULL / "calibration_T1.csv")}
    ft = {}
    for line in (FULL / "fulltext_scores.jsonl").open():
        r = json.loads(line)
        if r.get("status") == "done":
            ft[r["record_id"]] = r
    cand = sorted(rid for rid, d in dec.items()
                  if d["status"] == "kept" and TIER in (d.get("retrieved_by") or [])
                  and pool.get(rid, {}).get("abstract") and rid not in labelled and rid not in calibration
                  and rid in ft and ft[rid]["score"] >= FT_MIN and not ft[rid].get("human_review"))
    pick = random.Random(f"{SEED}|decoys").sample(cand, N_DECOYS)
    rows = [{"record_id": rid, "title": pool[rid].get("title"), "ft_score": round(ft[rid]["score"], 3),
             **{c: "" for c in LABEL_COLS}, **{c: "" for c in LABEL_EXTRA}} for rid in pick]
    write_csv(DECOYS, rows, ["record_id", "title", "ft_score"] + LABEL_COLS + LABEL_EXTRA)
    print(f"{N_DECOYS} decoys drawn from {len(cand)} kept records scored >= {FT_MIN} at full text "
          f"-> {rel(DECOYS)}")
    return pick


def page_records(pool):
    """Audit records and decoys together, in one seeded random order."""
    ids = [r["record_id"] for r in read_csv(SHEET)] + draw_decoys()
    random.Random(f"{SEED}|order").shuffle(ids)
    out = []
    for rid in ids:
        e = pool.get(rid)
        if not e:
            print(f"   {rid}: not in the pool; left out", file=sys.stderr)
            continue
        out.append({"id": rid, "title": e.get("title") or "", "abstract": e.get("abstract") or "",
                    "link": f"https://doi.org/{e['doi']}" if e.get("doi") else (e.get("url") or "")})
    return out


def write_pages():
    from .audit_mobile import build_mobile
    pool = load_pool()
    recs = page_records(pool)
    protocol = (SCREEN / "criteria.md").read_text(encoding="utf-8")
    OUT.mkdir(parents=True, exist_ok=True)
    (OUT / "exports").mkdir(exist_ok=True)
    html, n = build(CODER, [{"record_id": r["id"], "coder_a": CODER, "coder_b": ""} for r in recs],
                    pool, protocol, SEED, only=[TIER])
    html = (html.replace("<title>Labelling — audit_T1</title>", "<title>Work experiments: audit sample</title>")
                .replace("<b>Labelling</b>", "<b>Work experiments: audit sample</b>"))
    (OUT / f"{CODER}.html").write_text(html, encoding="utf-8")
    (OUT / f"{CODER}_mobile.html").write_text(build_mobile(recs, CRITERIA[TIER], protocol), encoding="utf-8")
    print(f"{n} records -> {rel(OUT / (CODER + '.html'))} and {rel(OUT / (CODER + '_mobile.html'))}")
    return 0


def read_exports(folder):
    """{record_id: row} with the newest last_changed per record over every export."""
    best = {}
    for f in sorted(Path(folder).rglob("*")):
        if f.suffix.lower() == ".json":
            try:
                d = json.loads(f.read_text())
            except json.JSONDecodeError:
                print(f"   {f.name}: not JSON; skipped", file=sys.stderr)
                continue
            if not isinstance(d, dict):
                continue
            # a page export ({records: [...]}), or one document saved from the phone page's
            # store (the label itself, or {id, data, version})
            recs = d.get("records") or [d.get("data") if isinstance(d.get("data"), dict) else d]
        elif f.suffix.lower() == ".csv":
            recs = list(csv.DictReader(f.open(newline="", encoding="utf-8")))
        else:
            continue
        for r in recs:
            rid, t = r.get("record_id"), r.get("last_changed") or ""
            if rid and t and (rid not in best or t > (best[rid].get("last_changed") or "")):
                best[rid] = r
    return best


def fill(rows, got):
    """Write the labels into sheet rows; returns (labelled, kept) rows."""
    crits = CRITERIA[TIER]
    done, kept = [], []
    for r in rows:
        g = got.get(r["record_id"])
        if not g:
            continue
        for c in crits:
            r[c] = tri(g.get(c)) or ""
        t1_n = g.get("t1_n")
        r["t1_n"] = "" if t1_n in (None, "") else t1_n
        r["notes"] = (g.get("notes") or "").replace("\n", " ")
        r["flag"] = int(str(g.get("flag") or "0").lower() in ("1", "true"))
        r["labeler"] = g.get("labeler") or ""
        r["labelled_at"] = g.get("labelled_at") or ""
        agg = reference_agg(r)
        if record_labelled(agg, [TIER]):
            done.append(r)
            if not decide(agg, [TIER])["excluded"]:
                kept.append(r)
    return done, kept


def collect():
    got = read_exports(OUT / "exports")
    crits = CRITERIA[TIER]
    audit = read_csv(SHEET)
    a_done, a_kept = fill(audit, got)
    write_csv(SHEET, audit, ["record_id", "title", "abstract", "link"] + LABEL_COLS + LABEL_EXTRA)
    decoys = read_csv(DECOYS) if DECOYS.exists() else []
    d_done, d_kept = fill(decoys, got)
    if decoys:
        write_csv(DECOYS, decoys, ["record_id", "title", "ft_score"] + LABEL_COLS + LABEL_EXTRA)
    print(f"{len(got)} labels read from {rel(OUT / 'exports')}")
    print(f"   audit records labelled {len(a_done)} of {len(audit)} -> {rel(SHEET)}; kept by the reader: {len(a_kept)}")
    for r in a_kept:
        vals = " ".join(f"{c[3:]}={r[c] or '-'}" for c in crits)
        print(f"      {r['record_id']}  {vals}  {(r['title'] or '')[:70]}")
    if decoys:
        line = f"   decoys labelled {len(d_done)} of {len(decoys)} -> {rel(DECOYS)}; kept by the reader: {len(d_kept)}"
        if d_done:
            p, lo, hi = wilson(len(d_kept), len(d_done))
            line += f" (share kept {p:.2f} [{lo:.2f}, {hi:.2f}])"
        print(line)
    return 0


def main() -> int:
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--collect", action="store_true", help="read the exports into the audit and decoy sheets")
    a = ap.parse_args()
    return collect() if a.collect else write_pages()


if __name__ == "__main__":
    sys.exit(main())
