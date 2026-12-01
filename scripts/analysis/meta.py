#!/usr/bin/env python3
"""Pooled estimates over a release, with the dependence between a study's estimates modelled.

    python3 -m scripts.analysis.meta [--release DIR] [--rho 0.6] [--selftest]

What is pooled (strict, the user 22 Nov 2026): only estimates of the same kind of measure. A pooled group is
one measure kind (time taken, output count, pass rate, error count, ...) within the two performance outcomes
(productivity_time, productivity_quality); rows whose direction is neutral or whose measure kind is not
coded are not pooled, and a row whose direction goes against its group's is dropped and counted.

Each main full-sample contrast row on the ratio scale comes from scripts/dashboard/estimates.py, the one place an
estimate's log response ratio and variance are computed (the page reads its percent changes from the same module):
y = s · ln(AI/reference), with s = −1 where lower is better, so that positive always means the AI arm did better. Its
sampling variance comes from, in order: the standard error, the confidence interval, the two arms' SDs and n; failing
those, from the test the paper prints (22 Nov 2026): the t or z statistic, an exact p-value, or a p-value printed only
as a bound or as stars (the largest SE the print allows, so such rows are under-weighted, never over-weighted). Rows
with none of these are counted but left out of the weighted models; a sensitivity refit keeps only the variances the
paper reports directly.

The working model is the correlated-and-hierarchical effects model (Pustejovsky & Tipton 2022): a
three-level random-effects model with estimates nested in studies (Van den Noortgate et al. 2013;
Cheung 2014) whose sampling errors within a study share a correlation rho (0.6 by default, 0.3 and 0.9
as sensitivity), fitted by REML. Standard errors are cluster-robust on the study with the CR2
small-sample adjustment and Satterthwaite degrees of freedom (Hedges, Tipton & Johnson 2010; Tipton 2015;
Pustejovsky & Tipton 2018), computed here in NumPy from the working model's covariance (the same
definitions clubSandwich implements). Three other estimators on the same rows change only the weights:
plain random effects (every estimate independent, one heterogeneity variance), fixed effect (inverse
variance, no heterogeneity) and the unweighted mean; every interval is CR2 on the study. Influence:
the three-level model refitted without each study in turn, with Cook's distance on the model-based variance
(flagged above 4/G). Publication bias: PET and PEESE (Stanley & Doucouliagos 2014) on the same working
model, with the Egger test from the PET slope. Sensitivity: one estimate per study (the dashboard's
headline rule, first task).

Writes dashboard/data/<release>/meta.json, with every pooled row for the forest plot, and labeling/pooled_rows/pooled_rows.csv,
the same rows as a list for human verification. --selftest simulates
data with known parameters and prints the coverage of the robust intervals.
"""
import argparse
import csv
import json
import math
import re
import sys
from collections import Counter, defaultdict
from datetime import datetime, timezone
from pathlib import Path

import numpy as np
from scipy import optimize, stats

if __package__ in (None, ""):
    sys.path.insert(0, str(Path(__file__).resolve().parents[2]))
    __package__ = "scripts.analysis"

from ..dashboard import estimates as E  # noqa: E402

ROOT = Path(__file__).resolve().parents[2]
DATA = ROOT / "dashboard" / "data"
Z = 1.959964
PERFORMANCE = ("productivity_time", "productivity_quality")      # the outcomes whose measure kinds are pooled
KIND_LABEL = {"duration": "Time taken", "output_count": "Output count", "throughput": "Throughput (output per unit of time)",
              "completion_share": "Share of tasks completed", "pass_rate": "Pass rate or accuracy", "error_count": "Errors",
              "rating": "Quality rating", "lines_of_code": "Lines of code"}
REPORTED = ("standard error", "confidence interval", "arms' SD and n")     # variances the paper reports directly


# ------------------------------------------------------------------ the rows: log response ratios with a variance
def rows_of(folder):
    """The rows the pooled models can use, from scripts/dashboard/estimates.py (the one place a log ratio and its variance are
    computed): people with the AI against people without it, on the ratio scale, in a work task of a paper the analysis keeps.
    A row whose sign is unverified or that is a component of a composite its unit's headline aggregates is left out."""
    out = []
    left = Counter()
    for d in E.rows(folder):
        if d["ai_alone"] or not d["vs"]:
            continue
        if d["sign_unverified"]:
            left["sign unverified"] += 1
            continue
        if d["component"]:
            left["components of a composite measure (headlines.json)"] += 1
            continue
        if d.get("y") is None:
            continue
        if d["dropped"]:
            left["dropped papers (exclusions.json)"] += 1
            continue
        if not d["is_task"]:
            left["entries that are no work task (task_types.json)"] += 1
            continue
        out.append({"i": d["i"], "study": d["trial"] or d["rec"], "label": d["trial_label"], "rec": d["rec"], "task": d["task"], "task_label": d["task_label"],
                    "task_name": d["task_name"], "outcome": d["outcome"], "kind": d["kind"], "direction": "down" if d["dir_code"] == "down" else "up",
                    "dir_code": d["dir_code"], "full": d["full"], "role": d["role"], "y": d["y"], "var": d["var"], "how": d["how"], "var_how": d["var_how"],
                    "horizon": d["horizon"], "arm": d["arm"], "vs_arm": d["vs_arm"], "measure": d["measure"], "outcome_id": d["outcome_id"],
                    "estimate": d["estimate"], "headline": d["headline"], "ref_from": d["ref_from"]})
    for k, v in left.items():
        print(f"{v} rows left out of the pooling: {k}")
    return out


# ------------------------------------------------------------------ the correlated-and-hierarchical effects model, REML
def che_blocks(rows, rho):
    """Per study: the indices, the sampling covariance D R D (R with rho off the diagonal)."""
    by = defaultdict(list)
    for j, r in enumerate(rows):
        by[r["study"]].append(j)
    blocks = []
    for study, idx in by.items():
        sdv = np.sqrt(np.array([rows[j]["var"] for j in idx]))
        R = np.full((len(idx), len(idx)), rho) + (1 - rho) * np.eye(len(idx))
        blocks.append({"study": study, "idx": np.array(idx), "V": np.outer(sdv, sdv) * R})
    return blocks


def _pieces(y, X, blocks, tau2, om2):
    p = X.shape[1]
    A = np.zeros((p, p)); b = np.zeros(p); c = 0.0; logdet = 0.0; inv = []
    for bl in blocks:
        m = len(bl["idx"])
        S = bl["V"] + tau2 * np.ones((m, m)) + om2 * np.eye(m)
        Si = np.linalg.inv(S)
        sign, ld = np.linalg.slogdet(S)
        logdet += ld
        Xi, yi = X[bl["idx"]], y[bl["idx"]]
        A += Xi.T @ Si @ Xi; b += Xi.T @ Si @ yi; c += yi @ Si @ yi
        inv.append(Si)
    return A, b, c, logdet, inv


def gls_at(y, X, blocks, tau2=0.0, om2=0.0, converged=True):
    """The GLS fit with the variance components given (fixed effect: both 0; unweighted: blocks with V = I)."""
    A, b, c, logdet, inv = _pieces(y, X, blocks, tau2, om2)
    M = np.linalg.inv(A)
    return {"beta": M @ b, "M": M, "tau2": float(tau2), "omega2": float(om2), "inv": inv, "converged": converged}


def reml_fit(y, X, blocks, start=(-4.0, -4.0), tau0=False):
    """REML estimates of tau² (between studies) and omega² (within), then the GLS fit under them. tau0: tau² fixed at 0,
    so that with rho = 0 every estimate is its own draw (the plain random-effects model, omega² its one heterogeneity)."""

    def nll(params):
        tau2, om2 = (0.0, float(np.exp(params[0]))) if tau0 else np.exp(params)
        A, b, c, logdet, _ = _pieces(y, X, blocks, tau2, om2)
        try:
            beta = np.linalg.solve(A, b)
        except np.linalg.LinAlgError:
            return 1e12
        sign, ldA = np.linalg.slogdet(A)
        rss = c - b @ beta
        return 0.5 * (logdet + ldA + rss)

    x0 = np.array(start[1:] if tau0 else start)
    res = optimize.minimize(nll, x0, method="Nelder-Mead", options={"xatol": 1e-6, "fatol": 1e-8, "maxiter": 4000})
    tau2, om2 = (0.0, float(np.exp(res.x[0]))) if tau0 else np.exp(res.x)
    return gls_at(y, X, blocks, tau2, om2, bool(res.success))


def sym_pow(S, power):
    """A symmetric PSD matrix to a power through its eigendecomposition (pseudo-inverse where singular)."""
    w, U = np.linalg.eigh((S + S.T) / 2)
    w = np.where(w > 1e-12 * w.max(), w, 0.0) if w.max() > 0 else np.zeros_like(w)
    wp = np.zeros_like(w)
    mask = w > 0
    wp[mask] = w[mask] ** power
    return (U * wp) @ U.T


def robust(y, X, blocks, fit):
    """Cluster-robust covariance of beta: CR1 (with G/(G−1)) and CR2 (Pustejovsky & Tipton 2018: A_i such that
    A_i Var(e_i) A_i = Phi_i under the working model), and the Satterthwaite df of each coefficient under CR2."""
    m, p = X.shape
    M, inv = fit["M"], fit["inv"]
    beta = fit["beta"]
    e = y - X @ beta
    # the full working covariance and hat matrix
    Phi = np.zeros((m, m)); W = np.zeros((m, m))
    for bl, Si in zip(blocks, inv):
        ix = bl["idx"]
        Phi[np.ix_(ix, ix)] = np.linalg.inv(Si); W[np.ix_(ix, ix)] = Si
    H = X @ M @ X.T @ W
    IH = np.eye(m) - H
    G = len(blocks)
    V1 = np.zeros((p, p)); V2 = np.zeros((p, p))
    gs = []                                           # for the Satterthwaite df: g_i = (I−H)_i' A_i W_i X_i M  (m × p)
    for bl, Si in zip(blocks, inv):
        ix = bl["idx"]
        Xi, ei, Phii = X[ix], e[ix], Phi[np.ix_(ix, ix)]
        u = Xi.T @ Si @ ei
        V1 += np.outer(u, u)
        IHi = IH[ix, :]                                    # m_i × m
        Psi = IHi @ Phi @ IHi.T                            # Var(e_i) under the working model
        Ph = sym_pow(Phii, 0.5)
        Ai = Ph @ sym_pow(Ph @ Psi @ Ph, -0.5) @ Ph
        v = Xi.T @ Si @ Ai @ ei
        V2 += np.outer(v, v)
        gs.append(IHi.T @ Ai @ Si @ Xi @ M)                # m × p
    V1 = (G / max(1, G - 1)) * M @ V1 @ M
    V2 = M @ V2 @ M
    df = []
    for k in range(p):
        c = np.zeros(p); c[k] = 1.0
        gk = [gi @ c for gi in gs]                        # m-vectors
        num_ = sum(g_ @ Phi @ g_ for g_ in gk) ** 2
        den = sum((gi @ Phi @ gj) ** 2 for gi in gk for gj in gk)
        df.append(float(num_ / den) if den > 0 else float("nan"))
    return {"cr1": V1, "cr2": V2, "df": df, "G": G}


ESTIMATORS = {"che": "three-level (correlated and hierarchical effects)", "re": "random effects, estimates independent",
              "fe": "fixed effect (inverse variance)", "unweighted": "unweighted mean"}


def summarise(rows, X, blocks, rho, estimator="che"):
    """The fit under one estimator, with CR2 standard errors on the study whatever the weights."""
    y = np.array([r["y"] for r in rows])
    if estimator == "che":
        fit = reml_fit(y, X, blocks)
    else:
        blocks = che_blocks(rows, 0.0)                             # the study clusters, sampling errors independent
        if estimator == "unweighted":
            blocks = [dict(bl, V=np.eye(len(bl["idx"]))) for bl in blocks]
        fit = reml_fit(y, X, blocks, tau0=True) if estimator == "re" else gls_at(y, X, blocks)
    rb = robust(y, X, blocks, fit)
    out = []
    for k in range(X.shape[1]):
        se2 = math.sqrt(max(rb["cr2"][k, k], 0)); se1 = math.sqrt(max(rb["cr1"][k, k], 0)); sem = math.sqrt(max(fit["M"][k, k], 0))
        df = rb["df"][k]
        t = stats.t.ppf(0.975, df) if df and df > 0 and not math.isnan(df) else Z
        b = float(fit["beta"][k])
        out.append({"beta": b, "se_model": sem, "se_cr1": se1, "se_cr2": se2, "df": df, "ci_low": b - t * se2, "ci_high": b + t * se2,
                    "p": float(2 * stats.t.sf(abs(b / se2), df)) if se2 > 0 and df and df > 0 else None})
    return {"coef": out, "tau2": fit["tau2"], "omega2": fit["omega2"], "G": rb["G"], "m": len(rows), "rho": rho, "converged": fit["converged"]}


def pct_of(beta, direction):
    """A pooled log ratio in the better direction, as the dashboard's percent: time saved for 'down' outcomes."""
    return (1 - math.exp(-beta)) * 100 if direction == "down" else (math.exp(beta) - 1) * 100


def headline_per_study(rows):
    """One row per study, every study kept: its first headline estimate (headlines.json; by task, arm, outcome) where one is
    among the rows; else the page's rule on all its rows (the first task, its primary horizon, the first arm, the first outcome,
    the first estimate)."""
    by = defaultdict(list)
    for r in rows:
        by[r["study"]].append(r)
    out = []
    nat = lambda s: [int(t) if t.isdigit() else t for t in re.split(r"(\d+)", str(s))]
    for study, rs in by.items():
        heads = [r for r in rs if r.get("headline") is True]
        if heads:
            heads.sort(key=lambda r: (nat(r["task"]), nat(r["arm"]), nat(r["outcome_id"]), nat(r["estimate"])))
            out.append(heads[0]); continue
        tasks = sorted({r["task"] for r in rs}, key=nat)
        rs = [r for r in rs if r["task"] == tasks[0]]
        hz = Counter(r["horizon"] for r in rs).most_common(1)[0][0]
        rs = [r for r in rs if r["horizon"] == hz]
        rs.sort(key=lambda r: (nat(r["arm"]), nat(r["outcome_id"]), nat(r["estimate"])))
        out.append(rs[0])
    return out


def group_of(r):
    """The pooled group of a row: one measure kind within a performance outcome, with a direction; None for the rest."""
    if r["outcome"] not in PERFORMANCE or not r["kind"] or r["dir_code"] not in ("up", "down"):
        return None
    return f"{r['outcome']}:{r['kind']}"


def pct_ci(c, d):
    return {"pct": pct_of(c["beta"], d), "pct_low": pct_of(c["ci_low"], d), "pct_high": pct_of(c["ci_high"], d)}


def influence(withv, rho, d, full):
    """Each study left out in turn: the three-level estimate without it, and Cook's distance on the full fit's model variance."""
    studies = sorted({r["study"] for r in withv})
    out = []
    for st in studies:
        rest = [r for r in withv if r["study"] != st]
        if len({r["study"] for r in rest}) < 3:
            continue
        s = summarise(rest, np.ones((len(rest), 1)), che_blocks(rest, rho), rho)
        c = s["coef"][0]
        D = (full["beta"] - c["beta"]) ** 2 / full["se_model"] ** 2 if full["se_model"] > 0 else None
        lab = next(r["label"] for r in withv if r["study"] == st)
        out.append({"study": lab or st, "title": st, "estimates": sum(r["study"] == st for r in withv), **pct_ci(c, d), "cooks_d": D})
    cut = 4 / max(1, len(studies))
    for o in out:
        o["influential"] = bool(o["cooks_d"] is not None and o["cooks_d"] > cut)
    return {"cut": cut, "studies": sorted(out, key=lambda o: -(o["cooks_d"] or 0))}


def bayes_rubin(rows, d, mu_sd=1.0, tau_scale=0.3, seed=1):
    """A Bayesian check in Meager's (2019) setting: Rubin's hierarchical model on one estimate per study, y_i ~ N(theta_i, s_i^2),
    theta_i ~ N(mu, tau^2), with weakly informative priors mu ~ N(0, mu_sd^2) and tau ~ half-normal(tau_scale) on the log-ratio
    scale, solved on a grid (no sampler needed). Returns the posterior of mu (the average effect) and tau, the posterior
    predictive for the true effect in a new study, and each study's shrunken effect; percents in the better direction."""
    y = np.array([r["y"] for r in rows]); s2 = np.array([r["var"] for r in rows])
    mus = np.linspace(-1.5, 1.5, 601); taus = np.linspace(0, 1.2, 241)
    L = np.zeros((len(taus), len(mus)))
    for i, t in enumerate(taus):
        v = s2 + t ** 2
        L[i] = -0.5 * np.sum(np.log(2 * np.pi * v)) - 0.5 * ((y[None, :] - mus[:, None]) ** 2 / v[None, :]).sum(axis=1) \
            + stats.norm.logpdf(mus, 0, mu_sd) + stats.halfnorm.logpdf(t, scale=tau_scale)
    L -= L.max(); P = np.exp(L); P /= P.sum()
    p_mu = P.sum(axis=0); p_tau = P.sum(axis=1)
    q = lambda grid, pr, qs: [float(grid[min(len(grid) - 1, int(np.searchsorted(np.cumsum(pr), qq)))]) for qq in qs]
    mu_mean = float((mus * p_mu).sum()); mu_lo, mu_med, mu_hi = q(mus, p_mu, [.025, .5, .975])
    tau_lo, tau_med, tau_hi = q(taus, p_tau, [.025, .5, .975])
    rng = np.random.default_rng(seed); idx = rng.choice(P.size, size=20000, p=P.ravel()); ti, mi = np.unravel_index(idx, P.shape)
    pred = rng.normal(mus[mi], taus[ti]); pred_lo, pred_med, pred_hi = np.percentile(pred, [2.5, 50, 97.5])
    shr = []
    for j, r in enumerate(rows):
        B = s2[j] / (s2[j] + taus[:, None] ** 2)
        e = float((P * (B * mus[None, :] + (1 - B) * y[j])).sum())
        shr.append({"study": r["label"] or r["study"], "y_pct": pct_of(float(y[j]), d), "se": math.sqrt(float(s2[j])), "shrunk_pct": pct_of(e, d)})
    return {"model": "Rubin, one estimate per study", "studies": len(rows), "prior": {"mu": f"N(0, {mu_sd}) on the log scale", "tau": f"half-normal({tau_scale})"},
            "mu_pct": pct_of(mu_mean, d), "mu_median": pct_of(mu_med, d), "mu_low": pct_of(mu_lo, d), "mu_high": pct_of(mu_hi, d), "p_better": float(p_mu[mus > 0].sum()),
            "tau": {"median": tau_med, "low": tau_lo, "high": tau_hi}, "pred_pct": pct_of(float(pred_med), d), "pred_low": pct_of(float(pred_lo), d), "pred_high": pct_of(float(pred_hi), d),
            "log": {"mu_mean": mu_mean, "mu_sd": float(np.sqrt(((mus - mu_mean) ** 2 * p_mu).sum())), "pred_mean": float(pred.mean()), "pred_sd": float(pred.std()), "direction": d},
            "shrunk": sorted(shr, key=lambda x: -abs(x["y_pct"] - x["shrunk_pct"]))}


def analyse(rows, rho, min_studies=5):
    main = [r for r in rows if r["role"] == "main" and r["full"]]
    excluded = Counter()
    by_grp = defaultdict(list)
    for r in main:
        g = group_of(r)
        if g is None:
            excluded["neutral direction" if r["outcome"] in PERFORMANCE and r["kind"] and r["dir_code"] not in ("up", "down")
                     else "measure kind not coded" if r["outcome"] in PERFORMANCE else "not a performance outcome"] += 1
            continue
        by_grp[g].append(r)
    result = {}
    for grp, rs in by_grp.items():
        outcome, kind = grp.split(":", 1)
        d = Counter(r["dir_code"] for r in rs).most_common(1)[0][0]
        against = [r for r in rs if r["dir_code"] != d]                 # a direction against its kind's: a coding slip, not pooled
        full = [r for r in rs if r["dir_code"] == d]
        withv = [r for r in full if r["var"] is not None and r["var"] > 0]
        studies = {r["study"] for r in withv}
        entry = {"outcome": outcome, "kind": kind, "label": KIND_LABEL.get(kind, kind.replace("_", " ").capitalize()), "rows_on_scale": len(full),
                 "rows_with_variance": len(withv), "studies_on_scale": len({r["study"] for r in full}), "studies_with_variance": len(studies),
                 "direction": d, "dropped_direction": len(against), "how": dict(Counter(r["how"] for r in withv)),
                 "variance_from": dict(Counter(r["var_how"] for r in withv))}
        if len(studies) < min_studies:
            entry["note"] = f"fewer than {min_studies} studies with a variance"
            result[grp] = entry
            continue
        X = np.ones((len(withv), 1))
        blocks = che_blocks(withv, rho)
        s = summarise(withv, X, blocks, rho)
        c = s["coef"][0]
        entry["overall"] = {**c, **pct_ci(c, d), "tau": math.sqrt(s["tau2"]), "omega": math.sqrt(s["omega2"]), "studies": s["G"], "estimates": s["m"], "converged": s["converged"]}
        entry["estimators"] = {"che": {**c, **pct_ci(c, d), "label": ESTIMATORS["che"]}}
        for est in ("re", "fe", "unweighted"):
            se_ = summarise(withv, X, blocks, rho, est)
            entry["estimators"][est] = {**se_["coef"][0], **pct_ci(se_["coef"][0], d), "label": ESTIMATORS[est],
                                        "heterogeneity_sd": math.sqrt(se_["omega2"]) if est == "re" else None}
        # rho sensitivity
        entry["rho_sensitivity"] = {}
        for r2 in (0.3, 0.9):
            s2 = summarise(withv, X, che_blocks(withv, r2), r2)
            entry["rho_sensitivity"][str(r2)] = {"pct": pct_of(s2["coef"][0]["beta"], d), "se_cr2": s2["coef"][0]["se_cr2"]}
        # only the variances the paper reports (not those recovered from a t, z or p)
        rep = [r for r in withv if r["var_how"] in REPORTED]
        if len({r["study"] for r in rep}) >= 3 and len(rep) < len(withv):
            sr = summarise(rep, np.ones((len(rep), 1)), che_blocks(rep, rho), rho)
            entry["reported_variance_only"] = {"studies": sr["G"], "estimates": sr["m"], **pct_ci(sr["coef"][0], d)}
        # only the reference means the record itself holds (not those the targeted pass read from the text)
        own = [r for r in withv if r["ref_from"] != "pass"]
        if len({r["study"] for r in own}) >= 3 and len(own) < len(withv):
            so = summarise(own, np.ones((len(own), 1)), che_blocks(own, rho), rho)
            entry["record_means_only"] = {"studies": so["G"], "estimates": so["m"], **pct_ci(so["coef"][0], d)}
        # by task label: labels with >= 3 studies, the rest as "other"
        lab_st = defaultdict(set)
        for r in withv:
            lab_st[r["task_label"]].add(r["study"])
        labels = sorted([k for k, v in lab_st.items() if len(v) >= 3], key=lambda k: -len(lab_st[k]))
        if labels and len(labels) + 1 < len(studies):
            keys = labels + (["other"] if any(r["task_label"] not in labels for r in withv) else [])
            Xm = np.zeros((len(withv), len(keys)))
            for j, r in enumerate(withv):
                Xm[j, keys.index(r["task_label"] if r["task_label"] in labels else "other")] = 1.0
            sm = summarise(withv, Xm, blocks, rho)
            entry["by_task"] = [{"task_label": k, "studies": len({r["study"] for r in withv if (r["task_label"] if r["task_label"] in labels else "other") == k}),
                                 "estimates": int(Xm[:, i].sum()), **sm["coef"][i], **pct_ci(sm["coef"][i], d)}
                                for i, k in enumerate(keys)]
            entry["by_task"] = [t for t in entry["by_task"] if t["studies"] >= 2]      # one study's mean has no between-study interval (and its df is undefined)
        # the Bayesian check (29 Nov 2026): Rubin's model on one estimate per study, Meager's setting
        one_rows = headline_per_study(withv)
        if len(one_rows) >= 3:
            entry["bayes"] = bayes_rubin(one_rows, d)
        # PET / PEESE, on the rows whose variance the paper reports directly: a standard error recovered from a t, z or p is
        # |effect| / z, proportional to the effect by construction, so a regression of the effect on it shows a slope that is
        # no small-study effect (30 Nov 2026)
        if len({r["study"] for r in rep}) >= min_studies:
            ses = np.array([math.sqrt(r["var"]) for r in rep]); rb = che_blocks(rep, rho)
            pet = summarise(rep, np.column_stack([np.ones(len(rep)), ses]), rb, rho)
            peese = summarise(rep, np.column_stack([np.ones(len(rep)), ses ** 2]), rb, rho)
            use = "peese" if (pet["coef"][0]["p"] is not None and pet["coef"][0]["p"] < 0.10) else "pet"
            corrected = (peese if use == "peese" else pet)["coef"][0]
            entry["pet_peese"] = {"studies": pet["G"], "estimates": pet["m"], "pet_intercept": pet["coef"][0]["beta"], "pet_intercept_pct": pct_of(pet["coef"][0]["beta"], d),
                                  "egger_slope": pet["coef"][1]["beta"], "egger_p": pet["coef"][1]["p"],
                                  "peese_intercept": peese["coef"][0]["beta"], "peese_intercept_pct": pct_of(peese["coef"][0]["beta"], d),
                                  "used": use, "corrected_pct": pct_of(corrected["beta"], d), "corrected_low": pct_of(corrected["ci_low"], d), "corrected_high": pct_of(corrected["ci_high"], d)}
        # one per study: a plain random-effects model (each study its own cluster of one)
        one = [r for r in headline_per_study(withv) if r["var"]]
        if len(one) >= 3:
            s1 = summarise(one, np.ones((len(one), 1)), che_blocks(one, rho), rho)
            c1 = s1["coef"][0]
            entry["one_per_study"] = {"studies": len(one), **pct_ci(c1, d), "tau": math.sqrt(s1["tau2"] + s1["omega2"])}   # one estimate a study: only the sum of the two components is identified
        entry["influence"] = influence(withv, rho, d, c)
        # every pooled row, for the forest plot: the estimate and its 95% interval in the better direction
        entry["rows"] = sorted(({"study": r["label"] or r["study"], "title": r["study"], "task": r["task_name"] or str(r["task"]), "measure": r["measure"],
                                 "arm": r["arm"], "vs_arm": r["vs_arm"], "horizon": r["horizon"], "estimate": r["estimate"], "how": r["how"], "var_how": r["var_how"],
                                 "headline": bool(r["headline"]), "y": r["y"], "se": math.sqrt(r["var"]),
                                 **pct_ci({"beta": r["y"], "ci_low": r["y"] - Z * math.sqrt(r["var"]), "ci_high": r["y"] + Z * math.sqrt(r["var"])}, d)}
                                for r in withv), key=lambda o: (o["study"], o["task"], o["arm"], o["estimate"]))
        result[grp] = entry
    return result, dict(excluded)


def write_check_list(folder, rows, res):
    """labeling/pooled_rows/pooled_rows.csv: every estimate the pooled models rest on, as the record holds it and as it was read,
    with what a reader should confirm in the paper. A list for human verification; nothing reads it back."""
    _, results = E.table(folder, "results")
    get = {r["i"]: r["get"] for r in results}
    rid_of = {v.get("title"): rid for rid, v in E.read(folder, "studies.json").get("studies", {}).items()}
    passed = {}
    for f in sorted((ROOT / "labeling" / "ref_means").glob("*.json")):
        o = json.loads(f.read_text(encoding="utf-8"))
        for x in o.get("outcomes") or []:
            if x.get("found") and x.get("mean") is not None:
                passed[(o.get("record"), str(x.get("task_id")), x.get("measure"))] = x
    pooled = {k for k, v in res.items() if v.get("overall")}
    keep = [r for r in rows if r["role"] == "main" and r["full"] and r["var"] and group_of(r) in pooled and r["dir_code"] == res[group_of(r)]["direction"]]
    same = Counter((r["study"], r["task"], r["arm"], r["vs_arm"], r["outcome_id"], r["horizon"]) for r in keep)
    out = []
    for r in sorted(keep, key=lambda r: (group_of(r), r["label"], r["measure"], r["arm"], r["estimate"])):
        g = get[r["i"]]
        units, over_mean = str(g("effect_units") or "").strip(), " over the reference mean" in r["how"] and not r["how"].startswith("mean difference")
        check = []
        if over_mean and not units:
            check.append("the coefficient's units are not stated: confirm it is in the outcome's units")
        if r["ref_from"] == "pass":
            check.append("the reference mean was read by the targeted pass: confirm it is the reference arm's mean of this outcome, in the same units and period")
        if r["ref_from"] == "baseline":
            check.append("the reference mean is the outcome before the treatment, not the reference arm's outcome mean")
        if "log outcome" in r["how"]:
            check.append("read as a log ratio: confirm the outcome is in logs")
        if r["var_how"] not in REPORTED:
            check.append(f"variance recovered from the {r['var_how']}")
        if same[(r["study"], r["task"], r["arm"], r["vs_arm"], r["outcome_id"], r["horizon"])] > 1:
            check.append("more than one main estimate for this arm pair and outcome: confirm which is the treatment effect")
        if abs(r["y"]) > math.log(2):
            check.append("more than a doubling or a halving")
        x = passed.get((rid_of.get(str(g("_title") or "")), str(r["task"]), r["measure"])) if r["ref_from"] == "pass" else None
        out.append({"kind": res[group_of(r)]["label"], "study": r["label"], "record": rid_of.get(str(g("_title") or "")), "estimate": r["estimate"], "task": r["task"], "arm": r["arm"],
                    "vs_arm": r["vs_arm"], "measure": r["measure"], "unit": g("measure_unit"), "effect_type": E.code(g("effect_type")), "effect_value": g("effect_value"),
                    "effect_units": g("effect_units"), "se": g("se"), "source": g("source"), "read_as": r["how"], "variance_from": r["var_how"],
                    "pct_better": round(pct_of(r["y"], r["direction"]), 1), "reference_mean_from": r["ref_from"],
                    "pass_mean": x.get("mean") if x else "", "pass_page": x.get("page") if x else "", "pass_quote": " ".join(str(x.get("quote") or "").split())[:240] if x else "",
                    "to_confirm": "; ".join(check)})
    d = ROOT / "labeling" / "pooled_rows"
    d.mkdir(exist_ok=True)
    with open(d / "pooled_rows.csv", "w", newline="", encoding="utf-8") as f:
        w = csv.DictWriter(f, fieldnames=list(out[0]) if out else ["kind"])
        w.writeheader(); w.writerows(out)
    print(f"{len(out)} pooled estimates from {len({o['record'] for o in out})} papers, {sum(1 for o in out if o['to_confirm'])} with something to confirm -> {(d / 'pooled_rows.csv').relative_to(ROOT)}")


def selftest(seed=1, reps=200, G=20, per=4, rho=0.6, tau=0.15, omega=0.10, mu=0.2):
    """Simulated data from the working model: the share of CR2 intervals that cover mu."""
    rng = np.random.default_rng(seed)
    cover = 0; dfs = []
    for _ in range(reps):
        rows = []
        for g in range(G):
            u = rng.normal(0, tau)
            sds = rng.uniform(0.05, 0.25, per)
            R = np.full((per, per), rho) + (1 - rho) * np.eye(per)
            eps = rng.multivariate_normal(np.zeros(per), np.outer(sds, sds) * R)
            for j in range(per):
                rows.append({"study": f"s{g}", "y": mu + u + rng.normal(0, omega) + eps[j], "var": float(sds[j] ** 2)})
        s = summarise(rows, np.ones((len(rows), 1)), che_blocks(rows, rho), rho)
        c = s["coef"][0]
        cover += c["ci_low"] <= mu <= c["ci_high"]; dfs.append(c["df"])
    print(f"selftest: {reps} replications, G={G}, {per} estimates per study: CR2 95% interval covers the truth in {cover / reps:.2f}; median Satterthwaite df {np.median(dfs):.1f} (G−1 = {G - 1})")


def main() -> int:
    import warnings                          # macOS Accelerate flags spurious overflow in matmul on finite inputs; the results are unaffected
    warnings.filterwarnings("ignore", message=r".*encountered in matmul", category=RuntimeWarning)
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--release")
    ap.add_argument("--rho", type=float, default=0.6)
    ap.add_argument("--selftest", action="store_true")
    a = ap.parse_args()
    if a.selftest:
        selftest(); return 0
    folder = Path(a.release) if a.release else DATA / json.loads((DATA / "config.json").read_text())["release"]
    rows = rows_of(folder)
    res, excluded = analyse(rows, a.rho)
    out = {"release": folder.name, "built_at": datetime.now(timezone.utc).isoformat(timespec="seconds"), "rho": a.rho,
           "method": "correlated-and-hierarchical effects model (REML; estimates nested in studies, sampling errors within a study correlated at rho), "
                     "cluster-robust CR2 standard errors with Satterthwaite df on the study; PET-PEESE on the same model; one-per-study sensitivity",
           "estimators": ESTIMATORS, "pooled_outcomes": list(PERFORMANCE), "not_pooled": excluded, "outcomes": res}
    (folder / "meta.json").write_text(json.dumps(out, indent=1, ensure_ascii=False), encoding="utf-8")
    write_check_list(folder, rows, res)
    for k, v in res.items():
        o = v.get("overall")
        print(f"{k}: {v['rows_on_scale']} rows on scale, {v['rows_with_variance']} with a variance from {v['studies_with_variance']} studies"
              + (f" | pooled {o['pct']:+.1f}% [{o['pct_low']:+.1f}, {o['pct_high']:+.1f}] (CR2, df {o['df']:.1f}); tau {o['tau']:.2f} omega {o['omega']:.2f}"
                 + (f" | PET-PEESE ({v['pet_peese']['used']}) {v['pet_peese']['corrected_pct']:+.1f}%, Egger p {v['pet_peese']['egger_p']:.2f}" if v.get("pet_peese") else " | no PET-PEESE")
                 + (f" | one per study {v['one_per_study']['pct']:+.1f}% [{v['one_per_study']['pct_low']:+.1f}, {v['one_per_study']['pct_high']:+.1f}]" if v.get("one_per_study") else "") if o else f" | {v.get('note')}")
              + f"\n    variance from {v['variance_from']}")
        for e_, x in (v.get("estimators") or {}).items():
            print(f"    {e_:10s} {x['pct']:+.1f}% [{x['pct_low']:+.1f}, {x['pct_high']:+.1f}] df {x['df']:.1f}")
        if v.get("reported_variance_only"):
            x = v["reported_variance_only"]; print(f"    reported variances only: {x['studies']} studies, {x['pct']:+.1f}% [{x['pct_low']:+.1f}, {x['pct_high']:+.1f}]")
        if v.get("record_means_only"):
            x = v["record_means_only"]; print(f"    the record's reference means only: {x['studies']} studies, {x['pct']:+.1f}% [{x['pct_low']:+.1f}, {x['pct_high']:+.1f}]")
        for x in (v.get("influence") or {}).get("studies", [])[:3]:
            print(f"    without {x['study']}: {x['pct']:+.1f}% [{x['pct_low']:+.1f}, {x['pct_high']:+.1f}], Cook's D {x['cooks_d']:.2f}{' (influential)' if x['influential'] else ''}")
        for t in v.get("by_task") or []:
            print(f"    {t['task_label']}: {t['studies']} studies, {t['estimates']} estimates, {t['pct']:+.1f}% [{t['pct_low']:+.1f}, {t['pct_high']:+.1f}]")
        if v.get("bayes"):
            b = v["bayes"]
            print(f"    Bayesian (Rubin, {b['studies']} studies): mu {b['mu_pct']:+.1f}% [{b['mu_low']:+.1f}, {b['mu_high']:+.1f}], P(better) {b['p_better']:.2f}, tau {b['tau']['median']:.2f} [{b['tau']['low']:.2f}, {b['tau']['high']:.2f}], a new study {b['pred_pct']:+.1f}% [{b['pred_low']:+.1f}, {b['pred_high']:+.1f}]")
    print(f"not pooled: {excluded}")
    print(f"-> {folder / 'meta.json'}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
