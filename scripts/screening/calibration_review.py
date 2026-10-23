#!/usr/bin/env python3
"""Review of the coders' full-text calibration labels before adjudication: per coder the
potential inconsistencies, the papers the coders disagree on, and every label a reader of the
criteria would question — as one offline page and a CSV of flags.

    python3 -m scripts.screening.calibration_review [--no-model] [--exports DIR]

Inputs: the coders' Metalens exports (search/fulltext/metalens/exports/, read as
calibration_collect does), the sample (search/fulltext/calibration_T1.csv), the model's reading
(search/fulltext/fulltext_scores.jsonl: judge probabilities, reasons, verified passages) and the
pool. A paper counts as labelled when all four criteria are answered or one is false.

Three kinds of flag:
  coder      per coder: labelled but not verified, verified with a criterion empty, flagged
             without a note, a hedging note, no sample size, a sample size far from the one
             the model found, and every criterion where the coder's call and the model's
             differ (with the model's reason and passages); plus, per model call pattern,
             whether the coder's verdicts split.
  pair       the double-coded papers where the two coders differ on a criterion or verdict.
  rule       a model pass (Gemini, --no-model skips it): given the criteria as written, the
             paper's abstract, the verified passages and the coder's labels and note, does any
             label contradict the criterion's text? Potential only; a human decides.

Writes search/fulltext/metalens/calibration_review.html and search/fulltext/calibration_review.csv.
The model pass is cached in search/fulltext/metalens/review_cache.jsonl.
"""

import argparse
import csv
import hashlib
import html
import json
import re
import sys
import threading
import time
from collections import Counter, defaultdict
from pathlib import Path

if __package__ in (None, ""):
    sys.path.insert(0, str(Path(__file__).resolve().parents[2]))
    __package__ = "scripts.screening"

from .calibration_collect import EXPORTS, FULL, read_exports  # noqa: E402
from .common import load_pool  # noqa: E402
from .fulltext_judge import CRITS, LABEL, criteria_text  # noqa: E402
from .metalens_preset import HELP  # noqa: E402

ROOT = Path(__file__).resolve().parents[2]
OUT_HTML = FULL / "metalens" / "calibration_review.html"
OUT_CSV = FULL / "calibration_review.csv"
CACHE = FULL / "metalens" / "review_cache.jsonl"
_LOCK = threading.Lock()
HEDGE = re.compile(r"\b(borderline|lean|unsure|not sure|uncertain|unclear|maybe|hard to say|difficult|\?)", re.I)
SHORT = {"t1_ai_treatment": "AI treatment", "t1_work_outcome": "work outcome", "t1_per_person_team": "per person",
         "t1_design": "design"}

RULE_SCHEMA = {"type": "object", "properties": {
    **{c: {"type": "object", "properties": {"consistent": {"type": "string", "enum": ["yes", "no", "uncertain"]},
                                             "rule": {"type": "string"}, "reason": {"type": "string"}},
           "required": ["consistent", "rule", "reason"]} for c in CRITS},
    "note_contradicts_label": {"type": "boolean"}, "note_comment": {"type": "string"}},
    "required": CRITS + ["note_contradicts_label", "note_comment"]}

RULE_PROMPT = """# Checking a coder's labels against the criteria

You are given the four Work experiments criteria of a systematic review, as written; one
paper's title and abstract; passages a reader quoted from its full text, per criterion; and
one coder's labels for the four criteria (true, false, or not answered), their sample-size
entry and their note. The coder read the full paper; you did not.

For each criterion the coder answered, say whether the label is consistent with the
criterion's text given what you see: `yes` when the text and the passages support the label,
`no` when the criterion's wording points the other way (quote the sentence of the criterion
at stake in `rule`, and say in one sentence why), `uncertain` when the passages do not let
you tell. An unanswered criterion is `yes` with an empty rule. Also say whether the coder's
note contradicts their own labels (a note saying "not a work outcome" under a true label, a
note that names a design the label denies), with a one-sentence comment.

Be sparing: a `no` means a careful reader of the criteria would likely have answered
otherwise, not that you would have weighed the paper differently. Where the coder read
something in the full text the passages do not show, prefer `uncertain` to `no`.

"""


# ------------------------------------------------------------------ inputs

def model_readings():
    out = {}
    p = FULL / "fulltext_scores.jsonl"
    if not p.exists():
        return out
    for line in p.open():
        r = json.loads(line)
        if r.get("status") == "done":
            out[r["record_id"]] = r
    return out


def labels_of(v):
    return {c: (v.get(c) or "") for c in CRITS}


def verdict(lab):
    vals = [lab[c] for c in CRITS]
    if any(x == "false" for x in vals):
        return "exclude"
    if all(x == "true" for x in vals):
        return "include"
    return "incomplete"


def labelled(lab):
    return verdict(lab) != "incomplete"


def model_call(m, c):
    return "true" if m["judge"][c] >= 0.5 else "false"


def model_verdict(m):
    return "include" if all(m["judge"][c] >= 0.5 for c in CRITS) else "exclude"


# ------------------------------------------------------------------ flags

def coder_flags(coder, rows, models):
    """rows: {rid: {values, status}} of one coder."""
    flags = []
    pattern_verdicts = defaultdict(Counter)
    for rid, g in rows.items():
        v, st = g["values"], g["status"] or "unverified"
        lab = labels_of(v)
        note = (v.get("review_notes") or "").strip()
        n = v.get("t1_n")
        m = models.get(rid)
        done = labelled(lab)
        if done and st == "unverified":
            flags.append((coder, rid, "coder", "unverified", "", "labelled but neither verified nor flagged"))
        if st == "verified" and not done:
            empty = [SHORT[c] for c in CRITS if not lab[c]]
            flags.append((coder, rid, "coder", "verified_incomplete", "", f"verified with no answer on {', '.join(empty)}"))
        if st == "flagged" and not note:
            flags.append((coder, rid, "coder", "flag_without_note", "", "flagged without a note"))
        if note and HEDGE.search(note):
            flags.append((coder, rid, "coder", "hedged_note", "", f"note hedges: “{note[:160]}”"))
        if done and verdict(lab) == "include":
            if n in (None, ""):
                flags.append((coder, rid, "coder", "n_missing", "t1_n", "included without a sample size"))
            elif m and m.get("t1_n", -1) > 0 and isinstance(n, (int, float)) and n > 0 and abs(n - m["t1_n"]) / max(n, m["t1_n"]) > 0.2:
                flags.append((coder, rid, "coder", "n_differs", "t1_n", f"n = {n}, the model read {m['t1_n']} (“{(m.get('t1_n_quote') or '')[:120]}”)"))
            elif m and m.get("t1_n", -1) > 0 and n == -1:
                flags.append((coder, rid, "coder", "n_differs", "t1_n", f"n = -1 (not stated), the model read {m['t1_n']} (“{(m.get('t1_n_quote') or '')[:120]}”)"))
        # a false after which later criteria were still answered is fine; a true on a criterion
        # after a false is a slip only when the coder's own verdict is include: skip
        if m:
            for c in CRITS:
                if lab[c] and lab[c] != model_call(m, c):
                    flags.append((coder, rid, "coder", "differs_from_model", c,
                                  f"{SHORT[c]}: coder {lab[c]}, model {m['judge'][c]:.2f} — {m['reasons_extractor'].get(c, '')[:200]}"))
            if done:
                pattern_verdicts["".join("T" if model_call(m, c) == "true" else "F" for c in CRITS)][verdict(lab)] += 1
    for pat, cnt in pattern_verdicts.items():
        if len(cnt) > 1:
            flags.append((coder, "", "coder", "verdicts_split", pat, f"on papers the model calls {pat} (AI, outcome, per-person, design) the coder's verdicts split: {dict(cnt)}"))
    return flags, pattern_verdicts


def pair_flags(by_coder, sample):
    out = []
    for rid, s in sample.items():
        a, b = s["primary"], s["second"]
        if not b or rid not in by_coder.get(a, {}) or rid not in by_coder.get(b, {}):
            continue
        la, lb = labels_of(by_coder[a][rid]["values"]), labels_of(by_coder[b][rid]["values"])
        if not (labelled(la) and labelled(lb)):
            continue
        diff = [c for c in CRITS if la[c] and lb[c] and la[c] != lb[c]]
        if diff or verdict(la) != verdict(lb):
            out.append({"record_id": rid, "a": a, "b": b, "la": la, "lb": lb, "diff": diff,
                        "va": verdict(la), "vb": verdict(lb)})
    return out


# ------------------------------------------------------------------ the model pass

def rule_check(client, cache, coder, rid, v, pool_e, m):
    lab = labels_of(v)
    key = hashlib.sha256(json.dumps([coder, rid, lab, v.get("t1_n"), v.get("review_notes")], sort_keys=True).encode()).hexdigest()[:16]
    if key in cache:
        return cache[key]["answer"]
    from ..extraction.llm import call
    passages = []
    for c in CRITS:
        passages.append(f"## {LABEL[c]}")
        items = (m or {}).get("evidence", {}).get(c) or []
        passages += [f"- (page {e['page']}) “{e['quote']}”" for e in items] or ["(no passage)"]
    user = (f"Title: {pool_e.get('title', '')}\n\nAbstract: {pool_e.get('abstract', '')}\n\n# Passages quoted from the full text\n\n"
            + "\n".join(passages) + "\n\n# The coder's labels\n\n"
            + "\n".join(f"- {LABEL[c]}: {lab[c] or 'not answered'}" for c in CRITS)
            + f"\n- sample size: {v.get('t1_n')}\n- note: {v.get('review_notes') or '(none)'}\n")
    ans, err, usage = call(client, RULE_PROMPT + criteria_text(), user, RULE_SCHEMA, max_tokens=4000)
    if ans is None:
        return None
    cache[key] = {"key": key, "coder": coder, "record_id": rid, "answer": ans, "at": time.strftime("%Y-%m-%dT%H:%M:%S")}
    with _LOCK, CACHE.open("a") as f:
        f.write(json.dumps(cache[key], ensure_ascii=False) + "\n")
    return ans


# ------------------------------------------------------------------ page

CSS = """
body{font:15px/1.45 -apple-system,Segoe UI,Helvetica,Arial,sans-serif;margin:0;padding:0 18px 60px;color:#1d1d1b;background:#fbfaf7}
main{max-width:1100px;margin:0 auto}h1{font-size:1.4rem;margin:22px 0 4px}h2{font-size:1.15rem;border-bottom:1px solid #ddd;padding-bottom:4px;margin:30px 0 10px}
h3{font-size:1rem;margin:18px 0 6px}.mut{color:#6b6a66}.small{font-size:13px}table{border-collapse:collapse;font-size:14px}th,td{text-align:left;padding:4px 8px;border-bottom:1px solid #e4e1da;vertical-align:top}
.card{background:#fff;border:1px solid #e2dfd7;border-radius:8px;padding:12px 14px;margin:10px 0}.card h4{margin:0 0 4px;font-size:1rem}
.lab{display:inline-block;padding:1px 7px;border-radius:9px;font-size:12px;border:1px solid #ccc;margin-right:4px}.true{color:#2d7d46;border-color:#2d7d46}.false{color:#b23a3a;border-color:#b23a3a}.na{color:#999}
.flag{color:#b7791f}.bad{color:#b23a3a}.q{font-size:13px;color:#444;margin:2px 0 2px 12px}.abs{font-size:13px;color:#333}
details summary{cursor:pointer}.tabs a{margin-right:14px}
"""


def lab_html(lab):
    return " ".join(f'<span class="lab {lab[c] or "na"}">{SHORT[c]}: {lab[c] or "—"}</span>' for c in CRITS)


def model_html(m):
    if not m:
        return '<span class="mut">no model reading</span>'
    parts = []
    for c in CRITS:
        parts.append(f'<div><b>{SHORT[c]}</b> p = {m["judge"][c]:.2f} <span class="mut small">{html.escape(m["reasons_extractor"].get(c, ""))}</span>')
        for e in (m.get("evidence") or {}).get(c, [])[:3]:
            parts.append(f'<div class="q">p. {e["page"]}: “{html.escape(e["quote"][:300])}”</div>')
        parts.append("</div>")
    return "".join(parts)


def build_page(by_coder, sample, models, pool, flags, pairs, rules, counts):
    def esc(x):
        return html.escape(str(x))
    out = [f"<!doctype html><html><head><meta charset='utf-8'><title>Calibration review</title><style>{CSS}</style></head><body><main>",
           "<h1>Full-text calibration — review of the coders' labels</h1>",
           f"<div class='mut'>{time.strftime('%Y-%m-%d')} · exports in search/fulltext/metalens/exports/ · model reading: fulltext_scores.jsonl</div>",
           "<p class='tabs'><a href='#pairs'>Coders disagree</a><a href='#coders'>Per coder</a><a href='#rules'>Against the criteria</a></p>",
           "<h2>Progress</h2><table><tr><th>coder</th><th>papers</th><th>labelled</th><th>verified / flagged</th><th>include / exclude</th><th>agrees with the model (cells)</th></tr>"]
    for coder, c in counts.items():
        out.append(f"<tr><td>{coder}</td><td>{c['papers']}</td><td>{c['labelled']}</td><td>{c['verified']} / {c['flagged']}</td><td>{c['include']} / {c['exclude']}</td><td>{c['agree']} / {c['cells']}</td></tr>")
    out.append("</table>")
    # pairs
    out.append(f"<h2 id='pairs'>Papers the two coders disagree on ({len(pairs)})</h2>")
    if not pairs:
        out.append("<p class='mut'>none yet (double-coded papers labelled by both)</p>")
    for p in pairs:
        rid, e, m = p["record_id"], pool.get(p["record_id"]) or {}, models.get(p["record_id"])
        link = f"https://doi.org/{e['doi']}" if e.get("doi") else (e.get("url") or "")
        va, vb = by_coder[p["a"]][rid]["values"], by_coder[p["b"]][rid]["values"]
        out.append(f"<div class='card'><h4>{esc(e.get('title') or rid)} <a class='small' href='{esc(link)}'>link</a></h4>"
                   f"<div class='small mut'>{rid} · differ on: {', '.join(SHORT[c] for c in p['diff']) or 'the verdict only'} · model: {model_verdict(m) if m else '?'}</div>"
                   f"<div><b>{p['a']}</b> ({p['va']}): {lab_html(p['la'])} n = {esc(va.get('t1_n'))}<div class='small'>{esc(va.get('review_notes') or '')}</div></div>"
                   f"<div><b>{p['b']}</b> ({p['vb']}): {lab_html(p['lb'])} n = {esc(vb.get('t1_n'))}<div class='small'>{esc(vb.get('review_notes') or '')}</div></div>"
                   f"<details><summary>abstract</summary><div class='abs'>{esc(e.get('abstract') or '')}</div></details>"
                   f"<details><summary>the model's reading</summary>{model_html(m)}</details>")
        for coder in (p["a"], p["b"]):
            r = rules.get((coder, rid))
            if r:
                nos = [(c, r[c]) for c in CRITS if r[c]["consistent"] == "no"]
                if nos or r.get("note_contradicts_label"):
                    out.append(f"<div class='small flag'>rule check, {coder}: " + "; ".join(f"{SHORT[c]} — {esc(x['reason'])} (rule: “{esc(x['rule'][:160])}”)" for c, x in nos)
                               + (f"; note contradicts labels: {esc(r.get('note_comment', ''))}" if r.get("note_contradicts_label") else "") + "</div>")
        out.append("</div>")
    # per coder
    out.append("<h2 id='coders'>Per coder</h2>")
    for coder in sorted(by_coder):
        fl = [f for f in flags if f[0] == coder]
        out.append(f"<h3>{coder}</h3>")
        kinds = Counter(f[3] for f in fl)
        out.append("<div class='small mut'>" + ", ".join(f"{k}: {n}" for k, n in kinds.most_common()) + "</div>")
        for kind in ("verdicts_split", "verified_incomplete", "unverified", "flag_without_note", "hedged_note", "n_missing", "n_differs", "differs_from_model"):
            items = [f for f in fl if f[3] == kind]
            if not items:
                continue
            out.append(f"<details{' open' if kind in ('verdicts_split', 'verified_incomplete', 'n_differs') else ''}><summary>{kind.replace('_', ' ')} ({len(items)})</summary><table>")
            for f in items:
                e = pool.get(f[1]) or {}
                out.append(f"<tr><td class='small'>{f[1]}</td><td class='small'>{esc((e.get('title') or '')[:90])}</td><td class='small'>{esc(f[5])}</td></tr>")
            out.append("</table></details>")
    # rules
    nos_all = [(coder, rid, c, r[c]) for (coder, rid), r in rules.items() for c in CRITS if r[c]["consistent"] == "no"]
    unc_all = [(coder, rid, c) for (coder, rid), r in rules.items() for c in CRITS if r[c]["consistent"] == "uncertain"]
    notes_bad = [(coder, rid, r.get("note_comment", "")) for (coder, rid), r in rules.items() if r.get("note_contradicts_label")]
    out.append(f"<h2 id='rules'>Labels a reader of the criteria would question ({len(nos_all)} cells, {len(unc_all)} uncertain, {len(notes_bad)} notes)</h2>")
    out.append("<p class='small mut'>A model pass over the criteria text, the abstract, the quoted passages and the coder's labels and note; it did not read the full paper. Potential only.</p>")
    for coder in sorted(by_coder):
        items = [x for x in nos_all if x[0] == coder]
        out.append(f"<h3>{coder} ({len(items)})</h3>")
        for _, rid, c, x in items:
            e = pool.get(rid) or {}
            lab = labels_of(by_coder[coder][rid]["values"])
            out.append(f"<div class='card'><h4>{esc(e.get('title') or rid)}</h4><div class='small mut'>{rid} · {lab_html(lab)}</div>"
                       f"<div><b>{SHORT[c]}</b>: {esc(x['reason'])}</div><div class='small mut'>rule: “{esc(x['rule'])}”</div>"
                       f"<div class='small'>note: {esc(by_coder[coder][rid]['values'].get('review_notes') or '(none)')}</div>"
                       f"<details><summary>the model's reading</summary>{model_html(models.get(rid))}</details></div>")
        for _, rid, comment in [x for x in notes_bad if x[0] == coder]:
            e = pool.get(rid) or {}
            out.append(f"<div class='card'><h4>{esc(e.get('title') or rid)}</h4><div class='small mut'>{rid}</div><div class='flag'>note vs labels: {esc(comment)}</div>"
                       f"<div class='small'>note: {esc(by_coder[coder][rid]['values'].get('review_notes') or '')}</div></div>")
    out.append("</main></body></html>")
    return "\n".join(out)


# ------------------------------------------------------------------ main

def main() -> int:
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--exports", default=str(EXPORTS))
    ap.add_argument("--no-model", action="store_true")
    a = ap.parse_args()
    sample = {r["record_id"]: r for r in csv.DictReader((FULL / "calibration_T1.csv").open()) if r["role"] == "sample"}
    got = read_exports(a.exports)
    by_coder = defaultdict(dict)
    for (coder, rid), g in got.items():
        by_coder[coder][rid] = g
    models, pool = model_readings(), load_pool()
    flags, counts = [], {}
    for coder, rows in sorted(by_coder.items()):
        fl, _ = coder_flags(coder, rows, models)
        flags += fl
        labs = {rid: labels_of(g["values"]) for rid, g in rows.items()}
        cells = [(labs[rid][c], model_call(models[rid], c)) for rid in rows if rid in models for c in CRITS if labs[rid][c]]
        counts[coder] = {"papers": len(rows), "labelled": sum(labelled(l) for l in labs.values()),
                         "verified": sum(1 for g in rows.values() if g["status"] == "verified"),
                         "flagged": sum(1 for g in rows.values() if g["status"] == "flagged"),
                         "include": sum(verdict(l) == "include" for l in labs.values()),
                         "exclude": sum(verdict(l) == "exclude" for l in labs.values()),
                         "agree": sum(x == y for x, y in cells), "cells": len(cells)}
    pairs = pair_flags(by_coder, sample)
    for p in pairs:
        flags.append((f"{p['a']}+{p['b']}", p["record_id"], "pair", "coders_differ", ",".join(p["diff"]),
                      f"{p['a']} {p['va']} vs {p['b']} {p['vb']}; differ on {', '.join(SHORT[c] for c in p['diff']) or 'verdict'}"))
    rules = {}
    if not a.no_model:
        from ..extraction.llm import client as make_client
        cache = {}
        if CACHE.exists():
            for line in CACHE.open():
                r = json.loads(line)
                cache[r["key"]] = r
        client = make_client()
        todo = [(coder, rid) for coder, rows in by_coder.items() for rid, g in rows.items() if labelled(labels_of(g["values"]))]
        print(f"rule check: {len(todo)} labelled (coder, paper) pairs, about 3k input tokens each")
        from concurrent.futures import ThreadPoolExecutor, as_completed

        def work(coder, rid):
            try:
                return coder, rid, rule_check(client, cache, coder, rid, by_coder[coder][rid]["values"], pool.get(rid) or {}, models.get(rid))
            except Exception as e:
                print(f"   {coder} {rid}: {str(e)[:120]}", file=sys.stderr)
                return coder, rid, None
        with ThreadPoolExecutor(max_workers=4) as ex:
            for k, fut in enumerate(as_completed([ex.submit(work, c, r) for c, r in todo]), 1):
                coder, rid, r = fut.result()
                if r:
                    rules[(coder, rid)] = r
                    for c in CRITS:
                        if r[c]["consistent"] == "no":
                            flags.append((coder, rid, "rule", "contradicts_criterion", c, f"{SHORT[c]}: {r[c]['reason']} [rule: {r[c]['rule'][:140]}]"))
                    if r.get("note_contradicts_label"):
                        flags.append((coder, rid, "rule", "note_contradicts_label", "", r.get("note_comment", "")))
                if k % 25 == 0:
                    print(f"   {k}/{len(todo)}")
    OUT_HTML.parent.mkdir(parents=True, exist_ok=True)
    OUT_HTML.write_text(build_page(by_coder, sample, models, pool, flags, pairs, rules, counts), encoding="utf-8")
    with OUT_CSV.open("w", newline="", encoding="utf-8") as f:
        w = csv.writer(f)
        w.writerow(["coder", "record_id", "kind", "flag", "criterion", "detail"])
        w.writerows(flags)
    for coder, c in counts.items():
        print(f"{coder}: {c['labelled']}/{c['papers']} labelled ({c['verified']} verified, {c['flagged']} flagged); "
              f"include {c['include']}, exclude {c['exclude']}; agrees with the model on {c['agree']}/{c['cells']} cells")
    kinds = Counter((f[2], f[3]) for f in flags)
    print("flags:", ", ".join(f"{k[1]} {n}" for k, n in kinds.most_common()))
    print(f"-> {OUT_HTML.relative_to(ROOT)} and {OUT_CSV.relative_to(ROOT)}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
