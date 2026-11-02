#!/usr/bin/env python3
"""How stable the extraction is between two independent runs of the same paper: the runs aligned by content (task
names, arm labels, outcome measures, cited cells), then per task, arm, outcome, estimand, estimate and design cell
whether the second run found the same thing. The primary record is annotated with `_runs` (found, of, alt) on the
rows and cells that differ — the contract the assisted import and merge already read — and the issues
runs_disagree, not_in_all_runs and task_count_differs join its list.

    python3 -m scripts.extraction.stability --rid RID [--run r2]     # one paper: stability.json + the annotation
    python3 -m scripts.extraction.stability --all [--run r2]         # every paper with that run; labeling/split/unstable.csv
    python3 -m scripts.extraction.stability --selftest
"""
import argparse
import csv
import difflib
import json
import sys
from collections import Counter, defaultdict
from pathlib import Path

if __package__ in (None, ""):
    sys.path.insert(0, str(Path(__file__).resolve().parents[2]))
    __package__ = "scripts.extraction"

from .pass_checks import NUMS, norm  # noqa: E402

ROOT = Path(__file__).resolve().parents[2]
SPLIT = ROOT / "labeling" / "split"
STUDY_FIELDS = ("scale", "research_design", "experimental_design", "unit_of_analysis", "data_source", "period_start_year", "period_end_year", "sample_size", "preregistered", "incentivized", "focus_topic", "focus_dimension")
TASK_FIELDS = ("task_label", "soc_major_group", "task_structure", "task_embodiment")
ARM_FIELDS = ("control_type", "sample_population_type", "sample_expertise", "sample_representativeness", "ai_model", "ai_role", "is_agentic", "ai_measure")


def sim(a, b):
    return difflib.SequenceMatcher(None, norm(a), norm(b)).ratio()


def greedy(prim, run, text, floor, ident=None):
    """Greedy one-to-one alignment of two lists by text similarity: {primary index: run index}. Among equally similar
    pairs (two outcomes with the same wording, say) the pair with the same id wins, so identical runs align as identity."""
    same = (lambda p, r: 1 if ident and ident(p) == ident(r) else 0)
    pairs = sorted(((sim(text(p), text(r)), same(p, r), p["_i"], r["_i"]) for p in prim for r in run), reverse=True)
    used_p, used_r, out = set(), set(), {}
    for s, _, i, j in pairs:
        if s < floor:
            break
        if i in used_p or j in used_r:
            continue
        out[i] = j; used_p.add(i); used_r.add(j)
    return out


def value_of(x):
    v = x.get("value") if isinstance(x, dict) else x
    return tuple(sorted(map(str, v))) if isinstance(v, list) else v


def load(rid, run):
    def pass_files(d):
        return {n: json.loads((d / f"{n}.json").read_text(encoding="utf-8")) for n in ("exhibits", "estimands", "estimates", "design", "record")}
    return pass_files(SPLIT / rid), pass_files(SPLIT / rid / "runs" / run)


def align(P, R):
    """The run's ids in terms of the primary's: tasks, arms, outcomes; then the estimands by key."""
    pes, res = P["estimands"], R["estimands"]
    for lst in (pes["tasks"], res["tasks"], pes["arms"], res["arms"], pes["outcomes"], res["outcomes"]):
        for i, x in enumerate(lst):
            x["_i"] = i
    tmap = greedy(pes["tasks"], res["tasks"], lambda t: f"{t.get('name', '')} {t.get('description', '')} {t.get('sample', '')}", 0.5, lambda t: t.get("task_id"))
    task_id = {t["_i"]: t["task_id"] for t in pes["tasks"]}; rtask_id = {t["_i"]: t["task_id"] for t in res["tasks"]}
    tid_map = {rtask_id[j]: task_id[i] for i, j in tmap.items()}                                   # run task id -> primary task id
    # arms: reference to reference, the others by label + treatment
    amap = greedy([a for a in pes["arms"] if a.get("is_reference")], [a for a in res["arms"] if a.get("is_reference")], lambda a: f"{a.get('label', '')} {a.get('treatment', '')}", 0.3, lambda a: a.get("arm_id"))   # a paper may have several reference arms
    amap.update(greedy([a for a in pes["arms"] if not a.get("is_reference")], [a for a in res["arms"] if not a.get("is_reference")], lambda a: f"{a.get('label', '')} {a.get('treatment', '')}", 0.5, lambda a: a.get("arm_id")))
    aid_map = {res["arms"][j]["arm_id"]: pes["arms"][i]["arm_id"] for i, j in amap.items()}
    omap = greedy(pes["outcomes"], res["outcomes"], lambda o: f"{o.get('measure', '')} {o.get('how_measured', '')}", 0.6, lambda o: o.get("outcome_id"))
    oid_map = {res["outcomes"][j]["outcome_id"]: pes["outcomes"][i]["outcome_id"] for i, j in omap.items()}
    key = lambda x, tm, am, om: (tm.get(x.get("task_id"), f"?{x.get('task_id')}"), am.get(x.get("arm_id"), f"?{x.get('arm_id')}"), am.get(x.get("vs_arm_id"), f"?{x.get('vs_arm_id')}"), om.get(x.get("outcome_id"), f"?{x.get('outcome_id')}"), norm(x.get("subgroup")), norm(x.get("horizon")))
    ident = lambda d: {k: k for k in d}
    pk = {key(x, ident({t["task_id"] for t in pes["tasks"]}), ident({a["arm_id"] for a in pes["arms"]}), ident({o["outcome_id"] for o in pes["outcomes"]})): x["estimand_id"] for x in pes["estimands"]}
    rk = {key(x, tid_map, aid_map, oid_map): x["estimand_id"] for x in res["estimands"]}
    emap = {pk[k]: rk[k] for k in pk if k in rk}                                                    # primary estimand id -> run estimand id
    return {"tasks": tmap, "arms": amap, "outcomes": omap, "tid_map": tid_map, "aid_map": aid_map, "oid_map": oid_map, "estimands": emap,
            "estimands_only_primary": [v for k, v in pk.items() if k not in rk], "estimands_only_run": [v for k, v in rk.items() if k not in pk]}


def src_key(e):
    s = e.get("source") or {}
    return (norm(s.get("exhibit")), norm(s.get("panel")), norm(s.get("row")), norm(s.get("column")))


def compare_estimates(P, R, al):
    """Per primary estimate: stable, numbers_differ (with the differing fields) or missing_in_run; plus the run's extras."""
    rest = defaultdict(list)
    for e in R["estimates"]["estimates"]:
        rest[e.get("estimand_id")].append(e)
    out, extras = {}, 0
    rinv = {v: k for k, v in al["estimands"].items()}
    used = set()
    for e in P["estimates"]["estimates"]:
        rid_est = al["estimands"].get(e.get("estimand_id"))
        cands = rest.get(rid_est, []) if rid_est else []
        m = next((c for c in cands if id(c) not in used and src_key(c) == src_key(e)), None)
        if m is None:
            m = next((c for c in cands if id(c) not in used and c.get("effect_value") not in (None, "") and str(c.get("effect_value")) == str(e.get("effect_value"))), None)
        if m is None:
            out[e["estimate_id"]] = {"status": "missing_in_run", "diff": {}}
            continue
        used.add(id(m))
        diff = {k: m.get(k) for k in NUMS + ("role",) if str(e.get(k) if e.get(k) is not None else "") != str(m.get(k) if m.get(k) is not None else "")}
        out[e["estimate_id"]] = {"status": "numbers_differ" if diff else "stable", "diff": diff, "run_estimate": m.get("estimate_id")}
    for eid_r, cands in rest.items():
        extras += sum(1 for c in cands if id(c) not in used and eid_r in rinv)
    return out, extras


def compare_design(P, R, al):
    pd, rd = P["design"], R["design"]
    out = {"study": {}, "tasks": {}, "arms": {}}
    ps, rs = pd.get("study") or {}, rd.get("study") or {}
    for f in STUDY_FIELDS:
        if f in ps or f in rs:
            out["study"][f] = (value_of(ps.get(f)), value_of(rs.get(f)))
    ptasks = {t.get("task_id"): t for t in pd.get("tasks") or []}; rtasks = {t.get("task_id"): t for t in rd.get("tasks") or []}
    rinv_t = {v: k for k, v in al["tid_map"].items()}
    for tid, t in ptasks.items():
        rt = rtasks.get(rinv_t.get(tid))
        if rt:
            out["tasks"][tid] = {f: (value_of(t.get(f)), value_of(rt.get(f))) for f in TASK_FIELDS if f in t or f in rt}
            parms = {a.get("arm_id"): a for a in t.get("arms") or []}; rarms = {a.get("arm_id"): a for a in rt.get("arms") or []}
            rinv_a = {v: k for k, v in al["aid_map"].items()}
            for aid, a in parms.items():
                ra = rarms.get(rinv_a.get(aid))
                if ra:
                    out["arms"][f"{tid}/{aid}"] = {f: (value_of(a.get(f)), value_of(ra.get(f))) for f in ARM_FIELDS if f in a or f in ra}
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


def one(rid, run, write=True):
    P, R = load(rid, run)
    al = align(P, R)
    est, extras = compare_estimates(P, R, al)
    des = compare_design(P, R, al)
    m = metrics(P, R, al, est, extras, des)
    if write:
        rec = annotate(P, al, est, des, m, run)
        (SPLIT / rid / "record.json").write_text(json.dumps(rec, indent=1, ensure_ascii=False), encoding="utf-8")
        (SPLIT / rid / "stability.json").write_text(json.dumps({"run": run, "metrics": m, "alignment": {k: v for k, v in al.items() if k in ("tid_map", "aid_map", "oid_map", "estimands", "estimands_only_primary", "estimands_only_run")},
                                                                   "estimates": est, "design": {k: {kk: [list(x) if isinstance(x, tuple) else x for x in vv] for kk, vv in v.items()} if k == "study" else {kk: {f: [list(x) if isinstance(x, tuple) else x for x in pair] for f, pair in vv.items()} for kk, vv in v.items()} for k, v in des.items()}},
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
    al = align(P, R); est, extras = compare_estimates(P, R, al); des = compare_design(P, R, al); m = metrics(P, R, al, est, extras, des)
    assert m["tasks_matched"] == 1 and m["arms_matched"] == 2 and m["outcomes_matched"] == 2 and m["estimands_both"] == 2, m
    assert est["E1_main"]["status"] == "numbers_differ" and est["E1_main"]["diff"] == {"se": 0.11} and est["E2_main"]["status"] == "stable", est
    assert m["design_agreement"]["study"] == [1, 2], m["design_agreement"]
    rec = annotate(P, al, est, des, m, "r2")
    codes = Counter(i["code"] for i in rec["issues"])
    assert codes == {"runs_disagree": 2}, codes
    assert rec["record"]["tasks"][0]["results"][0]["_runs"]["alt"] == {"se": [[0.11, 1]]}
    print("selftest ok:", {k: v for k, v in m.items() if k.startswith(("tasks", "estimates"))})


def main() -> int:
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--rid", action="append"); ap.add_argument("--all", action="store_true"); ap.add_argument("--run", default="r2"); ap.add_argument("--selftest", action="store_true")
    a = ap.parse_args()
    if a.selftest:
        selftest(); return 0
    rids = a.rid or ([d.name for d in sorted(SPLIT.iterdir()) if (d / "runs" / a.run / "record.json").exists()] if a.all else [])
    rows = []
    for rid in rids:
        m = one(rid, a.run)
        rows.append({"record_id": rid, **{k: (v if not isinstance(v, dict) else json.dumps(v)) for k, v in m.items()}})
        print(f"{rid}: tasks {m['tasks_primary']}/{m['tasks_run']} ({m['tasks_matched']} matched), estimands both {m['estimands_both']} (+{m['estimands_only_primary']}/+{m['estimands_only_run']} one side), "
              f"estimates stable {m['estimates_stable']}, differ {m['estimates_differ']}, missing {m['estimates_missing']}, extra {m['estimates_extra_in_run']}; design agreement {m['design_agreement']}")
    if a.all and rows:
        with (SPLIT / "unstable.csv").open("w", newline="") as f:
            w = csv.DictWriter(f, fieldnames=list(rows[0].keys())); w.writeheader(); w.writerows(sorted(rows, key=lambda r: -(r["share_unstable_estimates"] or 0)))
        print(f"{len(rows)} papers -> {SPLIT / 'unstable.csv'}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
