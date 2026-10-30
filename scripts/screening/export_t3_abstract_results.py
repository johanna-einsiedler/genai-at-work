#!/usr/bin/env python3
"""Export the Labour market effects (T3) abstract-screening data into screening/abstract/T3/.

    python3 -m scripts.screening.export_t3_abstract_results

A twin of export_t1_abstract_results.py. The folder holds five things and its compare.py reads
only them:
  labels.csv        every human-labelled abstract, one row each: `set` batch1 (100 records drawn
                    with the first sample, settled in the joint adjudication) and batch2 (the 100
                    of the October 2026 top-up, settled on the review page with the adjudicator's
                    rule that unclear stands against false); both coders' labels (a_*, b_*; coders
                    stop at the first false) and the reference ref_*, the gold label, with how it
                    was settled. The fulltext_* columns carry the verdict of the records read in
                    full (screening/fulltext/T3/fulltext_resolutions.csv, written by hand). The
                    follow-up reading of screener exclusions (set audit_exclusion / audit_decoy)
                    is appended once it exists.
  llm_labels.csv    the screener's answers, one row per record and run (Gemini 3.1 Pro, prompt
                    t3v1, 5 runs per abstract): the labelled set until the pool is screened;
                    in_pool marks the records the T3 search retrieved
  prompt_t3v1.md    the prompt as applied, verbatim
  compare.py        the comparison, written by hand
  tables/           its outputs for the manuscript
Everything else (the abstracts, the batch-2 pages, exports and review files) is in archive/.
Nothing here is recomputed: the files are copies of screening/abstract/ data in one place.
"""

import glob
import json
import sys
from pathlib import Path

if __package__ in (None, ""):
    sys.path.insert(0, str(Path(__file__).resolve().parents[2]))
    __package__ = "scripts.screening"

from ..paths import ABSTRACT_T3, FULLTEXT_T1, ROOT  # noqa: E402
from .common import CRITERIA, SCREEN, apply_stop_rule, load_pool, read_csv, tri, write_csv  # noqa: E402
from .llm_screen import request_hash, schema_for  # noqa: E402
from .prompts import load_prompt  # noqa: E402

OUT = ABSTRACT_T3
PROMPT = "t3v1"
STORE = SCREEN / "llm" / "b86fd498d3_gemini-3.1-pro-preview_low"     # prompt t3v1, Gemini 3.1 Pro, effort low
ARCHIVE = ABSTRACT_T3 / "archive"
BATCH2 = ARCHIVE / "batch2"                                            # the batch-2 pages, exports and review files
RESOLUTIONS = FULLTEXT_T1.parent / "T3" / "fulltext_resolutions.csv"
C = list(CRITERIA["T3"])
LABEL_COLS = (["record_id", "set", "title", "link", "tiers", "weight", "split", "coder_a", "coder_b"]
              + [f"a_{c}" for c in C] + ["a_notes"] + [f"b_{c}" for c in C] + ["b_notes"]
              + [f"ref_{c}" for c in C] + ["ref_notes", "settled_by", "adjudication_category", "adjudication_rationale",
                                          "fulltext_meets_criteria", "fulltext_criterion_failed", "fulltext_note", "fulltext_judged_on"])


def link_of(e):
    return f"https://doi.org/{e['doi']}" if e.get("doi") else (e.get("url") or "")


def batch2_labels():
    """{(coder, record_id): {criterion: value, notes}} from the newest export per coder, the stop rule applied."""
    out = {}
    for f in sorted(glob.glob(str(BATCH2 / "labelling" / "batch2" / "labels_*.json"))):     # sorted by name: the newest date wins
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
    title = lambda rid: (pool.get(rid) or {}).get("title") or sample.get(rid, {}).get("title", "")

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
            runs.append({"record_id": rid, "in_pool": int(rid in t3_pool), "title": title(rid), "run": r["run"],
                         **{c: a.get(c, "") for c in C}, "rationale": (a.get("rationale") or "").replace("\n", " "),
                         "model": (r.get("usage") or {}).get("model_version", ""), "at": r.get("at", "")})
    screened = {r["record_id"] for r in runs}
    for rid in t3_pool:                                     # the pool records not screened yet: a row without a run, so the file lists the pool
        if rid not in screened:
            runs.append({"record_id": rid, "in_pool": 1, "title": title(rid), "run": "", **{c: "" for c in C}, "rationale": "", "model": "", "at": ""})
    runs.sort(key=lambda r: (r["record_id"], r["run"]))
    write_csv(OUT / "llm_labels.csv", runs, ["record_id", "in_pool", "title", "run"] + C + ["rationale", "model", "at"])

    # both labelling batches: the coders, the reference, how it was settled, the full-text verdicts
    long = {(r["labeler"], r["record_id"]): r for r in read_csv(SCREEN / "labels_long.csv")}
    b2 = batch2_labels()
    asg = {r["record_id"]: r for r in read_csv(SCREEN / "labels_assignment.csv")}
    ref = {r["record_id"]: r for r in read_csv(SCREEN / "labels_reference.csv")}
    p2 = SCREEN / "labels_reference_batch2.csv"
    ref.update({r["record_id"]: r for r in read_csv(p2)} if p2.exists() else {})
    adj = {r["record_id"]: r for r in read_csv(SCREEN / "adjudication.csv")}
    p = BATCH2 / "t3_label_review_batch2_resolution.csv"
    res2 = {r["record_id"]: r for r in read_csv(p)} if p.exists() else {}
    resolutions = {r["record_id"]: r for r in read_csv(RESOLUTIONS)} if RESOLUTIONS.exists() else {}
    out = []
    for s in sorted(sample.values(), key=lambda r: ((r.get("batch") or "1"), r["record_id"])):
        rid = s["record_id"]
        batch = s.get("batch") or "1"
        a, b = asg[rid]["coder_a"], asg[rid]["coder_b"]
        row = {k: "" for k in LABEL_COLS}
        row.update({"record_id": rid, "set": f"batch{batch}", "title": s["title"], "link": s["link"], "tiers": s["tiers"],
                    "weight": s["weight"], "split": s["split"], "coder_a": a, "coder_b": b})
        for tag, coder in (("a", a), ("b", b)):
            lr = (b2.get((coder, rid)) if batch != "1" else long.get((coder, rid))) or {}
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
            row.update({"settled_by": rs.get("how", ""), "adjudication_rationale": (rs.get("note") or "").replace("\n", " ")})
        res = resolutions.get(rid, {})
        row.update({"fulltext_meets_criteria": res.get("meets_criteria", ""), "fulltext_criterion_failed": res.get("criterion_failed", ""),
                    "fulltext_note": (res.get("note") or "").replace("\n", " "), "fulltext_judged_on": res.get("judged_on", "")})
        out.append(row)
    write_csv(OUT / "labels.csv", out, LABEL_COLS)

    # the prompt as applied
    pr = load_prompt(PROMPT, check=False)
    (OUT / f"prompt_{PROMPT}.md").write_text(
        f"<!-- the Labour market effects abstract screener's system prompt, version {PROMPT}, request hash "
        f"{request_hash(pr['text'], schema_for(pr.get('tiers')))}; a copy of screening/abstract/prompts/{PROMPT}.md as applied -->\n\n" + pr["text"],
        encoding="utf-8")

    bad = [rid for rid in resolutions if rid not in sample or resolutions[rid].get("meets_criteria") not in ("yes", "no")]
    if bad:
        print(f"! {RESOLUTIONS.relative_to(ROOT)}: records not in the labelled set or without a yes/no: {bad}")
    print(f"{sum(1 for r in runs if r['run']):,} runs on {len(screened)} records (pool {len(t3_pool):,}), {len(out)} labelled records, "
          f"{len(resolutions)} full-text resolutions, prompt {PROMPT} -> {OUT.relative_to(ROOT)}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
