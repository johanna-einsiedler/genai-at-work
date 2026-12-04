#!/usr/bin/env python3
"""Does expertise change the AI's effect more on complex tasks? A meta-regression on the pooled rows (exploratory, the user,
3 Dec 2026).

    python3 -m scripts.analysis.moderators [--release DIR] [--rho 0.6]

The rows are those of scripts/analysis/meta.py: main full-sample contrasts, AI against no AI, on the ratio scale as a signed log
response ratio (positive = the AI arm did better), with a variance, in the two performance outcomes. Each row is joined to
  - the task's complexity position (data/<release>/complexity.json, the mean of the four dimensions, centred on the tasks' median),
  - the sample's expertise (the arm's sample_expertise: expert = 1; novice, intermediate or mixed = 0; others left out),
  - the study's research design (studies.json fields).
The model is the three-level CHE model of meta.py (REML, rho between a study's sampling errors) with CR2 standard errors on the
study and Satterthwaite df:  y = b0 + b1 expert + b2 complexity + b3 expert × complexity [+ design] [+ measure kind].
b3 is the question: a positive b3 means expert samples gain more, relative to non-expert samples, the more complex the task.
Expertise varies between studies here, not within them, so every coefficient is an association across studies.
"""
import argparse
import json
import math
from collections import Counter
from pathlib import Path

import numpy as np

from . import meta as M
from ..dashboard import estimates as E

EXPERT = {"expert": 1, "novice": 0, "intermediate": 0, "mixed": 0}
OUT_NAME = {"productivity_time": "Time saved", "productivity_quality": "Output quality"}


def code(v):
    v = v.get("value") if isinstance(v, dict) else v
    v = v[0] if isinstance(v, list) and v else v
    return str(v or "").replace("other:", "").strip()


def load(folder, rho):
    rows = M.rows_of(folder)
    main = [r for r in rows if r["role"] == "main" and r["full"] and M.group_of(r) and r["var"] and r["var"] > 0]
    # a direction against its measure kind's is a coding slip (meta.py analyse): left out
    major = {g: Counter(r["dir_code"] for r in main if M.group_of(r) == g).most_common(1)[0][0] for g in {M.group_of(r) for r in main}}
    main = [r for r in main if r["dir_code"] == major[M.group_of(r)]]
    _, results = E.table(folder, "results")
    title = {r["rec"]: str(r["get"]("_title") or "") for r in results}
    _, arms = E.table(folder, "arms")
    exp = {(a["rec"], a["get"]("arm_id")): code(a["get"]("sample_expertise")) for a in arms}
    studies = json.loads((folder / "studies.json").read_text())["studies"]
    rid_of = {s.get("title", ""): rid for rid, s in studies.items()}
    cx = json.loads((folder / "complexity.json").read_text())
    pos = {(t["rid"], t["task"]): t for t in cx["tasks"]}
    cut = float(np.median([t["mean"] for t in cx["tasks"]]))
    out, why = [], Counter()
    for r in main:
        rid = rid_of.get(title.get(r["rec"], ""))
        t = pos.get((rid, r["task"]))
        if t is None:
            why["task without a complexity position"] += 1; continue
        e = exp.get((r["rec"], r["arm"])) or exp.get((r["rec"], r["vs_arm"]))
        if e not in EXPERT:
            why[f"sample expertise not coded ({e or 'empty'})"] += 1; continue
        design = code(studies[rid]["fields"].get("research_design")) if rid else ""
        out.append({**r, "rid": rid, "cx": t["mean"] - cut, "cx_raw": t["mean"], "expert": EXPERT[e], "design": design or "not coded"})
    return out, why, cut


def design_matrix(rows, design=True, kinds=False, binary=False):
    cxv = [(1.0 if r["cx"] > 0 else 0.0) if binary else r["cx"] for r in rows]
    cols = {"intercept": [1.0] * len(rows), "expert": [float(r["expert"]) for r in rows], "complexity": cxv,
            "expert × complexity": [r["expert"] * c for r, c in zip(rows, cxv)]}
    if design:
        ref = Counter(r["design"] for r in rows).most_common(1)[0][0]
        for d in sorted({r["design"] for r in rows} - {ref}):
            cols[f"design: {d} (vs {ref})"] = [1.0 if r["design"] == d else 0.0 for r in rows]
    if kinds:
        ref = Counter(r["kind"] for r in rows).most_common(1)[0][0]
        for k in sorted({r["kind"] for r in rows} - {ref}):
            cols[f"kind: {k} (vs {ref})"] = [1.0 if r["kind"] == k else 0.0 for r in rows]
    names = list(cols)
    X = np.array([cols[n] for n in names]).T
    # drop columns that are constant zero or make X rank-deficient (a design with no rows left after the join)
    keep = []
    for j in range(X.shape[1]):
        if np.linalg.matrix_rank(X[:, keep + [j]]) == len(keep) + 1:
            keep.append(j)
    return X[:, keep], [names[j] for j in keep]


def fit(rows, rho, **kw):
    X, names = design_matrix(rows, **kw)
    res = M.summarise(rows, X, M.che_blocks(rows, rho), rho)
    return names, res


def fmt_coef(names, res, only=None):
    lines = []
    for n, c in zip(names, res["coef"]):
        if only and n not in only:
            continue
        df = c["df"]
        flag = "  (df < 4: CR2 interval unreliable)" if df and df < 4 else ""
        p = f"{c['p']:.3f}" if c["p"] is not None else "—"
        lines.append(f"    {n:<46} {c['beta']:+.3f}  [{c['ci_low']:+.3f}, {c['ci_high']:+.3f}]  p = {p}  df = {df:.1f}{flag}")
    return "\n".join(lines)


def cells(rows):
    """Studies and estimates by expertise × complexity half."""
    out = {}
    for e in (1, 0):
        for h in ("more complex", "less complex"):
            rs = [r for r in rows if r["expert"] == e and (r["cx"] > 0) == (h == "more complex")]
            out[("experts" if e else "non-experts", h)] = (len({r["study"] for r in rs}), len(rs))
    return out


def main() -> int:
    ap = argparse.ArgumentParser(description=__doc__.split("\n\n")[0])
    ap.add_argument("--release", default=None)
    ap.add_argument("--rho", type=float, default=0.6)
    a = ap.parse_args()
    cfg = json.loads((M.DATA / "config.json").read_text())
    folder = M.DATA / (a.release or cfg["release"])
    rows, why, cut = load(folder, a.rho)
    print(f"\nrelease {folder.name}; complexity cut (median of the tasks' mean position) {cut:+.3f}")
    print(f"{len(rows)} rows joined; left out: " + "; ".join(f"{v} {k}" for k, v in why.most_common()))
    key = ["expert", "complexity", "expert × complexity"]
    for outcome in M.PERFORMANCE:
        rs = [r for r in rows if r["outcome"] == outcome]
        G = len({r["study"] for r in rs})
        print(f"\n=== {OUT_NAME[outcome]}: {len(rs)} estimates from {G} studies ===")
        for (e, h), (s, n) in cells(rs).items():
            print(f"    {e:<12} {h:<13} {s:>3} studies {n:>4} estimates")
        print("    designs: " + ", ".join(f"{d} {n}" for d, n in Counter(r["design"] for r in {r['study']: r for r in rs}.values()).most_common()))
        print("    kinds:   " + ", ".join(f"{k} {n}" for k, n in Counter(r["kind"] for r in rs).most_common()))
        if G < 8:
            print("    too few studies for a meta-regression"); continue
        specs = [("main: expertise × complexity (continuous) + design", dict(design=True), a.rho),
                 ("without design", dict(design=False), a.rho),
                 ("complexity as the more complex half (0/1) + design", dict(design=True, binary=True), a.rho),
                 ("+ measure kind", dict(design=True, kinds=True), a.rho),
                 ("rho = 0.3", dict(design=True), 0.3), ("rho = 0.9", dict(design=True), 0.9)]
        for label, kw, rho in specs:
            try:
                names, res = fit(rs, rho, **kw)
            except Exception as ex:                                  # a singular fit on a thin subset
                print(f"\n  {label}: could not be fitted ({ex})"); continue
            print(f"\n  {label}  (tau² {res['tau2']:.4f}, omega² {res['omega2']:.4f}, {res['G']} studies, {res['m']} estimates{'' if res['converged'] else ', REML not converged'})")
            print(fmt_coef(names, res, None if label.startswith("main") else key))
    print("\nCoefficients are on the signed log ratio scale: +0.10 is about +10.5% in the better direction. Complexity is per unit of the"
          " mean position (one unit: judged the more complex in about three comparisons out of four).")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
