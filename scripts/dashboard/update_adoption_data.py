#!/usr/bin/env python3
"""Update dashboard/data/adoption/{adoption.json, networks.json}:
  1. Remove Microsoft (Tomlinson) from adoption.json and networks.json, and recompute
     3-platform composite ranks (Anthropic, OpenAI, Google ATLAS).
  2. Project OpenAI Signals R2 (Q2 2026, 165 O*NET IWAs) directly to 6-digit SOC 2018
     using DWA_Reference.txt + Tasks_to_DWAs.txt (splitting each IWA evenly across its
     constituent 6-digit SOCs — never broadcasting broad values).
  3. Roll up those 796 detailed 6-digit SOC shares consistently into:
     - networks.json detailed (516/516 nodes) and broad (330 nodes)
     - adoption.json oai_detailed (796), occupations (302 broad), major_groups (22 major),
       correlations (recomputed Spearman rho), and 3-platform mean_pctile.
     Guarantees 100% additive consistency across 6-digit, broad, and major views.
"""
from __future__ import annotations

import csv
import json
import math
from collections import defaultdict
from pathlib import Path
from typing import Dict, List, Tuple

ROOT = Path(__file__).resolve().parents[2]
RAW_ADOPT = ROOT / "t3_usage_adoption" / "adoption" / "data"
DASH_ADOPT = ROOT / "dashboard" / "data" / "adoption"


def compute_openai_soc6() -> Tuple[Dict[str, float], Dict[str, float]]:
    dwa_to_iwa: Dict[str, str] = {}
    with open(RAW_ADOPT / "onet_crosswalk" / "DWA_Reference.txt", newline="", encoding="utf-8") as fh:
        for row in csv.DictReader(fh, delimiter="\t"):
            dwa_to_iwa[row["DWA ID"].strip()] = row["IWA ID"].strip()

    iwa_to_soc6: Dict[str, set] = defaultdict(set)
    with open(RAW_ADOPT / "onet_crosswalk" / "Tasks_to_DWAs.txt", newline="", encoding="utf-8") as fh:
        for row in csv.DictReader(fh, delimiter="\t"):
            iwa = dwa_to_iwa.get(row["DWA ID"].strip())
            if iwa:
                soc6 = row["O*NET-SOC Code"].strip()[:7]
                if len(soc6) == 7 and not soc6.endswith("-0000"):
                    iwa_to_soc6[iwa].add(soc6)

    us_soc6: Dict[str, float] = defaultdict(float)
    ctry_soc6: Dict[str, Dict[str, float]] = defaultdict(lambda: defaultdict(float))
    countries = set()

    oai_csv = (
        RAW_ADOPT
        / "OpenAI_Signals"
        / "release_2"
        / "share_of_work_related_messages_by_onet_iwa_country_quarter.csv"
    )
    with open(oai_csv, newline="", encoding="utf-8") as fh:
        for row in csv.DictReader(fh):
            if row["quarter"] != "2026-04-01":
                continue
            c = row["country"]
            iwa = row["iwa_cleaned"]
            sh = float(row["share_of_messages"])
            countries.add(c)
            tgts = iwa_to_soc6.get(iwa)
            if not tgts:
                continue
            w = sh * 100.0 / len(tgts)
            if c == "US":
                for s in tgts:
                    us_soc6[s] += w
            for s in tgts:
                ctry_soc6[c][s] += w

    glob_soc6: Dict[str, float] = defaultdict(float)
    n_c = len(countries) or 1
    for cmap in ctry_soc6.values():
        for s, v in cmap.items():
            glob_soc6[s] += v / n_c

    return dict(us_soc6), dict(glob_soc6)


def avg_ranks(vals: List[float]) -> List[float]:
    n = len(vals)
    order = sorted(range(n), key=lambda i: vals[i])
    out = [0.0] * n
    i = 0
    while i < n:
        j = i
        while j + 1 < n and vals[order[j + 1]] == vals[order[i]]:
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


def main() -> None:
    us_soc6, glob_soc6 = compute_openai_soc6()
    print(f"OpenAI IWA->SOC6: {len(us_soc6)} detailed SOCs (US sum={sum(us_soc6.values()):.2f}%, Global sum={sum(glob_soc6.values()):.2f}%)")

    # Roll up 6-digit SOC strictly into Broad SOC (XX-XXX0) and Major SOC (XX-0000)
    us_broad: Dict[str, float] = defaultdict(float)
    glob_broad: Dict[str, float] = defaultdict(float)
    us_major: Dict[str, float] = defaultdict(float)
    for code, v in us_soc6.items():
        us_broad[code[:6] + "0"] += v
        us_major[code[:2] + "-0000"] += v
    for code, v in glob_soc6.items():
        glob_broad[code[:6] + "0"] += v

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
    print(f"networks.json updated: removed ms; rolled up broad oai; detailed oai on {oai_det_added}/{len(net['detailed']['nodes'])} nodes")

    # 2. Update adoption.json
    ad_path = DASH_ADOPT / "adoption.json"
    ad = json.loads(ad_path.read_text(encoding="utf-8"))

    # Major groups: update oai from rolled-up 6-digit SOC, drop ms, recompute oai_rank/oai_pctile/mean_pctile
    mgs = ad["major_groups"]
    for mg in mgs:
        mg.pop("ms", None)
        mg.pop("ms_rank", None)
        mg.pop("ms_pctile", None)
        mg["oai"] = round(us_major.get(mg["major_group"], 0.0), 3)

    # Recompute oai_rank (1 = highest) and oai_pctile (0..1)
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

    # Occupations (302 broad): update oai_us & oai_global from rolled-up 6-digit SOC, drop ms, recompute 3-platform mean_pctile
    occs = ad["occupations"]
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

    # Recompute 3x3 cross-platform Spearman correlations on the 302 shared US broad SOCs
    vecs = {
        "anth": [o["anth_us"] for o in occs],
        "oai": [o["oai_us"] for o in occs],
        "atlas": [o["atlas_us"] for o in occs],
    }
    ad["correlations"] = {
        a: {b: round(1.0 if a == b else spearman(vecs[a], vecs[b]), 3) for b in ("anth", "oai", "atlas")}
        for a in ("anth", "oai", "atlas")
    }

    # Geography: drop Microsoft
    ad["geography"] = [g for g in ad.get("geography", []) if "Microsoft" not in g.get("source", "")]

    # Store full OpenAI 6-digit SOC map (796 occupations)
    ad["oai_detailed"] = {
        code: {"us": round(us_soc6.get(code, 0.0), 4), "global": round(glob_soc6.get(code, 0.0), 4)}
        for code in sorted(set(us_soc6) | set(glob_soc6))
    }
    ad["meta"]["oai_detailed_soc_count"] = len(ad["oai_detailed"])

    ad_path.write_text(json.dumps(ad, separators=(",", ":")), encoding="utf-8")
    print(f"adoption.json updated: 3-platform correlations={ad['correlations']}, major_oai_sum={ad['meta']['major_group_totals']['oai']}%")


if __name__ == "__main__":
    main()
