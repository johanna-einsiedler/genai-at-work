#!/usr/bin/env python3
"""Trial of an adversarial-evidence instruction for the full-text reader, on a few papers.

    python3 -m scripts.screening.fulltext_adversarial_trial --ids FILE [--judge-runs 3]

The reader's instruction today asks, per criterion, for supporting passages and for
questioning passages ("passages that speak against it", at least one when p_met < 0.5). The
variant makes the questioning side adversarial: whatever its p_met, the reader must search for
the strongest passages a sceptical reviewer would cite against its own call, quote them even
when it finds them unconvincing, and say in its reason why they do not change the call.

For each paper the variant is run as a first reading only (no convergence loop), its quotes are
checked against the PDF text exactly as in fulltext_judge.py, and the blind judge is run on the
verified passages. The baseline is the first reading of the main run and its judge check, read
from the main store. Calls go to their own store, screening/fulltext/T1/llm/adversarial_trial/, so the
main run is untouched. Writes screening/fulltext/T1/adversarial_trial.csv and prints the comparison.
"""

import argparse
import csv
import hashlib
import json
import statistics
import sys
from pathlib import Path

if __package__ in (None, ""):
    sys.path.insert(0, str(Path(__file__).resolve().parents[2]))
    __package__ = "scripts.screening"

from ..textnorm import norm  # noqa: E402
from .fulltext_judge import (CRITS, EXTRACT_HEAD, EXTRACT_RULES, EXTRACT_SCHEMA, FOUND, FULLTEXT,  # noqa: E402
                             JUDGE_SCHEMA, LABEL, MODEL, STORE, Cache, cached_call, check_quote, clamp,
                             criteria_text, evidence_block, judge_system, load_text, raw_pages, snap_quote)
from .llm_screen import gemini_client  # noqa: E402

TRIAL = STORE / "adversarial_trial"
OUT = FULLTEXT / "adversarial_trial.csv"

ADVERSARIAL = EXTRACT_RULES.replace(
    """- **questioning**: up to three passages that speak against it. When p_met is below 0.5
  give at least one. An absence cannot be quoted, so quote the passage that establishes
  what the paper does instead: its design, its outcome measure, its treatment or its
  participants.""",
    """- **questioning**: now argue against your own judgement. Whatever your p_met, search
  the paper for the strongest passages a sceptical reviewer would cite against your call:
  when p_met is at or above 0.5, passages showing the criterion is not met; when it is
  below, passages showing it is met. Quote up to three, even when you find them
  unconvincing, and give at least one. An absence cannot be quoted, so when nothing in
  the paper speaks against your call, quote the passage that would have to say otherwise:
  the design, the outcome measure, the treatment or the participants.""")
assert ADVERSARIAL != EXTRACT_RULES, "the questioning bullet changed; update the replacement"
ADVERSARIAL = ADVERSARIAL.replace(
    "- **reason**: one sentence.",
    "- **reason**: one sentence, which says why the questioning passages do not change your\n  judgement, or why they do.")


def adversarial_system():
    return EXTRACT_HEAD + criteria_text() + ADVERSARIAL


def read_once(rid, title, client, system, store_dir, label):
    raw, pages = load_text(rid)
    _, rpages = raw_pages(rid)
    if raw is None:
        return None
    cache = Cache(store_dir / f"{rid}.jsonl")
    ans = cached_call(cache, client, f"extract:{label}:", system, f"Title: {title}\n\nFull text:\n\n{raw}", EXTRACT_SCHEMA)
    pool = {c: {} for c in CRITS}
    quotes = []
    for c in CRITS:
        for side in ("supporting", "questioning"):
            for e in (ans.get(c) or {}).get(side) or []:
                q, pg = e.get("quote") or "", int(e.get("page") or 0)
                st = check_quote(q, pg, pages)
                rec = {"criterion": c, "side": side, "quote": q, "page": pg, "check": st}
                if st == "not_found":
                    hit = snap_quote(q, pg, rpages)
                    if hit:
                        rec.update(quote=hit[0], page=hit[1], check="snapped")
                quotes.append(rec)
                if rec["check"] in FOUND:
                    pool[c].setdefault(norm(rec["quote"]), {"quote": rec["quote"].strip(), "page": rec["page"]})
    return ans, quotes, pool, cache


def judge(cache, client, pool, runs):
    ev = evidence_block(pool)
    evh = hashlib.sha256(ev.encode()).hexdigest()[:12]
    out = []
    for r in range(1, runs + 1):
        j = cached_call(cache, client, f"judge:{r}:{evh}", judge_system(), ev, JUDGE_SCHEMA)
        out.append({c: clamp((j.get(c) or {}).get("p_met")) for c in CRITS})
    return {c: statistics.mean(x[c] for x in out) for c in CRITS}


def baseline(rid):
    """First reading and its judge check from the main store."""
    f = STORE / f"764c771f51_{MODEL}" / f"{rid}.jsonl"
    first, jcheck = None, None
    for line in f.open():
        r = json.loads(line)
        if r["key"] == "extract:1:":
            first = r["answer"]
        elif r["key"].startswith("judge_check:1:") and jcheck is None:
            jcheck = r["answer"]
    return first, jcheck


def main() -> int:
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--ids", required=True)
    ap.add_argument("--judge-runs", type=int, default=3)
    a = ap.parse_args()
    ids = [x for x in Path(a.ids).read_text().split() if x]
    titles = {}
    for line in (FULLTEXT.parent / "screening" / "decisions.jsonl").open():
        r = json.loads(line)
        titles[r["record_id"]] = r.get("title") or ""
    scores = {}
    for line in (FULLTEXT / "fulltext_scores.jsonl").open():
        r = json.loads(line)
        scores[r["record_id"]] = r
    TRIAL.mkdir(parents=True, exist_ok=True)
    client = gemini_client()
    rows = []
    for rid in ids:
        got = read_once(rid, titles.get(rid, ""), client, adversarial_system(), TRIAL, "adv")
        if not got:
            print(f"{rid}: no text", file=sys.stderr)
            continue
        ans, quotes, pool, cache = got
        jp = judge(cache, client, pool, a.judge_runs)
        first, jcheck = baseline(rid)
        row = {"record_id": rid, "title": titles.get(rid, "")[:80], "main_score": scores.get(rid, {}).get("score", "")}
        for c in CRITS:
            qs = [q for q in quotes if q["criterion"] == c]
            row[f"{c[3:]}_reader_base"] = clamp((first.get(c) or {}).get("p_met")) if first else ""
            row[f"{c[3:]}_reader_adv"] = clamp((ans.get(c) or {}).get("p_met"))
            row[f"{c[3:]}_judge_base"] = clamp((jcheck.get(c) or {}).get("p_met")) if jcheck else ""
            row[f"{c[3:]}_judge_adv"] = round(jp[c], 3)
            row[f"{c[3:]}_q_support"] = sum(q["side"] == "supporting" for q in qs)
            row[f"{c[3:]}_q_question"] = sum(q["side"] == "questioning" for q in qs)
            row[f"{c[3:]}_q_failed"] = sum(q["check"] == "not_found" for q in qs)
            row[f"{c[3:]}_reason_adv"] = (ans.get(c) or {}).get("reason", "")
        row["adv_min_judge"] = round(min(jp.values()), 3)
        rows.append(row)
        print(f"{rid} main {row['main_score']}: " + "  ".join(
            f"{c[3:6]} r {row[f'{c[3:]}_reader_base']}->{row[f'{c[3:]}_reader_adv']} j {row[f'{c[3:]}_judge_base']}->{row[f'{c[3:]}_judge_adv']}"
            for c in CRITS))
    with OUT.open("w", newline="", encoding="utf-8") as f:
        w = csv.DictWriter(f, fieldnames=list(rows[0].keys()))
        w.writeheader()
        w.writerows(rows)
    print(f"-> {OUT}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
