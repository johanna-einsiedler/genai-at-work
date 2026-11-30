#!/usr/bin/env python3
"""The variable taxonomy of the extraction stage: one module read by the prompt, the Metalens
preset, the codebook, the checks, the merge and the manuscript table, so they cannot diverge.

    python3 -m scripts.extraction.taxonomy              # the variables and their options
    python3 -m scripts.extraction.taxonomy --refresh    # copy the sheet's CSV export to base.csv
    python3 -m scripts.extraction.taxonomy --json       # the effective taxonomy as JSON

The sheet (variable_taxonomy.xlsx, tab "taxonomy", exported by Google Sheets as
"variable_taxonomy - taxonomy.csv") is version 1 of the taxonomy and is copied to
labeling/taxonomy/base.csv; category definitions and classification notes come from
it. Variables the sheet does not have yet (the task identity, the arms, the result rows, the
design and contrast types, the summary) are defined here, in VARIABLES, with the same shape.

The taxonomy is living. Open-vocabulary fields (OPEN) take the paper's own term when no
category fits; taxonomy_update.py collects those terms per batch and, once the user accepts a
proposal file, appends to labeling/taxonomy/amendments.jsonl. The effective taxonomy is
base + amendments; every category records the batch that added it (`since`, "v1" for the
sheet); schema_hash() covers both files, so a prompt or preset built from an older taxonomy is
recognisable.

Four levels: study (once per paper), task (one per distinct task the participants performed),
arm (one per condition of a task, the reference arm included), result (one row per arm x
outcome measure x subgroup x horizon). STAGES orders the fields as the record is built.
"""

import argparse
import csv
import hashlib
import json
import re
import shutil
import sys
from pathlib import Path

if __package__ in (None, ""):
    sys.path.insert(0, str(Path(__file__).resolve().parents[2]))
    __package__ = "scripts.extraction"

from ..paths import LABELING as EXTRACTION, ROOT  # noqa: E402
TAX = EXTRACTION / "taxonomy"
BASE = TAX / "base.csv"
AMENDMENTS = TAX / "amendments.jsonl"
MAPPING = TAX / "mapping.csv"                 # proposed free terms -> codes (taxonomy_update.py --accept, or the user's amendments)
SHEET_CSV = ROOT / "variable_taxonomy - taxonomy.csv"
IWA_FILE = EXTRACTION / "onet_iwa.csv"

LEVELS = ("study", "task", "arm", "outcome", "result")
LEVEL_TITLE = {"study": "Study (once per paper)", "task": "Task (one per distinct task)",
               "outcome": "Outcome (one per measure the task is scored on)",
               "arm": "Arm (one per condition of a task, the reference arm included)",
               "result": "Result (one row per arm, outcome measure, subgroup and horizon)"}
BASE_VERSION = "v1"

# ------------------------------------------------------------------ the sheet

def _slug(s):
    s = s.strip().lower().replace("&", " ").replace("/", " ").replace(",", " ").replace("-", " ")
    s = re.sub(r"[^a-z0-9]+", "_", s).strip("_")
    return s


# sheet variable -> (field, code overrides, options to leave out)
SHEET = {
    "Scale": ("scale", {}, ()),
    "Research design": ("research_design", {}, ()),
    "experimental design": ("experimental_design", {}, ()),
    "is_agentic": ("is_agentic", {}, ()),
    "sample population type": ("sample_population_type", {}, ()),
    "sample population expertise": ("sample_expertise", {}, ()),
    "focus topic": ("focus_topic", {}, ()),
    "focus dimension": ("focus_dimension", {}, ()),
    "finding type labels": ("finding_type", {"productivity_effect time": "productivity_time",
                                             "productivity_effect volume": "productivity_volume",
                                             "productivity_effect quality": "productivity_quality"},
                            ("labor_market_effect", "productivity_effect volume")),   # the umbrella; its three parts are kept; volume folded into time (30 Oct 2026)
    "Data Source": ("data_source", {}, ()),
    "AI measure": ("ai_measure", {}, ()),
    "Sample representativeness": ("sample_representativeness", {}, ()),
    "Unit of analysis": ("unit_of_analysis", {}, ()),
    "peer-reviewed": ("peer_reviewed", {}, ()),
    "Task structure": ("task_structure", {}, ()),
    "SOC major group (2 digit)": ("soc_major_group", {}, ("Economy - wide (all)",)),   # "maybe not useful"
    "Task label": ("task_label", {}, ()),            # version 1 (18 labels); the field takes TASK_LABELS since 26 Nov 2026
    "Task embodiment": ("task_embodiment", {"remote - disembodied": "remote", "Co-present.": "co_present"}, ()),
    "AI role": ("ai_role", {"AI-only": "ai_only"}, ()),
}
COMPLEXITY = [("knowledge_education", "Knowledge and Education", "Knowledge & education"),
              ("goal_path_specification", "Goal Definition and Path Specification", "Goal & path"),
              ("interdependence", "Task Interdependence", "Interdependence"),
              ("resources_context", "Resources and Context", "Resources & context")]
SCORE = [("k_score", "knowledge_education"), ("g_score", "goal_path_specification"),
         ("i_score", "interdependence"), ("r_score", "resources_context")]


def read_base(path=BASE):
    """{sheet variable: [(dimension, definition, notes)]} in the sheet's order; a row with an
    empty Variable continues the previous one."""
    out, var = {}, None
    with path.open(encoding="utf-8") as f:
        for r in csv.DictReader(f):
            if (r.get("Variable") or "").strip():
                var = r["Variable"].strip()
            dim = (r.get("Dimensions") or "").strip()
            if not var or not dim:
                continue
            out.setdefault(var, []).append((dim, (r.get("Definitions") or "").strip(),
                                            (r.get("Notes for classification") or "").strip()))
    return out


def _code(var, dim, overrides):
    if var == "SOC major group (2 digit)":
        m = re.search(r"\((\d\d)\)", dim)
        return m.group(1) if m else _slug(dim)
    return overrides.get(dim.strip(), _slug(dim))


# what the coder reads in place of the sheet's wording, per field: code -> (label, definition when the sheet has none)
NICE = {
    "finding_type": {
        "productivity_time": ("Time taken", "time to complete a piece of work, or output per period: durations, counts per period, throughput, completion share"),
        "productivity_quality": ("Output quality", "the quality of the work: ratings on a scale, pass or acceptance rates, error and revision counts"),
        "employment_hiring": ("Employment or hiring", "employment status, hiring, retention or attrition as the outcome"),
        "wages_earnings": ("Wages or earnings", "pay, earnings or income as the outcome"),
        "labor_demand": ("Labour demand", "demand for workers or for a kind of work: vacancies, postings, hours demanded"),
        "skill_split": ("Skill split", None),
        "task_shift": ("Task shift", None),
        "output_diversity": ("Output diversity", None),
        "performance_dispersion": ("Performance dispersion", "the spread of performance across people: a slope by baseline skill, a variance, a correlation across tasks"),
        "adoption_usage": ("Adoption or usage of the AI", None),
        "secondary_outcome": ("Secondary outcome", None),
    },
}


def sheet_options(var, base=None):
    """The sheet's categories of one variable as option dicts."""
    base = base or read_base()
    field, overrides, skip = SHEET[var]
    out = []
    for dim, definition, notes in base.get(var, []):
        if dim in skip:
            continue
        label = re.sub(r"\s+", " ", dim).strip().rstrip(".")
        if var == "SOC major group (2 digit)":
            label = label.replace(" Occupations", "")
        out.append({"code": _code(var, dim, overrides), "label": label, "definition": definition,
                    "notes": notes, "since": BASE_VERSION})
    return out


def rubric_options(field, base=None):
    """The Yes / No options of a complexity score, each carrying the rubric's criterion."""
    base = base or read_base()
    desc = dict(SCORE).get(field, field)                       # the score's description field names the rubric row
    definition = next((d for f, _, d, _ in complexity_rubric(base) if f == desc), "")
    crit = {m.group(1).lower(): " ".join(m.group(2).split())
            for m in re.finditer(r"^(Yes|No)\s*[—–-]\s*(.+?)(?=^(?:Yes|No)\s*[—–-]|\Z)", definition, re.M | re.S)}
    return [{"code": "yes", "label": "Yes", "definition": crit.get("yes", ""), "notes": "", "since": BASE_VERSION},
            {"code": "no", "label": "No", "definition": crit.get("no", ""), "notes": "", "since": BASE_VERSION}]


def rubric_help(field, base=None):
    """A complexity score's instruction: the dimension's question and the rubric's scoring notes
    (its pointer to the model's description dropped: the coder scores from the paper)."""
    base = base or read_base()
    desc = dict(SCORE).get(field, field)
    dim, notes = next(((d, n) for f, d, _, n in complexity_rubric(base) if f == desc), (field, ""))
    notes = re.sub(r"^Score from the .*? field(?: of the extraction)?\.\s*", "", " ".join(notes.split()))
    return (f"{dim}: is the task complex on this dimension? Yes or No by the rubric (the options carry the criteria); "
            f"mark in the PDF the sentences the score rests on. {notes}").strip()


def complexity_rubric(base=None):
    """[(field, dimension, definition text (Yes/No), notes)] from the sheet's four rows."""
    base = base or read_base()
    rows = {dim: (d, n) for dim, d, n in base.get("Task complexity", [])}
    return [(f, dim, *rows.get(dim, ("", ""))) for f, dim, _ in COMPLEXITY]


# ------------------------------------------------------------------ the variables

# The measure kinds of a performance outcome (30 Oct 2026): what the measure counts, one level
# below the finding type; each kind rolls up to one finding type (KIND_FINDING), so the finding
# type of a performance outcome is derived, not judged twice.
MEASURE_KINDS = [
    ("duration", "duration per task or work item",
     "time to complete a defined piece of work: minutes per task, handle time, hours to completion, time to reply", "productivity_time"),
    ("output_count", "output count per period",
     "pieces of work completed in a period: pull requests, commits, documents, emails replied to", "productivity_time"),
    ("throughput", "throughput rate", "output per unit of time: resolutions per hour, chats per hour", "productivity_time"),
    ("completion_share", "completion share or composite index",
     "the share of a task completed, or a quality-over-time index", "productivity_time"),
    ("rating", "rating on a scale",
     "quality judged by graders, experts or a model on a scale: a 1 to 7 quality score, a 4.0 grade, creativity, coherence", "productivity_quality"),
    ("pass_rate", "pass, acceptance or resolution rate",
     "the share of work that meets a standard: correctness, build success, approval, resolution", "productivity_quality"),
    ("error_count", "error and revision counts",
     "defects or rework counted on the output: hallucinations, review comments, merge conflicts", "productivity_quality"),
    ("dispersion", "dispersion between workers",
     "a statistic of the spread of performance across people: a slope by baseline skill, a variance, a correlation of grades across tasks",
     "performance_dispersion"),
]
KIND_FINDING = {code: finding for code, _, _, finding in MEASURE_KINDS}


def V(field, level, type_, label, help_, *, sheet=None, options=None, extra=(), ev="value", conf=None,
      open_=False, required=False, filled="model", qg=None, columns=None, derive_from=None, hidden=False):
    """One variable. `sheet` names the sheet variable the options and definitions come from;
    `extra` adds options the sheet lacks (code, label, definition); `ev` is the evidence rule
    (value: its own quote; row: covered by the row's quote; none); `conf` the confidence group;
    `open_` allows the paper's own term; `filled` says who fills it (model, code, human,
    summary); `qg` is the quote group of a result cell (stats, effect);
    `derive_from` lists the descriptive fields an open category is re-derived from; `hidden`
    keeps the field out of the coder's preset and stages (the model still fills it)."""
    return {"field": field, "level": level, "type": type_, "label": label, "help": help_, "sheet": sheet,
            "options": options, "extra": list(extra), "ev": ev, "conf": conf, "open": open_,
            "required": required, "filled": filled, "qg": qg, "columns": columns, "derive_from": derive_from,
            "hidden": hidden}


YES_NO = [{"code": "yes", "label": "Yes"}, {"code": "no", "label": "No"}]
YES_NO_NS = [{"code": "yes", "label": "yes"}, {"code": "no", "label": "no"},
             {"code": "not_stated", "label": "not stated", "definition": "the paper does not say"}]
# What an entry of the tasks table is (team_notes/task_labels.md, 26 Nov 2026). The first three are the task types: work the
# participants did, which enters the figures by task; the others keep their outcomes in the record but are no task.
ENTRY_TYPES = [
    {"code": "single_task", "label": "Single task", "definition": "one core activity with one main kind of output, whether set by the researchers or observed in people's regular work. The number of activities decides, not the setting: regular work observed over months is a single task if it is mainly one activity (writing a cover letter in an online experiment; developers' code contributions on GitHub; agents' customer chats over a year; doctors writing clinical notes with an AI scribe). Gets one task_label"},
    {"code": "bundle", "label": "Bundle of tasks", "definition": "a defined set of different pieces of work that the study tested together, with a result only for the set as a whole (a consulting case with analysis, writing and a presentation scored together; a battery of short tasks with one combined score). If the paper reports a result for each piece, each piece is a single task. No task_label; up to three labels for its parts in task_label_components, the largest first, or in the paper's order when they weigh about the same"},
    {"code": "general_work", "label": "General work", "definition": "a whole job or period of work with several activities that are not set in advance and cannot be separated (office workers' email, documents and meetings over several months; physicians' clinical practice as a whole). No task_label; up to three labels for its activities in task_label_components if the paper describes them, the largest first, otherwise none"},
    {"code": "pooled", "label": "Pooled over other entries", "definition": "an analysis that pools other entries of this paper (three companies' experiments averaged, several countries' samples pooled); its description names the entries pooled; never counted as a task"},
    {"code": "survey_or_test", "label": "Survey, test or imagined task", "definition": "a questionnaire, a skills or creativity test with no work product (a divergent-association test, an AI-literacy scale), a willingness-to-pay elicitation, or a task the participants only imagined doing"},
    {"code": "ai_use_or_adoption", "label": "Use or adoption of the AI", "definition": "how much the participants used or took up the AI, or how they got around a ban (VPN searches, Tor use): an outcome of access, not work done with the tool"},
    {"code": "ai_only_output", "label": "The AI's own output", "definition": "no person did the work: the AI's output was produced and scored (a model benchmark, AI-only forecasts, readability of AI summaries)"},
    {"code": "programme_or_market_result", "label": "Programme or market result", "definition": "an outcome of a programme, a population or a market rather than of people doing a task: hospital visits of a patient population, quality metrics of a programme, price accuracy of a market, employment after a training workshop"},
    {"code": "step_or_check_of_another_entry", "label": "Step or check of another entry", "definition": "a rating round, a text analysis, a replication check or a participation count that belongs to another entry of this paper; it carries no task of its own"},
]
TASK_TYPES = ("single_task", "bundle", "general_work")           # the entry types that are work the participants did

# The task labels, version 2 (team_notes/task_labels.md, 26 Nov 2026): twelve categories in place of the sheet's eighteen
# (base.csv keeps version 1). Each definition carries the note's examples and its redirections to the neighbouring labels.
TASK_LABELS = [
    {"code": "writing_editing", "label": "Writing & editing", "definition": "producing a text, or changing, condensing or combining existing text, where the text itself is the product and is judged as a text: clear, correct, fitting or convincing (drafting a cover letter, press release or essay; revising a draft for clarity; summarizing a report; combining several articles into one overview; writing a persuasive message). If the text only delivers something else, label what it delivers: a new idea is thinking_creatively, a solution to a problem is analytical_problem_solving, and facts looked up in sources are finding_information"},
    {"code": "translation", "label": "Translation", "definition": "turning text or speech from one language into another while keeping its meaning (translating a contract; subtitling a film; interpreting in a meeting; correcting a machine translation)"},
    {"code": "programming", "label": "Programming", "definition": "writing, changing, debugging, testing or reviewing code, where working code is the product (implementing a function; fixing a bug; writing unit tests; building a web page). Code written only to compute results from data is data_analysis"},
    {"code": "data_analysis", "label": "Data analysis", "definition": "deriving results from a dataset by calculating, modelling, visualising or systematically coding it, where the result is not stated beforehand, also when this is done by writing code (running a regression; building a spreadsheet model; computing sales trends; coding 50 interviews for recurring themes; predicting demand with a statistical model)"},
    {"code": "finding_information", "label": "Finding information", "definition": "locating or understanding what sources say in order to answer a question, where the answer is stated in a source; includes reading comprehension (searching the web for a regulation; finding a clause in a contract; answering questions about a text)"},
    {"code": "analytical_problem_solving", "label": "Analytical problem solving", "definition": "working out a solution, diagnosis, decision or recommendation for a stated problem through reasoning, where the answer can be defended as right or better than others, also when it is delivered as a text such as an email or a report (solving a maths or logic problem; diagnosing a patient from a case history; analysing a business case and recommending a strategy; writing a legal opinion; deciding how many units of a product to order, given its costs and the expected demand)"},
    {"code": "evaluating_classifying", "label": "Evaluating & classifying", "definition": "judging given items, options or events on their own merits: assigning a category, rating quality, giving feedback, choosing among them, or estimating how likely or how large something is (labelling images; grading essays; screening CVs; giving peer feedback; choosing between suppliers; predicting an election result by judgement). A multiple-choice question is not evaluating_classifying just because the answers are listed: label the work needed to find the right one (a maths question with four options is analytical_problem_solving)"},
    {"code": "thinking_creatively", "label": "Thinking creatively", "definition": "developing new ideas, concepts, designs or artistic work, where originality is the aim and many different answers are fine; includes texts in which the idea counts more than the craft, such as stories, slogans and titles, and generating ideas for a business problem (brainstorming product ideas; finding a slogan; writing a short story; sketching a logo; designing a user interface). Choosing and justifying one solution is analytical_problem_solving"},
    {"code": "planning", "label": "Planning", "definition": "arranging steps, time or resources in advance to reach a given goal, where the product is a plan; includes scheduling (drawing up a project plan; scheduling shifts; planning an event; preparing a lesson plan; allocating a budget across tasks). A decision on how much to buy, order or invest is analytical_problem_solving, also when it is repeated over several rounds"},
    {"code": "customer_interaction", "label": "Customer interaction", "definition": "serving or dealing with customers, clients or other outside parties in a live, two-way exchange (answering support chats; taking calls in a call centre; selling in a shop; handling a complaint in conversation; negotiating with a supplier)"},
    {"code": "physical_manual_tasks", "label": "Physical & manual tasks", "definition": "bodily work or handling objects, materials or equipment, where the physical activity is the core of the work (assembling components; operating machinery; delivering goods; hands-on patient care)"},
    {"code": "other", "label": "Other", "definition": "a single task that none of the labels above fits; the paper's own term is required in `proposed` (teaching in conversation; internal meetings; data entry; filling in administrative forms). Bundles, general work and entries that are not tasks are never other"},
]
# Codes of earlier versions still found in records extracted before the change: accepted by the checks (checks.categories reports
# them as `retired_code`, info) and never offered in a prompt or a preset. The value is the nearest current code, None when the
# entry is re-decided (a mixed_work task is now a bundle or general work with no label; everyday_work is a task type no more).
RETIRED = {
    "task_label": {"writing": "writing_editing", "editing_feedback": "writing_editing", "summarizing_synthesis": "writing_editing",
                   "information_search": "finding_information", "problem_solving_reasoning": "analytical_problem_solving",
                   "classification_detection": "evaluating_classifying", "evaluation_selection": "evaluating_classifying",
                   "forecasting": "evaluating_classifying", "ideation": "thinking_creatively", "visual_design": "thinking_creatively",
                   "advising_recommending": "analytical_problem_solving", "planning_scheduling": "planning",
                   "persuasion_negotiation": None, "mixed_work": None},
    "entry_type": {"assigned_task": "single_task", "everyday_work": None},
}
# Revisions of whole option sets, for versions.md (amendments add single categories; a revision replaces a set).
REVISIONS = [
    {"date": "2026-11-26", "by": "the team (team_notes/task_labels.md)", "field": "task_label",
     "note": "the sheet's 18 labels replaced by 12 (writing_editing, translation, programming, data_analysis, finding_information, "
             "analytical_problem_solving, evaluating_classifying, thinking_creatively, planning, customer_interaction, "
             "physical_manual_tasks, other); a label only for a single task; the 24 Nov mixed_work amendment withdrawn"},
    {"date": "2026-11-26", "by": "the team (team_notes/task_labels.md)", "field": "entry_type",
     "note": "the task types single_task, bundle and general_work replace assigned_task, everyday_work and bundle; the six "
             "kinds of entry that are no task unchanged"},
]

ITEM_COLUMNS = [{"name": "n", "type": "integer", "label": "No.", "required": True},
                {"name": "page", "type": "integer", "label": "Page"},
                {"name": "kind", "type": "enum", "label": "Kind", "options": ["passage", "table"], "required": True},
                {"name": "text", "type": "text", "label": "Text", "verbatim": True,
                 "help": "the passage verbatim; for a table its caption and rows as markdown"},
                {"name": "note", "type": "string", "label": "Note"},
                {"name": "bears_on", "type": "list", "label": "Bears on"}]
# the coder's outcome list (blind), the model's estimand list and the model's estimates of a
# split extraction (scripts/extraction/split.py): `options_from` names the result field whose
# codes a column takes
ESTIMAND_COLUMNS = [{"name": "estimand_id", "type": "string", "label": "Id"},
                    {"name": "task", "type": "string", "label": "Task"}, {"name": "arm", "type": "string", "label": "Arm"},
                    {"name": "vs_arm", "type": "string", "label": "vs"}, {"name": "outcome", "type": "string", "label": "Outcome (the model's name)"},
                    {"name": "subgroup", "type": "string", "label": "Subgroup"}, {"name": "horizon", "type": "string", "label": "Horizon"},
                    {"name": "exhibits", "type": "string", "label": "Exhibits"},
                    {"name": "match", "type": "enum", "label": "Match", "options": [
                        {"code": "matched", "label": "matched", "definition": "one of your outcomes: give its id in coder_outcome"},
                        {"code": "model_only_keep", "label": "model only, keep", "definition": "an outcome you missed and the paper reports: add it to your outcomes"},
                        {"code": "model_only_drop", "label": "model only, drop", "definition": "the paper does not estimate this"},
                        {"code": "unsure", "label": "unsure", "definition": "say why in the note"}],
                     "help": "your verdict on the model's estimand"},
                    {"name": "coder_task", "type": "string", "label": "Your task", "help": "the id of your task (T1 …) this estimand belongs to"},
                    {"name": "coder_arm", "type": "string", "label": "Your arm", "help": "the id of your arm (T1 …) that is compared with the reference"},
                    {"name": "coder_outcome", "type": "string", "label": "Your outcome", "help": "the id of your outcome (O1 …) this estimand belongs to"},
                    {"name": "note", "type": "string", "label": "Note"}]
ESTIMATE_COLUMNS = [{"name": "task", "type": "string", "label": "Task"}, {"name": "estimate_id", "type": "string", "label": "Id"},
                    {"name": "estimand_id", "type": "string", "label": "Estimand"},
                    {"name": "role", "type": "enum", "label": "Role", "options": [
                        {"code": "main", "label": "main", "definition": "the estimate the authors lead with for this estimand"},
                        {"code": "supporting", "label": "supporting", "definition": "another specification presented alongside"},
                        {"code": "robustness", "label": "robustness", "definition": "a check: appendix, alternative estimator, restriction"},
                        {"code": "reference", "label": "reference arm", "definition": "the reference arm's printed statistics for this estimand"},
                        {"code": "orphan", "label": "orphan", "definition": "a number in an exhibit the model could not place"}]},
                    {"name": "arm", "type": "string", "label": "Arm"}, {"name": "vs_arm", "type": "string", "label": "vs"},
                    {"name": "measure", "type": "string", "label": "Measure"}, {"name": "measure_unit", "type": "string", "label": "Unit"},
                    {"name": "subgroup", "type": "string", "label": "Subgroup"}, {"name": "horizon", "type": "string", "label": "Horizon"},
                    {"name": "n", "type": "integer", "label": "n"}, {"name": "n_obs", "type": "integer", "label": "n obs"},
                    {"name": "mean", "type": "number", "label": "Mean"}, {"name": "sd", "type": "number", "label": "SD"},
                    {"name": "effect_reported", "type": "string", "label": "Effect (as printed)"}, {"name": "effect_value", "type": "number", "label": "Effect"},
                    {"name": "effect_type", "type": "string", "label": "Effect type"}, {"name": "effect_units", "type": "string", "label": "Units"},
                    {"name": "se", "type": "number", "label": "SE"}, {"name": "ci_low", "type": "number", "label": "CI low"},
                    {"name": "ci_high", "type": "number", "label": "CI high"}, {"name": "p_value", "type": "number", "label": "p"},
                    {"name": "p_reported", "type": "string", "label": "p printed"}, {"name": "cluster_level", "type": "string", "label": "Clustered on"},
                    {"name": "source", "type": "string", "label": "Source", "help": "the exhibit, panel, column and row the numbers were read from"},
                    {"name": "flags", "type": "string", "label": "Checks", "help": "what the deterministic checks found on this estimate before import (a number not in its cell or quote, a standard error that differs from the table, a duplicate cell, instability across runs); blank when none"},
                    {"name": "is_main", "type": "boolean", "label": "Main"},
                    {"name": "verdict", "type": "enum", "label": "Verdict", "options": [
                        {"code": "accepted", "label": "accepted", "definition": "checked against the PDF and taken as a result row (＋ row)"},
                        {"code": "wrong", "label": "wrong", "definition": "a number or its mapping is wrong: say what in the note"},
                        {"code": "duplicate", "label": "duplicate", "definition": "the same estimate as another row"},
                        {"code": "not_an_estimate", "label": "not an estimate", "definition": "not an estimate of a with-versus-without-AI contrast"},
                        {"code": "unsure", "label": "unsure", "definition": "say why in the note"}],
                     "help": "your verdict after checking the cell in the PDF"},
                    {"name": "note", "type": "string", "label": "Note"}]

# The variables are listed in the order the record is built, stage by stage (STAGES below):
# the model's output schema, the codebook and the coder's stage panels follow this order.
TFU = [{"code": "true", "label": "true", "definition": "the criterion is met"}, {"code": "false", "label": "false", "definition": "clearly not met"},
       {"code": "unclear", "label": "unclear", "definition": "the paper does not let you decide; say why in study_notes"}]

VARIABLES = [
    # ---- study: the three screening cells the coder decides from the PDF (human only; the model never fills them)
    V("screen_ai_treatment", "study", "enum", "Screening 1: AI as the treatment", "whether a generative AI tool is used while the "
      "measured work is produced, compared with the same work done without it (not met when the AI is used only before the "
      "measurement as a tutor, feedback tool or practice aid, when both arms use AI, when AI is only the researchers' method, "
      "or when it is evaluated on its own with no humans using it)", options=TFU, ev="none", filled="human"),
    V("screen_work_outcome", "study", "enum", "Screening 2: a work outcome", "whether an outcome is the output of a work task, or "
      "of a task built to emulate one, judged on time, quantity, quality or accuracy (not met: grades and test scores, puzzles "
      "that stand for no job, how people worked rather than what they produced, a recipient's health or experience, "
      "well-being, attitudes, trust or perceptions alone)", options=TFU, ev="none", filled="human"),
    V("screen_design", "study", "enum", "Screening 4: an experimental or quasi-experimental design", "whether the paper "
      "compares work done with the AI against work done without it by design: an RCT, a lab or field experiment, a natural or "
      "quasi-experiment, a single group before and after (not met: surveys, qualitative or case studies, reviews, theory, "
      "descriptive studies, a protocol without results)", options=TFU, ev="none", filled="human"),
    # ---- study: stage a, design
    V("scale", "study", "enum", "Scale", "the scale of the study, by the size of the human population studied",
      sheet="Scale", conf="design", required=True),
    V("research_design", "study", "enum", "Research design", "the study's overall empirical design, by how AI exposure "
      "is assigned and how the study is organised, for the paper's main with-versus-without-AI comparison; a paper "
      "whose tasks differ in design takes the main comparison's, the others noted in task_notes; the estimator goes "
      "in identification_strategy",
      options=[
          {"code": "lab_rct", "label": "Lab RCT", "definition": "participants randomly assigned to AI conditions in a controlled, in-person setting"},
          {"code": "online_rct", "label": "Online RCT", "definition": "participants randomly assigned in an online experiment or web-based setting"},
          {"code": "field_rct", "label": "Field RCT", "definition": "participants randomly assigned in a real workplace or market"},
          {"code": "natural_experiment", "label": "Natural experiment", "definition": "AI exposure arises from an external event or plausibly exogenous variation outside the researchers' control: a launch, a rollout, a policy"},
          {"code": "observational", "label": "Observational", "definition": "naturally occurring AI use or exposure analysed without experimental assignment and without an exogenous event; identification_strategy says how the comparison is made"},
          {"code": "descriptive", "label": "Descriptive", "definition": "describes AI use or outcomes without a treatment or exposure comparison"}],
      open_=True, conf="design", required=True),
    V("identification_strategy", "study", "enum", "Identification strategy", "the primary method used to identify or "
      "estimate the causal effect of AI exposure in the main comparison: the actual estimation method, not a broad "
      "label such as natural experiment; a specific strategy over generic regression adjustment",
      options=[
          {"code": "random_assignment", "label": "Random assignment", "definition": "causal effects identified through randomized treatment assignment"},
          {"code": "difference_in_differences", "label": "Difference in differences", "definition": "changes in outcomes between treated and comparison groups before and after AI exposure, staggered adoption designs included"},
          {"code": "regression_discontinuity", "label": "Regression discontinuity", "definition": "effects identified at a treatment-assignment threshold"},
          {"code": "instrumental_variable", "label": "Instrumental variable", "definition": "an instrument that shifts AI exposure but is assumed not to affect outcomes directly"},
          {"code": "interrupted_time_series", "label": "Interrupted time series", "definition": "changes in outcome levels or trends after the AI's introduction, from repeated observations over time"},
          {"code": "matching", "label": "Matching", "definition": "comparable treated and untreated groups constructed on observed characteristics"},
          {"code": "regression_adjustment", "label": "Regression adjustment", "definition": "statistical controls for observed confounders without a more specific identification strategy"},
          {"code": "pre_post", "label": "Pre/post", "definition": "outcomes before and after AI adoption without an untreated comparison group"},
          {"code": "none", "label": "None", "definition": "no causal identification strategy is implemented"}],
      open_=True, conf="design", required=True),
    V("experimental_design", "study", "enum", "Experimental design", "whether the same people did the work with "
      "and without AI or different people did", options=[{"code": "within_person", "label": "Within person", "definition": "the same people do the task with and without the AI"},
               {"code": "across_person", "label": "Across person", "definition": "different people in the arms"},
               {"code": "not_applicable", "label": "Not applicable", "definition": "no with-versus-without contrast at the person level"}],
      extra=[("not_applicable", "not applicable", "no with-versus-without-AI comparison")],
      conf="design"),
    V("unit_of_analysis", "study", "enum", "Unit of analysis", "the unit the main estimates are computed on",
      sheet="Unit of analysis", conf="design", required=True, open_=True),
    V("data_source", "study", "multi", "Data source", "all that apply", sheet="Data Source", conf="design",
      open_=True),
    V("period_start_year", "study", "integer", "Data period start, year", "the year the data begin, as the paper states it",
      conf="design"),
    V("period_start_month", "study", "integer", "Data period start, month", "the month (1-12) the data begin, when the paper "
      "gives it; null otherwise", ev="none"),
    V("period_end_year", "study", "integer", "Data period end, year", "the year the data end, as the paper states it",
      conf="design"),
    V("period_end_month", "study", "integer", "Data period end, month", "the month (1-12) the data end, when the paper gives "
      "it; null otherwise", ev="none"),
    V("sample_size", "study", "integer", "Sample size", "the analysed number of human participants in the comparison that establishes "
      "the AI effect (the with-versus-without-AI design research_design describes), across its tasks; not a survey, "
      "descriptive dataset or pilot in the same paper; with several qualifying studies, the largest; people, never "
      "observations, tasks or firms (give those in study_notes); -1 if not stated",
      conf="design", required=True),
    V("preregistered", "study", "enum", "Preregistered", "whether the study was preregistered (a registry, an "
      "analysis plan) as the paper states it", options=YES_NO_NS, conf="design"),
    # one experiment, several reports (the task-label review of 24 Nov 2026 found seven such pairs): the registration id and the
    # paper's own pointer to another report are the keys same_study.py needs
    V("preregistration_id", "study", "string", "Preregistration id", "the registration as printed (AsPredicted #275284, "
      "AEARCTR-0012345, OSF link, a trial registry number); null when none is printed", conf="design", hidden=True),
    V("also_reported_in", "study", "string", "Also reported in", "the paper's own statement that its experiment or data are "
      "also reported elsewhere: an earlier working-paper version, a companion paper on other outcomes of the same trial, a "
      "re-analysis of a published experiment (title, venue or identifier as printed); null when the paper says nothing of "
      "the kind", conf="design", hidden=True),
    V("incentivized", "study", "enum", "Performance incentives", "whether participants' pay, grade or "
      "advancement depended on their performance in the task (performance pay, a bonus, a graded assignment), "
      "not merely on taking part; if unclear, default to not_stated", options=YES_NO_NS, conf="design"),
    V("vendor_affiliated", "study", "enum", "Vendor affiliated", "whether an author is affiliated with, or the "
      "study was funded or run by, the provider of the AI tool studied (the firm that makes or sells it); read from "
      "the title page and the funding note by the coder, which the model does not see", options=YES_NO_NS, ev="none",
      filled="human"),
    # ---- study: stage b, concepts
    V("focus_topic", "study", "enum", "Focus topic", "the one topic the paper's stated research question speaks to "
      "first; the quote is where the paper states its question", sheet="focus topic", open_=True),
    V("focus_topic_secondary", "study", "multi", "Focus topic (secondary)", "other topics the findings also speak to, each "
      "with its own quote; empty when there is none; never other beside a category that fits", sheet="focus topic", open_=True),
    V("focus_dimension", "study", "multi", "Focus dimension", "whose perspective the findings take: workers' supply "
      "of labour or firms' demand for it; quoted as focus_topic", sheet="focus dimension"),
    # ---- study: stage g, summary and check
    V("peer_reviewed", "study", "enum", "Peer reviewed", "filled in code from the record's venue and the "
      "predatory-journal list, not by the model", sheet="peer-reviewed", ev="none", filled="code"),
    V("summary", "study", "text", "Summary", "four to eight sentences stating the paper's main findings with "
      "their numbers, in plain language; written by the summary call, nothing that is not in the paper",
      ev="none", filled="summary"),
    # ---- study: the split extraction's alignment (the model's lists, shown from the alignment stage on)
    V("model_estimands", "study", "table", "Model estimands", "what the model found the paper estimates: one row per task, "
      "arm against reference arm, outcome, subgroup and horizon, with the coder's match verdict", ev="row", filled="code",
      columns=ESTIMAND_COLUMNS),
    V("model_estimates", "study", "table", "Model estimates", "the model's estimates, one per estimand and specification with "
      "the cell they were read from; ＋ row accepts one as a result row", ev="row", filled="code", columns=ESTIMATE_COLUMNS),
    V("evidence_statements", "study", "table", "Evidence statements", "one row per finding of the summary: the "
      "finding in one sentence with the number as printed, backed by the quoted passage; result_ref names "
      "the result row it rests on as task_id/arm_id/measure, or is null for a finding with no row",
      ev="row", filled="summary",
      columns=[{"name": "statement", "type": "string", "label": "Statement", "required": True},
               {"name": "result_ref", "type": "string", "label": "Result row"}]),
    V("study_notes", "study", "text", "Study notes", "anything a coder must know about the paper as a whole: "
      "several studies, exclusions, discrepancies between text and tables", ev="none"),
    # ---- study: the reader's items (code-filled, shown as the evidence of every stage, never a cell)
    V("evidence_items", "study", "table", "Evidence items", "the numbered passages and tables the reader took "
      "from the methods and results, one row each in the order they appear; bears_on names the fields the "
      "reader thought the item supports", ev="none", filled="code", columns=ITEM_COLUMNS),
    # ---- task: stage c
    V("task_id", "task", "string", "Task id", "T1, T2, ... in the order the paper presents the tasks; "
      "S2.T1 when the paper's studies are numbered and repeat tasks", ev="row", required=True),
    V("task_name", "task", "string", "Task name", "a short unique name for the task made from the paper's "
      "description: 'classification of chest X-rays', 'mid-level professional writing', 'customer support "
      "chats'", sheet="Open task label", ev="row", conf="task", required=True),
    V("task_label", "task", "enum", "Task label", "the category the core activity falls in, for a single task only (null for a "
      "bundle, for general work and for an entry that is no task; their parts go in task_label_components). Define the task by "
      "what the AI helped with, then label that work as if no AI were involved; label the activity by its main product, not by "
      "the occupation, the setting, the tool or the outcome the study measures; the form of the answer does not decide (an answer "
      "written as an email, or chosen from multiple-choice options, is labelled by the work needed to reach it); main effort "
      "decides: an activity that is only a small step towards another takes the other's label, and several of about the same "
      "weight make the entry a bundle", options=TASK_LABELS, conf="task", open_=True, derive_from=["task_name", "knowledge_education"]),
    # entry kinds (team_notes/task_labels.md, 26 Nov 2026): the task type first; about one entry in seven is no task. The figures
    # by label are drawn over the three task types; the rest keep their outcomes but no place in them
    V("entry_type", "task", "enum", "Entry type", "what this entry is: a piece of work the participants did and then its task "
      "type (single_task, bundle, general_work), or something else the paper reports results for. The task figures count the "
      "three task types; the other kinds keep their outcomes and stay out of the figures by task", options=ENTRY_TYPES, conf="task",
      filled="code", derive_from=["task_name", "task_notes"]),   # filled by the task-card pass (task_label.py), not by the design pass; shown to coders since 27 Nov 2026 (the type comes before the label)
    V("task_label_components", "task", "multi", "Task label components", "for a bundle or general work: the labels of its parts, "
      "the largest first, at most three (a bundle whose parts weigh about the same lists them in the paper's order; general work "
      "only when the paper describes the activities); empty for a single task and for an entry that is no task; never other",
      options=TASK_LABELS, filled="code"),
    V("soc_major_group", "task", "enum", "SOC major group", "the occupation the task belongs to (the work, "
      "not the participants): a legal memo is Legal (23) whoever writes it; not_applicable when none fits",
      sheet="SOC major group (2 digit)", conf="task", derive_from=["task_name", "knowledge_education"]),
    V("task_structure", "task", "enum", "Task structure", "closed when there is a verifiable right answer, "
      "open_ended when the output is quality-rated", sheet="Task structure", conf="task"),
    V("task_embodiment", "task", "enum", "Embodiment", "whether the task needs physical presence",
      sheet="Task embodiment", conf="task"),
    V("knowledge_education", "task", "text", "Knowledge & education (evidence)", "what a person had to already "
      "know to do this at all: domain and level, scaffolding provided, what they still had to bring. Describe; "
      "do not score", conf="complexity", required=True, hidden=True),
    V("goal_path_specification", "task", "text", "Goal & path (evidence)", "how a solver would work out how to "
      "proceed: route obvious or discovered, one right answer or many, could one commit to a wrong route and "
      "fail; the objective and the done-state. Describe; do not score", conf="complexity", required=True, hidden=True),
    V("interdependence", "task", "text", "Interdependence (evidence)", "the internal structure of the work: parts "
      "of different kinds or one repeated unit; feedback while working; would an early mistake surface during "
      "the work or only at the end. Describe; do not score", conf="complexity", required=True, hidden=True),
    V("resources_context", "task", "text", "Resources & context (evidence)", "what a participant had to have or "
      "find beyond the instructions: documents, a codebase, data, tools, the internet, firm- or study-specific "
      "knowledge; handed over or to be supplied. Do not count the AI tool. Describe; do not score",
      conf="complexity", required=True, hidden=True),
    V("task_notes", "task", "text", "Task notes", "what a coder must know about the task: what participants did "
      "when the name does not say it, how arms map to the paper's conditions, a design that differs from the "
      "study's design_type, in a reversed design the worker the AI replaces, discrepancies", ev="none"),
    # the four scores: Yes / No by the rubric; their options and help come from the sheet's rubric rows
    # (rubric_options, rubric_help), so the coder's tooltips state what constitutes yes and no
    V("k_score", "task", "enum", "Knowledge & education: complex?", "scored by the coder from the paper with "
      "the rubric, marking the sentences relied on", options=YES_NO, ev="none", filled="human"),
    V("g_score", "task", "enum", "Goal & path: complex?", "scored by the coder from the paper with the rubric",
      options=YES_NO, ev="none", filled="human"),
    V("i_score", "task", "enum", "Interdependence: complex?", "scored by the coder from the paper with the rubric",
      options=YES_NO, ev="none", filled="human"),
    V("r_score", "task", "enum", "Resources & context: complex?", "scored by the coder from the paper with the rubric",
      options=YES_NO, ev="none", filled="human"),
    # ---- arm: stage d, samples and arms
    V("arm_id", "arm", "string", "Arm id", "C for the reference arm, T1, T2, ... for the treatment arms of "
      "this task, in the paper's order", ev="row", required=True),
    V("arm_label", "arm", "string", "Arm label", "the paper's own name for the condition ('Control', "
      "'ChatGPT access', 'GPT-4 + overview')", ev="row", required=True),
    V("is_baseline", "arm", "boolean", "Reference arm", "true for the one arm of the task the others are "
      "compared with: usually the people doing the work without the AI, or before getting it; control_type "
      "says what the comparison is", ev="row", required=True),
    V("compared_with", "arm", "string", "Compared with", "the arm_id of the reference arm this arm is compared with; "
      "empty when the task has one reference arm (then every other arm is compared with it)", ev="none", filled="human"),
    V("control_type", "arm", "enum", "Control type", "what the reference arm is, on the reference arm only "
      "(null on the treatment arms)",
      options=[
          {"code": "no_ai_concurrent", "label": "no AI, concurrent group",
           "definition": "a concurrent group or condition doing the task without the AI, drawn from the same pool "
                         "(randomized or assigned; design_type says which)"},
          {"code": "no_ai_prior", "label": "no AI, the same units before",
           "definition": "the same people or units before access: a pre-period, an own baseline, the not-yet-treated "
                         "state of a rollout"},
          {"code": "no_ai_after", "label": "no AI, the same units after",
           "definition": "the same people or units after the AI was taken away (a ban, an outage, the end of access): "
                         "the time or group with the AI is the treatment arm, the one without it the reference arm, "
                         "whatever the paper calls the treatment"},
          {"code": "placebo_tool", "label": "another, non-AI tool",
           "definition": "the comparison condition got a non-AI aid instead: a search engine, documentation, templates, "
                         "a checklist, non-generative software"},
          {"code": "other_ai", "label": "another AI",
           "definition": "a different AI system or configuration is the comparison (an older model, no retrieval, "
                         "a different prompt or interface, non-agentic); every arm uses AI"},
          {"code": "expert_benchmark", "label": "expert benchmark",
           "definition": "unassisted experts or incumbents whose performance is the reference for AI-assisted others: "
                         "a different population, not an assigned condition"},
          {"code": "ai_alone", "label": "the AI alone",
           "definition": "the AI's own output with no human; recorded only when the paper's contrast is against it, "
                         "with n_arm null"},
          {"code": "external_norm", "label": "external norm",
           "definition": "a published norm, a historical rate or a market benchmark; no participants"},
          {"code": "none", "label": "none", "definition": "no comparison: a single arm, descriptive"}],
      conf="arm", open_=True, derive_from=["arm_description"]),
    V("sample_population", "arm", "string", "Sample population", "who the people in this arm are, in the "
      "paper's own words: 'BCG consultants', 'third-year law students', 'customer support agents of a Fortune "
      "500 firm'", conf="arm", required=True),
    V("sample_population_type", "arm", "enum", "Population type", "the kind of people the outcomes are measured on",
      sheet="sample population type",
      extra=[("recipients", "recipients of the work",
              "the people the work is for, when the outcomes are measured on them: patients counselled, customers "
              "served, students taught (a reversed design, see the rules)")],
      conf="arm", open_=True, derive_from=["sample_population"]),
    V("sample_expertise", "arm", "enum", "Expertise", "the arm's training and experience in the task domain",
      sheet="sample population expertise", conf="arm"),
    V("sample_representativeness", "arm", "enum", "Representativeness", "how the arm's sample relates to a "
      "population", sheet="Sample representativeness", conf="arm"),
    V("countries", "arm", "list", "Countries", "where the arm's people or data come from, not the authors; "
      "'online, unspecified' when the paper does not say", conf="arm"),
    V("n_arm", "arm", "integer", "People in the arm", "human subjects who did this task in this arm; null if "
      "not stated", conf="arm"),
    V("arm_description", "arm", "text", "What this arm got", "tool, access, training, prompts, restrictions: "
      "what made this condition what it was", conf="arm", required=True),
    V("arm_notes", "arm", "text", "Arm notes", "anything a coder must know about the arm", ev="none"),
    # ---- arm: stage e, AI as treatment
    V("ai_model", "arm", "string", "AI model", "the exact system this arm used, with version and access route "
      "('GPT-4 via ChatGPT Plus', 'GitHub Copilot', 'Claude Sonnet 4'); null for a no-AI reference arm or if not stated",
      sheet="AI Model", conf="arm"),
    V("ai_role", "arm", "enum", "AI role", "how the AI took part in the work in this arm; none for a no-AI reference arm",
      sheet="AI role", extra=[("none", "none", "the arm did not use AI (a no-AI reference arm)")], conf="arm", open_=True,
      derive_from=["arm_description"]),
    V("ai_use_required", "arm", "enum", "AI use required", "whether the people in this arm had to use the AI (assigned, "
      "mandated, built into the workflow), could use it as they chose (optional access, provisioned but not enforced), "
      "or the paper does not say; null for a no-AI reference arm. It decides what an intention-to-treat estimate means "
      "(the user, 25 Nov 2026)", options=[{"code": "required", "label": "required", "definition": "use was assigned or built into the task"},
      {"code": "optional", "label": "optional", "definition": "access was given and use left to the person"},
      {"code": "not_stated", "label": "not stated", "definition": "the paper does not say"}], conf="arm", hidden=True,
      derive_from=["arm_description", "arm_notes"]),
    V("is_agentic", "arm", "boolean", "Agentic tool", "whether the AI autonomously executes a multi-step task or "
      "workflow rather than merely responding or assisting: true when it independently determines and executes successive "
      "actions toward a goal (conducting an interview, navigating software, using tools, modifying files, completing a workflow "
      "with limited human intervention); false when it responds to individual prompts, generates content, recommends or assists "
      "without executing a sequence of actions on its own; null for a no-AI reference arm", sheet="is_agentic", conf="arm"),
    V("ai_measure", "arm", "enum", "How AI enters", "how AI enters the study for this arm: given or withheld by the "
      "experimenters, an exposure index, adoption by firms or workers, or observed usage; null for a no-AI reference arm",
      sheet="AI measure", extra=[("experimental_access", "experimental access",
                                  "the study assigns or provides the AI tool (experiments)")],
      conf="arm"),
    # ---- result: stage f
    V("arm", "result", "string", "Arm", "the arm_id this row is for", ev="row", required=True),
    V("vs_arm", "result", "string", "Compared with", "the arm_id the effect is measured against, usually C; "
      "null on a reference-arm row, which carries only n, mean and sd", ev="none"),
    V("measure", "result", "string", "Measure", "the outcome as the paper names it: 'time to complete', "
      "'quality grade', 'tickets resolved per hour'", ev="row", conf="results", required=True),
    V("measure_unit", "result", "string", "Unit", "the unit or scale of the measure as printed: 'minutes', "
      "'1-7 scale', 'percent correct', 'USD', 'count'; null when the paper gives none", ev="row"),
    V("outcome_class", "result", "enum", "Outcome class", "what kind of outcome the measure is, by what was "
      "measured and not by its name; every outcome measured while the treatment arm has the AI in use, with a "
      "with-versus-without-AI contrast, is a row; an outcome measured afterwards without the AI (a post-test, a "
      "retention test, later unaided work) is not a row: name it in task_notes",
      options=[
          {"code": "performance", "label": "work performance",
           "definition": "the work produced or the task performed, measured by graders, instruments, timers, counts or "
                         "an answer key: time, output volume, quality, accuracy, errors, completion, creativity or "
                         "novelty rated by others"},
          {"code": "behaviour", "label": "behaviour",
           "definition": "what people did, observed: use or adoption of the AI, reliance on or acceptance of its "
                         "suggestions, take-up of the assigned condition, time allocation across tasks, effort, "
                         "help-seeking, collaboration"},
          {"code": "subjective", "label": "subjective report",
           "definition": "what people reported about themselves or the work: satisfaction, enjoyment, well-being, "
                         "stress, perceived agency or autonomy, trust, confidence, self-assessed performance, "
                         "beliefs, attitudes, intentions"},
          {"code": "labour_market", "label": "labour market",
           "definition": "employment status, retention or attrition, earnings, hours, promotion, hiring"}],
      ev="row", conf="results", required=True),
    V("finding_type", "result", "enum", "Finding type", "the finer kind of outcome this row measures",
      sheet="finding type labels",
      extra=[("performance_dispersion", "performance dispersion",
              "dispersion or inequality of performance across people"),
             ("adoption_usage", "adoption or usage", "adoption or usage of AI as the outcome"),
             ("secondary_outcome", "secondary outcome", "well-being, attitudes, beliefs, trust")],
      ev="none", conf="results", open_=True, derive_from=["measure"]),
    V("measure_kind", "result", "enum", "Measure kind", "for a performance outcome, what the measure counts: one level "
      "below the finding type, which follows from it (durations, counts per period, throughput and completion shares are "
      "time taken; ratings, pass rates and error counts are quality; a dispersion statistic is dispersion); null for an "
      "outcome of another class",
      options=[{"code": c, "label": l, "definition": d} for c, l, d, _ in MEASURE_KINDS],
      ev="none", conf="results", open_=True, derive_from=["measure", "measure_unit"]),
    V("direction", "result", "enum", "Better side", "up if higher values are better (quality, output); down if "
      "lower is better (time, errors); neutral for a quantity without a better side",
      options=[{"code": "up", "label": "up"}, {"code": "down", "label": "down"}, {"code": "neutral", "label": "neutral"}],
      ev="none"),
    V("contrast_type", "result", "enum", "Contrast type", "what the effect compares; null on a reference-arm row",
      options=[
          {"code": "ai_vs_no_ai", "label": "AI vs no AI", "definition": "an AI arm against a no-AI reference arm (concurrent or placebo tool)"},
          {"code": "pre_vs_post", "label": "post vs pre", "definition": "the same units after getting the AI against before"},
          {"code": "ai_vs_ai", "label": "AI vs AI", "definition": "two AI arms against each other (two tools, two models)"},
          {"code": "ai_variant", "label": "AI variant", "definition": "an AI arm against the same AI with a feature, prompt or interface changed"},
          {"code": "dose", "label": "dose", "definition": "more versus less use or access to the same AI"},
          {"code": "vs_benchmark", "label": "vs benchmark", "definition": "an arm against a benchmark that is not a condition of the study: unassisted experts, a published norm"},
          {"code": "human_ai_vs_ai", "label": "human+AI vs AI alone", "definition": "people using the AI against the AI's own output with no human"},
          {"code": "interaction", "label": "interaction", "definition": "the difference between two subgroups' AI effects"},
          {"code": "association", "label": "association", "definition": "users against non-users without assignment"}],
      ev="none", open_=True, derive_from=["measure", "subgroup"]),
    V("estimand_type", "result", "enum", "Estimand", "which effect the row estimates, by how people entered the "
      "comparison; null on a reference-arm row",
      options=[
          {"code": "itt", "label": "intent to treat", "definition": "by assigned condition, whether or not the tool was used"},
          {"code": "tot", "label": "treatment on the treated", "definition": "the effect for those who used the tool, with "
                                                                              "assignment as the instrument (LATE, TOT)"},
          {"code": "per_protocol", "label": "per protocol", "definition": "users or compliers only, by actual use, without "
                                                                        "instrumenting"},
          {"code": "not_applicable", "label": "not applicable", "definition": "no assignment: an observational association "
                                                                              "or a descriptive comparison"}],
      ev="none"),
    V("subgroup", "result", "string", "Subgroup", "'full sample', or the subset this row is for: of people "
      "('bottom half of baseline ability'), of tasks ('routine topics'), of sites, of time since treatment",
      ev="row", conf="results", required=True),
    V("horizon", "result", "string", "Horizon", "when the outcome is measured relative to AI access: 'same "
      "session', '8 weeks after rollout'; null if a single cross-section", ev="row"),
    V("measured_on", "result", "enum", "Measured on", "whom or what the measure is taken on",
      options=[
          {"code": "worker", "label": "the worker", "definition": "the person doing the task: their time, throughput, "
                                                                    "errors, use of the tool, self-reports"},
          {"code": "output", "label": "the output", "definition": "the work product, graded by others or against a key"},
          {"code": "recipient", "label": "the recipient", "definition": "the person the work is for: a patient's comprehension "
                                                                         "of a consultation, a customer's satisfaction with the service"}],
      ev="row", conf="results", required=True),
    V("statistic", "result", "enum", "Statistic", "what the central value in `mean` is",
      options=[{"code": c, "label": c} for c in ("mean", "median", "proportion", "count", "rate", "other")],
      ev="row"),
    V("n", "result", "integer", "n", "people (or units) behind this row's value", qg="stats"),
    V("n_obs", "result", "integer", "Observations", "the observations behind the estimate when they differ from "
      "the people (tasks x participants, person-weeks, tickets), as printed; null when equal to n or not stated",
      qg="effect"),
    V("cluster_level", "result", "string", "Clustered on", "what the standard errors are clustered on "
      "('participant', 'team', 'branch'), as stated; null if not clustered or not stated", ev="none"),
    V("mean", "result", "number", "Mean", "the arm's central value of the measure as printed, whichever statistic the "
      "paper gives (`statistic` says which); a proportion as printed (0.82 or 82, not converted)", qg="stats"),
    V("sd", "result", "number", "SD", "the arm's standard deviation as printed; from an SE or CI only with "
      "estimated = true and the arithmetic in result_notes; for a median, null with the IQR in result_notes", qg="stats"),
    V("effect_reported", "result", "string", "Effect as reported", "the number exactly as printed, with its "
      "sign and unit: '-40%', '+0.41 SD', '0.18 (0.05)'; null on a reference-arm row", qg="effect", conf="results"),
    V("effect_value", "result", "number", "Effect value", "the same number as a plain number in the units of "
      "effect_type; null if the paper gives only a direction", qg="effect", conf="results"),
    V("effect_type", "result", "enum", "Effect type", "the form of the number in effect_value",
      options=[{"code": c, "label": c.replace("_", " ")} for c in (
          "mean_difference", "percent_change", "ratio", "standardized_difference", "regression_coefficient",
          "difference_in_differences", "elasticity", "interaction", "simulated", "other")],
      ev="none", open_=True, derive_from=["effect_reported", "effect_units"]),
    V("effect_units", "result", "string", "Effect units", "'minutes', 'percent of the control mean', 'SD of the "
      "pre-treatment grade', 'log points'", ev="none"),
    V("se", "result", "number", "SE", "standard error as printed", qg="effect"),
    V("ci_low", "result", "number", "CI low", "lower 95% bound as printed", qg="effect"),
    V("ci_high", "result", "number", "CI high", "upper 95% bound as printed", qg="effect"),
    V("p_value", "result", "number", "p", "as a number, as printed; null if only stars or an inequality", qg="effect"),
    V("p_reported", "result", "string", "p as printed", "the significance exactly as printed when p_value "
      "cannot hold it: '<0.01', 'p = .03', '***' (with the note's star convention); null otherwise", qg="effect"),
    V("estimated", "result", "boolean", "Estimated", "true if any value in the row was read from a figure or "
      "computed rather than printed; say how in result_notes", ev="none"),
    V("is_main", "result", "boolean", "Main estimate", "true for the paper's main specification of this "
      "measure: the estimate the results section leads with (the main table's full-sample row), not a "
      "robustness check, an alternative estimator or a secondary specification; at most one per estimand",
      ev="none"),
    V("source", "result", "string", "Source", "'Table 2, column 3', 'Figure 1', 'p. 5 text'", ev="none"),
    V("outcome", "result", "string", "Outcome", "the id (O1 …) of the outcome in the coder's outcomes list", ev="none", filled="human"),
    V("estimate", "result", "string", "Estimate", "the id of the model estimate this row was accepted from; empty for a row added by hand",
      ev="none", filled="code"),
    V("result_notes", "result", "text", "Result notes", "derivations, which specification, caveats", ev="none"),
]

# ------------------------------------------------------------------ the stages
#
# The record is built in stages, in the order a paper is read: the coder's panels, the model's
# instructions and the codebook follow this list. A stage names the fields of ONE level; `help`
# is the instruction, one paragraph, shown to the coder at the top of the stage and given to the
# model as the instruction for that part of the record.


def _mirror(src, field, label=None, **over):
    """An outcome-level copy of a result field's declaration: same options and definitions, the
    coder's to fill (no quote of its own, no confidence group)."""
    v = dict(next(x for x in VARIABLES if x["field"] == src and x["level"] == "result"))
    v.update({"field": field, "level": "outcome", "filled": "human", "ev": "none", "conf": None, "qg": None,
              "required": False, "hidden": False, "derive_from": None, "mirror_of": src})
    if label:
        v["label"] = label
    v.update(over)
    return v


# ---- outcome: the measures a task is scored on — defined (stage b) and labelled (stage c) by the coder
OUTCOME_VARS = [
    V("outcome_id", "outcome", "string", "Outcome id", "O1, O2 … in the paper's order", ev="row", filled="human", required=True),
    V("outcome_name", "outcome", "string", "Measure", "the outcome as the paper names it: 'time taken', 'average grade'",
      ev="row", filled="human", required=True),
    V("how_measured", "outcome", "string", "How measured", "who or what produced the measure and against what standard: "
      "blinded professional graders on a 1-7 rubric, self-reported minutes, a timer", ev="row", filled="human"),
    _mirror("measure_unit", "outcome_unit", "Unit"),
    _mirror("direction", "outcome_direction", "Better side"),
    _mirror("outcome_class", "outcome_type", "Outcome class"),
    _mirror("finding_type", "outcome_finding", "Finding type"),
    _mirror("measure_kind", "outcome_measure_kind", "Measure kind"),
    _mirror("measured_on", "outcome_measured_on", "Measured on"),
]
_first_result = next(i for i, v in enumerate(VARIABLES) if v["level"] == "result")
VARIABLES[_first_result:_first_result] = OUTCOME_VARS

STAGES = [
    {"id": "design", "label": "Study design", "level": "study",
     "fields": ["screen_ai_treatment", "screen_work_outcome", "screen_design",
                "scale", "research_design", "identification_strategy", "experimental_design", "unit_of_analysis", "data_source",
                "period_start_year", "period_start_month", "period_end_year", "period_end_month", "sample_size",
                "preregistered", "incentivized", "vendor_affiliated", "focus_topic", "focus_topic_secondary", "focus_dimension"],
     "inline": [["period_start_year", "period_start_month"], ["period_end_year", "period_end_month"]],   # one line each
     "help": "Code the paper as a whole from the items on how the study was set up: its scale; the research design, "
             "how AI exposure is assigned in the main with-versus-without-AI comparison, and the identification strategy, the "
             "method that estimates its effect; whether the same people "
             "worked with and without the AI or different people did; the unit the estimates are computed on; the "
             "data sources; when the data begin and end, as precisely as stated; the number of human subjects in the "
             "analytic sample; whether the study was preregistered and whether pay or grades depended on performance; "
             "and, from the title page, whether an author is affiliated with, or the study funded by, the provider "
             "of the AI. A paper whose tasks differ in design takes the design of its main comparison here, the "
             "others noted in task_notes. Then code what the findings speak to: the focus topics and the perspective "
             "they take (demand, supply)."},
    {"id": "define", "label": "Define the units", "level": "task",
     "fields": ["task_id", "task_name"],
     "children": [{"level": "arm", "fields": ["arm_id", "arm_label", "is_baseline", "compared_with", "arm_description", "ai_model", "ai_role"]},
                  {"level": "outcome", "fields": ["outcome_id", "outcome_finding"]}],      # an outcome is its finding type, for now (PARKED)
     "auto_id": [{"field": "task_id", "next": "T{n}"},
                 {"field": "arm_id", "first": "C", "next": "T{n}", "first_values": {"arm_label": "control", "is_baseline": True}},
                 {"field": "outcome_id", "next": "O{n}"}],
     "link": [{"child": "arm", "field": "compared_with", "value": "arm_id", "label": "arm_label", "when": "is_baseline",
               "skip_when": "is_baseline"}],
     "help": "Name what the paper did, from the evidence, and nothing more yet. One task per distinct piece of work "
             "done by a distinct sample (the same work given to two samples is two tasks; two kinds of work given to "
             "one sample are two tasks; one piece of work scored on several measures is one task; a pre-treatment "
             "round, a later round or a follow-up survey is an occasion of the same task, not a task). Under each "
             "task its arms — the reference arm first (is_baseline), the arm the others are compared with, then one "
             "arm per AI condition in the paper's order — each with a label, what it got, and the AI model and its "
             "role; a task with several reference arms names on each treatment arm the one it is compared with; and "
             "its outcomes — every measure the paper reports for the task with a contrast between arms, work "
             "performance, time, quality, behaviour, use of the tool, self-reports, learning, labour-market outcomes "
             "— each, for now, as its finding type. The next stage labels the task and the arms."},
    {"id": "label", "label": "Label the units", "level": "task",
     "fields": ["entry_type", "task_label", "task_label_components", "soc_major_group", "task_structure", "task_embodiment",
                "k_score", "g_score", "i_score", "r_score", "task_notes"],
     "children": [{"level": "arm", "fields": ["control_type", "sample_population", "sample_population_type", "sample_expertise",
                                              "sample_representativeness", "is_agentic", "ai_measure", "arm_notes"]}],   # countries, n_arm: PARKED
     "copy_from_sibling": {"child": "arm", "when": "is_baseline",
                           "fields": ["sample_population", "sample_population_type", "sample_expertise",
                                      "sample_representativeness"]},
     "help": "Classify the task and its arms. The task: its category, occupation, structure and "
             "embodiment, and the four complexity scores from the rubric, marking in the paper the sentences the "
             "scores rest on. Each arm: what the reference arm is (control_type, on the reference arm only), who its "
             "people are, their population type, expertise and representativeness (in a randomized split these are "
             "the same for every arm: copy them from the "
             "reference arm; in a comparison across populations each arm describes its own), whether the AI was "
             "agentic and how AI enters the study for the arm."},
    {"id": "match", "label": "Match", "level": "study", "fields": ["model_estimands"],
     "match": {"table": "model_estimands",
               "columns": {"coder_task": {"from": "task", "value": "task_id", "label": "task_name"},
                           "coder_arm": {"from": "arm", "value": "arm_id", "label": "arm_label", "skip_when": "is_baseline"},
                           "coder_outcome": {"from": "outcome", "value": "outcome_id", "label": "outcome_name"}}},
     "help": "Your units are listed above the model's list of what the paper estimates: one row per task, arm "
             "against reference arm, outcome, subgroup and horizon, with the sentence it rests on behind the row's "
             "page tag. For each row pick the task, the arm and the outcome of yours it belongs to and mark it "
             "matched; mark model_only_keep when the model found a unit you missed and the paper does report it "
             "(add the unit in the define stage), model_only_drop when the paper does not estimate it, unsure "
             "otherwise. Units of yours no row points to are listed under the table: the model's misses."},
    {"id": "verify", "label": "Verify the estimates", "level": "study", "fields": ["model_estimates"],
     "children": [{"level": "result",
                   "fields": ["arm", "vs_arm", "outcome", "measure", "measure_unit", "outcome_class", "finding_type", "measure_kind", "direction",
                              "contrast_type", "estimand_type", "subgroup", "horizon", "measured_on", "statistic", "n", "n_obs",
                              "cluster_level", "mean", "sd", "effect_reported", "effect_value", "effect_type", "effect_units", "se",
                              "ci_low", "ci_high", "p_value", "p_reported", "estimated", "is_main", "source", "estimate", "result_notes"]}],
     "accept_rows": {"from": "model_estimates", "child": "result", "id_column": "estimate_id", "id_field": "estimate",
                     "verdict_column": "verdict", "accepted": "accepted", "task_column": "task", "group_by": "estimand_id",
                     "skip_fields": ["measure", "measure_unit", "outcome_class", "finding_type", "measure_kind", "direction", "measured_on"],
                     "lookup": [{"table": "model_estimands", "key_column": "estimand_id", "take_column": "coder_outcome", "into_field": "outcome"},
                                {"table": "model_estimands", "key_column": "estimand_id", "take_column": "coder_task", "into_field": "$entry"}]},
     "help": "The model's estimates, grouped under their estimand and the unit of yours it was matched to, one per "
             "specification with the cell it was read from: check each against the PDF (its page tag) and press "
             "＋ row to accept it as a result row under your task, with your outcome's id and the estimate's id kept; "
             "mark wrong, duplicate or not_an_estimate otherwise, with a note. Then add by hand any estimate the "
             "model missed: one row per arm, outcome measure, subgroup and horizon, the reference arm's rows "
             "included, numbers as printed, is_main on the specification the results section leads with."},
    {"id": "check", "label": "Summary and check", "level": "study",
     "fields": ["peer_reviewed", "summary", "evidence_statements", "study_notes"],
     "help": "Read the summary and its evidence statements against the rows (in a blind import they are empty): "
             "every statement with a number should rest on a row. Write in study_notes what a later reader must "
             "know about the paper as a whole; then press done with this paper."},
]
STAGE_LETTERS = "abcdef"

# What the coder sees for now: the stages that build the structure (design, define, label). The
# match, verify and check stages are parked until those have settled, and so are the outcome
# fields beyond the finding type: they stay in the taxonomy, the preset and the codebook, listed
# in no stage. The staged preset (metalens.py review_stages) and the split import's evidence
# (split_items: only items bearing on a shown field) follow this list.
REVIEW_STAGES = ("design", "define", "label")
LABELS_STAGES = ("design", "define", "label", "match")      # the labels workflow: the coder's structure and labels, then the alignment with the model's estimands
VALUES_STAGES = ("verify",)                               # the values workflow: the model's structure, the coder confirms estimands and verifies estimates
PARKED = {"outcome_name", "how_measured", "outcome_unit", "outcome_direction", "outcome_type", "outcome_measured_on",
          "outcome_measure_kind", "countries", "n_arm"}                      # the arm's countries and people: out of the label stage (30 Oct)


def stage_parts(st):
    """The (level, fields) pairs a stage names: its own level, then each child level it carries
    under each of its units (the arms and the outcomes under each task)."""
    return [(st["level"], st["fields"])] + [(c["level"], c["fields"]) for c in st.get("children") or []]


def review_fields(stage_ids=None):
    """The fields of the stages the coder sees (REVIEW_STAGES, or the stage list given), at every level."""
    ids = set(stage_ids or REVIEW_STAGES)
    return {f for st in STAGES if st["id"] in ids for _, fs in stage_parts(st) for f in fs}


def stage_of(field):
    """The stage a field belongs to, or None (the items table belongs to none)."""
    for st in STAGES:
        if any(field in fs for _, fs in stage_parts(st)):
            return st
    return None


def by_stage(stage_id):
    st = next(s for s in STAGES if s["id"] == stage_id)
    return [field(f, lv) for lv, fs in stage_parts(st) for f in fs]


def check_stages():
    """Every variable except the items table in exactly one stage, at the stage's level; the
    stage's rules name fields of the stage. Returns the problems found."""
    bad = []
    names = {(v["level"], v["field"]) for v in VARIABLES}
    seen = {}
    for st in STAGES:
        for lv, fs in stage_parts(st):
            for f in fs:
                if (lv, f) not in names:
                    bad.append(f"stage {st['id']}: {f!r} is not a {lv} variable")
                if f in seen:
                    bad.append(f"{f!r} is in stages {seen[f]} and {st['id']}")
                seen[f] = st["id"]
        kids = {c["level"]: set(c["fields"]) for c in st.get("children") or []}
        cfs = st.get("copy_from_sibling")
        if cfs and (cfs.get("child") not in kids or (cfs["child"], cfs["when"]) not in names
                    or any(f not in kids[cfs["child"]] for f in cfs["fields"])):
            bad.append(f"stage {st['id']}: copy_from_sibling must name a child level of the stage, a field of that level and fields the stage shows")
        allf = set(st["fields"]) | {f for fs in kids.values() for f in fs}
        aids = st.get("auto_id") or []
        for aid in (aids if isinstance(aids, list) else [aids]):
            if aid["field"] not in allf or "{n}" not in aid["next"] or any(k not in allf for k in aid.get("first_values") or {}):
                bad.append(f"stage {st['id']}: auto_id must name a field of the stage, a pattern with {{n}}, and first_values of the stage")
        for lk in st.get("link") or []:
            if lk["child"] not in kids or any((lk["child"], lk[k]) not in names for k in ("field", "value", "label", "when", "skip_when") if lk.get(k)):
                bad.append(f"stage {st['id']}: link must name a child level of the stage and fields of it")
        ar = st.get("accept_rows")
        if ar and (ar["child"] not in kids or ar["from"] not in st["fields"]):
            bad.append(f"stage {st['id']}: accept_rows must name a table of the stage and a child level it shows")
        mt = st.get("match")
        if mt and (mt["table"] not in st["fields"] or any(c["from"] not in LEVELS or (c["from"], c["value"]) not in names
                                                          or (c["from"], c["label"]) not in names
                                                          or ("skip_when" in c and (c["from"], c["skip_when"]) not in names)
                                                          for c in mt["columns"].values())):
            bad.append(f"stage {st['id']}: match must name a table of the stage and, per column, a level with its value and label fields")
        for grp in st.get("inline") or []:
            if len(grp) < 2 or any(f not in allf for f in grp):
                bad.append(f"stage {st['id']}: inline must list groups of two or more fields of the stage")
    for v in VARIABLES:
        if v["field"] not in seen and v["field"] != "evidence_items" and not v.get("hidden") and v["field"] not in PARKED:
            bad.append(f"{v['field']!r} ({v['level']}) is in no stage")
        if v.get("hidden") and v["field"] in seen:
            bad.append(f"{v['field']!r} is hidden from the coder but listed in stage {seen[v['field']]}")
        if v["field"] in PARKED and v["field"] in seen:
            bad.append(f"{v['field']!r} is parked but listed in stage {seen[v['field']]}")
    ids = {st["id"] for st in STAGES}
    for name, lst in (("REVIEW_STAGES", REVIEW_STAGES), ("LABELS_STAGES", LABELS_STAGES), ("VALUES_STAGES", VALUES_STAGES)):
        bad.extend(f"{name} names no stage {s!r}" for s in lst if s not in ids)
    return bad


OPEN = tuple(v["field"] for v in VARIABLES if v["open"])

# ------------------------------------------------------------------ effective taxonomy

def load_amendments(path=AMENDMENTS):
    if not path.exists():
        return []
    return [json.loads(l) for l in path.read_text(encoding="utf-8").splitlines() if l.strip()]


def _effective_options(v, base, amendments):
    if v["type"] not in ("enum", "multi"):
        return None
    if v["field"] in dict(SCORE):
        return rubric_options(v["field"], base)
    opts = list(sheet_options(v["sheet"], base)) if v["sheet"] else list(v["options"] or [])
    opts = [dict(o, since=o.get("since", BASE_VERSION)) for o in opts]
    for code, label, definition in v["extra"]:
        opts.append({"code": code, "label": label, "definition": definition, "notes": "", "since": BASE_VERSION})
    if v["open"] and not any(o["code"] == "other" for o in opts):
        opts.append({"code": "other", "label": "other", "definition": "none of the categories fits: give the "
                     "paper's own term in `proposed`", "notes": "", "since": BASE_VERSION})
    adds = [a for a in amendments if a.get("action") == "add" and a.get("field") == v["field"]]
    for a in adds:
        if any(o["code"] == a["code"] for o in opts):
            continue
        o = {"code": a["code"], "label": a.get("label") or a["code"].replace("_", " "),
             "definition": a.get("definition") or "", "notes": a.get("notes") or "", "since": a.get("batch") or "?"}
        i = next((k for k, x in enumerate(opts) if x["code"] == "other"), len(opts))
        opts.insert(i, o)                     # new categories sit before `other`
    # one entry per code (an `extra` the explicit options already carry), `other` last
    seen, uniq = set(), []
    for o in opts:
        if o["code"] not in seen:
            seen.add(o["code"]); uniq.append(o)
    opts = uniq
    opts.sort(key=lambda o: o["code"] == "other")
    for o in opts:                                                  # the coder's wording (NICE), on the final codes
        nice = NICE.get(v.get("mirror_of") or v["field"], {}).get(o["code"])
        if nice:
            o["label"], o["definition"] = nice[0], nice[1] or o["definition"] or ""
    return opts


def effective(base=None, amendments=None):
    """The variables with their effective options (sheet + module + accepted amendments)."""
    base = base or read_base()
    amendments = load_amendments() if amendments is None else amendments
    out = []
    for v in VARIABLES:
        w = {k: v[k] for k in v if k not in ("extra",)}
        w["options"] = _effective_options(v, base, amendments)
        if v["field"] == "iwa":
            w["help"] = v["help"]
        if v["field"] in dict(SCORE):
            w["help"] = rubric_help(v["field"], base)
        out.append(_redefine(w))
    return out


# 3 Nov 2026: the authors' definitions document after the two-run comparison (labeling/split/design_disagreements.html);
# help texts and category definitions that replace the sheet's, categories added, applied in effective()
REDEFINED = {
    "focus_topic": {"defs": {"other": "none of the categories fits: give the paper's own term in `proposed`; never beside a category that fits"}},
    "focus_topic_secondary": {"defs": {"other": "none of the categories fits: give the paper's own term in `proposed`; never beside a category that fits"}},
    "focus_dimension": {"help": "whether the study focuses on workers (supply) or on employers' demand for labour (demand); both only when "
                                "both are explicitly studied. Default to supply for worker-focused studies, including most AI productivity and "
                                "collaboration experiments; never infer demand from productivity gains, economic outcomes or possible employment "
                                "implications; demand only when employer labour demand is directly examined. Quote the paper's own statement "
                                "of its question or findings, never a cited work",
                        "defs": {"supply": "any study about workers: their tasks, skills, behaviour, AI use, productivity, performance, wages or "
                                           "employment outcomes, including experiments with individuals, professionals or teams doing work tasks",
                                 "demand": "only studies explicitly examining employers' labour requirements: job postings, vacancies, recruitment, "
                                           "hiring patterns, skill demand, workforce expansion or reduction"}},
    "scale": {"help": "the level at which the study examines AI's effects, by the primary unit of analysis and the level at which outcomes "
                      "and conclusions are analysed, not by sample size or setting: a large sample of individual workers is micro; meso "
                      "only when organisational outcomes are directly examined; macro only when aggregate labour-market or economic "
                      "outcomes are studied; with several levels, the primary level of the empirical analysis",
              "defs": {"micro": "effects on individuals or small teams: worker productivity, behaviour, skills, task performance, also when the "
                                "participants work within firms or across several organisations",
                       "meso": "effects on organisations, firms, workplaces or organisational structures: firm-level productivity, staffing, "
                               "workflows, organisational performance",
                       "macro": "effects on labour markets, industries, regions or entire economies: aggregate employment, wages, occupational "
                                "demand, economy-wide productivity"}},
    "data_source": {"help": "the data actually analysed, all that apply; not how participants were recruited or how data were collected: "
                            "MTurk, Prolific and similar platforms used only for recruitment are neither online_freelancing_data nor "
                            "online_platform_data",
                    "defs": {"experimental_data": "data generated through a researcher-designed experiment or intervention",
                             "job_postings": "job advertisements or vacancy data",
                             "worker_household_survey": "survey data from workers, individuals or households, online surveys outside experiments included",
                             "firm_survey": "survey data from firms or employers",
                             "public_admin_data": "government or public administrative records, e.g. Statistics Denmark",
                             "private_admin_data": "internal firm or private administrative records, e.g. ADP payroll, HR or hiring records",
                             "ai_usage_data": "observed AI usage or interaction data, e.g. the Anthropic Economic Index, Google ATLAS",
                             "online_cvs": "online professional profiles or employment histories, e.g. Revelio, LinkedIn",
                             "online_platform_data": "observed activity or records from digital platforms, e.g. GitHub",
                             "online_freelancing_data": "online freelance labour markets: freelancers, contracts, earnings or platform activity, e.g. Upwork, Fiverr",
                             "other": "none of the categories fits: the paper's own term in `proposed`"}},
    "sample_expertise": {"help": "the arm's training and experience in the domain of the task, decided in this order: (1) people employed "
                                 "in the occupation the task belongs to are expert, whatever their seniority and whatever spread of skill or "
                                 "experience the paper reports among them, unless the paper itself calls them junior, then intermediate; "
                                 "(2) students in the field and trainees are intermediate; (3) people with no training in the domain (the "
                                 "general public, crowdworkers, job applicants, students outside the field) are novice; (4) mixed only when "
                                 "the arm deliberately combines people from different levels in this sense (students with professionals, "
                                 "laypeople with experts), never for a reported skill spread within one occupational sample; (5) "
                                 "not_applicable only for a task with no domain anyone could be trained in (a hidden-profile game, a generic "
                                 "survey); (6) not_stated when the paper says nothing about who the people are",
                         "defs": {"expert": "employed in the occupation the task belongs to, whatever the seniority or the spread of skill the "
                                            "paper reports, unless the paper itself calls them junior",
                                  "intermediate": "students in the field, trainees, and staff the paper itself calls junior",
                                  "novice": "no training in the task domain: the general public, crowdworkers, job applicants, students outside "
                                            "the field; a sample described as needing no specific industry or contextual knowledge",
                                  "mixed": "the arm deliberately combines people from different levels (students with professionals, laypeople "
                                           "with experts); a reported spread of skill or experience within one occupational sample is not mixed",
                                  "not_applicable": "the task has no domain anyone could be trained in"},
                         "add": [("not_stated", "not stated", "the paper gives no information on who the people are")]},
    "sample_population_type": {"help": "the kind of people the outcomes are measured on: the actual population whose outcomes are measured, not "
                                       "everyone the study mentions. The specific category wins over the generic one; recruitment through an "
                                       "online platform or panel takes precedence over general_population whatever the age, nationality or "
                                       "demographic restrictions; never other merely because a sample is heterogeneous or distinctively described",
                               "defs": {"general_population": "members of the public or of sub-populations: convenience samples, job applicants, "
                                                              "mixed groups of adults without a shared task-relevant occupation",
                                        "other": "only when none of the categories fits: the paper's own term in `proposed`"}},
    "task_embodiment": {"help": "whether the task needs physical presence: remote unless the task requires face-to-face interaction "
                                "(co_present) or bodily work (physical)"},
    # one axis, the division of labour between the person and the AI (the user, 25 Nov 2026): the four sheet codes kept with sharper
    # definitions, three added by amendment (ai_prepares_inputs, ai_acts_human_oversees, ai_as_counterpart); whether use was required
    # is the separate field ai_use_required
    "ai_role": {"help": "how the work was divided between the person and the AI in this arm, one code: the person asks the AI on demand "
                        "(open_ended_assistance); the AI drafts and the person edits (human_review); the person produces and the AI gives "
                        "feedback (ai_review); the AI recommends and the person decides (ai_advice); the AI prepares the inputs the person "
                        "works from (ai_prepares_inputs); the AI acts and the person oversees (ai_acts_human_oversees, the agentic case); "
                        "the AI is the other party (ai_as_counterpart); the AI alone, no person (ai_only); none for a no-AI reference arm. "
                        "Whether use was required or optional is ai_use_required, not a role",
                "defs": {"open_ended_assistance": "the person does the work and may ask the AI anything, as often as they like: a chatbot, "
                                                  "a coding assistant in the editor, a general-purpose model with free access",
                         "human_review": "the AI produces the draft or the output and the person reviews, edits or signs it: an AI scribe's "
                                         "note, a drafted pitch or reply the person may change, pre-generated text the person finalises",
                         "ai_review": "the person produces the work and the AI reviews it: feedback, corrections, suggestions on a draft, "
                                      "automated grading the person sees",
                         "ai_advice": "the AI gives a recommendation, prediction, label or ranking and the person makes the decision: "
                                      "decision support, suggested categories, pre-generated advice shown before the choice",
                         "ai_only": "no person did the work in this arm: the AI's own output was produced and scored"}},
    "ai_measure": {"help": "how AI exposure or use is operationalised in this arm; null for a no-AI reference arm",
                   "defs": {"exposure": "potential exposure to AI measured through an index, score or proxy based on tasks, occupations or "
                                        "capabilities, e.g. Eloundou et al.",
                            "adoption": "actual AI adoption or deployment by workers, firms or organisations, naturally occurring rollouts "
                                        "included, where adoption is not assigned by the researchers",
                            "observed_usage": "actual intensity, frequency or patterns of AI use measured through usage logs, interactions or "
                                              "other behavioural records",
                            "experimental_access": "the researchers assign, provide or withhold access to AI as part of an experimental "
                                                   "intervention, whether or not the participants use it"}},
}
REDEFINED_SINCE = "2026-11-03"


def _redefine(w):
    r = REDEFINED.get(w["field"])
    if not r:
        return w
    if r.get("help"):
        w["help"] = r["help"]
    if w["options"]:
        for o in w["options"]:
            if o["code"] in r.get("defs", {}):
                o["definition"] = r["defs"][o["code"]]
        w["options"] = [o for o in w["options"] if o["code"] not in r.get("drop", ())]
        for code, label, definition in r.get("add", ()):
            if not any(o["code"] == code for o in w["options"]):
                i = next((k for k, x in enumerate(w["options"]) if x["code"] == "other"), len(w["options"]))
                w["options"].insert(i, {"code": code, "label": label, "definition": definition, "notes": "", "since": REDEFINED_SINCE})
    return w


_CACHE = {}


def variables():
    if "vars" not in _CACHE:
        _CACHE["vars"] = effective()
    return _CACHE["vars"]


def by_level(level):
    return [v for v in variables() if v["level"] == level]


def field(name, level=None):
    for v in variables():
        if v["field"] == name and (level is None or v["level"] == level):
            return v
    raise KeyError(name)


def options(name, level=None):
    """The option codes of an enum or multi field."""
    return [o["code"] for o in (field(name, level)["options"] or [])]


def option_rows(name, level=None):
    return field(name, level)["options"] or []


def help_text(name, level=None, with_options=True):
    """The field's help line, with its categories and their definitions, for the prompt, the
    preset and the coder README."""
    v = field(name, level)
    s = v["help"]
    if with_options and v["options"]:
        parts = []
        for o in v["options"]:
            d = o.get("definition") or ""
            parts.append(f"{o['code']} = {d}" if d and d.lower() != o["label"].lower() else o["code"])
        s += ". " + ("Any of: " if v["type"] == "multi" else "One of: ") + "; ".join(parts)
        if v["open"]:
            s += ". When none fits, choose other and give the paper's own term"
    return s


def iwa_list(path=IWA_FILE):
    """[{iwa_id, iwa_title, gwa_id, gwa_title}] from the O*NET reference (onet_iwa.csv)."""
    with path.open(encoding="utf-8") as f:
        return list(csv.DictReader(f))


def iwa_ids(path=IWA_FILE):
    return {r["iwa_id"] for r in iwa_list(path)}


def _val(c):
    return c.get("value") if isinstance(c, dict) else c


def term_mapping():
    """{(field, normalised term): code} from labeling/taxonomy/mapping.csv: the free terms proposed for `other` that an accepted
    amendment folded into a code."""
    if "mapping" not in _CACHE:
        out = {}
        if MAPPING.exists():
            with MAPPING.open(encoding="utf-8") as f:
                for r in csv.DictReader(f):
                    out[(r["field"], " ".join(str(r["term"]).split()).lower())] = r["code"]
        _CACHE["mapping"] = out
    return _CACHE["mapping"]


def mapped(field, cell):
    """A cell's code with the term mapping applied: `other` with a proposed term the mapping knows becomes that code; anything else
    is the cell's value as stored."""
    v = _val(cell)
    term = (cell.get("proposed") or "").strip() if isinstance(cell, dict) else ""
    if v == "other" and term:
        return term_mapping().get((field, " ".join(term.split()).lower()), v)
    return v


PEOPLE_TYPES = {"students", "crowdworkers_online_panel", "general_population", "professionals_in_domain", "professionals_out_of_domain", "recipients"}


def ai_alone_codes(population, control_type, ai_role):
    """The rule on the three codes: the participant type or the control type is ai_alone, or the AI's role is ai_only and the
    participant type is none of the coded kinds of people (blank, not applicable, a free-text entry such as "prediction
    market questions"). ai_only by itself is not enough: a person may have handed the task over."""
    return population == "ai_alone" or control_type == "ai_alone" or (ai_role == "ai_only" and population not in PEOPLE_TYPES)


def ai_alone_arm(arm):
    """An arm in which no person did the work (the user, 20 Nov 2026; the ai_only clause 30 Nov 2026). Such arms are left out
    of the with-versus-without-AI analysis: the headline rule, the dashboard and the pooled estimates compare people working
    with the AI against people working without it. One rule for all of them (ai_alone_codes): until 30 Nov 2026 the
    dashboard's copy had the ai_only clause and this one had not, so 12 units with an AI-only arm kept a headline."""
    return ai_alone_codes(mapped("sample_population_type", arm.get("sample_population_type")), _val(arm.get("control_type")), _val(arm.get("ai_role")))


def schema_hash():
    """A hash of fields, types and option codes, base and amendments included."""
    blob = json.dumps([(v["level"], v["field"], v["type"], v["ev"], v["open"], v["required"],
                        [o["code"] for o in (v["options"] or [])],
                        [c["name"] for c in (v["columns"] or [])]) for v in variables()], sort_keys=True)
    return hashlib.sha256(blob.encode()).hexdigest()[:10]


def changelog():
    """The accepted amendments by batch, for versions.md and the manuscript appendix."""
    out = []
    for a in load_amendments():
        out.append({"batch": a.get("batch"), "date": a.get("date"), "by": a.get("by"), "field": a.get("field"),
                    "action": a.get("action"), "code": a.get("code"), "label": a.get("label"),
                    "definition": a.get("definition"), "merged_from": a.get("merged_from") or [],
                    "term": a.get("term")})
    return out


def manuscript_rows():
    """[(level, label, content)] for the manuscript's variables table: categories for coded fields,
    a description otherwise. Model-filled and code-filled variables only; the human scores and the
    summary fields are described in the text."""
    out = []
    for v in variables():
        if v["filled"] in ("human", "summary") and v["level"] != "outcome" or v["field"] in ("exclusion_reason", "study_notes", "task_notes",
                                                                 "arm_notes", "result_notes", "source",
                                                                 "model_estimands", "model_estimates", "estimate"):
            continue
        if v["options"]:
            content = "; ".join(o["label"] for o in v["options"] if o["code"] != "other")
            if v["open"]:
                content += "; or the paper's own term"
        elif v["field"] == "iwa":
            content = "up to three of the 332 O*NET intermediate work activities"
        elif v["type"] in ("integer", "number"):
            content = "number"
        elif v["type"] == "list":
            content = "list"
        elif v["type"] == "boolean":
            content = "yes; no"
        else:
            content = "free text"
        out.append((v["level"], v["label"], content))
    return out


# ------------------------------------------------------------------ CLI

def refresh():
    """Copy the sheet's CSV export over base.csv and report what changed."""
    before = read_base() if BASE.exists() else {}
    shutil.copyfile(SHEET_CSV, BASE)
    after = read_base()
    for var in sorted(set(before) | set(after)):
        a = {d for d, _, _ in before.get(var, [])}
        b = {d for d, _, _ in after.get(var, [])}
        if a != b:
            print(f"{var}: +{sorted(b - a)} -{sorted(a - b)}")
        elif before.get(var) != after.get(var):
            print(f"{var}: definitions or notes changed")
    print(f"base.csv refreshed from {SHEET_CSV.name}; schema hash {schema_hash()}")


def main() -> int:
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--refresh", action="store_true", help="copy the sheet's CSV export over base.csv")
    ap.add_argument("--json", action="store_true", help="print the effective taxonomy as JSON")
    a = ap.parse_args()
    if a.refresh:
        refresh()
        return 0
    if a.json:
        print(json.dumps(variables(), indent=1, ensure_ascii=False))
        return 0
    for lvl in LEVELS:
        print(f"== {LEVEL_TITLE[lvl]}")
        for v in by_level(lvl):
            opts = v["options"]
            tail = (f" [{len(opts)} options" + (", open" if v["open"] else "") + "]") if opts else ""
            print(f"  {v['field']:<26} {v['type']:<8} ev={v['ev']:<5} {v['filled']:<7}{tail}")
    print(f"schema hash {schema_hash()}; amendments {len(load_amendments())}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
