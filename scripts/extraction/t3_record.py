#!/usr/bin/env python3
"""A record for the labour-market tier (T3): a first design and its trial (the user, 3 Dec 2026).

    python3 -m scripts.extraction.t3_record --draw 10            # the trial's papers -> labeling/t3/trial/papers.csv
    python3 -m scripts.extraction.t3_record --run --yes          # two readings a paper (live), quotes checked
    python3 -m scripts.extraction.t3_record --review             # labeling/t3/trial/review.md and summary.json, no model call

The extraction in use (split.py) is the Work experiments tier's: tasks, arms with and without the AI, estimates of the
AI's effect on work output. A T3 paper has none of these. It relates an AI variable (an exposure index, adoption, the
release of a tool, demand for AI skills) to a labour-market quantity (employment, postings, wages, hours,
separations, adoption rates) in data on occupations, firms, workers, regions or postings, often without an
experiment. This record holds what such a paper is and what it finds:

    paper      what the AI variable is and how it is measured, the design, the data, the unit, where and when, how
               many units, what kind of document the file is
    findings   the paper's findings on labour-market outcomes, the main ones first: the outcome, for whom, compared
               with what, the direction, the estimate as printed, each with a verbatim sentence and its page

One call a paper reads the whole text (the abstract is not withheld: T3 papers were screened on four criteria, not on
numbers). Every quote is looked up on its page (fulltext_judge.check_quote). The trial reads each paper twice (r1,
r2) to see which fields two readings agree on. This is a draft to be changed after the trial: the prompt file under
labeling/t3/prompts/ carries its hash, and answers are cached per prompt version under labeling/llm/.
"""
import argparse
import csv
import hashlib
import json
import random
import sys
from collections import Counter
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path

if __package__ in (None, ""):
    sys.path.insert(0, str(Path(__file__).resolve().parents[2]))
    __package__ = "scripts.extraction"

ROOT = Path(__file__).resolve().parents[2]
OUT = ROOT / "labeling" / "t3"
TRIAL = OUT / "trial"
TXT = ROOT / "data" / "pdfs" / "txt" / "T3"
DECISIONS = ROOT / "screening" / "fulltext" / "T3" / "fulltext_decisions.csv"
SEED = 3
RUNS = ("r1", "r2")

AI_SCOPE = ["generative_ai", "ai_and_machine_learning", "automation_or_robots_with_an_ai_measure", "other"]
EXPOSURE = ["exposure_index", "adoption_or_use", "release_or_policy_shock", "ai_skill_demand", "ai_investment_or_patents", "other"]
DESIGN = ["descriptive", "cross_sectional_association", "panel_with_fixed_effects", "difference_in_differences_or_event_study", "instrumental_variable",
          "experiment", "synthetic_control", "structural_or_calibrated_model", "other"]
DATA = ["administrative_or_payroll", "online_vacancies", "freelance_platform", "survey", "usage_or_telemetry", "census_or_labour_force_survey", "firm_records_or_filings", "other"]
UNIT = ["worker", "occupation", "firm", "industry", "region", "posting_or_job", "country", "other"]
DOC = ["journal_article", "working_paper_or_preprint", "conference_paper", "thesis", "report", "book_or_chapter", "abstract_or_poster", "other"]
OUTCOME = ["employment", "hiring_or_vacancies", "wages_or_earnings", "hours", "separations_or_layoffs", "entry_level_hiring", "freelance_demand", "skill_demand",
           "occupational_mobility", "ai_adoption_rate", "other"]
DIRECTION = ["increase", "decrease", "no_clear_change", "mixed", "not_a_comparison"]
EST_UNIT = ["percent", "percentage_points", "log_points", "standard_deviations", "level", "share", "other", "none"]

PROMPT = """# A record of one paper on AI and the labour market

You read the full text of one paper (each page starts with a line `=== PAGE n ===`; n is the page you cite). The paper
was kept by a review of studies that relate artificial intelligence to a labour-market quantity in data. Fill the
record below from the paper alone. Do not judge whether the paper is good; record what it is and what it finds.

## paper

- **ai_scope**: what the AI in the paper is: generative_ai (large language models, ChatGPT, image generators, AI
  coding assistants), ai_and_machine_learning (AI in the broad sense), automation_or_robots_with_an_ai_measure, other.
- **exposure_kind**: what the AI variable is: exposure_index (occupations, tasks, firms or regions scored for how
  exposed they are), adoption_or_use (firms or workers that use AI, from a survey, usage logs or records),
  release_or_policy_shock (before and after the release of a tool or a rule), ai_skill_demand (AI skills in job
  postings), ai_investment_or_patents, other.
- **exposure_measure**: the measure by its name and source, in a few words ("Felten et al. AIOE index", "share of
  firms reporting AI use in the Business Trends and Outlook Survey", "release of ChatGPT, November 2022").
- **design**: descriptive (shares, trends, cross-tabulations and nothing else), cross_sectional_association,
  panel_with_fixed_effects, difference_in_differences_or_event_study, instrumental_variable, experiment,
  synthetic_control, structural_or_calibrated_model, other. The strongest design the main findings rest on.
- **identification**: one sentence on what the comparison is and what the paper says makes it credible; empty for a
  descriptive paper.
- **data_kinds**: every kind of data the findings rest on (a list). **data_names**: the datasets by name ("Lightcast
  job postings", "Upwork", "Current Population Survey").
- **unit**: the unit the outcomes are measured on: worker, occupation, firm, industry, region, posting_or_job,
  country, other.
- **countries**: the countries the data cover (a list; "many" as one entry when the paper covers more than ten).
- **period_start_year**, **period_end_year**: the years the data cover (0 when not stated).
- **n_units**: the number of units of the kind you gave (0 when not stated). **n_observations**: the number of
  observations in the main analysis (0 when not stated).
- **document_type**: what the file is: journal_article, working_paper_or_preprint, conference_paper, thesis, report,
  book_or_chapter, abstract_or_poster (the file holds an abstract, a poster or slides and not the study), other.
- **evidence**: three passages, each a verbatim quote of 10 to 60 words from a single page with that page's number:
  one that states the AI measure, one that states the data, one that states the design or the main comparison.

## findings

The paper's findings on labour-market outcomes, the main ones first, at most twelve. A finding is one statement the
paper supports with its data: an outcome, a group, a comparison and what was found. For each:

- **outcome_kind**: employment, hiring_or_vacancies, wages_or_earnings, hours, separations_or_layoffs,
  entry_level_hiring, freelance_demand, skill_demand, occupational_mobility, ai_adoption_rate, other.
- **outcome_measure**: the measure in the paper's words ("log monthly employment", "number of job posts per month").
- **population**: for whom ("software developers aged 22 to 25", "US firms with more than 250 employees").
- **comparison**: what is compared with what ("occupations in the top exposure quintile against the bottom
  quintile", "after November 2022 against before, exposed against unexposed job categories"); for a share or a
  level with no comparison, what the number is of.
- **direction**: increase, decrease, no_clear_change (the paper finds none, or the estimate is not distinguishable
  from zero), mixed, not_a_comparison (a share or a level, such as an adoption rate).
- **estimate**: the number as printed, with its unit ("-13%", "0.021 log points", "23% of firms"); empty when the
  paper gives none. **estimate_unit**: percent, percentage_points, log_points, standard_deviations, level, share,
  other, none.
- **uncertainty**: the standard error, interval or p-value as printed; empty when none.
- **horizon**: over what time ("18 months after the release"); empty when not stated.
- **is_main**: true for the findings the abstract, introduction or conclusion present as the paper's results.
- **quote**, **page**: the sentence or table row that states the finding, verbatim, one page.

## fit

- **fits**: yes when the paper relates an AI variable to a labour-market quantity in data, as described above; partly
  when only some of its analysis does; no when it does not (an essay, a forecast from a model, a paper on something
  else). **fit_note**: one sentence, and what the record could not hold when something important did not fit it.

Every quote is copied exactly as it appears. Do not paraphrase, correct, translate or join passages with ellipses.
"""


def _q():
    return {"type": "object", "properties": {"quote": {"type": "string"}, "page": {"type": "integer"}}, "required": ["quote", "page"]}


SCHEMA = {"type": "object", "properties": {
    "paper": {"type": "object", "properties": {
        "ai_scope": {"type": "string", "enum": AI_SCOPE}, "exposure_kind": {"type": "string", "enum": EXPOSURE}, "exposure_measure": {"type": "string"},
        "design": {"type": "string", "enum": DESIGN}, "identification": {"type": "string"},
        "data_kinds": {"type": "array", "items": {"type": "string", "enum": DATA}}, "data_names": {"type": "array", "items": {"type": "string"}},
        "unit": {"type": "string", "enum": UNIT}, "countries": {"type": "array", "items": {"type": "string"}},
        "period_start_year": {"type": "integer"}, "period_end_year": {"type": "integer"}, "n_units": {"type": "integer"}, "n_observations": {"type": "integer"},
        "document_type": {"type": "string", "enum": DOC},
        "evidence": {"type": "object", "properties": {"ai_measure": _q(), "data": _q(), "design": _q()}, "required": ["ai_measure", "data", "design"]}},
        "required": ["ai_scope", "exposure_kind", "exposure_measure", "design", "identification", "data_kinds", "data_names", "unit", "countries",
                     "period_start_year", "period_end_year", "n_units", "n_observations", "document_type", "evidence"]},
    "findings": {"type": "array", "items": {"type": "object", "properties": {
        "outcome_kind": {"type": "string", "enum": OUTCOME}, "outcome_measure": {"type": "string"}, "population": {"type": "string"}, "comparison": {"type": "string"},
        "direction": {"type": "string", "enum": DIRECTION}, "estimate": {"type": "string"}, "estimate_unit": {"type": "string", "enum": EST_UNIT},
        "uncertainty": {"type": "string"}, "horizon": {"type": "string"}, "is_main": {"type": "boolean"}, "quote": {"type": "string"}, "page": {"type": "integer"}},
        "required": ["outcome_kind", "outcome_measure", "population", "comparison", "direction", "estimate", "estimate_unit", "uncertainty", "horizon", "is_main", "quote", "page"]}},
    "fit": {"type": "object", "properties": {"fits": {"type": "string", "enum": ["yes", "partly", "no"]}, "fit_note": {"type": "string"}}, "required": ["fits", "fit_note"]}},
    "required": ["paper", "findings", "fit"]}


def phash():
    return hashlib.sha256((PROMPT + json.dumps(SCHEMA, sort_keys=True)).encode()).hexdigest()[:10]


def draw(n):
    """Papers the full-text rule includes, without a flag and with a readable text: most from the papers the judge is sure of,
    a fifth from the band between 0.05 and 0.5 (what do the papers near the cut look like in the record?)."""
    rows = [r for r in csv.DictReader(DECISIONS.open(encoding="utf-8")) if r["decision"] == "included" and (TXT / f"{r['record_id']}.txt").exists()]
    hi = sorted((r for r in rows if r["band"] == "0.5 and over"), key=lambda r: r["record_id"])
    mid = sorted((r for r in rows if r["band"] == "0.05 to 0.5"), key=lambda r: r["record_id"])
    rnd = random.Random(SEED)
    k = max(1, n // 5)
    pick = rnd.sample(hi, n - k) + rnd.sample(mid, k)
    TRIAL.mkdir(parents=True, exist_ok=True)
    with (TRIAL / "papers.csv").open("w", newline="", encoding="utf-8") as f:
        w = csv.DictWriter(f, fieldnames=["record_id", "band", "lowest_mean", "abstract_verdict", "doi", "title"]); w.writeheader()
        w.writerows({k2: r[k2] for k2 in ("record_id", "band", "lowest_mean", "abstract_verdict", "doi", "title")} for r in pick)
    print(f"{len(pick)} papers ({n - k} at 0.5 and over, {k} between 0.05 and 0.5; seed {SEED}) -> {(TRIAL / 'papers.csv').relative_to(ROOT)}")
    return 0


def papers():
    return list(csv.DictReader((TRIAL / "papers.csv").open(encoding="utf-8")))


def store():
    from .llm import MODEL
    d = ROOT / "labeling" / "llm" / f"t3_record_{phash()}_{MODEL}"
    d.mkdir(parents=True, exist_ok=True)
    return d


def run(a):
    from .llm import MODEL, Cache, cached_call, client as make_client, spent
    (OUT / "prompts").mkdir(parents=True, exist_ok=True)
    (OUT / "prompts" / "t3_record_v0.md").write_text(f"<!-- the T3 record, draft v0; hash {phash()} (prompt and schema) -->\n\n" + PROMPT, encoding="utf-8")
    ps = papers()
    print(f"{len(ps)} papers x {len(RUNS)} readings (prompt {phash()}, {MODEL})")
    if not a.yes:
        print("pass --yes to run"); return 0
    client, sdir = make_client(), store()

    def one(job):
        r, run_tag = job
        text = (TXT / f"{r['record_id']}.txt").read_text(encoding="utf-8", errors="ignore")[:600_000]
        cache = Cache(sdir / f"{r['record_id']}.jsonl")
        try:
            cached_call(cache, client, f"t3_record:{run_tag}", PROMPT, f"Title: {r['title']}\n\n{text}", SCHEMA, model=MODEL, max_tokens=32000)
            return None
        except Exception as e:  # noqa: BLE001
            return f"{r['record_id']} {run_tag}: {str(e)[:120]}"
    with ThreadPoolExecutor(max_workers=4) as ex:
        errs = [e for e in ex.map(one, [(r, t) for r in ps for t in RUNS]) if e]
    for e in errs:
        print("  ", e)
    print(f"${spent(sdir, MODEL):.2f} for the answers in this store (thinking included)")
    return review(a)


def same(x, y):
    return json.dumps(x, sort_keys=True) == json.dumps(y, sort_keys=True)


def review(a):
    import os
    os.environ.setdefault("FULLTEXT_TIER", "T3")
    from ..screening import fulltext_judge as J
    from .llm import Cache
    J.TXT = TXT
    sdir, ps = store(), papers()
    md = [f"# The T3 record on {len(ps)} papers: a trial (prompt {phash()})", "",
          "Two readings a paper. A quote marked ✓ stands on its page (or a neighbouring one); ✗ was not found in the text. "
          "\"Agree\" lists the fields on which the two readings give the same answer.", ""]
    agree, quotes, fits, doc, n_find, recs = Counter(), Counter(), Counter(), Counter(), [], []
    FIELDS = ("ai_scope", "exposure_kind", "design", "unit", "document_type", "data_kinds", "countries", "period_start_year", "period_end_year", "n_units")
    for r in ps:
        cache = Cache(sdir / f"{r['record_id']}.jsonl")
        ans = {t: (cache.get(f"t3_record:{t}") or {}).get("answer") for t in RUNS}
        if not ans[RUNS[0]]:
            md += [f"## {r['title'][:110]}", "", "no answer", ""]; continue
        _, pages = J.load_text(r["record_id"])
        A, B = ans[RUNS[0]], ans.get(RUNS[1])
        p = A["paper"]

        def mark(q):
            st = J.check_quote(q.get("quote"), int(q.get("page") or 0), pages)
            ok = st in J.FOUND; quotes["found" if ok else "not found"] += 1
            return "✓" if ok else "✗"
        both = [f for f in FIELDS if B and same(p.get(f), B["paper"].get(f))]
        for f in FIELDS:
            if B:
                agree[f] += f in both
        fits[A["fit"]["fits"]] += 1; doc[p["document_type"]] += 1; n_find.append(len(A["findings"]))
        md += [f"## {r['title'][:140]}", "",
               f"`{r['record_id']}` · judge {r['lowest_mean']} · {p['document_type'].replace('_', ' ')} · fits: **{A['fit']['fits']}** — {A['fit']['fit_note']}", "",
               f"- **AI variable:** {p['exposure_kind'].replace('_', ' ')} ({p['ai_scope'].replace('_', ' ')}): {p['exposure_measure']} {mark(p['evidence']['ai_measure'])}",
               f"- **Design:** {p['design'].replace('_', ' ')}. {p['identification']} {mark(p['evidence']['design'])}",
               f"- **Data:** {', '.join(x.replace('_', ' ') for x in p['data_kinds'])}: {'; '.join(p['data_names'])} {mark(p['evidence']['data'])}",
               f"- **Unit, place, time:** {p['unit']}; {', '.join(p['countries']) or 'not stated'}; {p['period_start_year'] or '?'} to {p['period_end_year'] or '?'}; "
               f"{p['n_units']:,} units, {p['n_observations']:,} observations",
               f"- **Agree across the two readings:** {', '.join(both) or 'none'}" + (f" (not: {', '.join(f for f in FIELDS if f not in both)})" if B and len(both) < len(FIELDS) else ""),
               f"- **Findings:** {len(A['findings'])} in the first reading, {len(B['findings']) if B else 0} in the second", "",
               "| | Outcome | For whom | Compared with | Found | Estimate | |", "|---|---|---|---|---|---|---|"]
        for x in A["findings"]:
            md.append(f"| {'main' if x['is_main'] else ''} | {x['outcome_kind'].replace('_', ' ')}: {x['outcome_measure'][:60]} | {x['population'][:60]} | {x['comparison'][:90]} | "
                      f"{x['direction'].replace('_', ' ')} | {x['estimate'][:30]}{(' (' + x['uncertainty'][:30] + ')') if x['uncertainty'] else ''} | {mark(x)} p. {x['page']} |".replace("\n", " "))
        md.append("")
        recs.append({"record_id": r["record_id"], "title": r["title"], **{t: ans[t] for t in RUNS}})
    TRIAL.mkdir(parents=True, exist_ok=True)
    (TRIAL / "review.md").write_text("\n".join(md) + "\n", encoding="utf-8")
    with (TRIAL / "records.jsonl").open("w", encoding="utf-8") as f:
        for x in recs:
            f.write(json.dumps(x, ensure_ascii=False) + "\n")
    n = len(recs)
    summary = {"papers": n, "prompt": phash(), "fits": dict(fits), "document_type": dict(doc), "findings_per_paper": sorted(n_find),
               "quotes": dict(quotes), "fields_on_which_two_readings_agree": {f: f"{agree[f]} of {n}" for f in FIELDS}}
    (TRIAL / "summary.json").write_text(json.dumps(summary, indent=1) + "\n", encoding="utf-8")
    print(json.dumps(summary, indent=1))
    return 0


def main() -> int:
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--draw", type=int); ap.add_argument("--run", action="store_true"); ap.add_argument("--review", action="store_true"); ap.add_argument("--yes", action="store_true")
    a = ap.parse_args()
    if a.draw:
        return draw(a.draw)
    if a.run:
        return run(a)
    if a.review:
        return review(a)
    ap.print_help(); return 0


if __name__ == "__main__":
    sys.exit(main())
