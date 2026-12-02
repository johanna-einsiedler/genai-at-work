#!/usr/bin/env python3
"""Rebuild every cross-sectional, window-dependent adoption field from raw provider files for ONE
reference window, so countries, maps, regions, networks and occupation views all describe the same period.

Reference window (AGENTS.md "Reference Time Window"): Q2 2026 = Apr-Jun 2026, the only period covered by
all three providers (Anthropic AEI R6 = Apr-May 2026, Google ATLAS v1 = Apr 2026, OpenAI Signals R2 = Q2 2026).
Multi-month sources are averaged over the months that fall inside the window.

    # 1) prove the reconstruction: rebuild with the windows the files were originally built with, compare, no write
    python3 -m scripts.dashboard.align_window --validate
    # 2) write the Q2 2026 window
    python3 -m scripts.dashboard.align_window

Fields rebuilt
  country_profiles.json  anth.{aui,pct,work,pers,course,auto,aug,auton,occ}, oai.{rank,work,gender,age,ade,iwas}
  adoption.json          countries.*.{anth_aui,anth_pct,oai_rank,oai_work}
  geo_analytics.json     gdp_points.*.{anth_aui,anth_p,oai_rank,oai_p}; region_profiles.*.{anth,oai,anth_det6}
  networks.json          detailed/broad Anthropic values (anth, anth_auto, anth_aug, anth_auton)
ATLAS fields are untouched (single Apr 2026 snapshot, already inside the window). OpenAI occupation shares
(adoption/networks/trends/geo oai_major) are handled by update_adoption_data.py with the same quarter.
"""
from __future__ import annotations

import argparse
import csv
import json
import statistics
from collections import defaultdict
from pathlib import Path
from typing import Dict, List, Optional, Tuple

ROOT = Path(__file__).resolve().parents[2]
DATA = ROOT / "dashboard" / "data" / "adoption"
RAW = ROOT / "t3_usage_adoption" / "adoption" / "data"
AEI = RAW / "Anthropic" / "release_6" / "aei_claude_ai_2026-06-26.csv"
R2 = RAW / "OpenAI_Signals" / "release_2"
ISO = RAW / "Anthropic" / "release_3" / "intermediate" / "iso_country_codes.csv"
IWA_REF = ROOT / "t2_adoption_exposure" / "crosswalks" / "IWA_Reference.txt"

WINDOW_Q2_2026 = {
    "label": "Q2 2026 (Apr-Jun 2026)",
    "anth_months": ["2026-04-01", "2026-05-01"],
    "oai_quarter": "2026-04-01",
    "oai_months": ["2026-04-01", "2026-05-01", "2026-06-01"],
}
# The windows the published files were originally built with (used only by --validate)
WINDOW_ORIGINAL = {
    "label": "original (Anthropic May 2026; OpenAI Q3 2026 / Sep 2026)",
    "anth_months": ["2026-05-01"],
    "oai_quarter": "2026-07-01",
    "oai_months": ["2026-09-01"],
}

ANTH_OVERALL = {
    "usage_per_capita_index": "aui", "usage_pct": "pct",
    "use_case_work_pct": "work", "use_case_personal_pct": "pers", "use_case_coursework_pct": "course",
    "collaboration_bucket_automation_pct": "auto", "collaboration_bucket_augmentation_pct": "aug",
    "ai_autonomy_mean": "auton",
}
NET_FIELDS = {"pct": "anth", "collaboration_bucket_automation_pct": "anth_auto",
              "collaboration_bucket_augmentation_pct": "anth_aug", "ai_autonomy_mean": "anth_auton"}


def mean(xs):
    xs = [x for x in xs if x is not None]
    return sum(xs) / len(xs) if xs else None


def rd(x, nd):
    return None if x is None else round(x + 0.0, nd)


def read(path: Path, delimiter: str = ","):
    with open(path, newline="", encoding="utf-8-sig") as fh:
        yield from csv.DictReader(fh, delimiter=delimiter)


# ── Raw loaders ─────────────────────────────────────────────────────────────

def load_anthropic(months: List[str]):
    """Return per-geo Anthropic data averaged over `months`:
    overall[geo][field], major[geo][title], det6[geo][soc6], onet[geo][onet8][metric] (GLOBAL only)."""
    acc_over = defaultdict(lambda: defaultdict(list))
    acc_major = defaultdict(lambda: defaultdict(lambda: defaultdict(float)))
    acc_det6 = defaultdict(lambda: defaultdict(lambda: defaultdict(float)))
    acc_onet = defaultdict(lambda: defaultdict(lambda: defaultdict(list)))
    mset = set(months)
    for r in read(AEI):
        if r["date_start"] not in mset:
            continue
        g, cat, met = r["geo_id"], r["category_name"], r["metric_id"]
        if r["geo_level"] not in ("country", "global"):
            continue
        v = float(r["value"])
        if cat == "overall" and met in ANTH_OVERALL:
            acc_over[g][ANTH_OVERALL[met]].append(v)
        elif cat == "soc_occupation" and met == "pct" and r["hierarchy_level"] == "1":
            acc_major[g][r["node_name"]][r["date_start"]] += v
        elif cat == "soc_occupation" and met == "pct" and r["hierarchy_level"] == "0":
            acc_det6[g][r["node_external_id"][:7]][r["date_start"]] += v
        if cat == "soc_occupation" and r["hierarchy_level"] == "0" and g == "GLOBAL" and met in NET_FIELDS:
            acc_onet[r["node_external_id"]][met][r["date_start"]] = v  # type: ignore[index]
    n = len(months)
    overall = {g: {k: mean(v) for k, v in d.items()} for g, d in acc_over.items()}
    major = {g: {t: sum(md.values()) / n for t, md in d.items()} for g, d in acc_major.items()}
    det6 = {g: {s: sum(md.values()) / n for s, md in d.items()} for g, d in acc_det6.items()}
    onet = {o: {m: mean(list(md.values())) for m, md in d.items()} for o, d in acc_onet.items()}
    return overall, major, det6, onet


def load_openai(quarter: str, months: List[str]):
    mset = set(months)
    rank = {r["country"]: int(r["rank"]) for r in read(R2 / "share_of_messages_by_country_quarter_rank.csv") if r["quarter"] == quarter}

    def monthly(fname, keyf, valf=lambda r: float(r["share_of_messages"])):
        acc = defaultdict(lambda: defaultdict(list))
        for r in read(R2 / fname):
            if r["month"] in mset:
                k = keyf(r)
                if k is not None:
                    acc[r["country"]][k].append(valf(r))
        return {c: {k: mean(v) for k, v in d.items()} for c, d in acc.items()}

    work = monthly("share_of_messages_by_work_related_country_month.csv", lambda r: "w" if r["work_related"] == "1" else None)
    gender = monthly("share_of_messages_by_gender_country_month.csv", lambda r: r["typical_name_gender"])
    age = monthly("share_of_messages_by_age_group_country_month.csv", lambda r: r["age_group"])
    ade = monthly("share_of_messages_by_work_related_ask_do_express_country_month.csv",
                  lambda r: r["ask_do_express"] if r["work_related"] == "1" else None)
    iwa = defaultdict(dict)
    for r in read(R2 / "share_of_work_related_messages_by_onet_iwa_country_quarter.csv"):
        if r["quarter"] == quarter and r["iwa_cleaned"].startswith("4.A."):  # drop OpenAI's catch-all "Other IWA"
            iwa[r["country"]][r["iwa_cleaned"]] = float(r["share_of_messages"]) * 100.0
    return rank, work, gender, age, ade, dict(iwa)


# ── Builders ────────────────────────────────────────────────────────────────

def below_pct(vals: Dict[str, float], nd: int = 1) -> Dict[str, float]:
    """Percentile rank (rank - 1) / (n - 1) across all countries with the metric, as in the original build."""
    s = sorted(vals.values())
    n = len(s)
    import bisect
    # Tied values share the midrank (the original build broke ties by row order, so tied countries differed).
    return {k: round(100.0 * (bisect.bisect_left(s, v) + 0.5 * (bisect.bisect_right(s, v) - bisect.bisect_left(s, v) - 1)) / (n - 1), nd)
            if n > 1 else 50.0 for k, v in vals.items()}


def build(window: dict, cur: dict) -> dict:
    """Return new (country_profiles, adoption.countries, geo_analytics, networks) dicts for `window`."""
    iso3to2 = {r["iso_alpha_3"]: r["iso_alpha_2"] for r in read(ISO)}
    iwa_title = {r["IWA ID"]: r["IWA Title"].strip().rstrip(".") for r in read(IWA_REF, "\t")}
    a_over, a_major, a_det6, a_onet = load_anthropic(window["anth_months"])
    o_rank, o_work, o_gender, o_age, o_ade, o_iwa = load_openai(window["oai_quarter"], window["oai_months"])

    cp = json.loads(json.dumps(cur["cp"]))
    adc = json.loads(json.dumps(cur["ad"]["countries"]))
    ga = json.loads(json.dumps(cur["ga"]))
    net = json.loads(json.dumps(cur["net"]))
    det6_titles = {}
    for r in read(AEI):
        if r["geo_id"] == "GLOBAL" and r["category_name"] == "soc_occupation" and r["hierarchy_level"] == "0" and r["metric_id"] == "pct":
            det6_titles.setdefault(r["node_external_id"][:7], r["node_name"])
    ep = json.loads((DATA / "exposure_panel.json").read_text())
    det6_titles.update({r["soc2018"]: r["title"] for r in ep["detailed_soc"]})

    # Countries: Anthropic
    anth_c: Dict[str, dict] = {}
    for g3, d in a_over.items():
        g2 = iso3to2.get(g3)
        if not g2 or d.get("aui") is None:
            continue
        occ = sorted(((t.replace(" Occupations", ""), v) for t, v in a_major.get(g3, {}).items()), key=lambda kv: -kv[1])
        anth_c[g2] = {
            "aui": rd(d.get("aui"), 2), "pct": rd(d.get("pct"), 2),
            "work": rd(d.get("work"), 2), "pers": rd(d.get("pers"), 2), "course": rd(d.get("course"), 2),
            "auto": rd(d.get("auto"), 2), "aug": rd(d.get("aug"), 2), "auton": rd(d.get("auton"), 2),
            "occ": [[t, round(v, 2)] for t, v in occ[:10]],
        }
    # Countries: OpenAI
    oai_c: Dict[str, dict] = {}
    for c in set(o_rank) | set(o_work):
        rec = {}
        if c in o_rank:
            rec["rank"] = o_rank[c]
        if c in o_work:
            rec["work"] = rd(o_work[c]["w"] * 100, 1)
        if c in o_gender:
            rec["gender"] = [rd(o_gender[c].get("feminine", 0) * 100, 1), rd(o_gender[c].get("masculine", 0) * 100, 1)]
        if c in o_age:
            rec["age"] = [[k, rd(v * 100, 1)] for k, v in sorted(o_age[c].items())]
        if c in o_ade:
            rec["ade"] = [rd(o_ade[c].get(k, 0) * 100, 1) for k in ("asking", "doing", "expressing")]
        if c in o_iwa:
            top = sorted(o_iwa[c].items(), key=lambda kv: -kv[1])[:6]
            rec["iwas"] = [[iwa_title.get(k, k), round(v, 2)] for k, v in top]
        oai_c[c] = rec

    for iso, prof in cp.items():
        if "anth" in prof or iso in anth_c:
            if iso in anth_c:
                prof["anth"] = anth_c[iso]
            else:
                prof.pop("anth", None)
        if "oai" in prof or iso in oai_c:
            if iso in oai_c:
                prof["oai"] = oai_c[iso]
            else:
                prof.pop("oai", None)
    for iso, c in adc.items():
        for k_new, src, f in (("anth_aui", anth_c, "aui"), ("anth_pct", anth_c, "pct"), ("oai_rank", oai_c, "rank"), ("oai_work", oai_c, "work")):
            v = src.get(iso, {}).get(f)
            if v is None:
                c.pop(k_new, None)
            else:
                c[k_new] = v

    # GDP scatter points (percentiles across countries that have both GDP and the metric)
    pts = ga["gdp_points"]
    aui = {p["id"]: anth_c[p["id"]]["aui"] for p in pts if p["id"] in anth_c}
    orank = {p["id"]: -oai_c[p["id"]]["rank"] for p in pts if oai_c.get(p["id"], {}).get("rank") is not None}
    ap = below_pct({k: v["aui"] for k, v in anth_c.items() if v.get("aui") is not None})
    op = below_pct({k: -v["rank"] for k, v in oai_c.items() if v.get("rank") is not None})
    for p in pts:
        for k, src, pk, pm in (("anth_aui", aui, "anth_p", ap), ("oai_rank", orank, "oai_p", op)):
            if p["id"] in src:
                p[k] = src[p["id"]] if k == "anth_aui" else -src[p["id"]]
                p[pk] = pm[p["id"]]
            else:
                p[k] = None
                p[pk] = None

    # Regions
    for reg, prof in ga["region_profiles"].items():
        codes = prof["codes"]
        A = [anth_c[c] for c in codes if c in anth_c]
        if A:
            occ_acc = defaultdict(list)
            for a in A:
                for t, v in a["occ"]:
                    occ_acc[t].append(v)
            g3s = [k for k, v in iso3to2.items() if v in codes and v in anth_c]
            occ_full = defaultdict(float)
            for g3 in g3s:
                for t, v in a_major.get(g3, {}).items():
                    occ_full[t.replace(" Occupations", "")] += v / len(g3s)
            prof["anth"] = {
                "n": len(A), "aui": rd(mean([a["aui"] for a in A]), 2),
                **{k: rd(mean([a[k] for a in A]), 2) for k in ("work", "pers", "course", "auto", "aug", "auton")},
                "occ": [[t, round(v, 1)] for t, v in sorted(occ_full.items(), key=lambda kv: -kv[1])[:8]],
            }
            d6 = defaultdict(float)
            for g3 in g3s:
                for s, v in a_det6.get(g3, {}).items():
                    d6[s] += v / len(g3s)
            prof["anth_det6"] = {"n": len(g3s), "occ": [[det6_titles.get(s, s), round(v, 1)] for s, v in sorted(d6.items(), key=lambda kv: -kv[1])[:6]]}
        O = [oai_c[c] for c in codes if c in oai_c]
        if O:
            I = [c for c in codes if c in o_iwa]
            iw = defaultdict(float)
            for c in I:
                for k, v in o_iwa[c].items():
                    iw[k] += v / len(I)
            ranks = [o["rank"] for o in O if "rank" in o]
            prof["oai"] = {
                "n": len(O),
                "rank_med": int(statistics.median(ranks) + 0.5) if ranks else None,
                "work": rd(mean([o.get("work") for o in O]), 1),
                "gender": [rd(mean([o["gender"][i] for o in O if "gender" in o]), 1) for i in (0, 1)],
                "ade": [rd(mean([o["ade"][i] for o in O if "ade" in o]), 1) for i in (0, 1, 2)],
                "iwas": [[iwa_title.get(k, k), round(v, 2)] for k, v in sorted(iw.items(), key=lambda kv: -kv[1])[:5]],
                "iwa_n": len(I),
            }

    # Networks: Anthropic GLOBAL detailed (pooled sub-occupations) and broad (official hierarchy)
    from scripts.exposure.crosswalks import TaxonomySpine
    spine = TaxonomySpine(ROOT / "t2_adoption_exposure")
    by6, byb = defaultdict(list), defaultdict(list)
    for o8, m in a_onet.items():
        by6[o8[:7]].append(m)
        byb[spine.soc2018_to_broad.get(o8[:7], o8[:6] + "0")].append(m)

    def pooled(subs):
        out = {}
        if any("pct" in x for x in subs):
            out["anth"] = round(sum(x.get("pct") or 0.0 for x in subs), 2)
        for met, key in NET_FIELDS.items():
            if met == "pct":
                continue
            w = [(x.get("pct") or 0.0, x[met]) for x in subs if x.get(met) is not None]
            if w:
                tot = sum(a for a, _ in w)
                out[key] = round(sum(a * b for a, b in w) / tot if tot > 0 else sum(b for _, b in w) / len(w), 2 if key == "anth_auton" else 1)
        return out

    for n in net["detailed"]["nodes"]:
        if n["id"] in by6:
            n.update(pooled(by6[n["id"]]))
    for n in net["broad"]["nodes"]:
        v = pooled(byb.get(n["id"], [])).get("anth")
        if v is not None:
            n["anth"] = v
    return {"cp": cp, "adc": adc, "ga": ga, "net": net}


# ── Validation ──────────────────────────────────────────────────────────────

def compare(name, old, new, tol, out):
    if isinstance(old, (int, float)) and isinstance(new, (int, float)) and not isinstance(old, bool):
        ok = abs(old - new) <= tol
    elif isinstance(old, list) and isinstance(new, list):
        if old and isinstance(old[0], list):  # ranked [label, value] lists: compare labels in order + values
            ok = [x[0] for x in old] == [x[0] for x in new[:len(old)]] and all(abs(a[1] - b[1]) <= tol for a, b in zip(old, new))
        else:
            ok = len(old) == len(new) and all(abs((a or 0) - (b or 0)) <= tol for a, b in zip(old, new))
    else:
        ok = old == new
    out[name][0 if ok else 1] += 1
    if not ok and len(out[name][2]) < 3:
        out[name][2].append((old, new))


def validate(cur, rebuilt):
    res = defaultdict(lambda: [0, 0, []])
    for iso, prof in cur["cp"].items():
        new = rebuilt["cp"].get(iso, {})
        for blk in ("anth", "oai"):
            for k, v in (prof.get(blk) or {}).items():
                compare(f"country.{blk}.{k}", v, (new.get(blk) or {}).get(k), 0.011, res)
    for p_old, p_new in zip(cur["ga"]["gdp_points"], rebuilt["ga"]["gdp_points"]):
        for k in ("anth_aui", "anth_p", "oai_rank", "oai_p"):
            if p_old.get(k) is not None:
                compare(f"gdp.{k}", p_old[k], p_new.get(k), 0.11, res)
    for reg, prof in cur["ga"]["region_profiles"].items():
        new = rebuilt["ga"]["region_profiles"][reg]
        for blk in ("anth", "oai", "anth_det6"):
            for k, v in (prof.get(blk) or {}).items():
                compare(f"region.{blk}.{k}", v, (new.get(blk) or {}).get(k), 0.06, res)
    nn = {n["id"]: n for n in rebuilt["net"]["detailed"]["nodes"]}
    for n in cur["net"]["detailed"]["nodes"]:
        for k in NET_FIELDS.values():
            if n.get(k) is not None:
                compare(f"network.detailed.{k}", n[k], nn[n["id"]].get(k), 0.011, res)
    nb = {n["id"]: n for n in rebuilt["net"]["broad"]["nodes"]}
    for n in cur["net"]["broad"]["nodes"]:
        if n.get("anth") is not None:
            compare("network.broad.anth", n["anth"], nb[n["id"]].get("anth"), 0.011, res)
    tot_ok = tot_bad = 0
    for k in sorted(res):
        ok, bad, ex = res[k]
        tot_ok += ok
        tot_bad += bad
        print(f"  {'PASS' if not bad else 'DIFF'} {k:<28} {ok:>4} match, {bad:>3} differ  {ex[:2] if bad else ''}")
    print(f"\n  TOTAL: {tot_ok} values reproduced, {tot_bad} differ")
    return tot_bad


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--validate", action="store_true", help="Rebuild with the original windows and compare; write nothing.")
    args = ap.parse_args()
    cur = {
        "cp": json.loads((DATA / "country_profiles.json").read_text()),
        "ad": json.loads((DATA / "adoption.json").read_text()),
        "ga": json.loads((DATA / "geo_analytics.json").read_text()),
        "net": json.loads((DATA / "networks.json").read_text()),
    }
    if args.validate:
        print(f"Validating reconstruction against published files using window: {WINDOW_ORIGINAL['label']}")
        validate(cur, build(WINDOW_ORIGINAL, cur))
        return
    w = WINDOW_Q2_2026
    new = build(w, cur)
    cur["ad"]["countries"] = new["adc"]
    cur["ad"]["meta"]["reference_window"] = w["label"]
    new["ga"]["reference_window"] = w["label"]
    (DATA / "country_profiles.json").write_text(json.dumps(new["cp"], separators=(",", ":")), encoding="utf-8")
    (DATA / "adoption.json").write_text(json.dumps(cur["ad"], separators=(",", ":")), encoding="utf-8")
    (DATA / "geo_analytics.json").write_text(json.dumps(new["ga"], separators=(",", ":")), encoding="utf-8")
    (DATA / "networks.json").write_text(json.dumps(new["net"], separators=(",", ":")), encoding="utf-8")
    print(f"Wrote country_profiles, adoption.countries, geo_analytics, networks for {w['label']}")


if __name__ == "__main__":
    main()
