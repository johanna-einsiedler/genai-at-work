#!/usr/bin/env python3
"""Write the Metalens preset for the labelling-and-extraction step (T1 experiments, T3 measurement).

    python3 -m scripts.screening.metalens_extraction_preset [--guidance <prompt version>] [--out DIR]

Same human-in-the-loop set-up as the full-text screening preset: the model fills
the declaration from the PDF with a verbatim quote and page behind every value
and a confidence rating per group; two reviewers check a validation sample in
Metalens; disagreements are adjudicated; the prompt's Guidance block is tuned
on the seen part of the tuning set and chosen on the held-out part.

The declaration follows variable_taxonomy.xlsx, in three levels:

  paper     study-level variables: scale, research design, data source, how AI
            enters (assignment / exposure / adoption / usage), the AI model,
            sample (who, expertise, size, representativeness), countries,
            period, unit of analysis, focus.
  units     one per distinct task the participants performed (T1) or per
            analysis (T3): task label, SOC group, structure, embodiment, AI role,
            experimental design, what participants did, and the four descriptive
            fields the complexity rubric is scored from later. The scores
            themselves (K / G / I / R) are NOT asked for here: the rubric is
            applied blind, from these descriptions, in a separate step.
  claims    what the paper SAYS it found, one row per finding the abstract
            states (the claim chain of the danish-register-econ pipeline): a
            directional statement, the verbatim abstract sentence it rests on,
            the number the abstract states, and the introduction sentence that
            completes it when the abstract only announces it.
  effects   one row per reported estimate — the effect of interest, defined as
            an ESTIMAND (outcome x contrast x subgroup x horizon) with a ROLE:
            main = the estimate the authors point to for a claim (the row whose
            number the abstract states, or derives from), supporting = another
            specification of the same estimand, unclaimed = an estimate no
            abstract claim rests on. The value exactly as printed plus its
            numeric decomposition, uncertainty, and the arm means / SDs / Ns
            from which a standardised effect (Hedges' g) is derived downstream.
            Nothing is rescaled at extraction.

T2 (exposure measures) has a different shape (measure construction) and gets
its own, smaller preset.
"""

import argparse
import json
import sys
from pathlib import Path

if __package__ in (None, ""):
    sys.path.insert(0, str(Path(__file__).resolve().parents[2]))
    __package__ = "scripts.screening"

from .prompts import load_prompt  # noqa: E402

ROOT = Path(__file__).resolve().parents[2]
PRESET_ID = "genai-work-extraction"

SOC = ["Management (11)", "Business and Financial Operations (13)", "Computer and Mathematical (15)",
       "Architecture and Engineering (17)", "Life, Physical, and Social Science (19)",
       "Community and Social Services (21)", "Legal (23)", "Education, Training, and Library (25)",
       "Arts, Design, Entertainment, Sports, and Media (27)",
       "Healthcare Practitioners and Technical (29)", "Healthcare Support (31)", "Protective Service (33)",
       "Food Preparation and Serving (35)", "Building and Grounds Cleaning and Maintenance (37)",
       "Personal Care and Service (39)", "Sales and Related (41)", "Office and Administrative Support (43)",
       "Farming, Fishing, and Forestry (45)", "Construction and Extraction (47)",
       "Installation, Maintenance, and Repair (49)", "Production (51)",
       "Transportation and Material Moving (53)", "Military Specific (55)", "Economy-wide (all)",
       "Not applicable"]
TASK_LABELS = ["Writing", "Editing & Feedback", "Summarizing & synthesis", "Translation", "Programming",
               "Data analysis", "Information search", "Problem solving & reasoning",
               "Classification & detection", "Evaluation & selection", "Forecasting", "Ideation",
               "Visual design", "Advising & recommending", "Customer interaction",
               "Planning & scheduling", "Persuasion & negotiation", "Physical & manual tasks", "Other"]
DATA_SOURCES = ["experimental data", "job postings", "worker or household survey", "firm survey",
                "public admin data", "private admin data", "AI usage data", "online CVs",
                "online platform data", "online freelancing data", "other"]
FINDING_TYPES = [
    {"value": "productivity_time", "label": "Productivity: time (vs a no-AI control)"},
    {"value": "productivity_volume", "label": "Productivity: output volume"},
    {"value": "productivity_quality", "label": "Productivity: quality"},
    {"value": "employment_hiring", "label": "Employment / hiring"},
    {"value": "wages_earnings", "label": "Wages / earnings"},
    {"value": "labor_demand", "label": "Labour demand (vacancies, postings)"},
    {"value": "skill_split", "label": "Lower- vs higher-skill effect"},
    {"value": "task_shift", "label": "Change in the share or volume of a kind of work"},
    {"value": "output_diversity", "label": "Collective output diversity"},
    {"value": "performance_dispersion", "label": "Dispersion or inequality of performance across people"},
    {"value": "adoption_usage", "label": "Adoption or usage of AI as the outcome"},
    {"value": "secondary_outcome", "label": "Secondary outcome (well-being, attitudes, beliefs)"},
    {"value": "other", "label": "Other"},
]
EFFECT_TYPES = ["mean_difference", "percent_change", "ratio", "standardized_difference",
                "regression_coefficient", "difference_in_differences", "elasticity", "interaction",
                "simulated", "other"]


def f(name, type_, label, help_, **kw):
    out = {"name": name, "type": type_, "label": label, "help": help_}
    out.update(kw)
    return out


def paper_fields():
    return [
        f("scale", "enum", "Scale", "Micro = individuals (a lab or field experiment); Meso = organisations "
          "(firms, teams); Macro = countries or regions", options=["micro", "meso", "macro"],
          required=True, evidence="value", confidence="design"),
        f("research_design", "enum", "Research design", "lab_rct = randomized trial in an artificial lab "
          "setting; field_rct = randomized trial in a real work setting; quasi_exp = IV, "
          "difference-in-differences, regression discontinuity, event study; observational = "
          "correlational, no causal design",
          options=["lab_rct", "field_rct", "quasi_exp", "observational"], allow_other=True,
          required=True, evidence="value", confidence="design"),
        f("ai_measure", "enum", "How AI enters", "experimental_access = the study assigns or provides the "
          "AI tool; exposure = an exposure index (Eloundou et al. and the like); adoption = adoption "
          "by firms or workers; observed_usage = usage logs or telemetry",
          options=["experimental_access", "exposure", "adoption", "observed_usage"], allow_other=True,
          required=True, evidence="value", confidence="design"),
        f("ai_model", "string", "AI model", "the exact system studied, with version and access route "
          "('GPT-4 via ChatGPT Plus', 'GitHub Copilot', 'Claude Sonnet 4'); null if not stated",
          evidence="value", confidence="design"),
        f("is_agentic", "boolean", "Agentic tool", "true for an agentic tool with access to local files "
          "and software (coding agents, computer-use agents); false for a chat interface",
          evidence="value", confidence="design"),
        f("data_source", "multi", "Data source", "all that apply", options=DATA_SOURCES,
          evidence="value", confidence="design"),
        f("unit_of_analysis", "enum", "Unit of analysis", "the unit the main estimates are computed on",
          options=["individual", "team", "firm", "occupation", "region_or_country"], required=True,
          evidence="value", confidence="design"),
        f("sample_population", "string", "Sample population", "who the subjects are, in the paper's own "
          "words: 'BCG consultants', 'third-year law students', 'all Danish workers aged 18-64'",
          evidence="value", confidence="sample"),
        f("sample_population_type", "enum", "Population type", "professionals_in_domain = people working "
          "in the occupation the task comes from; professionals_out_of_domain = professionals doing a "
          "task outside their field",
          options=["students", "crowdworkers_online_panel", "general_population",
                   "professionals_in_domain", "professionals_out_of_domain", "other"],
          evidence="value", confidence="sample"),
        f("sample_expertise", "enum", "Expertise", "novice = no training or experience in the task domain; "
          "intermediate = some (students in the field, junior staff); expert = trained, experienced "
          "professionals; mixed = several levels",
          options=["novice", "intermediate", "expert", "mixed", "not_applicable"],
          evidence="value", confidence="sample"),
        f("sample_size", "integer", "Sample size", "number of human subjects in the analytic sample "
          "(people, never observations, tasks or firms — give those in the unit's notes); -1 if not stated",
          evidence="value", confidence="sample"),
        f("sample_representativeness", "enum", "Representativeness",
          "population_wide = full registers; representative_sample = a household or firm survey designed "
          "to be representative; non_representative = a convenience or experimental sample",
          options=["population_wide", "representative_sample", "non_representative_sample"],
          evidence="value", confidence="sample"),
        f("countries", "list", "Countries", "where the DATA or the subjects come from, not the authors",
          evidence="value", confidence="sample"),
        f("period_start", "integer", "Data period start", "first year of the data; null if not stated",
          evidence="value"),
        f("period_end", "integer", "Data period end", "last year of the data; null if not stated",
          evidence="value"),
        f("focus_topic", "multi", "Focus topic", "what the findings speak to",
          options=["inequality", "productivity", "substitute_complement", "entry_level"], evidence="none"),
        f("focus_dimension", "multi", "Focus dimension", "demand = the employer perspective; supply = the "
          "worker perspective", options=["demand", "supply"], evidence="none"),
    ]


def unit_fields():
    return [
        f("unit_id", "string", "Unit id", "the paper's own label ('Task 1', 'Experiment 2', 'Main sample') "
          "or '1' when there is one", required=True, evidence="row"),
        f("unit_name", "string", "Unit", "T1: a short unique name for the task made from the paper's "
          "description ('classification in radiology', 'mid-level professional writing'); T3: the "
          "analysis population and outcome ('Danish workers, employment')", required=True, evidence="row"),
        f("task_label", "enum", "Task label", "the category the core activity falls in; null for a T3 "
          "analysis with no task", options=TASK_LABELS, evidence="value", confidence="task"),
        f("soc_major_group", "enum", "SOC major group", "the occupation the task belongs to, 2-digit "
          "SOC; 'Not applicable' when none fits", options=SOC, evidence="value", confidence="task"),
        f("task_structure", "enum", "Task structure", "closed = scored by accuracy against an unambiguous "
          "solution; open_ended = quality-rated", options=["closed", "open_ended"], evidence="value",
          confidence="task"),
        f("task_embodiment", "enum", "Embodiment", "remote = no physical presence needed; co_present = "
          "face-to-face presence required; physical = bodily work or handling physical objects",
          options=["remote", "co_present", "physical"], evidence="value", confidence="task"),
        f("ai_role", "enum", "AI role", "how AI was used to do the task: open_ended_assistance = the human "
          "has open access and uses it as they like; ai_review = the human produces the work and AI "
          "gives feedback; ai_advice = AI gives a recommendation, prediction or label and the human "
          "decides; human_review = AI produces the work and the human reviews it; ai_only = full "
          "delegation, the human only prompts and guides; not_applicable for T3",
          options=["open_ended_assistance", "ai_review", "ai_advice", "human_review", "ai_only",
                   "other", "not_applicable"], evidence="value", confidence="task"),
        f("experimental_design", "enum", "Experimental design", "within_person = the same people do the "
          "task with and without AI; across_person = different samples with and without AI",
          options=["within_person", "across_person", "not_applicable"], evidence="value",
          confidence="task"),
        f("task_description", "text", "What participants did", "plain prose, start to finish: the "
          "material they got, what they had to produce, how long they had, how it was graded",
          evidence="value", confidence="task"),
        f("instructions_given", "text", "Instructions", "the literal task wording given to participants "
          "(usually in an appendix); the quote IS the instruction; null if not printed",
          evidence="value", confidence="task"),
        f("who", "string", "Who performed it", "occupation, seniority, recruitment channel, as stated",
          evidence="value", confidence="task"),
        f("time_allotted", "string", "Time allotted", "as stated; null if not stated", evidence="value"),
        f("graded_how", "string", "Graded how", "who or what evaluated the output and against what "
          "standard", evidence="value", confidence="task"),
        f("knowledge_education", "text", "Knowledge & education (evidence)",
          "what a person had to already know to do this at all — domain and level, scaffolding "
          "provided, what they still had to bring. Describe; do not score",
          evidence="value", confidence="complexity"),
        f("goal_path_specification", "text", "Goal & path (evidence)",
          "how a solver would work out how to proceed: route obvious or discovered, one right answer "
          "or many, could one commit to a wrong route and fail; the objective and the done-state",
          evidence="value", confidence="complexity"),
        f("interdependence", "text", "Interdependence (evidence)",
          "the internal structure of the work: parts of different kinds or one repeated unit; feedback "
          "while working; would an early mistake surface during the work or only at the end",
          evidence="value", confidence="complexity"),
        f("resources_context", "text", "Resources & context (evidence)",
          "what a participant had to have or find beyond the instructions: documents, a codebase, "
          "data, tools, the internet, firm- or study-specific knowledge; handed over vs supplied. "
          "Do not count the AI tool", evidence="value", confidence="complexity"),
        f("unit_notes", "text", "Notes", "anything a coder must know: exclusions, arms, discrepancies",
          evidence="none"),
    ]


def claim_fields():
    return [
        f("claim_id", "string", "Claim id", "C1, C2, ... in the order of the abstract", required=True,
          evidence="row"),
        f("statement", "string", "Statement", "'<cause> increases | decreases | has no effect on | has "
          "mixed effects on <effect>' — no numbers, no 'significantly', no method or setting",
          required=True, evidence="row", confidence="claims"),
        f("claim_sign", "enum", "Sign", "in the paper's own orientation: + increases, - decreases, 0 the "
          "authors report finding no effect, mixed the sign differs across groups and the text says so",
          options=["+", "-", "0", "mixed"], required=True, evidence="none"),
        f("anchor_quote", "text", "Abstract sentence", "the abstract sentence that states or announces "
          "this finding, VERBATIM (at most 60 words); the quote behind this field is that sentence",
          required=True, evidence="value", confidence="claims"),
        f("magnitude_stated", "string", "Number stated", "the number the abstract gives for this "
          "finding, exactly as printed ('40%', '0.41 SDs', '15 percent'); null when the abstract "
          "gives none", evidence="row"),
        f("refined_by_introduction", "boolean", "Refined by introduction", "true when the abstract "
          "only announces the finding and the introduction supplied the variables, the direction or "
          "the number", evidence="none"),
        f("intro_sentence", "text", "Introduction sentence", "the introduction sentence that completes "
          "the claim or says how it was obtained, VERBATIM; null when the abstract alone carries it",
          evidence="value"),
        f("claim_subgroup", "string", "Subgroup", "when the abstract states the finding for a subgroup "
          "('for less experienced workers'); 'full sample' otherwise", evidence="row"),
        f("unit_claimed", "string", "Unit", "the unit_id this claim is about", evidence="none"),
    ]


def effect_fields():
    return [
        f("finding_type", "enum", "Finding type", "what kind of effect this row reports",
          options=FINDING_TYPES, required=True, evidence="row", confidence="results"),
        f("outcome", "string", "Outcome", "as named in the paper, with the unit when not obvious: "
          "'time to complete (minutes)', 'quality grade (1-7)', 'monthly earnings (USD)'",
          required=True, evidence="row", confidence="results"),
        f("direction", "enum", "Direction", "up if higher values are better (quality, output); down if "
          "lower is better (time, errors); neutral for a quantity without a better side "
          "(employment share, task share)", options=["up", "down", "neutral"], evidence="none"),
        f("contrast", "string", "Contrast", "what is compared with what: 'ChatGPT access vs no access, "
          "second task'; 'high- vs low-exposure occupations, 2022-2024 vs 2018-2021'",
          required=True, evidence="row", confidence="results"),
        f("subgroup", "string", "Subgroup", "'full sample', or the subset this row is for — of people "
          "('bottom half of baseline ability', 'junior developers'), of tasks ('routine topics'), of "
          "sites ('Microsoft experiment') or of time since treatment ('first 3 months')",
          required=True, evidence="row", confidence="results"),
        f("horizon", "string", "Horizon", "when the outcome is measured relative to AI access: 'same "
          "session', '8 weeks after rollout', '2 years'; null if a single cross-section",
          evidence="row"),
        f("estimand", "string", "Estimand", "a short key naming the quantity: '<outcome> | <contrast> | "
          "<subgroup> | <horizon>'. Rows that estimate the SAME quantity in different "
          "specifications share the key; a different outcome, contrast, subgroup or horizon is a "
          "different estimand", evidence="none"),
        f("claim", "string", "Claim", "the claim id (C1, C2, ...) this estimate operationalises: the "
          "row's regressor measures the claim's cause, its outcome the claim's effect, and its "
          "subgroup and horizon fall inside the claim's scope; null when no abstract claim rests on "
          "it", evidence="none"),
        f("role", "enum", "Role", "main = the estimate the authors point to for the claim: the row whose "
          "number the abstract states or derives from (carries_stated_number), else the exhibit the "
          "abstract or introduction names, else the paper's main-table full-sample specification — "
          "exactly one per estimand; supporting = another specification of the same estimand; "
          "unclaimed = no abstract claim rests on this estimate",
          options=["main", "supporting", "unclaimed"], evidence="none"),
        f("carries_stated_number", "boolean", "Carries the stated number", "true on the one row whose "
          "estimate reproduces the claim's magnitude_stated as printed, or derives it (the arithmetic "
          "in notes); null elsewhere", evidence="none"),
        f("effect_reported", "string", "Effect as reported", "the number exactly as printed, with its "
          "sign and unit: '-40%', '+0.41 SDs', '0.18 (0.05)'", required=True, evidence="row",
          confidence="results"),
        f("effect_value", "number", "Effect value", "the same number as a plain number in the units of "
          "effect_type; null if the paper gives only a direction", evidence="row", confidence="results"),
        f("effect_type", "enum", "Effect type", "the form of the number in effect_value",
          options=EFFECT_TYPES, evidence="none"),
        f("effect_units", "string", "Effect units", "'minutes', 'percent of control mean', 'SD of the "
          "pre-treatment grade', 'log points'", evidence="none"),
        f("sign", "enum", "Sign", "the direction of the effect of AI on the outcome as the authors read "
          "it: + increases, - decreases, 0 no effect, mixed", options=["+", "-", "0", "mixed"],
          evidence="none"),
        f("se", "number", "SE", "standard error as printed", evidence="row"),
        f("ci_low", "number", "CI low", "lower 95% bound as printed", evidence="row"),
        f("ci_high", "number", "CI high", "upper 95% bound as printed", evidence="row"),
        f("p_value", "number", "p", "as printed; null if only stars", evidence="row"),
        f("n_treated", "integer", "N treated", "human subjects (or units) behind the treated or exposed "
          "value", evidence="row"),
        f("n_control", "integer", "N control", "human subjects (or units) behind the comparison value",
          evidence="row"),
        f("mean_treated", "number", "Mean treated", "arm mean as printed", evidence="row"),
        f("mean_control", "number", "Mean control", "arm mean as printed", evidence="row"),
        f("sd_treated", "number", "SD treated", "arm SD as printed; computed from an SE only with "
          "estimated = true", evidence="row"),
        f("sd_control", "number", "SD control", "", evidence="row"),
        f("estimated", "boolean", "Estimated", "true if any value in the row was read from a figure or "
          "computed rather than printed; say how in notes", evidence="none"),
        f("source", "string", "Source", "'Table 2, column 3', 'Figure 1', 'p. 5 text'", evidence="none"),
        f("notes", "string", "Notes", "derivations, which specification, caveats", evidence="none"),
    ]


def build_spec():
    return {
        "format": 2,
        "id": PRESET_ID,
        "version": 1,
        "meta": {
            "title": "GenAI at work — labelling and extraction",
            "tagline": "Study, task and effect variables for experiments on generative AI and work (T1) and "
                       "labour-market measurement (T3), every value with its quote and page.",
            "description": "Labelling and extraction for the systematic review of generative AI at work "
                           "(extending del Rio-Chanona et al. 2025), following the review's variable "
                           "taxonomy. Paper-level study variables; one unit per distinct task the "
                           "participants performed (T1) or per analysis (T3) with the task labels and the "
                           "four descriptive fields the complexity rubric is later scored from; and one "
                           "effect row per reported estimate, defined by its estimand (outcome, contrast, "
                           "population, horizon) and its role (main, supporting, heterogeneity), with the "
                           "value as printed, its numeric form, uncertainty and the arm means, SDs and Ns "
                           "from which Hedges' g is derived. Nothing is rescaled at extraction and nothing "
                           "is scored: the complexity dimensions are applied blind in a later step.",
            "mode": "extraction",
            "hidden": False,
            "brands": ["metalens"],
        },
        "prompt": {
            "file": f"{PRESET_ID}.prompt.md",
            "params": {
                "guidance": {"type": "text", "label": "Guidance",
                             "help": "clarifications and examples from the prompt-improvement loop",
                             "default": ""},
            },
        },
        "paper": {"fields": paper_fields()},
        "entries": {
            "key": "units",
            "label": "Study unit",
            "help": "T1: one per distinct task participants performed (not per arm, occupation or outcome "
                    "— those are effect rows); T3: one per analysis population. A paper may have several.",
            "cardinality": "many",
            "id_field": "unit_id",
            "title": "{unit_id} · {unit_name}",
            "evidence": "row",
            "fields": unit_fields(),
            "children": [{
                "key": "claims",
                "label": "Claim",
                "help": "what the paper says it found: one row per finding the abstract states about "
                        "this unit, anchored to the verbatim abstract sentence",
                "title": "{claim_id}: {statement}",
                "evidence": "row",
                "layout": "cards",
                "fields": claim_fields(),
            }, {
                "key": "effects",
                "label": "Effect",
                "help": "one row per reported estimate: every main estimate, every robustness "
                        "specification worth a row, and every heterogeneity split (by baseline skill, "
                        "ability, tenure, age) — the splits are the substantive point of many papers",
                "title": "{outcome} — {subgroup}",
                "evidence": "row",
                "layout": "table",
                "fields": effect_fields(),
            }],
        },
        "confidence": {
            "levels": ["high", "medium", "low"],
            "notes": True,
            "groups": [
                {"id": "design", "label": "Study design", "scope": "paper",
                 "help": "scale, design, how AI enters, the model, data source, unit of analysis"},
                {"id": "sample", "label": "Sample", "scope": "paper",
                 "help": "who the subjects are, their expertise, size, representativeness, countries"},
                {"id": "task", "label": "Task", "scope": "entry",
                 "help": "the task labels, AI role, design, what participants did and how it was graded"},
                {"id": "complexity", "label": "Complexity evidence", "scope": "entry",
                 "help": "the four descriptive fields the rubric is scored from"},
                {"id": "claims", "label": "Claims", "scope": "child",
                 "help": "the abstract's findings as atomic directional statements with their sentence"},
                {"id": "results", "label": "Effects", "scope": "child",
                 "help": "right outcome, contrast and subgroup; value, uncertainty and arm statistics "
                         "as printed; one main row per claimed estimand"},
            ],
        },
        "display": {
            "tabs": [
                {"id": "effects", "label": "Effects", "fields": ["effects"]},
                {"id": "claims", "label": "Claims", "fields": ["claims"]},
                {"id": "task", "label": "Task", "fields": [
                    "unit_id", "unit_name", "task_label", "soc_major_group",
                    "task_structure", "task_embodiment", "ai_role", "experimental_design",
                    "task_description", "instructions_given", "who", "time_allotted", "graded_how",
                    "unit_notes"]},
                {"id": "complexity", "label": "Complexity evidence", "fields": [
                    "knowledge_education", "goal_path_specification", "interdependence",
                    "resources_context"]},
            ],
            "entries": "cards",
            "grid_rows": "effects",
            "triage": "low_confidence_first",
            "paper_panel": "open",
            "analysis": {
                "default_unit": "effects",
                "derived": [{
                    "name": "g_ai_vs_no_ai",
                    "label": "AI vs no AI (Hedges' g)",
                    "formula": "hedges_g",
                    "unit": "effects",
                    "inputs": {"m1": "mean_treated", "m2": "mean_control", "sd1": "sd_treated",
                               "sd2": "sd_control", "n1": "n_treated", "n2": "n_control"},
                    "flip": {"column": "direction", "in": ["down"]},
                }],
                "units": {"by": "finding_type", "detail": "outcome",
                          "columns": ["effect_value", "mean_treated", "mean_control", "sd_treated",
                                      "sd_control"]},
                "complete": {"unit": "effects", "columns": ["effect_value"],
                             "label": "a numeric effect value"},
            },
        },
    }


PROMPT = """# TASK

Extract, from one paper included in a systematic review of generative AI at work, a structured
record of the study, of each task the participants performed (or each analysis, for a
labour-market paper), and of every effect the paper reports. Someone else will later score task
complexity from your descriptions and compute standardised effects from your numbers: write
evidence, not judgement, and record numbers exactly as printed.

# UNITS

Paper → study unit → claims and effects.

- The PAPER-level variables describe the study as a whole: its scale, design, how AI enters,
  the model, the data, the sample, where and when.
- A STUDY UNIT is, in an experiment, one distinct task the participants performed. A paper may
  have several (a creative-ideation task and a business-analysis task; Study 1 and Study 2
  with different work). Do NOT split one task into units per treatment arm, per occupation or
  per outcome: those are effect rows. In a labour-market paper a unit is one analysis
  population (the workers, firms or occupations an outcome is estimated on); task fields are
  then null and ai_role is not_applicable.
- A CLAIM is one finding the paper states in its abstract, as an atomic directional
  statement anchored to the verbatim abstract sentence (the introduction may complete it).
- An EFFECT is one reported estimate: one outcome, one contrast, one subgroup, one horizon.

# CLAIMS — WHAT THE PAPER SAYS IT FOUND

Claims come from the abstract; the introduction only refines them. One claim per finding
the abstract states, in abstract order: a statement of the form "<cause> increases |
decreases | has no effect on | has mixed effects on <effect>", its sign, the abstract
sentence VERBATIM, the number the abstract states for it as printed, and the introduction
sentence that supplies what the abstract only announces (set refined_by_introduction).
Never infer a claim the abstract does not make, and never attach a method or setting to the
statement. A claim about a subgroup names it. Each claim names the unit it is about.

# THE EFFECT OF INTEREST

The review's quantity of interest is the effect of access to, or use of, a generative-AI tool
on a work outcome for the people or units doing the work, relative to doing the work without
it, in the comparison the paper itself defines. Record every estimate of it, and every
heterogeneity split (by baseline skill, ability, experience, tenure, age, occupation), because
the splits are the substantive point of many papers.

- One row = one outcome, one contrast, one subgroup, one horizon. A sentence such as "time
  fell 40% and quality rose 18%" is two rows; a table cell giving two arms is two rows.
- estimand: a short key "<outcome> | <contrast> | <subgroup> | <horizon>". Two rows that
  estimate the same quantity in different specifications (another scale, another estimator,
  a robustness check, a re-grading) share the key.
- role: "main" is the estimate the authors point to for a claim — exactly ONE row per
  estimand. It is the row whose number the abstract states or derives from
  (carries_stated_number = true); when the abstract states no number, the exhibit the
  abstract or introduction names; failing both, the main table's full-sample specification.
  Every other row of that estimand is "supporting". A row no abstract claim rests on is
  "unclaimed" (reported, not claimed); it still gets its estimand. Subgroup estimands
  follow the same rule: the bottom-half-skill estimate is its own estimand with its own main
  when the abstract claims it.
- Heterogeneity is a subgroup, not a role: splits by people (skill, tenure, age, gender),
  by tasks or topics, by site or firm, or by time since treatment ("first three months")
  are rows whose subgroup names the split. An INTERACTION coefficient (the difference
  between two subgroup effects, "AI x high baseline") is a row of its own with
  effect_type = interaction and the two subgroups named in contrast.
- Different contrasts are different estimands: intent-to-treat (assigned vs not) and
  treatment-on-the-treated or LATE (users vs non-users) each get their own main; so do
  two AI arms (GPT only; GPT with a guide) against the same control, and an AI arm against
  another AI arm.
- horizon belongs to the estimand only when the paper measured the outcome at separately
  designed times (two weeks and two months after the experiment); a split of one pooled
  estimate by time since adoption is a subgroup.
- What is NOT an effect row: statistics within one arm with no with-versus-without-AI
  contrast — take-up, adherence, usage intensity, balance checks, attrition rates, the
  coefficient of a covariate, a correlation inside the control group, an AI-alone score.
  Put what matters in the unit's notes. Effects of AI on such things (attrition, later
  adoption, satisfaction) ARE rows, with finding_type adoption_usage or secondary_outcome.
- Outcomes about the DISPERSION of performance (a narrower interquartile range with AI, a
  flatter slope of second-task on first-task grade) are rows with finding_type
  performance_dispersion; a simulated or counterfactual version is effect_type simulated.
- effect_reported is the number exactly as printed, sign and unit included; effect_value the
  same number as a plain number, in the units named by effect_type and effect_units. Never
  rescale: a percent stays a percent, SD units stay SD units.
- Arm statistics: mean, SD and N of the treated and the comparison arm, as printed, on the
  same scale. N counts human subjects (people) — never observations, tasks or ratings; give
  those in notes. A deterministic value has no SD. If only an SE or a CI is printed you may
  compute the SD (SE × √n; CI half-width × √n / 1.96): then estimated = true and the derivation
  in notes. Values read from a figure only when the figure prints the numbers; otherwise null
  and a note.
- direction says which side is better for the outcome (down for time and errors); sign says
  what the authors found (+ / - / 0 / mixed). Do not negate values.
- Prefer the primary analysis population. When the abstract and a table disagree, use the
  table and note the discrepancy. An event-study or experience curve is not one row:
  record the endpoints the paper highlights (with their horizon) and describe the curve
  in notes.

# CODING RULES

## Study

- scale: micro (individuals), meso (organisations), macro (countries or regions).
- research_design: lab_rct, field_rct, quasi_exp (IV, difference-in-differences, regression
  discontinuity, event study), observational (correlational, no causal design).
- ai_measure: experimental_access when the study assigns or provides the tool; exposure for an
  exposure index; adoption for adoption by firms or workers; observed_usage for logs.
- sample_size is the analytic number of human subjects; -1 if not stated. countries are where
  the data or the subjects come from, not the authors' affiliations.

## Task (T1 units)

- task_label is the category of the core activity; open task names go in unit_name.
- soc_major_group is the 2-digit SOC group the task belongs to; task_structure closed when
  there is a verifiable right answer, open_ended when quality-rated; task_embodiment remote,
  co_present or physical.
- ai_role: open_ended_assistance, ai_review (human produces, AI gives feedback), ai_advice (AI
  recommends, human decides), human_review (AI produces, human reviews), ai_only (full
  delegation), other.
- experimental_design: within_person when the same people do the task with and without AI,
  across_person when different samples do.
- task_description, instructions_given, who, time_allotted, graded_how: from the methods and
  the instrument, usually in an appendix or online supplement. The quote behind
  instructions_given is the literal wording given to participants.

## Complexity evidence (T1 units) — describe, do not score

Four short paragraphs on what the task DEMANDED, each standing on its own: knowledge_education
(what one had to know; scaffolding given; what remained to bring), goal_path_specification (how
one would work out how to proceed; one right answer or many; could one commit to a wrong route
and fail), interdependence (parts of different kinds or one repeated unit; feedback while
working; when an early mistake surfaces), resources_context (what had to be found or brought
beyond the instructions; handed over vs supplied; never the AI tool itself). Do not use the
words simple, complex, easy, hard, difficult, sophisticated or trivial, and do not repeat the
authors' characterisation of how demanding the task was.

# GUIDANCE

${guidance}

# CONFIDENCE CALIBRATION

- "high": the values are printed in a table or the text, the arm, outcome and population they
  belong to are unambiguous, and nothing was derived.
- "medium": a code needed interpretation (design, task label, AI role), a reference arm is
  shared across rows or reported elsewhere, or one value was computed from an SE or a CI.
- "low": values read from figures, unclear which arm or population a number belongs to,
  inconsistent numbers across the paper, or a missing comparison arm.

Before returning, check that every unit has at least one effect row, every effect row has a
role, exactly one row per estimand is main, no row mixes two outcomes or two arms, and the
treated and comparison values in a row are on the same scale.
"""


def main() -> int:
    ap = argparse.ArgumentParser(description=__doc__,
                                 formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--guidance", help="prompt version whose Guidance block becomes the default")
    ap.add_argument("--out", default=str(ROOT / "search" / "screening" / "metalens_preset"))
    a = ap.parse_args()
    out = Path(a.out)
    out.mkdir(parents=True, exist_ok=True)
    spec = build_spec()
    if a.guidance:
        spec["prompt"]["params"]["guidance"]["default"] = load_prompt(a.guidance)["guidance"].strip()
    (out / f"{PRESET_ID}.json").write_text(json.dumps(spec, indent=2, ensure_ascii=False) + "\n",
                                           encoding="utf-8")
    (out / f"{PRESET_ID}.prompt.md").write_text(PROMPT, encoding="utf-8")
    n_eff = len(spec["entries"]["children"][0]["fields"])
    print(f"wrote {out / (PRESET_ID + '.json')} and {PRESET_ID}.prompt.md "
          f"({len(spec['paper']['fields'])} paper fields, {len(spec['entries']['fields'])} unit fields, "
          f"{n_eff} effect columns)")
    return 0


if __name__ == "__main__":
    sys.exit(main())
