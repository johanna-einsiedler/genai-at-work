#!/usr/bin/env python3
"""Recompute the dashboard's effect ladder from the release files, in Python, and print the counts
the page should show (its console.table): a check on js/derive.js, not a second source of truth.

    python3 -m scripts.dashboard.check [--release dashboard/data/<folder>]
"""
import argparse
import json
import re
import sys
from collections import Counter
from pathlib import Path

if __package__ in (None, ""):
    sys.path.insert(0, str(Path(__file__).resolve().parents[2]))
    __package__ = "scripts.dashboard"

from ..extraction.merge import hedges_g  # noqa: E402

ROOT = Path(__file__).resolve().parents[2]
DATA = ROOT / "dashboard" / "data"
FULL = re.compile(r"^(|full sample|all|overall|pooled|whole sample|entire sample|all participants|total)$", re.I)
NOT_RATIO = re.compile(r"scale|likert|coefficient|\blog\b|\blog |standardi[sz]ed|\bsds?\b|index|z-?score|correlation|slope|grade|score|rating|points?\b", re.I)


def table(folder, unit):
    t = json.loads((folder / "tables" / f"{unit}.json").read_text(encoding="utf-8"))
    at = {c["name"]: i for i, c in enumerate(t["columns"])}
    rows = []
    for i, w in enumerate(t["rows"]):
        rec = t["records"][w["r"]]
        rows.append({"i": i, "rec": rec["id"], "status": rec.get("status"), "get": (lambda v: (lambda n: v[at[n]] if n in at else None))(w["v"])})
    return t, rows


def num(v):
    return float(v) if isinstance(v, (int, float)) and not isinstance(v, bool) else None


def code(v):
    if isinstance(v, list):
        v = v[0] if v else None
    return re.sub(r"^other:\s*", "", str(v)).strip() if v not in (None, "") else ""


def ai_alone_keys(folder):
    """{(record, arm_id)} of the release's arms in which no person did the work (participant type ai_alone, or control type ai_alone):
    every result row with such an arm on either side is left out of the analysis (the user, 20 Nov 2026; js/derive.js aiAlone)."""
    _, arms = table(folder, "arms")
    return {(a["rec"], a["get"]("arm_id")) for a in arms
            if code(a["get"]("sample_population_type")) == "ai_alone" or code(a["get"]("control_type")) == "ai_alone"}


# The analysis compares people working with the AI against people working without it (the user, 25 Nov 2026): a contrast row
# enters the effects figures and the pooled models when it is AI against no AI (contrast ai_vs_no_ai, or pre_vs_post: the same
# people before they had the AI), or an interaction whose reference arm is a no-AI arm. The others (one AI version against
# another, AI against AI, dose, users against non-users without assignment, a benchmark) go to their own figure. js/derive.js aiVsNoAi.
NO_AI = {"no_ai_concurrent", "no_ai_prior", "no_ai_after", "placebo_tool"}
AI_VS_NO_AI = {"ai_vs_no_ai", "pre_vs_post"}


def no_ai_arms(folder):
    """{(record, arm_id)} of the arms whose control type is a no-AI one."""
    _, arms = table(folder, "arms")
    return {(a["rec"], a["get"]("arm_id")) for a in arms if code(a["get"]("control_type")) in NO_AI}


def is_ai_vs_no_ai(r, no_ai):
    ct = code(r["get"]("contrast_type"))
    return ct in AI_VS_NO_AI or (ct == "interaction" and (r["rec"], r["get"]("vs_arm")) in no_ai)


def role_of(r):
    if r["get"]("vs_arm") in (None, ""):
        return "reference"
    if r["get"]("is_main") is True:
        return "main"
    m = re.match(r"^(?:\[runs:.*?\]\s*)?(main|supporting|robustness)\b", str(r["get"]("result_notes") or ""), re.I | re.S)
    return m.group(1).lower() if m else "supporting"


def main() -> int:
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--release")
    a = ap.parse_args()
    folder = Path(a.release) if a.release else DATA / json.loads((DATA / "config.json").read_text())["release"]
    meta = json.loads((folder / "release.json").read_text(encoding="utf-8"))
    print(f"{folder.name}: {meta.get('n_papers')} papers, units {[(u['id'], u.get('n_rows')) for u in meta['units']]}, {(meta.get('credibility') or {}).get('label')}")
    _, results = table(folder, "results")
    alone = ai_alone_keys(folder)
    n_all = len(results)
    results = [r for r in results if (r["rec"], r["get"]("arm")) not in alone and (r["rec"], r["get"]("vs_arm")) not in alone]
    print(f"left out, an AI-alone arm on either side: {n_all - len(results)} rows ({len(alone)} arms)")
    ev = json.loads((folder / "evidence.json").read_text(encoding="utf-8"))
    cells = ev.get("cells", {}).get("results", {})
    key = lambda r, arm: (r["rec"], r["get"]("task_id"), arm, r["get"]("outcome"), r["get"]("subgroup") or "", r["get"]("horizon") or "")
    refs = {key(r, r["get"]("arm")): r for r in results if role_of(r) == "reference"}
    heads = json.loads((folder / "headlines.json").read_text(encoding="utf-8")).get("papers", {}) if (folder / "headlines.json").exists() else {}
    studies = json.loads((folder / "studies.json").read_text(encoding="utf-8")).get("studies", {}) if (folder / "studies.json").exists() else {}
    rid_of_title = {v.get("title"): rid for rid, v in studies.items()}
    head_ids = {rid: set(h.get("headlines") or []) for rid, h in heads.items()}; ex_ids = {rid: set(h.get("excluded") or []) for rid, h in heads.items()}
    c = Counter()
    pct_by, g_by = Counter(), Counter()
    no_ev = []
    plotted = set()
    for r in results:
        role = role_of(r)
        c[role] += 1
        if role == "reference":
            continue
        ref = refs.get(key(r, r["get"]("vs_arm")))
        et, evl = code(r["get"]("effect_type")), num(r["get"]("effect_value"))
        mean, sd, n = num(r["get"]("mean")), num(r["get"]("sd")), num(r["get"]("n"))
        rm = num(ref["get"]("mean")) if ref else None
        unit, measure = str(r["get"]("measure_unit") or ""), str(r["get"]("measure") or "")
        ratio_scale = rm is not None and rm > 0 and not NOT_RATIO.search(unit) and not NOT_RATIO.search(measure)
        pct = g = None
        sign_ok = "sign unverified" not in str(r["get"]("result_notes") or "")       # as derive.js: the printed value waits for a coder
        if et == "percent_change" and evl is not None and sign_ok:
            pct = "reported as a percent change"
        elif et == "mean_difference" and evl is not None and ratio_scale and sign_ok:
            pct = "mean difference ÷ the reference arm's mean"
        elif et in ("regression_coefficient", "difference_in_differences") and evl is not None and ratio_scale and sign_ok \
                and not re.search(r"^(sds?|standard deviations?|sd units?|logs?|log points?)$", str(r["get"]("effect_units") or "").strip(), re.I):
            pct = "coefficient ÷ the reference arm's mean"                 # as derive.js since 29 Nov 2026
        elif et == "ratio" and evl is not None and sign_ok:
            pct = "ratio − 1"
        elif mean is not None and ratio_scale and et in ("", "mean_difference"):
            pct = "the two arms' means"
        if et == "standardized_difference" and evl is not None and sign_ok:
            g = "reported as a standardised difference"
        elif ref and hedges_g(mean, rm, sd, num(ref["get"]("sd")), n, num(ref["get"]("n"))):
            g = "Hedges' g from the two arms' mean, SD and n"
        rid = rid_of_title.get(r["get"]("_title"))
        if rid in head_ids:                                       # as derive.js: the sidecar's headlines where the paper has them
            est = str(r["get"]("estimate") or "")
            c["headline (sidecar)"] += est in head_ids[rid]; c["component rows excluded"] += est in ex_ids[rid]
        if pct:
            c["pct"] += 1; pct_by[pct] += 1
        if g:
            c["g"] += 1; g_by[g] += 1
        if not pct and not g:
            c["nativeOnly"] += 1
        if (pct or g) and not FULL.match(r["get"]("subgroup") or ""):
            c["subgroup"] += 1
        if pct or g:
            plotted.add(r["i"])
            cols = ["effect_value"] if evl is not None else ["mean"]
            if not any(cells.get(str(r["i"]), {}).get(col) for col in cols):
                no_ev.append((r["rec"][:8], r["i"], cols))
    # the headline rule (js/derive.js pickHeadlines): one per study × task among the main, full-sample rows on a common scale
    from collections import defaultdict
    groups = defaultdict(list)
    for r in results:
        if role_of(r) == "main" and FULL.match(r["get"]("subgroup") or "") and r["i"] in plotted:
            groups[(r["rec"], r["get"]("task_id"))].append(r)
    heads = len(groups)
    print(f"rows {len(results)}: reference {c['reference']}, main {c['main']}, supporting {c['supporting']}, robustness {c['robustness']}; headline (one per study × task) {heads}")
    if c["headline (sidecar)"]:
        print(f"headlines from headlines.json (one per outcome kind × task × arm pair): {c['headline (sidecar)']} rows; component rows of a composite left out of the pooled models: {c['component rows excluded']}")
    print(f"percent panel {c['pct']}: " + ", ".join(f"{v} {k}" for k, v in pct_by.items()))
    print(f"standardised panel {c['g']}: " + ", ".join(f"{v} {k}" for k, v in g_by.items()))
    print(f"native only {c['nativeOnly']}; plotted subgroup estimates {c['subgroup']}")
    print(f"plotted rows whose value cell has no evidence: {len(no_ev)}" + (f" e.g. {no_ev[:3]}" if no_ev else ""))
    return 0


if __name__ == "__main__":
    sys.exit(main())
