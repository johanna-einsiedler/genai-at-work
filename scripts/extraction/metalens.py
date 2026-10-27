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
PRESET_VERSION = 8          # bumped with every change of the taxonomy schema or the preset


def _field(v):
    f = {"name": v["field"], "type": v["type"], "label": v["label"], "help": T.help_text(v["field"], v["level"], with_options=False)}
    # no `required` flags: Metalens would report a blind record's empty cells as "structural issues
    # in the model output"; which fields must be filled is checked by checks.py on the model side
    if v["options"]:
        opts = v["options"]
        if v["open"] and v["type"] == "multi":
            opts = [o for o in opts if o["code"] != "other"]       # the free term typed by the coder IS the other
        f["options"] = [{"value": o["code"], "label": o["label"], **({"help": " ".join(o["definition"].split())} if o.get("definition") else {})}
                        for o in opts]                                  # the definition shows as a tooltip
        if v["open"]:
            f["allow_other"] = True
    if v["columns"]:
        f["columns"] = [{"name": c["name"], "type": c.get("type", "string"), "label": c.get("label") or c["name"],
                         **{k: c[k] for k in ("help", "options", "verbatim", "required") if c.get(k)}} for c in v["columns"]]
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


GROUP_HELP = {"design": "scale, research and identification design, data source, unit of analysis, sample size, period",
              "task": "what the task was, its category, occupation and work activities",
              "complexity": "the four descriptive fields the complexity scores are given from",
              "arm": "the conditions of the task: what the reference arm is, who the arm's people are, the tool and its role, what the arm got",
              "results": "the result rows: measure, subgroup, horizon, the numbers and their quotes"}
GROUP_SCOPE = {"design": "paper", "task": "entry", "complexity": "entry", "arm": "child", "results": "child"}
CHILD_OF = {"arm": "arms", "result": "results"}


def review_stages():
    """display.review.stages for the Metalens stages layout, from taxonomy.STAGES: a stage names
    paper fields, entry fields (with, on the tasks stage, the arms under each task), or one child
    and its fields; the stage with the arms carries the copy rule and one auto id per level."""
    out = []
    for st in T.STAGES:
        d = {"id": st["id"], "label": st["label"]}          # the instruction stays in the codebook and the prompt, not on the panel
        if st["level"] == "study":
            d["paper_fields"] = list(st["fields"])
        elif st["level"] == "task":
            d["fields"] = list(st["fields"])
            if st.get("child_fields"):
                d["child"], d["child_fields"] = CHILD_OF[st["child_level"]], list(st["child_fields"])
        else:
            d["child"], d["child_fields"] = CHILD_OF[st["level"]], list(st["fields"])
        for k in ("auto_id", "copy_from_sibling"):
            if st.get(k):
                d[k] = json.loads(json.dumps(st[k]))
        out.append(d)
    return out


def build_spec():
    shown = lambda lvl: [v for v in T.by_level(lvl) if not v.get("hidden")]     # hidden: the model fills it, the coder never sees it
    paper = [_field(v) for v in shown("study")]
    task = [_field(v) for v in shown("task")]
    arms = [_field(v) for v in shown("arm")]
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
                        {"key": "results", "label": "Result", "help": "one row per arm × measure × subgroup × horizon; "
                         "reference-arm rows carry n, mean, sd only", "evidence": "row", "fields": results}]},
        "confidence": {"levels": ["high", "medium", "low"], "notes": True, "groups": groups},
        "display": {
            "tabs": [
                {"id": "results", "label": "Results", "fields": ["results"]},
                {"id": "arms", "label": "Arms", "fields": ["arms"]},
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


def write_preset():
    PRESET_DIR.mkdir(parents=True, exist_ok=True)
    spec = build_spec()
    PRESET_FILE.write_text(json.dumps(spec, indent=2, ensure_ascii=False) + "\n", encoding="utf-8")
    prompt_md = S.PROMPT_FILE.read_text(encoding="utf-8") if S.PROMPT_FILE.exists() else S.system_prompt()
    note = "<!-- the extraction runs outside Metalens (scripts/extraction/extract.py); this is its prompt, for reading -->\n\n"
    (PRESET_DIR / f"{PRESET_ID}.prompt.md").write_text(note + prompt_md, encoding="utf-8")
    # the same preset with the staged, evidence-first review layout (Metalens branch stages-layout):
    # the record is built stage by stage (taxonomy.STAGES), each stage opening with its instruction
    # and the reader's items that bear on its fields. The items are a TABLE on the paper — one row
    # per item, its text flagged verbatim so public copies cut it.
    ev = json.loads(json.dumps(spec))
    ev["id"] = f"{PRESET_ID}-evidence"
    ev["meta"]["title"] = spec["meta"]["title"] + " — staged review"      # its own title: a coder's account keeps one copy per title
    ev["display"]["review"] = {"layout": "stages", "items": "evidence_items", "stages": review_stages()}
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
    """A coder sees the proposed term in place of `other` (allow_other lets the value stand): an
    enum shows 'other: term'; a multi list carries the term itself as one of its values."""
    val = value_of(cell)
    term = (cell.get("proposed") or "").strip() if isinstance(cell, dict) else ""
    if v["open"] and term and v["type"] == "enum" and val == "other":
        return "other: " + term
    if v["open"] and term and v["type"] == "multi" and isinstance(val, list) and "other" in val:
        return [term if x == "other" else x for x in val]
    return val


def import_file(m, e, pages, summary=None, blind=False, evidence_only=False):
    """blind: nothing of the model and no evidence; evidence_only: the reader's items (passages
    and tables) shown and highlighted, no label prefilled and no task; else the model's record
    with every cell's evidence tagged with the item it cites. In every mode the items sit in the
    paper-level table `evidence_items` (empty when blind) and each found item has one evidence
    row of its own, so the stages layout can list it with a jump into the PDF."""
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
            if v["field"] in ("period_start", "period_end"):
                meta[v["field"]] = normalize_date(meta[v["field"]])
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
            meta[v["field"]] = None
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
                out[v["field"]] = None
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
                ids = r.get(f"{grp}_items") or []
                if not ids and not r.get(qk):
                    continue
                backed = [v["field"] for v in T.by_level("result") if v["qg"] == grp and r.get(v["field"]) is not None]
                fb = {"quote": r.get(qk), "page": r.get(pk)}
                for fld in backed:
                    ev_items(ids, f"{rat}.{fld}", fallback=fb)
                if not row_cited:
                    ev_items(ids, rat, fallback=fb)                 # the row's own evidence: its first group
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
            for name in (PRESET_FILE, PRESET_DIR / f"{PRESET_ID}-evidence.json"):
                try:
                    errs, warns = PS.validate(PS.normalize(json.loads(name.read_text())))
                except PS.SpecError as ex:                       # an older Metalens checkout: say so, do not stop
                    errs, warns = [str(ex)], []
                print(f"   Metalens validator, {name.name}: {len(errs)} errors, {len(warns)} warnings")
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
