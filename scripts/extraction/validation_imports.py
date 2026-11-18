#!/usr/bin/env python3
"""Import files for the three validation workflows (validation_presets.py; the user's design, 18 Nov 2026), from the
four-pass records of labeling/split/:

  judgment   (a) the study-design fields empty, no evidence item at all (the pane stays empty, nothing is highlighted:
                 a stage is blind by what the import contains); (b) the units as extracted — tasks, arms, outcomes,
                 subgroups, horizons, estimands — one table each, the category and verdict columns empty, every row with
                 its own page tag (an evidence row on paper_metadata.<table>[k]); numbers in descriptions masked; (c) the
                 abstract's sentences (claims.json), numbers masked, with the unit (headlines.json) each was matched to.
  check      one exhibit per paper, drawn at random among those the estimates cite (seeded by the record id): its
                 transcription as the only evidence item, one row per cited cell with the value as printed and the unit.
  routed     the papers of labeling/split/routed.csv (route.py): every flag grouped by unit — the checks' codes on headline
                 estimates (fails and warns) and other main rows (fails), the runs' disagreements, the criteria the record
                 contradicts, the coders' flags from the check workflow.

    python3 -m scripts.extraction.validation_imports --preset
    python3 -m scripts.extraction.validation_imports --import --workflow judgment|check|routed [--ids FILE] [--out DIR]
    python3 -m scripts.extraction.validation_imports --push --workflow W --out DIR --title "W coder1" [--url http://127.0.0.1:8775] [--force]
    python3 -m scripts.extraction.validation_imports --selftest
"""
import argparse
import csv
import json
import random
import re
import sys
import time
from collections import Counter, defaultdict
from pathlib import Path

if __package__ in (None, ""):
    sys.path.insert(0, str(Path(__file__).resolve().parents[2]))
    __package__ = "scripts.extraction"

from ..screening.common import load_pool  # noqa: E402
from ..screening.fulltext_judge import load_text  # noqa: E402
from ..screening.fulltext_metalens import actual_page  # noqa: E402
from . import metalens as M  # noqa: E402
from . import pass_checks as PC  # noqa: E402
from . import route as R  # noqa: E402
from . import stability as ST  # noqa: E402
from . import taxonomy as T  # noqa: E402
from . import validation_presets as VP  # noqa: E402
from .checks import FOUND_ALL as FOUND, value_of  # noqa: E402

ROOT = T.ROOT
SPLIT = T.EXTRACTION / "split"
CORRECTIONS = T.EXTRACTION / "corrections"
CHECK_LOG = T.EXTRACTION / "metalens" / "check_exhibits.csv"
CHECK_SEED = "check-v1"
ROUTED_CAP = 60
SOFT_CODES = {"number_on_page_not_in_quote", "n_not_in_quote"}       # informational: the number is on the page, only not in the quoted cell
NUM = re.compile(r"(?<![A-Za-z_])[-−+]?\d[\d,.]*(?:\s?%)?")
MASKED = {"j_tasks": ("description",), "j_arms": ("what_it_got",), "j_outcomes": ("how_measured",), "j_headlines": ("sentence",)}


# ------------------------------------------------------------------ helpers
def mask_numbers(s):
    return NUM.sub("#", s) if isinstance(s, str) else s


def ev(evidence, snippet, page, path, source, pages):
    if not snippet:
        return
    evidence.append({"snippet": " ".join(str(snippet).split()), "page": actual_page(snippet, int(page or 0), pages), "source": source, "field": path})


def base_meta(e, m):
    year = (e.get("date") or "")[:4]
    return {"title": e.get("title") or m.get("title"), "doi": e.get("doi"), "year": int(year) if year.isdigit() else None,
            "authors": e.get("authors") or [], "journal": e.get("venue")}


def review_entry():
    return [{"review_id": "paper", "full_review": None, "full_review_why": None}]


def load_all(rid):
    sp = M.load_split(rid)
    if not sp:
        return None
    d = SPLIT / rid
    em = json.loads((d / "estimates.json").read_text(encoding="utf-8")) if (d / "estimates.json").exists() else {"estimates": []}
    claims = json.loads((d / "claims.json").read_text(encoding="utf-8")) if (d / "claims.json").exists() else {}
    heads = json.loads((d / "headlines.json").read_text(encoding="utf-8")) if (d / "headlines.json").exists() else {"units": [], "headlines": []}
    return sp, em, claims, heads


def arm_label(es, aid):
    for a in es.get("arms") or []:
        if a.get("arm_id") == aid:
            return a.get("label") or aid
    return aid


def measure_of(es, oid):
    for o in es.get("outcomes") or []:
        if o.get("outcome_id") == oid:
            return o.get("measure") or oid
    return oid


def unit_text(es, x):
    """An estimand in words: task · arm vs reference · outcome · subgroup · horizon."""
    return (f"{x.get('task_id')} · {arm_label(es, x.get('arm_id'))} vs {arm_label(es, x.get('vs_arm_id'))} · {measure_of(es, x.get('outcome_id'))}"
            f" · {x.get('subgroup') or 'full sample'} · {x.get('horizon') or 'post-treatment'}")


def contrast_rows(rec):
    """{estimate_id: row} over the record's contrast rows (the reference rows share the id; the contrast row wins)."""
    out = {}
    for t in rec.get("tasks") or []:
        for r in t.get("results") or []:
            eid = r.get("estimate_id") or r.get("estimate")
            if eid and (value_of(r.get("vs_arm")) or eid not in out):
                out[eid] = dict(r, _task=t.get("task_id"))
    return out


def row_quotes(r):
    parts = r.get("_quote_parts") or [[r.get("effect_quote") or r.get("stats_quote"), r.get("effect_page") or r.get("stats_page")]]
    return [(q, pg) for q, pg in parts if q]


# ------------------------------------------------------------------ (i) judgment
def judgment_file(rid, sp, em, claims, heads, e, pages):
    es, rec, m = sp["estimands"], sp["record"]["record"], sp["record"]
    meta = base_meta(e, m)
    for f in VP.design_fields():
        meta[f["name"]] = None
    meta["notes"] = None
    evidence = []
    tasks_of = defaultdict(set)
    for x in es.get("estimands") or []:
        tasks_of[("arm", x.get("arm_id"))].add(x.get("task_id")); tasks_of[("arm", x.get("vs_arm_id"))].add(x.get("task_id"))
        tasks_of[("outcome", x.get("outcome_id"))].add(x.get("task_id"))
    rows = []
    for t in es.get("tasks") or []:
        k = len(rows)
        rows.append({"task_id": t.get("task_id"), "name": t.get("name"), "description": mask_numbers(t.get("description")), "category": None, "verdict": None, "note": None})
        if t.get("check") in FOUND:
            ev(evidence, t.get("quote"), t.get("page"), f"paper_metadata.j_tasks[{k}]", "task", pages)
    meta["j_tasks"] = rows
    rows = []
    for a in es.get("arms") or []:
        k = len(rows)
        rows.append({"arm_id": a.get("arm_id"), "tasks": ", ".join(sorted(a.get("task_ids") or tasks_of[("arm", a.get("arm_id"))], key=ST.nat if hasattr(ST, "nat") else str)),
                     "label": a.get("label"), "what_it_got": mask_numbers(a.get("treatment")), "reference": bool(a.get("is_reference")),
                     "control_type": None, "ai_role": None, "verdict": None, "note": None})
        if a.get("check") in FOUND:
            ev(evidence, a.get("quote"), a.get("page"), f"paper_metadata.j_arms[{k}]", "arm", pages)
    meta["j_arms"] = rows
    rows = []
    for o in es.get("outcomes") or []:
        k = len(rows)
        rows.append({"outcome_id": o.get("outcome_id"), "tasks": ", ".join(sorted(tasks_of[("outcome", o.get("outcome_id"))], key=str)), "measure": o.get("measure"),
                     "how_measured": mask_numbers(o.get("how_measured")), "unit": o.get("unit"), "outcome_class": None, "finding_type": None, "verdict": None, "note": None})
        if o.get("check") in FOUND:
            ev(evidence, o.get("quote"), o.get("page"), f"paper_metadata.j_outcomes[{k}]", "outcome", pages)
    meta["j_outcomes"] = rows
    # subgroups and horizons: the distinct values over the estimands, the full sample and the default horizon left out
    for table, key, norm_fn in (("j_subgroups", "subgroup", ST.sg), ("j_horizons", "horizon", ST.hz)):
        seen, rows = {}, []
        for x in es.get("estimands") or []:
            v = x.get(key)
            if not v or not norm_fn(v):
                continue
            nk = norm_fn(v)
            if nk in seen:
                rows[seen[nk]]["_tasks"].add(x.get("task_id")); continue
            seen[nk] = len(rows)
            rows.append({key: v, "_tasks": {x.get("task_id")}, "verdict": None, "note": None, "_q": (x.get("quote"), x.get("page")) if x.get("check") in FOUND else None})
        for k, r in enumerate(rows):
            r["tasks"] = ", ".join(sorted(r.pop("_tasks"), key=str)); q = r.pop("_q")
            if q:
                ev(evidence, q[0], q[1], f"paper_metadata.{table}[{k}]", key, pages)
        meta[table] = [{key: r[key], "tasks": r["tasks"], "verdict": None, "note": None} for r in rows]
    # estimands with at least one estimate in the record
    by_est = contrast_rows(rec)
    with_rows = {r.get("estimand_id") for r in by_est.values()}
    rows = []
    for x in es.get("estimands") or []:
        if x.get("estimand_id") not in with_rows:
            continue
        k = len(rows)
        rows.append({"estimand_id": x.get("estimand_id"), "task": x.get("task_id"), "arm": arm_label(es, x.get("arm_id")), "vs_arm": arm_label(es, x.get("vs_arm_id")),
                     "outcome": measure_of(es, x.get("outcome_id")), "subgroup": x.get("subgroup") or "full sample", "horizon": x.get("horizon") or "post-treatment",
                     "verdict": None, "note": None})
        if x.get("check") in FOUND:
            ev(evidence, x.get("quote"), x.get("page"), f"paper_metadata.j_estimands[{k}]", "estimand", pages)
    meta["j_estimands"] = rows
    # the abstract's sentences with their matched unit
    units = heads.get("units") or []
    by_head = {u.get("headline"): u for u in units if u.get("headline")}
    by_key = {(u.get("kind"), u.get("task"), u.get("arm"), u.get("vs_arm")): u for u in units}
    def unit_words(u):
        return f"{u.get('task')} · {arm_label(es, u.get('arm'))} vs {arm_label(es, u.get('vs_arm'))} · {u.get('measure') or u.get('kind')} · {u.get('horizon') or 'post-treatment'}"
    rows = []
    for s_ in claims.get("sentences") or []:
        ids = list(s_.get("estimate_ids") or [])
        u = next((by_head[i] for i in ids if i in by_head), None)
        if u is None:
            for i in ids:
                r = by_est.get(i)
                if r:
                    key = (value_of(r.get("finding_type")) or value_of(r.get("outcome_class")) or "other", r.get("_task"), value_of(r.get("arm")), value_of(r.get("vs_arm")))
                    if key in by_key:
                        u = by_key[key]; break
        k = len(rows)
        rows.append({"sentence_id": s_.get("id"), "sentence": mask_numbers(s_.get("text")), "unit": unit_words(u) if u else "—", "verdict": None, "note": None})
        ev(evidence, s_.get("text"), s_.get("page"), f"paper_metadata.j_headlines[{k}]", "sentence", pages)
        if u and by_est.get(u.get("headline")):
            for q, pg in row_quotes(by_est[u["headline"]]):
                ev(evidence, q, pg, f"paper_metadata.j_headlines[{k}]", "estimate", pages)
    meta["j_headlines"] = rows
    meta["evidence_items"] = []
    return {"paper_metadata": meta, "review": review_entry(), "evidence": evidence, "source_pdf": f"{rid}.pdf"}


def judgment_leak(obj):
    """What a judgment import would show that it must not: a design value, an evidence item, a prefilled category or
    verdict, a digit in a masked cell."""
    meta, bad = obj["paper_metadata"], []
    for f in VP.design_fields():
        if meta.get(f["name"]) not in (None, [], ""):
            bad.append(f"design field {f['name']}")
    if meta.get("evidence_items"):
        bad.append("evidence items present")
    for table, cols in MASKED.items():
        for k, r in enumerate(meta.get(table) or []):
            for c in cols:
                if NUM.search(str(r.get(c) or "")):                   # a number; a digit inside a name (o1-preview, GPT-4o) is not one
                    bad.append(f"{table}[{k}].{c} carries a number")
            for c in ("category", "control_type", "ai_role", "outcome_class", "finding_type", "verdict"):
                if r.get(c) not in (None, ""):
                    bad.append(f"{table}[{k}].{c} prefilled")
    return bad


# ------------------------------------------------------------------ (ii) extraction check
def cited_exhibits(sp, em):
    """{exhibit id: (kind, exhibit, [(estimate, resolved)])} over the estimates whose source resolves to a table or figure."""
    ex = sp["exhibits"]; groups = {}
    for e in em.get("estimates") or []:
        r = PC.resolve_source(ex, e.get("source") or {}, PC.first_number(e.get("effect_value"), e.get("cell_as_printed"), e.get("effect_reported")))
        if r.get("kind") in ("tables", "figures") and r.get("table"):
            groups.setdefault(r["table"]["id"], (r["kind"], r["table"], []))[2].append((e, r))
    return groups


def pick_exhibit(rid, sp, em):
    groups = cited_exhibits(sp, em)
    if not groups:
        return None, groups
    return random.Random(f"{CHECK_SEED}:{rid}").choice(sorted(groups)), groups


def check_file(rid, sp, em, e, pages):
    es, rec, m = sp["estimands"], sp["record"]["record"], sp["record"]
    chosen, groups = pick_exhibit(rid, sp, em)
    if chosen is None:
        return None
    kind, x, ests = groups[chosen]
    by_est = contrast_rows(rec)
    estimands = {z.get("estimand_id"): z for z in es.get("estimands") or []}
    meta = base_meta(e, m)
    meta["notes"] = None
    panels = x.get("panels") or []
    meta["x_exhibit"] = f"{x.get('id')} (p. {x.get('page')}) · " + (f"{len(panels)} panel(s) · " if kind == "tables" else "figure · ") + f"{len(ests)} cited cell(s)"
    evidence, rows = [], []
    for est, r in sorted(ests, key=lambda er: (er[1].get("panel_i") or 0, er[1].get("row_i") if er[1].get("row_i") is not None else 9999, str(er[0].get("estimate_id")))):
        src = est.get("source") or {}
        if kind == "tables" and r.get("row_i") is not None:
            p_ = panels[r["panel_i"]]; row = p_["rows"][r["row_i"]]
            panel, row_label = p_.get("panel"), row[0] if row else src.get("row")
            column = (p_.get("header") or [None] * 99)[r["col_i"]] if r.get("col_i") is not None and r["col_i"] < len(p_.get("header") or []) else src.get("column")
            value = est.get("cell_as_printed") or est.get("effect_reported") or (str(r["cell"]) if r.get("cell") is not None else None)
        else:
            panel, row_label, column = (src.get("panel") if kind == "tables" else "—"), src.get("row"), src.get("column") or "—"
            value = est.get("cell_as_printed") or est.get("effect_reported")
            if kind == "figures" and not row_label:
                hit = next((n for n in x.get("numbers") or [] if est.get("effect_reported") and str(n.get("value")) == str(est.get("effect_reported"))), None)
                row_label = hit.get("label") if hit else None
        stats = [f"{lab} {est.get(k)}" for k, lab in (("n_ref", "ref n"), ("mean_ref", "ref mean"), ("sd_ref", "ref sd"), ("n_treat", "treat n"), ("mean_treat", "treat mean"), ("sd_treat", "treat sd"))
                 if est.get(k) is not None]
        z = estimands.get(est.get("estimand_id"))
        k = len(rows)
        rows.append({"estimate_id": est.get("estimate_id"), "panel": panel, "row_label": row_label, "column": column, "value_as_printed": value,
                     "se_as_printed": est.get("se_cell_as_printed"), "arm_stats": "; ".join(stats) or None,
                     "unit": unit_text(es, z) if z else f"estimand {est.get('estimand_id')}", "role": est.get("role"),
                     "value_ok": None, "mapping_ok": None, "note": None})
        rr = by_est.get(est.get("estimate_id"))
        quotes = row_quotes(rr) if rr else []
        if not quotes and est.get("quote"):
            quotes = [(est.get("quote"), est.get("page"))]
        for q, pg in quotes:
            ev(evidence, q, pg, f"paper_metadata.x_cells[{k}]", "estimate", pages)
    meta["x_cells"] = rows
    it = M.exhibit_item(x, kind)
    meta["evidence_items"] = [{"n": 1, "page": it["page"], "kind": "table", "text": it["text"], "note": it["note"], "bears_on": ["x_cells"]}]
    ev(evidence, it["locate"], it["page"], "paper_metadata.evidence_items", "item 1 (table)", pages)
    log = {"record_id": rid, "exhibit": chosen, "kind": kind, "n_cells": len(rows), "n_cited_exhibits": len(groups), "seed": CHECK_SEED}
    return {"paper_metadata": meta, "review": review_entry(), "evidence": evidence, "source_pdf": f"{rid}.pdf", "_log": log}


def log_check(entries):
    CHECK_LOG.parent.mkdir(parents=True, exist_ok=True)
    rows = {r["record_id"]: r for r in csv.DictReader(CHECK_LOG.open(encoding="utf-8"))} if CHECK_LOG.exists() else {}
    for e in entries:
        rows[e["record_id"]] = {k: str(v) for k, v in e.items()}
    with CHECK_LOG.open("w", newline="", encoding="utf-8") as f:
        w = csv.DictWriter(f, fieldnames=["record_id", "exhibit", "kind", "n_cells", "n_cited_exhibits", "seed"]); w.writeheader(); w.writerows(rows[k] for k in sorted(rows))


# ------------------------------------------------------------------ (iii) routed
def coder_check_flags(rid):
    """[(detail, estimate_id, note)] from the check workflow's corrections of this paper."""
    out = []
    for f in sorted(CORRECTIONS.glob(f"{rid}.*.check.json")) if CORRECTIONS.exists() else []:
        try:
            c = json.loads(f.read_text(encoding="utf-8"))
        except ValueError:
            continue
        coder = c.get("coder") or f.name.split(".")[1]
        rev = (c.get("human") or {}).get("review") or {}
        if str(rev.get("full_review")).lower() == "yes":
            out.append((f"{coder}: full review — {rev.get('full_review_why') or 'no reason given'}", None, None))
        for r in ((c.get("human") or {}).get("tables") or {}).get("x_cells") or []:
            bad = [k for k in ("value_ok", "mapping_ok") if str(r.get(k)).lower() == "no"]
            if bad:
                out.append((f"{coder}: {' and '.join(b.replace('_ok', '') for b in bad)} wrong", r.get("estimate_id"), r.get("note")))
    return out


def routed_file(rid, sp, em, heads, e, pages, routed_rows):
    es, rec, m = sp["estimands"], sp["record"]["record"], sp["record"]
    meta = base_meta(e, m)
    meta["notes"] = None
    lines = [f"{r['code']}: {r['detail']}" for r in routed_rows if r["record_id"] == rid and r["source"] != "info"]
    by_est = contrast_rows(rec)
    estimands = {z.get("estimand_id"): z for z in es.get("estimands") or []}
    heads_ids = set(heads.get("headlines") or [])
    mains = {eid for eid, r in by_est.items() if value_of(r.get("is_main")) is True}
    def group_of(eid):
        r = by_est.get(eid); z = estimands.get((r or {}).get("estimand_id"))
        return unit_text(es, z) if z else (f"{r.get('_task')} · {value_of(r.get('arm'))} vs {value_of(r.get('vs_arm'))}" if r else "paper")
    flags = []
    for eid, code, sev, msg, field in M.estimate_issues(sp):
        if not (eid in heads_ids or (eid in mains and sev == "fail")) or code in SOFT_CODES:
            continue
        r = by_est.get(eid) or {}
        kind = "unstable" if code in ("runs_disagree", "not_in_all_runs") else ("check_fail" if sev == "fail" else "check_warn")
        m_ = re.match(r"^([a-z_]+) = ([-−]?[\d.,]+)", msg or "")   # "sd = 1.6 does not appear …": the field and value the message names
        fld = m_.group(1) if m_ and m_.group(1) in r else (field if field in r else "effect_value")
        extracted = value_of(r.get(fld))
        if extracted is None and m_:
            extracted = m_.group(2)                               # the value sits on the reference row of the same estimate
        flags.append({"group": group_of(eid), "estimate_id": eid, "kind": kind, "code": code, "message": msg, "source": value_of(r.get("source")),
                      "extracted": None if extracted is None else str(extracted), "verdict": None, "corrected_value": None, "note": None})
    for r in routed_rows:
        if r["record_id"] == rid and r["source"] == "criterion":
            flags.append({"group": "paper", "estimate_id": None, "kind": "criterion", "code": r["code"], "message": r["detail"], "source": "the record",
                          "extracted": None, "verdict": None, "corrected_value": None, "note": None})
    for detail, eid, note in coder_check_flags(rid):
        flags.append({"group": group_of(eid) if eid else "paper", "estimate_id": eid, "kind": "coder_flag", "code": "coder_flag", "message": detail,
                      "source": value_of((by_est.get(eid) or {}).get("source")) if eid else "the check workflow", "extracted": None, "verdict": None,
                      "corrected_value": None, "note": note})
    order = {"criterion": 0, "coder_flag": 1, "check_fail": 2, "unstable": 3, "check_warn": 4}
    flags.sort(key=lambda f: (0 if f["group"] == "paper" else 1, f["group"], order.get(f["kind"], 9), str(f["estimate_id"]), str(f["code"])))
    if len(flags) > ROUTED_CAP:
        lines.append(f"{len(flags) - ROUTED_CAP} further flags not listed (cap {ROUTED_CAP}; the rest in review.md)")
        flags = flags[:ROUTED_CAP]
    meta["r_reasons"] = "\n".join(lines) or "no routing reason recorded"
    evidence = []
    for k, f in enumerate(flags):
        rr = by_est.get(f["estimate_id"]) if f["estimate_id"] else None
        for q, pg in (row_quotes(rr) if rr else []):
            ev(evidence, q, pg, f"paper_metadata.r_flags[{k}]", "estimate", pages)
    meta["r_flags"] = flags
    # the exhibits the flagged estimates cite, as items
    items, seen = [], set()
    for f in flags:
        src = value_of((by_est.get(f["estimate_id"]) or {}).get("source")) if f["estimate_id"] else None
        if not src:
            continue
        name = str(src).split(",")[0].strip()
        kind, x = PC.exhibit_of(sp["exhibits"], name)
        if x is None or x.get("id") in seen:
            continue
        seen.add(x.get("id"))
        it = M.exhibit_item(x, kind)
        items.append({"n": len(items) + 1, "page": it["page"], "kind": "table", "text": it["text"], "note": it["note"], "bears_on": ["r_flags"]})
        ev(evidence, it["locate"], it["page"], "paper_metadata.evidence_items", f"item {len(items)} (table)", pages)
    meta["evidence_items"] = items
    return {"paper_metadata": meta, "review": review_entry(), "evidence": evidence, "source_pdf": f"{rid}.pdf"}


# ------------------------------------------------------------------ writing
def write(workflow, ids=None, out_dir=None):
    out_dir = Path(out_dir) if out_dir else T.EXTRACTION / "metalens" / f"import_{workflow}"
    out_dir.mkdir(parents=True, exist_ok=True)
    PS, spec = M.metalens_spec(M.PRESET_DIR / f"{VP.PRESETS[workflow]}.json")
    pool = load_pool()
    routed_rows = list(csv.DictReader(R.ROUTED.open(encoding="utf-8"))) if R.ROUTED.exists() else []
    if ids is None:
        ids = R.routed_ids(routed_rows) if workflow == "routed" else [d.name for d in sorted(SPLIT.iterdir()) if (d / "record.json").exists()]
    written, skipped, issues, logs = [], [], 0, []
    for rid in ids:
        loaded = load_all(rid)
        if not loaded:
            print(f"   {rid}: no record; skipped"); skipped.append(rid); continue
        sp, em, claims, heads = loaded
        if M.unusable(sp):                                       # the import gate was built for the values workflow; here it only informs
            print(f"   {rid}: note, the record has {'; '.join(M.unusable(sp))}")
        _, pages = load_text(rid)
        e = pool.get(rid) or {}
        if workflow == "judgment":
            obj = judgment_file(rid, sp, em, claims, heads, e, pages)
            leak = judgment_leak(obj)
            assert not leak, f"{rid}: the judgment import shows what it must not: {leak[:5]}"
        elif workflow == "check":
            obj = check_file(rid, sp, em, e, pages)
            if obj is None:
                print(f"   {rid}: no estimate cites a table or figure; skipped"); skipped.append(rid); continue
            logs.append(obj.pop("_log"))
        else:
            obj = routed_file(rid, sp, em, heads, e, pages, routed_rows)
        issues += M.write_import_file(out_dir, rid, obj, spec, PS)
        written.append(rid)
    if logs:
        log_check(logs)
    print(f"import files: {len(written)} written ({workflow}), {len(skipped)} skipped, {issues} validator issues -> {out_dir}/")
    return written, skipped, issues


def selftest():
    assert mask_numbers("reduced time by 40% (n = 1,571; p < 0.01) in 2023") == "reduced time by # (n = #; p < #) in #"
    assert mask_numbers("GPT-4 and a 7-point scale") == "GPT-# and a #-point scale"
    assert mask_numbers(None) is None
    print("selftest ok")


def main() -> int:
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--preset", action="store_true"); ap.add_argument("--import", dest="do_import", action="store_true"); ap.add_argument("--push", action="store_true")
    ap.add_argument("--workflow", choices=sorted(VP.PRESETS)); ap.add_argument("--ids"); ap.add_argument("--out"); ap.add_argument("--title")
    ap.add_argument("--url", default="http://127.0.0.1:8775"); ap.add_argument("--force", action="store_true"); ap.add_argument("--selftest", action="store_true")
    a = ap.parse_args()
    if a.selftest:
        selftest(); return 0
    if a.preset:
        paths = VP.write_presets(); errs = VP.validate(paths); return 1 if errs else 0
    if not a.workflow:
        ap.error("--workflow is required")
    ids = [x for x in Path(a.ids).read_text().split() if x] if a.ids else None
    if a.do_import:
        write(a.workflow, ids, a.out)
    if a.push:
        from .metalens_push import push
        folder = Path(a.out) if a.out else T.EXTRACTION / "metalens" / f"import_{a.workflow}"
        title = a.title or f"{a.workflow} coder1"
        push(folder, title, VP.PRESETS[a.workflow], ids, a.force, a.url)
    return 0


if __name__ == "__main__":
    sys.exit(main())
