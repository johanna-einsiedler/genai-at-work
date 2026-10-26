#!/usr/bin/env python3
"""Export the final Work experiments (T1) abstract-screening data into screening/abstract/T1/.

    python3 -m scripts.screening.export_t1_abstract_results

The folder is self-contained: its compare.py reads only the files written here. Files:

  abstracts.csv              every record the screener assessed: the T1 pool plus the labelled
                             T1 records a later pool rebuild dropped (in_pool = 0)
  llm_runs.csv               the screener's answers, one row per record and run (5 runs each)
  labels_batch1_coders.csv   the 200 Work experiments records of the first labelling round:
                             both coders' labels, the adjudicated reference and the rationale
  labels_audit_reader.csv    the 180 records one author labelled afterwards: 150 random
                             screener exclusions and 30 screener keeps scored >= 0.9 at full
                             text, with the labels after the blind consistency review and the
                             labels before it
  fulltext_resolutions.csv   records whose abstract label was unclear and that were read in
                             full, with the verdict (written by hand; this script only checks it)

Nothing here is recomputed: the files are copies of screening/abstract/ data in one place.
"""

import csv
import json
import re
import sys
from pathlib import Path

if __package__ in (None, ""):
    sys.path.insert(0, str(Path(__file__).resolve().parents[2]))
    __package__ = "scripts.screening"

from ..paths import ABSTRACTS  # noqa: E402
from .common import SCREEN, load_pool, read_csv, write_csv  # noqa: E402

from ..paths import ABSTRACT_T1, ROOT  # noqa: E402
OUT = ABSTRACT_T1
STORE = SCREEN / "llm" / "8c17a4b271_gemini-3.1-pro-preview_default"   # prompt t1v0, Gemini 3.1 Pro
ARCHIVE = ABSTRACT_T1 / "archive"      # the audit sheets and pages, moved there when the stage closed
AUDIT_LABELS = ARCHIVE / "labelling_audit" / "exports" / "artifact" / "labels"
C = ["t1_ai_treatment", "t1_work_outcome", "t1_per_person_team", "t1_design"]
WAS = re.compile(r"was ai_treatment=(\S+) work_outcome=(\S+) per_person_team=(\S+) design=(\S+)")


def link_of(e):
    return f"https://doi.org/{e['doi']}" if e.get("doi") else (e.get("url") or "")


def main() -> int:
    OUT.mkdir(parents=True, exist_ok=True)
    pool = load_pool(ABSTRACTS / "T1_pool.jsonl")
    sample = {r["record_id"]: r for r in read_csv(SCREEN / "labels_sample.csv")}
    batch1 = [r for r in sample.values() if r["stratum"] == "T1" and (r.get("batch") or "1") == "1"]
    dropped = {}
    p = ABSTRACTS / "T1_pool_dropped.jsonl"
    if p.exists():
        for line in p.open():
            e = json.loads(line)
            dropped[e["record_id"]] = e

    # abstracts: the pool, plus labelled records no longer in it
    rows = []
    ids = list(pool) + [r["record_id"] for r in batch1 if r["record_id"] not in pool]
    for sheet in ("audit_excludes.csv", "audit_decoys.csv"):      # the follow-up records, whatever the pool does later
        ids += [r["record_id"] for r in read_csv(ARCHIVE / "queues" / sheet) if r["record_id"] not in ids]
    for rid in ids:
        e = pool.get(rid) or dropped.get(rid) or {}
        s = sample.get(rid, {})
        rows.append({"record_id": rid, "in_pool": int(rid in pool), "title": e.get("title") or s.get("title", ""),
                     "abstract": e.get("abstract") or "", "doi": e.get("doi") or "",
                     "link": link_of(e) if e else s.get("link", ""), "venue": e.get("venue") or "",
                     "year": (e.get("date") or "")[:4], "retrieved_by": "|".join(e.get("retrieved_by") or ["T1"]),
                     "predatory_list": e.get("predatory_list") or ""})
    write_csv(OUT / "abstracts.csv", rows, ["record_id", "in_pool", "title", "abstract", "doi", "link", "venue",
                                            "year", "retrieved_by", "predatory_list"])

    # the screener's runs
    runs, missing = [], []
    for rid in ids:
        f = STORE / f"{rid}.jsonl"
        if not f.exists():
            missing.append(rid)
            continue
        for line in f.open():
            r = json.loads(line)
            a = r.get("answer")
            if not a or r.get("error"):
                continue
            runs.append({"record_id": rid, "run": r["run"], **{c: a.get(c, "") for c in C},
                         "t1_n": a.get("t1_n", ""), "rationale": (a.get("rationale") or "").replace("\n", " "),
                         "model": (r.get("usage") or {}).get("model_version", ""), "at": r.get("at", "")})
    runs.sort(key=lambda r: (r["record_id"], r["run"]))
    write_csv(OUT / "llm_runs.csv", runs, ["record_id", "run"] + C + ["t1_n", "rationale", "model", "at"])

    # first labelling round: both coders, the reference, the adjudication
    long = {(r["labeler"], r["record_id"]): r for r in read_csv(SCREEN / "labels_long.csv")}
    asg = {r["record_id"]: r for r in read_csv(SCREEN / "labels_assignment.csv")}
    ref = {r["record_id"]: r for r in read_csv(SCREEN / "labels_reference.csv")}
    adj = {r["record_id"]: r for r in read_csv(SCREEN / "adjudication.csv")}
    out = []
    for s in sorted(batch1, key=lambda r: r["record_id"]):
        rid = s["record_id"]
        a, b = asg[rid]["coder_a"], asg[rid]["coder_b"]
        row = {"record_id": rid, "title": s["title"], "link": s["link"], "tiers": s["tiers"], "weight": s["weight"],
               "coder_a": a, "coder_b": b}
        for tag, coder in (("a", a), ("b", b)):
            lr = long.get((coder, rid), {})
            row.update({f"{tag}_{c}": lr.get(c, "") for c in C})
            row.update({f"{tag}_t1_n": lr.get("t1_n", ""), f"{tag}_complete": lr.get("complete", ""),
                        f"{tag}_notes": (lr.get("notes") or "").replace("\n", " ")})
        rr = ref.get(rid, {})
        row.update({f"ref_{c}": rr.get(c, "") for c in C})
        row.update({"ref_t1_n": rr.get("t1_n", ""), "ref_notes": (rr.get("notes") or "").replace("\n", " ")})
        ad = adj.get(rid, {})
        row.update({"adjudication_category": ad.get("category", ""), "adjudication_theme": ad.get("theme", ""),
                    "adjudication_rationale": (ad.get("rationale") or "").replace("\n", " ")})
        out.append(row)
    cols = (["record_id", "title", "link", "tiers", "weight", "coder_a", "coder_b"]
            + [f"a_{c}" for c in C] + ["a_t1_n", "a_complete", "a_notes"]
            + [f"b_{c}" for c in C] + ["b_t1_n", "b_complete", "b_notes"]
            + [f"ref_{c}" for c in C] + ["ref_t1_n", "ref_notes",
                                        "adjudication_category", "adjudication_theme", "adjudication_rationale"])
    write_csv(OUT / "labels_batch1_coders.csv", out, cols)

    # the follow-up: 150 exclusions + 30 decoys, one reader
    excl = {r["record_id"] for r in read_csv(ARCHIVE / "queues" / "audit_excludes.csv")}
    decoys = {r["record_id"]: r for r in read_csv(ARCHIVE / "queues" / "audit_decoys.csv")}
    resolutions = {r["record_id"]: r for r in read_csv(OUT / "fulltext_resolutions.csv")} \
        if (OUT / "fulltext_resolutions.csv").exists() else {}
    out = []
    for f in sorted(AUDIT_LABELS.glob("*.json")):
        d = json.loads(f.read_text())
        d = d.get("data") if isinstance(d.get("data"), dict) else d
        rid = d["record_id"]
        if rid not in excl and rid not in decoys:
            continue
        e = pool.get(rid, {})
        m = WAS.search(d.get("notes") or "")
        orig = {c: ("" if v == "-" else v) for c, v in zip(C, m.groups())} if m else {c: d.get(c) or "" for c in C}
        res = resolutions.get(rid, {})
        out.append({"record_id": rid, "set": "screener_exclusion" if rid in excl else "decoy_screener_keep",
                    "title": e.get("title", ""), "link": link_of(e),
                    "fulltext_score": decoys.get(rid, {}).get("ft_score", ""),
                    **{f"reader_{c}": d.get(c) or "" for c in C},
                    "reader_t1_n": d.get("t1_n", ""), "flag": int(bool(d.get("flag"))),
                    "notes": (d.get("notes") or "").replace("\n", " "),
                    "labelled_at": d.get("labelled_at", ""), "last_changed": d.get("last_changed", ""),
                    "corrected_after_review": int(bool(m)),
                    **{f"original_{c}": orig[c] for c in C},
                    "fulltext_meets_criteria": res.get("meets_criteria", ""),
                    "fulltext_note": res.get("note", "")})
    cols = (["record_id", "set", "title", "link", "fulltext_score"] + [f"reader_{c}" for c in C]
            + ["reader_t1_n", "flag", "notes", "labelled_at", "last_changed", "corrected_after_review"]
            + [f"original_{c}" for c in C] + ["fulltext_meets_criteria", "fulltext_note"])
    write_csv(OUT / "labels_audit_reader.csv", out, cols)

    print(f"{len(rows):,} abstracts ({len(rows) - len(pool)} outside the current pool), {len(runs):,} runs "
          f"({len(missing)} records without runs), {len(batch1)} first-round records, {len(out)} follow-up records "
          f"-> {OUT.relative_to(ROOT)}")
    if missing:
        print("   no runs for:", " ".join(missing[:10]), file=sys.stderr)
    if not resolutions:
        print("   fulltext_resolutions.csv is missing: write it before running compare.py", file=sys.stderr)
    return 0


if __name__ == "__main__":
    sys.exit(main())
