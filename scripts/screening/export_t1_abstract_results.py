#!/usr/bin/env python3
"""Export the final Work experiments (T1) abstract-screening data into screening/abstract/T1/.

    python3 -m scripts.screening.export_t1_abstract_results

The folder holds six things and its compare.py reads only them:
  abstracts.csv     every record the screener assessed: the Work experiments pool (in_pool = 1)
                    plus the labelled and audited records a later pool rebuild dropped (in_pool = 0)
  labels.csv        every human-labelled abstract, one row each: the labelled sample (`set`
                    labelled: both coders' labels, columns a_* and b_*, and the adjudicated
                    reference ref_*, the gold label, with the adjudication rationale) and the
                    follow-up reading by one author (`set` audit_exclusion, a random 150 screener
                    exclusions, and audit_decoy, 30 screener keeps scored >= 0.9 at full text, mixed
                    in unmarked: the reader's labels after the blind consistency review are the gold
                    label ref_*, the labels before it are original_*). Coders stop at the first
                    false, so later criteria are blank. fulltext_meets_criteria (yes / no) and
                    fulltext_criterion_failed are the verdict of the records read in full; they are
                    typed into this file by hand and kept across exports.
  llm_labels.csv    the screener's answers, one row per record and run (Gemini 3.1 Pro, prompt
                    t1v0, 5 runs per abstract): the four criteria, the sample size it read, its
                    rationale
  prompt_t1v0.md    the prompt as applied, verbatim
  compare.py        the comparison, written by hand
  tables/           its outputs for the manuscript
Everything else (the audit sheets and pages, the earlier files) is in archive/.
Nothing here is recomputed: the files are copies of screening/abstract/ data in one place.
"""

import json
import re
import sys
from pathlib import Path

if __package__ in (None, ""):
    sys.path.insert(0, str(Path(__file__).resolve().parents[2]))
    __package__ = "scripts.screening"

from ..paths import ABSTRACT_T1, ABSTRACTS, ROOT  # noqa: E402
from .common import SCREEN, load_pool, read_csv, write_csv  # noqa: E402
from .llm_screen import request_hash, schema_for  # noqa: E402
from .prompts import load_prompt  # noqa: E402

OUT = ABSTRACT_T1
PROMPT = "t1v0"
STORE = SCREEN / "llm" / "8c17a4b271_gemini-3.1-pro-preview_default"   # prompt t1v0, Gemini 3.1 Pro
ARCHIVE = ABSTRACT_T1 / "archive"      # the audit sheets and pages, moved there when the stage closed
AUDIT_LABELS = ARCHIVE / "labelling_audit" / "exports" / "artifact" / "labels"
C = ["t1_ai_treatment", "t1_work_outcome", "t1_per_person_team", "t1_design"]
WAS = re.compile(r"was ai_treatment=(\S+) work_outcome=(\S+) per_person_team=(\S+) design=(\S+)")
FULLTEXT = ["fulltext_meets_criteria", "fulltext_criterion_failed"]     # typed by hand into labels.csv, kept across exports
LABEL_COLS = (["record_id", "set", "title", "link", "tiers", "weight", "split", "coder_a", "coder_b"]
              + [f"a_{c}" for c in C] + ["a_t1_n", "a_notes"] + [f"b_{c}" for c in C] + ["b_t1_n", "b_notes"]
              + [f"ref_{c}" for c in C] + ["ref_t1_n", "ref_notes", "adjudication_category", "adjudication_theme",
                                          "adjudication_rationale"]
              + [f"original_{c}" for c in C] + ["corrected_after_review", "fulltext_score"] + FULLTEXT)


def link_of(e):
    return f"https://doi.org/{e['doi']}" if e.get("doi") else (e.get("url") or "")


def kept_fulltext(path):
    """The hand-typed full-text verdicts of the existing labels.csv, by record (empty before the first export)."""
    if not path.exists():
        return {}
    return {r["record_id"]: {k: r.get(k, "") for k in FULLTEXT} for r in read_csv(path) if any(r.get(k) for k in FULLTEXT)}


def main() -> int:
    OUT.mkdir(parents=True, exist_ok=True)
    pool = load_pool(ABSTRACTS / "T1_pool.jsonl")
    sample = {r["record_id"]: r for r in read_csv(SCREEN / "labels_sample.csv")}
    labelled = [r for r in sample.values() if r["stratum"] == "T1"]
    dropped = {}
    p = ABSTRACTS / "T1_pool_dropped.jsonl"
    if p.exists():
        for line in p.open():
            e = json.loads(line)
            dropped[e["record_id"]] = e
    excl = {r["record_id"] for r in read_csv(ARCHIVE / "queues" / "audit_excludes.csv")}
    decoys = {r["record_id"]: r for r in read_csv(ARCHIVE / "queues" / "audit_decoys.csv")}
    fulltext = kept_fulltext(OUT / "labels.csv")

    # abstracts: the pool, plus labelled and audited records no longer in it
    ids = list(pool) + [r["record_id"] for r in labelled if r["record_id"] not in pool]
    ids += [rid for rid in list(excl) + list(decoys) if rid not in ids]
    rows = []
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
    title = {r["record_id"]: r["title"] for r in rows}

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
            runs.append({"record_id": rid, "run": r["run"], **{c: a.get(c, "") for c in C}, "t1_n": a.get("t1_n", ""),
                         "rationale": (a.get("rationale") or "").replace("\n", " "),
                         "model": (r.get("usage") or {}).get("model_version", ""), "at": r.get("at", "")})
    runs.sort(key=lambda r: (r["record_id"], r["run"]))
    write_csv(OUT / "llm_labels.csv", runs, ["record_id", "run"] + C + ["t1_n", "rationale", "model", "at"])

    # the labels: the labelled sample (both coders, the reference, the adjudication) and the follow-up reading
    long = {(r["labeler"], r["record_id"]): r for r in read_csv(SCREEN / "labels_long.csv")}
    asg = {r["record_id"]: r for r in read_csv(SCREEN / "labels_assignment.csv")}
    ref = {r["record_id"]: r for r in read_csv(SCREEN / "labels_reference.csv")}
    adj = {r["record_id"]: r for r in read_csv(SCREEN / "adjudication.csv")}
    out = []
    for s in sorted(labelled, key=lambda r: r["record_id"]):
        rid = s["record_id"]
        a, b = asg[rid]["coder_a"], asg[rid]["coder_b"]
        row = {k: "" for k in LABEL_COLS}
        row.update({"record_id": rid, "set": "labelled", "title": s["title"], "link": s["link"], "tiers": s["tiers"],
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
        row.update(fulltext.get(rid, {}))
        out.append(row)
    n_labelled = len(out)
    for f in sorted(AUDIT_LABELS.glob("*.json")):
        d = json.loads(f.read_text())
        d = d.get("data") if isinstance(d.get("data"), dict) else d
        rid = d["record_id"]
        if rid not in excl and rid not in decoys:
            continue
        e = pool.get(rid) or dropped.get(rid) or {}
        m = WAS.search(d.get("notes") or "")
        orig = {c: ("" if v == "-" else v) for c, v in zip(C, m.groups())} if m else {c: d.get(c) or "" for c in C}
        row = {k: "" for k in LABEL_COLS}
        row.update({"record_id": rid, "set": "audit_exclusion" if rid in excl else "audit_decoy",
                    "title": e.get("title") or title.get(rid, ""), "link": link_of(e), "tiers": "T1", "coder_a": "reader",
                    **{f"a_{c}": d.get(c) or "" for c in C}, "a_t1_n": d.get("t1_n", ""),
                    "a_notes": (d.get("notes") or "").replace("\n", " "),
                    **{f"ref_{c}": d.get(c) or "" for c in C}, "ref_t1_n": d.get("t1_n", ""),
                    **{f"original_{c}": orig[c] for c in C}, "corrected_after_review": int(bool(m)),
                    "fulltext_score": decoys.get(rid, {}).get("ft_score", "")})
        row.update(fulltext.get(rid, {}))
        out.append(row)
    write_csv(OUT / "labels.csv", out, LABEL_COLS)

    # the prompt as applied
    p = load_prompt(PROMPT, check=False)
    (OUT / f"prompt_{PROMPT}.md").write_text(
        f"<!-- the Work experiments abstract screener's system prompt, version {PROMPT}, request hash "
        f"{request_hash(p['text'], schema_for(p.get('tiers')))}; a copy of screening/abstract/prompts/{PROMPT}.md as applied -->\n\n" + p["text"],
        encoding="utf-8")

    print(f"{len(rows):,} abstracts ({len(rows) - len(pool)} outside the current pool), {len(runs):,} runs "
          f"({len(missing)} records without runs), {n_labelled} labelled and {len(out) - n_labelled} follow-up records, "
          f"{len(fulltext)} full-text verdicts kept, prompt {PROMPT} -> {OUT.relative_to(ROOT)}")
    if missing:
        print("   no runs for:", " ".join(missing[:10]), file=sys.stderr)
    return 0


if __name__ == "__main__":
    sys.exit(main())
