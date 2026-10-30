#!/usr/bin/env python3
"""Export the Labour market effects (T3) abstract-screening data into screening/abstract/T3/.

    python3 -m scripts.screening.export_t3_abstract_results

A twin of export_t1_abstract_results.py. The folder is self-contained: its compare.py reads
only the files written here. Files:
  abstracts.csv            every record the screener assesses: the T3 pool (records the T3 search
                           retrieved, in_pool = 1) plus the labelled T3 records a later pool rebuild
                           dropped (in_pool = 0)
  llm_runs.csv             the screener's answers, one row per record and run (prompt t3v1, Gemini
                           3.1 Pro, 5 runs each): the labelled set until the pool is screened
  labels_coders.csv        the 200 labelled T3 records of both batches: both coders' labels (coders
                           stop at the first false), the reference and how it was settled (batch 1:
                           the joint adjudication; batch 2: the review page and the adjudicator's
                           rule, see batch_reference.py)
  fulltext_resolutions.csv records whose abstract label was unclear and that were read in full, with
                           the verdict (written by hand; this script only checks it)
Nothing here is recomputed: the files are copies of screening/abstract/ data in one place.
"""

import glob
import json
import sys
from pathlib import Path

if __package__ in (None, ""):
    sys.path.insert(0, str(Path(__file__).resolve().parents[2]))
    __package__ = "scripts.screening"

from ..paths import ABSTRACT_T3  # noqa: E402
from .common import CRITERIA, SCREEN, apply_stop_rule, load_pool, read_csv, tri, write_csv  # noqa: E402

OUT = ABSTRACT_T3
STORE = SCREEN / "llm" / "b86fd498d3_gemini-3.1-pro-preview_low"     # prompt t3v1, Gemini 3.1 Pro, effort low
BATCH2 = ABSTRACT_T3 / "labelling" / "batch2"
C = list(CRITERIA["T3"])


def link_of(e):
    return f"https://doi.org/{e['doi']}" if e.get("doi") else (e.get("url") or "")


def batch2_labels():
    """{(coder, record_id): {criterion: value, notes}} from the newest export per coder, the stop rule applied."""
    out = {}
    for f in sorted(glob.glob(str(BATCH2 / "labels_*.json"))):          # sorted by name: the newest date wins
        d = json.loads(Path(f).read_text(encoding="utf-8"))
        coder = d.get("coder") or Path(f).stem.split("_")[1]
        for r in d["records"]:
            agg = {c: tri(r.get(c)) for c in C if tri(r.get(c))}
            out[(coder, r["record_id"])] = {**{c: "" for c in C}, **apply_stop_rule(agg, ["T3"]),
                                            "notes": (r.get("notes") or "").replace("\n", " ")}
    return out


def main() -> int:
    OUT.mkdir(parents=True, exist_ok=True)
    pool = load_pool()
    t3_pool = {rid: e for rid, e in pool.items() if "T3" in (e.get("retrieved_by") or [])}
    sample = {r["record_id"]: r for r in read_csv(SCREEN / "labels_sample.csv") if r["stratum"] == "T3"}

    # abstracts: the T3 pool, plus labelled records no longer in it
    rows = []
    for rid in list(t3_pool) + [r for r in sample if r not in t3_pool]:
        e = pool.get(rid) or {}
        s = sample.get(rid, {})
        rows.append({"record_id": rid, "in_pool": int(rid in t3_pool), "title": e.get("title") or s.get("title", ""),
                     "abstract": e.get("abstract") or "", "doi": e.get("doi") or "",
                     "link": link_of(e) if e else s.get("link", ""), "venue": e.get("venue") or "",
                     "year": (e.get("date") or "")[:4], "retrieved_by": "|".join(e.get("retrieved_by") or ["T3"]),
                     "predatory_list": e.get("predatory_list") or ""})
    write_csv(OUT / "abstracts.csv", rows, ["record_id", "in_pool", "title", "abstract", "doi", "link", "venue",
                                            "year", "retrieved_by", "predatory_list"])

    # the screener's runs, whatever records the store holds (the labelled set, then the pool)
    runs = []
    for f in sorted(STORE.glob("*.jsonl")):
        rid = f.stem
        if rid not in t3_pool and rid not in sample:
            continue
        for line in f.open():
            r = json.loads(line)
            a = r.get("answer")
            if not a or r.get("error"):
                continue
            runs.append({"record_id": rid, "run": r["run"], **{c: a.get(c, "") for c in C},
                         "rationale": (a.get("rationale") or "").replace("\n", " "),
                         "model": (r.get("usage") or {}).get("model_version", ""), "at": r.get("at", "")})
    runs.sort(key=lambda r: (r["record_id"], r["run"]))
    write_csv(OUT / "llm_runs.csv", runs, ["record_id", "run"] + C + ["rationale", "model", "at"])

    # both labelling batches: the coders, the reference, how it was settled
    long = {(r["labeler"], r["record_id"]): r for r in read_csv(SCREEN / "labels_long.csv")}
    b2 = batch2_labels()
    asg = {r["record_id"]: r for r in read_csv(SCREEN / "labels_assignment.csv")}
    ref = {r["record_id"]: r for r in read_csv(SCREEN / "labels_reference.csv")}
    ref.update({r["record_id"]: r for r in read_csv(OUT / "labels_reference_batch2.csv")} if (OUT / "labels_reference_batch2.csv").exists() else {})
    adj = {r["record_id"]: r for r in read_csv(SCREEN / "adjudication.csv")}
    res2 = {r["record_id"]: r for r in read_csv(OUT / "t3_label_review_batch2_resolution.csv")} \
        if (OUT / "t3_label_review_batch2_resolution.csv").exists() else {}
    out = []
    for s in sorted(sample.values(), key=lambda r: ((r.get("batch") or "1"), r["record_id"])):
        rid = s["record_id"]
        batch = s.get("batch") or "1"
        a, b = asg[rid]["coder_a"], asg[rid]["coder_b"]
        row = {"record_id": rid, "batch": batch, "title": s["title"], "link": s["link"], "split": s["split"],
               "weight": s["weight"], "coder_a": a, "coder_b": b}
        for tag, coder in (("a", a), ("b", b)):
            lr = b2.get((coder, rid)) if batch != "1" else long.get((coder, rid), {})
            lr = lr or {}
            row.update({f"{tag}_{c}": lr.get(c, "") for c in C})
            row[f"{tag}_notes"] = (lr.get("notes") or "").replace("\n", " ")
        rr = ref.get(rid, {})
        row.update({f"ref_{c}": rr.get(c, "") for c in C})
        row["ref_notes"] = (rr.get("notes") or "").replace("\n", " ")
        if batch == "1":
            ad = adj.get(rid, {})
            row.update({"settled_by": "joint adjudication" if ad.get("category") in ("verdict", "reason", "flagged") else "agreement",
                        "adjudication_category": ad.get("category", ""),
                        "adjudication_rationale": (ad.get("rationale") or "").replace("\n", " ")})
        else:
            rs = res2.get(rid, {})
            row.update({"settled_by": rs.get("how", ""), "adjudication_category": "",
                        "adjudication_rationale": (rs.get("note") or "").replace("\n", " ")})
        out.append(row)
    cols = (["record_id", "batch", "title", "link", "split", "weight", "coder_a", "coder_b"]
            + [f"a_{c}" for c in C] + ["a_notes"] + [f"b_{c}" for c in C] + ["b_notes"]
            + [f"ref_{c}" for c in C] + ["ref_notes", "settled_by", "adjudication_category", "adjudication_rationale"])
    write_csv(OUT / "labels_coders.csv", out, cols)

    # the hand-written resolutions, checked only
    p = OUT / "fulltext_resolutions.csv"
    n_res = len(read_csv(p)) if p.exists() else 0
    if p.exists():
        bad = [r["record_id"] for r in read_csv(p) if r["record_id"] not in sample or r.get("meets_criteria") not in ("yes", "no")]
        if bad:
            print(f"! fulltext_resolutions.csv: records not in the labelled set or without a yes/no: {bad}")
    print(f"-> {OUT.relative_to(OUT.parents[2])}: abstracts {len(rows)} ({len(t3_pool)} in the pool), runs {len(runs)} "
          f"on {len({r['record_id'] for r in runs})} records, labels {len(out)}, full-text resolutions {n_res}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
