#!/usr/bin/env python3
"""One page over the calibration papers by situation: for every recurring situation the rule check tagged
(students doing a work task, an AI that only scores, a per-recipient outcome, a pre/post design …), the
papers that present it with each coder's cell on the criterion it bears on, the authors' decision, the gold
cell, the judge's probability and reason, and the quotes it gave. For the clarification round.

    python3 -m scripts.screening.situations_page        # -> screening/fulltext/T1/situations.html
"""
import csv
import html
import json
import sys
from collections import defaultdict
from pathlib import Path

if __package__ in (None, ""):
    sys.path.insert(0, str(Path(__file__).resolve().parents[2]))
    __package__ = "scripts.screening"

from .calibration_review import TAGS  # noqa: E402

ROOT = Path(__file__).resolve().parents[2]
T1 = ROOT / "screening" / "fulltext" / "T1"
E = html.escape
CRITS = ["t1_ai_treatment", "t1_work_outcome", "t1_per_person_team", "t1_design"]
SHORT = {"t1_ai_treatment": "AI treatment", "t1_work_outcome": "work outcome", "t1_per_person_team": "per person", "t1_design": "design"}
BEARS = {"t1_work_outcome": ["students_work_task", "learning_outcome", "test_as_outcome", "laypeople_task", "language_learning", "subjective_only", "labour_market_outcome"],
         "t1_ai_treatment": ["non_generative_ai", "ai_vs_ai", "ai_vs_ai_training", "ai_alone", "ai_as_method"],
         "t1_per_person_team": ["recipient_outcome", "team_unit", "aggregate_unit", "firm_unit"],
         "t1_design": ["pre_post", "survey_or_descriptive", "protocol_or_review", "several_studies"]}
FIRST = ["students_work_task", "learning_outcome", "test_as_outcome", "non_generative_ai", "recipient_outcome", "subjective_only", "labour_market_outcome"]


def judge_reasons(rid):
    """Per criterion the reason of the judge run closest to the mean probability (the t1v2 store)."""
    stores = sorted((T1 / "llm").glob("*_gemini-3.1-pro-preview"))
    out = {}
    for st in stores[::-1]:
        f = st / f"{rid}.jsonl"
        if not f.exists():
            continue
        runs = [json.loads(l) for l in f.open() if l.strip()]
        judges = [r for r in runs if r["key"].startswith("judge:")]
        if not judges:
            continue
        h = judges[-1]["key"].split(":")[-1]
        latest = [r for r in judges if r["key"].endswith(h)]
        for c in CRITS:
            ps = [r["answer"][c]["p_met"] for r in latest]
            mean = sum(ps) / len(ps)
            best = min(latest, key=lambda r: abs(r["answer"][c]["p_met"] - mean))
            out[c] = (mean, best["answer"][c]["reason"])
        return out
    return out


def main() -> int:
    adj = {r["record_id"]: r for r in csv.DictReader((T1 / "calibration_adjudication.csv").open())}
    gold = {r["record_id"]: r for r in csv.DictReader((T1 / "calibration_gold.csv").open())}
    labels = defaultdict(list)
    for r in csv.DictReader((T1 / "calibration_labels.csv").open()):
        labels[r["record_id"]].append(r)
    decisions = defaultdict(list)
    for r in csv.DictReader((T1 / "calibration_decisions.csv").open()):
        decisions[r["record_id"]].append(r)
    scores = {}
    for l in (T1 / "fulltext_scores.jsonl").open():
        d = json.loads(l); scores[d["record_id"]] = d
    by_tag = defaultdict(list)
    for rid, r in adj.items():
        for t in (r.get("situations") or "").replace(";", "|").split("|"):
            t = t.strip()
            if t:
                by_tag[t].append(rid)
    tag_crit = {t: v[0] for t, v in TAGS.items()} if isinstance(TAGS, dict) else {t: c for c, ts in BEARS.items() for t in ts}
    order = FIRST + [t for t in sorted(by_tag, key=lambda t: -len(by_tag[t])) if t not in FIRST]
    desc = {t: (v[1] if isinstance(v, tuple) else v) for t, v in TAGS.items()} if isinstance(TAGS, dict) else {t: "" for t in TAGS}
    parts = []
    toc = "".join(f"<li><a href='#{E(t)}'>{E(t.replace('_', ' '))}</a> ({len(by_tag.get(t, []))})</li>" for t in order if by_tag.get(t))
    for t in order:
        rids = by_tag.get(t)
        if not rids:
            continue
        c = tag_crit.get(t, "t1_work_outcome")
        rows = []
        for rid in sorted(rids, key=lambda r: gold.get(r, {}).get("verdict", "")):
            g = gold.get(rid, {}); s = scores.get(rid, {}); jr = judge_reasons(rid)
            coders = "".join(f"<div><b>{E(l['coder'])}</b>: {E(l.get(c) or '—')}" + (f" <span class='mut'>— {E(l['notes'][:200])}</span>" if l.get("notes") else "") + "</div>" for l in labels.get(rid, []))
            dec = "".join(f"<div><b>JE</b> ({E(d['decided_at'])}): {E(d['value'])} <span class='mut'>— {E(d['note'][:200])}</span></div>" for d in decisions.get(rid, []) if d["criterion"] == c)
            p, why = jr.get(c, (None, ""))
            pj = float(s.get("judge", {}).get(c, float("nan"))) if s else float("nan")
            quotes = [q for q in s.get("quotes", []) if q["criterion"] == c][:3] if s else []
            qhtml = "".join(f"<li class='{E(q['side'])}'><span class='mut'>p. {q.get('page')} · {E(q['side'])}</span> “{E(q['quote'][:220])}”</li>" for q in quotes)
            pdf = ROOT / "data" / "pdfs" / "pdf" / f"{rid}.pdf"
            rows.append(f"<tr class='{E(g.get('verdict', ''))}'><td><a href='file://{E(str(pdf))}'>{E(rid)}</a><br>{E(g.get('title', adj[rid]['title'])[:90])}<br><span class='mut'>gold: {E(g.get('verdict', '?'))}; cell {E(g.get(c) or '—')} ({E(g.get(c + '_source') or '—')}); n {E(g.get('t1_n') or '?')}</span></td>"
                        f"<td>{coders or '<span class=mut>no coder label</span>'}{dec}</td>"
                        f"<td><b>{pj:.2f}</b> <span class='mut'>{E(why[:260])}</span><ul class='q'>{qhtml}</ul></td></tr>")
        parts.append(f"<h2 id='{E(t)}'>{E(t.replace('_', ' '))} <span class='mut'>({len(rids)} papers · bears on {E(SHORT[c])})</span></h2><p class='mut'>{E(str(desc.get(t, '')))}</p>"
                     f"<table><thead><tr><th>paper · gold</th><th>coders and decisions on {E(SHORT[c])}</th><th>judge (t1v2) on {E(SHORT[c])}: p, reason, quotes</th></tr></thead><tbody>{''.join(rows)}</tbody></table>")
    page = f"""<!doctype html><html lang="en"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width, initial-scale=1"><title>Situations in the calibration papers</title>
<style>body{{font:14px/1.45 -apple-system,Inter,sans-serif;color:#1f1f1f;margin:0;padding:24px max(16px,env(safe-area-inset-left)) 60px;max-width:1300px}} h1{{font-weight:500}} h2{{margin:36px 0 6px;font-weight:500;font-size:20px}}
table{{border-collapse:collapse;width:100%;font-size:13px}} th,td{{text-align:left;vertical-align:top;padding:6px 8px;border-bottom:1px solid #e3e3e3}} th{{background:#1f1f1f;color:#fff;font-weight:500}}
.mut{{color:#5f6368}} tr.include td:first-child{{border-left:4px solid #c1e2ff}} tr.exclude td:first-child{{border-left:4px solid #f6e1e9}} tr.open td:first-child{{border-left:4px solid #ddd}}
ul.q{{margin:4px 0 0;padding-left:16px}} li.supporting{{color:#1b6b3a}} li.questioning{{color:#a63d3d}} .toc li{{display:inline-block;margin:0 10px 4px 0}} a{{color:#0b57d0;text-decoration:none}}</style></head>
<body><h1>Situations in the calibration papers</h1>
<p class="mut">Every situation the rule check tagged on the 150 calibration papers, with each coder's cell on the criterion the situation bears on (and their note), the authors' decisions, the gold cell with its source, and the judge's probability and reason under t1v2 with its quotes. Rows: blue edge = gold include, pink = gold exclude, grey = open. Paper ids link to the local PDF.</p>
<ul class="toc">{toc}</ul>
{''.join(parts)}
</body></html>"""
    out = T1 / "situations.html"
    out.write_text(page, encoding="utf-8")
    print(f"{len(order)} situations -> {out.relative_to(ROOT)}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
