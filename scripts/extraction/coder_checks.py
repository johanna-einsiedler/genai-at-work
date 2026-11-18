#!/usr/bin/env python3
"""The checks on a coder's record after export (layer C of the validation): a fix list per paper and coder, and the
observations the evaluation needs.

    python3 -m scripts.extraction.coder_checks --rid RID --coder coder1      # the coder's correction files for the paper (labeling/corrections/RID.coder1[.labels|.values].json)
    python3 -m scripts.extraction.coder_checks --all [--mark-done]           # every correction file; --mark-done appends the clean ones to done.csv
    python3 -m scripts.extraction.coder_checks --selftest

Reads labeling/corrections/<rid>.<coder>.json (scripts/extraction/pull.py): the coder's record (study cells, tasks with
arms, outcomes and result rows), the match table (the model's estimands with the coder's match and unit ids) and the
verdict table (the model's estimates with the coder's verdict), and the workflow ("labels" / "values" from the
dataset's title). Runs checks.structure on the coder's record (minus the codes that presume model-only fields), then
the workflow's own checks. Severity: fail = the paper is not done; warn = listed, done allowed; data = not a fix but an
observation the evaluation uses (a unit the model missed, a model estimate the coder rejected, a copied number the
coder corrected). Writes labeling/metalens/fixlist/<rid>.<coder>.md and appends to labeling/metalens/coder_checks.csv;
with --mark-done, a paper with no fail left is appended to labeling/metalens/done.csv (what pull.py reads as reviewed).
"""
import argparse
import csv
import json
import sys
import time
from collections import Counter
from pathlib import Path

if __package__ in (None, ""):
    sys.path.insert(0, str(Path(__file__).resolve().parents[2]))
    __package__ = "scripts.extraction"

from . import checks as C  # noqa: E402
from . import taxonomy as T  # noqa: E402
from . import validation_presets as VP  # noqa: E402

CORRECTIONS = T.EXTRACTION / "corrections"
FIXLIST = T.EXTRACTION / "metalens" / "fixlist"
LOG = T.EXTRACTION / "metalens" / "coder_checks.csv"
DONE = T.EXTRACTION / "metalens" / "done.csv"
SPLIT = T.EXTRACTION / "split"
DROP = {"no_contrast_type", "no_estimand_type", "no_baseline_row", "arm_sample_missing", "no_baseline", "no_control_type", "duplicate_main"}
SCREEN = ("screen_ai_treatment", "screen_work_outcome", "screen_design")
DESIGN_REQUIRED = ("scale", "research_design", "identification_strategy", "unit_of_analysis", "sample_size") + SCREEN
LABEL_REQUIRED = ("task_label", "soc_major_group", "task_structure", "task_embodiment")
NO_AI = {"no_ai_concurrent", "no_ai_prior", "no_ai_after", "placebo_tool"}
NUMS = ("n", "n_obs", "mean", "sd", "effect_value", "se", "ci_low", "ci_high", "p_value")


def issue(code, severity, path, message, kind="fix"):
    return {"code": code, "severity": severity, "path": path, "message": message, "kind": kind}


def val(x):
    return C.value_of(x) if isinstance(x, dict) else x


def empty(x):
    v = val(x)
    return v is None or v == "" or v == []


def same_number(a, b):
    try:
        return abs(float(a) - float(b)) <= 1e-9 * max(1.0, abs(float(b)))
    except (TypeError, ValueError):
        return str(a) == str(b)


# ------------------------------------------------------------------ both workflows

def common_checks(study, tasks):
    out = []
    rec = {"study": study or {}, "tasks": tasks}
    for i in C.structure(rec):
        if i["code"] in DROP:
            continue
        out.append(issue(i["code"], i["severity"], i["path"], i["message"]))
    for i in C.categories(rec):
        if i["code"] == "other_without_term":
            out.append(issue(i["code"], "warn", i["path"], i["message"]))
    seen = {}
    for ti, t in enumerate(tasks):                       # one main per (arm, vs_arm, outcome, subgroup, horizon): the coder's rows carry outcome ids, not measures
        for rj, r in enumerate(t.get("results") or []):
            if val(r.get("is_main")) and not empty(r.get("vs_arm")):
                key = (t.get("task_id"), val(r.get("arm")), val(r.get("vs_arm")), val(r.get("outcome")), val(r.get("subgroup")), val(r.get("horizon")))
                if key in seen:
                    out.append(issue("duplicate_main", "fail", f"tasks[{ti}].results[{rj}]", f"a second main row for {key[1]} vs {key[2]} on {key[3]} ({key[4] or 'full sample'})"))
                seen[key] = rj
    return out


# ------------------------------------------------------------------ the labels workflow

def labels_checks(study, tasks, matches):
    out = []
    study = study or {}
    for f in DESIGN_REQUIRED:
        if empty(study.get(f)):
            out.append(issue("design_required_empty", "fail", f"study.{f}", f"{f} is empty; it is required (null only when the paper does not say, with a note)"))
    empties = [v["field"] for v in T.by_level("study")
               if v["field"] not in DESIGN_REQUIRED and not v.get("hidden") and v["type"] != "table" and v["filled"] in ("model", "human")
               and v["field"] not in ("study_notes", "summary") and v["field"] in study and empty(study.get(v["field"]))]
    if empties:
        out.append(issue("design_cells_empty", "warn", "study", f"{len(empties)} design cells are empty: {', '.join(empties)} (null is right when the paper does not say)"))
    arms_of, outs_of = {}, {}
    for ti, t in enumerate(tasks):
        tid = t.get("task_id") or f"#{ti}"
        arms = t.get("arms") or []; arms_of[tid] = {val(a.get("arm_id")) for a in arms}
        outs_of[tid] = {val(o.get("outcome_id")) for o in t.get("outcomes") or []}
        refs = [a for a in arms if val(a.get("is_baseline"))]
        if not refs:
            out.append(issue("reference_arm_per_task", "fail", f"tasks[{ti}]", f"task {tid} has no reference arm (mark the arm the others are compared with; control_type none when there is no comparison)"))
        for aj, a in enumerate(arms):
            ct, role = val(a.get("control_type")), val(a.get("ai_role"))
            if val(a.get("is_baseline")) and empty(ct):
                out.append(issue("control_type_missing_on_reference", "fail", f"tasks[{ti}].arms[{aj}]", f"reference arm {val(a.get('arm_id'))} has no control type"))
            if val(a.get("is_baseline")) and ct in NO_AI and (role not in (None, "", "none") or not empty(a.get("ai_model"))):
                out.append(issue("baseline_ai_role", "warn", f"tasks[{ti}].arms[{aj}]", f"no-AI reference arm {val(a.get('arm_id'))} carries an AI role or model"))
            cw = val(a.get("compared_with"))
            if not empty(cw) and cw not in {val(r.get("arm_id")) for r in refs}:
                out.append(issue("compared_with_unknown", "fail", f"tasks[{ti}].arms[{aj}]", f"compared_with {cw!r} is not a reference arm of task {tid}"))
            if not val(a.get("is_baseline")) and empty(a.get("sample_population")):
                out.append(issue("label_cells_empty", "fail", f"tasks[{ti}].arms[{aj}].sample_population", f"arm {val(a.get('arm_id'))}: sample_population is empty"))
        for f in LABEL_REQUIRED:
            if empty(t.get(f)):
                out.append(issue("label_cells_empty", "fail", f"tasks[{ti}].{f}", f"task {tid}: {f} is empty"))
    # the screening cells against the record
    s1, s2, s4 = (val(study.get(f)) for f in SCREEN)
    any_ai = any(val(a.get("ai_role")) not in (None, "", "none") for t in tasks for a in t.get("arms") or [])
    any_noai_ref = any(val(a.get("is_baseline")) and val(a.get("control_type")) in NO_AI for t in tasks for a in t.get("arms") or [])
    any_outcome = any(t.get("outcomes") for t in tasks)
    if s1 == "true" and tasks and not any_ai:
        out.append(issue("screen_ai_vs_record", "fail", "study.screen_ai_treatment", "criterion 1 is true but no arm has an AI role"))
    if s1 == "false" and any_ai:
        out.append(issue("screen_ai_vs_record", "fail", "study.screen_ai_treatment", "criterion 1 is false but an arm has an AI role; decide which and say why in study_notes"))
    if s1 == "true" and tasks and not any_noai_ref:
        out.append(issue("screen_ai_vs_reference", "warn", "study.screen_ai_treatment", "criterion 1 is true but no task has a no-AI reference arm", kind="data"))
    if s2 == "true" and tasks and not any_outcome:
        out.append(issue("screen_outcome_vs_record", "fail", "study.screen_work_outcome", "criterion 2 is true but no task has an outcome"))
    rd, ident = val(study.get("research_design")), val(study.get("identification_strategy"))
    if s4 == "true" and (rd in ("descriptive", "observational") or ident == "none"):
        out.append(issue("screen_design_vs_record", "warn", "study.screen_design", f"criterion 4 is true but the design is {rd!r} / identification {ident!r}"))
    if s4 == "false" and isinstance(rd, str) and rd.endswith("_rct"):
        out.append(issue("screen_design_vs_record", "warn", "study.screen_design", f"criterion 4 is false but the design is {rd!r}"))
    if "unclear" in (s1, s2, s4) and empty(study.get("study_notes")):
        out.append(issue("screen_unclear_without_note", "warn", "study.study_notes", "a screening cell is unclear and study_notes is empty"))
    # the match table
    pointed = set()
    for k, m in enumerate(matches or []):
        path = f"paper_metadata.model_estimands[{k}]"; mt = m.get("match")
        if not mt:
            out.append(issue("match_missing", "fail", path, f"estimand {m.get('estimand_id')} has no match verdict")); continue
        ct, ca, co = m.get("coder_task"), m.get("coder_arm"), m.get("coder_outcome")
        if mt == "matched":
            if not (ct and ca and co) or ct not in arms_of:
                out.append(issue("match_without_unit", "fail", path, f"estimand {m.get('estimand_id')} is matched but names no task, arm or outcome of yours")); continue
            if ca not in arms_of[ct] or co not in outs_of.get(ct, set()):
                out.append(issue("match_unit_mismatch", "fail", path, f"estimand {m.get('estimand_id')}: arm {ca} or outcome {co} is not in task {ct}")); continue
            pointed.add((ct, co))
        elif mt == "model_only_keep":
            if not (ct and co):
                out.append(issue("keep_without_unit", "fail", path, f"estimand {m.get('estimand_id')} is kept but no unit of yours was added for it"))
            else:
                pointed.add((ct, co))
            out.append(issue("model_only_keep", "info", path, f"the coder missed estimand {m.get('estimand_id')} and kept it", kind="data"))
        elif mt == "model_only_drop":
            out.append(issue("model_only_drop", "info", path, f"the model's estimand {m.get('estimand_id')} is not in the paper", kind="data"))
            if not m.get("note"):
                out.append(issue("drop_without_note", "warn", path, f"estimand {m.get('estimand_id')} dropped without a note"))
        elif mt == "unsure" and not m.get("note"):
            out.append(issue("unsure_without_note", "warn", path, f"estimand {m.get('estimand_id')} unsure without a note"))
    for tid, outs in outs_of.items():
        for o in outs:
            if (tid, o) not in pointed:
                out.append(issue("coder_unit_unmatched", "warn", f"task {tid} outcome {o}", f"no model estimand points to outcome {o} of task {tid}: a unit the model missed, or one to match", kind="data"))
    return out


# ------------------------------------------------------------------ the values workflow

def values_checks(tasks, verdicts, units=None, pages=None):
    out = []
    rows = [(ti, rj, t, r) for ti, t in enumerate(tasks) for rj, r in enumerate(t.get("results") or [])]
    by_est = {}                                           # (estimate id, contrast row?) -> the coder's rows: a reference row and a contrast row share one id
    for ti, rj, t, r in rows:
        eid = val(r.get("estimate"))
        if eid:
            by_est.setdefault((eid, not empty(r.get("vs_arm"))), []).append((ti, rj))
    accepted = set()
    for k, v in enumerate(verdicts or []):
        path = f"paper_metadata.model_estimates[{k}]"; vd = v.get("verdict"); eid = (v.get("estimate_id"), not empty(v.get("vs_arm")))
        if not vd:
            out.append(issue("verdict_missing", "fail", path, f"the {'contrast' if eid[1] else 'reference'} row of estimate {eid[0]} has no verdict")); continue
        if vd in ("wrong", "unsure") and not v.get("note"):
            out.append(issue("verdict_note_missing", "fail", path, f"estimate {eid} marked {vd} without a note"))
        if vd in ("duplicate", "not_an_estimate") and not v.get("note"):
            out.append(issue("verdict_note_missing", "warn", path, f"estimate {eid[0]} marked {vd} without a note"))
        kind_txt = "contrast row" if eid[1] else "reference row"
        if vd == "accepted":
            accepted.add(eid)
            if eid not in by_est:
                out.append(issue("accepted_without_row", "fail", path, f"the {kind_txt} of estimate {eid[0]} is accepted but no row of yours carries it (press ＋ row)"))
            elif len(by_est[eid]) > 1:
                out.append(issue("duplicate_accepted", "fail", path, f"the {kind_txt} of estimate {eid[0]} was accepted into {len(by_est[eid])} rows"))
            else:
                ti, rj = by_est[eid][0]; r = tasks[ti]["results"][rj]
                if empty(r.get("outcome")):
                    out.append(issue("accepted_without_outcome", "fail", f"tasks[{ti}].results[{rj}]", f"accepted estimate {eid[0]} landed with no outcome: its estimand was not matched first"))
                changed = [f for f in NUMS if f in v and v.get(f) is not None and val(r.get(f)) is not None and not same_number(val(r.get(f)), v.get(f))]
                if changed:
                    out.append(issue("accepted_row_edited", "info", f"tasks[{ti}].results[{rj}]", f"copied numbers corrected on the {kind_txt} of {eid[0]}: {', '.join(changed)}", kind="data"))
        if vd in ("wrong", "not_an_estimate"):
            out.append(issue("estimate_rejected", "info", path, f"the {kind_txt} of estimate {eid[0]}: {vd}", kind="data"))
    sig = {}
    for ti, rj, t, r in rows:
        if empty(r.get("vs_arm")):
            continue
        s = (t.get("task_id"), val(r.get("outcome")), val(r.get("subgroup")), val(r.get("horizon"))) + tuple(val(r.get(f)) for f in NUMS)
        if s in sig:
            out.append(issue("duplicate_numbers", "warn", f"tasks[{ti}].results[{rj}]", f"the same numbers as results[{sig[s]}] under the same unit"))
        sig.setdefault(s, rj)
        if empty(r.get("estimate")):
            out.append(issue("coder_added_rows", "info", f"tasks[{ti}].results[{rj}]", "a row the coder added: an estimate the model missed", kind="data"))
            if empty(r.get("source")):
                out.append(issue("added_row_source_missing", "fail", f"tasks[{ti}].results[{rj}]", "an added row names no source (table, column, row or page)"))
            elif pages:
                src = str(val(r.get("source")))
                import re
                m = re.search(r"\bp(?:age|\.)?\s*(\d+)", src)
                page = int(m.group(1)) if m else None
                for f in NUMS:
                    x = val(r.get(f))
                    if x is not None and not C.number_on_page(x, page, pages):
                        out.append(issue("added_row_number_not_on_page", "warn", f"tasks[{ti}].results[{rj}].{f}", f"{f} = {x} not found on the cited page"))
    if units:
        with_row = {(t.get("task_id"), val(r.get("outcome"))) for ti, rj, t, r in rows if not empty(r.get("vs_arm"))}
        for u in units:
            if u not in with_row:
                out.append(issue("unit_without_estimate", "warn", f"unit {u}", "a sampled unit with no accepted or added contrast row; say in task_notes if the paper reports none", kind="data"))
    return out


# ------------------------------------------------------------------ one correction file

def _rows(h, name):
    return [r for r in ((h.get("tables") or {}).get(name) or []) if isinstance(r, dict)]


def judgment_checks(h):
    """The judgment workflow: the design fields and screening cells filled, every category given, a verdict other than ok
    explained, the full-review flag explained."""
    out = []
    study = h.get("study") or {}
    for f in DESIGN_REQUIRED:
        if empty(study.get(f)):
            out.append(issue("design_required_empty", "fail", f"study.{f}", f"{f} is empty: decide it from the PDF (or say in Notes why it cannot be decided)"))
    head = lambda r, c: str(r.get(c) or "").split("\n")[0][:60]           # the unit's name: the first line of its text cell
    for name, col0 in (("j_tasks", "task"), ("j_arms", "arm"), ("j_outcomes", "outcome")):
        for k, r in enumerate(_rows(h, name)):
            dropped = r.get("verdict") not in (None, "", "ok")
            if empty(r.get("category")) and not dropped:
                out.append(issue(f"{name}_category_empty", "fail", f"{name}[{k}]", f"{name[2:-1]} “{head(r, col0)}”: category not given"))
            if name == "j_arms" and not dropped and not empty(r.get("category")):
                side, _ = VP.arm_side(r.get("category")); ref = VP.is_reference_row(r)
                if ref and side == "ai":
                    out.append(issue("reference_arm_treatment_category", "warn", f"j_arms[{k}]", f"reference arm “{head(r, col0)}”: given a treatment-arm category (how the AI took part); a reference arm takes what the comparison is against"))
                if not ref and side == "ref":
                    out.append(issue("treatment_arm_reference_category", "warn", f"j_arms[{k}]", f"arm “{head(r, col0)}”: given a reference-arm category; a treatment arm takes how the AI took part (or mark it the reference in a note)"))
            if dropped and empty(r.get("note")):
                out.append(issue("verdict_without_note", "warn", f"{name}[{k}]", f"{name[2:-1]} “{head(r, col0)}”: verdict {r.get('verdict')!r} without a note"))
    for name, col0 in (("j_subgroups", "subgroup"), ("j_horizons", "horizon"), ("j_headlines", "sentence")):
        for k, r in enumerate(_rows(h, name)):
            if r.get("verdict") not in (None, "", "ok", "unit_right") and empty(r.get("note")):
                out.append(issue("verdict_without_note", "warn", f"{name}[{k}]", f"{name[2:]} “{head(r, col0)}”: verdict {r.get('verdict')!r} without a note"))
    for k, r in enumerate(_rows(h, "j_headlines")):
        if empty(r.get("verdict")) and "→ no unit matched" not in str(r.get("sentence") or ""):
            out.append(issue("headline_verdict_missing", "fail", f"j_headlines[{k}]", f"“{head(r, 'sentence')}”: is it about the matched unit?"))
    rev = h.get("review") or {}
    if str(rev.get("full_review")).lower() == "yes" and empty(rev.get("full_review_why")):
        out.append(issue("full_review_without_why", "fail", "review", "full review requested without a reason"))
    # the screening cells against the coder's own units (data: the coder decides, this only records a tension)
    arms = _rows(h, "j_arms")
    if arms and study.get("screen_ai_treatment") == "true" and not any(VP.arm_side(r.get("category")) == ("ref", c) for r in arms for c in NO_AI):
        out.append(issue("screen_ai_vs_arms", "warn", "study.screen_ai_treatment", "criterion 1 true but no reference arm of yours has a no-AI control type"))
    outs = _rows(h, "j_outcomes")
    if outs and study.get("screen_work_outcome") == "true" and not any(VP.FINDING_CLASS.get(str(r.get("category") or "")) == "performance" for r in outs):
        out.append(issue("screen_outcome_vs_outcomes", "warn", "study.screen_work_outcome", "criterion 2 true but no outcome of yours is of a performance kind (time taken, output quality, dispersion, diversity, skill split)"))
    return out


def check_checks(h):
    """The extraction-check workflow: every cited cell answered twice (value, mapping), a 'no' explained, an added row with a value."""
    out = []
    for k, r in enumerate(_rows(h, "x_cells")):
        added = empty(r.get("estimate_id"))
        if added:
            if empty(r.get("value_as_printed")):
                out.append(issue("added_cell_without_value", "fail", f"x_cells[{k}]", "a row you added has no value as printed"))
            continue
        for c in ("value_ok", "mapping_ok"):
            if empty(r.get(c)):
                out.append(issue(f"{c}_missing", "fail", f"x_cells[{k}]", f"{r.get('estimate_id')}: {c.replace('_ok', '')} not judged"))
            elif str(r.get(c)).lower() in ("no", "unsure") and empty(r.get("note")):
                out.append(issue(f"{c}_without_note", "warn", f"x_cells[{k}]", f"{r.get('estimate_id')}: {c.replace('_ok', '')} {r.get(c)} without a note"))
    rev = h.get("review") or {}
    if str(rev.get("full_review")).lower() == "yes" and empty(rev.get("full_review_why")):
        out.append(issue("full_review_without_why", "fail", "review", "full review requested without a reason"))
    return out


def routed_checks(h):
    """The routed workflow: a verdict on every flag, a corrected value when corrected, a criterion row decided on the paper."""
    out = []
    for k, r in enumerate(_rows(h, "r_flags")):
        v = r.get("verdict")
        if empty(v):
            out.append(issue("flag_verdict_missing", "fail", f"r_flags[{k}]", f"{r.get('code')} on {r.get('estimate_id') or 'the paper'}: no verdict"))
        elif v == "corrected" and empty(r.get("corrected_value")):
            out.append(issue("corrected_without_value", "fail", f"r_flags[{k}]", f"{r.get('code')} on {r.get('estimate_id')}: corrected, but no corrected value"))
        elif r.get("kind") == "criterion" and v not in ("keep_paper", "exclude_paper", "cannot_tell"):
            out.append(issue("criterion_verdict_off", "warn", f"r_flags[{k}]", f"{r.get('code')}: a criterion row takes keep_paper, exclude_paper or cannot_tell (got {v})"))
        if v in ("cannot_tell", "exclude_paper") and empty(r.get("note")):
            out.append(issue("verdict_without_note", "warn", f"r_flags[{k}]", f"{r.get('code')}: {v} without a note"))
    return out


def check_file(corr, units=None, pages=None):
    h = corr.get("human") or {}
    wf = corr.get("mode")
    if wf in ("judgment", "check", "routed"):
        out = {"judgment": judgment_checks, "check": check_checks, "routed": routed_checks}[wf](h)
        if not corr.get("reviewed") and not corr.get("done_marker"):
            out.append(issue("done_not_pressed", "warn", "paper", "the paper was not marked done in Metalens"))
        return out
    study, tasks = h.get("study") or {}, h.get("tasks") or []
    out = common_checks(study, tasks)
    if wf == "labels":
        out = [i for i in out if i["code"] != "no_results"]          # a labels record carries no result rows by design
        out += labels_checks(study, tasks, corr.get("matches"))
    elif wf == "values":
        out += values_checks(tasks, corr.get("verdicts"), units, pages)
    if not corr.get("reviewed") and not corr.get("done_marker"):
        out.append(issue("done_not_pressed", "warn", "paper", "the paper was not marked done in Metalens"))
    return out


def fixlist_md(rid, coder, wf, issues):
    fails = [i for i in issues if i["severity"] == "fail"]; warns = [i for i in issues if i["severity"] == "warn" and i["kind"] == "fix"]
    data = [i for i in issues if i["kind"] == "data"]
    lines = [f"# {rid} · {coder} · {wf}", "", f"{len(fails)} to fix before the paper counts as done, {len(warns)} to look at, {len(data)} observations recorded.", ""]
    for title, lst in (("To fix", fails), ("To look at", warns)):
        if lst:
            lines += [f"## {title}", ""] + [f"- `{i['path']}`: {i['message']}" for i in lst] + [""]
    if data:
        lines += ["## Recorded for the evaluation (nothing to do)", ""] + [f"- {i['message']}" for i in data] + [""]
    return "\n".join(lines)


def run(f, mark_done=False, units=None, pages=None):
    """f: labeling/corrections/<rid>.<coder>[.<workflow>].json (pull.py)."""
    rid, coder = f.stem.split(".")[:2]
    corr = json.loads(f.read_text(encoding="utf-8"))
    issues = check_file(corr, units, pages)
    wf = corr.get("mode")
    FIXLIST.mkdir(parents=True, exist_ok=True)
    (FIXLIST / f"{f.stem}.md").write_text(fixlist_md(rid, coder, wf, issues), encoding="utf-8")
    new = not LOG.exists()
    with LOG.open("a", newline="", encoding="utf-8") as fh:
        w = csv.writer(fh)
        if new:
            w.writerow(["record_id", "coder", "workflow", "code", "severity", "kind", "path", "message", "checked_at"])
        now = time.strftime("%Y-%m-%dT%H:%M:%S")
        w.writerows([(rid, coder, wf, i["code"], i["severity"], i["kind"], i["path"], i["message"], now) for i in issues])
    n_fail = sum(i["severity"] == "fail" for i in issues)
    if mark_done and n_fail == 0:
        new = not DONE.exists()
        with DONE.open("a", newline="", encoding="utf-8") as fh:
            w = csv.writer(fh)
            if new:
                w.writerow(["record_id", "coder", "done_at", "workflow"])
            w.writerow([rid, coder, time.strftime("%Y-%m-%dT%H:%M:%S"), wf])
    print(f"{rid} {coder} ({wf}): {n_fail} fail, {sum(i['severity'] == 'warn' for i in issues)} warn, {sum(i['kind'] == 'data' for i in issues)} data -> {FIXLIST / f'{f.stem}.md'}"
          + ("; marked done" if mark_done and n_fail == 0 else ""))
    return issues


def selftest():
    """Every code once, on a synthetic correction file."""
    lab = {"mode": "labels", "reviewed": False, "done_marker": False,
           "human": {"study": {"scale": "single_study", "research_design": None, "identification_strategy": "none", "unit_of_analysis": "individual", "sample_size": 300,
                               "screen_ai_treatment": "true", "screen_work_outcome": "true", "screen_design": "true", "data_source": None, "study_notes": None},
                     "tasks": [{"task_id": "T1", "task_label": None, "soc_major_group": "x", "task_structure": "x", "task_embodiment": "x",
                                "arms": [{"arm_id": "C", "is_baseline": True, "control_type": None, "ai_role": "none"},
                                         {"arm_id": "T1", "is_baseline": False, "ai_role": "assistant", "sample_population": "devs", "compared_with": "T9"}],
                                "outcomes": [{"outcome_id": "O1"}, {"outcome_id": "O2"}],
                                "results": [{"arm": "T1", "vs_arm": "C", "outcome": "O1", "subgroup": None, "horizon": None, "is_main": True, "effect_value": 1.0, "ci_low": 0.5, "ci_high": 0.9},
                                            {"arm": "T1", "vs_arm": "C", "outcome": "O1", "subgroup": None, "horizon": None, "is_main": True, "effect_value": 1.1}]},
                               {"task_id": "T2", "task_label": "x", "soc_major_group": "x", "task_structure": "x", "task_embodiment": "x", "arms": [{"arm_id": "T1", "is_baseline": False, "ai_role": "assistant", "sample_population": "x"}], "outcomes": [], "results": []}]},
           "matches": [{"estimand_id": "e1", "match": None}, {"estimand_id": "e2", "match": "matched", "coder_task": "T1", "coder_arm": "T1", "coder_outcome": "O1"},
                       {"estimand_id": "e3", "match": "matched", "coder_task": "T1", "coder_arm": "T1", "coder_outcome": "O9"}, {"estimand_id": "e4", "match": "model_only_keep"},
                       {"estimand_id": "e5", "match": "model_only_drop"}, {"estimand_id": "e6", "match": "unsure"}, {"estimand_id": "e7", "match": "matched"}]}
    got = Counter(i["code"] for i in check_file(lab))
    want = ["design_required_empty", "design_cells_empty", "control_type_missing_on_reference", "compared_with_unknown", "label_cells_empty", "reference_arm_per_task",
            "screen_design_vs_record", "match_missing", "match_unit_mismatch", "keep_without_unit", "model_only_keep", "model_only_drop", "drop_without_note", "unsure_without_note",
            "match_without_unit", "coder_unit_unmatched", "duplicate_main", "effect_outside_ci", "done_not_pressed"]
    missing = [w for w in want if w not in got]
    assert not missing, f"labels codes not raised: {missing}; got {dict(got)}"
    vals = {"mode": "values", "reviewed": True, "done_marker": False,
            "human": {"study": {}, "tasks": [{"task_id": "T1", "arms": [{"arm_id": "C", "is_baseline": True, "control_type": "no_ai_concurrent"}, {"arm_id": "T1", "is_baseline": False}],
                                               "outcomes": [{"outcome_id": "o1"}],
                                               "results": [{"arm": "T1", "vs_arm": "C", "outcome": "o1", "subgroup": None, "horizon": None, "estimate": "E1", "effect_value": 2.0, "se": 0.5},
                                                           {"arm": "T1", "vs_arm": "C", "outcome": "o1", "subgroup": None, "horizon": "6 months", "estimate": "E7", "effect_value": 2.5, "se": 0.5},
                                                           {"arm": "T1", "vs_arm": "C", "outcome": "o1", "subgroup": None, "horizon": "6 months", "estimate": "E7", "effect_value": 2.5, "se": 0.5},
                                                           {"arm": "T1", "vs_arm": "C", "outcome": None, "subgroup": None, "horizon": None, "estimate": "E2", "effect_value": 3.0},
                                                           {"arm": "T1", "vs_arm": "C", "outcome": "o1", "subgroup": "men", "horizon": None, "estimate": None, "effect_value": 4.0, "source": None},
                                                           {"arm": "T1", "vs_arm": "C", "outcome": "o1", "subgroup": "men", "horizon": None, "estimate": None, "effect_value": 4.0, "source": "Table 2, p. 7"}]}]},
            "verdicts": [{"estimate_id": "E1", "verdict": "accepted", "vs_arm": "C", "effect_value": 2.0, "se": 0.6}, {"estimate_id": "E2", "verdict": "accepted", "vs_arm": "C"}, {"estimate_id": "E3", "verdict": None},
                         {"estimate_id": "E4", "verdict": "wrong"}, {"estimate_id": "E5", "verdict": "accepted", "vs_arm": "C"}, {"estimate_id": "E6", "verdict": "duplicate"},
                         {"estimate_id": "E7", "verdict": "accepted", "vs_arm": "C", "effect_value": 2.5, "se": 0.5},
                         {"estimate_id": "E7", "verdict": "accepted", "vs_arm": None, "mean": 3.0}]}
    got = Counter(i["code"] for i in check_file(vals, units={("T1", "o1"), ("T1", "o2")}))
    want = ["verdict_missing", "verdict_note_missing", "accepted_without_row", "duplicate_accepted", "accepted_without_outcome", "accepted_row_edited", "estimate_rejected",
            "duplicate_numbers", "coder_added_rows", "added_row_source_missing", "unit_without_estimate"]
    missing = [w for w in want if w not in got]
    assert not missing, f"values codes not raised: {missing}; got {dict(got)}"
    assert got["accepted_without_row"] == 2, got      # the contrast row of E5 and the reference row of E7: two rows under one estimate id
    print("selftest ok: labels and values codes each raised once")
    return 0


def main() -> int:
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--rid"); ap.add_argument("--coder"); ap.add_argument("--all", action="store_true")
    ap.add_argument("--mark-done", action="store_true"); ap.add_argument("--units", help="a units file for the values workflow (record_id, task_id, outcome_id)")
    ap.add_argument("--selftest", action="store_true")
    a = ap.parse_args()
    if a.selftest:
        return selftest()
    units_all = {}
    if a.units:
        for r in csv.DictReader(open(a.units, encoding="utf-8")):
            units_all.setdefault(r["record_id"], set()).add((r["task_id"], r["outcome_id"]))
    files = sorted(CORRECTIONS.glob("*.json")) if a.all else sorted(CORRECTIONS.glob(f"{a.rid}.{a.coder}*.json"))
    if not files:
        print("no correction file found", file=sys.stderr)
        return 1
    from .split import load_text
    for f in files:
        rid = f.stem.split(".")[0]
        _, pages = load_text(rid)
        run(f, a.mark_done, units_all.get(rid), pages)
    return 0


if __name__ == "__main__":
    sys.exit(main())
