#!/usr/bin/env python3
"""One headline estimate per unit — outcome kind × task × arm pair — of every record (the user's rule, 18 Nov 2026).

Candidates are the unit's contrast rows. Out first: interaction coefficients and rows at a pre-treatment horizon.
Then tiers, best first: a composite or overall measure when a quality or time unit has one beside other measures
(the components then leave the pooled models), the full sample before a subgroup, an intention-to-treat estimate
before a usage-adjusted one. Within the best tier the abstract's claim decides when the headline plan
(labeling/headline_plan/trial_<rid>.json) names exactly one candidate; otherwise a fixed order: role (main,
supporting, robustness), main-text exhibit before appendix, the unit's primary horizon (the one most rows share),
the first outcome the paper defines, the first estimate id. Every unit records which rule chose.

A unit with an AI-alone arm on either side (taxonomy.ai_alone_arm: no person did the work) gets no headline and is listed under
`ai_alone_units` instead: the analysis compares people working with the AI against people working without it (the user,
20 Nov 2026).

    python3 -m scripts.extraction.headlines --rid RID [--rid …]        # print the units of a paper
    python3 -m scripts.extraction.headlines --all                      # labeling/split/<rid>/headlines.json for every record
    python3 -m scripts.extraction.headlines --release DIR              # DIR/headlines.json for the papers of a dashboard release
    python3 -m scripts.extraction.headlines --selftest
"""
import argparse
import json
import re
import sys
from collections import Counter, defaultdict
from pathlib import Path

if __package__ in (None, ""):
    sys.path.insert(0, str(Path(__file__).resolve().parents[2]))
    __package__ = "scripts.extraction"

from . import taxonomy as T  # noqa: E402

ROOT = Path(__file__).resolve().parents[2]
SPLIT = ROOT / "labeling" / "split"
PLANS = ROOT / "labeling" / "headline_plan"
FULL = {"", "full sample", "all", "overall", "pooled", "whole sample", "entire sample", "all participants", "total", "none", "main sample", "everyone", "all workers", "all subjects"}
PRE = re.compile(r"\bpre[- ]?(treatment|period|test|intervention|deployment)|baseline period|before (the )?(treatment|ai|intervention)", re.I)
APPENDIX = re.compile(r"appendix|\b[A-Z]\d{1,2}\b|supplement|online", re.I)
COMPOSITE = re.compile(r"\b(composite|index|overall|aggregate|aggregated|combined|summary score|total score|global (score|rating)|average of|mean of|sum of)\b", re.I)
ROLE_RANK = {"main": 0, "supporting": 1, "robustness": 2}
AGGREGATE = re.compile(r"\b(composite|overall|aggregate|aggregated|combined|average|mean|total|summary|global|sum)\b", re.I)   # the words that make a measure an aggregate of others
COMPOSITE_KINDS = {"productivity_quality", "productivity_time"}   # where a composite aggregates the unit's other measures; secondary and other are grab-bags
ITT = {"itt", "not_applicable", None, ""}


def val(c):
    return c.get("value") if isinstance(c, dict) else c


def nat(s):
    return [int(t) if t.isdigit() else t for t in re.split(r"(\d+)", str(s or ""))]


def load_plan(rid):
    f = PLANS / f"trial_{rid}.json"
    return json.loads(f.read_text(encoding="utf-8")) if f.exists() else None


def plan_mains(plan, task, kind, arm, vs):
    """The estimate ids the plan's decision names for the unit that holds this arm pair (its `main` list), or None."""
    if not plan:
        return None
    dec = {d["unit"]: d for d in plan.get("decisions") or []}
    for u in plan.get("units") or []:
        if u.get("task") == task and u.get("category") == kind and any(list(p) == [arm, vs] for p in u.get("arm_pairs") or []):
            d = dec.get(u["id"]) or {}
            return list(d.get("main") or []), d.get("branch")
    return None


def composites(rows, outcomes):
    """The composite outcomes of a unit: measures whose name or description says so, when the unit has other measures."""
    oids = {val(r.get("outcome")) for r in rows}
    if len(oids) < 2:
        return set()
    out = set()
    for o in oids:
        oc = outcomes.get(o) or {}
        text = f"{val(oc.get('measure')) or ''} {val(oc.get('how_measured')) or ''} " + " ".join(str(val(r.get("measure")) or "") for r in rows if val(r.get("outcome")) == o)
        if COMPOSITE.search(text):
            out.add(o)
    return out


def units_of(rec, plan=None, left_out=None, overrides=None):
    """The units of a record with their headline: [{kind, task, arm, vs_arm, headline, rule, tier, candidates, composite, excluded, plan}].
    A unit with an AI-alone arm on either side is not among them; it is appended to `left_out` when a list is given.
    `overrides` = {(task, arm, vs_arm): why} from labeling/split/fixes.jsonl (fixes.py): an arm pair a coder ruled is not an
    effect of the AI (two countries' arms, high against low usage within the treated, a subgroup-only variant contrast) keeps
    its unit, with no headline and the reason as its rule (24 Nov 2026)."""
    out = []
    overrides = overrides or {}
    for t in rec.get("tasks") or []:
        tid = t.get("task_id")
        outcomes = {val(o.get("outcome_id")): o for o in t.get("outcomes") or []}
        alone = {val(a.get("arm_id")) for a in t.get("arms") or [] if T.ai_alone_arm(a)}
        groups = defaultdict(list)
        for r in t.get("results") or []:
            if not val(r.get("vs_arm")):
                continue
            kind = val(r.get("finding_type")) or val(r.get("outcome_class")) or "other"
            groups[(kind, val(r.get("arm")), val(r.get("vs_arm")))].append(r)
        for (kind, arm, vs), rows in sorted(groups.items(), key=lambda kv: (nat(kv[0][1]), nat(kv[0][2]), kv[0][0])):
            if arm in alone or vs in alone:                     # no person did the work on one side: outside the analysis
                if left_out is not None:
                    left_out.append({"kind": kind, "task": tid, "arm": arm, "vs_arm": vs, "candidates": len(rows)})
                continue
            unit = {"kind": kind, "task": tid, "arm": arm, "vs_arm": vs, "candidates": len(rows), "headline": None, "rule": None, "tier": None,
                    "composite": None, "excluded": [], "plan": None}
            if (tid, arm, vs) in overrides:
                unit["rule"] = f"no headline, by a coder's override: {overrides[(tid, arm, vs)]}"; out.append(unit); continue
            cands = [r for r in rows if val(r.get("contrast_type")) != "interaction" and val(r.get("effect_type")) != "interaction"
                     and not PRE.search(str(val(r.get("horizon")) or ""))]
            if not cands:
                unit["rule"] = "no candidate (interaction or pre-treatment rows only)"; out.append(unit); continue
            comp = composites(cands, outcomes) if kind in COMPOSITE_KINDS else set()
            tier = lambda r: (0 if val(r.get("outcome")) in comp else 1 if comp else 0,
                              0 if (val(r.get("subgroup")) or "").strip().lower() in FULL else 1,
                              0 if val(r.get("estimand_type")) in ITT else 1)
            best = min(tier(r) for r in cands)
            top = [r for r in cands if tier(r) == best]
            unit["tier"] = {"composite": best[0] == 0 and bool(comp), "full_sample": best[1] == 0, "itt": best[2] == 0}
            if comp and best[0] == 0:
                unit["composite"] = sorted(comp)[0] if len(comp) == 1 else sorted(comp)
                unit["excluded"] = [r.get("estimate_id") for r in rows if val(r.get("outcome")) not in comp and r.get("estimate_id")]
            pm = plan_mains(plan, tid, kind, arm, vs)
            chosen, rule = None, None
            if pm is not None:
                ids, branch = pm
                hit = [r for r in top if r.get("estimate_id") in set(ids)]
                unit["plan"] = {"branch": branch, "named": len(ids), "in_record": sum(1 for i in ids if any(r.get("estimate_id") == i for r in rows)), "in_tier": len(hit)}
                if len(hit) == 1:
                    chosen, rule = hit[0], "claim"
            if chosen is None:
                hz = Counter(str(val(r.get("horizon")) or "") for r in top).most_common()
                top_n = max(n for _, n in hz)
                primary = sorted([h for h, n in hz if n == top_n], key=nat)[0]
                top.sort(key=lambda r: (ROLE_RANK.get(r.get("role"), 3), 1 if APPENDIX.search(str(val(r.get("source")) or "")) else 0,
                                        0 if str(val(r.get("horizon")) or "") == primary else 1, nat(val(r.get("outcome"))), nat(r.get("estimate_id"))))
                chosen, rule = top[0], ("composite" if unit["tier"]["composite"] else "order")
            unit["headline"], unit["rule"] = chosen.get("estimate_id"), rule
            unit["outcome"], unit["measure"], unit["horizon"] = val(chosen.get("outcome")), val(chosen.get("measure")), val(chosen.get("horizon"))
            out.append(unit)
    return out


def one(rid, write=True):
    f = SPLIT / rid / "record.json"
    if not f.exists():
        return None
    rec = json.loads(f.read_text(encoding="utf-8"))["record"]
    left_out = []
    from .fixes import unit_overrides
    units = units_of(rec, load_plan(rid), left_out, unit_overrides(rid))
    res = {"record_id": rid, "rule": "composite > full sample > ITT; the abstract's claim when it names one; else role, main text, primary horizon, first outcome, first estimate",
           "units": units, "headlines": [u["headline"] for u in units if u["headline"]], "excluded": sorted({e for u in units for e in u["excluded"]}),
           "ai_alone_units": left_out}
    if write:
        (SPLIT / rid / "headlines.json").write_text(json.dumps(res, indent=1, ensure_ascii=False), encoding="utf-8")
    return res


def release_sidecar(folder, rids=None):
    """DIR/headlines.json over the papers of a release (every record when rids is None): {rid: {headlines, excluded, units}}."""
    folder = Path(folder)
    studies = json.loads((folder / "studies.json").read_text(encoding="utf-8")).get("studies", {}) if (folder / "studies.json").exists() else {}
    rids = list(rids) if rids is not None else sorted(studies) or sorted(d.name for d in SPLIT.iterdir() if (d / "record.json").exists())
    papers = {}
    for rid in rids:
        res = one(rid, write=False)
        if res:
            papers[rid] = {"headlines": res["headlines"], "excluded": res["excluded"], "units": res["units"]}
    out = {"note": "one headline estimate per outcome kind × task × arm pair (scripts/extraction/headlines.py); `excluded` are the components of a composite, out of the pooled models",
           "papers": papers}
    (folder / "headlines.json").write_text(json.dumps(out, indent=1, ensure_ascii=False), encoding="utf-8")
    return papers


def summary(results):
    rules = Counter(); tiers = Counter(); plan = Counter(); units = 0; excl = 0
    for res in results:
        for u in res["units"]:
            units += 1; rules[u["rule"] or "none"] += 1
            if u["tier"]:
                tiers["composite"] += u["tier"]["composite"]; tiers["subgroup only"] += not u["tier"]["full_sample"]; tiers["usage-adjusted only"] += not u["tier"]["itt"]
            p = u.get("plan")
            plan["no plan unit" if p is None else "stale ids" if p["named"] and not p["in_record"] else "named one in tier" if p["in_tier"] == 1 else "named several" if p["in_tier"] > 1 else "named none in tier"] += 1
        excl += len(res["excluded"])
    return {"units": units, "rules": dict(rules), "tiers": dict(tiers), "plan": dict(plan), "excluded_rows": excl}


def selftest():
    rec = {"tasks": [{"task_id": "T1", "outcomes": [{"outcome_id": "O1", "measure": "Overall quality index", "how_measured": "average of the three ratings"},
                                                    {"outcome_id": "O2", "measure": "Accuracy", "how_measured": "rating"}, {"outcome_id": "O3", "measure": "Time", "how_measured": "minutes"}],
                      "results": [
                          {"estimate_id": "e1", "arm": "T", "vs_arm": "C", "outcome": "O2", "measure": "Accuracy", "finding_type": "productivity_quality", "subgroup": "full sample", "horizon": None, "role": "main", "estimand_type": "itt", "source": "Table 2"},
                          {"estimate_id": "e2", "arm": "T", "vs_arm": "C", "outcome": "O1", "measure": "Overall quality index", "finding_type": "productivity_quality", "subgroup": "full sample", "horizon": None, "role": "supporting", "estimand_type": "itt", "source": "Table 2"},
                          {"estimate_id": "e3", "arm": "T", "vs_arm": "C", "outcome": "O1", "measure": "Overall quality index", "finding_type": "productivity_quality", "subgroup": "novices", "horizon": None, "role": "main", "estimand_type": "itt", "source": "Table 3"},
                          {"estimate_id": "e4", "arm": "T", "vs_arm": "C", "outcome": "O3", "measure": "Time", "finding_type": "productivity_time", "subgroup": "full sample", "horizon": "task 1 (pre-treatment)", "role": "main", "estimand_type": "itt", "source": "Table 1"},
                          {"estimate_id": "e5", "arm": "T", "vs_arm": "C", "outcome": "O3", "measure": "Time", "finding_type": "productivity_time", "subgroup": "full sample", "horizon": "task 2", "role": "main", "estimand_type": "tot", "source": "Table A1"},
                          {"estimate_id": "e6", "arm": "T", "vs_arm": "C", "outcome": "O3", "measure": "Time", "finding_type": "productivity_time", "subgroup": "full sample", "horizon": "task 2", "role": "supporting", "estimand_type": "itt", "source": "text"},
                          {"estimate_id": "e7", "arm": "T", "vs_arm": "C", "outcome": "O3", "measure": "Time", "finding_type": "productivity_time", "subgroup": "full sample", "horizon": "task 2", "role": "main", "estimand_type": "itt", "contrast_type": "interaction", "source": "Table 2"}]}]}
    plan = {"units": [{"id": "U1", "task": "T1", "category": "productivity_time", "arm_pairs": [["T", "C"]]}], "decisions": [{"unit": "U1", "main": ["e5", "e6"], "branch": "one claim, numeric"}]}
    units = {(u["kind"]): u for u in units_of(rec, plan)}
    q, t = units["productivity_quality"], units["productivity_time"]
    rec2 = json.loads(json.dumps(rec)); rec2["tasks"][0]["arms"] = [{"arm_id": "C", "control_type": "ai_alone"}, {"arm_id": "T"}]
    left = []
    assert units_of(rec2, None, left) == [] and len(left) == 2, left    # an AI-alone reference arm: every unit of the pair is left out
    assert q["headline"] == "e2" and q["rule"] == "composite" and q["excluded"] == ["e1"] and q["composite"] == "O1", q     # the composite, full sample, beats the main-role component
    assert t["headline"] == "e6" and t["rule"] == "claim", t          # pre-treatment and interaction rows out; ITT tier (e6) over TOT (e5); the claim names e6
    print("selftest ok")


def main() -> int:
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--rid", action="append"); ap.add_argument("--all", action="store_true"); ap.add_argument("--release"); ap.add_argument("--selftest", action="store_true")
    a = ap.parse_args()
    if a.selftest:
        selftest(); return 0
    if a.release:
        papers = release_sidecar(a.release)
        print(f"{len(papers)} papers -> {Path(a.release) / 'headlines.json'}; " + json.dumps(summary([{"units": p["units"], "excluded": p["excluded"]} for p in papers.values()])))
        return 0
    rids = a.rid or ([d.name for d in sorted(SPLIT.iterdir()) if (d / "record.json").exists()] if a.all else [])
    results = [r for r in (one(rid, write=a.all or len(rids) > 1) for rid in rids) if r]
    if a.rid and len(rids) == 1:
        for u in results[0]["units"]:
            print(f"  {u['kind']:24s} {u['task']} {u['arm']} vs {u['vs_arm']}: {u['headline']} ({u['rule']}; {u['candidates']} candidates; {u.get('measure')}, {u.get('horizon') or 'post'})"
                  + (f"; composite {u['composite']}, {len(u['excluded'])} component rows excluded" if u["composite"] else "") + (f"; plan: {u['plan']}" if u.get("plan") else ""))
    print(f"{len(results)} papers; " + json.dumps(summary(results)))
    return 0


if __name__ == "__main__":
    sys.exit(main())
