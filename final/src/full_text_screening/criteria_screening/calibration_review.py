#!/usr/bin/env python3
"""Review of the coders' full-text calibration labels before adjudication: what is still
missing per coder, where a label goes against the criteria or the rules agreed since, where
one coder is inconsistent with themself, and where the coders disagree — one offline page and
a CSV of flags.

    python3 -m scripts.screening.calibration_review [--no-model] [--exports DIR]

Inputs: the coders' Metalens exports (screening/fulltext/T1/metalens/exports/, read as
calibration_collect does), the sample and its assignment (screening/fulltext/T1/calibration_T1.csv),
the model's reading (screening/fulltext/T1/fulltext_scores.jsonl) and the pool. A paper counts as
labelled when all four criteria are answered or one is false.

The rules agreed after the first round (RULES below) take precedence over the criteria text
where they differ; both go to a model pass that, per labelled (coder, paper), tags the
situations the paper presents (an AI-vs-AI contrast, a pre/post design, a learning outcome,
a team unit, ...) and says whether each label is consistent with the criteria and rules
given the abstract and the passages the reader quoted. From the tags the script derives the
within-coder check (the same situation labelled both ways by one coder) and the cross-coder
view (how the coders split on the same situation); the double-coded papers give the direct
disagreements. Everything the model says is potential: a human decides.

Writes screening/fulltext/T1/metalens/calibration_review.html, screening/fulltext/T1/calibration_review.csv
and screening/fulltext/T1/calibration_todo.csv; the model pass is cached in
screening/fulltext/T1/metalens/review_cache.jsonl.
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

ROOT = Path(__file__).resolve().parents[2]
OUT_HTML = FULL / "metalens" / "calibration_review.html"
OUT_CSV = FULL / "calibration_review.csv"
OUT_TODO = FULL / "calibration_todo.csv"
DECISIONS = FULL / "calibration_decisions.csv"       # the authors' decisions on contested cells
CACHE = FULL / "metalens" / "review_cache.jsonl"
_LOCK = threading.Lock()
PROMPT_VERSION = "r5"          # bumped with every change of the rules text: the model pass re-runs                     # part of the cache key: a changed prompt re-runs the pass
PARKED = ("R7",)                          # rules under discussion: their flags are listed apart and not counted
HEDGE = re.compile(r"\b(borderline|lean|unsure|not sure|uncertain|unclear|maybe|hard to say|difficult|\?)", re.I)
SHORT = {"t1_ai_treatment": "AI treatment", "t1_work_outcome": "work outcome", "t1_per_person_team": "per person",
         "t1_design": "design"}
CODERS = ("coder1", "coder2", "coder3")

RULES = """
## Rules agreed after the first round

These take precedence over the criteria text where the two differ.

- **R1 — before/after.** A pure before/after design (one group measured before and after
  getting the AI) is a comparison and meets the design criterion.
- **R2 — AI versus AI.** AI as the treatment also holds when every arm uses AI but the arms
  get different forms of AI (two tools, two models, the same tool with and without a
  feature, different roles of the AI): the contrast between forms of AI counts. It does
  not hold when the only difference between the arms is training in the use of the same
  AI (AI alone versus the same AI plus training).
- **R3 — units other than the person.** When the outcome is observed per team or per
  company the per-person criterion is met, with a size condition applied afterwards: (a)
  teams: at least 200 people in total; when the team size is a range, take the bound that
  lets the paper in (50 teams of 2 to 5 people pass, since 5 x 50 > 200); (b) companies:
  assume at least 10 people per company, so at least 20 companies are needed.
- **R4 — a test as the outcome.** A test scored as the outcome is a work outcome when it
  is aligned with the evaluation of the task, that is, when the test is meant to measure
  the quality of the work done with the AI; a test of what participants know or learned
  afterwards is not.
- **R5 — the sample size is always people.** `t1_n` is the number of human participants,
  never of teams, companies, roles or observations; for a team or company unit it is the
  number of people those units contain (the lower bound the text supports), with the
  number of units in the note. The size rules (100 people; R3's 200 for teams and 20
  companies) are applied afterwards to that number.
- **R6 — several studies in one paper.** Each study is assessed on its own; the paper
  passes when at least one study meets all four criteria, and `t1_n` is the number of
  people in the smallest study that meets the criteria and the size threshold.
- **R7 — the unit that does the work.** The per-person criterion is met when the outcome
  is reported per unit that does the work — a worker (possibly over time, as worker-weeks
  or worker-chats), a team (including a repository or project whose contributors use the
  AI) or a firm — and not when it is reported only per recipient (patient, customer,
  encounter) or per community, occupation, market or country. The size rules of R3 apply
  to the people behind the units.
- **R8 — AI for learning versus AI at the task.** The work-outcome criterion needs the AI in
  use while the measured output is produced. When the AI is used to learn or to practise (a
  tutor, a learning aid, feedback on a finished attempt, a training period) and the outcome
  is measured afterwards on unaided work — a later test, a post-test task done without the
  AI, the next session, a transfer task — the outcome is a learning outcome and the
  criterion is not met, whoever the participants are (students, teachers, doctors) and
  whatever the task. It is met when the activity done with the AI is itself a work task and
  that activity's output or time is what is measured (a doctor researching a disease with
  the AI, students writing a business email with ChatGPT, a coder solving the problem with
  the AI's hints); what the paper calls the setting does not matter.
"""

TAGS = {
    "pre_post": ("t1_design", "one group measured before and after the AI (R1)"),
    "ai_vs_ai": ("t1_ai_treatment", "every arm uses AI, in different forms (R2: counts)"),
    "ai_vs_ai_training": ("t1_ai_treatment", "AI alone versus the same AI plus training (R2: does not count)"),
    "non_generative_ai": ("t1_ai_treatment", "the tool is predictive, image-analysis, routing or scripted, not generative"),
    "ai_alone": ("t1_ai_treatment", "AI evaluated on its own, no humans using it"),
    "ai_as_method": ("t1_ai_treatment", "AI is only the researchers' method"),
    "learning_outcome": ("t1_work_outcome", "the AI is used for feedback or training and the outcome is measured afterwards, unaided"),
    "test_as_outcome": ("t1_work_outcome", "a scored test is the outcome (R4: counts when it measures the quality of the work)"),
    "laypeople_task": ("t1_work_outcome", "a task laypeople do for themselves"),
    "students_work_task": ("t1_work_outcome", "students or online participants doing a task that stands in for work"),
    "subjective_only": ("t1_work_outcome", "only perceptions, attitudes, well-being or adoption are measured"),
    "recipient_outcome": ("t1_work_outcome", "the outcome is measured on the recipients of the work (patients, customers)"),
    "team_unit": ("t1_per_person_team", "the outcome is observed per team (R3a)"),
    "several_studies": ("t1_design", "the paper reports several studies (R6: assessed one by one)"),
    "firm_unit": ("t1_per_person_team", "the outcome is observed per company (R3b)"),
    "aggregate_unit": ("t1_per_person_team", "the outcome exists only for occupations, markets, forums or countries"),
    "survey_or_descriptive": ("t1_design", "survey, qualitative, descriptive or case study, no comparison"),
    "protocol_or_review": ("t1_design", "a protocol, review, meta-analysis or theory"),
    "labour_market_outcome": ("t1_work_outcome", "the outcome is a labour-market quantity (T3, not T1)"),
    "language_learning": ("t1_work_outcome", "foreign-language learning"),
}

RULE_SCHEMA = {"type": "object", "properties": {
    **{c: {"type": "object", "properties": {"consistent": {"type": "string", "enum": ["yes", "no", "uncertain"]},
                                             "rule": {"type": "string"}, "reason": {"type": "string"}},
           "required": ["consistent", "rule", "reason"]} for c in CRITS},
    "situations": {"type": "array", "items": {"type": "string", "enum": sorted(TAGS)}},
    "unit": {"type": "object", "properties": {"kind": {"type": "string", "enum": ["person", "team", "firm", "aggregate", "other"]},
                                              "n_people_lower": {"type": ["integer", "null"]}, "n_units": {"type": ["integer", "null"]}},
             "required": ["kind", "n_people_lower", "n_units"]},
    "note_contradicts_label": {"type": "boolean"}, "note_comment": {"type": "string"}},
    "required": CRITS + ["situations", "unit", "note_contradicts_label", "note_comment"]}

RULE_PROMPT = """# Checking a coder's labels against the criteria and the agreed rules

You are given the four Work experiments criteria of a systematic review as written, the
rules agreed after the first round (they take precedence where they differ from the
criteria), one paper's title and abstract, passages a reader quoted from its full text per
criterion, and one coder's labels for the four criteria (true, false, or not answered), their
sample-size entry and their note. The coder read the full paper; you did not.

Answer three things.

1. **situations**: every situation from the list that the paper presents, judged from the
   abstract and the passages, whatever the coder answered: {tags}. Give none when none
   applies.
2. **unit**: on what the outcome is observed (person, team, firm, aggregate, other), the
   lowest number of people the study involves that the text supports (null if unknown) and
   the number of units when the unit is a team or a company (null if unknown).
3. For each criterion the coder answered, whether the label is consistent with the criteria
   and rules given what you see: `yes` when they support the label, `no` when their wording
   points the other way (quote the sentence or rule at stake in `rule`, R1 to R4 by name
   when a rule applies, and say why in one sentence), `uncertain` when the passages do not
   let you tell. An unanswered criterion is `yes` with an empty rule. Also say whether the
   coder's note contradicts their own labels, with a one-sentence comment.

Be sparing: a `no` means a careful reader of the criteria and rules would likely have
answered otherwise, not that you would have weighed the paper differently. Where the coder
may have read something in the full text the passages do not show, prefer `uncertain`.

"""


# ------------------------------------------------------------------ inputs

def model_readings():
    out = {}
    p = FULL / "fulltext_scores.jsonl"
    if p.exists():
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


def load_decisions():
    """{(record_id, criterion): row} — value true | false | open."""
    if not DECISIONS.exists():
        return {}
    with DECISIONS.open(encoding="utf-8") as f:
        return {(r["record_id"], r["criterion"]): r for r in csv.DictReader(f)}


def apply_decisions(flags, by_coder, decisions):
    """A rule flag on a decided cell: dropped when the coder's label is the decided value
    (the coder was right), kept as `decided_otherwise` when it is not. Returns the flags
    and the extra flags for decided cells the coder got wrong but no model flag touched."""
    out, seen = [], set()
    for coder, rows in by_coder.items():                  # decided sample sizes
        for rid, g in rows.items():
            d = decisions.get((rid, "t1_n"))
            if d and str(g["values"].get("t1_n")) != str(d["value"]):
                out.append((coder, rid, "rule", "n_decided_otherwise", "t1_n", f"n: decided {d['value']} ({d['by']}: {d['note']}); the coder has {g['values'].get('t1_n')}"))
    for f in flags:
        coder, rid, kind, flag, crit, detail = f
        if crit == "t1_n" and (rid, "t1_n") in decisions:
            continue                                      # superseded by the decided n
        d = decisions.get((rid, crit))
        if kind == "rule" and d and d["value"] in ("true", "false"):
            lab = labels_of(by_coder[coder][rid]["values"])[crit] if rid in by_coder.get(coder, {}) else ""
            if lab == d["value"]:
                continue                                    # resolved: the coder was right
            out.append((coder, rid, "rule", "decided_otherwise", crit, f"{SHORT[crit]}: decided {d['value']} ({d['by']}: {d['note']}); the coder has {lab}"))
            seen.add((coder, rid, crit))
            continue
        if kind == "rule" and d and d["value"] == "open":
            out.append((coder, rid, "rule", "open_question", crit, f"{SHORT[crit]}: left open ({d['by']}: {d['note']}) — {detail}"))
            seen.add((coder, rid, crit))
            continue
        out.append(f)
    for (rid, crit), d in decisions.items():
        if d["value"] not in ("true", "false"):
            continue
        for coder, rows in by_coder.items():
            if rid in rows and (coder, rid, crit) not in seen:
                lab = labels_of(rows[rid]["values"])[crit]
                if lab and lab != d["value"]:
                    out.append((coder, rid, "rule", "decided_otherwise", crit, f"{SHORT[crit]}: decided {d['value']} ({d['by']}: {d['note']}); the coder has {lab}"))
    return out


def answers_for(g, crit, section=None):
    """The coder's review-page answers on one cell (calibration_collect.apply_responses), as text."""
    rs = [r for r in (g or {}).get("answers") or [] if r["criterion"] == (crit or "note") and (section is None or r.get("section") == section)]
    return "; ".join(f"{r['answer']}" + (" (label changed)" if r["answer"] == "agree" and crit in ((g or {}).get("agreed") or []) else "")
                     + (f": “{r['note'].strip()[:240]}”" if r.get("note", "").strip() else "") for r in rs)


def with_answers(flags, by_coder):
    """A rule flag the coder answered on their review page carries the answer in its detail."""
    out = []
    for coder, rid, kind, flag, crit, detail in flags:
        a = answers_for(by_coder.get(coder, {}).get(rid), crit, "violation") if kind == "rule" else ""
        out.append((coder, rid, kind, flag, crit, detail + (f" — the coder answered {a}" if a else "")))
    return out


# ------------------------------------------------------------------ to do

def todo(by_coder, sample):
    """Per coder: assigned papers not in the dataset, untouched, flagged without labels,
    incomplete, verified with a cell empty."""
    rows = []
    for coder in CODERS:
        mine = [rid for rid, a in sample.items() if coder in (a["primary"], a["second"])]
        have = by_coder.get(coder, {})
        for rid in mine:
            role = "primary" if sample[rid]["primary"] == coder else "second"
            if rid not in have:
                rows.append({"coder": coder, "record_id": rid, "role": role, "what": "not_in_dataset", "detail": "in the package, never imported"})
                continue
            g = have[rid]
            v, st = g["values"], g["status"] or "unverified"
            lab = labels_of(v)
            if labelled(lab):
                if st == "verified" and not all(lab.values()) and verdict(lab) == "include":
                    pass
                continue
            filled = [SHORT[c] for c in CRITS if lab[c]]
            empty = [SHORT[c] for c in CRITS if not lab[c]]
            if not filled and st == "flagged":
                rows.append({"coder": coder, "record_id": rid, "role": role, "what": "flagged_without_labels",
                             "detail": (v.get("flagged_because") or v.get("review_notes") or "").strip()[:160]})
            elif not filled:
                rows.append({"coder": coder, "record_id": rid, "role": role, "what": "untouched", "detail": f"status {st}; nothing answered"})
            else:
                rows.append({"coder": coder, "record_id": rid, "role": role, "what": "incomplete",
                             "detail": f"status {st}; answered {', '.join(filled)}; empty {', '.join(empty)}"})
    return rows


# ------------------------------------------------------------------ the model pass

def cache_key(coder, rid, v):
    """The rule check's cache key: the prompt version, the coder, the paper and the labels as they stand."""
    return hashlib.sha256(json.dumps([PROMPT_VERSION, coder, rid, labels_of(v), v.get("t1_n"), v.get("review_notes")], sort_keys=True).encode()).hexdigest()[:16]


def load_cache():
    """{key: line} of the rule-check cache, the latest line per key."""
    cache = {}
    if CACHE.exists():
        for line in CACHE.open():
            r = json.loads(line)
            cache[r["key"]] = r
    return cache


def rule_check(client, cache, coder, rid, v, pool_e, m):
    lab = labels_of(v)
    key = cache_key(coder, rid, v)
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
    system = RULE_PROMPT.format(tags="; ".join(f"`{t}` = {d}" for t, (_, d) in TAGS.items())) + criteria_text() + RULES
    ans, err, usage = call(client, system, user, RULE_SCHEMA, max_tokens=6000)
    if ans is None:
        return None
    ans["situations"] = [t for t in ans.get("situations") or [] if t in TAGS]
    cache[key] = {"key": key, "coder": coder, "record_id": rid, "answer": ans, "at": time.strftime("%Y-%m-%dT%H:%M:%S")}
    with _LOCK, CACHE.open("a") as f:
        f.write(json.dumps(cache[key], ensure_ascii=False) + "\n")
    return ans


def threshold_flags(coder, rid, v, r):
    """R3 applied in code to an included paper whose unit is a team or a company."""
    lab = labels_of(v)
    if verdict(lab) != "include" or not r:
        return []
    u = r.get("unit") or {}
    out = []
    if u.get("kind") == "team":
        n = u.get("n_people_lower")
        if n is not None and n < 200:
            out.append((coder, rid, "rule", "threshold_team", "t1_n", f"R3a: a team unit with about {n} people (fewer than 200); coder n = {v.get('t1_n')}"))
        elif n is None:
            out.append((coder, rid, "rule", "threshold_unknown", "t1_n", f"R3a: a team unit, number of people not stated; coder n = {v.get('t1_n')}"))
    if u.get("kind") == "firm":
        k = u.get("n_units")
        if k is not None and k < 20:
            out.append((coder, rid, "rule", "threshold_firm", "t1_n", f"R3b: {k} companies (fewer than 20); coder n = {v.get('t1_n')}"))
        elif k is None:
            out.append((coder, rid, "rule", "threshold_unknown", "t1_n", f"R3b: a company unit, number of companies not stated; coder n = {v.get('t1_n')}"))
    return out


# ------------------------------------------------------------------ page

CSS = """
body{font:15px/1.45 -apple-system,Segoe UI,Helvetica,Arial,sans-serif;margin:0;padding:0 18px 60px;color:#1d1d1b;background:#fbfaf7}
main{max-width:1120px;margin:0 auto}h1{font-size:1.4rem;margin:22px 0 4px}h2{font-size:1.2rem;border-bottom:1px solid #ddd;padding-bottom:4px;margin:34px 0 10px}
h3{font-size:1.02rem;margin:20px 0 6px}h4{margin:0 0 4px;font-size:1rem}.mut{color:#6b6a66}.small{font-size:13px}
table{border-collapse:collapse;font-size:14px}th,td{text-align:left;padding:4px 8px;border-bottom:1px solid #e4e1da;vertical-align:top}
.card{background:#fff;border:1px solid #e2dfd7;border-radius:8px;padding:12px 14px;margin:10px 0}
.lab{display:inline-block;padding:1px 7px;border-radius:9px;font-size:12px;border:1px solid #ccc;margin-right:4px;background:#fff}.true{color:#2d7d46;border-color:#2d7d46}.false{color:#b23a3a;border-color:#b23a3a}.na{color:#999}
.tag{display:inline-block;padding:0 6px;border-radius:6px;font-size:12px;background:#eee9df;margin-right:4px}.flag{color:#b7791f}.bad{color:#b23a3a}
.q{font-size:13px;color:#444;margin:2px 0 2px 12px}.abs{font-size:13px;color:#333}details summary{cursor:pointer}.nav a{margin-right:14px}
"""


def esc(x):
    return html.escape("" if x is None else str(x))


def lab_html(lab):
    return " ".join(f'<span class="lab {lab[c] or "na"}">{SHORT[c]}: {lab[c] or "—"}</span>' for c in CRITS)


def model_html(m):
    if not m:
        return '<span class="mut">no model reading</span>'
    parts = []
    for c in CRITS:
        parts.append(f'<div><b>{SHORT[c]}</b> p = {m["judge"][c]:.2f} <span class="mut small">{esc(m["reasons_extractor"].get(c, ""))}</span>')
        for e in (m.get("evidence") or {}).get(c, [])[:3]:
            parts.append(f'<div class="q">p. {e["page"]}: “{esc(e["quote"][:300])}”</div>')
        parts.append("</div>")
    return "".join(parts)


def paper_head(rid, pool, models, rules_for_rid):
    e = pool.get(rid) or {}
    link = f"https://doi.org/{e['doi']}" if e.get("doi") else (e.get("url") or "")
    tags = sorted({t for r in rules_for_rid for t in r.get("situations") or []})
    m = models.get(rid)
    return (f"<h4>{esc(e.get('title') or rid)} <a class='small' href='{esc(link)}'>link</a></h4>"
            f"<div class='small mut'>{rid} · model: {('include' if m and all(m['judge'][c] >= 0.5 for c in CRITS) else 'exclude') if m else '?'}"
            + (" · " + " ".join(f"<span class='tag'>{t}</span>" for t in tags) if tags else "") + "</div>")


def coder_line(coder, g, r=None):
    v = g["values"]
    lab = labels_of(v)
    s = f"<div><b>{coder}</b> ({verdict(lab)}, {g['status'] or 'unverified'}): {lab_html(lab)} n = {esc(v.get('t1_n'))}"
    if v.get("review_notes"):
        s += f"<div class='small'>note: {esc(v['review_notes'])}</div>"
    if v.get("flagged_because"):
        s += f"<div class='small mut'>flagged because: {esc(v['flagged_because'])}</div>"
    if r:
        nos = [(c, r[c]) for c in CRITS if r[c]["consistent"] == "no"]
        for c, x in nos:
            s += f"<div class='small flag'>{SHORT[c]}: {esc(x['reason'])} <span class='mut'>[{esc(x['rule'][:140])}]</span></div>"
        if r.get("note_contradicts_label"):
            s += f"<div class='small flag'>note vs labels: {esc(r.get('note_comment', ''))}</div>"
    return s + "</div>"


def paper_card(rid, coders_here, by_coder, rules, pool, models):
    rs = [rules[(c, rid)] for c in coders_here if (c, rid) in rules]
    e = pool.get(rid) or {}
    body = [paper_head(rid, pool, models, rs)]
    for c in coders_here:
        body.append(coder_line(c, by_coder[c][rid], rules.get((c, rid))))
    body.append(f"<details><summary>abstract</summary><div class='abs'>{esc(e.get('abstract') or '')}</div></details>")
    body.append(f"<details><summary>the model's reading</summary>{model_html(models.get(rid))}</details>")
    return "<div class='card'>" + "".join(body) + "</div>"


def build_page(by_coder, sample, models, pool, rules, todo_rows, flags, counts):
    out = [f"<!doctype html><html><head><meta charset='utf-8'><title>Calibration review</title><style>{CSS}</style></head><body><main>",
           "<h1>Full-text calibration — the coders' labels against the criteria, the rules and each other</h1>",
           f"<div class='mut'>{time.strftime('%Y-%m-%d')} · exports in screening/fulltext/T1/metalens/exports/ · situations, rule checks and units are a model's reading of the abstract and the quoted passages (not the full paper): potential, for a human to decide</div>",
           "<p class='nav'><a href='#todo'>Still missing</a><a href='#rules'>(a) Against the rules</a><a href='#within'>(b) Within a coder</a><a href='#across'>(c) Across coders</a><a href='#model'>Model disagreements</a></p>",
           "<h2 id='todo'>Progress and what is still missing</h2><table><tr><th>coder</th><th>assigned</th><th>in dataset</th><th>labelled</th><th>verified / flagged</th><th>include / exclude</th><th>missing</th></tr>"]
    for coder in CODERS:
        c = counts.get(coder, {})
        miss = [t for t in todo_rows if t["coder"] == coder]
        out.append(f"<tr><td>{coder}</td><td>{c.get('assigned', 0)}</td><td>{c.get('papers', 0)}</td><td>{c.get('labelled', 0)}</td><td>{c.get('verified', 0)} / {c.get('flagged', 0)}</td>"
                   f"<td>{c.get('include', 0)} / {c.get('exclude', 0)}</td><td>{len(miss)}: " + ", ".join(f"{k} {n}" for k, n in Counter(t['what'] for t in miss).most_common()) + "</td></tr>")
    out.append("</table>")
    for coder in CODERS:
        miss = [t for t in todo_rows if t["coder"] == coder]
        if not miss:
            continue
        out.append(f"<details open><summary><b>{coder}</b>: {len(miss)} to do</summary><table><tr><th>record</th><th>role</th><th>what</th><th>title</th><th>detail</th></tr>")
        for t in miss:
            out.append(f"<tr><td class='small'>{t['record_id']}</td><td class='small'>{t['role']}</td><td class='small'>{t['what'].replace('_', ' ')}</td><td class='small'>{esc((pool.get(t['record_id']) or {}).get('title', '')[:70])}</td><td class='small'>{esc(t['detail'])}</td></tr>")
        out.append("</table></details>")

    # (a) rule violations, per coder, grouped by the rule cited
    out.append("<h2 id='rules'>(a) Labels that go against the criteria or the agreed rules</h2>")
    out.append("<p class='small mut'>R1 before/after counts · R2 AI versus other forms of AI counts, AI versus the same AI plus training does not · R3 team units need 200 people, company units 20 companies · R4 a scored test counts when it measures the quality of the work. Everything else is the criteria text.</p>")
    for coder in CODERS:
        items = [f for f in flags if f[0] == coder and f[2] == "rule"]
        out.append(f"<h3>{coder}: {len(items)} flags on {len({f[1] for f in items})} papers</h3>")
        groups = defaultdict(list)
        for f in items:
            key = ("decided by the authors" if f[3] in ("decided_otherwise", "n_decided_otherwise") else "open question" if f[3] == "open_question" else
                   f[3] if f[3].startswith("threshold") else (re.search(r"\bR[1-4]\b", f[5]) or [None])[0] or f"criterion: {SHORT.get(f[4], f[4])}")
            groups[key].append(f)
        for key, fs in sorted(groups.items(), key=lambda kv: -len(kv[1])):
            out.append(f"<details open><summary><b>{esc(key)}</b> ({len(fs)})</summary>")
            for rid in dict.fromkeys(f[1] for f in fs):
                out.append(paper_card(rid, [coder], by_coder, rules, pool, models))
            out.append("</details>")

    parked = [f for f in flags if f[2] == "parked"]
    if parked:
        out.append(f"<h3>Parked ({', '.join(PARKED)} under discussion): {len(parked)} flags, not counted</h3>")
        for coder in CODERS:
            for rid in dict.fromkeys(f[1] for f in parked if f[0] == coder):
                out.append(paper_card(rid, [coder], by_coder, rules, pool, models))
    # (b) within a coder: the same situation labelled both ways
    out.append("<h2 id='within'>(b) Within one coder: the same situation labelled both ways</h2>")
    out.append("<p class='small mut'>For each situation the model tagged, the coder's answers on the criterion it bears on. A split is not necessarily wrong (the papers differ in other respects) but is where a coder's own rule may have drifted.</p>")
    for coder in CODERS:
        rows = by_coder.get(coder, {})
        by_tag = defaultdict(list)
        for rid, g in rows.items():
            r = rules.get((coder, rid))
            if not r:
                continue
            lab = labels_of(g["values"])
            for t in r.get("situations") or []:
                crit = TAGS[t][0]
                if lab[crit]:
                    by_tag[t].append((rid, lab[crit]))
        splits = {t: v for t, v in by_tag.items() if len({x[1] for x in v}) > 1}
        out.append(f"<h3>{coder}: {len(splits)} split situations</h3>")
        if by_tag:
            out.append("<table><tr><th>situation</th><th>criterion</th><th>true</th><th>false</th></tr>")
            for t, v in sorted(by_tag.items(), key=lambda kv: -len(kv[1])):
                out.append(f"<tr><td><span class='tag'>{t}</span> <span class='small mut'>{esc(TAGS[t][1])}</span></td><td>{SHORT[TAGS[t][0]]}</td>"
                           f"<td>{sum(1 for x in v if x[1] == 'true')}</td><td>{sum(1 for x in v if x[1] == 'false')}</td></tr>")
            out.append("</table>")
        for t, v in sorted(splits.items(), key=lambda kv: -len(kv[1])):
            out.append(f"<details><summary><span class='tag'>{t}</span> {SHORT[TAGS[t][0]]}: {sum(1 for x in v if x[1] == 'true')} true, {sum(1 for x in v if x[1] == 'false')} false</summary>")
            for rid, val in sorted(v, key=lambda x: x[1]):
                out.append(paper_card(rid, [coder], by_coder, rules, pool, models))
            out.append("</details>")

    # (c) across coders
    pairs = [f for f in flags if f[2] == "pair"]
    out.append(f"<h2 id='across'>(c) Across coders</h2><h3>Double-coded papers the two coders decided differently ({len(pairs)})</h3>")
    for f in pairs:
        rid = f[1]
        out.append(paper_card(rid, [c for c in f[0].split("+")], by_coder, rules, pool, models))
    out.append("<h3>How the coders split on the same situation</h3><p class='small mut'>All labelled papers, by situation: each coder's true / false on the criterion the situation bears on. Differences between the columns are the readings to settle.</p>")
    by_tag_coder = defaultdict(lambda: defaultdict(Counter))
    for (coder, rid), r in rules.items():
        lab = labels_of(by_coder[coder][rid]["values"])
        for t in r.get("situations") or []:
            crit = TAGS[t][0]
            if lab[crit]:
                by_tag_coder[t][coder][lab[crit]] += 1
    out.append("<table><tr><th>situation</th><th>criterion</th>" + "".join(f"<th>{c} true / false</th>" for c in CODERS) + "</tr>")
    for t, per in sorted(by_tag_coder.items(), key=lambda kv: -sum(sum(c.values()) for c in kv[1].values())):
        out.append(f"<tr><td><span class='tag'>{t}</span> <span class='small mut'>{esc(TAGS[t][1])}</span></td><td>{SHORT[TAGS[t][0]]}</td>"
                   + "".join(f"<td>{per[c]['true']} / {per[c]['false']}</td>" for c in CODERS) + "</tr>")
    out.append("</table>")
    for t, per in sorted(by_tag_coder.items(), key=lambda kv: -sum(sum(c.values()) for c in kv[1].values())):
        papers = [(coder, rid) for (coder, rid), r in rules.items() if t in (r.get("situations") or []) and labels_of(by_coder[coder][rid]["values"])[TAGS[t][0]]]
        out.append(f"<details><summary><span class='tag'>{t}</span> {len(papers)} labelled papers</summary>")
        for coder, rid in sorted(papers, key=lambda x: (labels_of(by_coder[x[0]][x[1]]["values"])[TAGS[t][0]], x[0])):
            out.append(paper_card(rid, [coder], by_coder, rules, pool, models))
        out.append("</details>")

    # model disagreements, collapsed
    out.append("<h2 id='model'>Where a coder's call differs from the model's</h2>")
    for coder in CODERS:
        items = [f for f in flags if f[0] == coder and f[3] == "differs_from_model"]
        out.append(f"<details><summary>{coder}: {len(items)} cells</summary><table>")
        for f in items:
            out.append(f"<tr><td class='small'>{f[1]}</td><td class='small'>{esc((pool.get(f[1]) or {}).get('title', '')[:80])}</td><td class='small'>{esc(f[5])}</td></tr>")
        out.append("</table></details>")
    out.append("</main></body></html>")
    return "\n".join(out)


# ------------------------------------------------------------------ per-coder pages

CODER_JS = r"""
const KEY='calrev:'+CODER+':';
const LS={get(k){try{return localStorage.getItem(k)}catch(e){return null}},set(k,v){try{localStorage.setItem(k,v)}catch(e){}}};
function load(){document.querySelectorAll('.resp').forEach(el=>{const v=LS.get(KEY+el.dataset.id);if(v){const d=JSON.parse(v);el.querySelectorAll('button').forEach(b=>b.classList.toggle('on',b.dataset.v===d.answer));el.querySelector('textarea').value=d.note||''}});count()}
function save(el){const d={answer:(el.querySelector('button.on')||{}).dataset?.v||'',note:el.querySelector('textarea').value,at:new Date().toISOString()};LS.set(KEY+el.dataset.id,JSON.stringify(d));count()}
document.querySelectorAll('.resp').forEach(el=>{el.querySelectorAll('button').forEach(b=>b.onclick=()=>{el.querySelectorAll('button').forEach(x=>x.classList.remove('on'));b.classList.add('on');save(el)});el.querySelector('textarea').oninput=()=>save(el)});
function rows(){return [...document.querySelectorAll('.resp')].map(el=>{const d=JSON.parse(LS.get(KEY+el.dataset.id)||'{}');return {coder:CODER,record_id:el.dataset.rid,criterion:el.dataset.crit,section:el.dataset.sec,flag:el.dataset.flag,my_label:el.dataset.lab,answer:d.answer||'',note:d.note||'',at:d.at||''}})}
function count(){const r=rows();document.getElementById('status').textContent=r.filter(x=>x.answer).length+' of '+r.length+' answered'}
function download(name,text,type){const a=document.createElement('a');a.href=URL.createObjectURL(new Blob([text],{type}));a.download=name;document.body.appendChild(a);a.click();setTimeout(()=>{URL.revokeObjectURL(a.href);a.remove()},500)}
const stamp=()=>new Date().toISOString().slice(0,10);
document.getElementById('expjson').onclick=()=>download(`calibration_review_${CODER}_${stamp()}.json`,JSON.stringify({coder:CODER,exported_at:new Date().toISOString(),responses:rows()},null,1),'application/json');
document.getElementById('expcsv').onclick=()=>{const rs=rows();const cols=Object.keys(rs[0]);const q=v=>'"'+String(v??'').replace(/"/g,'""')+'"';download(`calibration_review_${CODER}_${stamp()}.csv`,[cols.join(',')].concat(rs.map(r=>cols.map(c=>q(r[c])).join(','))).join('\n'),'text/csv')};
load();
"""


def response_box(coder, rid, crit, sec, flag, lab, other):
    """Agree / disagree buttons and a note, remembered in the browser."""
    change = f"change to {other}" if other else "change"
    return (f"<div class='resp' data-id='{sec}:{rid}:{crit}' data-rid='{rid}' data-crit='{crit}' data-sec='{sec}' data-flag='{esc(flag)}' data-lab='{esc(lab)}'>"
            f"<button data-v='agree'>I agree — {esc(change)}</button> <button data-v='disagree'>I disagree — keep {esc(lab) or 'mine'}</button> "
            f"<button data-v='discuss'>discuss</button> <textarea placeholder='why (optional)'></textarea></div>")


def other_value(lab):
    return {"true": "false", "false": "true"}.get(lab, "")


def coder_page(coder, by_coder, rules, pool, models, flags, decisions):
    rows = by_coder.get(coder, {})
    mine = [f for f in flags if f[0] == coder and f[2] == "rule"]
    out = [f"<!doctype html><html><head><meta charset='utf-8'><title>Calibration review — {coder}</title><style>{CSS}"
           ".resp{margin:8px 0 2px;padding:8px;background:#f4f1ea;border-radius:6px}.resp button{font:inherit;font-size:13px;padding:3px 9px;border:1px solid #bbb;border-radius:6px;background:#fff;cursor:pointer;margin-right:4px}"
           ".resp button.on{background:#1f5f8b;color:#fff;border-color:#1f5f8b}.resp textarea{display:block;width:100%;max-width:640px;margin-top:6px;font:inherit;font-size:13px;min-height:34px}"
           ".bar{position:sticky;top:0;background:#fbfaf7;padding:8px 0;border-bottom:1px solid #ddd;z-index:2}.bar button{font:inherit;font-size:13px;padding:3px 9px}"
           f"</style></head><body><main><h1>Full-text calibration — {coder}: labels to look at again</h1>",
           "<div class='bar'><span id='status' class='mut'></span> &nbsp; <button id='expjson'>export JSON</button> <button id='expcsv'>export CSV</button> "
           "<span class='small mut'>answers are saved in this browser; export when done and send the file</span></div>",
           "<p class='small mut'>Two lists. (1) Labels that a reader of the criteria and of the rules agreed since (R1 before/after counts; R2 AI versus other forms of AI counts, AI versus the same AI plus training does not; "
           "R3 team units need 200 people, company units 20 companies; R4 a scored test counts when it measures the quality of the work; R5 n is always people; R6 several studies are assessed one by one; R7 outcomes per patient or encounter with no worker identified are not per person) would have answered otherwise, or that the authors have since decided; "
           "(2) situations you labelled both ways. For each, say whether you agree (your label changes), disagree (it stays) or want to discuss it. "
           "The reasons were written by a model from the abstract and the passages it quoted; where you read something else in the full paper, say so.</p>"]
    # (1) violations
    by_rid = defaultdict(list)
    for f in mine:
        by_rid[f[1]].append(f)
    out.append(f"<h2>(1) Labels to check against the criteria and rules ({len(mine)} on {len(by_rid)} papers)</h2>")
    for rid, fs in by_rid.items():
        e = pool.get(rid) or {}
        g = rows[rid]
        lab = labels_of(g["values"])
        r = rules.get((coder, rid))
        out.append("<div class='card'>" + paper_head(rid, pool, models, [r] if r else []))
        out.append(f"<div>Your labels: {lab_html(lab)} n = {esc(g['values'].get('t1_n'))}" + (f"<div class='small'>your note: {esc(g['values'].get('review_notes'))}</div>" if g["values"].get("review_notes") else "") + "</div>")
        for f in fs:
            crit = f[4] or ""
            cur = lab.get(crit, "") if crit else ""
            out.append(f"<div class='flag' style='margin-top:6px'>{esc(f[5])}</div>")
            out.append(response_box(coder, rid, crit or "note", "violation", f[3], cur, other_value(cur) if crit else ""))
        out.append(f"<details><summary>abstract</summary><div class='abs'>{esc(e.get('abstract') or '')}</div></details>"
                   f"<details><summary>the model's reading</summary>{model_html(models.get(rid))}</details></div>")
    # (2) within-coder splits: the answer the coder gave most often is taken as their rule; the
    # papers answered the other way are the ones to check, with the evidence; the rest are the examples
    by_tag = defaultdict(list)
    for rid, g in rows.items():
        r = rules.get((coder, rid))
        if not r:
            continue
        lab = labels_of(g["values"])
        for t in r.get("situations") or []:
            crit = TAGS[t][0]
            if lab[crit]:
                by_tag[t].append((rid, lab[crit]))
    splits = {t: v for t, v in by_tag.items() if len({x[1] for x in v}) > 1}
    out.append(f"<h2>(2) Situations you labelled both ways ({len(splits)})</h2>")
    out.append("<p class='small mut'>For each situation, the answer you gave most often is taken as your rule. The papers you answered the other way come first, "
               "with the evidence (a reader's check of your label against the criteria and rules, the model's reading of the passages, the abstract): say for each "
               "whether the label should change. Under them, the papers you judged the usual way, as examples. A split can be right: the papers differ otherwise.</p>")
    for t, v in sorted(splits.items(), key=lambda kv: -len(kv[1])):
        crit = TAGS[t][0]
        n_true, n_false = sum(1 for x in v if x[1] == "true"), sum(1 for x in v if x[1] == "false")
        major = None if n_true == n_false else ("true" if n_true > n_false else "false")
        check = [x for x in v if major is None or x[1] != major]
        examples = [x for x in v if major is not None and x[1] == major]
        head = (f"usually <b>{major}</b> ({len(examples)} papers), <b>{other_value(major)}</b> on {len(check)}" if major
                else f"{n_true} true, {n_false} false — no majority, both sides listed")
        out.append(f"<details open><summary><span class='tag'>{t}</span> {esc(TAGS[t][1])} — <b>{SHORT[crit]}</b>: {head}</summary>")
        for rid, val in sorted(check, key=lambda x: x[1]):
            e = pool.get(rid) or {}
            g = rows[rid]
            lab = labels_of(g["values"])
            d = decisions.get((rid, crit))
            r = rules[(coder, rid)]
            rc = r[crit] if r[crit].get("reason") else None
            out.append("<div class='card'>" + paper_head(rid, pool, models, [r])
                       + f"<div>Your labels: {lab_html(lab)}" + (f"<div class='small'>your note: {esc(g['values'].get('review_notes'))}</div>" if g["values"].get("review_notes") else "") + "</div>"
                       + (f"<div class='small flag'>decided by the authors: {SHORT[crit]} = {d['value']} ({esc(d['note'])})</div>" if d else "")
                       + (f"<div class='small'>a reader of the criteria and rules finds <b>{SHORT[crit]} = {val}</b> "
                          + {"yes": "consistent with them", "no": "against them", "uncertain": "undecidable from the passages"}.get(rc["consistent"], rc["consistent"])
                          + f": {esc(rc['reason'])}" + (f" <span class='mut'>[{esc(rc['rule'][:140])}]</span>" if rc.get("rule") else "") + "</div>" if rc else "")
                       + f"<div class='small mut' style='margin-top:4px'>You answered <b>{SHORT[crit]} = {val}</b> here"
                       + (f" and <b>{major}</b> on your other {len(examples)} papers in this situation." if major else ".") + " Is this one right?</div>"
                       + (f"<div class='small flag'>your answer on the earlier page: {esc(answers_for(g, crit, f'split:{t}'))}</div>" if answers_for(g, crit, f"split:{t}") else "")
                       + response_box(coder, rid, crit, f"split:{t}", "split", val, other_value(val))
                       + f"<details open><summary>the model's reading</summary>{model_html(models.get(rid))}</details>"
                       + f"<details><summary>abstract</summary><div class='abs'>{esc(e.get('abstract') or '')}</div></details></div>")
        if examples:
            out.append(f"<details open><summary>Judged the usual way, {SHORT[crit]} = {major}: {len(examples)} papers</summary><ul class='small'>")
            for rid, val in examples:
                e = pool.get(rid) or {}
                note = (rows[rid]["values"].get("review_notes") or "").strip()
                out.append(f"<li>{esc(e.get('title') or rid)} <span class='mut'>{rid}</span>" + (f" — <span class='mut'>“{esc(note[:120])}”</span>" if note else "") + "</li>")
            out.append("</ul></details>")
        out.append("</details>")
    out.append(f"</main><script>const CODER='{coder}';{CODER_JS}</script></body></html>")
    return "\n".join(out)


# ------------------------------------------------------------------ main

def main() -> int:
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--exports", default=str(EXPORTS))
    ap.add_argument("--no-model", action="store_true")
    ap.add_argument("--coder-pages", default="coder2,coder3", help="coders who get their own page with agree/disagree (empty to skip)")
    a = ap.parse_args()
    sample = {r["record_id"]: r for r in csv.DictReader((FULL / "calibration_T1.csv").open()) if r["role"] == "sample"}
    got = read_exports(a.exports)
    by_coder = defaultdict(dict)
    for (coder, rid), g in got.items():
        by_coder[coder][rid] = g
    models, pool = model_readings(), load_pool()
    counts, flags = {}, []
    for coder in CODERS:
        rows = by_coder.get(coder, {})
        labs = {rid: labels_of(g["values"]) for rid, g in rows.items()}
        counts[coder] = {"assigned": sum(1 for a_ in sample.values() if coder in (a_["primary"], a_["second"])),
                         "papers": len(rows), "labelled": sum(labelled(l) for l in labs.values()),
                         "verified": sum(1 for g in rows.values() if g["status"] == "verified"),
                         "flagged": sum(1 for g in rows.values() if g["status"] == "flagged"),
                         "include": sum(verdict(l) == "include" for l in labs.values()),
                         "exclude": sum(verdict(l) == "exclude" for l in labs.values())}
        for rid, g in rows.items():
            v, lab, m = g["values"], labs[rid], models.get(rid)
            note = (v.get("review_notes") or "").strip()
            if note and HEDGE.search(note):
                flags.append((coder, rid, "coder", "hedged_note", "", f"note hedges: “{note[:160]}”"))
            if m:
                for c in CRITS:
                    if lab[c] and lab[c] != model_call(m, c):
                        flags.append((coder, rid, "coder", "differs_from_model", c,
                                      f"{SHORT[c]}: coder {lab[c]}, model {m['judge'][c]:.2f} — {m['reasons_extractor'].get(c, '')[:200]}"))
    todo_rows = todo(by_coder, sample)
    # pairs
    for rid, s in sample.items():
        a_, b_ = s["primary"], s["second"]
        if not b_ or rid not in by_coder.get(a_, {}) or rid not in by_coder.get(b_, {}):
            continue
        la, lb = labels_of(by_coder[a_][rid]["values"]), labels_of(by_coder[b_][rid]["values"])
        if labelled(la) and labelled(lb):
            diff = [c for c in CRITS if la[c] and lb[c] and la[c] != lb[c]]
            if diff or verdict(la) != verdict(lb):
                flags.append((f"{a_}+{b_}", rid, "pair", "coders_differ", ",".join(diff),
                              f"{a_} {verdict(la)} vs {b_} {verdict(lb)}; differ on {', '.join(SHORT[c] for c in diff) or 'the verdict'}"))
    rules, decisions = {}, load_decisions()
    if not a.no_model:
        from ..extraction.llm import client as make_client
        from concurrent.futures import ThreadPoolExecutor, as_completed
        cache = load_cache()
        client = make_client()
        work_items = [(coder, rid) for coder in CODERS for rid, g in by_coder.get(coder, {}).items() if labelled(labels_of(g["values"]))]
        print(f"rule check: {len(work_items)} labelled (coder, paper) pairs")

        def work(coder, rid):
            try:
                return coder, rid, rule_check(client, cache, coder, rid, by_coder[coder][rid]["values"], pool.get(rid) or {}, models.get(rid))
            except Exception as e:
                print(f"   {coder} {rid}: {str(e)[:120]}", file=sys.stderr)
                return coder, rid, None
        with ThreadPoolExecutor(max_workers=4) as ex:
            for k, fut in enumerate(as_completed([ex.submit(work, c, r) for c, r in work_items]), 1):
                coder, rid, r = fut.result()
                if r:
                    rules[(coder, rid)] = r
                if k % 25 == 0:
                    print(f"   {k}/{len(work_items)}")
        for (coder, rid), r in rules.items():
            v = by_coder[coder][rid]["values"]
            for c in CRITS:
                if r[c]["consistent"] == "no":
                    flags.append((coder, rid, "rule", "contradicts", c, f"{SHORT[c]}: {r[c]['reason']} [{r[c]['rule'][:140]}]"))
            if r.get("note_contradicts_label"):
                flags.append((coder, rid, "rule", "note_contradicts_label", "", r.get("note_comment", "")))
            flags += threshold_flags(coder, rid, v, r)
    decisions = load_decisions()
    flags = apply_decisions(flags, by_coder, decisions)
    flags = with_answers(flags, by_coder)
    flags = [(c, rid, ("parked" if k == "rule" and any(re.search(rf"\b{r}\b", d) for r in PARKED) else k), f, cr, d) for c, rid, k, f, cr, d in flags]
    if a.no_model:
        pass
    OUT_HTML.parent.mkdir(parents=True, exist_ok=True)
    OUT_HTML.write_text(build_page(by_coder, sample, models, pool, rules, todo_rows, flags, counts), encoding="utf-8")
    for coder in [c for c in a.coder_pages.split(",") if c]:
        p = OUT_HTML.with_name(f"calibration_review_{coder}.html")
        p.write_text(coder_page(coder, by_coder, rules, pool, models, flags, decisions), encoding="utf-8")
        print(f"   {coder}: {p.relative_to(ROOT)}")
    with OUT_CSV.open("w", newline="", encoding="utf-8") as f:
        w = csv.writer(f)
        w.writerow(["coder", "record_id", "kind", "flag", "criterion", "detail"])
        w.writerows(flags)
    with OUT_TODO.open("w", newline="", encoding="utf-8") as f:
        w = csv.DictWriter(f, fieldnames=["coder", "record_id", "role", "what", "title", "detail"])
        w.writeheader()
        for t in todo_rows:
            w.writerow({**t, "title": (pool.get(t["record_id"]) or {}).get("title", "")})
    for coder in CODERS:
        c = counts[coder]
        miss = Counter(t["what"] for t in todo_rows if t["coder"] == coder)
        print(f"{coder}: {c['labelled']}/{c['assigned']} assigned papers labelled ({c['papers']} in the dataset; {c['verified']} verified, {c['flagged']} flagged); "
              f"include {c['include']}, exclude {c['exclude']}; missing: {dict(miss) or 'none'}")
    print("flags:", ", ".join(f"{k[1]} {n}" for k, n in Counter((f[2], f[3]) for f in flags).most_common()))
    print(f"-> {OUT_HTML.relative_to(ROOT)}, {OUT_CSV.relative_to(ROOT)}, {OUT_TODO.relative_to(ROOT)}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
