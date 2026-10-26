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
model's values are prefilled with their quotes as evidence items (correction mode). With
--blind nothing is prefilled: one empty task with empty arms and results, no evidence — the
coder extracts from the PDF alone (the validation sample). labeling/metalens/
imported.csv records what was written and when; a paper already listed is skipped unless
--force, because re-importing a paper into a reviewer's dataset deletes its history there.
"""

import argparse
import csv
import json
import shutil
import sys
import time
from pathlib import Path

if __package__ in (None, ""):
    sys.path.insert(0, str(Path(__file__).resolve().parents[2]))
    __package__ = "scripts.extraction"

from ..screening.common import load_pool  # noqa: E402
from ..screening.fulltext_judge import FULLTEXT, load_text  # noqa: E402
from ..screening.fulltext_metalens import actual_page  # noqa: E402
from . import schema as S  # noqa: E402
from . import taxonomy as T  # noqa: E402
from .checks import FOUND_ALL as FOUND, value_of  # noqa: E402
from .extract import MODEL_DIR, load_model  # noqa: E402
from .summarize import load_summary  # noqa: E402

ROOT = T.ROOT
PRESET_ID = "genai-work-extraction"
PRESET_DIR = T.EXTRACTION / "metalens_preset"
PRESET_FILE = PRESET_DIR / f"{PRESET_ID}.json"
IMPORT = T.EXTRACTION / "metalens" / "import"
IMPORTED = T.EXTRACTION / "metalens" / "imported.csv"
from ..paths import PDF_DIR as PDF  # noqa: E402
PRESET_VERSION = 7          # bumped with every change of the taxonomy schema or the preset


def _field(v):
    f = {"name": v["field"], "type": v["type"], "label": v["label"], "help": T.help_text(v["field"], v["level"], with_options=False)}
    # no `required` flags: Metalens would report a blind record's empty cells as "structural issues
    # in the model output"; which fields must be filled is checked by checks.py on the model side
    if v["options"]:
        f["options"] = [{"value": o["code"], "label": o["label"]} for o in v["options"]]
        if v["open"] and v["type"] == "enum":
            f["allow_other"] = True
    if v["columns"]:
        f["columns"] = [{"name": c["name"], "type": c.get("type", "string"), "label": c.get("label") or c["name"],
                         **({"required": True} if c.get("required") else {})} for c in v["columns"]]
    ev = v["ev"]
    if v["type"] == "table":
        f["evidence"] = "row" if ev == "row" else "none"
    else:
        f["evidence"] = ev if ev in ("value", "row", "none") else "none"
    if v["filled"] == "human":
        f["help"] += ". Left empty by the model: score blind from the four descriptions with the rubric"
    if v["conf"]:
        f["confidence"] = v["conf"]
    return f


GROUP_HELP = {"design": "scale, research design, how AI enters, data source, unit of analysis",
              "sample": "who the subjects are, their expertise, the sample size and representativeness, countries, period",
              "task": "what the task was, its category, occupation and work activities, its design",
              "complexity": "the four descriptive fields the complexity scores are given from",
              "arm": "the conditions of the task: tool, role, size, what the arm got",
              "results": "the result rows: measure, subgroup, horizon, the numbers and their quotes"}
GROUP_SCOPE = {"design": "paper", "sample": "paper", "task": "entry", "complexity": "entry", "arm": "child",
               "results": "child"}


def build_spec():
    paper = [_field(v) for v in T.by_level("study")]
    task = [_field(v) for v in T.by_level("task")]
    arms = [_field(v) for v in T.by_level("arm")]
    results = [_field(v) for v in T.by_level("result")]
    groups = [{"id": g, "label": g.capitalize(), "scope": GROUP_SCOPE[g], "help": GROUP_HELP[g]} for g in GROUP_HELP]
    task_fields = [v["field"] for v in T.by_level("task")]
    complexity_fields = [f for f, _, _ in T.COMPLEXITY] + [f for f, _ in T.SCORE]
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
        "entries": {"key": "tasks", "label": "Tasks", "help": "one per distinct task the participants performed, "
                    "with its arms (the no-AI baseline included) and its result rows",
                    "cardinality": "many", "id_field": "task_id", "title": "{task_id} · {task_name}",
                    "evidence": "row", "fields": task,
                    "children": [
                        {"key": "arms", "label": "Arms", "help": "one per condition of the task, the baseline first",
                         "title": "{arm_id} · {arm_label}", "evidence": "row", "fields": arms},
                        {"key": "results", "label": "Results", "help": "one row per arm × measure × subgroup × horizon; "
                         "baseline rows carry n, mean, sd only", "evidence": "row", "fields": results}]},
        "confidence": {"levels": ["high", "medium", "low"], "notes": True, "groups": groups},
        "display": {
            "tabs": [
                {"id": "results", "label": "Results", "fields": ["results"]},
                {"id": "arms", "label": "Arms", "fields": ["arms"]},
                {"id": "task", "label": "Task", "fields": [f for f in task_fields if f not in complexity_fields + ["evidence_items", "extra_evidence_used", "extra_evidence"]]},
                {"id": "complexity", "label": "Complexity", "fields": complexity_fields},
                {"id": "evidence", "label": "Evidence", "fields": ["evidence_items", "extra_evidence_used", "extra_evidence"]}],
            "entries": "cards", "grid_rows": "results", "triage": "low_confidence_first", "paper_panel": "open",
            "locate": {"results": {"anchor_fields": ["measure", "subgroup"]}}},
    }


def write_preset():
    PRESET_DIR.mkdir(parents=True, exist_ok=True)
    spec = build_spec()
    PRESET_FILE.write_text(json.dumps(spec, indent=2, ensure_ascii=False) + "\n", encoding="utf-8")
    prompt_md = S.PROMPT_FILE.read_text(encoding="utf-8") if S.PROMPT_FILE.exists() else S.system_prompt()
    note = "<!-- the extraction runs outside Metalens (scripts/extraction/extract.py); this is its prompt, for reading -->\n\n"
    (PRESET_DIR / f"{PRESET_ID}.prompt.md").write_text(note + prompt_md, encoding="utf-8")
    # the same preset with the evidence-first review layout (Metalens branch evidence-layout):
    # the reader's items first, under each the fields it bears on
    ev = json.loads(json.dumps(spec))
    ev["id"] = f"{PRESET_ID}-evidence"
    ev["display"]["review"] = {"layout": "evidence", "items": "evidence_items"}
    (PRESET_DIR / f"{PRESET_ID}-evidence.json").write_text(json.dumps(ev, indent=2, ensure_ascii=False) + "\n", encoding="utf-8")
    (PRESET_DIR / f"{PRESET_ID}-evidence.prompt.md").write_text(note + prompt_md, encoding="utf-8")
    return spec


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
    """A coder sees the proposed term in place of `other` (allow_other lets the value stand)."""
    val = value_of(cell)
    if v["open"] and v["type"] == "enum" and val == "other" and isinstance(cell, dict) and (cell.get("proposed") or "").strip():
        return "other: " + cell["proposed"].strip()
    return val


def import_file(m, e, pages, summary=None, blind=False, evidence_only=False):
    """blind: nothing of the model; evidence_only: the reader's items (passages and tables)
    shown and highlighted, no label prefilled; else the model's record with its quotes."""
    rec = m["record"]
    study = rec.get("study") or {}
    evidence = []

    def ev(snippet, page, path, source="quote"):
        if snippet and str(snippet).strip():
            evidence.append({"snippet": " ".join(str(snippet).split()), "page": actual_page(snippet, int(page or 0), pages),
                             "source": source, "field": path})

    year = (e.get("date") or "")[:4]
    meta = {"title": e.get("title") or m.get("title"), "doi": e.get("doi"), "year": int(year) if year.isdigit() else None,
            "authors": e.get("authors") or [], "journal": e.get("venue")}
    if evidence_only:
        from .passages import items_text, load_passages
        p = load_passages(m["record_id"])
        items_md = items_text(p) if p else (m.get("evidence_items_md") or "")
        note = {"level": "medium", "notes": "evidence shown, no label prefilled: judge from the items and the PDF"}
        for v in T.by_level("study"):
            meta[v["field"]] = [] if v["type"] == "table" else None
        meta["confidence"] = {g: dict(note) for g in ("design", "sample")}
        task = {v["field"]: None for v in T.by_level("task")}
        task.update({"evidence_items": items_md or None, "arms": [], "results": [],
                     "confidence": {g: dict(note) for g in ("task", "complexity")}})
        level_of = {v["field"]: v["level"] for v in T.VARIABLES}
        for it in (p or {}).get("items") or []:                        # every item under the fields it bears on
            if it.get("check") not in FOUND:
                continue
            tag = f"item {it['id']} ({it['kind']})"
            paths, lower = [], []
            for fld in it.get("bears_on") or []:
                lvl = level_of.get(fld)
                if lvl == "study":
                    paths.append(f"paper_metadata.{fld}")
                elif lvl == "task":
                    paths.append(f"tasks[0].{fld}")
                elif lvl in ("arm", "result"):
                    lower.append(f"{lvl}: {fld}")
            for path in paths:
                ev(it.get("text"), it.get("page"), path, tag)
            if lower or not paths:                                      # arm and row fields have no cells yet: on the task card
                ev(it.get("text"), it.get("page"), "tasks[0]", tag + (" \u2192 " + ", ".join(lower) if lower else ""))
        return {"paper_metadata": meta, "tasks": [task], "evidence": evidence, "source_pdf": f"{m['record_id']}.pdf"}
    if blind:
        # nothing of the model's record: one empty task (the coder adds arms and rows), every
        # confidence group rated once so the validator has nothing to say
        blind_conf = {"level": "medium", "notes": "blind extraction: nothing was prefilled"}
        for v in T.by_level("study"):
            meta[v["field"]] = [] if v["type"] == "table" else None       # an empty list counts as a value
        meta["confidence"] = {g: dict(blind_conf) for g in ("design", "sample")}
        empty_task = {v["field"]: None for v in T.by_level("task")}
        empty_task.update({"arms": [], "results": [], "confidence": {g: dict(blind_conf) for g in ("task", "complexity")}})
        return {"paper_metadata": meta, "tasks": [empty_task], "evidence": [], "source_pdf": f"{m['record_id']}.pdf"}
    for v in T.by_level("study"):
        if v["filled"] == "model":
            cell = study.get(v["field"])
            meta[v["field"]] = _other(cell, v)
            if isinstance(cell, dict) and cell.get("quote") and v["ev"] == "value":
                ev(cell["quote"], cell.get("page"), f"paper_metadata.{v['field']}")
        elif v["filled"] == "code":
            meta[v["field"]] = m.get("peer_reviewed")
        elif v["filled"] == "summary":
            if v["field"] == "summary":
                meta["summary"] = (summary or {}).get("summary")
            else:
                rows = []
                for k, s in enumerate((summary or {}).get("statements") or []):
                    rows.append({"statement": s["statement"], "result_ref": s.get("result_ref")})
                    if s["check"] in FOUND:
                        ev(s["quote"], s["page"], f"paper_metadata.evidence_statements[{k}]", "statement")
                meta["evidence_statements"] = rows
        elif v["filled"] == "human":
            meta[v["field"]] = None
    meta["confidence"] = _conf(study)
    _with_runs(meta, study, "study_notes")
    tasks = []
    for i, t in enumerate(rec.get("tasks") or []):
        at = f"tasks[{i}]"
        out = {}
        for v in T.by_level("task"):
            if v["filled"] == "human":
                out[v["field"]] = None
                continue
            if v["filled"] == "code":
                out[v["field"]] = m.get("evidence_items_md") if v["field"] == "evidence_items" else None
                continue
            cell = t.get(v["field"])
            out[v["field"]] = _other(cell, v)
            if isinstance(cell, dict) and cell.get("quote") and v["ev"] == "value":
                ev(cell["quote"], cell.get("page"), f"{at}.{v['field']}")
        d = t.get("task_description")
        if isinstance(d, dict) and d.get("quote"):
            ev(d["quote"], d.get("page"), at, "task")                           # the entry's own evidence
        out["confidence"] = _conf(t)
        _with_runs(out, t, "task_notes")
        arms = []
        for j, a in enumerate(t.get("arms") or []):
            aat = f"{at}.arms[{j}]"
            row = {}
            for v in T.by_level("arm"):
                cell = a.get(v["field"])
                row[v["field"]] = _other(cell, v)
                if isinstance(cell, dict) and cell.get("quote") and v["ev"] == "value":
                    ev(cell["quote"], cell.get("page"), f"{aat}.{v['field']}")
            d = a.get("arm_description")
            if isinstance(d, dict) and d.get("quote"):
                ev(d["quote"], d.get("page"), aat, "arm")
            row["confidence"] = _conf(a)
            _with_runs(row, a, "arm_notes")
            arms.append(row)
        results = []
        for j, r in enumerate(t.get("results") or []):
            rat = f"{at}.results[{j}]"
            row = {}
            for v in T.by_level("result"):
                row[v["field"]] = _other(r.get(v["field"]), v)
            row_cited = False
            for grp, (qk, pk) in S.QUOTE_GROUPS.items():
                if r.get(qk):
                    backed = [v["field"] for v in T.by_level("result") if v["qg"] == grp and r.get(v["field"]) is not None]
                    for fld in backed:
                        ev(r[qk], r.get(pk), f"{rat}.{fld}", grp)
                    if not row_cited:
                        ev(r[qk], r.get(pk), rat, grp)            # the row's own evidence: its first quote
                        row_cited = True
            row["confidence"] = _conf(r)
            _with_runs(row, r, "result_notes")
            results.append(row)
        out["arms"], out["results"] = arms, results
        tasks.append(out)
    return {"paper_metadata": meta, "tasks": tasks, "evidence": evidence, "source_pdf": f"{m['record_id']}.pdf"}


def read_imported():
    if not IMPORTED.exists():
        return {}
    with IMPORTED.open(encoding="utf-8") as f:
        return {r["record_id"]: r for r in csv.DictReader(f)}


def write_imports(ids=None, blind=False, force=False, out_dir=None, evidence_only=False):
    """out_dir: write somewhere else (a trial set for the interface) without touching imported.csv."""
    scratch = out_dir is not None
    out_dir = Path(out_dir) if out_dir else IMPORT
    out_dir.mkdir(parents=True, exist_ok=True)
    done = {} if scratch else read_imported()
    pool = load_pool()
    ids = ids or [p.stem for p in sorted(MODEL_DIR.glob("*.json"))]
    written, skipped, issues_total = [], [], 0
    try:
        sys.path.insert(0, str(Path("/Users/einsie0004/Documents/research/42_labelling_software/prod_pipeline copy")))
        from paperlens import preset_spec as PS  # type: ignore
        spec = PS.normalize(json.loads(PRESET_FILE.read_text()))
    except Exception:
        PS, spec = None, None
    for rid in ids:
        if rid in done and not force:
            skipped.append(rid)
            continue
        m = load_model(rid)
        if not m or m.get("status") != "done":
            continue
        _, pages = load_text(rid)
        obj = import_file(m, pool.get(rid) or {}, pages, load_summary(rid), blind=blind, evidence_only=evidence_only)
        if PS and spec:
            problems = [x for x in PS.validate_result(obj, spec) if x.get("code") not in ("missing_confidence",)]
            issues_total += len(problems)
            if problems:
                print(f"   {rid}: {len(problems)} validator issues, e.g. {problems[0]}")
        (out_dir / f"{rid}.json").write_text(json.dumps(obj, indent=1, ensure_ascii=False), encoding="utf-8")
        src = PDF / f"{rid}.pdf"
        if src.exists():
            shutil.copyfile(src, out_dir / f"{rid}.pdf")
        done[rid] = {"record_id": rid, "mode": "blind" if blind else "evidence" if evidence_only else "assisted", "prompt_hash": m.get("prompt_hash"),
                     "schema_hash": T.schema_hash(), "preset_version": PRESET_VERSION,
                     "written_at": time.strftime("%Y-%m-%dT%H:%M:%S")}
        written.append(rid)
    if scratch:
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
    ap.add_argument("--force", action="store_true")
    ap.add_argument("--out", help="write the import files to this folder instead, without recording them (a trial)")
    a = ap.parse_args()
    if a.preset:
        spec = write_preset()
        n = len(spec["paper"]["fields"]) + len(spec["entries"]["fields"]) + sum(len(c["fields"]) for c in spec["entries"]["children"])
        print(f"preset {PRESET_ID} v{PRESET_VERSION} ({n} fields, schema {T.schema_hash()}) -> {PRESET_FILE.relative_to(ROOT)} and .prompt.md")
        try:
            sys.path.insert(0, "/Users/einsie0004/Documents/research/42_labelling_software/prod_pipeline copy")
            from paperlens import preset_spec as PS  # type: ignore
            errs, warns = PS.validate(PS.normalize(json.loads(PRESET_FILE.read_text())))
            print(f"   Metalens validator: {len(errs)} errors, {len(warns)} warnings")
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
            written, skipped, issues = write_imports(ids, a.blind, a.force, a.out, a.evidence)
            where = Path(a.out) if a.out else IMPORT
            print(f"import files: {len(written)} written ({'blind' if a.blind else 'evidence only' if a.evidence else 'assisted'}), {len(skipped)} already "
                  f"imported (skipped; --force to rewrite), {issues} validator issues -> {where}/")
    return 0


if __name__ == "__main__":
    sys.exit(main())
