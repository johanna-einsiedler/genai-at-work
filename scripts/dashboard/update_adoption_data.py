#!/usr/bin/env python3
"""Update dashboard/data/adoption/{adoption.json, networks.json, trends.json, geo_analytics.json}:
  1. Remove Microsoft (Tomlinson) from adoption.json and networks.json, and recompute
     3-platform composite ranks (Anthropic, OpenAI, Google ATLAS).
  2. Project OpenAI Signals R2 (165 O*NET IWAs across all quarters & countries) directly
     to civilian 6-digit SOC 2018 using DWA_Reference.txt + Tasks_to_DWAs.txt, weighting
     each IWA's split across its constituent SOCs by official US BLS OEWS employment
     (Emp_s / sum Emp) so small occupations like Historians are not inflated relative to
     large ones.
  3. Roll up those detailed 6-digit SOC shares additively using official SOC 2018 hierarchy
     (including all 13 Physician specialties 29-1211..29-1229 -> 29-1210 Physicians) into:
     - networks.json detailed and broad
     - adoption.json oai_detailed, occupations (302 broad), major_groups (22 major),
       correlations (recomputed Spearman rho), and 3-platform mean_pctile
     - trends.json openai_occ (all 7 quarters, global & US, top8 & major_titles)
     - geo_analytics.json region_profiles.*.oai_major (reference window Q2 2026)
     Guarantees exact consistency across every chart and table on the page.
"""
from __future__ import annotations

import argparse
import csv
import json
import math
from collections import defaultdict
from pathlib import Path
from typing import Dict, List, Tuple

from scripts.exposure.crosswalks import TaxonomySpine, WeightRegistry

ROOT = Path(__file__).resolve().parents[2]
T2_DIR = ROOT / "t2_adoption_exposure"
DASH_ADOPT = ROOT / "dashboard" / "data" / "adoption"
_TIE_DECIMALS = 9


def compute_openai_all_quarters() -> Tuple[
    TaxonomySpine,
    str,
    Dict[str, Dict[str, Dict[str, float]]],
]:
    """Return (spine, weight_profile, by_quarter[q][country][soc6] -> share_pct)."""
    spine = TaxonomySpine(T2_DIR)
    weights = WeightRegistry()
    weights.load_us_oews_defaults(T2_DIR, spine)
    w_prof = weights.default_us_profile
    emp_map = weights.get("soc2018", w_prof)
    valid_soc = set(spine.soc2018_titles)

    dwa_to_iwa: Dict[str, str] = {}
    with open(T2_DIR / "crosswalks" / "DWA_Reference.txt", newline="", encoding="utf-8") as fh:
        for row in csv.DictReader(fh, delimiter="\t"):
            dwa_to_iwa[row["DWA ID"].strip()] = row["IWA ID"].strip()

    iwa_to_soc6: Dict[str, set] = defaultdict(set)
    with open(T2_DIR / "crosswalks" / "Tasks_to_DWAs.txt", newline="", encoding="utf-8") as fh:
        for row in csv.DictReader(fh, delimiter="\t"):
            iwa = dwa_to_iwa.get(row["DWA ID"].strip())
            if iwa:
                soc6 = row["O*NET-SOC Code"].strip()[:7]
                if soc6 in valid_soc:
                    iwa_to_soc6[iwa].add(soc6)

    # Precompute employment-weighted split weights per IWA
    iwa_weights: Dict[str, List[Tuple[str, float]]] = {}
    for iwa, tgts in iwa_to_soc6.items():
        tot_emp = sum(emp_map.get(s, 0.0) for s in tgts)
        if tot_emp > 0:
            iwa_weights[iwa] = [(s, emp_map.get(s, 0.0) / tot_emp) for s in sorted(tgts) if emp_map.get(s, 0.0) > 0]
        else:
            iwa_weights[iwa] = [(s, 1.0 / len(tgts)) for s in sorted(tgts)]

    by_q: Dict[str, Dict[str, Dict[str, float]]] = defaultdict(lambda: defaultdict(lambda: defaultdict(float)))
    oai_csv = T2_DIR / "usage" / "openai_r2_work_iwa_country_quarter.csv"
    with open(oai_csv, newline="", encoding="utf-8") as fh:
        for row in csv.DictReader(fh):
            q = row["quarter"]
            c = row["country"]
            iwa = row["iwa_cleaned"]
            sh = float(row["share_of_messages"]) * 100.0
            pairs = iwa_weights.get(iwa)
            if not pairs:
                continue
            cmap = by_q[q][c]
            for s, w in pairs:
                cmap[s] += sh * w

    return spine, w_prof, by_q


def avg_ranks(vals: List[float]) -> List[float]:
    rvals = [round(v, _TIE_DECIMALS) for v in vals]
    n = len(rvals)
    order = sorted(range(n), key=lambda i: rvals[i])
    out = [0.0] * n
    i = 0
    while i < n:
        j = i
        while j + 1 < n and rvals[order[j + 1]] == rvals[order[i]]:
            j += 1
        r = 0.5 * (i + j) + 1.0
        for k in range(i, j + 1):
            out[order[k]] = r
        i = j + 1
    return out


def midrank_pctiles(vals: List[float], scale: float = 100.0) -> List[float]:
    n = len(vals)
    if n <= 1:
        return [scale / 2.0] * n
    return [scale * (r - 1.0) / (n - 1.0) for r in avg_ranks(vals)]


def spearman(xs: List[float], ys: List[float]) -> float:
    rx, ry = avg_ranks(xs), avg_ranks(ys)
    n = len(rx)
    mx, my = sum(rx) / n, sum(ry) / n
    sxx = sum((x - mx) ** 2 for x in rx)
    syy = sum((y - my) ** 2 for y in ry)
    sxy = sum((x - mx) * (y - my) for x, y in zip(rx, ry))
    return sxy / math.sqrt(sxx * syy) if sxx > 0 and syy > 0 else 0.0


def _rollup_major(soc6_map: Dict[str, float]) -> Dict[str, float]:
    out: Dict[str, float] = defaultdict(float)
    for code, v in soc6_map.items():
        out[code[:2] + "-0000"] += v
    return dict(out)


def recompute_anthropic_broad(ad: dict, spine: TaxonomySpine, aei_csv: Path) -> int:
    """Re-aggregate Anthropic AEI R6 broad shares (anth_us / anth_global) from the raw O*NET-SOC rows
    using the official SOC 2018 hierarchy, so all 13 Physician specialties (incl. 29-1221..29-1229)
    roll into 29-1210 Physicians. Mean over the release's months, matching the original build."""
    raw: Dict[Tuple[str, str], Dict[str, float]] = defaultdict(lambda: defaultdict(float))
    months = set()
    with open(aei_csv, newline="", encoding="utf-8") as fh:
        for r in csv.DictReader(fh):
            if (r["category_name"] == "soc_occupation" and r["metric_id"] == "pct"
                    and r["hierarchy_level"] == "0" and r["geo_id"] in ("USA", "GLOBAL")):
                months.add(r["date_start"])
                raw[(r["geo_id"], r["date_start"])][r["node_external_id"]] += float(r["value"])
    if not months:
        return 0
    changed = 0
    for geo, key, nd in (("USA", "anth_us", 3), ("GLOBAL", "anth_global", 3)):
        agg: Dict[str, float] = defaultdict(float)
        for m in months:
            for code, v in raw[(geo, m)].items():
                c6 = code[:7]
                agg[spine.soc2018_to_broad.get(c6, c6[:6] + "0")] += v / len(months)
        for o in ad["occupations"]:
            b = o["broad_soc"]
            if b in agg and abs(o.get(key, 0.0) - agg[b]) > 0.006:
                o[key] = round(agg[b], nd)
                changed += 1
    return changed


def main() -> None:
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--aei", type=Path, default=None,
                    help="Optional Anthropic AEI R6 aei_claude_ai_*.csv to re-aggregate Anthropic broad shares "
                         "with the official SOC 2018 hierarchy.")
    args = ap.parse_args()

    spine, w_prof, by_q = compute_openai_all_quarters()

    # Cross-section quarter aligned with Anthropic R6 & Google ATLAS (Q2 2026)
    q_cross = "2026-04-01"
    ctry_cross = by_q[q_cross]
    us_soc6 = dict(ctry_cross.get("US", {}))
    glob_soc6: Dict[str, float] = defaultdict(float)
    n_c = len(ctry_cross) or 1
    for cmap in ctry_cross.values():
        for s, v in cmap.items():
            glob_soc6[s] += v / n_c
    glob_soc6 = dict(glob_soc6)

    print(
        f"OpenAI IWA->SOC6 ({w_prof} weighted, {q_cross}): {len(us_soc6)} civilian detailed SOCs "
        f"(US sum={sum(us_soc6.values()):.2f}%, Global sum={sum(glob_soc6.values()):.2f}%)"
    )

    # Roll up 6-digit SOC strictly using official SOC 2018 hierarchy (29-1221..29-1229 -> 29-1210 Physicians)
    us_broad: Dict[str, float] = defaultdict(float)
    glob_broad: Dict[str, float] = defaultdict(float)
    us_major = _rollup_major(us_soc6)
    for code, v in us_soc6.items():
        us_broad[spine.soc2018_to_broad[code]] += v
    for code, v in glob_soc6.items():
        glob_broad[spine.soc2018_to_broad[code]] += v

    # 1. Update networks.json
    net_path = DASH_ADOPT / "networks.json"
    net = json.loads(net_path.read_text(encoding="utf-8"))
    for n in net["broad"]["nodes"]:
        n.pop("ms", None)
        cid = n["id"]
        if cid in glob_broad:
            n["oai"] = round(glob_broad[cid], 4)
    oai_det_added = 0
    for n in net["detailed"]["nodes"]:
        n.pop("ms", None)
        cid = n["id"]
        if cid in glob_soc6:
            n["oai"] = round(glob_soc6[cid], 4)
            oai_det_added += 1
        if cid in us_soc6:
            n["oai_us"] = round(us_soc6[cid], 4)
    net_path.write_text(json.dumps(net, separators=(",", ":")), encoding="utf-8")
    print(f"networks.json updated: rolled up broad oai; detailed oai on {oai_det_added}/{len(net['detailed']['nodes'])} nodes")

    # 2. Update adoption.json
    ad_path = DASH_ADOPT / "adoption.json"
    ad = json.loads(ad_path.read_text(encoding="utf-8"))

    # Major groups
    mgs = ad["major_groups"]
    for mg in mgs:
        mg.pop("ms", None)
        mg.pop("ms_rank", None)
        mg.pop("ms_pctile", None)
        mg["oai"] = round(us_major.get(mg["major_group"], 0.0), 3)

    oai_vals = [mg["oai"] for mg in mgs]
    oai_pcts = midrank_pctiles(oai_vals, scale=1.0)
    oai_order = sorted(range(len(mgs)), key=lambda i: -oai_vals[i])
    oai_ranks = [0] * len(mgs)
    for rk, idx in enumerate(oai_order, start=1):
        oai_ranks[idx] = rk
    for i, mg in enumerate(mgs):
        mg["oai_rank"] = oai_ranks[i]
        mg["oai_pctile"] = round(oai_pcts[i], 4)
        mg["mean_pctile"] = round((mg["anth_pctile"] + mg["oai_pctile"] + mg["atlas_pctile"]) / 3.0, 4)
    ad["meta"]["major_group_totals"]["oai"] = round(sum(mg["oai"] for mg in mgs), 2)

    # Occupations (302 broad)
    occs = ad["occupations"]
    if args.aei is not None and args.aei.exists():
        n_fix = recompute_anthropic_broad(ad, spine, args.aei)
        print(f"adoption.json: Anthropic broad shares re-aggregated with official SOC 2018 hierarchy ({n_fix} values changed)")
    for o in occs:
        o.pop("ms", None)
        b = o["broad_soc"]
        if b in us_broad:
            o["oai_us"] = round(us_broad[b], 4)
        if b in glob_broad:
            o["oai_global"] = round(glob_broad[b], 4)

    anth_p = midrank_pctiles([o["anth_us"] for o in occs], scale=100.0)
    oai_p = midrank_pctiles([o["oai_us"] for o in occs], scale=100.0)
    atlas_p = midrank_pctiles([o["atlas_us"] for o in occs], scale=100.0)
    for i, o in enumerate(occs):
        o["mean_pctile"] = round((anth_p[i] + oai_p[i] + atlas_p[i]) / 3.0, 2)

    # Recompute 3x3 cross-platform Spearman correlations
    vecs = {
        "anth": [o["anth_us"] for o in occs],
        "oai": [o["oai_us"] for o in occs],
        "atlas": [o["atlas_us"] for o in occs],
    }
    ad["correlations"] = {
        a: {b: round(1.0 if a == b else spearman(vecs[a], vecs[b]), 3) for b in ("anth", "oai", "atlas")}
        for a in ("anth", "oai", "atlas")
    }

    ad["geography"] = [g for g in ad.get("geography", []) if "Microsoft" not in g.get("source", "")]
    ad["oai_detailed"] = {
        code: {"us": round(us_soc6.get(code, 0.0), 4), "global": round(glob_soc6.get(code, 0.0), 4)}
        for code in sorted(set(us_soc6) | set(glob_soc6))
    }
    ad["meta"]["oai_detailed_soc_count"] = len(ad["oai_detailed"])
    ad["meta"]["oai_iwa_weighting"] = f"employment_weighted ({w_prof})"
    ad["meta"]["oai_global_sum"] = round(sum(glob_soc6.values()), 2)

    ad_path.write_text(json.dumps(ad, separators=(",", ":")), encoding="utf-8")
    print(f"adoption.json updated: correlations={ad['correlations']}, major_oai_sum={ad['meta']['major_group_totals']['oai']}%")

    # 3. Update trends.json (openai_occ across all quarters using the exact same employment-weighted crosswalk)
    tr_path = DASH_ADOPT / "trends.json"
    if tr_path.exists():
        tr = json.loads(tr_path.read_text(encoding="utf-8"))
        q_list = tr["openai_occ"]["quarters"]
        glob_by_q: List[Dict[str, float]] = []
        us_by_q: List[Dict[str, float]] = []
        for q in q_list:
            ctries = by_q.get(q, {})
            nc = len(ctries) or 1
            g_maj: Dict[str, float] = defaultdict(float)
            for cmap in ctries.values():
                for mg_code, v in _rollup_major(cmap).items():
                    g_maj[mg_code] += v / nc
            glob_by_q.append(dict(g_maj))
            us_by_q.append(_rollup_major(ctries.get("US", {})))

        latest_g = glob_by_q[-1] if glob_by_q else {}
        top8 = [code for code, _ in sorted(latest_g.items(), key=lambda kv: -kv[1])[:8]]
        tr["openai_occ"]["top8"] = top8
        tr["openai_occ"]["global"] = {
            code: [round(g.get(code, 0.0), 2) for g in glob_by_q] for code in top8
        }
        tr["openai_occ"]["us"] = {
            code: [round(u.get(code, 0.0), 2) for u in us_by_q] for code in top8
        }
        # Ensure major_titles has a clean title for every top8 code
        for code in top8:
            if code not in tr["major_titles"]:
                t = spine.major_soc_titles.get(code, code)
                if t.endswith(" Occupations"):
                    t = t[: -len(" Occupations")]
                tr["major_titles"][code] = t
        tr_path.write_text(json.dumps(tr, separators=(",", ":")), encoding="utf-8")
        print(f"trends.json updated: openai_occ top8={top8}")

    # 4. Update geo_analytics.json (region_profiles.*.oai_major using the same employment-weighted crosswalk)
    ga_path = DASH_ADOPT / "geo_analytics.json"
    if ga_path.exists():
        ga = json.loads(ga_path.read_text(encoding="utf-8"))
        q_geo = q_cross  # one reference window for every cross-sectional view (AGENTS.md: Q2 2026)
        ctry_geo = by_q.get(q_geo, {})
        for reg, prof in ga.get("region_profiles", {}).items():
            matched = [c for c in prof.get("codes", []) if c in ctry_geo]
            if not matched:
                continue
            reg_maj: Dict[str, float] = defaultdict(float)
            for c in matched:
                for mg_code, v in _rollup_major(ctry_geo[c]).items():
                    reg_maj[mg_code] += v / len(matched)
            top_occ = []
            for mg_code, v in sorted(reg_maj.items(), key=lambda kv: -kv[1])[:8]:
                t = spine.major_soc_titles.get(mg_code, mg_code)
                if t.endswith(" Occupations"):
                    t = t[: -len(" Occupations")]
                top_occ.append([t, round(v, 1)])
            prof["oai_major"] = {"n": len(matched), "occ": top_occ}
        ga_path.write_text(json.dumps(ga, separators=(",", ":")), encoding="utf-8")
        print(f"geo_analytics.json updated: oai_major refreshed for {len(ga.get('region_profiles', {}))} regions ({q_geo})")


if __name__ == "__main__":
    main()
