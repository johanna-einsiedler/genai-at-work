#!/usr/bin/env python3
"""Import files for the three validation workflows (validation_presets.py; the user's design, 18 Nov 2026), from the
four-pass records of labeling/split/ — and, since Metalens genai-work v4 (19 Nov 2026) retired the three presets for three
review TEMPLATES over the extraction record, the builder `pilot_fields` that sets the record's review fields (contract v20:
task_description, treatment, composite_of, claims, exhibits, exhibit_cells, flags, routed, route_reasons, triage_score) on an
assisted-split import (metalens.py --assisted-split, import_pilot/). The three builders below stay for datasets imported
under the retired presets:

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
from . import headlines as H  # noqa: E402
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
_END = r"\d+(?:\s*\([^()\n]{1,40}\))?"                                  # a scale endpoint with its anchor: "1 (very low)"
SCALE = re.compile(                                                        # numbers that describe a measurement scale stay (the user, 18 Nov 2026)
    r"(?:\b\d+\s*-?\s*point\b)"                                           # 7-point, 5 point
    r"|(?:\bout of \d+\b)"                                                 # out of 10
    r"|(?:\b(?:scales?|index|Likert|ratings?|rubric|rated)\b(?:\s*\([A-Z][A-Za-z]{1,6}\))?\s*(?:ranging\s+)?(?:\(|of|from|between)\s*"
    + _END + r"\s*(?:to|and|-|–|—|−)\s*" + _END + r"\)?)"                   # scale of 1 to 7, index (0-10), scale ranging from 1 (very low) to 5 (very high)
    r"|(?:" + _END + r"\s*(?:to|-|–|—|−)\s*" + _END + r"\s*(?:-?\s*point)?\s*(?:scale|Likert|index|rating|rubric|range)\b)",  # 1-7 scale, 0 to 10 scale
    re.I)
MASKED = {"j_tasks": ("task",), "j_arms": ("arm",), "j_outcomes": ("outcome",), "j_subgroups": ("subgroup",), "j_horizons": ("horizon",),
          "j_headlines": ("sentence", "task", "arms", "outcome", "subgroup", "horizon")}
UNIT_COLS = ("task", "arms", "outcome", "subgroup", "horizon")                 # j_headlines v4: the matched unit, one field each


# ------------------------------------------------------------------ helpers
def mask_numbers(s):
    """Every number replaced by #, except the ones that describe a measurement scale (its endpoints, its number of points):
    "scale of 1 to 7" stays, "rose from 3.2 to 4.1" does not. Masking twice changes nothing; judgment_leak relies on it."""
    if not isinstance(s, str):
        return s
    out, i = [], 0
    for m in SCALE.finditer(s):
        if m.start() < i:
            continue
        out.append(NUM.sub("#", s[i:m.start()])); out.append(m.group(0)); i = m.end()
    out.append(NUM.sub("#", s[i:]))
    return "".join(out)


def composite_groups(es):
    """The outcomes the extraction lists that aggregate other listed outcomes — an index, a composite, an overall or
    average score (headlines.COMPOSITE on the measure's name) — with the components found among the outcomes of the same
    tasks: a measure the index's description names, or one sharing the index's own noun ("Average grades" groups
    "Grades for originality"). Returns ({index_id: [component ids]}, {component_id: [index ids]}); an index whose
    components are not found is in the first map with an empty list. The headline rule treats these as the composite tier."""
    outs = es.get("outcomes") or []
    tasks_of = defaultdict(set)
    for x in es.get("estimands") or []:
        tasks_of[x.get("outcome_id")].add(x.get("task_id"))
    words = lambda t: {w for w in re.findall(r"[a-z][a-z\-]{3,}", str(t or "").lower()) if w not in GENERIC}
    is_index = lambda o: H.COMPOSITE.search(str(o.get("measure") or "")) and not re.search(r"\boverall,", str(o.get("measure") or ""), re.I)  # "Overall, the system…" is an item's wording
    indexes = [o for o in outs if is_index(o)]
    groups, part_of = {}, defaultdict(list)
    for o in indexes:
        oid = o.get("outcome_id"); desc = str(o.get("how_measured") or "").lower(); noun = words(o.get("measure"))
        aggregate = bool(H.AGGREGATE.search(str(o.get("measure") or "")))
        comps = []
        for c in outs:
            cid = c.get("outcome_id")
            if cid == oid or c in indexes or (tasks_of[oid] and tasks_of[cid] and not tasks_of[oid] & tasks_of[cid]):
                continue
            cw = words(c.get("measure"))
            hits = sum(1 for w in cw if re.search(rf"\b{re.escape(w)}", desc))
            named = bool(cw) and hits >= max(1, -(-2 * len(cw) // 3))                  # two thirds of its words in the index's description: "combining novelty, faithfulness, …"
            shared = aggregate and bool(noun & cw) and c.get("measure_kind") == o.get("measure_kind") and c.get("outcome_class") == o.get("outcome_class")   # "Average grades" — "Grades for …", the same kind of measure
            if named or shared:
                comps.append(cid); part_of[cid].append(oid)
        groups[oid] = comps
    return groups, part_of


GENERIC = {"score", "scores", "scale", "rating", "ratings", "rated", "index", "overall", "average", "mean", "total", "composite", "combined",
           "aggregate", "aggregated", "summary", "measure", "measures", "level", "rate", "number", "percent", "percentage", "share", "task",
           "tasks", "final", "global", "self", "reported", "perceived", "with", "from", "that", "this", "their", "between", "across", "based"}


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


def match_unit(ids, by_head, by_key, by_est):
    """The headline unit (headlines.json) a sentence's estimate ids point to: the unit whose headline estimate is among them,
    else a unit holding any of them through the record's rows, else None."""
    u = next((by_head[i] for i in ids if i in by_head), None)
    if u is None:
        for i in ids:
            r = by_est.get(i)
            if r:
                key = (value_of(r.get("finding_type")) or value_of(r.get("outcome_class")) or "other", r.get("_task"), value_of(r.get("arm")), value_of(r.get("vs_arm")))
                if key in by_key:
                    return by_key[key]
    return u


def matched_unit(es, by_est, task_name, u):
    """The matched unit, one cell each (judgment v4): task, arm vs reference, outcome, sample, horizon — the sample and the
    horizon from the headline estimate's row when the record has it (a headline unit is the full-sample tier), else the unit's."""
    r = by_est.get(u.get("headline")) or {}
    return {"task": task_name.get(u.get("task"), u.get("task")), "arms": f"{arm_label(es, u.get('arm'))} vs {arm_label(es, u.get('vs_arm'))}",
            "outcome": u.get("measure") or u.get("kind"), "subgroup": value_of(r.get("subgroup")) or "full sample",
            "horizon": value_of(r.get("horizon")) or u.get("horizon") or "post-treatment"}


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
    task_name = {t_.get("task_id"): (t_.get("name") or t_.get("task_id")) for t_ in es.get("tasks") or []}
    several = len(task_name) > 1
    def in_tasks(ids):
        names = [task_name.get(i, i) for i in sorted(ids, key=str)]
        return f"\nin: {'; '.join(names)}" if several and names else ""
    rows = []
    for t_ in es.get("tasks") or []:
        k = len(rows)
        rows.append({"task": mask_numbers(f"{t_.get('name')}\n{t_.get('description') or ''}".rstrip()), "task_type": None, "category": None, "verdict": None, "note": None})
        if t_.get("check") in FOUND:
            ev(evidence, t_.get("quote"), t_.get("page"), f"paper_metadata.j_tasks[{k}]", "task", pages)
    meta["j_tasks"] = rows
    rows = []
    for a in es.get("arms") or []:
        k = len(rows)
        rows.append({"arm": mask_numbers(f"{VP.arm_head(a)}\n{a.get('treatment') or ''}".rstrip() + in_tasks(a.get("task_ids") or tasks_of[("arm", a.get("arm_id"))])),
                     "category": None, "verdict": None, "note": None})
        if a.get("check") in FOUND:
            ev(evidence, a.get("quote"), a.get("page"), f"paper_metadata.j_arms[{k}]", "arm", pages)
    meta["j_arms"] = rows
    rows = []
    groups, part_of = composite_groups(es)
    measure_name = {o.get("outcome_id"): (o.get("measure") or o.get("outcome_id")) for o in es.get("outcomes") or []}
    for o in es.get("outcomes") or []:
        k = len(rows); oid = o.get("outcome_id")
        head = (VP.INDEX_MARK if oid in groups else "") + VP.outcome_head(o)
        text = f"{head}\n{o.get('how_measured') or ''}".rstrip()
        if oid in groups:                                           # (3) the user: an index and its components are both listed; say which is which
            text += f"\n{VP.INDEX_MARK}an index: groups {'; '.join(measure_name[c] for c in groups[oid])}" if groups[oid] else f"\n{VP.INDEX_MARK}an index or composite, by its name"
        if part_of.get(oid):
            text += f"\n{VP.INDEX_MARK}part of: {'; '.join(measure_name[i] for i in part_of[oid])}"
        rows.append({"outcome": mask_numbers(text + in_tasks(tasks_of[("outcome", oid)])), "category": None, "verdict": None, "note": None})
        if o.get("check") in FOUND:
            ev(evidence, o.get("quote"), o.get("page"), f"paper_metadata.j_outcomes[{k}]", "outcome", pages)
    meta["j_outcomes"] = rows
    # subgroups and horizons: the distinct values over the estimands, the full sample and the default horizon left out
    for table, key, norm_fn in (("j_subgroups", "subgroup", ST.sg), ("j_horizons", "horizon", ST.hz)):
        seen, rows = {}, []
        # the unit's own sentence where the estimand pass gave one (prompt f4f0947559 on: who is in the group, when it was measured);
        # else the sentence of the first estimand that carries the value
        own = {norm_fn(u.get("label")): u for u in es.get("subgroups" if key == "subgroup" else "horizons") or [] if u.get("label") and u.get("check") in FOUND}
        for x in es.get("estimands") or []:
            v = x.get(key)
            if not v or not norm_fn(v):
                continue
            nk = norm_fn(v)
            if nk in seen:
                rows[seen[nk]]["_tasks"].add(x.get("task_id")); continue
            seen[nk] = len(rows)
            u = own.get(nk)
            rows.append({key: v, "_tasks": {x.get("task_id")}, "_q": (u.get("quote"), u.get("page")) if u else (x.get("quote"), x.get("page")) if x.get("check") in FOUND else None})
        out_rows = []
        for k, r in enumerate(rows):
            if r["_q"]:
                ev(evidence, r["_q"][0], r["_q"][1], f"paper_metadata.{table}[{k}]", key, pages)
            out_rows.append({key: mask_numbers(r[key] + in_tasks(r["_tasks"])), "verdict": None, "note": None})
        meta[table] = out_rows
    # the abstract's sentences with their matched unit
    by_est = contrast_rows(rec)
    units = heads.get("units") or []
    by_head = {u.get("headline"): u for u in units if u.get("headline")}
    by_key = {(u.get("kind"), u.get("task"), u.get("arm"), u.get("vs_arm")): u for u in units}
    rows = []
    for s_ in claims.get("sentences") or []:
        if s_.get("kind") == "other":                              # front-matter caught with the abstract (a series disclaimer, keywords)
            continue
        ids = list(s_.get("estimate_ids") or [])
        u = match_unit(ids, by_head, by_key, by_est)
        k = len(rows)
        cells = matched_unit(es, by_est, task_name, u) if u else {c: None for c in UNIT_COLS}
        rows.append({"sentence": mask_numbers(s_.get("text") + ("" if u else "\n→ no unit matched")),
                     **{c: mask_numbers(cells[c]) for c in UNIT_COLS}, "verdict": None, "note": None})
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
                if mask_numbers(str(r.get(c) or "")) != str(r.get(c) or ""):   # a number the mask would still take; scale ranges and digits in names (GPT-4o) pass
                    bad.append(f"{table}[{k}].{c} carries a number")
            for c in ("task_type", "category", "verdict"):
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


def cell_of(kind, x, est, r):
    """(panel, row label, column, value as printed) of the cell an estimate cites in exhibit `x`, from the resolved source. The
    indices belong to the table the source resolved to (r["table"]), which is `x` unless two exhibits share an id."""
    src = est.get("source") or {}
    x = r.get("table") or x
    panels = x.get("panels") or []
    ok = (r.get("panel_i") is not None and r["panel_i"] < len(panels)
          and r.get("row_i") is not None and r["row_i"] < len(panels[r["panel_i"]].get("rows") or []))
    if kind == "tables" and ok:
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
    return panel, row_label, column, value


def cited_by_table(sp, em):
    """{id(exhibit object): (kind, exhibit, [(estimate, resolved)])}: cited_exhibits keyed by the exhibit itself rather than its id, so
    two exhibits that share an id ("Table 1" in the paper and in its appendix) keep their own cells."""
    ex = sp["exhibits"]; groups = {}
    for e in em.get("estimates") or []:
        r = PC.resolve_source(ex, e.get("source") or {}, PC.first_number(e.get("effect_value"), e.get("cell_as_printed"), e.get("effect_reported")))
        if r.get("kind") in ("tables", "figures") and r.get("table"):
            groups.setdefault(id(r["table"]), (r["kind"], r["table"], []))[2].append((e, r))
    return groups


def cited_order(ests):
    return sorted(ests, key=lambda er: (er[1].get("panel_i") or 0, er[1].get("row_i") if er[1].get("row_i") is not None else 9999, str(er[0].get("estimate_id"))))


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
    for est, r in cited_order(ests):
        panel, row_label, column, value = cell_of(kind, x, est, r)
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


def collect_flags(rid, sp, heads, routed_rows):
    """The flags of a paper in the routed order — the checks' fails and warns on headline estimates and fails on other main rows
    (SOFT_CODES left out), the runs' disagreements, the criteria the record contradicts (routed.csv), the coders' flags from the
    check corrections — each with group, estimate_id, kind, code, message, source, extracted and note."""
    es, rec = sp["estimands"], sp["record"]["record"]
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
                      "extracted": None if extracted is None else str(extracted), "note": None})
    for r in routed_rows:
        if r["record_id"] == rid and r["source"] == "criterion":
            flags.append({"group": "paper", "estimate_id": None, "kind": "criterion", "code": r["code"], "message": r["detail"], "source": "the record",
                          "extracted": None, "note": None})
    for detail, eid, note in coder_check_flags(rid):
        flags.append({"group": group_of(eid) if eid else "paper", "estimate_id": eid, "kind": "coder_flag", "code": "coder_flag", "message": detail,
                      "source": value_of((by_est.get(eid) or {}).get("source")) if eid else "the check workflow", "extracted": None, "note": note})
    order = {"criterion": 0, "coder_flag": 1, "check_fail": 2, "unstable": 3, "check_warn": 4}
    flags.sort(key=lambda f: (0 if f["group"] == "paper" else 1, f["group"], order.get(f["kind"], 9), str(f["estimate_id"]), str(f["code"])))
    return flags


def routed_file(rid, sp, em, heads, e, pages, routed_rows):
    es, rec, m = sp["estimands"], sp["record"]["record"], sp["record"]
    meta = base_meta(e, m)
    meta["notes"] = None
    lines = [f"{r['code']}: {r['detail']}" for r in routed_rows if r["record_id"] == rid and r["source"] != "info"]
    by_est = contrast_rows(rec)
    flags = [dict(f, verdict=None, corrected_value=None) for f in collect_flags(rid, sp, heads, routed_rows)]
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


# ------------------------------------------------------------------ the record's review fields (Metalens genai-work v4, 19 Nov 2026)
_TRIAGE = None
CRITERION_PATHS = {"C1_no_noai_reference": ("tasks[0].arms[0]", "tasks["), "C2_no_performance_outcome": ("tasks[0].outcomes", "tasks[0].results", "tasks["),
                   "C4_not_identified": ("study.research_design", "study.identification_strategy", "study."),
                   "C5_all_sizes_below_200": ("study.sample_size", "tasks[0].arms[0].n_arm", "tasks["),
                   "C5_size_not_settled": ("study.sample_size", "tasks[0].arms[0].n_arm", "tasks[")}   # what locates a criterion flag


def _int(x):
    try:
        return int(x) if x not in (None, "") else None
    except (TypeError, ValueError):
        return None


def routed_rows():
    return list(csv.DictReader(R.ROUTED.open(encoding="utf-8"))) if R.ROUTED.exists() else []


def triage_max(rid):
    """The highest triage score among the paper's rows in labeling/split/triage.csv, or None when it has none."""
    global _TRIAGE
    if _TRIAGE is None:
        _TRIAGE = {}
        f = SPLIT / "triage.csv"
        for r in (csv.DictReader(f.open(encoding="utf-8")) if f.exists() else []):
            try:
                v = float(r.get("score") or 0)
            except ValueError:
                continue
            _TRIAGE[r["record_id"]] = max(_TRIAGE.get(r["record_id"], v), v)
    return _TRIAGE.get(rid)


def study_quote(m, prefixes):
    """The record's first stored quote (record.json `quotes`) whose path starts with one of `prefixes`, else its first quote at
    all: what locates a paper-level flag (a criterion, a coder's flag without an estimate) in the PDF."""
    qs = [q for q in m.get("quotes") or [] if q.get("quote")]
    for pre in prefixes:
        for q in qs:
            if str(q.get("path") or "").startswith(pre):
                return q.get("quote"), q.get("page")
    return (qs[0].get("quote"), qs[0].get("page")) if qs else (None, None)


def pilot_fields(obj, rid, sp, pages):
    """The review fields of the extraction contract v20 (Metalens genai-work v4: the three retired passes became review templates
    over the record), set on an assisted-split import from the files the pipeline writes under labeling/split/<rid>/ — a port
    of the three builders above, nothing newly computed:
      tasks[].task_description, arms[].treatment   estimands.json, by id (the reference arm keeps its sentence too: the judgment
                                                   template shows an arm as its label and this text)
      outcomes[].composite_of                      composite_groups: the component measures' names
      claims                                       claims.json's abstract sentences that were assigned an estimate (the rest and
                                                   kind "other" skipped; the user, 19 Nov 2026), VERBATIM — the judgment
                                                   template masks the digits itself — with kind "abstract" (the template shows only
                                                   those rows) and the unit the headline rule matched (headlines.json), unmasked
      exhibits                                     every table and figure of exhibits.json with n_cited from the estimates that
                                                   resolve to it: the check task draws one per paper among n_cited > 0, seeded by the
                                                   paper, in place of pick_exhibit and check_exhibits.csv
      exhibit_cells                                one row per cited cell of every cited exhibit (not only a drawn one)
      flags                                        collect_flags (the routed loop) with flag_id and page
      routed, route_reasons, triage_score          routed.csv (source not info) and the paper's highest triage score
    Claims, exhibits and flags carry one evidence row per row (the contract says evidence: row); the drawn exhibit's cells need
    none. Each cited exhibit's transcription joins evidence_items bearing on both exhibit tables. No row carries _rid: Metalens
    assigns the ids at ingest, and the coders' answers are keyed by them."""
    d = SPLIT / rid
    load = lambda name, default: json.loads((d / name).read_text(encoding="utf-8")) if (d / name).exists() else default   # noqa: E731
    em, claims, heads = load("estimates.json", {"estimates": []}), load("claims.json", {}), load("headlines.json", {"units": [], "headlines": []})
    es, rec, m = sp["estimands"], sp["record"]["record"], sp["record"]
    meta, evidence = obj["paper_metadata"], obj["evidence"]
    # the units' own words
    desc = {t.get("task_id"): t.get("description") for t in es.get("tasks") or []}
    arms2 = {a.get("arm_id"): a for a in es.get("arms") or []}
    outs2 = {o.get("outcome_id"): o for o in es.get("outcomes") or []}
    groups, _ = composite_groups(es)
    measure_name = {o.get("outcome_id"): (o.get("measure") or o.get("outcome_id")) for o in es.get("outcomes") or []}
    for i, t in enumerate(obj.get("tasks") or []):
        t["task_description"] = desc.get(t.get("task_id"))
        for j, a in enumerate(t.get("arms") or []):
            a2 = arms2.get(a.get("arm_id")) or {}
            a["treatment"] = a2.get("treatment")
            if a["treatment"] and a2.get("check") in FOUND:                   # the value's own citation: the arm's pass-2 sentence
                ev(evidence, a2.get("quote"), a2.get("page"), f"tasks[{i}].arms[{j}].treatment", "arm", pages)
        for j, o in enumerate(t.get("outcomes") or []):
            comps = [measure_name.get(c, c) for c in groups.get(o.get("outcome_id")) or []]
            o["composite_of"] = comps or None                                  # an empty list would count as a value
            o2 = outs2.get(o.get("outcome_id")) or {}
            if comps and o2.get("check") in FOUND:
                ev(evidence, o2.get("quote"), o2.get("page"), f"tasks[{i}].outcomes[{j}].composite_of", "outcome", pages)
    # the abstract's sentences with the unit each was matched to
    by_est = contrast_rows(rec)
    task_name = {t_.get("task_id"): (t_.get("name") or t_.get("task_id")) for t_ in es.get("tasks") or []}
    units = heads.get("units") or []
    by_head = {u.get("headline"): u for u in units if u.get("headline")}
    by_key = {(u.get("kind"), u.get("task"), u.get("arm"), u.get("vs_arm")): u for u in units}
    rows = []
    for s_ in claims.get("sentences") or []:
        ids = [str(i) for i in s_.get("estimate_ids") or []]
        if s_.get("kind") == "other" or not ids:                   # front-matter caught with the abstract; a sentence no estimate was
            continue                                               # assigned to (the user, 19 Nov 2026: only the assigned ones are judged)
        u = match_unit(ids, by_head, by_key, by_est)
        cells = matched_unit(es, by_est, task_name, u) if u else {c: None for c in UNIT_COLS}
        r = by_est.get(u.get("headline")) if u else None
        k = len(rows)
        rows.append({"claim_id": str(s_.get("id") or f"A{k + 1}"), "sentence": s_.get("text"), "page": _int(s_.get("page")), "kind": "abstract",
                     "estimate_ids": ids, "estimand_id": value_of(r.get("estimand_id")) if r else None, **cells})
        ev(evidence, s_.get("text"), s_.get("page"), f"paper_metadata.claims[{k}]", "sentence", pages)
        for q, pg in (row_quotes(r) if r else []):
            ev(evidence, q, pg, f"paper_metadata.claims[{k}]", "estimate", pages)
    meta["claims"] = rows
    # every exhibit, the cited ones with their cells and their transcription as an item
    cited = cited_by_table(sp, em)
    estimands = {z.get("estimand_id"): z for z in es.get("estimands") or []}
    items = list(meta.get("evidence_items") or [])
    n_item = max((int(it.get("n") or 0) for it in items), default=0)
    ex_rows, cell_rows = [], []
    for kind in ("tables", "figures"):
        for x in sp["exhibits"].get(kind) or []:
            xid = x.get("id"); hit = cited.get(id(x)); panels = x.get("panels") or []
            n_cells = sum(max(len(r_) - 1, 0) for p_ in panels for r_ in p_.get("rows") or []) if kind == "tables" else len(x.get("numbers") or [])
            k = len(ex_rows)
            ex_rows.append({"exhibit_id": xid, "kind": "table" if kind == "tables" else "figure", "page": _int(x.get("page")), "caption": x.get("caption"),
                            "panels": [p_.get("panel") for p_ in panels if p_.get("panel")], "n_cells": n_cells, "n_cited": len(hit[2]) if hit else 0})
            it = M.exhibit_item(x, kind)
            ev(evidence, it["locate"], it["page"], f"paper_metadata.exhibits[{k}]", "exhibit", pages)
            if not hit:
                continue
            n_item += 1
            items.append({"n": n_item, "page": it["page"], "kind": "table", "text": it["text"], "note": it["note"], "bears_on": ["exhibits", "exhibit_cells"]})
            ev(evidence, it["locate"], it["page"], "paper_metadata.evidence_items", f"item {n_item} (table)", pages)
            for est, r in cited_order(hit[2]):
                panel, row_label, column, value = cell_of(kind, x, est, r)
                z = estimands.get(est.get("estimand_id"))
                cell_rows.append({"exhibit_id": xid, "panel": panel, "row_label": row_label, "column": column, "value_as_printed": value,
                                  "se_as_printed": est.get("se_cell_as_printed"), "is_se": False, "arm_stats": False,
                                  "estimate_id": est.get("estimate_id"), "estimand_id": est.get("estimand_id"),
                                  "estimand_text": unit_text(es, z) if z else None, "role": "contrast"})
    meta["exhibits"], meta["exhibit_cells"], meta["evidence_items"] = ex_rows, cell_rows, items
    # the flags, the routing and the triage
    rr = routed_rows()
    reasons = sorted({r["code"] for r in rr if r["record_id"] == rid and r["source"] != "info"})
    flags = []
    for k, f in enumerate(collect_flags(rid, sp, heads, rr)):
        est = by_est.get(f["estimate_id"]) if f["estimate_id"] else None
        quotes = [(q, pg) for q, pg in (row_quotes(est) if est else []) if q]
        if not quotes:
            q, pg = study_quote(m, CRITERION_PATHS.get(f["code"]) or ("study.",))
            quotes = [(q, pg)] if q else []
        flags.append({"flag_id": f"F{k + 1}", "group": f["group"], "estimate_id": f["estimate_id"], "kind": f["kind"], "code": f["code"],
                      "message": f["message"] + (f" — {f['note']}" if f.get("note") else ""), "source": f["source"], "extracted": f["extracted"],
                      "page": actual_page(quotes[0][0], _int(quotes[0][1]) or 0, pages) if quotes else None})
        for q, pg in quotes:
            ev(evidence, q, pg, f"paper_metadata.flags[{k}]", "estimate" if est else "study", pages)
    meta["flags"], meta["routed"], meta["route_reasons"], meta["triage_score"] = flags, bool(reasons), reasons, triage_max(rid)
    return obj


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
    assert mask_numbers("GPT-4 and a 7-point scale") == "GPT-# and a 7-point scale"      # a scale's own numbers stay (18 Nov 2026)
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
