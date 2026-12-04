#!/usr/bin/env python3
"""The labour-market record, v3, in three independent passes, as batch jobs that can be collected later and by someone
else (the user, 4 Dec 2026; the design is team_notes/t3_v3_passes.md, the fields are team_notes/t3_v3_extraction_spec.md).

    python3 -m scripts.extraction.t3_v3 --set page --plan                   # what would be asked, no call
    python3 -m scripts.extraction.t3_v3 --trial 2 --yes                     # two papers read live, to see the answers
    python3 -m scripts.extraction.t3_v3 --set page --readings 2 --submit NAME --yes
    python3 -m scripts.extraction.t3_v3 --status NAME
    python3 -m scripts.extraction.t3_v3 --collect NAME                      # any time later, on any machine with the key

Three passes a paper, each a call of its own that reads the whole text and needs no other pass's answer:

    A  labels      what kind of study this is (the first track's shared codes, the data type, the sector, the gate)
    C  estimands   what the paper estimates: outcome (concept and variable), shock, intensity, group
    B  results     the numbers: each with its table cell, kind, unit and uncertainty, and the specifications behind them

The draft recommended running C before B, so that B files each number under an estimand. That makes B wait for C, and a
run that waits needs someone online in between. Here the three are independent, as the user first proposed: every
result of B carries the outcome, the group and the exposure in words and codes, and the export links results to
estimands in code afterwards. So one submission is the whole run.

Submitting needs the network for a minute. After that nothing here has to be running: the jobs run at Google and their
answers stay there (a job from 27 November still returned its answers on 4 December; the documentation gives no period,
and a job that has not finished within 48 hours expires). `--submit` writes labeling/t3/v3/jobs/NAME.json, which is in
git: the job names, the prompt hashes and which paper, pass and reading each request is, no key and no path of this
machine. Anyone with the repository and the project's Gemini key (GOOGLE_API_KEY in .env; the jobs belong to the key's
project) runs `--collect NAME`: the answers go to labeling/t3/v3/answers/NAME.jsonl (in git too) and into the local
caches. `--submit` under the same name asks only for what no job and no cache holds yet, so it can be repeated after a
refused job.
"""
import argparse
import csv
import hashlib
import json
import sys
import time
from pathlib import Path

if __package__ in (None, ""):
    sys.path.insert(0, str(Path(__file__).resolve().parents[2]))
    __package__ = "scripts.extraction"

from . import t3_record as R  # noqa: E402

ROOT = Path(__file__).resolve().parents[2]
OUT = ROOT / "labeling" / "t3" / "v3"
JOBS, ANSWERS = OUT / "jobs", OUT / "answers"
TXT = R.TXT
MAX_JOB_BYTES = 8_000_000            # inline jobs are kept under 8 MB of text, as in screening/fulltext_batch.py
MAX_TEXT = 600_000
RUNS = ("r1", "r2", "r3")

NR, NA = "not_reported", "not_applicable"
CONCEPT = lambda: R.codes("finding_type")
SHOCK = ["chatgpt_nov2022", "gpt4_mar2023", "github_copilot", "image_gen_2022", "italy_chatgpt_ban", "platform_tool_rollout",
         "firm_ai_adoption_event", "multiple_or_continuous", "other", "none"]
TIMING = ["single_event", "staggered", "continuous_panel", "cross_sectional"]
INTENSITY = ["occ_index_literature", "custom_text_classification", "firm_adoption_or_spend", "worker_adoption_or_usage", "ai_skill_mentions",
             "binary_shock_or_group", "experimental_assignment", "other"]
TRANSFORM = ["level", "log", "share", "rate", "count", "index", "other"]
POLARITY = ["higher_is_more_work_or_pay", "higher_is_slack_or_loss", "reallocation_or_neutral"]
JOB_SCOPE = ["overall_market", "ai_specific_jobs_or_skills", "exposed_or_specific_roles", "complementary_or_augmented_roles"]
CHANNEL = ["automation_substitution", "augmentation_complementarity", "general_undifferentiated"]
GROUP_KIND = ["all", "career_stage", "occupation", "sector", "firm_size", "gender", "education", "region", "other"]
CAREER = ["all_workers", "entry_level_junior", "mid_career", "senior_experienced", "junior_vs_senior_gap", "other"]
SENIORITY = ["age_band", "years_experience_posting", "years_experience_cv_or_admin", "job_title_or_seniority_tier", "recent_graduates", "firm_tenure",
             "platform_experience_tier", "platform_tenure_or_history", NR, NA]
EFFECT_SCOPE = ["relative_comparison", "aggregate_level", "descriptive_share_or_level"]
AI_ROLE = ["not_ai_in_work", "employer_hiring_tool", "applicant_side_ai", "production_technology", "adoption_or_use_only", "no_labour_market_outcome"]
SECTOR = ["economy_wide", "white_collar_broad", "software_dev_it", "creative_writing_design", "accounting_finance_legal", "customer_support_bpo",
          "freelance_online_markets", "other_specific"]
CONTROLS = ["remote_work_wfh", "interest_rates_tech_cycle", "covid_rebound", "offshoring_trade", "pre_genai_automation_rbtc", "education_demographics",
            "firm_financials_size", "other"]
FIXED = ["occupation_fe", "firm_fe", "worker_fe", "industry_time_fe", "region_time_fe", "occupation_time_fe", "time_fe", "other"]
PRE_TRENDS = ["yes_supported", "yes_violated_or_mixed", "yes_result_unclear", "no", NA]
ROBUST = ["exclude_covid_period", "exclude_tech_or_it", "exclude_remote_capable", "placebo_shock_date", "placebo_unexposed_group", "alt_exposure_measure",
          "alt_controls_or_fe", "alt_estimator", "alt_sample_or_data", "other"]
ROBUST_RESULT = ["holds", "weakens", "fails_or_reverses", "mixed", NA]
SOURCE_KIND = ["table", "figure", "text"]
KIND = ["coefficient", "percent_change", "percentage_point_change", "level", "share", "elasticity", "ratio", "other"]
UNIT = R.EST_UNIT
STATED = ["increase", "decrease", "no_clear_change", "mixed", "not_stated"]

HEAD = """You read the full text of one paper (each page starts with a line `=== PAGE n ===`; n is the page you cite). The
paper was kept by a review of studies that relate artificial intelligence to a labour-market quantity in data. Record
what the paper says; do not judge whether it is good.

Rules for every field
- Never guess. What the paper does not state is `not_reported` where the field is a code, and an empty text or an empty
  list otherwise. What cannot apply to this paper's design is `not_applicable` where that code is offered.
- A code is taken from the list given; where the list has `other`, the paper's own term goes into the field named for it.
- Every quote is copied exactly as it appears, from a single page, 10 to 60 words, with that page's number. Do not
  paraphrase, correct, translate or join passages with ellipses.
"""


def enum(xs):
    return {"type": "string", "enum": list(xs)}


def quote():
    return {"type": "object", "properties": {"quote": {"type": "string"}, "page": {"type": "integer"}}, "required": ["quote", "page"]}


S, I, B_ = {"type": "string"}, {"type": "integer"}, {"type": "boolean"}
STRS = {"type": "array", "items": {"type": "string"}}


def obj(props):
    return {"type": "object", "properties": props, "required": list(props)}


# ---------------------------------------------------------------------------------------------------------- pass A: labels
def prompt_a():
    tx = R.taxonomy_text()
    return f"""# Pass A. What kind of study this is

{HEAD}
Fill one record for the paper. The variables marked (taxonomy) are those of the review's taxonomy, which also codes
experiments: take the code whose definition fits this paper's main analysis.

{chr(10).join(tx[f] + " (taxonomy)" for f in R.SHARED)}
- **primary_data_source**: the one source the paper's main labour-market outcomes are measured from, a code of
  data_source or `official_survey_or_census`. An exposure index is not an outcome source. So that the same source gets
  the same code in every paper: job boards (Indeed, BOSS Zhipin, Glassdoor) are `job_postings`; freelancing marketplaces
  (Upwork, Freelancer.com) are `online_freelancing_data`, also for their job posts; `online_platform_data` is for
  developer and web platforms (GitHub, Stack Overflow); surveys and censuses run by a government or statistical office
  (CPS, ACS, labour force surveys, BLS OEWS, JOLTS) are `official_survey_or_census`; administrative records kept by
  government (unemployment-insurance, social-security and tax registers, public employment services) are
  `public_admin_data`; `worker_household_survey` and `firm_survey` are surveys run by researchers, firms or other
  private bodies; a firm's own HR, payroll or spending records are `private_admin_data`; commercial financial
  databases (Compustat, CRSP) are `other`.
- **data_names**: the datasets by the names the paper uses ("Lightcast job postings", "Current Population Survey").
- **countries**: the countries the data cover, as the paper writes them, one entry each; a region or "global" as the
  paper writes it when it names no countries.
- **period_start**, **period_end**: the first and last period of the data, as YYYY-MM or YYYY; empty when not stated.
- **sample_size**: the number of units of the kind given under unit_of_analysis in the main analysis; 0 when not
  stated. **n_observations**: the number of observations in the main analysis; 0 when not stated.
- **document_type**: journal_article, working_paper_or_preprint, conference_paper, thesis, report, book_or_chapter,
  abstract_or_poster (the file holds an abstract, a poster or slides and not the study), other.
- **is_primary_empirical**: true when the paper analyses data itself; false for a review, a survey of the literature,
  a commentary or a forecast from a model without data.
- **ai_scope**: generative_ai (large language models, ChatGPT, image generators, AI coding assistants),
  ai_and_machine_learning (AI in the broad sense), automation_or_robots_with_an_ai_measure, other.
- **ai_role**: the role AI plays in the study. Test in this order and take the first that holds:
  1. `not_ai_in_work`: the treatment or exposure is not AI used in work (a platform's data-policy change, say).
  2. `employer_hiring_tool`: an employer uses AI inside hiring or personnel work (screening, interviewing, managing).
  3. `applicant_side_ai`: job seekers use AI to search or apply (an AI bid writer, AI-written cover letters).
  Otherwise AI changes the work itself (exposure, adoption or use in jobs, a tool released to do work, demand for AI
  skills), and the outcomes decide:
  4. `production_technology`: at least one outcome is a labour-market quantity (employment, hiring, job postings,
     wages, hours, separations, transitions between jobs).
  5. `adoption_or_use_only`: the outcomes are only rates of AI adoption or use.
  6. `no_labour_market_outcome`: the outcomes are only productivity, quality, skills or well-being.
- **sector_focus**: economy_wide, white_collar_broad, software_dev_it, creative_writing_design,
  accounting_finance_legal, customer_support_bpo, freelance_online_markets, or other_specific with the paper's term in
  **sector_term** (healthcare, academia, manufacturing).
- **fits**: yes when the paper relates an AI variable to a labour-market quantity in data; partly when only some of
  its analysis does; no when it does not (an essay, a forecast, a paper whose only outcomes are perceptions or
  intentions). **fit_note**: one sentence.
- **quote_ai_role**, **quote_data**, **quote_design**: one quote each: the passage that shows the role of the AI, the
  passage that states the data, and the passage that states the design or the main comparison.
"""


def schema_a():
    props = {f: ({"type": "array", "items": enum(R.codes(f))} if R._tax()[1][f]["type"] == "multi" else enum(R.codes(f))) for f in R.SHARED}
    props.update({"primary_data_source": enum(R.codes("data_source") + ["official_survey_or_census"]), "data_names": STRS, "countries": STRS,
                  "period_start": S, "period_end": S, "sample_size": I, "n_observations": I, "document_type": enum(R.DOC), "is_primary_empirical": B_,
                  "ai_scope": enum(R.AI_SCOPE), "ai_role": enum(AI_ROLE), "sector_focus": enum(SECTOR), "sector_term": S,
                  "fits": enum(["yes", "partly", "no"]), "fit_note": S, "quote_ai_role": quote(), "quote_data": quote(), "quote_design": quote()})
    return obj(props)


# ------------------------------------------------------------------------------------------------------- pass C: estimands
def prompt_c():
    tx = R.taxonomy_text()
    return f"""# Pass C. What the paper estimates

{HEAD}
List the paper's estimands, the main ones first, at most twelve. An estimand is one outcome, under one exposure, for one
group: a paper that studies employment and wages, for young workers and for all workers, has four. Give no numbers here.
When the paper reports an estimand for entry-level, junior or young workers, the senior or comparison group of the same
analysis is an estimand of its own, also when its result is printed in a table only.

For each estimand:
{tx["finding_type"].replace("**finding_type**", "**outcome_concept**")} (taxonomy)
- **outcome_other**: the paper's term when outcome_concept is `other`; empty otherwise.
- **outcome_variable**: the variable as the paper defines it ("log monthly employment", "new job posts per firm and month").
- **outcome_transform**: level, log, share, rate, count, index, other: how the variable enters the analysis.
- **outcome_polarity**: higher_is_more_work_or_pay (employment, hiring, postings, hours, wages, callbacks),
  higher_is_slack_or_loss (unemployment, layoffs, separations, quits, exits from a platform),
  reallocation_or_neutral (task shares, skill mix, dispersion, an adoption rate).
- **job_scope**: overall_market; ai_specific_jobs_or_skills (postings or roles that ask for AI skills);
  exposed_or_specific_roles; complementary_or_augmented_roles.
- **shock_event**: the event in time the analysis uses, if any: chatgpt_nov2022, gpt4_mar2023, github_copilot,
  image_gen_2022 (Midjourney, DALL-E 2, Stable Diffusion), italy_chatgpt_ban, platform_tool_rollout (an AI feature of
  one platform), firm_ai_adoption_event (a firm's own adoption date), multiple_or_continuous, other (the paper's term
  in **shock_other**: the release of another model, a rule), none (cross-sectional, or no event).
- **shock_date**: the date of the event as the paper uses it, YYYY-MM; empty when there is none.
- **treatment_timing**: single_event (one common date), staggered (units treated at different times),
  continuous_panel (a measure that varies over time without one cutoff), cross_sectional (one period).
- **treatment_intensity_type**: how exposure or treatment intensity is built: occ_index_literature (a published
  occupation or task exposure index), custom_text_classification (the authors classify tasks or skills in postings, CVs
  or filings), firm_adoption_or_spend, worker_adoption_or_usage (stated use or usage logs), ai_skill_mentions (the share
  or count of AI skills in postings or CVs), binary_shock_or_group (treated against control with no intensity),
  experimental_assignment (randomised access to a tool), other (the paper's term in **intensity_other**).
- **treatment_intensity_detail**: the named index or construction ("Eloundou et al. GPT-4 exposure", "monthly AI vendor
  spend per employee"); empty when there is none.
- **contrast**: what is compared, and what one unit of the exposure is ("top against bottom quartile of exposure, after
  against before November 2022", "per standard deviation of the index", "treated against control firms").
- **instrument**: the instrument when the analysis uses one; empty otherwise.
- **channel**: automation_substitution (replacement, labour-saving, displacement), augmentation_complementarity
  (assistance, human and AI working together), general_undifferentiated.
- **group_kind**: which split defines the group: all, career_stage, occupation, sector, firm_size, gender, education,
  region, other. **group**: the group as the paper names it ("workers aged 22 to 25", "all occupations").
- **career_stage**: the group's career stage, and only that: all_workers when the group is not defined by seniority
  or age (all employees, an occupation, a sector, a kind of firm); entry_level_junior (entry-level, junior,
  early-career, young, recent graduates); mid_career; senior_experienced (senior, experienced, older, managers,
  incumbents); junior_vs_senior_gap (the estimand is the gap or ratio between the two); other.
- **seniority_definition_type**: how the career stage is defined: age_band, years_experience_posting (the requirement
  in the job ad), years_experience_cv_or_admin, job_title_or_seniority_tier, recent_graduates, firm_tenure,
  platform_experience_tier (the platform's own label), platform_tenure_or_history, not_reported, or not_applicable
  for all_workers. **seniority_cutoff**: the threshold as printed ("ages 22 to 25", "0 to 2 years"); empty otherwise.
- **effect_scope**: relative_comparison (more against less exposed, treated against control); aggregate_level (a
  market-wide change or total); descriptive_share_or_level (a level, share or correlation with no counterfactual).
- **is_main**: true when the abstract or the introduction states a result for this estimand.
- **quote**: the passage that defines the outcome, the exposure or the group of this estimand.
"""


def schema_c():
    e = {"outcome_concept": enum(CONCEPT()), "outcome_other": S, "outcome_variable": S, "outcome_transform": enum(TRANSFORM),
         "outcome_polarity": enum(POLARITY), "job_scope": enum(JOB_SCOPE), "shock_event": enum(SHOCK), "shock_other": S, "shock_date": S,
         "treatment_timing": enum(TIMING), "treatment_intensity_type": enum(INTENSITY), "intensity_other": S, "treatment_intensity_detail": S,
         "contrast": S, "instrument": S, "channel": enum(CHANNEL), "group_kind": enum(GROUP_KIND), "group": S, "career_stage": enum(CAREER),
         "seniority_definition_type": enum(SENIORITY), "seniority_cutoff": S, "effect_scope": enum(EFFECT_SCOPE), "is_main": B_, "quote": quote()}
    return obj({"estimands": {"type": "array", "items": obj(e)}})


# --------------------------------------------------------------------------------------------------------- pass B: results
def prompt_b():
    tx = R.taxonomy_text()
    return f"""# Pass B. The numbers the paper reports

{HEAD}
Read the tables and their notes first, then the text. Record the paper's main results and, for a result on entry-level,
junior or young workers, the result for the senior or comparison group of the same table. At most twenty-four results.
Robustness tables are summarised under the paper, not transcribed.

## specifications: the columns or models the main results come from, at most six

- **spec_id**: S1, S2, ... **where**: "Table 3, column 2".
- **is_preferred**: true for the specification behind the paper's headline results.
- **controls_confounders**: all that apply in this specification: remote_work_wfh (remote work, teleworkability),
  interest_rates_tech_cycle (rate rises, the technology boom and bust, the business cycle), covid_rebound (the
  pandemic, the 2020 to 2022 hiring surge and its reversal), offshoring_trade (offshorability, outsourcing, trade,
  immigration), pre_genai_automation_rbtc (routine-task intensity, earlier software, robots), education_demographics
  (age, education, gender, experience), firm_financials_size, other (the paper's terms in **controls_other**). An empty
  list for a regression without such controls and for a description without a regression.
- **fixed_effects**: all that apply: occupation_fe, firm_fe, worker_fe, industry_time_fe, region_time_fe,
  occupation_time_fe, time_fe, other (the paper's terms in **fixed_effects_other**). An empty list when there are none.
- **clustered_at**: the level the standard errors are clustered at; empty when not stated.
- **n_obs**: the observations of this specification; 0 when not printed.
- **quote**: from the specification or the table's notes, the passage that lists the controls and fixed effects.

## results: one per reported number

What the number is about, in the same terms as the paper's outcomes:
{tx["finding_type"].replace("**finding_type**", "**outcome_concept**")} (taxonomy)
- **outcome_variable**: the variable as the table or the text names it.
- **group**: for whom, as printed ("workers aged 22 to 25", "all occupations"). **career_stage**: the group's career
  stage, and only that: all_workers when the group is not defined by seniority or age (all employees, an occupation, a
  sector, a kind of firm); entry_level_junior; mid_career; senior_experienced; junior_vs_senior_gap; other.
- **exposure**: the exposure or comparison the number belongs to, in the paper's words ("post-ChatGPT x high exposure",
  "per standard deviation of the exposure index").

Where it is printed and what it is:
- **spec_id**: the specification above it comes from; empty for a number from no regression.
- **source_kind**: table, figure, text. **source_label**: "Table 3". **source_row**, **source_column**: the row and
  column labels as printed; empty for text. **page**: the page.
- **cell_as_printed**: the cell or the number exactly as printed, with its stars and brackets ("-0.132***",
  "0.021 (0.008)"). **value**: the number alone, with its sign ("-0.132"); empty when a figure shows no number.
- **kind**: coefficient, percent_change, percentage_point_change, level, share, elasticity, ratio, other.
  **unit**: percent, percentage_points, log_points, standard_deviations, level, share, other, none.
- **se**, **ci_low**, **ci_high**, **ci_level** ("95"), **p_value** (a number the paper prints, never a threshold),
  **t_or_z**: as printed; empty when not printed. **stars**: the stars printed beside the number; empty when none.
- **horizon**: over what time ("12 months after the release"); empty when not stated.
- **direction_as_stated**: how the authors describe this result in words: increase, decrease, no_clear_change, mixed,
  not_stated.
- **text_quote**, **text_page**: the sentence in which the authors state this result, verbatim, and its page; empty
  and 0 when the text does not state it.
- **is_main**: true when the abstract or the introduction states this result.

## once for the paper

- **star_legend**: the legend of the significance stars as printed ("* p<0.10, ** p<0.05, *** p<0.01"); empty when
  the paper prints none.
- **pre_trends_tested**: yes_supported (pre-period coefficients near zero, parallel trends not rejected);
  yes_violated_or_mixed; yes_result_unclear (a test is mentioned, its result not reported); no (the design needs one
  and the paper reports none); not_applicable (descriptive, cross-sectional, randomised). **pre_trends_quote**: the
  passage; an empty quote with page 0 when there is none.
- **robustness_checks**: all that the paper reports beyond its main specification: exclude_covid_period,
  exclude_tech_or_it, exclude_remote_capable, placebo_shock_date, placebo_unexposed_group, alt_exposure_measure,
  alt_controls_or_fe, alt_estimator, alt_sample_or_data, other (the paper's terms in **robustness_other**). An empty
  list when it reports none.
- **robustness_result**: holds, weakens, fails_or_reverses, mixed; not_applicable when it reports no check.
  **robustness_quote**: the passage; an empty quote with page 0 when there is none.
- **remote_work_is_tested_mechanism**: true when remote work is an explanation the paper itself tests.
"""


def schema_b():
    spec = {"spec_id": S, "where": S, "is_preferred": B_, "controls_confounders": {"type": "array", "items": enum(CONTROLS)}, "controls_other": S,
            "fixed_effects": {"type": "array", "items": enum(FIXED)}, "fixed_effects_other": S, "clustered_at": S, "n_obs": I, "quote": quote()}
    res = {"outcome_concept": enum(CONCEPT()), "outcome_variable": S, "group": S, "career_stage": enum(CAREER), "exposure": S, "spec_id": S,
           "source_kind": enum(SOURCE_KIND), "source_label": S, "source_row": S, "source_column": S, "page": I, "cell_as_printed": S, "value": S,
           "kind": enum(KIND), "unit": enum(UNIT), "se": S, "ci_low": S, "ci_high": S, "ci_level": S, "p_value": S, "t_or_z": S, "stars": S,
           "horizon": S, "direction_as_stated": enum(STATED), "text_quote": S, "text_page": I, "is_main": B_}
    return obj({"specifications": {"type": "array", "items": obj(spec)}, "results": {"type": "array", "items": obj(res)},
                "star_legend": S, "pre_trends_tested": enum(PRE_TRENDS), "pre_trends_quote": quote(),
                "robustness_checks": {"type": "array", "items": enum(ROBUST)}, "robustness_other": S,
                "robustness_result": enum(ROBUST_RESULT), "robustness_quote": quote(), "remote_work_is_tested_mechanism": B_})


PASSES = {"A": (prompt_a, schema_a, 24000), "C": (prompt_c, schema_c, 40000), "B": (prompt_b, schema_b, 56000)}


def phash(p):
    pr, sc, _ = PASSES[p]
    return hashlib.sha256((pr() + json.dumps(sc(), sort_keys=True)).encode()).hexdigest()[:10]


def store(p):
    from .llm import MODEL
    d = ROOT / "labeling" / "llm" / f"t3v3_{p}_{phash(p)}_{MODEL}"
    d.mkdir(parents=True, exist_ok=True)                # the cache writes into it: a missing folder loses a paid answer
    return d


def key(p, run):
    return f"t3v3:{p}:{run}"


def write_prompts():
    d = OUT / "prompts"; d.mkdir(parents=True, exist_ok=True)
    for p, (pr, sc, _) in PASSES.items():
        (d / f"pass_{p}.md").write_text(f"<!-- the T3 record v3, pass {p}; hash {phash(p)} (prompt and schema) -->\n\n" + pr(), encoding="utf-8")
        (d / f"pass_{p}.schema.json").write_text(json.dumps(sc(), indent=1), encoding="utf-8")


# ------------------------------------------------------------------------------------------------------------- the papers
def paper_set(which, ids_file=None):
    """[{record_id, title}] with a readable text. page: the studies on the labour-market page; new: included at full text
    and without a v2 record; fit: v2 records that fit; all: every paper the full-text rule includes."""
    inc = {r["record_id"]: r for r in R.included()}
    if ids_file:
        want = [x for x in Path(ids_file).read_text().split() if x]
    elif which == "page":
        want = [p["id"] for p in json.loads((ROOT / "dashboard" / "data" / "labor_market" / "t3_genai.json").read_text())["papers"]]
    elif which in ("new", "fit"):
        v2 = {r["record_id"]: r for r in csv.DictReader((R.OUT / "papers.csv").open(encoding="utf-8"))}
        want = [r for r in inc if r not in v2] if which == "new" else [r for r, x in v2.items() if x.get("fits") == "yes"]
    else:
        want = list(inc)
    out = [{"record_id": r, "title": inc[r]["title"]} for r in want if r in inc and (TXT / f"{r}.txt").exists()]
    return out, [r for r in want if r not in {x["record_id"] for x in out}]


def requests(ps, runs, passes=None):
    """Every call the caches do not hold: (pass, record id, run, system, user, schema, max_tokens, input hash)."""
    from .llm import Cache, input_hash
    built = {p: (pr(), sc(), mt) for p, (pr, sc, mt) in PASSES.items() if not passes or p in passes}
    for r in ps:
        text = (TXT / f"{r['record_id']}.txt").read_text(encoding="utf-8", errors="ignore")[:MAX_TEXT]
        user = f"Title: {r['title']}\n\n{text}"
        for p, (system, schema, mt) in built.items():
            cache = Cache(store(p) / f"{r['record_id']}.jsonl")
            for run in runs:
                h = input_hash(system, user, schema)
                hit = cache.get(key(p, run))
                if hit and hit.get("input") in (None, h):
                    continue
                yield {"pass": p, "rid": r["record_id"], "run": run, "system": system, "user": user, "schema": schema, "max_tokens": mt, "input": h}


def plan(ps, runs, passes=None):
    reqs = list(requests(ps, runs, passes))
    size = sum(len(r["system"].encode()) + len(r["user"].encode()) for r in reqs)
    from .llm import MODEL, PRICE
    pin, pout = PRICE.get(MODEL, (0.0, 0.0))
    tok_in = size / 4                                               # about four characters a token
    # output and thinking per call, from the v2 run and the trial: about 9,000 tokens a call
    low, high = (tok_in * pin + len(reqs) * 6000 * pout) / 2e6, (tok_in * pin + len(reqs) * 14000 * pout) / 2e6
    print(f"{len(ps)} papers x pass(es) {','.join(passes or PASSES)} x reading(s) {','.join(runs)}: {len(reqs)} calls not yet answered, {size / 1e6:.0f} MB of text, "
          f"about {max(1, round(size / MAX_JOB_BYTES + 0.5))} batch jobs; prompts A {phash('A')}, C {phash('C')}, B {phash('B')} on {MODEL}")
    print(f"cost at batch rates, roughly ${low:.0f} to ${high:.0f} (input {tok_in / 1e6:.1f}M tokens; output and thinking assumed 6,000 to 14,000 tokens a call)")
    return reqs


# --------------------------------------------------------------------------------------------------------------- the trial
def trial(n, a):
    from concurrent.futures import ThreadPoolExecutor
    from .llm import MODEL, Cache, cached_call, client as make_client, spent
    ps, _ = paper_set(a.set, a.ids)
    ps = ps[:n]
    write_prompts()
    print(f"trial: {len(ps)} papers x {len(PASSES)} passes, one reading, live calls on {MODEL}")
    if not a.yes:
        print("pass --yes to run"); return 0
    client = make_client()

    def one(job):
        r, p = job
        pr, sc, mt = PASSES[p]
        text = (TXT / f"{r['record_id']}.txt").read_text(encoding="utf-8", errors="ignore")[:MAX_TEXT]
        try:
            ans = cached_call(Cache(store(p) / f"{r['record_id']}.jsonl"), client, key(p, "r1"), pr(), f"Title: {r['title']}\n\n{text}", sc(), model=MODEL, max_tokens=mt)
            n_items = {"A": 1, "C": len(ans.get("estimands") or []), "B": len(ans.get("results") or [])}[p]
            return f"  {r['record_id']} pass {p}: ok, {n_items} item(s)" + (f", {len(ans.get('specifications') or [])} specification(s)" if p == "B" else "")
        except Exception as e:  # noqa: BLE001
            return f"  {r['record_id']} pass {p}: FAILED {str(e)[:160]}"
    with ThreadPoolExecutor(max_workers=3) as ex:
        for line in ex.map(one, [(r, p) for r in ps for p in PASSES]):
            print(line, flush=True)
    print("spent on the answers in these stores (thinking included): " + ", ".join(f"pass {p} ${spent(store(p), MODEL):.2f}" for p in PASSES))
    return 0


# ------------------------------------------------------------------------------------------------- submit, status, collect
def manifest_path(name):
    return JOBS / f"{name}.json"


def submit(name, ps, runs, a):
    from . import batch as B
    from .llm import MODEL
    write_prompts()
    mp = manifest_path(name)
    man = json.loads(mp.read_text()) if mp.exists() else {"name": name, "model": MODEL, "prompts": {p: phash(p) for p in PASSES}, "jobs": []}
    if man["prompts"] != {p: phash(p) for p in PASSES}:
        raise SystemExit(f"{name} was submitted under other prompts ({man['prompts']}); pick a new name")
    out = {(q["pass"], q["rid"], q["run"]) for j in man["jobs"] if j.get("state", "").split(".")[-1] not in ("JOB_STATE_FAILED", "JOB_STATE_CANCELLED", "JOB_STATE_EXPIRED")
           for q in j["requests"]} - {tuple(e[:3]) for j in man["jobs"] for e in j.get("errors", [])}      # a call whose answer was unusable is asked again
    reqs = [r for r in plan(ps, runs, a.passes) if (r["pass"], r["rid"], r["run"]) not in out]
    if not reqs:
        print("nothing to submit: every call is answered or in a job"); return 0
    parts, cur, size = [], [], 0
    for r in reqs:
        b = len(r["system"].encode()) + len(r["user"].encode()) + 4000
        if cur and size + b > MAX_JOB_BYTES:
            parts.append(cur); cur, size = [], 0
        cur.append(r); size += b
    parts.append(cur)
    print(f"{len(reqs)} calls in {len(parts)} job(s)")
    if not a.yes:
        print("pass --yes to submit"); return 0
    JOBS.mkdir(parents=True, exist_ok=True)
    client = B.make_client()
    refused = 0
    for i, part in enumerate(parts, len(man["jobs"]) + 1):
        src = [{"contents": [{"role": "user", "parts": [{"text": r["user"]}]}],
                "config": {"system_instruction": r["system"], "response_mime_type": "application/json", "response_schema": B.typed_schema(r["schema"]),
                           "max_output_tokens": r["max_tokens"]}} for r in part]
        try:
            job = client.batches.create(model=MODEL, src=src, config={"display_name": f"{name}-{i:02d}"})
        except Exception as e:  # noqa: BLE001  (a quota of waiting tokens, the network): what is out stays out, the rest is asked again by the next --submit
            refused += 1
            print(f"   job {i} not accepted: {str(e)[:160]}", flush=True)
            if refused >= 3:
                print("   three jobs refused in a row: stopping; run --submit again later for the rest"); break
            time.sleep(30); continue
        refused = 0
        man["jobs"].append({"job": job.name, "display_name": f"{name}-{i:02d}", "submitted_at": B.now(), "state": str(job.state),
                            "requests": [{"pass": r["pass"], "rid": r["rid"], "run": r["run"], "input": r["input"]} for r in part]})
        mp.write_text(json.dumps(man, indent=1), encoding="utf-8")       # after every job: a stop in between loses nothing
        print(f"   job {i}: {len(part)} calls -> {job.name} ({job.state})", flush=True)
    done = sum(len(j["requests"]) for j in man["jobs"])
    print(f"{name}: {len(man['jobs'])} job(s) out with {done} calls; manifest {mp.relative_to(ROOT)} (commit and push it so that others can collect)")
    return 0


def status(name):
    from . import batch as B
    man = json.loads(manifest_path(name).read_text())
    client = B.make_client()
    from collections import Counter
    c = Counter()
    for j in man["jobs"]:
        job = client.batches.get(name=j["job"])
        j["state"] = str(job.state); c[j["state"].split(".")[-1]] += 1
    manifest_path(name).write_text(json.dumps(man, indent=1), encoding="utf-8")
    print(f"{name}: {len(man['jobs'])} jobs, {sum(len(j['requests']) for j in man['jobs'])} calls; " + ", ".join(f"{k} {v}" for k, v in c.items())
          + f"; collected {sum(1 for j in man['jobs'] if j.get('collected_at'))}")
    return 0


def collect(name):
    from . import batch as B
    from .llm import PRICE, Cache
    man = json.loads(manifest_path(name).read_text())
    if man["prompts"] != {p: phash(p) for p in PASSES}:
        raise SystemExit(f"{name} was submitted under prompts {man['prompts']}; this checkout has {({p: phash(p) for p in PASSES})}. Check out the commit of the submission.")
    schemas = {p: sc() for p, (_, sc, _) in PASSES.items()}
    client = B.make_client()
    ANSWERS.mkdir(parents=True, exist_ok=True)
    usage, ok, errors, waiting = {"input_tokens": 0, "output_tokens": 0, "thinking_tokens": 0}, 0, [], 0
    with (ANSWERS / f"{name}.jsonl").open("a", encoding="utf-8") as out:
        for j in man["jobs"]:
            if j.get("collected_at"):
                continue
            job = client.batches.get(name=j["job"])
            j["state"] = str(job.state)
            if not j["state"].endswith("SUCCEEDED"):
                waiting += 1
                continue
            responses = (job.dest.inlined_responses if job.dest else None) or []
            if len(responses) != len(j["requests"]):
                errors.append((j["display_name"], f"{len(responses)} responses for {len(j['requests'])} requests")); continue
            for q, resp in zip(j["requests"], responses):
                tag = f"{q['rid']} {q['pass']} {q['run']}"
                bad = None
                if resp.error or resp.response is None:
                    bad = str(resp.error)[:160]
                else:
                    try:
                        ans = json.loads(resp.response.text or "")
                        if not B.conforms(ans, schemas[q["pass"]]):
                            bad = "not the schema's shape"
                    except json.JSONDecodeError as e:
                        bad = f"not JSON: {e}"
                if bad:
                    errors.append((tag, bad)); j.setdefault("errors", []).append([q["pass"], q["rid"], q["run"], bad]); continue
                u = B.usage_of(resp.response)
                for k in usage:
                    usage[k] += u[k]
                rec = {"key": key(q["pass"], q["run"]), "answer": ans, "usage": u, "model": man["model"], "short": False, "at": B.now(), "batch": j["display_name"], "input": q["input"]}
                Cache(store(q["pass"]) / f"{q['rid']}.jsonl").put(rec["key"], rec)
                out.write(json.dumps({"record_id": q["rid"], "pass": q["pass"], "run": q["run"], "prompt": man["prompts"][q["pass"]], "answer": ans, "usage": u, "job": j["display_name"]}, ensure_ascii=False) + "\n")
                ok += 1
            j["collected_at"] = B.now()
            manifest_path(name).write_text(json.dumps(man, indent=1), encoding="utf-8")
    manifest_path(name).write_text(json.dumps(man, indent=1), encoding="utf-8")
    pin, pout = PRICE.get(man["model"], (0.0, 0.0))
    dollars = (usage["input_tokens"] * pin + (usage["output_tokens"] + usage["thinking_tokens"]) * pout) / 2e6
    print(f"{name}: {ok} answers written -> {(ANSWERS / (name + '.jsonl')).relative_to(ROOT)}" + (f"; {waiting} job(s) not finished yet" if waiting else "")
          + (f"; {len(errors)} errors" if errors else "") + f"; ${dollars:.2f} at batch rates for what was collected now")
    for t, e in errors[:12]:
        print(f"   {t}: {e}")
    if ok:
        print("commit and push labeling/t3/v3/ so that the answers are with the repository; a call with an error is asked again by --submit under the same name")
    return 0


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--set", default="page", choices=["page", "new", "fit", "all"], help="which papers (default: the studies on the labour-market page)")
    ap.add_argument("--ids", help="a file of record ids, in place of --set")
    ap.add_argument("--readings", type=int, default=1, choices=[1, 2, 3], help="r1, or r1 and r2, or all three")
    ap.add_argument("--runs", help="the readings by name in place of --readings, e.g. r2 or r2,r3 (a second or third reading alone)")
    ap.add_argument("--passes", help="a subset of the passes, e.g. A or C,B (default: all three)")
    ap.add_argument("--plan", action="store_true"); ap.add_argument("--trial", type=int); ap.add_argument("--submit"); ap.add_argument("--status"); ap.add_argument("--collect")
    ap.add_argument("--yes", action="store_true")
    a = ap.parse_args()
    a.passes = [x for x in (a.passes or "").upper().split(",") if x] or None
    runs = tuple(x for x in (a.runs or "").split(",") if x) or RUNS[:a.readings]
    if a.status:
        return status(a.status)
    if a.collect:
        return collect(a.collect)
    if a.trial:
        return trial(a.trial, a)
    ps, missing = paper_set(a.set, a.ids)
    if missing:
        print(f"{len(missing)} of the papers asked for have no readable text or are not included at full text (first: {', '.join(missing[:5])})")
    if a.submit:
        return submit(a.submit, ps, runs, a)
    plan(ps, runs, a.passes)
    write_prompts()
    return 0


if __name__ == "__main__":
    sys.exit(main())
