#!/usr/bin/env python3
"""One page over the design cells on which two extraction runs disagree: per field its definition, how often the
runs differ, the value pairs, a suggested decision rule, and every disagreeing cell with both runs' quotes.

    python3 -m scripts.extraction.design_disagreements            # -> labeling/split/design_disagreements.html
    python3 -m scripts.extraction.design_disagreements --run r2
"""
import argparse
import html
import json
import sys
from collections import Counter, defaultdict
from datetime import date
from pathlib import Path

if __package__ in (None, ""):
    sys.path.insert(0, str(Path(__file__).resolve().parents[2]))
    __package__ = "scripts.extraction"

from . import taxonomy as T  # noqa: E402
from .stability import SPLIT, STUDY_FIELDS, TASK_FIELDS, ARM_FIELDS, value_of  # noqa: E402

E = html.escape
LEVEL = {**{f: "study" for f in STUDY_FIELDS}, **{f: "task" for f in TASK_FIELDS}, **{f: "arm" for f in ARM_FIELDS}}

RULES = {
    "sample_expertise": "Nearly every disagreement is expert against intermediate or mixed for people working in the occupation (consultants, physicians, developers, managers). Suggested rule: anyone employed in the occupation the task belongs to is <b>expert</b>, whatever their seniority; students in the field and staff the paper itself calls junior are <b>intermediate</b>; people with no training in the domain (the general public, crowdworkers, students outside the field) are <b>novice</b>; <b>mixed</b> only when the paper reports a split across these levels; <b>not_applicable</b> only when the task has no domain.",
    "task_label": "The pairs are a text whose purpose has a category of its own (persuasion, advising, summarizing, forecasting) against the generic label (writing, data analysis, problem solving). Suggested rule: the label follows the purpose of the output, not its medium, and the specific category wins over the generic one; <b>writing</b> only when the text itself is the product. Pooled tasks (\"all tasks pooled\") are a level problem, not a label problem.",
    "focus_topic": "Every disagreement is about adding a second or third topic (\"other\", \"substitute_complement\") beside a shared one. Suggested rule: code the question the introduction states, one quote per topic, and never add <b>other</b> beside a category that fits.",
    "sample_population_type": "Ten of the pairs are <b>other</b> against <b>general_population</b> for job applicants and teams of adults. Suggested rule: <b>other</b> only when the paper's own term fits no category; people recruited outside a platform and outside an occupation are <b>general_population</b>; platform recruits are <b>crowdworkers_online_panel</b> whatever the nationality or age filter.",
    "ai_model": "Free text: the differences are wording (\"Copilot in Bing\" against \"Microsoft's Copilot in Bing\"). To be normalised in code, not a guidance problem; one real disagreement (none against GPT-4).",
    "sample_size": "Enrolled against analysed counts. Suggested rule: the analysed sample behind the main estimate.",
    "ai_role": "<b>other</b> against <b>open_ended_assistance</b>: suggested rule: a general-purpose chatbot the participant may use as they like is open_ended_assistance; other only with the paper's own term.",
}


def title_of(rid):
    try:
        return json.load(open(SPLIT / rid / "record.json")).get("title") or rid
    except Exception:
        return rid


def fmt(v):
    v = value_of(v)
    if v is None or v == "":
        return "<span class='muted'>—</span>"
    if isinstance(v, (list, tuple)):
        return ", ".join(E(str(x)) for x in v) or "<span class='muted'>[]</span>"
    return E(str(v))


def cell(fieldobj):
    """A design cell: its value with the quote and page the run gave."""
    if not isinstance(fieldobj, dict):
        return fmt(fieldobj), "", None
    q = fieldobj.get("quote") or ""
    extra = f" <span class='muted'>(proposed: {E(str(fieldobj['proposed']))})</span>" if fieldobj.get("proposed") else ""
    return fmt(fieldobj.get("value")) + extra, q, fieldobj.get("page")


def gather(run):
    rows = defaultdict(list)                                           # field -> [(rid, unit, where, primary cell, run cell)]
    n = Counter()
    for sj in sorted(SPLIT.glob("*/stability.json")):
        rid = sj.parent.name
        S = json.load(open(sj))
        if S.get("run") != run:
            continue
        PD = json.load(open(sj.parent / "design.json")); RD = json.load(open(sj.parent / "runs" / run / "design.json"))
        PE = json.load(open(sj.parent / "estimands.json"))
        tasks = {t["task_id"]: t for t in PE["tasks"]}; arms = {a["arm_id"]: a for a in PE["arms"]}
        al = S["alignment"]; rinv_t = {v: k for k, v in al["tid_map"].items()}; rinv_a = {v: k for k, v in al["aid_map"].items()}
        ps, rs = PD.get("study") or {}, RD.get("study") or {}
        for f in STUDY_FIELDS:
            if f in ps or f in rs:
                n[f] += 1
                if value_of(ps.get(f)) != value_of(rs.get(f)):
                    rows[f].append((rid, "study", "", ps.get(f), rs.get(f)))
        ptasks = {t.get("task_id"): t for t in PD.get("tasks") or []}; rtasks = {t.get("task_id"): t for t in RD.get("tasks") or []}
        for tid, t in ptasks.items():
            rt = rtasks.get(rinv_t.get(tid))
            if not rt:
                continue
            tname = tasks.get(tid, {}).get("name", "")
            for f in TASK_FIELDS:
                if f in t or f in rt:
                    n[f] += 1
                    if value_of(t.get(f)) != value_of(rt.get(f)):
                        rows[f].append((rid, f"task {tid}", tname, t.get(f), rt.get(f)))
            parms = {a.get("arm_id"): a for a in t.get("arms") or []}; rarms = {a.get("arm_id"): a for a in rt.get("arms") or []}
            for aid, a in parms.items():
                ra = rarms.get(rinv_a.get(aid))
                if not ra:
                    continue
                arm = arms.get(aid, {})
                where = f"{arm.get('label', '')} — {arm.get('sample', '')}".strip(" —")
                for f in ARM_FIELDS:
                    if f in a or f in ra:
                        n[f] += 1
                        if value_of(a.get(f)) != value_of(ra.get(f)):
                            rows[f].append((rid, f"task {tid}, arm {aid}", where, a.get(f), ra.get(f)))
    return rows, n


CSS = """
body{font:15px/1.45 -apple-system,Helvetica,Arial,sans-serif;color:#222;max-width:1180px;margin:24px auto;padding:0 18px}
h1{font-size:22px;margin:0 0 4px} h2{font-size:18px;margin:34px 0 6px;padding-top:10px;border-top:2px solid #ddd}
.lead{color:#555;margin:0 0 14px} .muted{color:#888} .def{background:#f6f6f2;border-left:3px solid #c9c9b8;padding:8px 12px;margin:8px 0;font-size:14px}
.rule{background:#eef4ff;border-left:3px solid #7a9cd8;padding:8px 12px;margin:8px 0;font-size:14px}
table{border-collapse:collapse;width:100%;margin:8px 0 14px;font-size:13.5px} th,td{border-bottom:1px solid #e4e4e4;padding:5px 8px;vertical-align:top;text-align:left}
th{background:#fafafa;font-weight:600} td.n,th.n{text-align:right;white-space:nowrap}
.pairs td:first-child,.pairs td:nth-child(2){font-family:ui-monospace,Menlo,monospace;font-size:12.5px}
.q{color:#444;font-size:12.5px;margin-top:3px} .q .p{color:#999} .val{font-family:ui-monospace,Menlo,monospace;font-size:12.5px;font-weight:600}
.v1{background:#f3f7ff} .v2{background:#fff7ee} .unit{color:#666;font-size:12.5px} a{color:#2b5bb0;text-decoration:none} a:hover{text-decoration:underline}
.toc a{margin-right:12px} .bar{display:inline-block;height:9px;background:#7a9cd8;vertical-align:middle;margin-right:6px}
"""


def page(run):
    rows, n = gather(run)
    fields = sorted([f for f in n if rows.get(f)], key=lambda f: -len(rows[f]) / n[f])
    agree = [f for f in n if not rows.get(f)]
    out = [f"<!doctype html><meta charset='utf-8'><title>Design cells the two runs disagree on</title><style>{CSS}</style>",
           f"<h1>Design cells the two extraction runs disagree on</h1>",
           f"<p class='lead'>Pass d of the primary run against run <b>{E(run)}</b> over {len({r for f in rows for r, *_ in rows[f]} | set())} papers with a disagreement (37 compared), {date.today().isoformat()}. "
           f"A cell is a study, task or arm field; tasks and arms are aligned across the runs by content (stability.py). Each example shows the primary run's value and quote on the left, run {E(run)}'s on the right.</p>"]
    out.append("<table><thead><tr><th>Field</th><th>Level</th><th class='n'>Compared</th><th class='n'>Differ</th><th class='n'>Rate</th><th></th></tr></thead><tbody>")
    for f in fields:
        rate = len(rows[f]) / n[f]
        out.append(f"<tr><td><a href='#{E(f)}'>{E(f)}</a></td><td>{LEVEL.get(f, '')}</td><td class='n'>{n[f]}</td><td class='n'>{len(rows[f])}</td><td class='n'>{rate:.0%}</td><td><span class='bar' style='width:{int(rate * 300)}px'></span></td></tr>")
    out.append("</tbody></table>")
    out.append(f"<p class='muted'>Fields on which the runs agree everywhere: {', '.join(E(f) for f in sorted(agree))}.</p>")
    for f in fields:
        lst = rows[f]; level = LEVEL.get(f, "")
        out.append(f"<h2 id='{E(f)}'>{E(f)} <span class='muted'>· {level} · {len(lst)} of {n[f]} differ ({len(lst) / n[f]:.0%})</span></h2>")
        try:
            out.append(f"<div class='def'><b>Definition.</b> {E(T.help_text(f, level))}</div>")
        except Exception:
            pass
        pairs = Counter((json.dumps(value_of(a), sort_keys=True, default=str), json.dumps(value_of(b), sort_keys=True, default=str)) for _, _, _, a, b in lst)
        out.append("<table class='pairs'><thead><tr><th>Primary run</th><th>Run " + E(run) + "</th><th class='n'>Cells</th></tr></thead><tbody>")
        for (a, b), c in pairs.most_common():
            out.append(f"<tr><td>{E(a)}</td><td>{E(b)}</td><td class='n'>{c}</td></tr>")
        out.append("</tbody></table>")
        if f in RULES:
            out.append(f"<div class='rule'><b>Reading and suggested rule.</b> {RULES[f]}</div>")
        out.append("<table><thead><tr><th style='width:26%'>Paper · unit</th><th style='width:37%' class='v1'>Primary run</th><th style='width:37%' class='v2'>Run " + E(run) + "</th></tr></thead><tbody>")
        for rid, unit, where, a, b in lst:
            va, qa, pa = cell(a); vb, qb, pb = cell(b)
            qa_h = f"<div class='q'>“{E(qa)}” <span class='p'>p. {pa}</span></div>" if qa else ""
            qb_h = f"<div class='q'>“{E(qb)}” <span class='p'>p. {pb}</span></div>" if qb else ""
            out.append(f"<tr><td><a href='../../dashboard/papers/{E(rid)}.html'>{E(title_of(rid)[:80])}</a><div class='unit'>{E(unit)}{(' · ' + E(where[:120])) if where else ''}</div></td>"
                       f"<td class='v1'><span class='val'>{va}</span>{qa_h}</td><td class='v2'><span class='val'>{vb}</span>{qb_h}</td></tr>")
        out.append("</tbody></table>")
    return "\n".join(out)


def main():
    ap = argparse.ArgumentParser(); ap.add_argument("--run", default="r2"); ap.add_argument("--out", default=str(SPLIT / "design_disagreements.html"))
    a = ap.parse_args()
    Path(a.out).write_text(page(a.run), encoding="utf-8")
    print(a.out)


if __name__ == "__main__":
    main()
