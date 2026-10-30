#!/usr/bin/env python3
"""Export the final Work experiments (T1) abstract-screening data into screening/abstract/T1/.

    python3 -m scripts.screening.export_t1_abstract_results

The folder holds five things and its compare.py reads only them:
  labels.csv        every human-labelled abstract, one row each: the first labelling round (`set`
                    batch1: both coders' labels, columns a_* and b_*, and the adjudicated reference
                    ref_*, the gold label, with the adjudication rationale) and the follow-up
                    reading by one author (`set` audit_exclusion, a random 150 screener exclusions,
                    and audit_decoy, 30 screener keeps scored >= 0.9 at full text, mixed in unmarked:
                    the reader's labels after the blind consistency review are the gold label ref_*,
                    the labels before it are original_*). Coders stop at the first false, so later
                    criteria are blank. The fulltext_* columns carry the verdict of the records read
                    in full (screening/fulltext/T1/fulltext_resolutions.csv, written by hand).
  llm_labels.csv    the screener's answers, one row per record and run (Gemini 3.1 Pro, prompt
                    t1v0, 5 runs per abstract): the four criteria, the sample size it read, its
                    rationale; in_pool marks the 3,508 records of the Work experiments pool (the
                    labelled records a later pool rebuild dropped carry 0)
  prompt_t1v0.md    the prompt as applied, verbatim
  compare.py        the comparison, written by hand
  tables/           its outputs for the manuscript
Everything else (the abstracts, the audit sheets and pages, the earlier files) is in archive/.
Nothing here is recomputed: the files are copies of screening/abstract/ data in one place.
"""

import json
import re
import sys
from pathlib import Path

if __package__ in (None, ""):
    sys.path.insert(0, str(Path(__file__).resolve().parents[2]))
    __package__ = "scripts.screening"

from ..paths import ABSTRACT_T1, ABSTRACTS, FULLTEXT_T1, ROOT  # noqa: E402
from .common import SCREEN, load_pool, read_csv, write_csv  # noqa: E402
from .llm_screen import request_hash, schema_for  # noqa: E402
from .prompts import PROMPTS, load_prompt  # noqa: E402

OUT = ABSTRACT_T1
PROMPT = "t1v0"
STORE = SCREEN / "llm" / "8c17a4b271_gemini-3.1-pro-preview_default"   # prompt t1v0, Gemini 3.1 Pro
ARCHIVE = ABSTRACT_T1 / "archive"      # the audit sheets and pages, moved there when the stage closed
AUDIT_LABELS = ARCHIVE / "labelling_audit" / "exports" / "artifact" / "labels"
RESOLUTIONS = FULLTEXT_T1 / "fulltext_resolutions.csv"
C = ["t1_ai_treatment", "t1_work_outcome", "t1_per_person_team", "t1_design"]
WAS = re.compile(r"was ai_treatment=(\S+) work_outcome=(\S+) per_person_team=(\S+) design=(\S+)")
LABEL_COLS = (["record_id", "set", "title", "link", "tiers", "weight", "split", "coder_a", "coder_b"]
              + [f"a_{c}" for c in C] + ["a_t1_n", "a_notes"] + [f"b_{c}" for c in C] + ["b_t1_n", "b_notes"]
              + [f"ref_{c}" for c in C] + ["ref_t1_n", "ref_notes", "adjudication_category", "adjudication_theme",
                                          "adjudication_rationale"]
              + [f"original_{c}" for c in C] + ["corrected_after_review", "fulltext_score",
                                               "fulltext_meets_criteria", "fulltext_criterion_failed", "fulltext_note", "fulltext_judged_on"])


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
    resolutions = {r["record_id"]: r for r in read_csv(RESOLUTIONS)} if RESOLUTIONS.exists() else {}
    excl = {r["record_id"] for r in read_csv(ARCHIVE / "queues" / "audit_excludes.csv")}
    decoys = {r["record_id"]: r for r in read_csv(ARCHIVE / "queues" / "audit_decoys.csv")}

    # the screener's runs: the pool, plus labelled and audited records a later pool rebuild dropped
    ids = list(pool) + [r["record_id"] for r in batch1 if r["record_id"] not in pool]
    ids += [rid for rid in list(excl) + list(decoys) if rid not in ids]
    title = {rid: (pool.get(rid) or dropped.get(rid) or {}).get("title") or sample.get(rid, {}).get("title", "") for rid in ids}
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
            runs.append({"record_id": rid, "in_pool": int(rid in pool), "title": title[rid], "run": r["run"],
                         **{c: a.get(c, "") for c in C}, "t1_n": a.get("t1_n", ""),
                         "rationale": (a.get("rationale") or "").replace("\n", " "),
                         "model": (r.get("usage") or {}).get("model_version", ""), "at": r.get("at", "")})
    for rid in missing:                                     # a pool record without runs: a row without a run, so the file lists the pool
        runs.append({"record_id": rid, "in_pool": int(rid in pool), "title": title[rid], "run": "", **{c: "" for c in C},
                     "t1_n": "", "rationale": "", "model": "", "at": ""})
    runs.sort(key=lambda r: (r["record_id"], r["run"]))
    write_csv(OUT / "llm_labels.csv", runs, ["record_id", "in_pool", "title", "run"] + C + ["t1_n", "rationale", "model", "at"])

    # the labels: the first round (both coders, the reference, the adjudication) and the follow-up reading
    long = {(r["labeler"], r["record_id"]): r for r in read_csv(SCREEN / "labels_long.csv")}
    asg = {r["record_id"]: r for r in read_csv(SCREEN / "labels_assignment.csv")}
    ref = {r["record_id"]: r for r in read_csv(SCREEN / "labels_reference.csv")}
    adj = {r["record_id"]: r for r in read_csv(SCREEN / "adjudication.csv")}
    out = []
    for s in sorted(batch1, key=lambda r: r["record_id"]):
        rid = s["record_id"]
        a, b = asg[rid]["coder_a"], asg[rid]["coder_b"]
        row = {k: "" for k in LABEL_COLS}
        row.update({"record_id": rid, "set": "batch1", "title": s["title"], "link": s["link"], "tiers": s["tiers"],
                    "weight": s["weight"], "split": s["split"], "coder_a": a, "coder_b": b})
        for tag, coder in (("a", a), ("b", b)):
            lr = long.get((coder, rid), {})
            row.update({f"{tag}_{c}": lr.get(c, "") for c in C})
            row.update({f"{tag}_t1_n": lr.get("t1_n", ""), f"{tag}_notes": (lr.get("notes") or "").replace("\n", " ")})
        rr = ref.get(rid, {})
        row.update({f"ref_{c}": rr.get(c, "") for c in C})
        row.update({"ref_t1_n": rr.get("t1_n", ""), "ref_notes": (rr.get("notes") or "").replace("\n", " ")})
        ad = adj.get(rid, {})
        row.update({"adjudication_category": ad.get("category", ""), "adjudication_theme": ad.get("theme", ""),
                    "adjudication_rationale": (ad.get("rationale") or "").replace("\n", " ")})
        res = resolutions.get(rid, {})
        row.update({"fulltext_meets_criteria": res.get("meets_criteria", ""), "fulltext_criterion_failed": res.get("criterion_failed", ""),
                    "fulltext_note": (res.get("note") or "").replace("\n", " "), "fulltext_judged_on": res.get("judged_on", "")})
        out.append(row)
    n_batch1 = len(out)
    for f in sorted(AUDIT_LABELS.glob("*.json")):
        d = json.loads(f.read_text())
        d = d.get("data") if isinstance(d.get("data"), dict) else d
        rid = d["record_id"]
        if rid not in excl and rid not in decoys:
            continue
        e = pool.get(rid) or dropped.get(rid) or {}
        m = WAS.search(d.get("notes") or "")
        orig = {c: ("" if v == "-" else v) for c, v in zip(C, m.groups())} if m else {c: d.get(c) or "" for c in C}
        res = resolutions.get(rid, {})
        row = {k: "" for k in LABEL_COLS}
        row.update({"record_id": rid, "set": "audit_exclusion" if rid in excl else "audit_decoy",
                    "title": e.get("title", ""), "link": link_of(e), "tiers": "T1", "coder_a": "reader",
                    **{f"a_{c}": d.get(c) or "" for c in C}, "a_t1_n": d.get("t1_n", ""),
                    "a_notes": (d.get("notes") or "").replace("\n", " "),
                    **{f"ref_{c}": d.get(c) or "" for c in C}, "ref_t1_n": d.get("t1_n", ""),
                    **{f"original_{c}": orig[c] for c in C}, "corrected_after_review": int(bool(m)),
                    "fulltext_score": decoys.get(rid, {}).get("ft_score", ""),
                    "fulltext_meets_criteria": res.get("meets_criteria", ""), "fulltext_criterion_failed": res.get("criterion_failed", ""),
                    "fulltext_note": (res.get("note") or "").replace("\n", " "), "fulltext_judged_on": res.get("judged_on", "")})
        out.append(row)
    write_csv(OUT / "labels.csv", out, LABEL_COLS)

    # the prompt as applied
    p = load_prompt(PROMPT, check=False)
    (OUT / f"prompt_{PROMPT}.md").write_text(
        f"<!-- the Work experiments abstract screener's system prompt, version {PROMPT}, request hash "
        f"{request_hash(p['text'], schema_for(p.get('tiers')))}; a copy of screening/abstract/prompts/{PROMPT}.md as applied -->\n\n" + p["text"],
        encoding="utf-8")

    print(f"{len(runs):,} runs on {len({r['record_id'] for r in runs}):,} records ({len(missing)} without runs), "
          f"{n_batch1} first-round and {len(out) - n_batch1} follow-up records, prompt {PROMPT} -> {OUT.relative_to(ROOT)}")
    if missing:
        print("   no runs for:", " ".join(missing[:10]), file=sys.stderr)
    if not resolutions:
        print(f"   {RESOLUTIONS.relative_to(ROOT)} is missing: write it before running compare.py", file=sys.stderr)
    return 0


if __name__ == "__main__":
    sys.exit(main())
