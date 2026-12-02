#!/usr/bin/env python3
"""Build the canonical dataset: the frozen model records with the coders' corrections applied,
categories mapped to the current taxonomy, checks re-run, Hedges' g computed, peer_reviewed
filled from the pool.

    python3 -m scripts.extraction.merge [--strict]

Inputs: labeling/model/<rid>.json (extract.py), summaries/<rid>.json,
complexity/<rid>.json, corrections/<rid>.<coder>.json (pull.py), taxonomy/mapping.csv
(taxonomy_update.py --accept), sampling_frame.csv (sampling_frame.py), the screening pool.
Model values are never edited in place: the corrections are a layer applied here, every time.

A paper's final record is the coder's when a coder reviewed it (every task verified or
flagged); the adjudicated file <rid>.adjudicated.json wins over coders, and the sampling
frame's primary coder over a second coder. Otherwise the final record is the model's.

Outputs in labeling/dataset/: study.csv, tasks.csv, arms.csv, results.csv (with g,
g_lo, g_hi, g_source), cells.csv (one row per cell: model value, human value, corrected),
checks.csv (issues on the final records), statements.csv, papers.csv (stage per paper) and
dataset.json (the nested final records). --strict exits 1 when a final record fails a check.
"""

import argparse
import csv
import json
import re
import math
import sys
from pathlib import Path

if __package__ in (None, ""):
    sys.path.insert(0, str(Path(__file__).resolve().parents[2]))
    __package__ = "scripts.extraction"

from ..screening.common import load_pool  # noqa: E402
from . import checks as C  # noqa: E402
from . import taxonomy as T  # noqa: E402
from .complexity import load_complexity  # noqa: E402
from .records import all_records  # noqa: E402
from .pull import CORRECTIONS, ekey, norm_s, plain  # noqa: E402
from .relabel import load_relabel  # noqa: E402
from .summarize import load_summary  # noqa: E402

DATASET = T.EXTRACTION / "dataset"
MAPPING = T.TAX / "mapping.csv"
FRAME = T.EXTRACTION / "sampling_frame.csv"
PREPRINT_VENUES = ("ssrn", "social science research network", "zenodo", "research square", "medrxiv", "biorxiv",
                   "arxiv", "open science framework", "osf", "nber", "cesifo", "iza", "econstor", "psyarxiv",
                   "preprints.org", "authorea", "working paper")
PEER_TYPES = {"article", "conference-paper", "book-chapter", "review"}


# ------------------------------------------------------------------ inputs

def load_mapping():
    """{(field, normalised term): code}"""
    out = {}
    if MAPPING.exists():
        with MAPPING.open(encoding="utf-8") as f:
            for r in csv.DictReader(f):
                out[(r["field"], norm_s(r["term"]))] = r["code"]
    return out


def load_frame():
    """Per paper, from the unit-level frame (sampling_frame.py): stratum (T if any unit is T), the sampled units, the coders."""
    if not FRAME.exists():
        return {}
    out = {}
    with FRAME.open(encoding="utf-8") as f:
        for r in csv.DictReader(f):
            if not r.get("task_id"):
                continue
            d = out.setdefault(r["record_id"], {"record_id": r["record_id"], "stratum": "U", "pi": "", "primary": "", "second": "", "sampled_units": [], "n_units": 0})
            d["n_units"] += 1
            if r.get("stratum") == "T":
                d["stratum"] = "T"
            if str(r.get("sampled")) == "1":
                d["sampled_units"].append((r["task_id"], r["outcome_id"], r["subgroup"], r.get("pi")))
                d["primary"] = d["primary"] or r.get("primary", ""); d["second"] = d["second"] or r.get("second", "")
    return out


def corrections_for(rid, frame_row):
    """The correction file that decides the paper: adjudicated > the frame's primary coder >
    any single reviewed file; also every file, for cells.csv."""
    files = sorted(CORRECTIONS.glob(f"{rid}.*.json"))
    all_ = []
    for p in files:
        try:
            all_.append(json.loads(p.read_text(encoding="utf-8")))
        except json.JSONDecodeError:
            continue
    adj = next((c for c in all_ if c.get("coder") == "adjudicated"), None)
    if adj:
        return adj, all_
    primary = (frame_row or {}).get("primary")
    reviewed = [c for c in all_ if c.get("reviewed")]
    pri = next((c for c in reviewed if c.get("coder") == primary), None)
    return pri or (reviewed[0] if reviewed else None), all_


NOT_A_VENUE = ("repository", "dspace", "ebooks", "discussion paper", "repec", "research papers in economics", "thesis", "theses", "dissertation")
UNREVIEWED_TYPES = {"preprint", "working-paper", "report", "dissertation", "book", "other", "conference-abstract"}


def _reviewed_venue(v):
    """A venue's name that is a journal's or a conference's: not a preprint server, a working-paper series or a repository."""
    v = (v or "").lower()
    return bool(v) and not any(re.search(r"(?<![a-z])" + re.escape(x) + r"(?![a-z])", v) for x in PREPRINT_VENUES + NOT_A_VENUE)


def peer_reviewed(e):
    """yes | no | predatory_journal for a pool record, from what the bibliographic databases say of it at the search: yes when
    one of its venues is a journal or a conference (not a preprint server, a working-paper series or a repository) and
    its document types name an article or a conference paper, or name nothing; no for a preprint, a working paper, a
    report, a thesis. A record merged from several versions counts by its published one. Until 30 Nov 2026 only the
    first venue counted and a record without a document type was "no" (five journal articles and a conference paper of
    the 115 extracted papers), and "iza" was found in "organization"."""
    if not e:
        return None
    if e.get("predatory_list"):
        return "predatory_journal"
    venues = [v for v in [e.get("venue")] + list(e.get("venues") or []) if v]
    types = set(e.get("doc_types") or [])
    if not any(_reviewed_venue(v) for v in venues):
        return "no"
    return "yes" if (types & PEER_TYPES) or not (types & UNREVIEWED_TYPES) else "no"


# ------------------------------------------------------------------ the final record

def apply_relabel(rec, rid, source, issues):
    """Relabelled open fields (relabel.py) under the current taxonomy: applied when the final
    record is the model's; listed, never applied, when a coder set the cell."""
    rl = load_relabel(rid)
    n = 0
    if not rl:
        return 0
    for field, d in (rl.get("fields") or {}).items():
        if d.get("schema_hash") != T.schema_hash():
            continue
        for c in d.get("cells") or []:
            node = rec
            try:
                for seg in c["path"].replace("]", "").replace("[", ".").split("."):
                    node = node[int(seg)] if seg.isdigit() else node[seg]
            except (KeyError, IndexError, TypeError):
                continue
            if node.get(field) == c["value"]:
                continue
            if source == "model":
                node[field] = c["value"]
                if c.get("proposed"):
                    node.setdefault("_proposed", {})[field] = c["proposed"]
                n += 1
            else:
                issues.append({"path": f"{c['path']}.{field}", "code": "relabel_differs_from_coder", "severity": "warn",
                               "message": f"relabel under the current taxonomy says {c['value']!r}, the coder {node.get(field)!r}"})
    return n


def apply_mapping(rec, mapping):
    """`other` + proposed term -> the accepted code, for every open field; the term stays in
    `_proposed`. Returns the number of cells mapped."""
    n = 0

    def node(d, level):
        nonlocal n
        for v in T.by_level(level):
            if not v["open"]:
                continue
            val = d.get(v["field"])
            term = (d.get("_proposed") or {}).get(v["field"])
            if v["type"] == "enum" and val == "other" and term:
                code = mapping.get((v["field"], norm_s(term)))
                if code:
                    d[v["field"]] = code
                    n += 1
            elif v["type"] == "multi" and isinstance(val, list) and "other" in val and term:
                code = mapping.get((v["field"], norm_s(term)))
                if code:
                    d[v["field"]] = [code if x == "other" else x for x in val]
                    n += 1
    node(rec["study"], "study")
    for t in rec["tasks"]:
        node(t, "task")
        for a in t.get("arms") or []:
            node(a, "arm")
        for r in t.get("results") or []:
            node(r, "result")
    return n


HIDDEN = ("confidence", "_proposed", "_runs", "evidence_items", "outcomes", "model_estimands", "model_estimates")

SAMPLE_FIELDS = ("sample_population_type", "sample_expertise", "sample_representativeness", "countries")
REPR_RANK = {"non_representative_sample": 0, "representative_sample": 1, "population_wide": 2}


def derive_study(rec):
    """Study-level labels derived from the arms and rows, for the dashboard and the manuscript
    table: the arms' expertise (one value, else `mixed`), population types (distinct, joined),
    countries (union), the least representative arm's representativeness, the finding types
    over the rows, how AI enters (over the treatment arms)."""
    arms = [a for t in rec["tasks"] for a in t.get("arms") or []]
    rows = [r for t in rec["tasks"] for r in t.get("results") or []]

    def distinct(field):
        seen = []
        for a in arms:
            v = a.get(field)
            for x in (v if isinstance(v, list) else [v]):
                if x is not None and x not in seen:
                    seen.append(x)
        return seen
    exp = distinct("sample_expertise")
    rep = distinct("sample_representativeness")
    return {"sample_expertise": exp[0] if len(exp) == 1 else ("mixed" if exp else None),
            "sample_population_type": distinct("sample_population_type") or None,
            "countries": distinct("countries") or None,
            "sample_representativeness": min(rep, key=lambda x: REPR_RANK.get(x, 0)) if rep else None,
            "finding_types": sorted({r.get("finding_type") for r in rows if r.get("finding_type")}) or None,
            "ai_measure": sorted({a.get("ai_measure") for a in arms if a.get("ai_measure") and not a.get("is_baseline")}) or None}


def runs_cols(obj):
    """How many judge runs returned this unit and where they differed (pass 2 only)."""
    rn = obj.get("_runs") or {}
    return {"runs_found": rn.get("found"), "n_runs": rn.get("of"),
            "runs_alt": json.dumps(rn["alt"], ensure_ascii=False) if rn.get("alt") else None}


def final_record(mrec, corr):
    """The model record (plain) with the coder's record on top, task by task: a coder's task replaces the model's
    where the coder verified it (corr["tasks_verified"], or every coder task when the paper is reviewed in full);
    the model's other tasks stay. Rows inside a task are matched by the model's estimate id where the coder kept
    it, else by the estimand key. Returns (record, source, tasks_verified)."""
    mp = plain(mrec["record"])
    if not corr or not (corr.get("reviewed") or corr.get("tasks_verified")):
        return mp, "model", set()
    h = corr["human"]
    verified = set(corr.get("tasks_verified") or []) if not corr.get("reviewed") else {str(t.get("task_id")) for t in h.get("tasks") or []}
    study = dict(mp["study"])
    if h.get("study") and corr.get("reviewed"):
        study.update({k: v for k, v in h["study"].items() if k != "_proposed"})
        if h["study"].get("_proposed"):
            study["_proposed"] = {**(study.get("_proposed") or {}), **h["study"]["_proposed"]}
    m_tasks = {str(t.get("task_id")): t for t in mp["tasks"]}
    h_tasks = {str(t.get("task_id")): t for t in h.get("tasks") or []}
    tasks, done = [], set()
    for tid, ht in h_tasks.items():
        if tid not in verified:
            continue
        base = dict(m_tasks.get(tid) or {})
        t = {**base, **{k: v for k, v in ht.items() if k not in ("arms", "outcomes", "results", "_proposed")}}
        if ht.get("_proposed"):
            t["_proposed"] = {**(base.get("_proposed") or {}), **ht["_proposed"]}
        m_arms = {a.get("arm_id"): a for a in base.get("arms") or []}
        t["arms"] = [{**(m_arms.get(a.get("arm_id")) or {}), **{k: v for k, v in a.items() if k != "_proposed"},
                      **({"_proposed": a["_proposed"]} if a.get("_proposed") else {})} for a in ht.get("arms") or []]
        m_rows, by_est = {}, {}
        for r in base.get("results") or []:
            m_rows.setdefault(ekey(r), []).append(r)
            eid = r.get("estimate") or r.get("estimate_id")
            if eid:
                by_est[str(eid)] = r
        rows = []
        for hr in ht.get("results") or []:
            eid = str(hr.get("estimate") or hr.get("estimate_id") or "")
            mr = by_est.get(eid) if eid else None
            if mr is None:
                src = m_rows.get(ekey(hr)) or []
                mr = src.pop(0) if src else {}
            rows.append({**mr, **{k: v for k, v in hr.items() if k != "_proposed"}, **({"_proposed": hr["_proposed"]} if hr.get("_proposed") else {})})
        t["results"] = rows
        tasks.append(t); done.add(tid)
    for tid, mt in m_tasks.items():                                     # the model's tasks the coder did not verify
        if tid not in done:
            tasks.append(mt)
    src = corr.get("coder") or "coder"
    return {"study": study, "tasks": tasks}, (src if corr.get("reviewed") else f"{src} (tasks {', '.join(sorted(done))})"), done


# ------------------------------------------------------------------ effect sizes

def hedges_g(m1, m2, s1, s2, n1, n2):
    if None in (m1, m2, s1, s2, n1, n2) or n1 < 2 or n2 < 2:
        return None
    df = n1 + n2 - 2
    sp = math.sqrt(((n1 - 1) * s1 ** 2 + (n2 - 1) * s2 ** 2) / df)
    if sp <= 0:
        return None
    j = 1 - 3 / (4 * df - 1)
    g = j * (m1 - m2) / sp
    se = math.sqrt((n1 + n2) / (n1 * n2) + g ** 2 / (2 * (n1 + n2)))
    return g, g - 1.959964 * se, g + 1.959964 * se, se


def _num(x):
    return float(x) if isinstance(x, (int, float)) and not isinstance(x, bool) else None


def add_effect_sizes(rec):
    """g on treatment rows: from the arm statistics joined to the baseline row of the same
    measure, subgroup and horizon; else from a reported standardized difference. The sign is
    flipped where lower is better, so g > 0 always means AI did better."""
    for t in rec["tasks"]:
        rows = t.get("results") or []
        base = {}
        for r in rows:
            if r.get("vs_arm") is None:
                base.setdefault((r.get("arm"), norm_s(r.get("measure") or ""), norm_s(r.get("subgroup") or "full sample"),
                                 norm_s(r.get("horizon") or "")), r)
        for r in rows:
            r["g"], r["g_lo"], r["g_hi"], r["g_se"], r["g_source"] = None, None, None, None, None
            if r.get("vs_arm") is None:
                continue
            flip = -1 if r.get("direction") == "down" else 1
            b = base.get((r.get("vs_arm"), norm_s(r.get("measure") or ""), norm_s(r.get("subgroup") or "full sample"),
                          norm_s(r.get("horizon") or "")))
            out = None
            if b:
                out = hedges_g(_num(r.get("mean")), _num(b.get("mean")), _num(r.get("sd")), _num(b.get("sd")),
                               _num(r.get("n")), _num(b.get("n")))
                src = "arm_stats"
            if out is None and r.get("effect_type") == "standardized_difference" and _num(r.get("effect_value")) is not None:
                g = _num(r["effect_value"])
                se = _num(r.get("se"))
                if se is None and _num(r.get("ci_low")) is not None and _num(r.get("ci_high")) is not None:
                    se = (_num(r["ci_high"]) - _num(r["ci_low"])) / (2 * 1.959964)
                out = (g, g - 1.959964 * se if se else None, g + 1.959964 * se if se else None, se)
                src = "reported"
            if out:
                g, lo, hi, se = out
                r["g"], r["g_se"], r["g_source"] = flip * g, se, src
                if lo is not None and hi is not None:
                    r["g_lo"], r["g_hi"] = (lo, hi) if flip == 1 else (-hi, -lo)
    return rec


# ------------------------------------------------------------------ writing

def _cell(x):
    if x is None:
        return ""
    if isinstance(x, bool):
        return int(x)
    if isinstance(x, list):
        return "|".join(str(y) for y in x)
    if isinstance(x, dict):
        return json.dumps(x, ensure_ascii=False)
    return x


def write_csv(path, rows, cols):
    with path.open("w", newline="", encoding="utf-8") as f:
        w = csv.DictWriter(f, fieldnames=cols, extrasaction="ignore")
        w.writeheader()
        for r in rows:
            w.writerow({k: _cell(r.get(k)) for k in cols})


def cells_of(rec, rid, prefix=""):
    """(path, field, level, value) for every taxonomy cell of a plain record."""
    out = []
    for v in T.by_level("study"):
        if v["field"] in HIDDEN:
            continue
        out.append((f"study.{v['field']}", v["field"], "study", rec["study"].get(v["field"])))
    for i, t in enumerate(rec["tasks"]):
        for v in T.by_level("task"):
            if v["field"] in HIDDEN:
                continue
            out.append((f"tasks[{i}].{v['field']}", v["field"], "task", t.get(v["field"])))
        for j, a in enumerate(t.get("arms") or []):
            for v in T.by_level("arm"):
                out.append((f"tasks[{i}].arms[{j}].{v['field']}", v["field"], "arm", a.get(v["field"])))
        for j, r in enumerate(t.get("results") or []):
            for v in T.by_level("result"):
                out.append((f"tasks[{i}].results[{j}].{v['field']}", v["field"], "result", r.get(v["field"])))
    return out


def main() -> int:
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--strict", action="store_true")
    args = ap.parse_args()
    DATASET.mkdir(parents=True, exist_ok=True)
    mapping, frame, pool = load_mapping(), load_frame(), load_pool()
    study_rows, task_rows, arm_rows, result_rows, cell_rows, check_rows, stmt_rows, paper_rows, nested = ([] for _ in range(9))
    n_mapped, n_fail = 0, 0
    model_result_rows, model_task_rows = [], []
    for rid, mrec in sorted(all_records().items()):
        if not mrec or mrec.get("status") != "done":
            continue
        fr = frame.get(rid) or {}
        corr, all_corr = corrections_for(rid, fr)
        rec, source, tasks_verified = final_record(mrec, corr)
        units_verified = {tuple(u) for u in (corr or {}).get("units_verified") or []}
        unit_of = lambda t, r: (str(t.get("task_id")), str(C.value_of(r.get("outcome")) or r.get("measure") or ""), " ".join(str(C.value_of(r.get("subgroup")) or "full sample").split()).lower())
        mp0 = plain(mrec["record"]); add_effect_sizes(mp0)
        for t in mp0["tasks"]:
            model_task_rows.append({"record_id": rid, **{k: v for k, v in t.items() if k not in ("arms", "results") + HIDDEN}})
            for r in t.get("results") or []:
                model_result_rows.append({"record_id": rid, "task_id": t.get("task_id"), "estimand": "|".join(str(x) for x in ekey(r)), **{k: v for k, v in r.items() if k not in HIDDEN},
                                          "task_label": t.get("task_label"), "unit": "|".join(unit_of(t, r))})
        relabel_issues = []
        n_mapped += apply_relabel(rec, rid, source, relabel_issues)
        n_mapped += apply_mapping(rec, mapping)
        e = pool.get(rid) or {}
        rec["study"]["peer_reviewed"] = peer_reviewed(e)
        add_effect_sizes(rec)
        issues = C.structure(rec) + C.categories(rec) + relabel_issues
        s = load_summary(rid) or {}
        issues += s.get("issues") or []
        fails = sum(i["severity"] == "fail" for i in issues)
        n_fail += bool(fails)
        for i in issues:
            check_rows.append({"record_id": rid, "source": source, **i})
        cx = load_complexity(rid) or {}
        cx_tasks = {t["task_id"]: t for t in cx.get("tasks") or []}
        st = rec["study"]
        study_rows.append({"record_id": rid, "title": mrec.get("title"), "source": source, **{k: v for k, v in st.items() if k not in HIDDEN},
                           **derive_study(rec), **runs_cols(st),
                           "proposed": st.get("_proposed"), "summary": s.get("summary", ""),
                           "year": (e.get("date") or "")[:4], "venue": e.get("venue"), "doi": e.get("doi")})
        for i, t in enumerate(rec["tasks"]):
            tid = t.get("task_id")
            c = cx_tasks.get(tid) or {}
            human_scores = {f: t.get(f) for f, _ in T.SCORE}
            task_rows.append({"record_id": rid, **{k: v for k, v in t.items() if k not in ("arms", "results") + HIDDEN}, **runs_cols(t),
                              "proposed": t.get("_proposed"),
                              **{f"{f}_model": (c.get("scores") or {}).get(f) for f, _ in T.SCORE},
                              "complex_model": c.get("complex"),
                              "complex_human": (sum(v == "yes" for v in human_scores.values()) >= 3) if all(human_scores.values()) else None})
            for a in t.get("arms") or []:
                arm_rows.append({"record_id": rid, "task_id": tid, **{k: v for k, v in a.items() if k not in HIDDEN}, **runs_cols(a),
                                 "proposed": a.get("_proposed")})
            arms_by_id = {x.get("arm_id"): x for x in t.get("arms") or []}
            for r in t.get("results") or []:
                arm, vs = arms_by_id.get(r.get("arm")) or {}, arms_by_id.get(r.get("vs_arm")) or {}
                result_rows.append({"record_id": rid, "task_id": tid, "estimand": "|".join(str(x) for x in ekey(r)),
                                    **{k: v for k, v in r.items() if k not in HIDDEN}, **runs_cols(r), "proposed": r.get("_proposed"),
                                    "unit": "|".join(unit_of(t, r)), "task_verified": int(str(tid) in tasks_verified), "unit_verified": int(unit_of(t, r) in units_verified),
                                    "source_exhibit": str(r.get("source") or "").split(",")[0].strip(),
                                    "task_label": t.get("task_label"), "soc_major_group": t.get("soc_major_group"),
                                    "research_design": st.get("research_design"), "experimental_design": st.get("experimental_design"),
                                    "complex_model": c.get("complex"),
                                    "ai_role": arm.get("ai_role"), "ai_model": arm.get("ai_model"), "control_type": vs.get("control_type"),
                                    "sample_expertise": arm.get("sample_expertise"), "sample_population_type": arm.get("sample_population_type")})
        # cells: model value, the deciding coder's value, every other coder's value
        mp = plain(mrec["record"])
        model_cells = {path: val for path, f, lvl, val in cells_of(mp, rid)}
        final_cells = {path: (f, lvl, val) for path, f, lvl, val in cells_of(rec, rid)}
        others = {c["coder"]: c for c in all_corr if c is not corr}
        for path, (f, lvl, val) in final_cells.items():
            mv = model_cells.get(path)
            ti = re.match(r"tasks\[(\d+)\]", path)
            t_of = rec["tasks"][int(ti.group(1))] if ti and int(ti.group(1)) < len(rec["tasks"]) else None
            rm = re.match(r"tasks\[(\d+)\]\.results\[(\d+)\]", path)
            r_of = (t_of.get("results") or [])[int(rm.group(2))] if rm and t_of and int(rm.group(2)) < len(t_of.get("results") or []) else None
            row = {"record_id": rid, "path": path, "field": f, "level": lvl, "model_value": mv, "final_value": val,
                   "corrected": int(source != "model" and not C.value_of(mv) == val and str(mv) != str(val)),
                   "source": source, "coder": (corr or {}).get("coder", ""), "mode": (corr or {}).get("mode", ""),
                   "stratum": fr.get("stratum", ""), "pi": fr.get("pi", ""),
                   "task_verified": int(bool(t_of) and str(t_of.get("task_id")) in tasks_verified), "unit_verified": int(bool(r_of) and unit_of(t_of, r_of) in units_verified),
                   "source_exhibit": str((r_of or {}).get("source") or "").split(",")[0].strip()}
            for coder, c in others.items():
                hv = next((x["human"] for x in c.get("diffs") or [] if x["path"] == path), "__same__")
                row[f"value_{coder}"] = "" if hv == "__same__" else hv
            cell_rows.append(row)
        for x in s.get("statements") or []:
            stmt_rows.append({"record_id": rid, **x})
        paper_rows.append({"record_id": rid, "title": mrec.get("title"), "stage": "reviewed" if source != "model" else ("imported" if any(all_corr) else "extracted"),
                           "source": source, "coder": (corr or {}).get("coder", ""), "mode": (corr or {}).get("mode", ""),
                           "stratum": fr.get("stratum", ""), "pi": fr.get("pi", ""),
                           "human_review": int(bool(mrec.get("human_review"))), "human_review_why": mrec.get("human_review_why", ""),
                           "fails_final": fails, "n_tasks": len(rec["tasks"]), "n_results": sum(len(t.get("results") or []) for t in rec["tasks"]),
                           "prompt_hash": mrec.get("prompt_hash"), "schema_hash": mrec.get("schema_hash")})
        nested.append({"record_id": rid, "title": mrec.get("title"), "source": source, "record": rec})

    def cols(rows, first):
        seen = list(first)
        for r in rows:
            for k in r:
                if k not in seen:
                    seen.append(k)
        return seen
    write_csv(DATASET / "study.csv", study_rows, cols(study_rows, ["record_id", "title", "year", "venue", "doi", "source"]))
    write_csv(DATASET / "tasks.csv", task_rows, cols(task_rows, ["record_id", "task_id"]))
    write_csv(DATASET / "arms.csv", arm_rows, cols(arm_rows, ["record_id", "task_id", "arm_id"]))
    write_csv(DATASET / "results.csv", result_rows, cols(result_rows, ["record_id", "task_id", "arm", "vs_arm", "measure", "subgroup", "horizon", "estimand"]))
    write_csv(DATASET / "results_model.csv", model_result_rows, cols(model_result_rows, ["record_id", "task_id", "arm", "vs_arm", "measure", "subgroup", "horizon", "estimand"]))
    write_csv(DATASET / "tasks_model.csv", model_task_rows, cols(model_task_rows, ["record_id", "task_id"]))
    write_csv(DATASET / "cells.csv", cell_rows, cols(cell_rows, ["record_id", "path", "field", "level", "model_value", "final_value", "corrected", "source", "coder", "mode", "stratum", "pi"]))
    write_csv(DATASET / "checks.csv", check_rows, ["record_id", "source", "path", "code", "severity", "message"])
    write_csv(DATASET / "statements.csv", stmt_rows, ["record_id", "id", "statement", "quote", "page", "check", "result_ref"])
    write_csv(DATASET / "papers.csv", paper_rows, cols(paper_rows, ["record_id", "title", "stage"]))
    (DATASET / "dataset.json").write_text(json.dumps(nested, indent=1, ensure_ascii=False), encoding="utf-8")
    n_rev = sum(1 for r in paper_rows if r["stage"] == "reviewed")
    print(f"{len(paper_rows)} papers ({n_rev} reviewed), {len(task_rows)} tasks, {len(arm_rows)} arms, {len(result_rows)} result rows "
          f"({sum(1 for r in result_rows if r.get('g') is not None)} with g), {len(cell_rows)} cells "
          f"({sum(r['corrected'] for r in cell_rows)} corrected), {n_mapped} terms mapped, {n_fail} papers with failing checks "
          f"-> {DATASET.relative_to(T.ROOT)}/")
    if args.strict and n_fail:
        return 1
    return 0


if __name__ == "__main__":
    sys.exit(main())
