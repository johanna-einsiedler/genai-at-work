#!/usr/bin/env python3
"""Prediction-powered inference for the dashboard: estimates over all extracted papers that
use the model's values everywhere and the coders' values on a random subset to correct them,
with valid intervals.

    python3 -m scripts.extraction.ppi --selftest
    python3 -m scripts.extraction.ppi [--out labeling/ppi_estimates.json]

The paper is the unit. For a statistic, paper i has the model's value f_i (every paper) and,
on the n labelled papers of the random validation stratum U, the coder's value y_i.

    PPI:    theta = mean_N(f) + [ mean_n(y) - mean_n(f) ]           var = s2(f)/N + s2(y - f)/n
    PPI++:  theta_l = mean_n(y) + l [ mean_N(f) - mean_n(f) ],  l* = cov_n(y, f) / ( s2(f) (1 + n/N) ) in [0, 1]
            var_l = l^2 s2(f)/N + s2(y - l f)/n

l = 0 is the classical labelled-only estimate, l = 1 plain PPI. A mean over result rows (mean
g, g by category) is the ratio of two PPI means with a linearised variance; strata labelled in
full (the test set T, the routed papers R) enter with their human values and no sampling
variance, the rectifier is computed on U alone. Shares near 0 or 1, and every ratio, get a
paper-level bootstrap interval as well. Cells with fewer than MIN_LABELLED labelled papers show
the model value with the `ai_only` badge and no interval.

Angelopoulos, Bates, Fannjiang, Jordan and Zrnic (2023), Science; Angelopoulos, Duchi and
Zrnic (2023), PPI++. The selftest checks coverage on synthetic data, the behaviour of l*,
delta-method against bootstrap, and what anchored or routed-only labels do to coverage.
"""

import argparse
import csv
import json
import math
import sys
from pathlib import Path

import numpy as np

if __package__ in (None, ""):
    sys.path.insert(0, str(Path(__file__).resolve().parents[2]))
    __package__ = "scripts.extraction"

from . import taxonomy as T  # noqa: E402

DATASET = T.EXTRACTION / "dataset"
FRAME = T.EXTRACTION / "sampling_frame.csv"
OUT = T.EXTRACTION / "ppi_estimates.json"
Z = 1.959964
MIN_LABELLED = 5
BOOT = 2000


# ------------------------------------------------------------------ estimators

def _var(x):
    x = np.asarray(x, float)
    return float(x.var(ddof=1)) if len(x) > 1 else float("nan")


def ppi_mean(f_all, f_lab, y_lab, lam=None):
    """PPI++ mean. Returns dict(theta, se, lam, classical, se_classical, n, N)."""
    f_all, f_lab, y_lab = (np.asarray(x, float) for x in (f_all, f_lab, y_lab))
    N, n = len(f_all), len(y_lab)
    out = {"n": int(n), "N": int(N), "classical": float(y_lab.mean()) if n else float("nan"),
           "se_classical": math.sqrt(_var(y_lab) / n) if n > 1 else float("nan")}
    if n < 2 or N == 0:
        out.update(theta=out["classical"], se=out["se_classical"], lam=0.0)
        return out
    if lam is None:
        sf = _var(f_lab)
        cov = float(np.cov(y_lab, f_lab, ddof=1)[0, 1]) if n > 1 else 0.0
        lam = 0.0 if sf <= 0 else min(1.0, max(0.0, cov / (sf * (1 + n / N))))
    theta = y_lab.mean() + lam * (f_all.mean() - f_lab.mean())
    var = lam ** 2 * _var(f_all) / N + _var(y_lab - lam * f_lab) / n
    out.update(theta=float(theta), se=math.sqrt(max(var, 0.0)), lam=float(lam))
    return out


def ppi_ratio(u_all, v_all, u_lab, v_lab, yu_lab, yv_lab, lam=None):
    """theta = E[u]/E[v] with u, v paper-level sums (numerator and denominator), PPI on the
    linearised score z = u - theta v. Returns dict like ppi_mean plus the model-only value."""
    u_all, v_all, u_lab, v_lab, yu_lab, yv_lab = (np.asarray(x, float) for x in (u_all, v_all, u_lab, v_lab, yu_lab, yv_lab))
    N, n = len(u_all), len(yu_lab)
    model_only = float(u_all.sum() / v_all.sum()) if v_all.sum() else float("nan")
    out = {"n": int(n), "N": int(N), "model_only": model_only}
    if n < 2 or yv_lab.sum() <= 0:
        out.update(theta=float("nan"), se=float("nan"), lam=0.0, classical=float("nan"), se_classical=float("nan"))
        return out
    classical = float(yu_lab.sum() / yv_lab.sum())
    # classical SE: delta method on the labelled papers
    zc = yu_lab - classical * yv_lab
    out["classical"], out["se_classical"] = classical, math.sqrt(_var(zc) / n) / (yv_lab.mean()) if n > 1 else float("nan")
    # PPI on the two means with a common lambda, solved by one fixed-point step from the PPI estimate
    theta = classical
    for _ in range(20):
        zf_all, zf_lab, zy_lab = u_all - theta * v_all, u_lab - theta * v_lab, yu_lab - theta * yv_lab
        m = ppi_mean(zf_all, zf_lab, zy_lab, lam)
        d = (lam if lam is not None else m["lam"]) * v_all.mean() + (1 - (lam if lam is not None else m["lam"])) * yv_lab.mean()
        step = m["theta"] / d if d else 0.0
        theta_new = theta + step
        if abs(theta_new - theta) < 1e-10:
            theta = theta_new
            break
        theta = theta_new
    zf_all, zf_lab, zy_lab = u_all - theta * v_all, u_lab - theta * v_lab, yu_lab - theta * yv_lab
    m = ppi_mean(zf_all, zf_lab, zy_lab, lam)
    denom = m["lam"] * v_all.mean() + (1 - m["lam"]) * yv_lab.mean()
    out.update(theta=float(theta), se=float(m["se"] / denom) if denom else float("nan"), lam=m["lam"])
    return out


def ppi_stratified(parts):
    """parts: [{"w": N_s/N, "theta", "se"}] -> combined theta and se (independent strata)."""
    theta = sum(p["w"] * p["theta"] for p in parts)
    se = math.sqrt(sum((p["w"] * p["se"]) ** 2 for p in parts))
    return theta, se


def bootstrap_ci(stat, data, n_boot=BOOT, seed=0):
    """Percentile interval of stat(resampled rows) with rows resampled within each stratum
    (data: {stratum: array of paper rows}); stat takes the same dict."""
    rng = np.random.default_rng(seed)
    vals = []
    for _ in range(n_boot):
        samp = {k: v[rng.integers(0, len(v), len(v))] if len(v) else v for k, v in data.items()}
        try:
            vals.append(stat(samp))
        except Exception:
            continue
    vals = np.asarray([v for v in vals if v is not None and not (isinstance(v, float) and math.isnan(v))])
    if len(vals) < 100:
        return float("nan"), float("nan")
    return float(np.quantile(vals, 0.025)), float(np.quantile(vals, 0.975))


# ------------------------------------------------------------------ paper-level aggregation

def paper_aggregate(rows, key, value, denom=None):
    """{record_id: (u, v)} from result rows: u = sum of value over rows with the condition,
    v = number of such rows (or denom(row)); both weighted by the row's `_w` (the two-stage
    expansion U_i/u_i of a sampled unit; 1 when absent)."""
    out = {}
    for r in rows:
        rid = r[key]
        u, v = out.get(rid, (0.0, 0.0))
        val = value(r)
        if val is None:
            continue
        w = float(r.get("_w") or 1.0)
        out[rid] = (u + w * val, v + w * (denom(r) if denom else 1.0))
    return out


def estimate(spec, model_rows, human_rows, frame, bootstrap=True, model_lab_rows=None):
    """One dashboard statistic.

    spec: {"id", "label", "kind": "share" | "mean" | "count", "unit": "paper" | "row",
           "value": fn(row) -> number | None, "cond": fn(row) -> bool (rows that count),
           "group": optional category}
    model_rows / human_rows: the result rows (or paper rows for unit "paper") of the model
    record and of the coders' records (human rows only for labelled papers).
    frame: {record_id: {"stratum": T|U|R, "pi": float}}.
    """
    kind, unit = spec["kind"], spec.get("unit", "paper")
    value, cond = spec["value"], spec.get("cond", lambda r: True)
    m_agg = paper_aggregate([r for r in model_rows if cond(r)], "record_id", value)
    h_agg = paper_aggregate([r for r in human_rows if cond(r)], "record_id", value)
    # f_hat: the model's own rows of the units the coders verified, expanded with the same weights (two-stage design);
    # without model_lab_rows the model's paper value over all units stands in (a one-stage design)
    ml_agg = paper_aggregate([r for r in (model_lab_rows if model_lab_rows is not None else model_rows) if cond(r)], "record_id", value)
    ids = sorted({r["record_id"] for r in model_rows})
    labelled = {rid for rid in ids if rid in {r["record_id"] for r in human_rows}}
    strata = {}
    for rid in ids:
        s = (frame.get(rid) or {}).get("stratum") or "U"
        strata.setdefault(s, []).append(rid)
    N = len(ids)
    parts, n_lab_u = [], 0
    detail = {}
    for s, members in strata.items():
        w = len(members) / N
        if kind in ("share", "count"):
            f_all = np.array([1.0 if m_agg.get(r, (0, 0))[1] > 0 else 0.0 for r in members]) if unit == "row" else \
                np.array([m_agg.get(r, (0.0, 0))[0] for r in members])
            lab = [r for r in members if r in labelled]
            f_lab = np.array([(1.0 if ml_agg.get(r, (0, 0))[1] > 0 else 0.0) if unit == "row" else ml_agg.get(r, (0.0, 0))[0] for r in lab])
            y_lab = np.array([(1.0 if h_agg.get(r, (0, 0))[1] > 0 else 0.0) if unit == "row" else h_agg.get(r, (0.0, 0))[0] for r in lab])
            if s == "U":
                res = ppi_mean(f_all, f_lab, y_lab)
                n_lab_u += len(lab)
            else:                         # fully labelled stratum: the human values stand, no sampling variance
                y_full = np.array([y_lab[lab.index(r)] if r in lab else f_all[members.index(r)] for r in members])
                res = {"theta": float(y_full.mean()), "se": 0.0, "lam": 1.0, "n": len(lab), "N": len(members),
                       "classical": float(y_full.mean()), "se_classical": 0.0}
            parts.append({"w": w, "theta": res["theta"], "se": res["se"], "stratum": s, "n": res["n"], "N": res["N"]})
            detail[s] = res
        else:                             # mean over rows: a ratio of paper-level sums
            u_all = np.array([m_agg.get(r, (0.0, 0.0))[0] for r in members])
            v_all = np.array([m_agg.get(r, (0.0, 0.0))[1] for r in members])
            lab = [r for r in members if r in labelled]
            u_lab = np.array([ml_agg.get(r, (0.0, 0.0))[0] for r in lab]); v_lab = np.array([ml_agg.get(r, (0.0, 0.0))[1] for r in lab])
            yu_lab = np.array([h_agg.get(r, (0.0, 0.0))[0] for r in lab]); yv_lab = np.array([h_agg.get(r, (0.0, 0.0))[1] for r in lab])
            if s == "U":
                res = ppi_ratio(u_all, v_all, u_lab, v_lab, yu_lab, yv_lab)
                n_lab_u += len(lab)
                if bootstrap and len(lab) >= 5:                   # a percentile interval over papers, the cluster
                    data = {"lab": np.array(list(zip(u_lab, v_lab, yu_lab, yv_lab))), "all": np.array(list(zip(u_all, v_all)))}
                    def _stat(d):
                        return ppi_ratio(d["all"][:, 0], d["all"][:, 1], d["lab"][:, 0], d["lab"][:, 1], d["lab"][:, 2], d["lab"][:, 3])["theta"]
                    res["ci_boot"] = list(bootstrap_ci(_stat, data, n_boot=600, seed=1))
            else:
                yu = np.array([yu_lab[lab.index(r)] if r in lab else u_all[members.index(r)] for r in members])
                yv = np.array([yv_lab[lab.index(r)] if r in lab else v_all[members.index(r)] for r in members])
                th = float(yu.sum() / yv.sum()) if yv.sum() else float("nan")
                res = {"theta": th, "se": 0.0, "lam": 1.0, "n": len(lab), "N": len(members), "classical": th,
                       "se_classical": 0.0, "model_only": float(u_all.sum() / v_all.sum()) if v_all.sum() else float("nan")}
            # weight of a ratio stratum: its share of the denominator
            parts.append({"w": float(v_all.sum()), "theta": res["theta"], "se": res["se"], "stratum": s, "n": res["n"], "N": res["N"]})
            detail[s] = res
    if kind == "mean":
        tot = sum(p["w"] for p in parts) or 1.0
        for p in parts:
            p["w"] /= tot
    parts_ok = [p for p in parts if not (isinstance(p["theta"], float) and math.isnan(p["theta"]))]
    theta, se = ppi_stratified(parts_ok) if parts_ok else (float("nan"), float("nan"))
    if kind == "count":
        theta, se = theta * N, se * N
    # model-only value and classical estimate on the same scale
    if kind in ("share", "count"):
        model_only = float(np.mean([1.0 if m_agg.get(r, (0, 0))[1] > 0 else 0.0 for r in ids])) if unit == "row" else \
            float(np.mean([m_agg.get(r, (0.0, 0))[0] for r in ids]))
        if kind == "count":
            model_only *= N
    else:
        num = sum(m_agg.get(r, (0.0, 0.0))[0] for r in ids); den = sum(m_agg.get(r, (0.0, 0.0))[1] for r in ids)
        model_only = num / den if den else float("nan")
    u = detail.get("U") or {}
    lam = u.get("lam", float("nan"))
    g = (u["se_classical"] / u["se"]) ** 2 if u.get("se") and u.get("se_classical") else float("nan")
    boot = (detail.get("U") or {}).get("ci_boot")
    out = {"id": spec["id"], "label": spec.get("label", spec["id"]), "kind": kind, "N": N, "n_labelled": len(labelled), "ci_boot": boot,
           "n_labelled_random": n_lab_u, "model_only": model_only, "theta": theta, "se": se,
           "ci": [theta - Z * se, theta + Z * se] if not math.isnan(se) else [float("nan")] * 2,
           "classical": u.get("classical", float("nan")), "classical_ci": ([u["classical"] - Z * u["se_classical"], u["classical"] + Z * u["se_classical"]]
                                                                             if u.get("se_classical") is not None and not math.isnan(u.get("se_classical", float("nan"))) else [float("nan")] * 2),
           "lam": lam, "G": g, "n_eff": n_lab_u * g if not math.isnan(g) else float("nan"),
           "badge": "ai_only" if n_lab_u < MIN_LABELLED else ("ppi" if lam > 0 else "classical"), "strata": parts}
    if n_lab_u < MIN_LABELLED:
        out["theta"], out["se"], out["ci"] = model_only, float("nan"), [float("nan")] * 2
    return out


# ------------------------------------------------------------------ selftest

def _sim_share(rng, N=600, n=40, acc=0.9, p=0.5):
    y = (rng.random(N) < p).astype(float)
    f = np.where(rng.random(N) < acc, y, 1 - y)
    lab = rng.choice(N, n, replace=False)
    return y, f, lab


def _coverage(fn, reps=400, seed=1):
    rng = np.random.default_rng(seed)
    hits, widths, lams = 0, [], []
    for _ in range(reps):
        truth, est = fn(rng)
        lo, hi = est["theta"] - Z * est["se"], est["theta"] + Z * est["se"]
        hits += lo <= truth <= hi
        widths.append(hi - lo)
        lams.append(est.get("lam", float("nan")))
    return hits / reps, float(np.mean(widths)), float(np.nanmean(lams))


def _sim_two_stage(rng, N=300, n_units=60, acc_sd=0.15, p=0.5):
    """Papers with 1–8 units; the statistic is a mean over units (a ratio of paper sums); a random sample of units
    across papers is verified; returns (truth, f_all, v_all, lab arrays) for ppi_ratio with the expansion weights."""
    M = rng.integers(1, 9, N)
    truth_units = [rng.normal(p + 0.3 * rng.normal(), 1.0, m) for m in M]            # between-paper heterogeneity (clustering)
    model_units = [t + rng.normal(0, acc_sd, len(t)) + 0.05 for t in truth_units]       # a biased, noisy model
    u_all = np.array([f.sum() for f in model_units]); v_all = M.astype(float)
    units = [(i, j) for i in range(N) for j in range(M[i])]
    pick = rng.choice(len(units), n_units, replace=False)
    sampled = {}
    for k in pick:
        i, j = units[k]; sampled.setdefault(i, []).append(j)
    lab = sorted(sampled)
    w = {i: M[i] / len(sampled[i]) for i in lab}
    u_lab = np.array([w[i] * sum(model_units[i][j] for j in sampled[i]) for i in lab]); v_lab = np.array([w[i] * len(sampled[i]) for i in lab])
    yu_lab = np.array([w[i] * sum(truth_units[i][j] for j in sampled[i]) for i in lab]); yv_lab = v_lab.copy()
    truth = sum(t.sum() for t in truth_units) / M.sum()
    return truth, u_all, v_all, u_lab, v_lab, yu_lab, yv_lab


def _selftest():
    rng = np.random.default_rng(7)
    cover = naive_cover = 0; reps = 300
    for _ in range(reps):
        truth, u_all, v_all, u_lab, v_lab, yu_lab, yv_lab = _sim_two_stage(rng)
        r = ppi_ratio(u_all, v_all, u_lab, v_lab, yu_lab, yv_lab)
        cover += r["theta"] - Z * r["se"] <= truth <= r["theta"] + Z * r["se"]
    cov = cover / reps
    print(f"two-stage design (units sampled within papers, expanded by U_i/u_i, paper-clustered variance): coverage {cov:.3f} "
          "(the ultimate-cluster variance is exact when few papers are touched, conservative when many are)")
    assert 0.92 <= cov <= 0.995, cov          # conservative by design: the touched papers are not a simple random sample of papers
    return _selftest_one_stage()


def _selftest_one_stage():
    ok = True

    def share(rng):
        y, f, lab = _sim_share(rng)
        return y.mean(), ppi_mean(f, f[lab], y[lab])
    cov, w, lam = _coverage(share)
    print(f"paper share, model accuracy 0.9: coverage {cov:.3f}, mean width {w:.3f}, mean lambda {lam:.2f}")
    ok &= 0.92 <= cov <= 0.985

    def share_noise(rng):
        y, f, lab = _sim_share(rng, acc=0.5)
        return y.mean(), ppi_mean(f, f[lab], y[lab])
    cov, w, lam = _coverage(share_noise)
    print(f"paper share, a noise model: coverage {cov:.3f}, width {w:.3f}, lambda {lam:.2f} (should be near 0)")
    ok &= 0.92 <= cov <= 0.985 and lam < 0.25

    def share_perfect(rng):
        y, f, lab = _sim_share(rng, acc=0.995)
        return y.mean(), ppi_mean(f, f[lab], y[lab])
    cov, w, lam = _coverage(share_perfect)
    print(f"paper share, a near-perfect model: coverage {cov:.3f}, width {w:.3f}, lambda {lam:.2f} (should be near 1)")
    ok &= lam > 0.85

    def mean_rows(rng):
        N, n = 600, 40
        k = rng.integers(1, 6, N)                                   # rows per paper
        g_true = [rng.normal(0.3, 0.5, kk) for kk in k]
        g_model = [g + rng.normal(0, 0.15, len(g)) + (rng.random(len(g)) < 0.05) * rng.normal(0, 1, len(g)) for g in g_true]
        u_all = np.array([x.sum() for x in g_model]); v_all = k.astype(float)
        yu = np.array([x.sum() for x in g_true]); yv = k.astype(float)
        lab = rng.choice(N, n, replace=False)
        truth = yu.sum() / yv.sum()
        return truth, ppi_ratio(u_all, v_all, u_all[lab], v_all[lab], yu[lab], yv[lab])
    cov, w, lam = _coverage(mean_rows)
    print(f"row-weighted mean g: coverage {cov:.3f}, width {w:.3f}, lambda {lam:.2f}")
    ok &= 0.91 <= cov <= 0.985

    def cond_mean(rng):
        N, n = 600, 40
        k = rng.integers(1, 6, N)
        cat_true = [rng.random(kk) < 0.4 for kk in k]
        cat_model = [np.where(rng.random(len(c)) < 0.85, c, ~c) for c in cat_true]   # 15% of categories wrong
        g_true = [rng.normal(0.3, 0.5, kk) + 0.3 * c for kk, c in zip(k, cat_true)]
        g_model = [g + rng.normal(0, 0.15, len(g)) for g in g_true]
        u_all = np.array([(g * c).sum() for g, c in zip(g_model, cat_model)]); v_all = np.array([c.sum() for c in cat_model], float)
        yu = np.array([(g * c).sum() for g, c in zip(g_true, cat_true)]); yv = np.array([c.sum() for c in cat_true], float)
        lab = rng.choice(N, n, replace=False)
        truth = yu.sum() / yv.sum()
        return truth, ppi_ratio(u_all, v_all, u_all[lab], v_all[lab], yu[lab], yv[lab])
    cov, w, lam = _coverage(cond_mean)
    print(f"conditional mean g with mislabelled categories: coverage {cov:.3f}, width {w:.3f}, lambda {lam:.2f}")
    ok &= 0.90 <= cov <= 0.985

    def stratified(rng):
        y, f, lab = _sim_share(rng, N=600, n=40)
        routed = rng.choice(np.setdiff1d(np.arange(600), lab), 60, replace=False)     # R: labelled in full
        u_idx = np.setdiff1d(np.arange(600), routed)
        u_lab = np.intersect1d(lab, u_idx)
        m = ppi_mean(f[u_idx], f[u_lab], y[u_lab])
        wU, wR = len(u_idx) / 600, len(routed) / 600
        th, se = ppi_stratified([{"w": wU, "theta": m["theta"], "se": m["se"]}, {"w": wR, "theta": y[routed].mean(), "se": 0.0}])
        return y.mean(), {"theta": th, "se": se, "lam": m["lam"]}
    cov, w, lam = _coverage(stratified)
    print(f"stratified (U random + R fully labelled): coverage {cov:.3f}, width {w:.3f}")
    ok &= 0.92 <= cov <= 0.985

    # delta method vs bootstrap on one draw of the row-weighted mean
    rng = np.random.default_rng(7)
    N, n = 600, 40
    k = rng.integers(1, 6, N)
    g_true = [rng.normal(0.3, 0.5, kk) for kk in k]
    g_model = [g + rng.normal(0, 0.15, len(g)) for g in g_true]
    u_all = np.array([x.sum() for x in g_model]); v_all = k.astype(float)
    yu = np.array([x.sum() for x in g_true]); yv = k.astype(float)
    lab = rng.choice(N, n, replace=False)
    est = ppi_ratio(u_all, v_all, u_all[lab], v_all[lab], yu[lab], yv[lab])
    unl = np.setdiff1d(np.arange(N), lab)
    data = {"lab": np.column_stack([u_all[lab], v_all[lab], yu[lab], yv[lab]]), "unl": np.column_stack([u_all[unl], v_all[unl]])}

    def stat(d):
        ua = np.concatenate([d["lab"][:, 0], d["unl"][:, 0]]); va = np.concatenate([d["lab"][:, 1], d["unl"][:, 1]])
        return ppi_ratio(ua, va, d["lab"][:, 0], d["lab"][:, 1], d["lab"][:, 2], d["lab"][:, 3], lam=est["lam"])["theta"]
    lo, hi = bootstrap_ci(stat, data, n_boot=600, seed=3)
    dw, bw = 2 * Z * est["se"], hi - lo
    print(f"delta-method width {dw:.3f} vs bootstrap width {bw:.3f} (ratio {bw / dw:.2f})")
    ok &= 0.8 <= bw / dw <= 1.25

    # what breaks it: anchored labels (coder copies the model 70% of the time when they disagree)
    # (the model's errors are one-sided here, as a real model's are: it says 1 too often)
    def anchored(rng):
        N, n = 600, 40
        y = (rng.random(N) < 0.5).astype(float)
        f = np.where(rng.random(N) < 0.85, y, 1.0)
        lab = rng.choice(N, n, replace=False)
        y_seen = np.where((y[lab] != f[lab]) & (rng.random(n) < 0.7), f[lab], y[lab])
        return y.mean(), ppi_mean(f, f[lab], y_seen)
    cov_a, w, lam = _coverage(anchored)
    # routed-only labels: the labelled set is where the model is uncertain (its errors concentrate)
    def routed_only(rng):
        N = 600
        y = (rng.random(N) < 0.5).astype(float)
        flag = rng.random(N) < 0.2
        acc = np.where(flag, 0.6, 0.97)
        f = np.where(rng.random(N) < acc, y, 1.0)
        lab = np.flatnonzero(flag)[:40]
        return y.mean(), ppi_mean(f, f[lab], y[lab])
    cov_r, w, lam = _coverage(routed_only)
    print(f"anchored labels: coverage {cov_a:.3f}; routed-only labels: coverage {cov_r:.3f} (both below nominal: the rules exist for this)")
    ok &= cov_a < 0.93 and cov_r < 0.93
    # ppi_py cross-check when installed
    try:
        from ppi_py import ppi_mean_ci  # type: ignore
        rng = np.random.default_rng(11)
        y, f, lab = _sim_share(rng)
        unl = np.setdiff1d(np.arange(len(y)), lab)
        lo_, hi_ = ppi_mean_ci(y[lab], f[lab], f[unl], alpha=0.05)
        m = ppi_mean(f, f[lab], y[lab])
        print(f"ppi_py: [{float(lo_):.4f}, {float(hi_):.4f}] vs ours [{m['theta'] - Z * m['se']:.4f}, {m['theta'] + Z * m['se']:.4f}] "
              "(ppi_py tunes lambda on the unlabelled set alone; agreement within a few thousandths is expected)")
    except ImportError:
        print("ppi_py not installed: cross-check skipped (pip install ppi-python in a scratch venv)")
    print("selftest", "ok" if ok else "FAILED")
    return 0 if ok else 1


# ------------------------------------------------------------------ dashboard statistics

def _f(x):
    try:
        return float(x) if x not in ("", None) else None
    except ValueError:
        return None


def load_rows(path):
    with path.open(encoding="utf-8") as f:
        return list(csv.DictReader(f))


def default_specs(cats):
    specs = [
        {"id": "share_positive_main", "label": "Share of papers whose main AI-vs-no-AI performance effect favours AI", "kind": "share", "unit": "row",
         "cond": lambda r: r.get("is_main") in ("1", "True", "true") and r.get("contrast_type") == "ai_vs_no_ai"
         and r.get("outcome_class") == "performance" and _f(r.get("g")) is not None and _f(r.get("g")) > 0,
         "value": lambda r: 1.0},
        {"id": "mean_g", "label": "Mean Hedges' g on work performance, AI vs no AI (main rows)", "kind": "mean", "unit": "row",
         "cond": lambda r: r.get("is_main") in ("1", "True", "true") and r.get("contrast_type") == "ai_vs_no_ai"
         and r.get("outcome_class") == "performance" and _f(r.get("g")) is not None,
         "value": lambda r: _f(r.get("g"))},
        {"id": "share_secondary", "label": "Share of papers reporting a non-performance outcome", "kind": "share", "unit": "row",
         "cond": lambda r: r.get("outcome_class") in ("behaviour", "subjective", "learning", "labour_market"), "value": lambda r: 1.0},
    ]
    for field in ("outcome_class", "measured_on", "task_label", "sample_expertise", "ai_role", "design_type"):
        for c in cats.get(field, []):
            specs.append({"id": f"mean_g_{field}_{c}", "label": f"Mean g by {field} = {c}", "kind": "mean", "unit": "row", "group": field,
                          "cond": (lambda r, field=field, c=c: r.get(field) == c and r.get("is_main") in ("1", "True", "true")
                                   and r.get("contrast_type") == "ai_vs_no_ai" and _f(r.get("g")) is not None
                                   and (field in ("outcome_class", "measured_on") or r.get("outcome_class") == "performance")),
                          "value": lambda r: _f(r.get("g"))})
            specs.append({"id": f"share_{field}_{c}", "label": f"Share of papers with {field} = {c}", "kind": "share", "unit": "row", "group": field,
                          "cond": lambda r, field=field, c=c: r.get(field) == c, "value": lambda r: 1.0})
    return specs


def human_result_rows(cells_path, results):
    """The coders' result rows: the rows of the units a coder verified (merge.py flags unit_verified on the
    final rows; a paper reviewed in full has every row verified)."""
    return [r for r in results if r.get("unit_verified") == "1" or (r.get("source") not in ("model", "", None) and r.get("task_verified") == "1")]


def unit_weights(frame_rows, model_rows):
    """{record_id: U_i/u_i}: the expansion of a paper's sampled units to all its units (the two-stage design);
    U_i counts the paper's units in the model's rows, u_i the sampled ones in the frame."""
    units = {}
    for r in model_rows:
        units.setdefault(r["record_id"], set()).add(r.get("unit"))
    sampled = {}
    for r in frame_rows:
        if r.get("task_id") and str(r.get("sampled")) == "1":
            sampled.setdefault(r["record_id"], set()).add("|".join((r["task_id"], r["outcome_id"], r["subgroup"])))
    return {rid: (len(units.get(rid, ())) / len(sampled[rid])) if sampled.get(rid) else 1.0 for rid in units}


def accuracy(cells, frame_w):
    """Error rates per field and level over the verified cells (unit_verified for result cells, task_verified for task and
    arm cells, reviewed papers for study cells), weighted by the unit expansion, with a paper-clustered standard error
    (the ratio estimator over paper totals)."""
    by = {}
    for c in cells:
        lvl = c.get("level")
        ok = (c.get("unit_verified") == "1") if lvl == "result" else (c.get("task_verified") == "1") if lvl in ("task", "arm", "outcome") else (c.get("source") not in ("model", "", None))
        if not ok:
            continue
        w = frame_w.get(c["record_id"], 1.0) if lvl == "result" else 1.0
        d = by.setdefault((lvl, c.get("field")), {})
        e, n = d.get(c["record_id"], (0.0, 0.0))
        d[c["record_id"]] = (e + w * float(c.get("corrected") or 0), n + w)
    out = []
    for (lvl, field), per in sorted(by.items()):
        e = np.array([v[0] for v in per.values()]); n = np.array([v[1] for v in per.values()])
        if n.sum() <= 0:
            continue
        theta = float(e.sum() / n.sum()); k = len(per)
        se = math.sqrt(_var(e - theta * n) / k) / float(n.mean()) if k > 1 else float("nan")
        out.append({"level": lvl, "field": field, "error_rate": theta, "se": se, "n_cells": float(n.sum()), "n_papers": k})
    return out


def main() -> int:
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--selftest", action="store_true")
    ap.add_argument("--out", default=str(OUT))
    a = ap.parse_args()
    if a.selftest:
        return _selftest()
    results = load_rows(DATASET / "results.csv")
    papers = {r["record_id"]: r for r in load_rows(DATASET / "papers.csv")}
    for r in results:
        r["source"] = papers.get(r["record_id"], {}).get("source", "model")
    frame_rows = load_rows(FRAME) if FRAME.exists() else []
    # the paper-level strata: T when any unit of the paper is in the test set, else U
    frame = {}
    for r in frame_rows:
        if r.get("task_id"):
            d = frame.setdefault(r["record_id"], {"stratum": "U"})
            if r.get("stratum") == "T":
                d["stratum"] = "T"
    # the model's rows for every paper (results_model.csv), the coders' rows = the verified units of the final dataset
    model_rows = load_rows(DATASET / "results_model.csv") if (DATASET / "results_model.csv").exists() else [r for r in results]
    for r in model_rows:
        r.setdefault("source", "model")
    human_rows = human_result_rows(DATASET / "cells.csv", results)
    w = unit_weights(frame_rows, model_rows)
    for r in human_rows:
        r["_w"] = w.get(r["record_id"], 1.0)
    verified_units = {(r["record_id"], r.get("unit")) for r in human_rows}
    model_lab_rows = [dict(r, _w=w.get(r["record_id"], 1.0)) for r in model_rows if (r["record_id"], r.get("unit")) in verified_units]
    cats = {f: sorted({r.get(f) for r in results if r.get(f)}) for f in ("outcome_class", "measured_on", "task_label", "sample_expertise", "ai_role", "design_type")}
    out = [estimate(s, model_rows, human_rows, frame, model_lab_rows=model_lab_rows) for s in default_specs(cats)]
    acc = accuracy(load_rows(DATASET / "cells.csv"), w) if (DATASET / "cells.csv").exists() else []
    Path(a.out).parent.mkdir(parents=True, exist_ok=True)
    Path(a.out).write_text(json.dumps({"generated_from": str(DATASET.relative_to(T.ROOT)), "min_labelled": MIN_LABELLED,
                                       "design": "two-stage: papers as clusters, task × outcome × subgroup units sampled within; verified units expanded by U_i/u_i",
                                       "n_papers_labelled": len({r["record_id"] for r in human_rows}), "n_units_verified": len(verified_units),
                                       "estimates": out, "accuracy": acc}, indent=1, default=lambda x: None if isinstance(x, float) and math.isnan(x) else x))
    print(f"{len({r['record_id'] for r in human_rows})} labelled papers, {len(verified_units)} verified units; {len(acc)} accuracy rows")
    print(f"{len(out)} estimates -> {a.out}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
