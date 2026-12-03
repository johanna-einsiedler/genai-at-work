#!/usr/bin/env python3
"""A record for the labour-market tier (T3): a first design and its trial (the user, 3 Dec 2026).

    python3 -m scripts.extraction.t3_record --draw 10            # the trial's papers -> labeling/t3/trial/papers.csv
    python3 -m scripts.extraction.t3_record --run --yes          # two readings a paper (live), quotes checked
    python3 -m scripts.extraction.t3_record --review             # labeling/t3/trial/review.md and summary.json, no model call
    python3 -m scripts.extraction.t3_record --all --batch --yes  # every included T3 paper, one reading, as batch jobs (half price)
    python3 -m scripts.extraction.t3_record --export             # labeling/t3/records.jsonl, papers.csv, findings.csv, summary.json; no model call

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
DRAW = OUT / "trial" / "papers.csv"
TXT = ROOT / "data" / "pdfs" / "txt" / "T3"
DECISIONS = ROOT / "screening" / "fulltext" / "T3" / "fulltext_decisions.csv"
SEED = 3
RUNS = ("r1", "r2")

VERSION = "v2"     # v2 (the user, 3 Dec 2026): the AI measure gains `ai_skill_demand` for this tier (EXTRA); v1 is prompt 269f81adfd, labeling/t3/trial_v1/. v0 (3 Dec 2026, prompt ec36131808): categories of its own for design, data, unit and outcome; its text is labeling/t3/prompts/t3_record_v0.md
# v1 (the user, 3 Dec 2026): the study variables and finding types are the review's own taxonomy (scripts/extraction/taxonomy.py and the
# taxonomy sheet), which already holds what a labour-market study needs (scale, data source, AI measure, unit up to occupation and
# region, focus topic and dimension, the labour-market finding types), so that T1 and T3 records speak one vocabulary. Kept from v0,
# because the taxonomy has no place for them: the findings as comparisons, the named AI measure, the kind of document, the fit. New: how
# an exposure measure is built, after the grouping of del Rio-Chanona et al. (2025, section 3: expert judgement, patents, generative AI).
SHARED = ("scale", "research_design", "identification_strategy", "unit_of_analysis", "data_source", "sample_representativeness", "ai_measure", "focus_topic", "focus_dimension")
# Categories this tier adds to a taxonomy variable. The taxonomy's AI measure (exposure, adoption, observed usage, experimental access)
# has no place for studies whose AI variable is the demand for AI skills in job postings, which the T3 criteria count ("AI is the
# implicit exposure"); in v1 the model filed them under adoption. The category is added here and not in taxonomy.py or the sheet,
# because the Work experiments extraction quotes the taxonomy in its design prompt, and a new category there is a new prompt version
# for every T1 record.
EXTRA = {"ai_measure": [{"code": "ai_skill_demand", "label": "AI skill demand",
                         "definition": "the AI variable is the demand for AI skills or AI talent, read from job postings, CVs or similar text: how often employers ask for AI-related skills, not whether they or their workers use AI"}]}
TRIAL = OUT / f"trial_{VERSION}"  # v0's results are in labeling/t3/trial/ (its papers.csv is the draw every version reads), v1's in trial_v1/
AI_SCOPE = ["generative_ai", "ai_and_machine_learning", "automation_or_robots_with_an_ai_measure", "other"]
BASIS = ["expert_judgement", "model_or_llm_annotation", "patents", "usage_data", "job_postings_or_text", "survey_or_firm_records", "event_or_release_date", "other", "not_applicable"]
DOC = ["journal_article", "working_paper_or_preprint", "conference_paper", "thesis", "report", "book_or_chapter", "abstract_or_poster", "other"]
DIRECTION = ["increase", "decrease", "no_clear_change", "mixed", "not_a_comparison"]
EST_UNIT = ["percent", "percentage_points", "log_points", "standard_deviations", "level", "share", "other", "none"]


def _tax():
    from . import taxonomy as T
    return T, {d["field"]: d for d in T.VARIABLES}


def codes(field):
    T, _ = _tax()
    return list(T.options(field)) + [x["code"] for x in EXTRA.get(field, [])]


def taxonomy_text():
    """The shared variables as the taxonomy words them: label, help, and every code with its definition."""
    T, V = _tax()
    out = []
    for f in SHARED + ("finding_type",):
        d = V[f]
        rows = list(T.option_rows(f)) + EXTRA.get(f, [])
        opts = "; ".join(f"`{r['code']}`" + (f" ({r['definition']})" if r.get("definition") else "") for r in rows)
        many = " A list: all that apply." if d["type"] == "multi" else ""
        out.append((f, f"- **{f}** ({d['label']}): {' '.join((d.get('help') or '').split())}.{many} One of: {opts}."))
    return dict(out)


def prompt():
    tx = taxonomy_text()
    return f"""# A record of one paper on AI and the labour market

You read the full text of one paper (each page starts with a line `=== PAGE n ===`; n is the page you cite). The paper
was kept by a review of studies that relate artificial intelligence to a labour-market quantity in data. Fill the
record below from the paper alone. Do not judge whether the paper is good; record what it is and what it finds. The
variables marked (taxonomy) are those of the review's taxonomy, which also codes experiments: take the code whose
definition fits this paper's main analysis, also where the wording of a definition has an experiment in mind.

## paper

{chr(10).join(tx[f] + " (taxonomy)" for f in SHARED)}
- **ai_scope**: what the AI in the paper is: generative_ai (large language models, ChatGPT, image generators, AI
  coding assistants), ai_and_machine_learning (AI in the broad sense), automation_or_robots_with_an_ai_measure, other.
- **exposure_measure**: the paper's AI variable by its name and source, in a few words ("Felten et al. AIOE index",
  "share of firms reporting AI use in the Business Trends and Outlook Survey", "release of ChatGPT, November 2022").
- **exposure_basis**: what the AI variable is built from: expert_judgement (experts or crowd workers rate tasks or
  occupations), model_or_llm_annotation (a language model or classifier rates them), patents, usage_data (logs of what
  people do with an AI tool), job_postings_or_text (AI terms in postings, reports or filings), survey_or_firm_records
  (stated or recorded use), event_or_release_date (before and after a release or a rule), other; not_applicable when
  the paper has no AI variable of its own.
- **data_names**: the datasets by name ("Lightcast job postings", "Upwork", "Current Population Survey").
- **countries**: the countries the data cover (a list; "many" as one entry when the paper covers more than ten).
- **period_start_year**, **period_end_year**: the years the data cover (0 when not stated).
- **sample_size**: the number of units of the kind given under unit_of_analysis in the main analysis (0 when not
  stated). **n_observations**: the number of observations in the main analysis (0 when not stated).
- **document_type**: what the file is: journal_article, working_paper_or_preprint, conference_paper, thesis, report,
  book_or_chapter, abstract_or_poster (the file holds an abstract, a poster or slides and not the study), other.
- **evidence**: three passages, each a verbatim quote of 10 to 60 words from a single page with that page's number:
  one that states the AI measure, one that states the data, one that states the design or the main comparison.

## findings

The paper's findings on labour-market outcomes, the main ones first, at most twelve. A finding is one statement the
paper supports with its data: an outcome, a group, a comparison and what was found. For each:

{tx["finding_type"]} (taxonomy)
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
  when only some of its analysis does; no when it does not (an essay, a forecast from a model, a paper whose only
  outcomes are perceptions or intentions, a paper on something else). **fit_note**: one sentence, and what the record
  could not hold when something important did not fit it.

Every quote is copied exactly as it appears. Do not paraphrase, correct, translate or join passages with ellipses.
"""


def _q():
    return {"type": "object", "properties": {"quote": {"type": "string"}, "page": {"type": "integer"}}, "required": ["quote", "page"]}


def schema():
    T, V = _tax()

    def var(f):
        e = {"type": "string", "enum": codes(f)}
        return {"type": "array", "items": e} if V[f]["type"] == "multi" else e
    return {"type": "object", "properties": {
        "paper": {"type": "object", "properties": {
            **{f: var(f) for f in SHARED},
            "ai_scope": {"type": "string", "enum": AI_SCOPE}, "exposure_measure": {"type": "string"}, "exposure_basis": {"type": "string", "enum": BASIS},
            "data_names": {"type": "array", "items": {"type": "string"}}, "countries": {"type": "array", "items": {"type": "string"}},
            "period_start_year": {"type": "integer"}, "period_end_year": {"type": "integer"}, "sample_size": {"type": "integer"}, "n_observations": {"type": "integer"},
            "document_type": {"type": "string", "enum": DOC},
            "evidence": {"type": "object", "properties": {"ai_measure": _q(), "data": _q(), "design": _q()}, "required": ["ai_measure", "data", "design"]}},
            "required": list(SHARED) + ["ai_scope", "exposure_measure", "exposure_basis", "data_names", "countries", "period_start_year", "period_end_year", "sample_size",
                                        "n_observations", "document_type", "evidence"]},
        "findings": {"type": "array", "items": {"type": "object", "properties": {
            "finding_type": {"type": "string", "enum": codes("finding_type")}, "outcome_measure": {"type": "string"}, "population": {"type": "string"}, "comparison": {"type": "string"},
            "direction": {"type": "string", "enum": DIRECTION}, "estimate": {"type": "string"}, "estimate_unit": {"type": "string", "enum": EST_UNIT},
            "uncertainty": {"type": "string"}, "horizon": {"type": "string"}, "is_main": {"type": "boolean"}, "quote": {"type": "string"}, "page": {"type": "integer"}},
            "required": ["finding_type", "outcome_measure", "population", "comparison", "direction", "estimate", "estimate_unit", "uncertainty", "horizon", "is_main", "quote", "page"]}},
        "fit": {"type": "object", "properties": {"fits": {"type": "string", "enum": ["yes", "partly", "no"]}, "fit_note": {"type": "string"}}, "required": ["fits", "fit_note"]}},
        "required": ["paper", "findings", "fit"]}


def phash():
    return hashlib.sha256((prompt() + json.dumps(schema(), sort_keys=True)).encode()).hexdigest()[:10]


def draw(n):
    """Papers the full-text rule includes, without a flag and with a readable text: most from the papers the judge is sure of,
    a fifth from the band between 0.05 and 0.5 (what do the papers near the cut look like in the record?)."""
    rows = [r for r in csv.DictReader(DECISIONS.open(encoding="utf-8")) if r["decision"] == "included" and (TXT / f"{r['record_id']}.txt").exists()]
    hi = sorted((r for r in rows if r["band"] == "0.5 and over"), key=lambda r: r["record_id"])
    mid = sorted((r for r in rows if r["band"] == "0.05 to 0.5"), key=lambda r: r["record_id"])
    rnd = random.Random(SEED)
    k = max(1, n // 5)
    pick = rnd.sample(hi, n - k) + rnd.sample(mid, k)
    DRAW.parent.mkdir(parents=True, exist_ok=True)
    with DRAW.open("w", newline="", encoding="utf-8") as f:
        w = csv.DictWriter(f, fieldnames=["record_id", "band", "lowest_mean", "abstract_verdict", "doi", "title"]); w.writeheader()
        w.writerows({k2: r[k2] for k2 in ("record_id", "band", "lowest_mean", "abstract_verdict", "doi", "title")} for r in pick)
    print(f"{len(pick)} papers ({n - k} at 0.5 and over, {k} between 0.05 and 0.5; seed {SEED}) -> {DRAW.relative_to(ROOT)}")
    return 0


def papers():
    return list(csv.DictReader(DRAW.open(encoding="utf-8")))


def store():
    from .llm import MODEL
    d = ROOT / "labeling" / "llm" / f"t3_record_{phash()}_{MODEL}"
    d.mkdir(parents=True, exist_ok=True)
    return d


def run(a):
    from .llm import MODEL, Cache, cached_call, client as make_client, spent
    (OUT / "prompts").mkdir(parents=True, exist_ok=True)
    (OUT / "prompts" / f"t3_record_{VERSION}.md").write_text(f"<!-- the T3 record, {VERSION}; hash {phash()} (prompt and schema) -->\n\n" + prompt(), encoding="utf-8")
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
            cached_call(cache, client, f"t3_record:{run_tag}", prompt(), f"Title: {r['title']}\n\n{text}", schema(), model=MODEL, max_tokens=32000)
            return None
        except Exception as e:  # noqa: BLE001
            return f"{r['record_id']} {run_tag}: {str(e)[:120]}"
    with ThreadPoolExecutor(max_workers=4) as ex:
        errs = [e for e in ex.map(one, [(r, t) for r in ps for t in RUNS]) if e]
    for e in errs:
        print("  ", e)
    print(f"${spent(sdir, MODEL):.2f} for the answers in this store (thinking included)")
    return review(a)


def included():
    """The T3 papers the full-text rule includes and whose text is readable: [{record_id, title, …}]."""
    return [r for r in csv.DictReader(DECISIONS.open(encoding="utf-8")) if r["decision"].startswith("included") and (TXT / f"{r['record_id']}.txt").exists()]


def run_all(a):
    """One reading (r1) of every included paper. With --batch the calls go as batch jobs; what a job leaves open is called live."""
    from .llm import MODEL, Cache, cached_call, client as make_client, spent
    (OUT / "prompts").mkdir(parents=True, exist_ok=True)
    (OUT / "prompts" / f"t3_record_{VERSION}.md").write_text(f"<!-- the T3 record, {VERSION}; hash {phash()} (prompt and schema) -->\n\n" + prompt(), encoding="utf-8")
    ps, sdir = included(), store()
    if a.limit:
        ps = ps[:a.limit]
    P, SC = prompt(), schema()
    have = sum(1 for r in ps if (sdir / f"{r['record_id']}.jsonl").exists() and Cache(sdir / f"{r['record_id']}.jsonl").get("t3_record:r1"))
    print(f"{len(ps)} included papers, {have} with a record, {len(ps) - have} to read (prompt {phash()}, {MODEL})", flush=True)
    if not a.yes:
        print("pass --yes to run"); return 0

    def ask(client, r):
        text = (TXT / f"{r['record_id']}.txt").read_text(encoding="utf-8", errors="ignore")[:600_000]
        return cached_call(Cache(sdir / f"{r['record_id']}.jsonl"), client, "t3_record:r1", P, f"Title: {r['title']}\n\n{text}", SC, model=MODEL, max_tokens=32000)
    if a.batch:
        from ..screening.fulltext_batch import rounds

        def build(col):
            for r in ps:
                ask(col, r)
        rounds(build, "t3rec", MODEL)
    client = make_client()

    def one(r):
        try:
            ask(client, r)
        except Exception as e:  # noqa: BLE001
            return f"{r['record_id']}: {str(e)[:120]}"
    with ThreadPoolExecutor(max_workers=4) as ex:
        errs = [e for e in ex.map(one, ps) if e]
    for e in errs[:10]:
        print("  ", e)
    print(f"${spent(sdir, MODEL):.2f} for the answers in this store (thinking included, batch answers at half price)")
    return export(a)


def export(a):
    """The records of the included papers as files: records.jsonl (as answered, with the quote checks), papers.csv (one row
    a paper), findings.csv (one row a finding), summary.json."""
    import os
    os.environ.setdefault("FULLTEXT_TIER", "T3")
    from ..screening import fulltext_judge as J
    from .llm import Cache
    J.TXT = TXT
    sdir = store()
    recs, prow, frow, quotes = [], [], [], Counter()
    for r in included():
        f = sdir / f"{r['record_id']}.jsonl"
        ans = (Cache(f).get("t3_record:r1") or {}).get("answer") if f.exists() else None
        if not ans:
            continue
        _, pages = J.load_text(r["record_id"])

        def chk(q):
            st = J.check_quote(q.get("quote"), int(q.get("page") or 0), pages)
            quotes["found" if st in J.FOUND else "not found"] += 1
            return st
        p = ans["paper"]
        ev = {k: chk(v) for k, v in p["evidence"].items()}
        for i, x in enumerate(ans["findings"], 1):
            x["_check"] = chk(x)
            frow.append({"record_id": r["record_id"], "finding": i, **{k: (x[k] if not isinstance(x[k], bool) else int(x[k])) for k in
                         ("finding_type", "outcome_measure", "population", "comparison", "direction", "estimate", "estimate_unit", "uncertainty", "horizon", "is_main", "page", "quote")}, "quote_check": x["_check"]})
        prow.append({"record_id": r["record_id"], "title": r["title"], "doi": r.get("doi", ""), "judge_lowest_mean": r.get("lowest_mean", ""), "fits": ans["fit"]["fits"], "fit_note": ans["fit"]["fit_note"],
                     **{k: ("|".join(p[k]) if isinstance(p[k], list) else p[k]) for k in list(SHARED) + ["ai_scope", "exposure_measure", "exposure_basis", "data_names", "countries", "period_start_year",
                                                                                                         "period_end_year", "sample_size", "n_observations", "document_type"]},
                     "n_findings": len(ans["findings"]), "n_main_findings": sum(1 for x in ans["findings"] if x["is_main"]), **{f"evidence_{k}": v for k, v in ev.items()}})
        recs.append({"record_id": r["record_id"], "title": r["title"], "prompt": phash(), "record": ans, "evidence_checks": ev})
    if not recs:
        print("no record yet"); return 0
    with (OUT / "records.jsonl").open("w", encoding="utf-8") as f:
        for x in recs:
            f.write(json.dumps(x, ensure_ascii=False) + "\n")
    for name, rows in (("papers.csv", prow), ("findings.csv", frow)):
        with (OUT / name).open("w", newline="", encoding="utf-8") as f:
            w = csv.DictWriter(f, fieldnames=list(rows[0].keys())); w.writeheader(); w.writerows(rows)
    summary = {"papers": len(recs), "of_included": len(included()), "prompt": phash(), "version": VERSION, "fits": dict(Counter(x["fits"] for x in prow).most_common()),
               "findings": len(frow), "main_findings": sum(x["is_main"] for x in frow), "quotes": dict(quotes),
               "document_type": dict(Counter(x["document_type"] for x in prow).most_common()), "ai_measure": dict(Counter(x["ai_measure"] for x in prow).most_common()),
               "research_design": dict(Counter(x["research_design"] for x in prow).most_common()), "data_source": dict(Counter(d for x in prow for d in x["data_source"].split("|") if d).most_common()),
               "unit_of_analysis": dict(Counter(x["unit_of_analysis"] for x in prow).most_common()), "finding_type": dict(Counter(x["finding_type"] for x in frow).most_common()),
               "direction_of_main_findings": dict(Counter(x["direction"] for x in frow if x["is_main"]).most_common())}
    (OUT / "summary.json").write_text(json.dumps(summary, indent=1) + "\n", encoding="utf-8")
    print(json.dumps(summary, indent=1))
    return 0


def same(x, y):
    return json.dumps(x, sort_keys=True) == json.dumps(y, sort_keys=True)


def review(a):
    import os
    os.environ.setdefault("FULLTEXT_TIER", "T3")
    from ..screening import fulltext_judge as J
    from .llm import Cache
    J.TXT = TXT
    sdir, ps = store(), papers()
    md = [f"# The T3 record ({VERSION}) on {len(ps)} papers: a trial (prompt {phash()})", "",
          "Two readings a paper. A quote marked ✓ stands on its page (or a neighbouring one); ✗ was not found in the text. "
          "\"Agree\" lists the fields on which the two readings give the same answer.", ""]
    agree, quotes, fits, doc, ft, n_find, recs = Counter(), Counter(), Counter(), Counter(), Counter(), [], []
    FIELDS = SHARED + ("ai_scope", "exposure_basis", "document_type", "countries", "period_start_year", "period_end_year", "sample_size")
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
        fits[A["fit"]["fits"]] += 1; doc[p["document_type"]] += 1; n_find.append(len(A["findings"])); ft.update(x["finding_type"] for x in A["findings"])
        md += [f"## {r['title'][:140]}", "",
               f"`{r['record_id']}` · judge {r['lowest_mean']} · {p['document_type'].replace('_', ' ')} · fits: **{A['fit']['fits']}** — {A['fit']['fit_note']}", "",
               f"- **AI variable:** {p['ai_measure'].replace('_', ' ')} ({p['ai_scope'].replace('_', ' ')}; built from {p['exposure_basis'].replace('_', ' ')}): {p['exposure_measure']} {mark(p['evidence']['ai_measure'])}",
               f"- **Design:** {p['research_design'].replace('_', ' ')}, {p['identification_strategy'].replace('_', ' ')}; scale {p['scale']}; focus {p['focus_topic'].replace('_', ' ')} ({', '.join(p['focus_dimension']) or 'no side given'}) {mark(p['evidence']['design'])}",
               f"- **Data:** {', '.join(x.replace('_', ' ') for x in p['data_source'])} ({p['sample_representativeness'].replace('_', ' ')}): {'; '.join(p['data_names'])} {mark(p['evidence']['data'])}",
               f"- **Unit, place, time:** {p['unit_of_analysis'].replace('_', ' ')}; {', '.join(p['countries']) or 'not stated'}; {p['period_start_year'] or '?'} to {p['period_end_year'] or '?'}; "
               f"{p['sample_size']:,} units, {p['n_observations']:,} observations",
               f"- **Agree across the two readings:** {', '.join(both) or 'none'}" + (f" (not: {', '.join(f for f in FIELDS if f not in both)})" if B and len(both) < len(FIELDS) else ""),
               f"- **Findings:** {len(A['findings'])} in the first reading, {len(B['findings']) if B else 0} in the second", "",
               "| | Outcome | For whom | Compared with | Found | Estimate | |", "|---|---|---|---|---|---|---|"]
        for x in A["findings"]:
            md.append(f"| {'main' if x['is_main'] else ''} | {x['finding_type'].replace('_', ' ')}: {x['outcome_measure'][:60]} | {x['population'][:60]} | {x['comparison'][:90]} | "
                      f"{x['direction'].replace('_', ' ')} | {x['estimate'][:30]}{(' (' + x['uncertainty'][:30] + ')') if x['uncertainty'] else ''} | {mark(x)} p. {x['page']} |".replace("\n", " "))
        md.append("")
        recs.append({"record_id": r["record_id"], "title": r["title"], **{t: ans[t] for t in RUNS}})
    TRIAL.mkdir(parents=True, exist_ok=True)
    (TRIAL / "review.md").write_text("\n".join(md) + "\n", encoding="utf-8")
    with (TRIAL / "records.jsonl").open("w", encoding="utf-8") as f:
        for x in recs:
            f.write(json.dumps(x, ensure_ascii=False) + "\n")
    n = len(recs)
    summary = {"papers": n, "version": VERSION, "prompt": phash(), "finding_types": dict(ft), "fits": dict(fits), "document_type": dict(doc), "findings_per_paper": sorted(n_find),
               "quotes": dict(quotes), "fields_on_which_two_readings_agree": {f: f"{agree[f]} of {n}" for f in FIELDS}}
    (TRIAL / "summary.json").write_text(json.dumps(summary, indent=1) + "\n", encoding="utf-8")
    print(json.dumps(summary, indent=1))
    return 0


def main() -> int:
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--draw", type=int); ap.add_argument("--run", action="store_true"); ap.add_argument("--review", action="store_true"); ap.add_argument("--yes", action="store_true")
    ap.add_argument("--all", action="store_true", help="every included T3 paper, one reading"); ap.add_argument("--batch", action="store_true"); ap.add_argument("--export", action="store_true")
    ap.add_argument("--limit", type=int)
    a = ap.parse_args()
    if a.all:
        return run_all(a)
    if a.export:
        return export(a)
    if a.draw:
        return draw(a.draw)
    if a.run:
        return run(a)
    if a.review:
        return review(a)
    ap.print_help(); return 0


if __name__ == "__main__":
    sys.exit(main())
