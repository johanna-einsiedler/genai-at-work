#!/usr/bin/env python3
"""How stable the extraction is between two independent runs of the same paper: the runs aligned by content (task
names, arm labels, outcome measures, cited cells), then per task, arm, outcome, estimand, estimate and design cell
whether the second run found the same thing. The primary record is annotated with `_runs` (found, of, alt) on the
rows and cells that differ — the contract the assisted import and merge already read — and the issues
runs_disagree, not_in_all_runs and task_count_differs join its list.

    python3 -m scripts.extraction.stability --rid RID [--run r2]     # one paper: stability.json + the annotation
    python3 -m scripts.extraction.stability --all [--run r2]         # every paper with that run; labeling/split/unstable.csv
    python3 -m scripts.extraction.stability --unsettled              # the design cells no majority settles -> labeling/split/design_unsettled.csv
    python3 -m scripts.extraction.stability --selftest
"""
import argparse
import csv
import difflib
import json
import re
import sys
import unicodedata
from collections import Counter, defaultdict
from pathlib import Path

if __package__ in (None, ""):
    sys.path.insert(0, str(Path(__file__).resolve().parents[2]))
    __package__ = "scripts.extraction"

from .pass_checks import NUMS, norm  # noqa: E402
from .records import runs_of  # noqa: E402

ROOT = Path(__file__).resolve().parents[2]
SPLIT = ROOT / "labeling" / "split"
STUDY_FIELDS = ("scale", "research_design", "identification_strategy", "experimental_design", "unit_of_analysis", "data_source", "period_start_year", "period_end_year", "sample_size", "preregistered", "incentivized", "focus_topic", "focus_topic_secondary", "focus_dimension")
TASK_FIELDS = ("task_label", "soc_major_group", "task_structure", "task_embodiment")
ARM_FIELDS = ("control_type", "sample_population_type", "sample_expertise", "sample_representativeness", "ai_model", "ai_role", "is_agentic", "ai_measure")


def sim(a, b):
    return difflib.SequenceMatcher(None, norm(a), norm(b)).ratio()


def greedy(prim, run, text, floor, ident=None, extra=None):
    """One-to-one alignment of two lists by text similarity: {primary index: run index}. The assignment maximises the
    total similarity (Hungarian method; greedy when scipy is missing), pairs under the floor are dropped. Among equally
    similar pairs (two outcomes with the same wording, say) the pair with the same id wins, so identical runs align as
    identity."""
    if not prim or not run:
        return {}
    same = (lambda p, r: 0.05 if ident and ident(p) == ident(r) else 0.0)                             # canon_ids numbers tasks and arms in paper order: the same id is a weak prior
    S = [[sim(text(p), text(r)) + same(p, r) + (extra(p, r) if extra else 0.0) for r in run] for p in prim]
    try:
        from scipy.optimize import linear_sum_assignment
        import numpy as np
        rows, cols = linear_sum_assignment(-np.array(S))
        pairs = [(S[i][j], prim[i]["_i"], run[j]["_i"]) for i, j in zip(rows, cols)]
    except ImportError:                                                                             # greedy fallback
        pairs, used_p, used_r = [], set(), set()
        for sc, i, j in sorted(((S[i][j], i, j) for i in range(len(prim)) for j in range(len(run))), reverse=True):
            if i in used_p or j in used_r:
                continue
            pairs.append((sc, prim[i]["_i"], run[j]["_i"])); used_p.add(i); used_r.add(j)
    return {i: j for sc, i, j in pairs if sc >= floor}


def value_of(x):
    v = x.get("value") if isinstance(x, dict) else x
    return tuple(sorted(map(str, v))) if isinstance(v, list) else v


def load(rid, run):
    def pass_files(d):
        return {n: json.loads((d / f"{n}.json").read_text(encoding="utf-8")) for n in ("exhibits", "estimands", "estimates", "design", "record")}
    return pass_files(SPLIT / rid), pass_files(SPLIT / rid / "runs" / run)


def align_lists(prim, run, passes, ident, by_order=True, extra=None):
    """Several greedy passes with ever looser texts, the unmatched remainder aligned by order when both sides have
    the same number left (two runs number the same things the same way)."""
    out = {}
    for text, floor in passes:
        left_p = [x for x in prim if x["_i"] not in out]; left_r = [x for x in run if x["_i"] not in set(out.values())]
        out.update(greedy(left_p, left_r, text, floor, ident, extra))
    left_p = [x for x in prim if x["_i"] not in out]; left_r = [x for x in run if x["_i"] not in set(out.values())]
    if by_order and left_p and len(left_p) == len(left_r):
        out.update({a["_i"]: b["_i"] for a, b in zip(left_p, left_r)})
    return out


def align(P, R):
    """The run's ids in terms of the primary's: tasks, arms, outcomes; then the estimands by key."""
    pes, res = P["estimands"], R["estimands"]
    for lst in (pes["tasks"], res["tasks"], pes["arms"], res["arms"], pes["outcomes"], res["outcomes"]):
        for i, x in enumerate(lst):
            x["_i"] = i
    tmap = align_lists(pes["tasks"], res["tasks"], [(lambda t: t.get("name", ""), 0.5), (lambda t: f"{t.get('name', '')} {t.get('description', '')} {t.get('sample', '')}", 0.4)], lambda t: t.get("task_id"))
    task_id = {t["_i"]: t["task_id"] for t in pes["tasks"]}; rtask_id = {t["_i"]: t["task_id"] for t in res["tasks"]}
    tid_map = {rtask_id[j]: task_id[i] for i, j in tmap.items()}                                   # run task id -> primary task id
    omap = align_lists(pes["outcomes"], res["outcomes"],
                       [(lambda o: o.get("measure", ""), 0.75), (lambda o: f"{o.get('measure', '')} {o.get('how_measured', '')}", 0.6),
                        (lambda o: f"{o.get('measure', '')} {o.get('how_measured', '')} {o.get('finding_type', '')} {o.get('measure_kind', '')}", 0.45)],
                       lambda o: o.get("outcome_id"), by_order=len(pes["outcomes"]) == len(res["outcomes"]))   # the same count of outcomes: the remainder in paper order
    oid_map = {res["outcomes"][j]["outcome_id"]: pes["outcomes"][i]["outcome_id"] for i, j in omap.items()}
    # arms: by label and treatment, plus how the arm is used in the estimands (the outcomes it is contrasted on, and on
    # which side), which tells the main treatment arm from a look-alike; reference arms among themselves first, then
    # the remainder regardless of the flag (the runs may disagree on which arm is the reference)
    def usage(E, om):
        u = defaultdict(set)
        for x in E["estimands"]:
            o = om.get(x.get("outcome_id"), f"?{x.get('outcome_id')}")
            u[x.get("arm_id")].add(("t", o)); u[x.get("vs_arm_id")].add(("c", o))
        return u
    pu, ru = usage(pes, {o["outcome_id"]: o["outcome_id"] for o in pes["outcomes"]}), usage(res, oid_map)
    jacc = lambda a, b: (len(a & b) / len(a | b)) if (a or b) else 0.0
    use_sim = lambda a, b: 0.5 * jacc(pu.get(a.get("arm_id"), set()), ru.get(b.get("arm_id"), set()))
    amap = {}
    arm_passes = [(lambda a: a.get("label", ""), 0.5), (lambda a: f"{a.get('label', '')} {a.get('treatment', '')}", 0.4)]
    for ref in (True, False):
        amap.update(align_lists([a for a in pes["arms"] if bool(a.get("is_reference")) == ref], [a for a in res["arms"] if bool(a.get("is_reference")) == ref], arm_passes, lambda a: a.get("arm_id"), by_order=False, extra=use_sim))
    amap.update(align_lists([a for a in pes["arms"] if a["_i"] not in amap], [a for a in res["arms"] if a["_i"] not in set(amap.values())], arm_passes, lambda a: a.get("arm_id"), extra=use_sim))
    aid_map = {res["arms"][j]["arm_id"]: pes["arms"][i]["arm_id"] for i, j in amap.items()}
    # estimands: the structure (task, arm, vs arm, outcome) through the maps above; the subgroup and horizon are free
    # text the two runs word differently ("post-deployment" / none, "unconditional sample" / "all applicants"), so an
    # exact key first, then a fuzzy match within the structural group, then the group's remainder in order when the
    # counts agree
    struct = lambda x, tm, am, om: (tm.get(x.get("task_id"), f"?{x.get('task_id')}"), am.get(x.get("arm_id"), f"?{x.get('arm_id')}"), am.get(x.get("vs_arm_id"), f"?{x.get('vs_arm_id')}"), om.get(x.get("outcome_id"), f"?{x.get('outcome_id')}"))
    ident = lambda d: {k: k for k in d}
    pid = (ident({t["task_id"] for t in pes["tasks"]}), ident({a["arm_id"] for a in pes["arms"]}), ident({o["outcome_id"] for o in pes["outcomes"]}))
    for x in pes["estimands"]:
        x["_s"] = struct(x, *pid)
    for x in res["estimands"]:
        x["_s"] = struct(x, tid_map, aid_map, oid_map)
    wording = lambda x: (sg(x.get("subgroup")), hz(x.get("horizon")))
    emap = {}
    for pks in {x["_s"] for x in pes["estimands"]}:
        if any("?" in str(part) for part in pks):
            continue                                                                                    # structure unmatched: no estimand of the run can hold it
        a = [x for x in pes["estimands"] if x["_s"] == pks]; b = [x for x in res["estimands"] if x["_s"] == pks]
        if not b:
            continue
        for i, x in enumerate(a):
            x["_i"] = i
        for j, y in enumerate(b):
            y["_i"] = j
        bw = {}
        for y in b:
            bw.setdefault(wording(y), []).append(y)
        m = {}
        for x in a:                                                                                     # exact wording
            cand = [y for y in bw.get(wording(x), []) if y["_i"] not in m.values()]
            if cand:
                m[x["_i"]] = cand[0]["_i"]
        m.update(align_lists([x for x in a if x["_i"] not in m], [y for y in b if y["_i"] not in set(m.values())],
                             [(lambda x: f"{x.get('subgroup') or ''} | {x.get('horizon') or ''}", 0.45)], lambda x: x.get("estimand_id")))
        emap.update({a[i]["estimand_id"]: b[j]["estimand_id"] for i, j in m.items()})
    rev = set(emap.values())
    return {"tasks": tmap, "arms": amap, "outcomes": omap, "tid_map": tid_map, "aid_map": aid_map, "oid_map": oid_map, "estimands": emap,
            "estimands_only_primary": [x["estimand_id"] for x in pes["estimands"] if x["estimand_id"] not in emap], "estimands_only_run": [x["estimand_id"] for x in res["estimands"] if x["estimand_id"] not in rev]}


FULL = {"", "full sample", "all", "overall", "pooled", "whole sample", "entire sample", "all participants", "total", "none", "main sample", "everyone", "all workers", "all subjects"}
DEFAULT_HORIZON = re.compile(r"^(post[- ]?(treatment|deployment|introduction|intervention|period|rollout|adoption)|overall|pooled|none|main|end of (the )?(experiment|study|task))$")


def sg(v):
    """A subgroup, "" for the full sample however it is worded."""
    return "" if norm(v) in FULL else norm(v)


def hz(v):
    """A horizon, "" for the default (the post-treatment effect) however it is worded."""
    n = norm(v)
    return "" if n in FULL or DEFAULT_HORIZON.match(n) else n


def exh(v):
    """An exhibit name as a key: NFKC (ligatures), lower case, no spaces ("T able B8" is a transcription artefact of "Table B8")."""
    return re.sub(r"\s+", "", unicodedata.normalize("NFKC", str(v or ""))).lower()


def src_key(e):
    s = e.get("source") or {}
    if not s.get("exhibit") or exh(s.get("exhibit")) == "text":
        return ("text", str(s.get("page") or ""), "", "")                                              # a number from the prose: the page is its address
    return (exh(s.get("exhibit")), norm(s.get("panel")), norm(s.get("row")), norm(s.get("column")))


def compare_estimates(P, R, al):
    """Per primary estimate: stable, numbers_differ (with the differing fields) or missing_in_run; plus the run's extras."""
    rest = defaultdict(list)
    for e in R["estimates"]["estimates"]:
        rest[e.get("estimand_id")].append(e)
    out, extras = {}, 0
    rinv = {v: k for k, v in al["estimands"].items()}
    used = set()
    def same_val(c, e):
        a, b = c.get("effect_value"), e.get("effect_value")
        if a in (None, "") or b in (None, ""):
            return False
        try:
            fa, fb = float(str(a).replace(",", "")), float(str(b).replace(",", ""))
            return abs(fa - fb) <= 1e-9 * max(1.0, abs(fa), abs(fb))
        except ValueError:
            return norm(a) == norm(b)
    row_key = lambda x: (exh((x.get("source") or {}).get("exhibit")), norm((x.get("source") or {}).get("row")))
    def pick(cands, e):
        free = [c for c in cands if id(c) not in used]
        m = next((c for c in free if src_key(c) == src_key(e)), None)
        if m is None:
            m = next((c for c in free if same_val(c, e)), None)
        if m is None and row_key(e)[1]:
            same_row = [c for c in free if row_key(c) == row_key(e)]
            m = same_row[0] if len(same_row) == 1 else None                                         # the same row of the same table, cited once
        return m
    all_run = P and R["estimates"]["estimates"]
    for e in P["estimates"]["estimates"]:
        rid_est = al["estimands"].get(e.get("estimand_id"))
        m = pick(rest.get(rid_est, []) if rid_est else [], e)
        other = False
        if m is None and src_key(e)[0]:                                                              # the same cell under another estimand of the run (the grid carved differently)
            if src_key(e)[0] == "text":
                free = [c for c in all_run if id(c) not in used and src_key(c)[0] == "text" and same_val(c, e)]
                if len(free) > 1:
                    free = [c for c in free if src_key(c) == src_key(e)]
            else:
                free = [c for c in all_run if id(c) not in used and src_key(c) == src_key(e) and (same_val(c, e) or c.get("effect_value") in (None, ""))]
                if not free:
                    free = [c for c in all_run if id(c) not in used and row_key(c) == row_key(e) and same_val(c, e)]  # the same row and number, the column worded differently
            if len(free) == 1:
                m, other = free[0], True
        if m is None:
            out[e["estimate_id"]] = {"status": "missing_in_run", "diff": {}}
            continue
        used.add(id(m))
        diff = {k: m.get(k) for k in NUMS + ("role",) if str(e.get(k) if e.get(k) is not None else "") != str(m.get(k) if m.get(k) is not None else "")}
        out[e["estimate_id"]] = {"status": "numbers_differ" if diff else "stable", "diff": diff, "run_estimate": m.get("estimate_id"), "other_estimand": other}
    for eid_r, cands in rest.items():
        extras += sum(1 for c in cands if id(c) not in used and eid_r in rinv)
    return out, extras


def compare_design(P, R, al):
    pd, rd = P["design"], R["design"]
    out = {"study": {}, "tasks": {}, "arms": {}, "raw": {"study": {}, "tasks": {}, "arms": {}}}
    ps, rs = pd.get("study") or {}, rd.get("study") or {}
    for f in STUDY_FIELDS:
        if f in ps or f in rs:
            out["study"][f] = (value_of(ps.get(f)), value_of(rs.get(f))); out["raw"]["study"][f] = rs.get(f)
    ptasks = {t.get("task_id"): t for t in pd.get("tasks") or []}; rtasks = {t.get("task_id"): t for t in rd.get("tasks") or []}
    rinv_t = {v: k for k, v in al["tid_map"].items()}
    for tid, t in ptasks.items():
        rt = rtasks.get(rinv_t.get(tid))
        if rt:
            out["tasks"][tid] = {f: (value_of(t.get(f)), value_of(rt.get(f))) for f in TASK_FIELDS if f in t or f in rt}
            out["raw"]["tasks"][tid] = {f: rt.get(f) for f in TASK_FIELDS if f in t or f in rt}
            parms = {a.get("arm_id"): a for a in t.get("arms") or []}; rarms = {a.get("arm_id"): a for a in rt.get("arms") or []}
            rinv_a = {v: k for k, v in al["aid_map"].items()}
            for aid, a in parms.items():
                ra = rarms.get(rinv_a.get(aid))
                if ra:
                    out["arms"][f"{tid}/{aid}"] = {f: (value_of(a.get(f)), value_of(ra.get(f))) for f in ARM_FIELDS if f in a or f in ra}
                    out["raw"]["arms"][f"{tid}/{aid}"] = {f: ra.get(f) for f in ARM_FIELDS if f in a or f in ra}
    return out


def metrics(P, R, al, est, extras, des):
    agree = lambda d: (sum(1 for a, b in d.values() if a == b), len(d))
    s_a, s_n = agree(des["study"])
    t_a = t_n = a_a = a_n = 0
    for d in des["tasks"].values():
        x, y = agree(d); t_a += x; t_n += y
    for d in des["arms"].values():
        x, y = agree(d); a_a += x; a_n += y
    st = Counter(v["status"] for v in est.values())
    return {"tasks_primary": len(P["estimands"]["tasks"]), "tasks_run": len(R["estimands"]["tasks"]), "tasks_matched": len(al["tasks"]),
            "arms_primary": len(P["estimands"]["arms"]), "arms_matched": len(al["arms"]), "outcomes_primary": len(P["estimands"]["outcomes"]), "outcomes_matched": len(al["outcomes"]),
            "estimands_both": len(al["estimands"]), "estimands_only_primary": len(al["estimands_only_primary"]), "estimands_only_run": len(al["estimands_only_run"]),
            "estimates_primary": len(est), "estimates_stable": st["stable"], "estimates_differ": st["numbers_differ"], "estimates_missing": st["missing_in_run"], "estimates_extra_in_run": extras,
            "estimates_other_estimand": sum(1 for v in est.values() if v.get("other_estimand")),
            "design_agreement": {"study": [s_a, s_n], "tasks": [t_a, t_n], "arms": [a_a, a_n]},
            "share_unstable_estimates": ((st["numbers_differ"] + st["missing_in_run"]) / len(est)) if est else None}


def annotate(P, al, est, des, m, run):
    """`_runs` on the primary record's rows, tasks, arms and study; the issues; written back to record.json."""
    rec = P["record"]["record"]
    def strip(o):
        if isinstance(o, dict):
            o.pop("_runs", None)
            for v in o.values():
                strip(v)
        elif isinstance(o, list):
            for v in o:
                strip(v)
    strip(rec)
    issues = [i for i in P["record"].get("issues", []) if i["code"] not in ("runs_disagree", "not_in_all_runs", "task_count_differs")]
    n_runs = 2
    def alt(pairs):
        return {f: [[b if not isinstance(b, tuple) else list(b), 1]] for f, (a, b) in pairs.items() if a != b}
    rec["_runs"] = {"found": n_runs, "of": n_runs, "alt": alt(des["study"])}
    for f in rec["_runs"]["alt"]:
        issues.append({"severity": "warn", "path": f"study.{f}", "code": "runs_disagree", "message": f"the runs give {des['study'][f][0]!r} and {des['study'][f][1]!r}"})
    rinv_t = {v: k for k, v in al["tid_map"].items()}
    for ti, t in enumerate(rec.get("tasks") or []):
        tid = t.get("task_id") if not isinstance(t.get("task_id"), dict) else t["task_id"].get("value")
        matched = tid in rinv_t
        t["_runs"] = {"found": n_runs if matched else 1, "of": n_runs, "alt": alt(des["tasks"].get(tid, {}))}
        if not matched:
            issues.append({"severity": "warn", "path": f"tasks[{ti}]", "code": "not_in_all_runs", "message": f"task {tid} has no counterpart in run {run}"})
        for f in t["_runs"]["alt"]:
            issues.append({"severity": "warn", "path": f"tasks[{ti}].{f}", "code": "runs_disagree", "message": f"the runs give {des['tasks'][tid][f][0]!r} and {des['tasks'][tid][f][1]!r}"})
        for ai, a in enumerate(t.get("arms") or []):
            aid = a.get("arm_id") if not isinstance(a.get("arm_id"), dict) else a["arm_id"].get("value")
            d = des["arms"].get(f"{tid}/{aid}")
            a["_runs"] = {"found": n_runs if d is not None else 1, "of": n_runs, "alt": alt(d or {})}
            for f in a["_runs"]["alt"]:
                issues.append({"severity": "warn", "path": f"tasks[{ti}].arms[{ai}].{f}", "code": "runs_disagree", "message": f"the runs give {d[f][0]!r} and {d[f][1]!r}"})
        for ri, r in enumerate(t.get("results") or []):
            eid = r.get("estimate") or r.get("estimate_id")
            s = est.get(eid)
            if r.get("role") == "reference" or s is None:
                continue
            if s["status"] == "stable":
                r["_runs"] = {"found": n_runs, "of": n_runs, "alt": {}}
            elif s["status"] == "numbers_differ":
                r["_runs"] = {"found": n_runs, "of": n_runs, "alt": {k: [[v, 1]] for k, v in s["diff"].items()}}
                issues.append({"severity": "warn", "path": f"tasks[{ti}].results[{ri}]", "code": "runs_disagree", "message": f"estimate {eid}: run {run} gives " + ", ".join(f"{k}={v}" for k, v in s["diff"].items())})
            else:
                r["_runs"] = {"found": 1, "of": n_runs, "alt": {}}
                issues.append({"severity": "warn", "path": f"tasks[{ti}].results[{ri}]", "code": "not_in_all_runs", "message": f"estimate {eid} has no counterpart in run {run}"})
    if m["tasks_primary"] != m["tasks_run"]:
        issues.append({"severity": "fail", "path": "tasks", "code": "task_count_differs", "message": f"{m['tasks_primary']} tasks in the primary run, {m['tasks_run']} in run {run}"})
    P["record"]["issues"] = issues
    P["record"]["issues_fail"] = sum(i["severity"] == "fail" for i in issues)
    P["record"]["issues_warn"] = sum(i["severity"] == "warn" for i in issues)
    P["record"]["stability"] = {"run": run, **{k: v for k, v in m.items() if k != "design_agreement"}, "design_agreement": m["design_agreement"]}
    return P["record"]


def review_section(rid, m, run, rec):
    """The stability block appended to review.md (replaced when present)."""
    d = m["design_agreement"]
    lines = [f"## Stability across runs (primary vs {run})", "",
             f"- tasks: {m['tasks_matched']} of {m['tasks_primary']} aligned ({m['tasks_run']} in {run}); arms {m['arms_matched']} of {m['arms_primary']}; outcomes {m['outcomes_matched']} of {m['outcomes_primary']}",
             f"- estimands: {m['estimands_both']} in both runs, {m['estimands_only_primary']} only here, {m['estimands_only_run']} only in {run}",
             f"- estimates: {m['estimates_stable']} stable, {m['estimates_differ']} with a differing field, {m['estimates_missing']} without a counterpart in {run}, {m['estimates_extra_in_run']} extra in {run}"
             + (f" ({m['estimates_other_estimand']} matched by their cell under another estimand)" if m.get("estimates_other_estimand") else ""),
             f"- design cells equal: study {d['study'][0]}/{d['study'][1]}, tasks {d['tasks'][0]}/{d['tasks'][1]}, arms {d['arms'][0]}/{d['arms'][1]}", ""]
    dm = m.get("design_majority")
    if dm:
        lines.insert(-1, f"- design cells over {len(dm.get('runs', []))} runs and the primary: {dm.get('agree', 0)} agree, {dm.get('settled', 0)} settled by a majority (uncertainty marker), {dm.get('unsettled', 0)} unsettled (for a coder)")
    dis = [i for i in rec.get("issues", []) if i["code"] in ("runs_disagree", "task_count_differs", "runs_settled", "runs_unsettled")]
    if dis:
        lines.append("Disagreements:"); lines.append("")
        lines += [f"- `{i['path']}`: {i['message']}" for i in dis[:80]]
        if len(dis) > 80:
            lines.append(f"- … {len(dis) - 80} more")
        lines.append("")
    return "\n".join(lines)


def write_review_section(rid, m, run, rec):
    f = SPLIT / rid / "review.md"
    if not f.exists():
        return
    text = f.read_text(encoding="utf-8")
    head = "## Stability across runs"
    if head in text:
        a = text.index(head)
        rest = text[a + len(head):]
        b = rest.find("\n## ")
        text = text[:a] + (rest[b + 1:] if b >= 0 else "")
    text = text.rstrip("\n") + "\n\n" + review_section(rid, m, run, rec)
    f.write_text(text, encoding="utf-8")


TEXT_FIELDS = {"ai_model"}


def text_same(a, b):
    """Two free-text cells name the same thing: equal after normalisation, or one contains the other."""
    x, y = norm(a), norm(b)
    return x == y or (bool(x) and bool(y) and (x in y or y in x))


def majority(P, per_run):
    """Design cells over the primary and every run (3 or more readings): per cell the votes, the adopted value and
    whether the runs agree, settled (a majority with a dissent) or are unsettled (no majority)."""
    out = {"study": {}, "tasks": {}, "arms": {}}
    def decide(prim_raw, votes_raw, field=None):
        if field in TEXT_FIELDS:                                                                     # free text: the same thing worded differently is agreement
            vals = [value_of(prim_raw)] + [value_of(r) for _, r in votes_raw]
            same = all(text_same(vals[0], v) for v in vals[1:])
            return {"status": "agree" if same else "wording", "adopted": prim_raw, "from": "primary", "votes": {str(v): 1 for v in vals}, "of": len(vals)}
        vals = [(value_of(prim_raw), prim_raw, "primary")] + [(value_of(r), r, name) for name, r in votes_raw]
        c = Counter(v for v, _, _ in vals)
        top, n = c.most_common(1)[0]
        if len(c) == 1:
            return {"status": "agree", "adopted": prim_raw, "from": "primary", "votes": {str(k): v for k, v in c.items()}, "of": len(vals)}
        if n >= 2:
            src = next((raw, name) for v, raw, name in vals if v == top)
            return {"status": "settled", "adopted": src[0], "from": src[1], "votes": {str(k): v for k, v in c.items()}, "of": len(vals)}
        return {"status": "unsettled", "adopted": None, "from": None, "votes": {str(k): v for k, v in c.items()}, "of": len(vals)}
    ps = P["design"].get("study") or {}
    for f in STUDY_FIELDS:
        votes = [(name, d["raw"]["study"][f]) for name, d in per_run if f in d["raw"]["study"]]
        if f in ps or votes:
            out["study"][f] = decide(ps.get(f), votes, f)
    for t in P["design"].get("tasks") or []:
        tid = t.get("task_id")
        for f in TASK_FIELDS:
            votes = [(name, d["raw"]["tasks"][tid][f]) for name, d in per_run if tid in d["raw"]["tasks"] and f in d["raw"]["tasks"][tid]]
            if votes:
                out["tasks"].setdefault(tid, {})[f] = decide(t.get(f), votes, f)
        for a in t.get("arms") or []:
            key = f"{tid}/{a.get('arm_id')}"
            for f in ARM_FIELDS:
                votes = [(name, d["raw"]["arms"][key][f]) for name, d in per_run if key in d["raw"]["arms"] and f in d["raw"]["arms"][key]]
                if votes:
                    out["arms"].setdefault(key, {})[f] = decide(a.get(f), votes, f)
    return out


def set_cell(container, f, raw, source):
    """A design cell of the record takes the adopted value (the primary's quote stays); raw is the run's cell."""
    v = raw.get("value") if isinstance(raw, dict) else raw
    cur = container.get(f)
    if isinstance(cur, dict):
        cur["value"] = v; cur["settled_by"] = source
    else:
        container[f] = {"value": v, "settled_by": source}


def annotate_majority(rec_file, maj, n_runs, runs):
    """After the two-run annotation: the design cells follow the majority; `_runs` and the issues say how each cell
    was settled (runs_settled: a majority with a dissent, an uncertainty marker; runs_unsettled: no majority, for a
    coder). The two-run design warnings are replaced."""
    rec = rec_file["record"]
    issues = [i for i in rec_file.get("issues", []) if not (i["code"] in ("runs_disagree", "runs_settled", "runs_unsettled", "runs_wording") and ".results[" not in i["path"])]
    summary = Counter()
    def apply(container, cells, path):
        alt = {}; found_min = n_runs + 1
        for f, d in cells.items():
            summary[d["status"]] += 1
            if d["status"] == "agree":
                continue
            others = {k: v for k, v in d["votes"].items() if k != str(value_of(d["adopted"]))} if d["adopted"] is not None else d["votes"]
            alt[f] = [[k, v] for k, v in others.items()]
            if d["status"] == "wording":
                issues.append({"severity": "info", "path": f"{path}.{f}", "code": "runs_wording", "message": "free text worded differently: " + " | ".join(d["votes"])})
                continue
            if d["status"] == "settled":
                if d["from"] != "primary":
                    set_cell(container, f, d["adopted"], d["from"])
                found_min = min(found_min, d["votes"][str(value_of(d["adopted"]))])
                issues.append({"severity": "info", "path": f"{path}.{f}", "code": "runs_settled", "message": f"{value_of(d['adopted'])!r} by {d['votes'][str(value_of(d['adopted']))]} of {d['of']} readings; also " + ", ".join(f"{k} ({v})" for k, v in others.items())})
            else:
                found_min = 1
                issues.append({"severity": "fail", "path": f"{path}.{f}", "code": "runs_unsettled", "message": f"{d['of']} readings, no majority: " + ", ".join(f"{k} ({v})" for k, v in d["votes"].items())})
        container["_runs"] = {"found": (n_runs + 1 if found_min == n_runs + 2 else found_min), "of": n_runs + 1, "alt": alt}
    apply(rec.setdefault("study", {}), maj["study"], "study")
    for ti, t in enumerate(rec.get("tasks") or []):
        tid = t.get("task_id") if not isinstance(t.get("task_id"), dict) else t["task_id"].get("value")
        if tid in maj["tasks"]:
            apply(t, maj["tasks"][tid], f"tasks[{ti}]")
        for ai, a in enumerate(t.get("arms") or []):
            aid = a.get("arm_id") if not isinstance(a.get("arm_id"), dict) else a["arm_id"].get("value")
            if f"{tid}/{aid}" in maj["arms"]:
                apply(a, maj["arms"][f"{tid}/{aid}"], f"tasks[{ti}].arms[{ai}]")
    rec_file["issues"] = issues
    rec_file["issues_fail"] = sum(i["severity"] == "fail" for i in issues); rec_file["issues_warn"] = sum(i["severity"] == "warn" for i in issues)
    rec_file.setdefault("stability", {})["design_majority"] = {"runs": runs, **dict(summary)}
    return dict(summary)


def one(rid, runs, write=True):
    """The primary against its runs: the first run carries the estimate comparison and the two-run annotation; with two
    or more runs the design cells follow the majority."""
    if isinstance(runs, str):
        runs = [runs]
    run = runs[0]
    P, R = load(rid, run)
    al = align(P, R)
    from . import match_runs as MR                             # the model's pairs where the alignment left estimands unmatched (match.json, 18 Nov 2026)
    mt = MR.load_match(rid, run)
    paired = MR.apply_match(al, mt) if mt else 0
    est, extras = compare_estimates(P, R, al)
    des = compare_design(P, R, al)
    m = metrics(P, R, al, est, extras, des)
    m["estimands_model_paired"] = paired
    m["estimands_run_only_missed"] = sum(x["reason"] == "not_in_primary" for x in (mt or {}).get("run_only") or [])
    per_run = [(run, des)]
    for extra in runs[1:]:
        _, R2 = load(rid, extra)
        al2 = align(P, R2)
        per_run.append((extra, compare_design(P, R2, al2)))
    maj_summary = None
    if write:
        rec = annotate(P, al, est, des, m, run)
        if len(per_run) >= 2:
            maj_summary = annotate_majority(rec, majority(P, per_run), len(per_run), runs)
            m["design_majority"] = maj_summary
        (SPLIT / rid / "record.json").write_text(json.dumps(rec, indent=1, ensure_ascii=False), encoding="utf-8")
        write_review_section(rid, m, run, rec)
        (SPLIT / rid / "stability.json").write_text(json.dumps({"run": run, "metrics": m, "alignment": {k: v for k, v in al.items() if k in ("tid_map", "aid_map", "oid_map", "estimands", "estimands_only_primary", "estimands_only_run")},
                                                                   "estimates": est, "design": {k: {kk: [list(x) if isinstance(x, tuple) else x for x in vv] for kk, vv in v.items()} if k == "study" else {kk: {f: [list(x) if isinstance(x, tuple) else x for x in pair] for f, pair in vv.items()} for kk, vv in v.items()} for k, v in des.items() if k != "raw"},
                                                                   "runs": runs, "design_majority": maj_summary},
                                                                  indent=1, ensure_ascii=False, default=str), encoding="utf-8")
    return m


def selftest():
    import copy
    P = {"exhibits": {}, "design": {"study": {"scale": {"value": "lab"}, "preregistered": {"value": True}}, "tasks": [{"task_id": "T1", "task_label": {"value": "writing"}, "arms": [{"arm_id": "C", "control_type": {"value": "no_ai"}}, {"arm_id": "T1", "ai_role": {"value": "open_ended_assistance"}}]}]},
         "estimands": {"tasks": [{"task_id": "T1", "name": "Email task", "description": "Improve an email", "sample": "244 students"}],
                       "arms": [{"arm_id": "C", "label": "Control", "is_reference": True, "treatment": "none"}, {"arm_id": "T1", "label": "ChatGPT", "is_reference": False, "treatment": "access to ChatGPT"}],
                       "outcomes": [{"outcome_id": "O1", "measure": "time to complete", "how_measured": "minutes"}, {"outcome_id": "O2", "measure": "quality score", "how_measured": "1-7 rating"}],
                       "estimands": [{"estimand_id": "E1", "task_id": "T1", "arm_id": "T1", "vs_arm_id": "C", "outcome_id": "O1", "subgroup": None, "horizon": None}, {"estimand_id": "E2", "task_id": "T1", "arm_id": "T1", "vs_arm_id": "C", "outcome_id": "O2", "subgroup": None, "horizon": None}]},
         "estimates": {"estimates": [{"estimate_id": "E1_main", "estimand_id": "E1", "role": "main", "source": {"exhibit": "Table 2", "row": "Used AI", "column": "(1)"}, "effect_value": -0.4, "se": 0.1},
                                     {"estimate_id": "E2_main", "estimand_id": "E2", "role": "main", "source": {"exhibit": "Table 2", "row": "Used AI", "column": "(2)"}, "effect_value": 0.3, "se": 0.12}]},
         "record": {"record": {"study": {}, "tasks": [{"task_id": "T1", "arms": [{"arm_id": "C"}, {"arm_id": "T1"}], "results": [{"estimate": "E1_main", "role": "main"}, {"estimate": "E2_main", "role": "main"}]}]}, "issues": []}}
    R = copy.deepcopy(P)
    R["estimands"]["tasks"][0].update(task_id="T9", name="E-mail writing task")                     # renamed and renumbered task
    R["estimands"]["arms"][1].update(arm_id="T7")
    for x in R["estimands"]["estimands"]:
        x["task_id"] = "T9"; x["arm_id"] = "T7"
    R["estimands"]["estimands"][0]["estimand_id"] = "E5"; R["estimands"]["estimands"][1]["estimand_id"] = "E6"
    R["estimates"]["estimates"][0].update(estimand_id="E5", estimate_id="E5_main", se=0.11)         # one shifted number
    R["estimates"]["estimates"][1].update(estimand_id="E6", estimate_id="E6_main")
    R["design"]["study"]["scale"] = {"value": "field"}
    R["design"]["tasks"][0]["task_id"] = "T9"; R["design"]["tasks"][0]["arms"][1]["arm_id"] = "T7"                   # the design file numbers as its own run does
    al = align(P, R); est, extras = compare_estimates(P, R, al); des = compare_design(P, R, al); m = metrics(P, R, al, est, extras, des)
    assert m["tasks_matched"] == 1 and m["arms_matched"] == 2 and m["outcomes_matched"] == 2 and m["estimands_both"] == 2, m
    assert est["E1_main"]["status"] == "numbers_differ" and est["E1_main"]["diff"] == {"se": 0.11} and est["E2_main"]["status"] == "stable", est
    assert m["design_agreement"]["study"] == [1, 2], m["design_agreement"]
    rec = annotate(P, al, est, des, m, "r2")
    codes = Counter(i["code"] for i in rec["issues"])
    assert codes == {"runs_disagree": 2}, codes
    assert rec["record"]["tasks"][0]["results"][0]["_runs"]["alt"] == {"se": [[0.11, 1]]}
    # a third run: scale agrees with r2 (the primary is overruled), preregistered differs everywhere (unsettled), task_label agrees
    R3 = copy.deepcopy(R); R3["design"]["study"]["preregistered"] = {"value": "not_stated"}; R["design"]["study"]["preregistered"] = {"value": False}
    des2 = compare_design(P, R, al); al3 = align(P, R3); des3 = compare_design(P, R3, al3)
    maj = majority(P, [("r2", des2), ("r3", des3)])
    assert maj["study"]["scale"]["status"] == "settled" and value_of(maj["study"]["scale"]["adopted"]) == "field" and maj["study"]["scale"]["from"] == "r2", maj["study"]["scale"]
    assert maj["study"]["preregistered"]["status"] == "unsettled", maj["study"]["preregistered"]
    assert maj["tasks"]["T1"]["task_label"]["status"] == "agree"
    summ = annotate_majority(rec, maj, 2, ["r2", "r3"])
    assert rec["record"]["study"]["scale"]["value"] == "field" and rec["record"]["study"]["_runs"]["found"] == 1, rec["record"]["study"]
    codes = Counter(i["code"] for i in rec["issues"])
    assert codes["runs_settled"] == 1 and codes["runs_unsettled"] == 1 and codes["runs_disagree"] == 1, codes   # the estimate's warning stays
    assert summ == {"agree": 3, "settled": 1, "unsettled": 1}, summ   # scale settled, preregistered unsettled, task_label, control_type, ai_role agree
    print("selftest ok:", {k: v for k, v in m.items() if k.startswith(("tasks", "estimates"))})


def unsettled(rids):
    """The design cells no majority settles (runs_unsettled), one row each with every reading's value, page and quote,
    and empty decision and note columns for the coder."""
    from ..screening.common import load_papers as load_pool
    pool = load_pool(); rows = []
    MISSING = object()                                                                  # the run has no such task or arm
    def cell(raw):
        if raw is MISSING:
            return ("(not found in this run)", "", "")
        v = value_of(raw)
        v = "; ".join(map(str, v)) or "(empty)" if isinstance(v, (list, tuple)) else "(empty)" if v in (None, "") else str(v)
        return (v, raw.get("page") or "", raw.get("quote") or "") if isinstance(raw, dict) else (v, "", "")
    for rid in rids:
        runs = ["r2"] + [r for r in runs_of(rid) if r != "r2"]
        if len(runs) < 2:
            continue
        P, _ = load(rid, runs[0])
        per_run = []
        for r in runs:
            _, R = load(rid, r)
            per_run.append((r, compare_design(P, R, align(P, R))))
        maj = majority(P, per_run)
        tasks = {t.get("task_id"): t for t in P["design"].get("tasks") or []}
        found = []
        for f, d in maj["study"].items():
            found.append(("study", "", "", f, d, P["design"]["study"].get(f), [des["raw"]["study"].get(f) for _, des in per_run]))
        for tid, cs in maj["tasks"].items():
            for f, d in cs.items():
                found.append(("task", tid, "", f, d, tasks[tid].get(f), [des["raw"]["tasks"][tid].get(f) if tid in des["raw"]["tasks"] else MISSING for _, des in per_run]))
        for key, cs in maj["arms"].items():
            tid, aid = key.split("/", 1)
            arm = next(a for a in tasks[tid].get("arms") or [] if a.get("arm_id") == aid)
            for f, d in cs.items():
                found.append(("arm", tid, arm, f, d, arm.get(f), [des["raw"]["arms"][key].get(f) if key in des["raw"]["arms"] else MISSING for _, des in per_run]))
        for level, tid, arm, f, d, prim, reads in found:
            if d["status"] != "unsettled":
                continue
            row = {"record_id": rid, "title": (pool.get(rid) or {}).get("title", ""), "level": level,
                   "task": f"{tid}: {value_of(tasks[tid].get('task_name'))}" if tid else "",
                   "arm": f"{arm.get('arm_id')}: {value_of(arm.get('arm_label'))}" if arm else "", "field": f}
            got = [(name, cell(raw)) for name, raw in [("primary", prim)] + list(zip(runs, reads))]
            row["readings"] = " | ".join(c[0] for _, c in got)
            for name, c in got:
                row[f"{name}_value"], row[f"{name}_page"], row[f"{name}_quote"] = c
            rows.append(row)
    cols = list(dict.fromkeys(k for r in rows for k in r)) + ["decision", "note"]
    out = SPLIT / "design_unsettled.csv"
    with out.open("w", newline="") as fh:
        w = csv.DictWriter(fh, fieldnames=cols, restval=""); w.writeheader(); w.writerows(rows)
    print(f"{len(rows)} unsettled cells in {len({r['record_id'] for r in rows})} papers -> {out}")
    print("by field:", Counter(r["field"] for r in rows).most_common())
    return 0


def main() -> int:
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--rid", action="append"); ap.add_argument("--all", action="store_true"); ap.add_argument("--run", default="r2", help="the first run (carries the estimate comparison)")
    ap.add_argument("--runs", help="comma list of runs (default: every run the paper has, r2 first)"); ap.add_argument("--selftest", action="store_true")
    ap.add_argument("--unsettled", action="store_true", help="write labeling/split/design_unsettled.csv (read only; no record is changed)")
    a = ap.parse_args()
    if a.selftest:
        selftest(); return 0
    if a.unsettled:
        return unsettled([d.name for d in sorted(SPLIT.iterdir()) if (d / "record.json").exists()])
    rids = a.rid or ([d.name for d in sorted(SPLIT.iterdir()) if (d / "runs" / a.run / "record.json").exists()] if a.all else [])
    rows = []
    for rid in rids:
        if not all((SPLIT / rid / f"{n}.json").exists() for n in ("exhibits", "estimands", "estimates", "design", "record")):
            print(f"{rid}: no primary record; skipped", flush=True)   # a run dir without a primary (the primary failed)
            continue
        runs = [x.strip() for x in a.runs.split(",") if x.strip()] if a.runs else ([a.run] + [r for r in runs_of(rid) if r != a.run])
        m = one(rid, runs)
        rows.append({"record_id": rid, "runs": "|".join(runs), **{k: (v if not isinstance(v, dict) else json.dumps(v)) for k, v in m.items()}})
        print(f"{rid}: tasks {m['tasks_primary']}/{m['tasks_run']} ({m['tasks_matched']} matched), estimands both {m['estimands_both']} (+{m['estimands_only_primary']}/+{m['estimands_only_run']} one side), "
              f"estimates stable {m['estimates_stable']}, differ {m['estimates_differ']}, missing {m['estimates_missing']}, extra {m['estimates_extra_in_run']}; design agreement {m['design_agreement']}")
    if a.all and rows:
        with (SPLIT / "unstable.csv").open("w", newline="") as f:
            w = csv.DictWriter(f, fieldnames=list(rows[0].keys())); w.writeheader(); w.writerows(sorted(rows, key=lambda r: -(r["share_unstable_estimates"] or 0)))
        print(f"{len(rows)} papers -> {SPLIT / 'unstable.csv'}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
