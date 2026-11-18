#!/usr/bin/env python3
"""Read the coders' Metalens exports back as corrections to the model records.

    python3 -m scripts.extraction.pull [--exports DIR] [--activity FILE ...]

Each coder reviews in their own Metalens dataset, named "<mode> <coder>" ("assisted coder1",
"blind coder2"), and downloads it with the dataset page's Export JSON; put the files in
labeling/metalens/exports/. The newest export per dataset wins. A paper's record id
is its PDF's file name (<record_id>.pdf). Two export shapes are read: the dataset export
(papers[].records[].values, one record per task) and the release export
(results.papers[].result, the full result object with paper_metadata).

For every paper of an export, the coder's record is rebuilt in the model record's shape
(study, tasks with arms and results, plain values) and diffed against
the model record (labeling/split/<rid>/record.json, else labeling/model/<rid>.json): tasks are
matched by task_id, arms by arm_id, result rows by the model's estimate id where the coder kept
it (a row accepted from the model's estimates table) and else by their estimand key (arm,
vs_arm, measure, subgroup, horizon), so an added or deleted row survives as such. The
paper-level tables of the structure-blind layout come along: `matches` (the coder's matching
of the model's estimands to their units) and `verdicts` (accepted / wrong / duplicate /
not_an_estimate per model estimate), and from them the units the coder verified in the model's
own terms (`units_verified`: task, outcome). A paper counts as reviewed when every task
record is verified or flagged, or when labeling/metalens/done.csv (record_id, coder) says so. Written to labeling/corrections/<rid>.<coder>.json with the
verification status per task and, when an activity file (the dataset's /activity feed saved as
JSON) is given, the editor and time of each change. The dataset export carries no study-level
fields; a release export or an activity file does, and the script says when study fields
could not be read.
"""

import argparse
import csv
import json
import re
import sys
from pathlib import Path

if __package__ in (None, ""):
    sys.path.insert(0, str(Path(__file__).resolve().parents[2]))
    __package__ = "scripts.extraction"

from . import taxonomy as T  # noqa: E402
from .checks import value_of  # noqa: E402
from .records import load_record, SPLIT  # noqa: E402

EXPORTS = T.EXTRACTION / "metalens" / "exports"
CORRECTIONS = T.EXTRACTION / "corrections"
RID_RE = re.compile(r"[0-9a-f]{12}")


def plain(rec):
    """The model record with every wrapped cell reduced to its value; the proposed terms kept
    under `_proposed` per node as {field: term}."""
    def node(d, level):
        out, prop = {}, {}
        for v in T.by_level(level):
            cell = d.get(v["field"])
            out[v["field"]] = value_of(cell)
            if isinstance(cell, dict) and cell.get("proposed"):
                prop[v["field"]] = cell["proposed"]
        if prop:
            out["_proposed"] = prop
        out["confidence"] = d.get("confidence") or {}
        return out
    study = node(rec.get("study") or {}, "study")
    tasks = []
    for t in rec.get("tasks") or []:
        tt = node(t, "task")
        tt["arms"] = [node(a, "arm") for a in t.get("arms") or []]
        tt["results"] = [node(r, "result") for r in t.get("results") or []]
        for r, src in zip(tt["results"], t.get("results") or []):
            for k in ("stats_quote", "stats_page", "effect_quote", "effect_page"):
                if src.get(k) is not None:
                    r[k] = src[k]
        tasks.append(tt)
    return {"study": study, "tasks": tasks}


def split_other(val, v):
    """'other: term' typed by a coder -> ('other', term); a free term of an open field (typed
    through allow_other) -> ('other', term); in a multi field each free term becomes one
    `other` and the terms are joined with '; '."""
    if v["open"] and isinstance(val, str) and val.lower().startswith("other:"):
        return "other", val.split(":", 1)[1].strip()
    codes = {o["code"] for o in v["options"]} if v.get("options") else set()
    if v["open"] and v["type"] == "enum" and isinstance(val, str) and val and val not in codes:
        return "other", val.strip()                          # a free term via allow_other
    if v["open"] and v["type"] == "multi" and isinstance(val, list):
        terms = [str(x).split(":", 1)[1].strip() if str(x).lower().startswith("other:") else str(x).strip()
                 for x in val if x not in codes]
        if terms:
            kept = [x for x in val if x in codes and x != "other"]
            return kept + ["other"], "; ".join(t for t in terms if t)
    return val, None


def human_node(values, level):
    out, prop = {}, {}
    for v in T.by_level(level):
        if v["field"] not in values:
            continue
        val, term = split_other(values.get(v["field"]), v)
        out[v["field"]] = val
        if term:
            prop[v["field"]] = term
    if prop:
        out["_proposed"] = prop
    return out


def human_record(paper):
    """The coder's record from one export paper (either shape)."""
    study, tasks, status = {}, [], {}
    if "records" in paper:                                   # dataset export: one record per task
        for rec in sorted(paper.get("records") or [], key=lambda r: r.get("entry_index") or 0):
            vals = rec.get("values") or {}
            t = human_node(vals, "task")
            t["arms"] = [human_node(a, "arm") for a in vals.get("arms") or [] if isinstance(a, dict)]
            t["outcomes"] = [human_node(o, "outcome") for o in vals.get("outcomes") or [] if isinstance(o, dict)]
            t["results"] = [human_node(r, "result") for r in vals.get("results") or [] if isinstance(r, dict)]
            tasks.append(t)
            status[t.get("task_id") or f"#{rec.get('entry_index')}"] = rec.get("verification_status")
        pm = paper.get("paper_metadata")
        study = human_node(pm, "study") if isinstance(pm, dict) else None
        if isinstance(pm, dict):
            tables = {k: [dict(x) for x in (pm.get(k) or []) if isinstance(x, dict)] for k in ("model_estimands", "model_estimates")}
            status["_tables"] = tables
    else:                                                    # release export: the result object
        res = paper.get("result") or {}
        pm = res.get("paper_metadata") or {}
        study = human_node(pm, "study")
        status["_tables"] = {k: [dict(x) for x in (pm.get(k) or []) if isinstance(x, dict)] for k in ("model_estimands", "model_estimates")}
        for t in res.get("tasks") or []:
            tt = human_node(t, "task")
            tt["arms"] = [human_node(a, "arm") for a in t.get("arms") or [] if isinstance(a, dict)]
            tt["outcomes"] = [human_node(o, "outcome") for o in t.get("outcomes") or [] if isinstance(o, dict)]
            tt["results"] = [human_node(r, "result") for r in t.get("results") or [] if isinstance(r, dict)]
            tasks.append(tt)
    return study, tasks, status


def norm_s(x):
    return " ".join(str(x).split()).strip().lower() if isinstance(x, str) else x


def same(a, b):
    if isinstance(a, (int, float)) and not isinstance(a, bool) and isinstance(b, (int, float)) and not isinstance(b, bool):
        return abs(float(a) - float(b)) < 1e-9
    if isinstance(a, list) and isinstance(b, list):
        return sorted(map(str, a)) == sorted(map(str, b))
    if isinstance(a, str) or isinstance(b, str):
        return norm_s(a) == norm_s(b)
    return a == b


def ekey(r):
    return (r.get("arm"), r.get("vs_arm"), norm_s(r.get("measure") or ""), norm_s(r.get("subgroup") or "full sample"),
            norm_s(r.get("horizon") or ""))


def diff_nodes(m, h, level, path, diffs):
    for v in T.by_level(level):
        f = v["field"]
        if h is None or f not in h:
            continue
        mv, hv = (m or {}).get(f), h.get(f)
        if v["filled"] == "human":
            if hv is not None:
                diffs.append({"path": f"{path}.{f}", "field": f, "level": level, "model": None, "human": hv, "kind": "filled"})
            continue
        if not same(mv, hv):
            diffs.append({"path": f"{path}.{f}", "field": f, "level": level, "model": mv, "human": hv, "kind": "changed",
                          "proposed": (h.get("_proposed") or {}).get(f)})


def diff_records(model_plain, h_study, h_tasks):
    diffs, added, deleted = [], [], []
    if h_study is not None:
        diff_nodes(model_plain["study"], h_study, "study", "study", diffs)
    m_tasks = {t.get("task_id"): (i, t) for i, t in enumerate(model_plain["tasks"])}
    seen = set()
    for ht in h_tasks:
        tid = ht.get("task_id")
        if tid in m_tasks:
            i, mt = m_tasks[tid]
            seen.add(tid)
            at = f"tasks[{i}]"
            diff_nodes(mt, ht, "task", at, diffs)
            m_arms = {a.get("arm_id"): (j, a) for j, a in enumerate(mt.get("arms") or [])}
            for ha in ht.get("arms") or []:
                aid = ha.get("arm_id")
                if aid in m_arms:
                    j, ma = m_arms.pop(aid)
                    diff_nodes(ma, ha, "arm", f"{at}.arms[{j}]", diffs)
                else:
                    added.append({"path": f"{at}.arms[+]", "level": "arm", "task_id": tid, "node": ha})
            for aid, (j, ma) in m_arms.items():
                deleted.append({"path": f"{at}.arms[{j}]", "level": "arm", "task_id": tid, "node": ma})
            m_rows, by_est = {}, {}
            for j, mr in enumerate(mt.get("results") or []):
                m_rows.setdefault(ekey(mr), []).append((j, mr))
                eid = mr.get("estimate") or mr.get("estimate_id")
                if eid:
                    by_est[str(eid)] = (j, mr)
            taken = set()
            for hr in ht.get("results") or []:
                eid = str(hr.get("estimate") or hr.get("estimate_id") or "")
                if eid and eid in by_est and by_est[eid][0] not in taken:           # a row the coder accepted from the model's estimates
                    j, mr = by_est[eid]; taken.add(j)
                    m_rows[ekey(mr)] = [x for x in m_rows.get(ekey(mr), []) if x[0] != j]
                    diff_nodes(mr, hr, "result", f"{at}.results[{j}]", diffs)
                    continue
                k = ekey(hr)
                cand = [x for x in m_rows.get(k, []) if x[0] not in taken]
                if cand:
                    j, mr = cand[0]; taken.add(j)
                    m_rows[k] = [x for x in m_rows[k] if x[0] != j]
                    diff_nodes(mr, hr, "result", f"{at}.results[{j}]", diffs)
                else:
                    added.append({"path": f"{at}.results[+]", "level": "result", "task_id": tid, "node": hr})
            for k, rows in m_rows.items():
                for j, mr in rows:
                    deleted.append({"path": f"{at}.results[{j}]", "level": "result", "task_id": tid, "node": mr})
        else:
            added.append({"path": "tasks[+]", "level": "task", "task_id": tid, "node": ht})
    for tid, (i, mt) in m_tasks.items():
        if tid not in seen:
            deleted.append({"path": f"tasks[{i}]", "level": "task", "task_id": tid, "node": mt})
    return diffs, added, deleted


DONE = T.EXTRACTION / "metalens" / "done.csv"                    # record_id, coder[, done_at]: a paper the coder declared finished


def done_marker(rid, coder):
    if not DONE.exists():
        return False
    with DONE.open(encoding="utf-8") as f:
        return any(r.get("record_id") == rid and (r.get("coder") or coder) == coder for r in csv.DictReader(f))


def units_verified(rid, matches):
    """The units (task, outcome) of the MODEL's estimands the coder matched or kept, in the model's terms."""
    f = SPLIT / rid / "estimands.json"
    if not f.exists() or not matches:
        return []
    es = {x["estimand_id"]: x for x in json.loads(f.read_text(encoding="utf-8")).get("estimands") or []}
    out = set()
    for m in matches:
        if m.get("match") in ("matched", "model_only_keep", "model_only_drop", "unsure"):
            x = es.get(m.get("estimand_id"))
            if x:
                out.add((str(x.get("task_id")), str(x.get("outcome_id"))))
    return sorted(out)


def dataset_name(d, fname):
    title = f"{d.get('title') or ''} {fname}"
    m = re.search(r"coder\s*([0-9]+)", title, re.I)
    coder = f"coder{m.group(1)}" if m else "coder"
    mode = next((m for m in ("judgment", "check", "routed", "labels", "values", "blind") if re.search(m, title, re.I)), "assisted")   # the dataset's title names the workflow
    return coder, mode


VALIDATION_TABLES = {"judgment": ("j_tasks", "j_arms", "j_outcomes", "j_subgroups", "j_horizons", "j_estimands", "j_headlines"),
                     "check": ("x_exhibit", "x_cells"), "routed": ("r_reasons", "r_flags")}
VALIDATION_MODES = tuple(VALIDATION_TABLES)


def validation_record(paper, mode):
    """The coder's side of a validation-workflow export (validation_presets.py): the study fields they filled (judgment), the
    workflow's tables as corrected, the review entry (full_review, why) and its status, the notes."""
    pm = paper.get("paper_metadata") or {}
    recs = paper.get("records") or []
    review = (recs[0].get("values") or {}) if recs else {}
    return {"study": human_node(pm, "study") if mode == "judgment" else {},
            "tables": {k: pm.get(k) for k in VALIDATION_TABLES[mode]},
            "notes": pm.get("notes"), "review": {k: review.get(k) for k in ("full_review", "full_review_why")},
            "status": recs[0].get("verification_status") if recs else None}


def validation_model(rid, mode):
    """The tables the import gave the coder (labeling/metalens/import_<mode>/<rid>.json), for the comparison."""
    f = T.EXTRACTION / "metalens" / f"import_{mode}" / f"{rid}.json"
    if not f.exists():
        return None
    pm = json.loads(f.read_text(encoding="utf-8")).get("paper_metadata") or {}
    return {k: pm.get(k) for k in VALIDATION_TABLES[mode]}


def read_exports(folder):
    """{(coder, mode, dataset title): (file, export)} newest per dataset."""
    out = {}
    for f in sorted(Path(folder).glob("*.json"), key=lambda p: p.stat().st_mtime):
        try:
            d = json.loads(f.read_text(encoding="utf-8"))
        except json.JSONDecodeError:
            continue
        if "papers" in d:
            kind = "dataset"
            title = d.get("title") or f.stem
        elif isinstance(d.get("results"), dict) and "papers" in d["results"]:
            kind = "release"
            title = (d.get("metadata") or {}).get("title") or f.stem
        else:
            continue
        coder, mode = dataset_name({"title": title}, f.name)
        out[(coder, mode, title)] = (f, d, kind)
    return out


def read_activity(files):
    """{(document title or id, field_path): {actor, at}} from saved activity feeds."""
    out = {}
    for fp in files or []:
        try:
            d = json.loads(Path(fp).read_text(encoding="utf-8"))
        except (OSError, json.JSONDecodeError):
            continue
        for e in d.get("events") or []:
            for ch in e.get("changes") or []:
                key = (e.get("document_id") or e.get("paper"), ch.get("field_path"))
                out.setdefault(key, {"actor": e.get("actor"), "at": e.get("at")})
    return out


def main() -> int:
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--exports", default=str(EXPORTS))
    ap.add_argument("--activity", nargs="*", help="saved /api/datasets/<id>/activity JSON files")
    a = ap.parse_args()
    Path(a.exports).mkdir(parents=True, exist_ok=True)
    CORRECTIONS.mkdir(parents=True, exist_ok=True)
    acts = read_activity(a.activity)
    n_written, no_study = 0, 0
    for (coder, mode, title), (f, d, kind) in read_exports(a.exports).items():
        papers = d["papers"] if kind == "dataset" else d["results"]["papers"]
        for p in papers:
            m = RID_RE.fullmatch(Path(p.get("filename") or "").stem or "")
            if not m:
                continue
            rid = m.group(0)
            mrec = load_record(rid)
            if not mrec:
                print(f"   {rid} ({coder}): no model record; skipped", file=sys.stderr)
                continue
            if mode in VALIDATION_MODES:                              # the three validation workflows: tables, no record diff
                human = validation_record(p, mode)
                done = done_marker(rid, coder) or human["status"] in ("verified", "flagged")
                out = {"record_id": rid, "coder": coder, "mode": mode, "dataset": title, "export": f.name, "kind": kind,
                       "schema_hash": T.schema_hash(), "prompt_hash": mrec.get("prompt_hash"), "exported_at": f.stat().st_mtime,
                       "reviewed": bool(done), "status": human["status"], "done_marker": done_marker(rid, coder),
                       "model": validation_model(rid, mode), "human": human}
                (CORRECTIONS / f"{rid}.{coder}.{mode}.json").write_text(json.dumps(out, indent=1, ensure_ascii=False), encoding="utf-8")
                n_written += 1
                filled = sum(1 for t in (human["tables"] or {}).values() if isinstance(t, list) for r in t for k, v in r.items()
                             if k in ("category", "verdict", "control_type", "ai_role", "outcome_class", "finding_type", "value_ok", "mapping_ok") and v not in (None, ""))
                print(f"   {rid} {coder}/{mode}: {'done' if done else 'open'}; {filled} cells decided; full review {human['review'].get('full_review')}")
                continue
            h_study, h_tasks, status = human_record(p)
            tables = status.pop("_tables", {}) or {}
            if h_study is None:
                no_study += 1
            mp = plain(mrec["record"])
            diffs, added, deleted = diff_records(mp, h_study, h_tasks)
            for x in diffs:
                ev = acts.get((p.get("document_id"), x["path"])) or acts.get((p.get("paper", {}).get("title"), x["path"]))
                if ev:
                    x.update(editor=ev.get("actor"), at=ev.get("at"))
            done = done_marker(rid, coder)
            reviewed = done or (bool(status) and all(s in ("verified", "flagged") for s in status.values()))
            tasks_verified = sorted(t for t, s in status.items() if s in ("verified", "flagged")) if not done else sorted(str(t.get("task_id")) for t in h_tasks)
            matches = list(tables.get("model_estimands") or [])      # every model estimand with the coder's match column; null = not decided (coder_checks lists it)
            verdicts = list(tables.get("model_estimates") or [])     # every model estimate with the coder's verdict column
            out = {"record_id": rid, "coder": coder, "mode": mode, "dataset": title, "export": f.name, "kind": kind,
                   "schema_hash": T.schema_hash(), "prompt_hash": mrec.get("prompt_hash"),
                   "exported_at": f.stat().st_mtime, "reviewed": reviewed, "verification": status, "done_marker": done,
                   "tasks_verified": tasks_verified, "matches": matches, "verdicts": verdicts, "units_verified": units_verified(rid, matches),
                   "study_read": h_study is not None, "human": {"study": h_study, "tasks": h_tasks},
                   "diffs": diffs, "added": added, "deleted": deleted,
                   "n_changed": sum(x["kind"] == "changed" for x in diffs), "n_filled": sum(x["kind"] == "filled" for x in diffs)}
            name = f"{rid}.{coder}.{mode}.json" if mode in ("labels", "values") else f"{rid}.{coder}.json"   # one coder may do both workflows on a paper
            (CORRECTIONS / name).write_text(json.dumps(out, indent=1, ensure_ascii=False), encoding="utf-8")
            n_written += 1
            print(f"   {rid} {coder}/{mode}: {'reviewed' if reviewed else 'open'}; {out['n_changed']} cells changed, "
                  f"{out['n_filled']} filled, {len(added)} added, {len(deleted)} deleted")
    print(f"{n_written} correction files -> {CORRECTIONS}/")
    if no_study:
        print(f"   {no_study} papers came from a dataset export, which carries no study-level fields: study "
              "corrections need the release export or an activity file", file=sys.stderr)
    return 0


if __name__ == "__main__":
    sys.exit(main())
