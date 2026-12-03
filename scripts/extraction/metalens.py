#!/usr/bin/env python3
"""Metalens files for the human review of the extraction.

    python3 -m scripts.extraction.metalens --preset                 # write the preset (format 2, mode import)
    python3 -m scripts.extraction.metalens --import [--ids FILE] [--blind | --evidence] [--force] [--out DIR]
    python3 -m scripts.extraction.metalens --validate [--ids FILE]  # check the import files with Metalens's validator

The preset `genai-work-extraction` (screening/abstract/metalens_preset/) declares the taxonomy
as Metalens fields: the study variables as paper fields, one entry per task with two children
(arms as cards, results as a table), confidence groups per level, tabs Results / Arms / Task
/ Complexity, the grid drawn one row per result. Its options come from the effective
taxonomy, so the preset version is bumped whenever the schema hash changes; open fields carry
allow_other, so a coder can type the paper's own term. In mode "import" the data is produced
outside Metalens (by extract.py), so the preset carries no prompt; the .prompt.md next to it
is the prompt for reading.

Import files: labeling/metalens/import/<rid>.json + <rid>.pdf, one per extracted
paper, in Metalens's result shape (paper_metadata, tasks[...], evidence[...], confidence). The
model's values are prefilled, every cell's evidence tagged with the reader's item it cites
(correction mode). With --evidence the items are shown and highlighted but no label is
prefilled and there is no task: the coder builds the record stage by stage. With --blind
nothing is shown at all. labeling/metalens/imported.csv records what was written and when;
a paper already listed is skipped unless --force, because re-importing a paper into a
reviewer's dataset deletes its history there.

The second preset, genai-work-extraction-evidence.json, is the same declaration with the
staged review layout (display.review layout "stages", Metalens branch stages-layout).
"""

import argparse
import csv
import json
import re
import os
import shutil
import sys
import time
from pathlib import Path

if __package__ in (None, ""):
    sys.path.insert(0, str(Path(__file__).resolve().parents[2]))
    __package__ = "scripts.extraction"

from ..screening.common import load_papers as load_pool  # noqa: E402   (the pool and the widened search's papers of a release)
from ..screening.fulltext_judge import FULLTEXT, load_text  # noqa: E402
from ..screening.fulltext_metalens import actual_page  # noqa: E402
from . import schema as S  # noqa: E402
from . import taxonomy as T  # noqa: E402
from .checks import FOUND_ALL as FOUND, normalize_date, value_of  # noqa: E402
from .extract import MODEL_DIR, load_model  # noqa: E402
from .summarize import load_summary  # noqa: E402

ROOT = T.ROOT
PRESET_ID = "genai-work-extraction"
PRESET_DIR = T.EXTRACTION / "metalens_preset"
PRESET_FILE = PRESET_DIR / f"{PRESET_ID}.json"
IMPORT = T.EXTRACTION / "metalens" / "import"
IMPORTED = T.EXTRACTION / "metalens" / "imported.csv"
from ..paths import PDF_DIR as PDF  # noqa: E402
PRESET_VERSION = 19         # the taxonomy-built presets (bumped with every change of the taxonomy schema or the preset; 18: the screening cells, the flags column, the labels and values presets). The extraction contract itself is Metalens's bundled v20 since 19 Nov 2026 (write_preset copies it)


def enum_options(rows, drop_other=False):
    """Taxonomy option rows as preset options: the code, a label in words, the definition as a tooltip. `drop_other`
    for an open field: the free term the coder types IS the other ("Other…")."""
    nice = lambda o: o["label"] if o["label"] != o["code"] else o["code"].replace("_", " ").capitalize()
    return [{"value": o["code"], "label": nice(o), **({"help": " ".join(o["definition"].split())} if o.get("definition") else {})}
            if isinstance(o, dict) else o for o in rows if not (drop_other and isinstance(o, dict) and o["code"] == "other")]


def _field(v):
    f = {"name": v["field"], "type": v["type"], "label": v["label"], "help": T.help_text(v["field"], v["level"], with_options=False)}
    # no `required` flags: Metalens would report a blind record's empty cells as "structural issues
    # in the model output"; which fields must be filled is checked by checks.py on the model side
    if v["options"]:
        f["options"] = enum_options(v["options"], drop_other=v["open"])
        if v["open"]:
            f["allow_other"] = True
    if v["columns"]:
        cols = []
        for c in v["columns"]:
            d = {"name": c["name"], "type": c.get("type", "string"), "label": c.get("label") or c["name"],
                 **{k: c[k] for k in ("help", "verbatim", "required") if c.get(k)}}
            opts = T.option_rows(c["options_from"], "result") if c.get("options_from") else c.get("options")
            if opts:                                                    # a column's codes, with their definitions as tooltips
                d["options"] = enum_options(opts)
            cols.append(d)
        f["columns"] = cols
    ev = v["ev"]
    if v["type"] == "table":
        f["evidence"] = "row" if ev == "row" else "none"
    else:
        f["evidence"] = ev if ev in ("value", "row", "none") else "none"
    if v["conf"]:
        f["confidence"] = v["conf"]
    return f


GROUP_HELP = {"design": "scale, research and identification design, data source, unit of analysis, sample size, period",
              "task": "what the task was, its category, occupation and work activities",
              "complexity": "the four descriptive fields the complexity scores are given from",
              "arm": "the conditions of the task: what the reference arm is, who the arm's people are, the tool and its role, what the arm got",
              "results": "the result rows: measure, subgroup, horizon, the numbers and their quotes"}
GROUP_SCOPE = {"design": "paper", "task": "entry", "complexity": "entry", "arm": "child", "results": "child"}
CHILD_OF = {"arm": "arms", "outcome": "outcomes", "result": "results"}


def review_stages(stage_ids=None):
    """display.review.stages for the Metalens stages layout, from taxonomy.STAGES: a stage names
    paper fields or entry fields and, under each unit, the children it carries (arms, outcomes,
    results); its rules (auto ids, the copy rule, accept_rows, match) name the children by key.
    `stage_ids`: the stages of one workflow (taxonomy.REVIEW_STAGES, LABELS_STAGES, VALUES_STAGES)."""
    ids = set(stage_ids or T.REVIEW_STAGES)
    out = []
    for st in T.STAGES:
        if st["id"] not in ids:
            continue
        d = {"id": st["id"], "label": st["label"]}          # the instruction stays in the codebook and the prompt, not on the panel
        if st["level"] == "study":
            d["paper_fields"] = list(st["fields"])
        else:
            d["fields"] = list(st["fields"])
        kids = [{"key": CHILD_OF[c["level"]], "fields": list(c["fields"])} for c in st.get("children") or []]
        if kids:
            d["children"] = kids
        if st.get("auto_id"):
            d["auto_id"] = json.loads(json.dumps(st["auto_id"]))
        if st.get("copy_from_sibling"):
            cs = dict(st["copy_from_sibling"]); cs["child"] = CHILD_OF[cs["child"]]; d["copy_from_sibling"] = cs
        if st.get("accept_rows"):
            ar = json.loads(json.dumps(st["accept_rows"])); ar["child"] = CHILD_OF[ar["child"]]; d["accept_rows"] = ar
        if st.get("link"):
            d["link"] = [dict(lk, child=CHILD_OF[lk["child"]]) for lk in st["link"]]
        if st.get("inline"):
            d["inline"] = [list(g) for g in st["inline"]]   # fields drawn on one line
        if st.get("match"):
            mt = json.loads(json.dumps(st["match"]))
            for col in mt["columns"].values():
                col["from"] = "entry" if col["from"] == "task" else CHILD_OF[col["from"]]
            d["match"] = mt
        out.append(d)
    return out


def build_spec():
    shown = lambda lvl: [v for v in T.by_level(lvl) if not v.get("hidden")]     # hidden: the model fills it, the coder never sees it
    paper = [_field(v) for v in shown("study")]
    task = [_field(v) for v in shown("task")]
    arms = [_field(v) for v in shown("arm")]
    outcomes = [_field(v) for v in shown("outcome")]
    results = [_field(v) for v in shown("result")]
    groups = [{"id": g, "label": g.capitalize(), "scope": GROUP_SCOPE[g], "help": GROUP_HELP[g]} for g in GROUP_HELP]
    task_fields = [v["field"] for v in T.by_level("task") if not v.get("hidden")]
    complexity_fields = [f for f, _ in T.SCORE]
    return {
        "format": 2, "id": PRESET_ID, "version": PRESET_VERSION,
        "meta": {
            "title": "GenAI at work — data extraction (Work experiments)",
            "tagline": "Study variables, tasks, arms and one result row per arm, measure, subgroup and horizon, "
                       "every number with its quote and page.",
            "description": "Human review of the data extraction for the systematic review of generative AI at "
                           "work. The model's record is prefilled with a quote behind every value (or empty, for "
                           "the blind validation sample); the coder checks each task, its arms and its result rows "
                           "against the highlighted passages, corrects cells, adds or deletes rows, scores the four "
                           "complexity dimensions blind, and verifies or flags each task. Category fields marked "
                           "open accept the paper's own term when no category fits. "
                           f"Taxonomy schema {T.schema_hash()}; codebook in labeling/codebook.md.",
            "mode": "import", "hidden": False, "brands": ["metalens"]},
        "prompt": {"text": "", "params": {}},
        "paper": {"fields": paper},
        "entries": {"key": "tasks", "label": "Task", "help": "one per distinct task the participants performed, "
                    "with its arms (the reference arm included) and its result rows",
                    "cardinality": "many", "id_field": "task_id", "title": "{task_id} · {task_name}",
                    "evidence": "row", "fields": task,
                    "children": [
                        {"key": "arms", "label": "Arm", "help": "one per condition of the task, the reference arm first",
                         "title": "{arm_id} · {arm_label}", "evidence": "row", "fields": arms},
                        {"key": "outcomes", "label": "Outcome", "help": "one per measure the task is scored on, the coder's list",
                         "title": "{outcome_id} · {outcome_finding}", "evidence": "row", "fields": outcomes},
                        {"key": "results", "label": "Result", "help": "one row per arm × measure × subgroup × horizon; "
                         "reference-arm rows carry n, mean, sd only", "evidence": "row", "fields": results}]},
        "confidence": {"levels": ["high", "medium", "low"], "notes": True, "groups": groups},
        "display": {
            "tabs": [
                {"id": "results", "label": "Results", "fields": ["results"]},
                {"id": "arms", "label": "Arms", "fields": ["arms"]},
                {"id": "outcomes", "label": "Outcomes", "fields": ["outcomes"]},
                {"id": "task", "label": "Task", "fields": [f for f in task_fields if f not in complexity_fields]},
                {"id": "complexity", "label": "Complexity", "fields": complexity_fields}],
            "entries": "cards", "grid_rows": "results", "triage": "low_confidence_first", "paper_panel": "open",
            "locate": {"results": {"anchor_fields": ["measure", "subgroup"]}}},
    }


def items_rows(p):
    """The reader's items as rows of the evidence_items table: the found ones, sections first."""
    rows = []
    for it in sorted((p or {}).get("items") or [], key=lambda it: (it.get("origin") in ("abstract", "front"), it["id"])):
        if it.get("check") not in FOUND:
            continue
        rows.append({"n": it["id"], "page": it.get("page"), "kind": it.get("kind") or "passage",
                     "text": (it.get("markdown") or it.get("text") or "") if it.get("kind") == "table" else (it.get("text") or ""),
                     "note": it.get("note") or None, "bears_on": list(it.get("bears_on") or [])})
    return rows


def bundled_preset():
    """Metalens's bundled copy of the extraction contract in the checkout METALENS_SRC names."""
    return Path(METALENS_SRC) / "paperlens" / "presets" / f"{PRESET_ID}.json"


def write_preset():
    """The extraction preset: since Metalens genai-work v4 (19 Nov 2026) the contract is the bundled file in the Metalens checkout
    (`paperlens/presets/genai-work-extraction.json`, v20: the taxonomy's fields plus the review fields the templates read), copied
    here unchanged — build_spec() knows only the taxonomy and would write v19 again. METALENS_SRC must point at a checkout that
    carries it (main after PR #78); the project's copy only drives the local validator, the datasets on metalens.tech use the
    schema the workflow pins. The staged, labels and values variants (retired workflows) are still built from the taxonomy."""
    PRESET_DIR.mkdir(parents=True, exist_ok=True)
    spec = build_spec()
    BUNDLED_PRESET = bundled_preset()
    if BUNDLED_PRESET.exists():
        bundled = json.loads(BUNDLED_PRESET.read_text(encoding="utf-8"))
        if bundled.get("id") == PRESET_ID and (bundled.get("version") or 0) > PRESET_VERSION:   # the bundled contract succeeds the taxonomy-built v19
            shutil.copyfile(BUNDLED_PRESET, PRESET_FILE)
            spec_out = bundled
        else:
            raise SystemExit(f"{BUNDLED_PRESET} is {bundled.get('id')} v{bundled.get('version')}: not the extraction contract v{PRESET_VERSION} or later")
    else:                                                       # a checkout without it: keep the project's copy, build the variants
        print(f"   no bundled {PRESET_ID}.json under METALENS_SRC={METALENS_SRC} (a checkout of Metalens main after PR #78): "
              f"{PRESET_FILE.relative_to(ROOT)} stays as it is")
        spec_out = json.loads(PRESET_FILE.read_text(encoding="utf-8"))
    prompt_md = S.PROMPT_FILE.read_text(encoding="utf-8") if S.PROMPT_FILE.exists() else S.system_prompt()
    note = "<!-- the extraction runs outside Metalens (scripts/extraction/extract.py); this is its prompt, for reading -->\n\n"
    (PRESET_DIR / f"{PRESET_ID}.prompt.md").write_text(note + prompt_md, encoding="utf-8")
    # the same preset with the staged, evidence-first review layout (Metalens branch stages-layout):
    # the record is built stage by stage (taxonomy.STAGES), each stage opening with its instruction
    # and the reader's items that bear on its fields. The items are a TABLE on the paper — one row
    # per item, its text flagged verbatim so public copies cut it.
    ev = json.loads(json.dumps(spec))
    ev["id"] = f"{PRESET_ID}-evidence"
    ev["meta"]["title"] = f"{spec['meta']['title']} — staged review v{PRESET_VERSION}"   # the version in the title: a coder's account keeps one copy per version
    ev["display"]["review"] = {"layout": "stages", "items": "evidence_items", "stages": review_stages(),
                               "verify": "paper"}       # the coder builds the entries: no per-entry verdict, one "done" per paper
    (PRESET_DIR / f"{PRESET_ID}-evidence.json").write_text(json.dumps(ev, indent=2, ensure_ascii=False) + "\n", encoding="utf-8")
    (PRESET_DIR / f"{PRESET_ID}-evidence.prompt.md").write_text(note + prompt_md, encoding="utf-8")
    # the two validation workflows (17 Nov 2026): labels = the coder's structure and labels, blind, then the
    # alignment with the model's estimands; values = the model's structure of the sampled units, one stage: the
    # coder verifies every estimate against its cell (the estimands table stays out of sight, it only names the
    # outcome an accepted row gets)
    for variant, stages_, desc in (("labels", T.LABELS_STAGES, LABELS_DESC), ("values", T.VALUES_STAGES, VALUES_DESC)):
        v = json.loads(json.dumps(spec))
        v["id"] = f"{PRESET_ID}-{variant}"
        v["meta"]["title"] = f"{spec['meta']['title']} — {variant}"          # the engine's label appends the version itself
        v["meta"]["description"] = desc + f" Taxonomy schema {T.schema_hash()}; codebook in labeling/codebook.md."
        v["display"]["review"] = {"layout": "stages", "items": "evidence_items", "stages": review_stages(stages_), "verify": "paper"}
        (PRESET_DIR / f"{PRESET_ID}-{variant}.json").write_text(json.dumps(v, indent=2, ensure_ascii=False) + "\n", encoding="utf-8")
    return spec_out


LABELS_DESC = ("The labels workflow of the validation: the coder decides the three screening criteria and builds the paper's record "
               "from the evidence alone (study design, the tasks with their arms and outcomes, the labels of each), without the model's "
               "values, then matches the model's list of estimands to their own units. Two coders per paper, independently.")
VALUES_DESC = ("The values workflow of the validation: for a random sample of result units the model's structure is given; the coder "
               "verifies every estimate the model read against the cell it cites, accepting it as a row or marking it wrong, duplicate "
               "or not an estimate, and adds any estimate the paper reports for the unit that the model missed. Two coders per unit.")


# ------------------------------------------------------------------ the checks before import (layer A)

GATE_CODES = {"source_exhibit_unknown", "estimate_unknown_estimand", "task_count_differs", "duplicate_task_id", "duplicate_arm_id",
              "arm_unknown", "vs_arm_unknown"}            # an import no coder can work with: an estimate without an estimand, an unknown arm
FLAG_CODES = {"number_not_in_quote", "source_cell_mismatch", "se_differs_from_table", "effect_reported_mismatch", "duplicate_source_cell",
              "duplicate_estimate", "duplicate_numbers_across_estimands", "ci_se_inconsistent", "p_se_inconsistent", "stars_se_inconsistent",
              "t_se_inconsistent", "p_ci_inconsistent", "n_obs_differs_from_table", "number_not_in_source_row", "quote_not_found",
              "cell_text_mismatch", "sign_disagrees", "sign_vs_text", "ci_reversed", "effect_outside_ci", "p_out_of_range", "n_obs_below_n",
              "se_nonpositive", "sd_negative", "n_nonpositive", "ratio_nonpositive", "percent_below_minus_100", "percent_as_proportion",
              "percent_vs_means", "effect_vs_means", "implausible_smd", "implausible_g", "grim_inconsistent",
              "sd_looks_like_se", "sd_below_se", "se_vs_sd_inconsistent", "pm_unlabelled", "sd_from_se_parentheses", "se_from_sd_parentheses"
              }                                           # what the coder of the values workflow should check first (checks.py, pass_checks.py)
IMPORT_BLOCKED = T.EXTRACTION / "metalens" / "import_blocked.csv"
UNSTABLE_CELLS = T.EXTRACTION / "metalens" / "unstable_cells.csv"


def unusable(sp):
    """The gate codes present in a split record (empty when the import is usable)."""
    return sorted({i["code"] for i in sp["record"].get("issues") or [] if i["code"] in GATE_CODES})


def estimate_issues(sp):
    """[(estimate_id, code, severity, message, field)]: every stored issue that addresses one estimate, whether by its record
    row (tasks[i].results[j][.field]) or by its id (estimates[<id>], the pass checks); paper-level issues are not listed."""
    rec = sp["record"]["record"]; by_path = {}
    for i, t in enumerate(rec.get("tasks") or []):
        for j, r in enumerate(t.get("results") or []):
            by_path[f"tasks[{i}].results[{j}]"] = r
    known = {r.get("estimate") or r.get("estimate_id") for r in by_path.values()}
    out = []
    for iss in sp["record"].get("issues") or []:
        path = iss.get("path") or ""
        m = re.match(r"(tasks\[\d+\]\.results\[\d+\])(?:\.([A-Za-z_]+))?", path)
        if m:
            r = by_path.get(m.group(1)); eid = r and (r.get("estimate") or r.get("estimate_id")); field = m.group(2)
        else:                                              # the pass checks address the estimate by its id: estimates[<id>]
            m = re.match(r"estimates\[([^\]]+)\]", path); eid = m.group(1) if m else None; field = None
        if eid and eid in known:
            out.append((eid, iss.get("code"), iss.get("severity"), iss.get("message"), field))
    return out


def estimate_flags(sp):
    """{estimate_id: 'code; code; unstable: f, g'}: the checks each of the model's estimates failed, from the stored issues
    (paths tasks[i].results[j]…) and the rows' runs across chains; blank rows carry nothing."""
    rec = sp["record"]["record"]; by_path = {}
    for i, t in enumerate(rec.get("tasks") or []):
        for j, r in enumerate(t.get("results") or []):
            by_path[f"tasks[{i}].results[{j}]"] = r
    out = {}
    for eid, code, sev, msg, field in estimate_issues(sp):
        if code in FLAG_CODES:
            out.setdefault(eid, set()).add(code.replace("_", " "))
    for r in by_path.values():
        alt = ((r.get("_runs") or {}).get("alt") or {}); eid = r.get("estimate") or r.get("estimate_id")
        if eid and alt:
            out.setdefault(eid, set()).add("unstable: " + ", ".join(sorted(alt)))
    return {k: "; ".join(sorted(v)) for k, v in out.items()}


def unstable_cells(sp):
    """[(level, path, field, readings)]: design, task and arm cells with alternative readings across runs. Never shown to a
    coder (it would hint the model's candidates); kept for the evaluation (UNSTABLE_CELLS)."""
    rec = sp["record"]["record"]; rows = []
    def take(node, level, path):
        for f, alts in ((node.get("_runs") or {}).get("alt") or {}).items():
            rows.append((level, path, f, json.dumps(alts, ensure_ascii=False)))
    take(rec.get("study") or {}, "study", "study")
    for i, t in enumerate(rec.get("tasks") or []):
        take(t, "task", f"tasks[{i}]")
        for j, a in enumerate(t.get("arms") or []):
            take(a, "arm", f"tasks[{i}].arms[{j}]")
    return rows


def blind_leak(obj):
    """What a labels import would show of the model: study values, tasks, estimates, or a note carrying a value. Empty when blind."""
    meta = obj["paper_metadata"]; bad = []
    study_fields = {v["field"] for v in T.by_level("study")}                 # the bibliographic fields (title, doi, year …) are the paper's, not the model's
    for f, v in meta.items():
        if f not in study_fields or f in ("evidence_items", "model_estimands", "model_estimates", "confidence"):
            continue
        if v not in (None, [], ""):
            bad.append(f"study field {f}")
    if obj.get("tasks"):
        bad.append("tasks prefilled")
    if meta.get("model_estimates"):
        bad.append("model_estimates present")
    bad += [f"item note carries a value: {it['note'][:40]}" for it in meta.get("evidence_items") or []
            if it.get("note") and re.search(r"\s=\s", it["note"])]           # "field = value" notes; the estimand statements are the match stage's own table
    return bad


# ------------------------------------------------------------------ import files

def _plain(cell):
    return value_of(cell)


def _runs_note(node):
    """What the judge runs disagreed on, for the coder: 'runs: returned by 1 of 3; mean: 0.52 (2) | 0.54 (1)'."""
    rn = (node or {}).get("_runs") or {}
    parts = []
    if rn.get("of") and rn.get("found", 0) < rn["of"]:
        parts.append(f"returned by {rn['found']} of {rn['of']} runs")
    for f, alts in (rn.get("alt") or {}).items():
        parts.append(f"{f}: " + " | ".join(f"{json.dumps(v, ensure_ascii=False)} ({k})" for v, k in alts))
    return "runs: " + "; ".join(parts) if parts else ""


def _conf(node):
    out = {}
    note = _runs_note(node)
    for g, c in ((node or {}).get("confidence") or {}).items():
        notes = (c or {}).get("notes") or ""
        out[g] = {"level": (c or {}).get("level") or "medium", "notes": f"{notes}  ·  {note}".strip(" ·") if note else notes}
    return out


def _with_runs(row, node, field):
    """The unit's notes field prefixed with the run note, so the disagreement is on the card itself."""
    note = _runs_note(node)
    if note:
        row[field] = f"[{note}] {row.get(field) or ''}".strip()


def _other(cell, v):
    """A coder sees the proposed term in place of `other` (allow_other lets the value stand): an
    enum shows 'other: term'; a multi list carries the term itself as one of its values."""
    val = value_of(cell)
    term = (cell.get("proposed") or "").strip() if isinstance(cell, dict) else ""
    if v["open"] and term and v["type"] == "enum" and val == "other":
        code = T.mapped(v["field"], cell)                     # a term an accepted amendment folded into a code (taxonomy/mapping.csv)
        return code if code != "other" else "other: " + term
    if v["open"] and term and v["type"] == "multi" and isinstance(val, list) and "other" in val:
        return [term if x == "other" else x for x in val]
    return val


def exhibit_key(s):
    """'Fig. 1, panel A' / 'Figure 1' -> 'fig 1'; 'Table A1.' -> 'table a1': the exhibit an estimate or estimand cites, as a key."""
    s = re.sub(r"\s+", " ", str(s or "").split(",")[0].strip().lower()).rstrip(".")
    s = re.sub(r"^(figure|fig\.?)\s*", "fig ", s)
    s = re.sub(r"^(table|tab\.?)\s*", "table ", s)
    m = re.match(r"^(fig|table) ([a-z]?\d+[a-z]?)", s)
    return f"{m.group(1)} {m.group(2)}" if m else s


def exhibit_item(x, which):
    """A transcribed table or figure as an evidence item of kind "table": its caption and panels as markdown (the pane renders
    it), the caption as what locates it in the PDF, the count of cells or numbers found on the page as the note."""
    if which == "tables":
        md = "\n\n".join(((f"**Panel {p['panel']}**\n\n" if p.get("panel") else "") + (p.get("markdown") or "")) for p in x.get("panels") or [])
        text = f"**{x.get('id')}. {x.get('caption')}**\n\n{md}" + (f"\n\n*{x['notes']}*" if x.get("notes") else "")
        note = f"{x.get('id')}: {x.get('cells_found')}/{x.get('cells_checked')} cells found on the page"
    else:
        nums = "\n".join(f"- {n.get('label')}: {n.get('value')}" for n in x.get("numbers") or [])
        text = f"**{x.get('id')}. {x.get('caption')}**\n\n{x.get('note') or ''}\n\n{nums}"
        note = f"{x.get('id')}: {x.get('numbers_found')}/{x.get('numbers_checked')} numbers found on the page"
    return {"kind": "table", "page": int(x.get("page") or 0), "text": text, "note": note, "locate": x.get("caption") or x.get("id"),
            "owner": ("exhibit", exhibit_key(x.get("id"))), "short": x.get("id")}


def split_items(sp, stage_ids=None, units=None, terse=False):
    """The evidence items of a split import: the exhibits (tables, figures with their numbers,
    the sentences that state numbers) and the sentences the passes rest on, each tagged with
    the fields of the stage it serves, so the staged view lists it there. Item notes name the
    KIND of item, never a value of the model's: the coder stays blind. `stage_ids`: the workflow's stages.
    `units` (the values workflow): only what bears on the sampled units, (task_id, outcome_id) pairs — the
    sentences that name their tasks, arms, outcomes and estimands, and the exhibits and sentences their
    estimates cite; nothing else of the paper. `terse` (both workflows): the item's text is its kind
    ("names a condition", "check: states a year", "Table 1"), so the pane lists pointers and the sentence
    itself only locates the highlight in the PDF (the user's asks, 17 Nov 2026)."""
    from ..textnorm import norm
    items, seen = [], {}

    def add(kind, page, text, note, bears_on, locate=None, owner=None, soft_note=False, short=None):
        key = norm(text or "")[:120]
        if not key:
            return
        if key in seen:
            it = items[seen[key]]
            it["bears_on"] = sorted(set(it["bears_on"]) | set(bears_on))
            if owner:
                it["_owners"].add(owner)
            if it.get("_soft") and not soft_note:   # a sentence first listed as a number, then cited by a cell: the neutral kind wins
                it["note"], it["_soft"] = note, False
            return
        seen[key] = len(items)
        items.append({"n": len(items) + 1, "page": int(page or 0), "kind": kind, "text": text, "note": note,
                      "bears_on": sorted(set(bears_on)), "locate": locate or text, "_owners": {owner} if owner else set(), "_soft": soft_note,
                      "_short": short})
    ex, es, rec = sp["exhibits"], sp["estimands"], sp["record"]["record"]
    for tb in ex.get("tables") or []:
        it = exhibit_item(tb, "tables")
        add("table", it["page"], it["text"], it["note"], ["model_estimates"], locate=it["locate"], owner=it["owner"], short=it["short"])
    for fg in ex.get("figures") or []:
        it = exhibit_item(fg, "figures")
        add("table", it["page"], it["text"], it["note"], ["model_estimates"], locate=it["locate"], owner=it["owner"], short=it["short"])
    for tn in ex.get("text_numbers") or []:
        if tn.get("check") in FOUND:
            add("passage", tn.get("page"), tn.get("quote"), tn.get("about"), ["model_estimates"], owner=("quote", norm(tn.get("quote") or "")[:120]), soft_note=True)
    for t in es.get("tasks") or []:
        if t.get("check") in FOUND:
            add("passage", t.get("page"), t.get("quote"), "names a piece of work", ["task_name"], owner=("task", str(t.get("task_id"))))
    for a in es.get("arms") or []:
        if a.get("check") in FOUND:
            add("passage", a.get("page"), a.get("quote"), "names a condition", ["arm_label", "arm_description"], owner=("arm", str(a.get("arm_id"))))
        if a.get("n_quote") and a.get("n_check") in FOUND:
            add("passage", a.get("n_page"), a.get("n_quote"), "states a condition's size", ["n_arm", "sample_size"], owner=("arm", str(a.get("arm_id"))))
    for o in es.get("outcomes") or []:
        if o.get("check") in FOUND:
            add("passage", o.get("page"), o.get("quote"), "names an outcome", ["outcome_name", "outcome_finding"], owner=("outcome", str(o.get("outcome_id"))))
    for e2 in es.get("estimands") or []:
        if e2.get("check") in FOUND:
            add("passage", e2.get("page"), e2.get("quote"), f"{e2['estimand_id']}: {e2['statement']}", ["model_estimands"], owner=("estimand", e2["estimand_id"]))

    def cells_of(obj, level):
        for v in T.by_level(level):
            c = obj.get(v["field"])
            if isinstance(c, dict) and c.get("quote") and c.get("_check") in FOUND and not v.get("hidden"):
                add("passage", c.get("page"), c["quote"], f"bears on {v['label'].lower()}", [v["field"]], owner=("cell", v["field"]))
    cells_of(rec.get("study") or {}, "study")
    for t in rec.get("tasks") or []:
        cells_of(t, "task")
        for a in t.get("arms") or []:
            cells_of(a, "arm")
    # the deterministic sentence detectors (scripts/extraction/sentences.py): years, preregistration, sample
    # sizes, design words, incentives, AI tool names, no-AI conditions, vendor lines — the paper's own
    # sentences, each tagged with the kind of sentence it is, beside the model's quotes
    shown = T.review_fields(stage_ids)
    from .sentences import checks as sentence_checks
    for page, text, note, fields in sentence_checks(sp["record"].get("record_id"), shown):
        add("passage", page, text, note, fields, owner=("check", note))
    # only the items bearing on a field of the workflow's stages
    items = [it for it in items if set(it["bears_on"]) & shown]
    if units is not None:                    # the values workflow: only what bears on the sampled units
        unit_of = lambda x: (str(x.get("task_id")), str(x.get("outcome_id")))
        kept_e = {x["estimand_id"] for x in es.get("estimands") or [] if unit_of(x) in units}
        kept_t = {u[0] for u in units}
        kept_o = {u[1] for u in units}
        kept_a = {str(a.get("arm_id")) for a in es.get("arms") or [] if {str(t) for t in a.get("task_ids") or []} & kept_t}
        exh, quotes = set(), set()
        for x in es.get("estimands") or []:
            if x["estimand_id"] in kept_e:
                exh |= {exhibit_key(z) for z in x.get("exhibits") or []}
        for t in rec.get("tasks") or []:
            for r in t.get("results") or []:
                if r.get("estimand_id") not in kept_e:
                    continue
                if r.get("source"):
                    exh.add(exhibit_key(r["source"]))
                parts = r.get("_quote_parts") or [(r.get("effect_quote"), None), (r.get("stats_quote"), None)]
                quotes |= {norm(q)[:120] for q, _pg in parts if q}
        keep = ({("estimand", e) for e in kept_e} | {("task", t) for t in kept_t} | {("arm", a) for a in kept_a} | {("outcome", o) for o in kept_o}
                | {("exhibit", x) for x in exh} | {("quote", q) for q in quotes})
        items = [it for it in items if it["_owners"] & keep]
    if terse:                                # both workflows: pointers in the pane, the highlight in the PDF (the user, 17 Nov 2026)
        for it in items:
            it["text"] = it.get("_short") or it["note"] or it["kind"]
    for k, it in enumerate(items):
        it["n"] = k + 1
        it.pop("_owners", None); it.pop("_soft", None); it.pop("_short", None)
    return items


def units_from_file(path, rid):
    """The sampled units of a paper from a units file (record_id, task_id, outcome_id[, sampled]): a unit is a task x outcome,
    every subgroup and horizon of it included (the user, 17 Nov 2026)."""
    import csv
    with Path(path).open(encoding="utf-8") as fh:
        return {(r["task_id"], r["outcome_id"]) for r in csv.DictReader(fh)
                if r.get("record_id") == rid and r.get("task_id") and str(r.get("sampled", "1")) in ("1", "True", "true")}


def values_tasks(es, task_ids=None, outcome_ids=None):
    """The entries of a values import: the model's tasks (those of the sampled units), each with its arms and the sampled
    outcomes (every outcome of the task when `outcome_ids` is None), ids and labels filled, every other field empty; the
    coder verifies the estimates.
    Returns (tasks, quotes): the quotes of the prefilled units as (quote, page, path, source) for the evidence rows."""
    empty = lambda level: {v["field"]: ([] if v["type"] == "table" else None) for v in T.by_level(level) if not v.get("hidden")}
    outs = {o["outcome_id"]: o for o in es.get("outcomes") or []}
    finding_codes = {o["code"] for o in (T.field("outcome_finding", "outcome")["options"] or [])}
    tasks, quotes = [], []
    for t in es.get("tasks") or []:
        if task_ids is not None and t["task_id"] not in task_ids:
            continue
        i = len(tasks); at = f"tasks[{i}]"
        out = empty("task"); out.update({"task_id": t["task_id"], "task_name": t.get("name")})
        out["confidence"] = {"task": {"level": "medium", "notes": "the model's structure, given"}, "complexity": {"level": "low", "notes": "not scored"}}
        if t.get("check") in FOUND and t.get("quote"):
            quotes += [(t["quote"], t.get("page"), at, "task"), (t["quote"], t.get("page"), f"{at}.task_name", "task")]
        arms = []
        for a in es.get("arms") or []:
            if t["task_id"] not in (a.get("task_ids") or []):
                continue
            j = len(arms); aat = f"{at}.arms[{j}]"
            row = empty("arm"); row.update({"arm_id": a["arm_id"], "arm_label": a.get("label"), "is_baseline": bool(a.get("is_reference")),
                                           "control_type": a.get("control_type") if a.get("is_reference") else None})
            row["confidence"] = {"arm": {"level": "medium", "notes": "the model's structure, given"}}
            if a.get("check") in FOUND and a.get("quote"):
                quotes += [(a["quote"], a.get("page"), aat, "arm")] + [(a["quote"], a.get("page"), f"{aat}.{f}", "arm") for f in ("arm_label", "is_baseline", "control_type") if row.get(f) is not None]
            arms.append(row)
        oids = {x["outcome_id"] for x in es.get("estimands") or [] if x["task_id"] == t["task_id"] and (outcome_ids is None or x["outcome_id"] in outcome_ids)}
        outcomes = []
        for oid in sorted(oids):
            o = outs.get(oid) or {}; k = len(outcomes); oat = f"{at}.outcomes[{k}]"
            row = empty("outcome"); row.update({"outcome_id": oid, "outcome_finding": o.get("finding_type") if o.get("finding_type") in finding_codes else None})
            if o.get("check") in FOUND and o.get("quote"):
                quotes += [(o["quote"], o.get("page"), oat, "outcome")] + [(o["quote"], o.get("page"), f"{oat}.{f}", "outcome") for f in ("outcome_id", "outcome_finding") if row.get(f) is not None]
            outcomes.append(row)
        out["arms"], out["outcomes"], out["results"] = arms, outcomes, []
        tasks.append(out)
    return tasks, quotes


def frame_units(rid):
    """The sampled units of a paper in the validation frame: {(task_id, outcome_id)}."""
    f = T.EXTRACTION / "sampling_frame.csv"
    if not f.exists():
        return set()
    import csv
    with f.open(encoding="utf-8") as fh:
        return {(r["task_id"], r["outcome_id"]) for r in csv.DictReader(fh) if r.get("record_id") == rid and r.get("task_id") and str(r.get("sampled")) == "1"}


def import_file(m, e, pages, summary=None, blind=False, evidence_only=False, split=None, parts=None, only_units=None,
                stage_ids=None, workflow=None, flags=None):
    """parts: the split folder (load_split) when `m` is a four-pass record imported ASSISTED — its
    result rows quote several passages (`_quote_parts`), each becomes an evidence row with the
    exhibit as its source, and the tasks' outcomes come along with their quotes.
    blind: nothing of the model and no evidence; evidence_only: the reader's items (passages
    and tables) shown and highlighted, no label prefilled and no task; split: the four-pass
    extraction (scripts/extraction/split.py) — no task and no label either, the exhibits and the
    passes' sentences as the items, the model's estimands and estimates in their paper tables
    for the alignment and results stages; else the model's record with every cell's evidence
    tagged with the item it cites. In every mode the items sit in the paper-level table
    `evidence_items` (empty when blind) and each found item has one evidence row of its own,
    so the stages layout can list it with a jump into the PDF."""
    from .merge import peer_reviewed
    from .passages import load_passages
    rec = m["record"]
    study = rec.get("study") or {}
    evidence = []
    p = None if blind else load_passages(m["record_id"])
    items = {it["id"]: it for it in (p or {}).get("items") or [] if it.get("check") in FOUND}

    def ev(snippet, page, path, source="quote"):
        if snippet and str(snippet).strip():
            evidence.append({"snippet": " ".join(str(snippet).split()), "page": actual_page(snippet, int(page or 0), pages),
                             "source": source, "field": path})

    def tag(it):
        return f"item {it['id']} ({it.get('kind') or 'passage'})"

    def ev_items(ids, path, fallback=None):
        """One evidence row per cited item at `path`; the cell's own quote when no item is cited."""
        hit = False
        for k in ids or []:
            it = items.get(k)
            if it:
                ev(it.get("text"), it.get("page"), path, tag(it))
                hit = True
        if not hit and fallback and fallback.get("quote"):
            ev(fallback["quote"], fallback.get("page"), path)

    def ev_cell(cell, path):
        if isinstance(cell, dict):
            ev_items(cell.get("items"), path, fallback=cell)

    year = (e.get("date") or "")[:4]
    meta = {"title": e.get("title") or m.get("title"), "doi": e.get("doi"), "year": int(year) if year.isdigit() else None,
            "authors": e.get("authors") or [], "journal": e.get("venue")}
    study_groups = S.groups("study")
    task_groups = S.groups("task")
    if split:
        note = {"level": "medium", "notes": "the structure is yours: tasks, arms and outcomes from the evidence"}
        for v in T.by_level("study"):
            meta[v["field"]] = [] if v["type"] == "table" else None
        meta["confidence"] = {g: dict(note) for g in study_groups}
        sitems = split_items(split, stage_ids, units=only_units if workflow == "values" else None, terse=workflow in ("labels", "values"))
        meta["evidence_items"] = [{k: it[k] for k in ("n", "page", "kind", "text", "note", "bears_on")} for it in sitems]
        for it in sitems:
            ev(it["locate"], it["page"], "paper_metadata.evidence_items", f"item {it['n']} ({it['kind']})")
        es, rec2 = split["estimands"], split["record"]["record"]
        outs = {o["outcome_id"]: o for o in es.get("outcomes") or []}
        keep = None                                                   # --frame: only the sampled units' estimands and estimates are shown
        if only_units is not None:
            unit_of = lambda x: (str(x.get("task_id")), str(x.get("outcome_id")))
            keep = {x["estimand_id"] for x in es.get("estimands") or [] if unit_of(x) in only_units}
            tasks_in = sorted({u[0] for u in only_units})
            for g in meta["confidence"]:
                meta["confidence"][g]["notes"] = (f"validation sample: define every unit of task(s) {', '.join(tasks_in)} and label them; "
                                                  "the model's estimands and estimates listed are those of the sampled units only")
        rows = []
        for e2 in es.get("estimands") or []:
            if keep is not None and e2["estimand_id"] not in keep:
                continue
            k = len(rows)
            rows.append({"estimand_id": e2["estimand_id"], "task": e2["task_id"], "arm": e2["arm_id"], "vs_arm": e2["vs_arm_id"],
                         "outcome": (outs.get(e2["outcome_id"]) or {}).get("measure") or e2["outcome_id"], "subgroup": e2.get("subgroup"),
                         "horizon": e2.get("horizon"), "exhibits": ", ".join(e2.get("exhibits") or []) or None,
                         "match": "matched" if workflow == "values" else None,   # values: the structure is the model's; the table is not shown, it only names the outcome an accepted row gets
                         "coder_task": e2["task_id"] if workflow == "values" else None,
                         "coder_arm": e2["arm_id"] if workflow == "values" else None,
                         "coder_outcome": e2["outcome_id"] if workflow == "values" else None, "note": None})
            if e2.get("check") in FOUND:
                ev(e2["quote"], e2["page"], f"paper_metadata.model_estimands[{k}]", "estimand")
        meta["model_estimands"] = rows
        rows = []
        cols = {c["name"] for c in T.field("model_estimates", "study")["columns"]}
        for t in rec2.get("tasks") or []:
            for r in t.get("results") or []:
                if keep is not None and r.get("estimand_id") not in keep:
                    continue
                row = {"task": t.get("task_id")}
                for v in T.by_level("result"):
                    if v["field"] in cols:
                        row[v["field"]] = _other(r.get(v["field"]), v)
                row.update({"estimate_id": r.get("estimate_id"), "estimand_id": r.get("estimand_id"), "role": r.get("role"),
                            "is_main": bool(r.get("is_main")), "flags": (flags or {}).get(r.get("estimate_id") or r.get("estimate")),
                            "verdict": None, "note": None})
                k = len(rows)
                rows.append(row)
                parts = r.get("_quote_parts") or [(r.get("effect_quote") or r.get("stats_quote"), r.get("effect_page") or r.get("stats_page"))]
                for q, pg in parts:
                    if q:
                        ev(q, pg, f"paper_metadata.model_estimates[{k}]", "estimate")
        meta["model_estimates"] = rows
        if workflow == "values":                                          # what the second reading found and the first did not: candidate rows (match_runs, 18 Nov 2026)
            from . import match_runs as MR
            rid_ = split["record"].get("record_id")
            for run in MR.runs_with_match(rid_):
                cand = MR.run_only_candidates(rid_, run)
                tm, am, om = cand["maps"].get("tid_map") or {}, cand["maps"].get("aid_map") or {}, cand["maps"].get("oid_map") or {}
                added = set()
                for e2 in cand["estimands"]:
                    task, outc = tm.get(e2["task_id"]), om.get(e2["outcome_id"])
                    if only_units is not None and (task is None or outc is None or (str(task), str(outc)) not in only_units):
                        continue                                          # the unit is unknown or not sampled
                    eid = f"{run}:{e2['estimand_id']}"; added.add(e2["estimand_id"])
                    k = len(meta["model_estimands"])
                    meta["model_estimands"].append({"estimand_id": eid, "task": task or e2["task_id"], "arm": am.get(e2["arm_id"], e2["arm_id"]), "vs_arm": am.get(e2["vs_arm_id"], e2["vs_arm_id"]),
                                                    "outcome": e2["_outcome"].get("measure") or e2["outcome_id"], "subgroup": e2.get("subgroup"), "horizon": e2.get("horizon"),
                                                    "exhibits": ", ".join(e2.get("exhibits") or []) or None, "match": "matched",
                                                    "coder_task": task or e2["task_id"], "coder_arm": am.get(e2["arm_id"], e2["arm_id"]), "coder_outcome": outc or e2["outcome_id"],
                                                    "note": f"found by the second reading only ({e2['_reason'].replace('_', ' ')}): {(e2.get('_why') or '').replace('List A', 'the first reading').replace('List B', 'the second reading').replace('list A', 'the first reading').replace('list B', 'the second reading')}".strip()})
                    if e2.get("check") in FOUND:
                        ev(e2["quote"], e2["page"], f"paper_metadata.model_estimands[{k}]", "estimand")
                for r in cand["rows"]:
                    if r.get("estimand_id") not in added:
                        continue
                    row = {"task": tm.get(r.get("_run_task"), r.get("_run_task"))}
                    for v in T.by_level("result"):
                        if v["field"] in cols:
                            row[v["field"]] = _other(r.get(v["field"]), v)
                    for f_ in ("arm", "vs_arm"):
                        if row.get(f_) is not None:
                            row[f_] = am.get(row[f_], row[f_])
                    row.update({"estimate_id": f"{run}:{r.get('estimate_id')}", "estimand_id": f"{run}:{r.get('estimand_id')}", "role": r.get("role"),
                                "is_main": bool(r.get("is_main")), "flags": "second reading only: not in the first", "verdict": None, "note": None})
                    k = len(rows); rows.append(row)
                    for q_, pg in (r.get("_quote_parts") or [(r.get("effect_quote") or r.get("stats_quote"), r.get("effect_page") or r.get("stats_page"))]):
                        if q_:
                            ev(q_, pg, f"paper_metadata.model_estimates[{k}]", "estimate")
        tasks = []
        if workflow == "labels":                                          # the coder never sees a number of the model's
            meta["model_estimates"] = []
            evidence = [x for x in evidence if not x["field"].startswith("paper_metadata.model_estimates")]
        elif workflow == "values":                                        # the structure is the model's: the sampled tasks prefilled
            n_flag = sum(1 for r in rows if r.get("flags"))
            for g in meta["confidence"]:
                meta["confidence"][g]["notes"] = (f"values: {len(rows)} estimates of the model for the sampled units, {n_flag} flagged by the checks. For each one, "
                                                  "open the cell it cites in the PDF (the page tag): press + row when it is right, mark it wrong, duplicate or "
                                                  "not_an_estimate with a note otherwise; check the flagged ones first. Then add a row for any estimate of these "
                                                  "units the paper reports and the model missed, numbers as printed, with its source.")
            tasks, quotes = values_tasks(es, sorted({u[0] for u in only_units}) if only_units else None, {u[1] for u in only_units} if only_units else None)
            for q, pg, path, src in quotes:
                ev(q, pg, path, src)
        return {"paper_metadata": meta, "tasks": tasks, "evidence": evidence, "source_pdf": f"{m['record_id']}.pdf"}
    if blind or evidence_only:
        note = {"level": "medium", "notes": "evidence shown, no label prefilled: judge from the items and the PDF" if evidence_only
                else "blind extraction: nothing was prefilled"}
        for v in T.by_level("study"):
            meta[v["field"]] = [] if v["type"] == "table" else None       # an empty list counts as a value
        meta["evidence_items"] = items_rows(p) if evidence_only else []
        meta["confidence"] = {g: dict(note) for g in study_groups}
        if evidence_only:
            level_of = {v["field"]: v["level"] for v in T.VARIABLES}
            for it in items.values():
                ev(it.get("text"), it.get("page"), "paper_metadata.evidence_items", tag(it))   # the item itself
                for fld in it.get("bears_on") or []:                                        # and the study cells it bears on
                    if level_of.get(fld) == "study":
                        ev(it.get("text"), it.get("page"), f"paper_metadata.{fld}", tag(it))
        # no task: the coder creates the first one in the tasks stage
        return {"paper_metadata": meta, "tasks": [], "evidence": evidence, "source_pdf": f"{m['record_id']}.pdf"}
    for v in T.by_level("study"):
        if v["filled"] == "model":
            cell = study.get(v["field"])
            meta[v["field"]] = _other(cell, v)
            if v["ev"] == "value":
                ev_cell(cell, f"paper_metadata.{v['field']}")
        elif v["filled"] == "code":
            meta[v["field"]] = items_rows(p) if v["field"] == "evidence_items" else peer_reviewed(e) if v["field"] == "peer_reviewed" else None
        elif v["filled"] == "summary":
            if v["field"] == "summary":
                meta["summary"] = (summary or {}).get("summary")
            else:
                rows = []
                for k, st in enumerate((summary or {}).get("statements") or []):
                    rows.append({"statement": st["statement"], "result_ref": st.get("result_ref")})
                    if st["check"] in FOUND:
                        ev(st["quote"], st["page"], f"paper_metadata.evidence_statements[{k}]", "statement")
                meta["evidence_statements"] = rows
        elif v["filled"] == "human":
            meta[v["field"]] = [] if v["type"] == "table" else None
    for it in items.values():
        ev(it.get("text"), it.get("page"), "paper_metadata.evidence_items", tag(it))
    meta["confidence"] = _conf(study)
    _with_runs(meta, study, "study_notes")
    tasks = []
    for i, t in enumerate(rec.get("tasks") or []):
        at = f"tasks[{i}]"
        out = {}
        for v in T.by_level("task"):
            if v.get("hidden"):
                continue
            if v["filled"] in ("human", "code"):
                out[v["field"]] = [] if v["type"] == "table" else None
                continue
            cell = t.get(v["field"])
            out[v["field"]] = _other(cell, v)
            if v["ev"] == "value":
                ev_cell(cell, f"{at}.{v['field']}")
        d = t.get("knowledge_education")                                       # the entry's own evidence: the items of
        if isinstance(d, dict):                                                 # the first (hidden) complexity description
            ev_items(d.get("items"), at, fallback=d)
        out["confidence"] = _conf(t)
        _with_runs(out, t, "task_notes")
        arms = []
        for j, a in enumerate(t.get("arms") or []):
            aat = f"{at}.arms[{j}]"
            row = {}
            for v in T.by_level("arm"):
                cell = a.get(v["field"])
                row[v["field"]] = _other(cell, v)
                if v["ev"] == "value":
                    ev_cell(cell, f"{aat}.{v['field']}")
            d = a.get("arm_description")
            if isinstance(d, dict):
                ev_items(d.get("items"), aat, fallback=d)
            if T.ai_alone_arm(a):                                  # no person did the work: one participant code (the user, 20 Nov 2026)
                row["sample_population_type"] = "ai_alone"
            row["confidence"] = _conf(a)
            _with_runs(row, a, "arm_notes")
            arms.append(row)
        outcomes = []
        if parts is not None:
            oq = {o.get("outcome_id"): o for o in (parts.get("estimands") or {}).get("outcomes") or []}
            for j, o in enumerate(t.get("outcomes") or []):
                outcomes.append({v["field"]: o.get(v["field"]) for v in T.by_level("outcome")})
                q = oq.get(o.get("outcome_id")) or {}
                if q.get("check") in FOUND and q.get("quote"):
                    ev(q["quote"], q.get("page"), f"{at}.outcomes[{j}]", "outcome")
        results = []
        for j, r in enumerate(t.get("results") or []):
            rat = f"{at}.results[{j}]"
            row = {}
            for v in T.by_level("result"):
                row[v["field"]] = _other(r.get(v["field"]), v)
            row_cited = False
            qparts = [(q, pg) for q, pg in (r.get("_quote_parts") or []) if q] if parts is not None else []
            for grp, (qk, pk) in S.QUOTE_GROUPS.items():
                ids = r.get(f"{grp}_items") or []
                if not ids and not r.get(qk):
                    continue
                backed = [v["field"] for v in T.by_level("result") if v["qg"] == grp and r.get(v["field"]) is not None]
                fb = {"quote": r.get(qk), "page": r.get(pk)}
                for fld in backed + ([] if row_cited else [None]):   # None: the row's own evidence, its first group
                    path = f"{rat}.{fld}" if fld else rat
                    if qparts:                                       # a split record: one row per quoted passage
                        for q, pg in qparts:
                            ev(q, pg, path, r.get("source") or "estimate")
                    else:
                        ev_items(ids, path, fallback=fb)
                row_cited = True
            row["confidence"] = _conf(r)
            _with_runs(row, r, "result_notes")
            results.append(row)
        out["arms"], out["results"] = arms, results
        if parts is not None:
            out["outcomes"] = outcomes
        tasks.append(out)
    obj = {"paper_metadata": meta, "tasks": tasks, "evidence": evidence, "source_pdf": f"{m['record_id']}.pdf"}
    if parts is not None:                                                   # the review fields of contract v20 (genai-work v4, 19 Nov 2026)
        from .validation_imports import pilot_fields
        pilot_fields(obj, m["record_id"], parts, pages)
    return obj


def read_imported():
    if not IMPORTED.exists():
        return {}
    with IMPORTED.open(encoding="utf-8") as f:
        return {r["record_id"]: r for r in csv.DictReader(f)}


SPLIT_DIR = T.EXTRACTION / "split"
IMPORT_SPLIT = T.EXTRACTION / "metalens" / "import_split"
IMPORT_PILOT = T.EXTRACTION / "metalens" / "import_pilot"       # the split records ASSISTED, for the dashboard's release
METALENS_SRC = os.environ.get("METALENS_SRC", "/Users/einsie0004/Documents/research/42_labelling_software/stages-layout")


def load_split(rid):
    d = SPLIT_DIR / rid
    if not (d / "record.json").exists():
        return None
    return {"record": json.loads((d / "record.json").read_text(encoding="utf-8")),
            "estimands": json.loads((d / "estimands.json").read_text(encoding="utf-8")),
            "exhibits": json.loads((d / "exhibits.json").read_text(encoding="utf-8"))}


def metalens_spec(preset_path):
    """(preset_spec module, the normalised spec) from the Metalens checkout, or (None, None) when it is not importable."""
    try:
        sys.path.insert(0, METALENS_SRC)
        from paperlens import preset_spec as PS  # type: ignore
        return PS, PS.normalize(json.loads(Path(preset_path).read_text(encoding="utf-8")))
    except Exception:
        return None, None


def fold_evidence(rows):
    """One evidence row per quote: rows with the same snippet, page and source become one row whose `field` lists every path it
    supports. The engine stores one span per path either way (paperlens/ingest.py _fields_of; the validator reads a list as one
    quote reused for several values), so nothing changes after ingest; the file shrinks by about four fifths (a result row's
    quote was repeated once per field it backs), which keeps the largest papers under the engine's 1 MB form part."""
    out, at = [], {}
    for e in rows:
        k = (e.get("snippet"), e.get("page"), e.get("source"))
        if k not in at:
            at[k] = len(out); out.append(dict(e)); continue
        f = out[at[k]]["field"]; fl = f if isinstance(f, list) else [f]
        if e.get("field") not in fl:
            out[at[k]]["field"] = fl + [e.get("field")]
    return out


def write_import_file(out_dir, rid, obj, spec=None, PS=None):
    """One import file and its PDF: the Metalens validator's issues printed (missing_confidence ignored), NUL bytes from the PDF
    text stripped (the engine's database refuses them), compact JSON when over the engine's 1 MB form part. Returns the
    number of validator issues."""
    n = 0
    obj["evidence"] = fold_evidence(obj.get("evidence") or [])
    if PS and spec:
        problems = [x for x in PS.validate_result(obj, spec) if x.get("code") not in ("missing_confidence",)]
        n = len(problems)
        if problems:
            print(f"   {rid}: {len(problems)} validator issues, e.g. {problems[0]}")
    text = json.dumps(obj, indent=1, ensure_ascii=False).replace("\\u0000", "")
    if len(text.encode("utf-8")) > 1_000_000:
        text = json.dumps(obj, ensure_ascii=False, separators=(",", ":")).replace("\\u0000", "")
    (Path(out_dir) / f"{rid}.json").write_text(text, encoding="utf-8")
    src = PDF / f"{rid}.pdf"
    if src.exists():
        shutil.copyfile(src, Path(out_dir) / f"{rid}.pdf")
    elif rid.startswith("nd"):
        # a paper of the widened search: its PDF lies under pdf/no_design/, or on the external drive (hand downloads). The import
        # folder gets a link, not a copy: the internal disk had under 1 GB free on 3 Dec 2026, and the engine only reads the file.
        from ..screening.doc_audit import pdf_of
        src, dst = pdf_of(rid, "wide"), Path(out_dir) / f"{rid}.pdf"
        if src.exists():
            if dst.is_symlink() or dst.exists():
                dst.unlink()
            dst.symlink_to(src)
    return n


def write_imports(ids=None, blind=False, force=False, out_dir=None, evidence_only=False, split=False, assisted=False, frame=False,
                  workflow=None, units_file=None):
    """out_dir: write somewhere else (a trial set for the interface) without touching imported.csv;
    split: the four-pass records of labeling/split/ instead of the judge's, into import_split/;
    split + assisted: the same records with tasks, arms, outcomes and results prefilled, into
    import_pilot/ (the dashboard's release is cut from that dataset); workflow "labels" / "values":
    the validation workflows (split records; the labels one blind to every value of the model's, the
    values one restricted to the sampled units of `units_file` or the frame), into import_labels/ and
    import_values/. Before import: the gate (GATE_CODES) blocks an unusable record, the flags column
    and the header note carry the checks an estimate failed, the unstable design cells go to
    UNSTABLE_CELLS for the evaluation, and a labels import is refused if it shows anything of the model."""
    scratch = out_dir is not None
    split = split or bool(workflow)
    stage_ids = {"labels": T.LABELS_STAGES, "values": T.VALUES_STAGES}.get(workflow)
    out_dir = Path(out_dir) if out_dir else (T.EXTRACTION / "metalens" / f"import_{workflow}" if workflow else IMPORT_PILOT if split and assisted else IMPORT_SPLIT if split else IMPORT)
    out_dir.mkdir(parents=True, exist_ok=True)
    done = {} if (scratch or split) else read_imported()
    pool = load_pool()
    ids = ids or ([p.name for p in sorted(SPLIT_DIR.glob("*")) if (p / "record.json").exists()] if split
                  else [p.stem for p in sorted(MODEL_DIR.glob("*.json"))])
    written, skipped, issues_total = [], [], 0
    PS, spec = metalens_spec(PRESET_DIR / f"{PRESET_ID}-{workflow}.json" if workflow else PRESET_FILE)
    blocked, unstable = [], []
    for rid in ids:
        if rid in done and not force:
            skipped.append(rid)
            continue
        sp = load_split(rid) if split else None
        m = sp["record"] if split else load_model(rid)
        if not m or m.get("status") != "done":
            continue
        _, pages = load_text(rid)
        if sp and workflow and unusable(sp):                      # the gate holds for the coders' workflows; the dashboard shows every record
            blocked.append((rid, "; ".join(unusable(sp)))); print(f"   {rid}: not imported, {blocked[-1][1]}"); continue
        units = units_from_file(units_file, rid) if units_file else frame_units(rid) if (frame or workflow == "values") else None
        if (frame or workflow == "values") and not units:
            print(f"   {rid}: no sampled unit; skipped"); continue
        flags = estimate_flags(sp) if sp and workflow == "values" else None
        if sp and workflow:
            unstable += [(rid,) + row for row in unstable_cells(sp)]
        obj = (import_file(m, pool.get(rid) or {}, pages, load_summary(rid), parts=sp) if split and assisted
               else import_file(m, pool.get(rid) or {}, pages, load_summary(rid), blind=blind, evidence_only=evidence_only, split=sp, only_units=units,
                                stage_ids=stage_ids, workflow=workflow, flags=flags))
        if workflow == "labels":
            leak = blind_leak(obj)
            assert not leak, f"{rid}: the labels import shows the model: {leak[:5]}"
        issues_total += write_import_file(out_dir, rid, obj, spec, PS)
        done[rid] = {"record_id": rid, "mode": workflow or ("pilot" if split and assisted else "split" if split else "blind" if blind else "evidence" if evidence_only else "assisted"), "prompt_hash": m.get("prompt_hash"),
                     "schema_hash": T.schema_hash(), "preset_version": PRESET_VERSION,
                     "written_at": time.strftime("%Y-%m-%dT%H:%M:%S")}
        written.append(rid)
    if blocked:
        IMPORT_BLOCKED.parent.mkdir(parents=True, exist_ok=True)
        with IMPORT_BLOCKED.open("a", newline="", encoding="utf-8") as f:
            w = csv.writer(f); w.writerows([(rid, codes, workflow or "split", time.strftime("%Y-%m-%dT%H:%M:%S")) for rid, codes in blocked])
        print(f"   {len(blocked)} record(s) blocked before import -> {IMPORT_BLOCKED.relative_to(T.ROOT)}")
    if unstable:
        new = not UNSTABLE_CELLS.exists()
        with UNSTABLE_CELLS.open("a", newline="", encoding="utf-8") as f:
            w = csv.writer(f)
            if new:
                w.writerow(["record_id", "level", "path", "field", "readings"])
            w.writerows(unstable)
    if scratch or split:
        return written, skipped, issues_total
    IMPORTED.parent.mkdir(parents=True, exist_ok=True)
    with IMPORTED.open("w", newline="", encoding="utf-8") as f:
        w = csv.DictWriter(f, fieldnames=["record_id", "mode", "prompt_hash", "schema_hash", "preset_version", "written_at"])
        w.writeheader()
        w.writerows(sorted(done.values(), key=lambda r: r["record_id"]))
    return written, skipped, issues_total


def main() -> int:
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--preset", action="store_true")
    ap.add_argument("--import", dest="do_import", action="store_true")
    ap.add_argument("--validate", action="store_true")
    ap.add_argument("--ids")
    ap.add_argument("--blind", action="store_true", help="nothing prefilled, no evidence")
    ap.add_argument("--evidence", action="store_true", help="the reader's passages and tables shown and highlighted, no label prefilled")
    ap.add_argument("--split", action="store_true", help="the four-pass records of labeling/split/: structure blind, the model's estimands and estimates in their stages")
    ap.add_argument("--assisted-split", action="store_true", help="the four-pass records with everything prefilled (tasks, arms, outcomes, results and their quotes) and the review fields the genai-work templates read (validation_imports.pilot_fields), into import_pilot/: the extraction side of the Metalens project and the dashboard's release")
    ap.add_argument("--frame", action="store_true", help="with --split: only the papers with a sampled unit in labeling/sampling_frame.csv, the model's estimands and estimates restricted to those units")
    ap.add_argument("--labels", action="store_true", help="the labels workflow: split records, blind to every value of the model's, stages design/define/label/match, the evidence pane listing the kind of each highlighted passage, into import_labels/")
    ap.add_argument("--values", action="store_true", help="the values workflow: the sampled units (--units or the frame), the model's structure given, only the evidence of those units, stages match/verify, into import_values/")
    ap.add_argument("--units", help="with --values: a units file (record_id, task_id, outcome_id[, sampled]) instead of labeling/sampling_frame.csv")
    ap.add_argument("--force", action="store_true")
    ap.add_argument("--out", help="write the import files to this folder instead, without recording them (a trial)")
    a = ap.parse_args()
    if a.preset:
        spec = write_preset()
        n = len(spec["paper"]["fields"]) + len(spec["entries"]["fields"]) + sum(len(c["fields"]) for c in spec["entries"]["children"])
        print(f"preset {PRESET_ID} v{spec.get('version')} ({n} fields, taxonomy schema {T.schema_hash()}; "
              f"{'copied from ' + str(bundled_preset()) if bundled_preset().exists() else 'the project copy kept'}) -> {PRESET_FILE.relative_to(ROOT)} and .prompt.md")
        try:
            sys.path.insert(0, METALENS_SRC)
            from paperlens import preset_spec as PS  # type: ignore
            for name in (PRESET_FILE, PRESET_DIR / f"{PRESET_ID}-evidence.json", PRESET_DIR / f"{PRESET_ID}-labels.json", PRESET_DIR / f"{PRESET_ID}-values.json"):
                try:
                    errs, warns = PS.validate(PS.normalize(json.loads(name.read_text())))
                except PS.SpecError as ex:                       # an older Metalens checkout: say so, do not stop
                    errs, warns = [str(ex)], []
                print(f"   Metalens validator, {name.name}: {len(errs)} errors, {len(warns)} warnings" + (f", schema {PS.schema_id(PS.normalize(json.loads(name.read_text())))}" if not errs else ""))
                for x in errs[:20]:
                    print("   E", x)
                for x in warns[:10]:
                    print("   W", x)
        except ImportError:
            print("   (Metalens's preset_spec not importable here; validate on the Metalens side)")
    if a.do_import or a.validate:
        ids = [x for x in Path(a.ids).read_text().split() if x] if a.ids else None
        if a.validate:
            print("validation runs as part of --import; use --import --force on a scratch copy to re-check")
        if a.do_import:
            split = a.split or a.assisted_split
            workflow = "labels" if a.labels else "values" if a.values else None
            written, skipped, issues = write_imports(ids, a.blind, a.force, a.out, a.evidence, split, a.assisted_split, frame=a.frame, workflow=workflow, units_file=a.units)
            where = Path(a.out) if a.out else T.EXTRACTION / "metalens" / f"import_{workflow}" if workflow else IMPORT_PILOT if a.assisted_split else IMPORT_SPLIT if a.split else IMPORT
            print(f"import files: {len(written)} written ({workflow or ('split, assisted' if a.assisted_split else 'split' if a.split else 'blind' if a.blind else 'evidence only' if a.evidence else 'assisted')}), {len(skipped)} already "
                  f"imported (skipped; --force to rewrite), {issues} validator issues -> {where}/")
    return 0


if __name__ == "__main__":
    sys.exit(main())
