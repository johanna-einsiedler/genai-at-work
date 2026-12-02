#!/usr/bin/env python3
"""Corrections to the Adoption tab's data files (dashboard/data/adoption/), applied in place.

    python3 -m scripts.dashboard.adoption_fixes --aei PATH/aei_claude_ai_2026-06-26.csv

1. The occupation network's Anthropic values (networks.json) are recomputed from Anthropic's published occupation
   table (release_2026_06_26, Claude.ai, global, May 2026, the month the network already shows). A 6-digit occupation
   takes all its O*NET-SOC sub-occupations (11-3051.00, .01, .03, ...), not one of them; a broad occupation's share
   is the sum over all the sub-occupations in its group, not only those drawn in the network. For the 6-digit
   occupations with several sub-occupations, automation, augmentation and autonomy become means weighted by each
   sub-occupation's share (unweighted where every share rounds to 0.00). Other values are left as they were.
2. (Retired Dec 2026.) This step used to delete the OpenAI values of the 6-digit network nodes, because they
   repeated their broad occupation's value and summed to 142%. update_adoption_data.py now crosswalks OpenAI's
   work activities to each 6-digit occupation (employment-weighted, summing to 98%), so the values are valid and
   are no longer removed. This keeps the script safe to run in any order.
3. Google ATLAS values that are only quintile 1 with a work share of 0.0 (37 countries) are removed from
   adoption.json and country_profiles.json: ATLAS does not report these places (privacy thresholds), so they are
   missing, not zero. A country left with nothing else is dropped.

The Anthropic file: https://huggingface.co/datasets/Anthropic/EconomicIndex/resolve/main/release_2026_06_26/data/aei_claude_ai_2026-06-26.csv
"""
import argparse
import csv
import json
import sys
from collections import defaultdict
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
DATA = ROOT / "dashboard" / "data" / "adoption"
sys.path.insert(0, str(ROOT))
from scripts.dashboard.align_window import WINDOW_Q2_2026  # noqa: E402  one shared reference window
MONTHS = WINDOW_Q2_2026["anth_months"]
FIELDS = {"pct": ("anth", 2), "collaboration_bucket_automation_pct": ("anth_auto", 1),
          "collaboration_bucket_augmentation_pct": ("anth_aug", 1), "ai_autonomy_mean": ("anth_auton", 2)}


def occupation_table(aei):
    """{O*NET-SOC code: {metric: value}} for the global detailed occupations, averaged over the reference-window months."""
    acc = defaultdict(lambda: defaultdict(list))
    with open(aei, newline="", encoding="utf-8") as fh:
        for r in csv.DictReader(fh):
            if (r["category_name"] == "soc_occupation" and r["hierarchy_level"] == "0" and r["geo_id"] == "GLOBAL"
                    and r["date_start"] in MONTHS and r["metric_id"] in FIELDS):
                acc[r["node_external_id"]][r["metric_id"]].append(float(r["value"]))
    return {code: {m: sum(v) / len(v) for m, v in d.items()} for code, d in acc.items()}


def pooled(subs):
    """The share summed over the sub-occupations; the other metrics as share-weighted means over those that carry them
    (unweighted when every share rounds to 0.00)."""
    out = {}
    if any("pct" in x for x in subs):
        out["anth"] = round(sum(x.get("pct", 0.0) for x in subs), 2)
    for m, (key, nd) in FIELDS.items():
        if m == "pct":
            continue
        w = [(x.get("pct", 0.0), x[m]) for x in subs if m in x]
        if w:
            tot = sum(a for a, _ in w)
            out[key] = round(sum(a * b for a, b in w) / tot if tot > 0 else sum(b for _, b in w) / len(w), nd)
    return out


def fix_network(aei):
    f = DATA / "networks.json"
    net = json.loads(f.read_text(encoding="utf-8"))
    occ = occupation_table(aei)
    by6, byb = defaultdict(list), defaultdict(list)
    for code, m in occ.items():
        by6[code[:7]].append(m)
        # Official SOC 2018 hierarchy: Physicians 29-1221..29-1229 belong to broad group 29-1210 (no 29-1220 exists)
        byb["29-1210" if code.startswith("29-122") else code[:6] + "0"].append(m)
    changed = defaultdict(int)
    for n in net["detailed"]["nodes"]:                     # only the 6-digit occupations made of several sub-occupations
        if len(by6.get(n["id"], [])) > 1:
            for key, v in pooled(by6[n["id"]]).items():
                if n.get(key) is None or abs(n[key] - v) > 1e-9:
                    n[key] = v; changed[f"6-digit {key}"] += 1
    for n in net["broad"]["nodes"]:                        # broad shares over every sub-occupation in the group
        v = pooled(byb.get(n["id"], [])).get("anth")
        if v is not None and (n.get("anth") is None or abs(n["anth"] - v) > 1e-9):
            changed["broad anth (new)" if n.get("anth") is None else "broad anth"] += 1
            n["anth"] = v
    f.write_text(json.dumps(net, separators=(",", ":")), encoding="utf-8")
    print(f"networks.json: values changed {dict(changed)}")


def fix_atlas_zeros():
    a, p = DATA / "adoption.json", DATA / "country_profiles.json"
    ad, pr = json.loads(a.read_text(encoding="utf-8")), json.loads(p.read_text(encoding="utf-8"))
    zero = [k for k, v in ad["countries"].items() if v.get("atlas_work") == 0]
    dropped = 0
    for k in zero:
        c = ad["countries"][k]
        c.pop("atlas_q", None); c.pop("atlas_work", None)
        if set(c) <= {"name"}:
            ad["countries"].pop(k); dropped += 1
        g = (pr.get(k) or {}).get("atlas")
        if g is not None and g.get("work") == 0 and not g.get("langs") and not g.get("occs"):
            pr[k].pop("atlas")
            if set(pr[k]) <= {"name"}:
                pr.pop(k)
    a.write_text(json.dumps(ad, separators=(",", ":")), encoding="utf-8")
    p.write_text(json.dumps(pr, separators=(",", ":")), encoding="utf-8")
    print(f"adoption.json, country_profiles.json: ATLAS quintile and 0.0 work share removed for {len(zero)} countries; "
          f"{dropped} of them had no other data and were dropped")


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--aei", required=True, help="Anthropic's aei_claude_ai_2026-06-26.csv")
    a = ap.parse_args()
    fix_network(a.aei)
    fix_atlas_zeros()
    return 0


if __name__ == "__main__":
    sys.exit(main())
