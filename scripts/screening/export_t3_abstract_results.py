#!/usr/bin/env python3
"""Export the Labour market effects (T3) abstract-screening data into screening/abstract/T3/.

    python3 -m scripts.screening.export_t3_abstract_results

A twin of export_t1_abstract_results.py. The folder holds six things and its compare.py reads
only them:
  abstracts.csv     every record the screener assesses: the records the T3 search retrieved
                    (in_pool = 1) plus the labelled records a later pool rebuild dropped (in_pool = 0)
  labels.csv        every human-labelled abstract, one row each: the labelled sample (`set`
                    labelled: 200 records, each labelled by two of three coders, columns a_* and
                    b_*, coders stopping at the first false; the reference ref_* is the gold label,
                    settled in the joint adjudication session or on the review page with the
                    adjudicator's rule that unclear stands against false; adjudication_category says whether the coders agreed or differed in verdict or reason).
                    fulltext_meets_criteria (yes / no) and fulltext_criterion_failed are the verdict
                    of the records read in full; they are typed into this file by hand and kept
                    across exports. The follow-up reading of screener exclusions (`set`
                    audit_exclusion / audit_decoy) is appended once it exists.
  llm_labels.csv    the screener's answers, one row per record and run (Gemini 3.1 Pro, prompt
                    t3v1, 5 runs per abstract): the labelled set until the pool is screened
  prompt_t3v1.md    the prompt as applied, verbatim
  compare.py        the comparison, written by hand
  tables/           its outputs for the manuscript
Everything else (the coders' pages and exports, the review files) is in archive/screening/abstract/T3/ at the repository root.
Nothing here is recomputed: the files are copies of screening/abstract/ data in one place.
"""

import glob
import json
import sys
from pathlib import Path

if __package__ in (None, ""):
    sys.path.insert(0, str(Path(__file__).resolve().parents[2]))
    __package__ = "scripts.screening"

from ..paths import ABSTRACT_T3, ARCHIVE as ARCHIVE_ROOT, ROOT  # noqa: E402
from .common import CRITERIA, SCREEN, apply_stop_rule, load_pool, read_csv, tri, write_csv  # noqa: E402
from .llm_screen import request_hash, schema_for  # noqa: E402
from .prompts import load_prompt  # noqa: E402

OUT = ABSTRACT_T3
PROMPT = "t3v1"
STORE = SCREEN / "llm" / "b86fd498d3_gemini-3.1-pro-preview_low"     # prompt t3v1, Gemini 3.1 Pro, effort low
ARCHIVE = ARCHIVE_ROOT / "screening" / "abstract" / "T3"
BATCH2 = ARCHIVE / "batch2"                                            # the second round's pages, exports and review files
C = list(CRITERIA["T3"])
FULLTEXT = ["fulltext_meets_criteria", "fulltext_criterion_failed"]     # typed by hand into labels.csv, kept across exports
LABEL_COLS = (["record_id", "set", "title", "link", "tiers", "weight", "coder_a", "coder_b"]
              + [f"a_{c}" for c in C] + ["a_notes"] + [f"b_{c}" for c in C] + ["b_notes"]
              + [f"ref_{c}" for c in C] + ["ref_notes", "adjudication_category", "fulltext_score"] + FULLTEXT)


def verdict_of(cells):
    vals = [cells.get(c, "") for c in C]
    return "exclude" if "false" in vals else "include" if vals and all(v == "true" for v in vals) else "full_text"


def category(a, b):
    """adjudicate.py's category from two coders' cells: verdict (the verdicts differ), reason (same
    verdict, different cells), agreed."""
    if verdict_of(a) != verdict_of(b):
        return "verdict"
    return "reason" if any(a.get(c, "") != b.get(c, "") for c in C) else "agreed"


def link_of(e):
    return f"https://doi.org/{e['doi']}" if e.get("doi") else (e.get("url") or "")


def second_round_labels():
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


def kept_fulltext(path):
    if not path.exists():
        return {}
    return {r["record_id"]: {k: r.get(k, "") for k in FULLTEXT} for r in read_csv(path) if any(r.get(k) for k in FULLTEXT)}


def main() -> int:
    OUT.mkdir(parents=True, exist_ok=True)
    pool = load_pool()
    t3_pool = {rid: e for rid, e in pool.items() if "T3" in (e.get("retrieved_by") or [])}
    sample = {r["record_id"]: r for r in read_csv(SCREEN / "labels_sample.csv") if r["stratum"] == "T3"}
    fulltext = kept_fulltext(OUT / "labels.csv")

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
    write_csv(OUT / "llm_labels.csv", runs, ["record_id", "run"] + C + ["rationale", "model", "at"])

    # the labelled sample: the coders, the reference, how it was settled, the full-text verdicts
    long = {(r["labeler"], r["record_id"]): r for r in read_csv(SCREEN / "labels_long.csv")}
    second = second_round_labels()
    asg = {r["record_id"]: r for r in read_csv(SCREEN / "labels_assignment.csv")}
    ref = {r["record_id"]: r for r in read_csv(SCREEN / "labels_reference.csv")}
    p2 = SCREEN / "labels_reference_batch2.csv"
    ref.update({r["record_id"]: r for r in read_csv(p2)} if p2.exists() else {})
    adj = {r["record_id"]: r for r in read_csv(SCREEN / "adjudication.csv")}
    out = []
    for s in sorted(sample.values(), key=lambda r: r["record_id"]):
        rid = s["record_id"]
        first = (s.get("batch") or "1") == "1"
        a, b = asg[rid]["coder_a"], asg[rid]["coder_b"]
        row = {k: "" for k in LABEL_COLS}
        row.update({"record_id": rid, "set": "labelled", "title": s["title"], "link": s["link"], "tiers": s["tiers"],
                    "weight": s["weight"], "coder_a": a, "coder_b": b})
        for tag, coder in (("a", a), ("b", b)):
            lr = (long.get((coder, rid)) if first else second.get((coder, rid))) or {}
            row.update({f"{tag}_{c}": lr.get(c, "") for c in C})
            row[f"{tag}_notes"] = (lr.get("notes") or "").replace("\n", " ")
        rr = ref.get(rid, {})
        row.update({f"ref_{c}": rr.get(c, "") for c in C})
        row["ref_notes"] = (rr.get("notes") or "").replace("\n", " ")
        row["adjudication_category"] = adj[rid]["category"] if first and rid in adj else category(
            {c: row[f"a_{c}"] for c in C}, {c: row[f"b_{c}"] for c in C})
        row.update(fulltext.get(rid, {}))
        out.append(row)
    write_csv(OUT / "labels.csv", out, LABEL_COLS)

    # the prompt as applied
    pr = load_prompt(PROMPT, check=False)
    (OUT / f"prompt_{PROMPT}.md").write_text(
        f"<!-- the Labour market effects abstract screener's system prompt, version {PROMPT}, request hash "
        f"{request_hash(pr['text'], schema_for(pr.get('tiers')))}; a copy of screening/abstract/prompts/{PROMPT}.md as applied -->\n\n" + pr["text"],
        encoding="utf-8")

    print(f"{len(rows):,} abstracts ({len(t3_pool):,} in the pool), {len(runs):,} runs on {len({r['record_id'] for r in runs})} records, "
          f"{len(out)} labelled records, {len(fulltext)} full-text verdicts kept, prompt {PROMPT} -> {OUT.relative_to(ROOT)}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
