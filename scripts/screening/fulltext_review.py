#!/usr/bin/env python3
"""Full-text decisions, quote checks and the human review queues.

    python3 -m scripts.screening.fulltext_review --prompt f0 [--mock] [--validation-n 200] [--spot 0.10]

From the full-text screener's runs for one prompt it derives, per paper and
tier, the verdict (common.decide: all true -> include, any false -> exclude,
else uncertain), checks every quote against the page text, and writes:

  screening/fulltext/T1/fulltext_decisions.jsonl   one line per paper
  screening/fulltext/T1/quote_checks.csv           one line per criterion quote
  screening/fulltext/T1/review_queue.csv           what a human reads, with the reason:
                                             model_exclude | high_uncertainty | quote_failed
                                             | uncertain | spotcheck; reviewer columns to fill
  screening/fulltext/T1/spotcheck_includes.csv     the seeded 10% of the model's inclusions
  screening/fulltext/T1/validation_sample.csv      up to --validation-n papers, split tune_seen /
                                             tune_dev / test (never redrawn once it exists)
  screening/fulltext/T1/validation_A.csv, _B.csv   the two reviewers' sheets for that sample
  screening/fulltext/T1/blind_sheet.csv            the test half: one author judges these before
                                             seeing the model's answers

A quote passes when its normalised first 100 characters occur in the cited page
or its neighbours (the same rule as the extraction audit, scripts/audit.py).
"""

import argparse
import json
import random
import sys
from collections import Counter
from pathlib import Path

if __package__ in (None, ""):
    sys.path.insert(0, str(Path(__file__).resolve().parents[2]))
    __package__ = "scripts.screening"

from ..textnorm import norm, page_map  # noqa: E402
from .common import (ALL_CRITERIA, CRITERIA, LABEL_COLS, decide, load_pool, read_csv,  # noqa: E402
                     write_csv, write_jsonl)
from .fulltext_screen import FULL, MODEL, TXT, load_set, request_hash  # noqa: E402
from .prompts import load_prompt  # noqa: E402

ROOT = Path(__file__).resolve().parents[2]
from ..paths import FULLTEXT_T1 as FULL, PDFS, PDF_DIR, TXT_DIR  # noqa: E402


def quote_found(quote, page, pmap):
    """(ok, reason). Reasons: ok | no_quote | no_page | page_out_of_range | not_found."""
    q = norm(quote or "")[:100]
    if not q:
        return False, "no_quote"
    if not page or page < 1:
        return False, "no_page"
    if page not in pmap:
        return False, "page_out_of_range"
    hay = "".join(pmap.get(p, "") for p in (page - 1, page, page + 1))
    return (True, "ok") if q in hay else (False, "not_found")


def decisions_from_store(store_dir):
    """{rid: decision} in the shape evaluate.metrics() expects, plus the evidence."""
    out = {}
    for f in sorted(store_dir.glob("*.jsonl")):
        if f.name == "batches.jsonl":
            continue
        runs = [json.loads(l) for l in f.open(encoding="utf-8")]
        ans = next((r["answer"] for r in reversed(runs) if r.get("answer")), None)
        if not ans:
            continue
        tiers = ans.get("_tiers") or [t for t in ("T1", "T2", "T3")]
        agg = {c: ans[c]["answer"] for t in tiers for c in CRITERIA[t] if c in ans}
        out[f.stem] = {"agg": agg, "decision": decide(agg, tiers), "tiers": tiers,
                       "per_run": {c: [agg[c]] for c in agg},
                       "unanimous": {c: True for c in agg},
                       "evidence": {c: ans[c] for t in tiers for c in CRITERIA[t] if c in ans},
                       "t1_n": ans["t1_n"]["value"] if isinstance(ans.get("t1_n"), dict) else -1,
                       "t1_n_evidence": ans.get("t1_n"),
                       "t2_measure": ans.get("t2_measure"), "t3_design": ans.get("t3_design"),
                       "t3_data_source": ans.get("t3_data_source"),
                       "language": ans.get("language"), "rationale": ans.get("rationale", ""),
                       "input": ans.get("_input"), "runs": 1, "errors": []}
    return out


def check_quotes(decisions):
    rows = []
    for rid, d in decisions.items():
        p = TXT / f"{rid}.txt"
        pmap = page_map(p.read_text(encoding="utf-8", errors="replace")) if p.exists() else {}
        for c, ev in d["evidence"].items():
            ok, why = quote_found(ev.get("quote"), ev.get("page"), pmap)
            rows.append({"rid": rid, "tier": c.split("_")[0].upper(), "criterion": c,
                         "answer": ev.get("answer"), "uncertainty": ev.get("uncertainty"),
                         "page": ev.get("page"), "ok": int(ok), "reason": why,
                         "quote": (ev.get("quote") or "")[:80]})
        ev = d.get("t1_n_evidence") or {}
        if "T1" in d["tiers"] and d["t1_n"] >= 0:
            ok, why = quote_found(ev.get("quote"), ev.get("page"), pmap)
            rows.append({"rid": rid, "tier": "T1", "criterion": "t1_n", "answer": d["t1_n"],
                         "uncertainty": "", "page": ev.get("page"), "ok": int(ok),
                         "reason": why, "quote": (ev.get("quote") or "")[:80]})
    return rows


def quote_report(ids):
    """Per record: uncertainty labels and failed quotes, as text for the tuning agent."""
    p = FULL / "quote_checks.csv"
    if not p.exists():
        return {}
    out = {}
    for r in read_csv(p):
        if r["rid"] not in set(ids):
            continue
        bits = out.setdefault(r["rid"], [])
        if r["uncertainty"] == "high" or not int(r["ok"]):
            bits.append(f"{r['criterion']}: uncertainty={r['uncertainty'] or '-'} "
                        f"quote={'ok' if int(r['ok']) else r['reason']}")
    return {rid: "EVIDENCE: " + "; ".join(bits) for rid, bits in out.items() if bits}


def main() -> int:
    ap = argparse.ArgumentParser(description=__doc__,
                                 formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--prompt", required=True, help="full-text prompt version whose runs to use")
    ap.add_argument("--model", default=MODEL)
    ap.add_argument("--effort", default="high")
    ap.add_argument("--mock", action="store_true")
    ap.add_argument("--validation-n", type=int, default=200)
    ap.add_argument("--spot", type=float, default=0.10, help="share of model inclusions to spot-check")
    ap.add_argument("--seed", type=int, default=20260919)
    a = ap.parse_args()

    prompt = load_prompt(a.prompt)
    store_dir = FULL / "llm" / f"{request_hash(prompt['text'])}_{'mock' if a.mock else a.model}_{a.effort}"
    if not store_dir.exists():
        raise SystemExit(f"no full-text runs under {store_dir}")
    pool = load_pool()
    decisions = decisions_from_store(store_dir)
    print(f"{store_dir.name}: {len(decisions):,} papers screened")

    checks = check_quotes(decisions)
    write_csv(FULL / "quote_checks.csv", checks,
              ["rid", "tier", "criterion", "answer", "uncertainty", "page", "ok", "reason", "quote"])
    failed = {r["rid"] for r in checks if not r["ok"]}
    high = {r["rid"] for r in checks if r["uncertainty"] == "high"}

    rows = []
    for rid, d in decisions.items():
        e = pool.get(rid, {})
        dec = d["decision"]
        rows.append({"record_id": rid, "title": e.get("title"), "doi": e.get("doi"),
                     "url": e.get("url"), "tiers": "|".join(d["tiers"]),
                     "verdicts": dec["verdicts"], "included_tiers": "|".join(dec["included_tiers"]),
                     "uncertain_tiers": "|".join(dec["fulltext_tiers"]),
                     "excluded": dec["excluded"], "reasons": dec["reasons"],
                     "exclusion_code": dec["exclusion_code"], "agg": d["agg"],
                     "t1_n": d["t1_n"],
                     "t2_measure": d["t2_measure"], "t3_design": d["t3_design"],
                     "t3_data_source": d["t3_data_source"], "language": d["language"],
                     "quote_failed": rid in failed, "high_uncertainty": rid in high,
                     "input": d["input"], "rationale": d["rationale"]})
    write_jsonl(FULL / "fulltext_decisions.jsonl", rows)

    rng = random.Random(a.seed)
    includes = sorted(r["record_id"] for r in rows if r["included_tiers"] and not r["excluded"])
    spot = set(rng.sample(includes, round(len(includes) * a.spot)))
    queue = []
    for r in rows:
        reasons = []
        if r["excluded"]:
            reasons.append("model_exclude")
        if r["high_uncertainty"]:
            reasons.append("high_uncertainty")
        if r["quote_failed"]:
            reasons.append("quote_failed")
        if r["uncertain_tiers"]:
            reasons.append("uncertain")
        if r["record_id"] in spot:
            reasons.append("spotcheck")
        if reasons:
            queue.append({**r, "reasons": "|".join(reasons),
                          "verdicts_text": json.dumps(r["verdicts"]),
                          "pdf_path": str(PDF_DIR / f"{r['record_id']}.pdf"),
                          "reviewer_include": "", "reviewer_tier": "", "reviewer_n": "",
                          "reviewer_notes": ""})
    qcols = ["record_id", "title", "tiers", "reasons", "verdicts_text", "t1_n", "url", "pdf_path",
             "reviewer_include", "reviewer_tier", "reviewer_n", "reviewer_notes"]
    write_csv(FULL / "review_queue.csv", queue, qcols)
    write_csv(FULL / "spotcheck_includes.csv", [q for q in queue if "spotcheck" in q["reasons"]], qcols)

    # validation sample: two reviewers, blind test half; never redrawn
    vs = FULL / "validation_sample.csv"
    if vs.exists():
        sample = read_csv(vs)
        print(f"validation sample exists ({len(sample)} papers); not redrawn")
    else:
        ids = sorted(decisions)
        k = min(a.validation_n, len(ids))
        pick = rng.sample(ids, k)
        n_test = round(k * 0.5)
        n_dev = round((k - n_test) * 0.3)
        sample = [{"record_id": rid,
                   "split": "test" if i < n_test else "tune_dev" if i < n_test + n_dev else "tune_seen",
                   "tiers": "|".join(decisions[rid]["tiers"])} for i, rid in enumerate(pick)]
        write_csv(vs, sample, ["record_id", "split", "tiers"])
        sheet = [{"record_id": s["record_id"], "title": pool.get(s["record_id"], {}).get("title"),
                  "tiers": s["tiers"],
                  "link": f"https://doi.org/{pool[s['record_id']]['doi']}"
                  if pool.get(s["record_id"], {}).get("doi") else "",
                  "pdf_path": str(PDF_DIR / f"{s['record_id']}.pdf"),
                  **{c: "" for c in LABEL_COLS}, "notes": ""} for s in sample]
        cols = ["record_id", "title", "tiers", "link", "pdf_path"] + LABEL_COLS + ["notes"]
        for name in ("validation_A.csv", "validation_B.csv"):
            write_csv(FULL / name, sheet, cols)
        write_csv(FULL / "blind_sheet.csv", [s for s in sheet
                                             if next(x["split"] for x in sample
                                                     if x["record_id"] == s["record_id"]) == "test"],
                  cols)
        print(f"validation sample: {k} papers ({n_test} test, judged blind by one author first; "
              f"{n_dev} tune_dev; {k - n_test - n_dev} tune_seen) -> validation_A/B.csv, blind_sheet.csv")

    c = Counter()
    for q in queue:
        for r in q["reasons"].split("|"):
            c[r] += 1
    print(f"decisions: {len(rows):,} papers; excluded {sum(r['excluded'] for r in rows):,}; "
          f"included in some tier {sum(1 for r in rows if r['included_tiers']):,}; "
          f"uncertain {sum(1 for r in rows if r['uncertain_tiers']):,}")
    print(f"quotes: {len(checks):,} checked, {sum(1 for r in checks if not r['ok']):,} failed")
    print(f"review queue: {len(queue):,} papers; reasons {dict(c)} -> review_queue.csv")
    return 0


if __name__ == "__main__":
    sys.exit(main())
