#!/usr/bin/env python3
"""The three validation presets of the extraction stage (the user's design, 18 Nov 2026), written to
labeling/metalens_preset/ and validated with Metalens's preset_spec:

  genai-work-judgment          (i)  three panels: a · the study design, blind; b · the units as extracted (tasks, arms,
                                    outcomes, subgroups, horizons), each a block with one category, one verdict and a note
                                    (the user, 18 Nov 2026: "for units, category, verdict and note"); the model's category
                                    never shown, no numbers except a scale's own; c · the abstract's sentences with the
                                    unit each was matched to, no numbers. A notes field on every panel.
  genai-work-extraction-check  (ii) one table or figure of the paper, drawn at random among those the estimates cite: its
                                    transcription in the pane and one row per cited cell with its value as printed and the
                                    unit it was mapped to; the coder confirms value and mapping, adds what was missed, and
                                    can flag the paper for full review.
  genai-work-routed            (iii) everything flagged on a routed paper, grouped: the checks' codes per estimate, the
                                    criteria the record contradicts, the coders' flags; the coder resolves each.

Each preset is its own schema; none touches the taxonomy's variables (taxonomy.schema_hash() stays). Every preset carries
one entry `review` (cardinality one) whose "done" button is the paper's and whose fields hold the full-review flag.

    python3 -m scripts.extraction.validation_presets --preset        # write the three files and run the validator
"""
import argparse
import json
import sys
from pathlib import Path

if __package__ in (None, ""):
    sys.path.insert(0, str(Path(__file__).resolve().parents[2]))
    __package__ = "scripts.extraction"

from . import metalens as M  # noqa: E402
from . import taxonomy as T  # noqa: E402

VALIDATION_PRESET_VERSION = 5          # 5 (27 Nov 2026): the judgment preset's task type column and the labels of 26 Nov
PRESETS = {"judgment": "genai-work-judgment", "check": "genai-work-extraction-check", "routed": "genai-work-routed"}
WORKFLOW_OF = {v: k for k, v in PRESETS.items()}


def col(name, label, type_="string", **kw):
    d = {"name": name, "type": type_, "label": label}
    d.update({k: v for k, v in kw.items() if v is not None})
    return d


def enum_col(name, label, options, help_=None, allow_other=False):
    """An enum column; `options` either taxonomy option rows (with definitions as tooltips) or plain codes."""
    taxonomy_rows = bool(options) and isinstance(options[0], dict) and "code" in options[0]      # else ready-made {value, label} options
    opts = M.enum_options(options, drop_other=allow_other) if taxonomy_rows else list(options)
    d = col(name, label, "enum", options=opts, help=help_)
    if allow_other:
        d["allow_other"] = True
    return d


def verdict_col(options, help_="blank = as in the paper; set only what is wrong"):
    return enum_col("verdict", "Verdict", options, help_)


NOTE = col("note", "Note")
REF_MARK = " (reference arm)"       # on the head line of the reference arm's block (the boolean column it replaces, v3)
INDEX_MARK = "◆ "                   # before an outcome that is an index of other listed outcomes (validation_imports.composite_groups)
FINDING_CLASS = {"productivity_time": "performance", "productivity_quality": "performance", "skill_split": "performance",
                 "output_diversity": "performance", "performance_dispersion": "performance", "employment_hiring": "labour_market",
                 "wages_earnings": "labour_market", "labor_demand": "labour_market", "task_shift": "behaviour", "adoption_usage": "behaviour",
                 "secondary_outcome": "subjective"}   # the class a kind of finding implies; `other` implies none


def arm_head(a):
    """The first line of an arm's block: its label, the reference arm marked."""
    return f"{a.get('label') or a.get('arm_id')}" + (REF_MARK if a.get("is_reference") else "")


def outcome_head(o):
    """The first line of an outcome's block (without the index marker): the measure and its unit."""
    return f"{o.get('measure') or o.get('outcome_id')}" + (f" ({o.get('unit')})" if o.get("unit") else "")


def is_reference_row(r):
    return REF_MARK in str(r.get("arm") or "").split("\n")[0]


def arm_side(code):
    """An arm category split: ("ref", control_type) | ("ai", ai_role) | (None, the free term or None)."""
    code = str(code or "")
    for side in ("ref", "ai"):
        if code.startswith(side + ":"):
            return side, code[len(side) + 1:]
    return None, code or None


def arm_category_options():
    """One enum for every arm: the control types for the reference arm, the AI roles for a treatment arm."""
    out = [{**o, "value": f"ref:{o['value']}", "label": f"reference arm · {o['label']}"}
           for o in M.enum_options(T.option_rows("control_type", "arm"), drop_other=True)]
    out += [{**o, "value": f"ai:{o['value']}", "label": f"treatment arm · {o['label']}"}
            for o in M.enum_options(T.option_rows("ai_role", "arm"), drop_other=True) if o["value"] != "none"]
    return out


def outcome_category_options():
    """One enum for every outcome: the kind of finding, the class it implies in brackets."""
    nice = {"performance": "performance", "behaviour": "behaviour", "subjective": "subjective", "labour_market": "labour market"}
    return [{**o, "label": o["label"] + (f" [{nice[FINDING_CLASS[o['value']]]}]" if o["value"] in FINDING_CLASS else "")}
            for o in M.enum_options(T.option_rows("finding_type", "result"), drop_other=True)]
NOTES_FIELD = {"name": "notes", "type": "text", "label": "Notes", "evidence": "none",
               "help": "anything worth recording about this paper: a doubt, a rule you applied, a place to look at again"}
ITEMS_FIELD = {"name": "evidence_items", "type": "table", "label": "Evidence", "evidence": "none", "columns": json.loads(json.dumps(T.ITEM_COLUMNS))}
REVIEW_ENTRY = {"key": "review", "label": "Paper", "help": "one per paper; the done button and the full-review flag",
                "cardinality": "one", "id_field": "review_id", "title": "{review_id}", "evidence": "none",
                "fields": [{"name": "review_id", "type": "string", "label": "Review", "evidence": "none"},
                           {"name": "full_review", "type": "enum", "label": "Full review needed", "evidence": "none",
                            "options": [{"value": "no", "label": "no"}, {"value": "yes", "label": "yes"}],
                            "help": "yes when what you saw makes the whole extraction of this paper doubtful; say why"},
                           {"name": "full_review_why", "type": "string", "label": "Why", "evidence": "none"}]}


def design_fields():
    """The study-design fields of the taxonomy's design stage (the three screening cells first), as the main preset
    converts them; no confidence group (these presets carry none)."""
    out = []
    design = next(st for st in T.STAGES if st["id"] == "design")
    for name in design["fields"]:
        f = M._field(T.field(name, "study"))
        f.pop("confidence", None)
        out.append(f)
    return out


def base(workflow, title, tagline, description, paper_fields, stages):
    return {"format": 2, "id": PRESETS[workflow], "version": VALIDATION_PRESET_VERSION,
            "meta": {"title": f"{title} — v{VALIDATION_PRESET_VERSION}", "tagline": tagline,
                     "description": description + f" Taxonomy schema {T.schema_hash()}; codebook in labeling/codebook.md.",
                     "mode": "import", "hidden": False, "brands": ["metalens"]},
            "prompt": {"text": "", "params": {}},
            "paper": {"fields": paper_fields + [NOTES_FIELD, json.loads(json.dumps(ITEMS_FIELD))]},
            "entries": json.loads(json.dumps(REVIEW_ENTRY)),
            "display": {"entries": "cards", "paper_panel": "open",
                        "review": {"layout": "stages", "items": "evidence_items", "verify": "paper", "stages": stages}}}


def table(name, label, help_, columns):
    return {"name": name, "type": "table", "label": label, "help": help_, "evidence": "row", "columns": columns}


# ------------------------------------------------------------------ (i) judgment
def judgment_spec():
    task_label = T.option_rows("task_label", "task")
    # the task type first, then the label (team_notes/task_labels.md, 26 Nov 2026): a single task one label; a bundle or general work
    # the labels of its parts, the largest first, in the category column (separated by commas); an entry that is no task no label
    j_tasks = table("j_tasks", "Tasks", "the entries the extraction listed: the page tag opens the passage; give each its type, then its category",
                    [col("task", "Task", "text", help="the task, then what it was in one sentence (numbers masked)"),
                     enum_col("task_type", "Type", T.option_rows("entry_type", "task"), "single task, bundle of tasks or general work when the participants did a piece of work; else the kind of entry it is"),
                     enum_col("category", "Category", task_label, "a single task: the category its core activity falls in; a bundle or general work: the labels of its parts, the largest first, separated by commas; an entry that is no task: blank. Type the paper's own term when none fits", allow_other=True),
                     verdict_col(["ok", "split_or_merge", "unsure"], "blank or ok = an entry as the paper has it; split_or_merge = the paper has one where this lists two, or the reverse"),
                     NOTE])
    j_arms = table("j_arms", "Arms", "the conditions of each task; the reference arm (marked) is the one the others are compared with",
                   [col("arm", "Arm", "text", help="the condition, then what it got; the task it belongs to when the paper has several; the reference arm is marked"),
                    enum_col("category", "Category", arm_category_options(),
                             "reference arm: what the comparison is against; treatment arm: how the AI took part in the work; type the paper's own term when none fits", allow_other=True),
                    verdict_col(["ok", "not_an_arm", "wrong", "unsure"], "blank or ok = a condition as the paper has it; not_an_arm = a subgroup, a period or a benchmark, not a condition; wrong = the description does not fit"),
                    NOTE])
    j_outcomes = table("j_outcomes", "Outcomes", "the measures the tasks are scored on; give each its category (the kind of finding, its class in brackets). "
                       "◆ marks an index or composite that groups other listed measures: the index and its components are both listed, on purpose",
                       [col("outcome", "Outcome", "text", help="the measure and its unit, then how it was measured; ◆ an index of other listed measures, and which; the task when the paper has several"),
                        enum_col("category", "Category", outcome_category_options(),
                                 "the kind of finding the measure speaks to, with the class it implies [performance, behaviour, subjective, labour market]; type the paper's own term when none fits", allow_other=True),
                        verdict_col(["ok", "not_an_outcome", "wrong", "duplicate", "unsure"], "blank or ok = a measure the paper reports for a task; duplicate = the same measure listed twice (an index and its components are not duplicates)"),
                        NOTE])
    j_subgroups = table("j_subgroups", "Subgroups", "the subgroups the paper reports estimates for (the full sample is not listed)",
                        [col("subgroup", "Subgroup", "text"), verdict_col(["ok", "not_in_paper", "unsure"]), NOTE])
    j_horizons = table("j_horizons", "Horizons", "the horizons the paper reports estimates at (the post-treatment effect is not listed)",
                       [col("horizon", "Horizon", "text"), verdict_col(["ok", "not_in_paper", "unsure"]), NOTE])
    j_headlines = table("j_headlines", "Abstract sentences", "every sentence of the abstract, its numbers masked (#), with the unit the extraction matched it to spelled out: "
                        "the task, the arm and its reference, the outcome, the sample and the horizon (v4: one field each, after the user's third look)",
                        [col("sentence", "Sentence", "text", help="the sentence as the abstract has it (numbers masked); → no unit matched when the extraction tied it to no unit"),
                         col("task", "Task", help="the task the sentence was matched to"),
                         col("arms", "Arm vs reference", help="the treatment arm and the reference arm it is compared with"),
                         col("outcome", "Outcome", help="the measure"),
                         col("subgroup", "Sample", help="the subgroup the matched estimate is for, or the full sample"),
                         col("horizon", "Horizon", help="when the matched estimate is measured, or post-treatment"),
                         verdict_col(["unit_right", "unit_wrong", "claim_without_unit", "not_a_claim", "unsure"],
                                     "unit_right = the sentence is about this task, these arms, this outcome, sample and horizon; unit_wrong = about another; claim_without_unit = a result the paper reports that no listed unit covers; not_a_claim = background, method, implication"),
                         NOTE])
    for tbl, lead in ((j_tasks, "task"), (j_arms, "arm"), (j_outcomes, "outcome"), (j_subgroups, "subgroup"), (j_horizons, "horizon"), (j_headlines, "sentence")):
        tbl["display"], tbl["lead"] = "stacked", lead              # METALENS_REQUESTS.md §3; stripped by write_presets() until the engine knows the key
    stages = [
        {"id": "design", "label": "Study design", "paper_fields": [f["name"] for f in design_fields()] + ["notes"],
         "inline": [["period_start_year", "period_start_month"], ["period_end_year", "period_end_month"]],
         "evidence": "none",                                        # §1: no evidence pane on the blind stage
         "sections": [{"label": "Screening", "fields": ["screen_ai_treatment", "screen_work_outcome", "screen_design"]},   # §2: stacked sub-panels
                      {"label": "Design", "fields": ["scale", "research_design", "identification_strategy", "experimental_design", "unit_of_analysis", "data_source"]},
                      {"label": "Period and sample", "fields": ["period_start_year", "period_start_month", "period_end_year", "period_end_month", "sample_size"]},
                      {"label": "Setting", "fields": ["preregistered", "incentivized", "vendor_affiliated"]},
                      {"label": "Topic", "fields": ["focus_topic", "focus_topic_secondary", "focus_dimension"]},
                      {"label": "Notes", "fields": ["notes"]}],
         "help": "From the PDF alone — nothing is prefilled and nothing is highlighted on this panel. Decide the three screening "
                 "criteria first, then the design fields; a field the paper does not state stays empty. Use the marks tool (✎) to "
                 "keep the passages you relied on; write doubts in Notes."},
        {"id": "units", "label": "Units", "paper_fields": ["j_tasks", "j_arms", "j_outcomes", "j_subgroups", "j_horizons", "notes"],
         "help": "The units as the extraction listed them, without categories and without numbers. Each row's page tag opens the "
                 "passage it rests on. Confirm or reject each row (blank = as in the paper) and **give every task, arm and outcome its "
                 "category** — a task's kind of work; the comparison a reference arm stands for or the part the AI played in a treatment arm; "
                 "the kind of finding an outcome speaks to. ◆ marks an index that groups other listed outcomes. "
                 "Add a row (＋) for a task, arm, outcome, subgroup or horizon the paper has and the list lacks."},
        {"id": "headline", "label": "Headline", "paper_fields": ["j_headlines", "notes"], "fields": ["full_review", "full_review_why"],
         "help": "Each sentence of the abstract (numbers masked) with the unit the extraction matched it to, one line each: the task, "
                 "the arm and its reference, the outcome, the sample, the horizon. Say whether the sentence is about that unit. Then press "
                 "done; set *Full review needed* when the paper's extraction as a whole looks doubtful, and say why."}]
    return base("judgment", "GenAI at work — judgment", "Study design blind; the units as extracted, categorised by the coder; the abstract's claims against their units. No numbers.",
                "The judgment workflow of the validation: (a) the study design and the screening criteria from the PDF alone; (b) the tasks, arms, "
                "outcomes, subgroups and horizons as the extraction listed them, each confirmed and categorised by the coder without "
                "seeing the model's category; (c) the abstract's sentences against the units they were matched to. Two coders per paper, independently.",
                design_fields() + [j_tasks, j_arms, j_outcomes, j_subgroups, j_horizons, j_headlines], stages)


# ------------------------------------------------------------------ (ii) extraction check
def check_spec():
    x_exhibit = {"name": "x_exhibit", "type": "string", "label": "Exhibit", "evidence": "none", "help": "the table or figure drawn for this paper, its page, its panels and the number of cited cells"}
    x_cells = table("x_cells", "Cited cells", "one row per estimate read from this exhibit: the cell as printed and the unit it was mapped to",
                    [col("estimate_id", "Estimate"), col("panel", "Panel"), col("row_label", "Row"), col("column", "Column"),
                     col("value_as_printed", "Value as printed"), col("se_as_printed", "SE as printed"), col("arm_stats", "Arm statistics", help="n and mean of the reference and the treatment arm when the exhibit prints them"),
                     col("unit", "Unit", help="task · arm vs reference · outcome · subgroup · horizon"), col("role", "Role"),
                     enum_col("value_ok", "Value right?", ["yes", "no", "unsure"], "is the value (and SE) exactly what the exhibit prints in that cell?"),
                     enum_col("mapping_ok", "Mapping right?", ["yes", "no", "unsure"], "is this cell an estimate of that unit (those arms, that outcome, subgroup and horizon)?"),
                     NOTE])
    stages = [{"id": "cells", "label": "Cells", "paper_fields": ["x_exhibit", "x_cells", "notes"], "fields": ["full_review", "full_review_why"],
               "help": "One exhibit of this paper, drawn at random among those the extraction read estimates from; its transcription is in the "
                       "pane, its page tag opens it in the PDF. For every row: is the value exactly as printed, and is the cell an estimate of "
                       "the unit named? Add a row (＋) for a cell of this exhibit that estimates an AI-versus-reference contrast and is not "
                       "listed (leave its Estimate blank). Press done; set *Full review needed* when what you saw makes the paper's whole "
                       "extraction doubtful."}]
    return base("check", "GenAI at work — extraction check", "One exhibit per paper: the cells as printed against their units.",
                "The extraction-check workflow of the validation: for each paper one table or figure, drawn at random among those the "
                "estimates cite, with every cited cell as printed and the unit it was mapped to; the coder confirms value and mapping cell by "
                "cell, adds the cells the extraction missed, and can flag the paper for a full review.",
                [x_exhibit, x_cells], stages)


# ------------------------------------------------------------------ (iii) routed
def routed_spec():
    r_reasons = {"name": "r_reasons", "type": "text", "label": "Why this paper is here", "evidence": "none"}
    r_flags = table("r_flags", "Flags", "everything flagged on this paper, grouped by unit; resolve each row",
                    [col("group", "Unit"), col("estimate_id", "Estimate"),
                     enum_col("kind", "Kind", ["check_fail", "check_warn", "unstable", "criterion", "coder_flag"]),
                     col("code", "Code"), col("message", "What was flagged", "text"), col("source", "Source"), col("extracted", "Extracted value"),
                     enum_col("verdict", "Verdict", ["model_right", "corrected", "cannot_tell", "keep_paper", "exclude_paper", "not_applicable"],
                              "model_right = the extracted value stands; corrected = give the right value; cannot_tell = the paper does not settle it; "
                              "keep_paper / exclude_paper = for a criterion row, the decision on the paper; not_applicable = the flag does not apply"),
                     col("corrected_value", "Corrected value"), NOTE])
    r_flags["evidence"] = "none"                                   # a criterion row has no quote by nature; the estimate rows still carry their page tags
    stages = [{"id": "resolve", "label": "Resolve", "paper_fields": ["r_reasons", "r_flags", "notes"], "fields": ["full_review", "full_review_why"],
               "help": "This paper was routed for the reasons above. Each row is one flag: a check an estimate failed (its source and the "
                       "extracted value given), a cell the runs disagree on, a criterion the record contradicts, or a coder's flag. Open the "
                       "source in the PDF and give a verdict; for a corrected value, write it as printed. A criterion row takes keep_paper or "
                       "exclude_paper. Press done when every row has a verdict."}]
    return base("routed", "GenAI at work — routed", "Routed papers: every flag resolved by a coder.",
                "The routed workflow of the validation: the papers whose record contradicts an inclusion criterion, that a coder flagged for "
                "full review, or whose headline estimates the checks and the runs flag; every flag listed and resolved.",
                [r_reasons, r_flags], stages)


SPECS = {"judgment": judgment_spec, "check": check_spec, "routed": routed_spec}


EXTRA_STAGE_KEYS = ("evidence", "sections")      # the Metalens keys requested in labeling/metalens/METALENS_REQUESTS.md
EXTRA_TABLE_KEYS = ("display", "lead")


def strip_extras(spec):
    """The spec without the requested keys, for an engine whose validator does not know them yet."""
    spec = json.loads(json.dumps(spec))
    for st in spec["display"]["review"]["stages"]:
        for k in EXTRA_STAGE_KEYS:
            st.pop(k, None)
    for f in spec["paper"]["fields"]:
        for k in EXTRA_TABLE_KEYS:
            f.pop(k, None)
    return spec


def validator():
    try:
        sys.path.insert(0, M.METALENS_SRC)
        from paperlens import preset_spec as PS  # type: ignore
        return PS
    except ImportError:
        return None


def write_presets():
    """The three files; a spec is written with the requested Metalens keys when the engine's validator accepts them,
    without them otherwise (the fallback is said on the console)."""
    M.PRESET_DIR.mkdir(parents=True, exist_ok=True)
    PS = validator()
    out = {}
    for wf, fn in SPECS.items():
        spec = fn()
        if PS is not None:
            try:
                errs, _ = PS.validate(PS.normalize(json.loads(json.dumps(spec))))
            except PS.SpecError as ex:
                errs = [str(ex)]
            if errs and any(k in " ".join(errs) for k in EXTRA_STAGE_KEYS + EXTRA_TABLE_KEYS):
                print(f"   {PRESETS[wf]}: the engine's validator does not know the requested keys yet; written without them")
                spec = strip_extras(spec)
        path = M.PRESET_DIR / f"{PRESETS[wf]}.json"
        path.write_text(json.dumps(spec, indent=2, ensure_ascii=False) + "\n", encoding="utf-8")
        out[wf] = path
    return out


def validate(paths):
    try:
        sys.path.insert(0, M.METALENS_SRC)
        from paperlens import preset_spec as PS  # type: ignore
    except ImportError:
        print("   (Metalens's preset_spec not importable here; validate on the Metalens side)"); return None
    total = 0
    for wf, path in paths.items():
        try:
            errs, warns = PS.validate(PS.normalize(json.loads(path.read_text(encoding="utf-8"))))
        except PS.SpecError as ex:
            errs, warns = [str(ex)], []
        total += len(errs)
        print(f"   {path.name}: {len(errs)} errors, {len(warns)} warnings")
        for x in errs[:20]:
            print("   E", x)
        for x in warns[:10]:
            print("   W", x)
    return total


def main() -> int:
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--preset", action="store_true")
    a = ap.parse_args()
    if a.preset:
        paths = write_presets()
        for wf, p in paths.items():
            spec = json.loads(p.read_text(encoding="utf-8"))
            print(f"{PRESETS[wf]} v{VALIDATION_PRESET_VERSION}: {len(spec['paper']['fields'])} paper fields, {len(spec['display']['review']['stages'])} stage(s) -> {p.relative_to(M.ROOT)}")
        errs = validate(paths)
        return 1 if errs else 0
    ap.print_help(); return 0


if __name__ == "__main__":
    sys.exit(main())
