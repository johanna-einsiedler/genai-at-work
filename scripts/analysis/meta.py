#!/usr/bin/env python3
"""Pooled estimates over a release, with the dependence between a study's estimates modelled.

    python3 -m scripts.analysis.meta [--release DIR] [--rho 0.6] [--selftest]

For each kind of outcome with enough studies, every contrast row that the dashboard's ladder puts on
the ratio scale (js/derive.js: percent changes, mean differences over the reference mean, ratios, the
two arms' means) becomes a log response ratio y = s · ln(AI/reference), with s = −1 where lower is
better, so that positive always means the AI arm did better, and a sampling variance from the row's
standard error, confidence interval, or the two arms' SDs and n. Rows without any of these are counted
but left out of the weighted models.

The working model is the correlated-and-hierarchical effects model (Pustejovsky & Tipton 2022): a
three-level random-effects model with estimates nested in studies (Van den Noortgate et al. 2013;
Cheung 2014) whose sampling errors within a study share a correlation rho (0.6 by default, 0.3 and 0.9
as sensitivity), fitted by REML. Standard errors are cluster-robust on the study with the CR2
small-sample adjustment and Satterthwaite degrees of freedom (Hedges, Tipton & Johnson 2010; Tipton 2015;
Pustejovsky & Tipton 2018), computed here in NumPy from the working model's covariance (the same
definitions clubSandwich implements). Publication bias: PET and PEESE (Stanley & Doucouliagos 2014)
on the same working model, with the Egger test from the PET slope. Sensitivity: one estimate per study
(the dashboard's headline rule, first task), a plain random-effects model.

Writes dashboard/data/<release>/meta.json. --selftest simulates data with known parameters and prints
the coverage of the robust intervals.
"""
import argparse
import json
import math
import sys
from collections import Counter, defaultdict
from datetime import datetime, timezone
from pathlib import Path

import numpy as np
from scipy import optimize, stats

if __package__ in (None, ""):
    sys.path.insert(0, str(Path(__file__).resolve().parents[2]))
    __package__ = "scripts.analysis"

from ..dashboard.check import FULL, NOT_RATIO, ai_alone_keys, code, num, role_of, table  # noqa: E402

ROOT = Path(__file__).resolve().parents[2]
DATA = ROOT / "dashboard" / "data"
Z = 1.959964


# ------------------------------------------------------------------ the rows: log response ratios with a variance
def headline_sidecar(folder):
    """{title: (headline estimate ids, excluded component ids)} from the release's headlines.json (scripts/extraction/headlines.py)."""
    f = Path(folder) / "headlines.json"
    if not f.exists():
        return {}
    heads = json.loads(f.read_text(encoding="utf-8")).get("papers", {})
    studies = json.loads((Path(folder) / "studies.json").read_text(encoding="utf-8")).get("studies", {}) if (Path(folder) / "studies.json").exists() else {}
    return {studies[rid]["title"]: (set(h.get("headlines") or []), set(h.get("excluded") or [])) for rid, h in heads.items() if rid in studies}


def rows_of(folder):
    _, results = table(folder, "results")
    alone = ai_alone_keys(folder)                               # no person did the work on one side: outside the analysis (the user, 20 Nov 2026)
    results = [r for r in results if (r["rec"], r["get"]("arm")) not in alone and (r["rec"], r["get"]("vs_arm")) not in alone]
    sidecar = headline_sidecar(folder)
    key = lambda r, arm: (r["rec"], r["get"]("task_id"), arm, r["get"]("outcome"), r["get"]("subgroup") or "", r["get"]("horizon") or "")
    refs = {key(r, r["get"]("arm")): r for r in results if role_of(r) == "reference"}
    out = []
    skipped = 0
    for r in results:
        role = role_of(r)
        if role == "reference":
            continue
        g = r["get"]
        if "sign unverified" in str(g("result_notes") or ""):     # the sentence contradicts the sign and no means decide: not pooled until verified
            skipped += 1
            continue
        hl = sidecar.get(str(g("_title") or ""))
        if hl and str(g("estimate") or "") in hl[1]:                # a component of a composite the unit's headline aggregates: out of the pooled models
            skipped_components = globals().setdefault("_skipped_components", [0]); skipped_components[0] += 1
            continue
        headline = (str(g("estimate") or "") in hl[0]) if hl else None
        ref = refs.get(key(r, g("vs_arm")))
        et, ev = code(g("effect_type")), num(g("effect_value"))
        mean, sd, n = num(g("mean")), num(g("sd")), num(g("n"))
        rm = num(ref["get"]("mean")) if ref else None
        rsd, rn = (num(ref["get"]("sd")), num(ref["get"]("n"))) if ref else (None, None)
        se, lo, hi = num(g("se")), num(g("ci_low")), num(g("ci_high"))
        unit, measure = str(g("measure_unit") or ""), str(g("measure") or "")
        ratio_scale = rm is not None and rm > 0 and not NOT_RATIO.search(unit) and not NOT_RATIO.search(measure)
        y = var = None
        how = ""
        if et == "percent_change" and ev is not None and ev > -100:
            rr = 1 + ev / 100
            y, how = math.log(rr), "reported percent change"
            if se is not None and se > 0:
                var = (se / 100) ** 2 / rr ** 2
            elif lo is not None and hi is not None and lo > -100 and hi > lo:
                var = ((math.log(1 + hi / 100) - math.log(1 + lo / 100)) / (2 * Z)) ** 2
        elif et == "mean_difference" and ev is not None and ratio_scale and 1 + ev / rm > 0:
            rr = 1 + ev / rm
            y, how = math.log(rr), "mean difference over the reference mean"
            if se is not None and se > 0:
                var = (se / rm) ** 2 / rr ** 2
            elif lo is not None and hi is not None and hi > lo and 1 + lo / rm > 0:
                var = ((math.log(1 + hi / rm) - math.log(1 + lo / rm)) / (2 * Z)) ** 2
        elif et == "ratio" and ev is not None and ev > 0:
            y, how = math.log(ev), "ratio"
            if se is not None and se > 0:
                var = (se / ev) ** 2
            elif lo is not None and hi is not None and lo > 0 and hi > lo:
                var = ((math.log(hi) - math.log(lo)) / (2 * Z)) ** 2
        elif mean is not None and mean > 0 and ratio_scale and et in ("", "mean_difference"):
            y, how = math.log(mean / rm), "the two arms' means"
            if sd is not None and n and rsd is not None and rn:
                var = sd ** 2 / (n * mean ** 2) + rsd ** 2 / (rn * rm ** 2)
        if y is None:
            continue
        s = -1.0 if code(g("direction")) == "down" else 1.0
        out.append({"i": r["i"], "study": str(g("_title") or r["rec"]), "label": str(g("_study") or ""), "rec": r["rec"], "task": g("task_id"), "task_label": code(g("task_label")) or "other",
                    "outcome": code(g("finding_type")) or "other", "direction": "down" if s < 0 else "up", "full": bool(FULL.match(str(g("subgroup") or ""))),
                    "role": role, "y": s * y, "var": var, "how": how, "horizon": str(g("horizon") or ""), "arm": str(g("arm") or ""), "outcome_id": str(g("outcome") or ""), "estimate": str(g("estimate") or ""),
                    "headline": headline})
    if skipped:
        print(f"{skipped} rows left out of the pooling: sign unverified")
    if globals().get("_skipped_components", [0])[0]:
        print(f"{globals()['_skipped_components'][0]} rows left out of the pooling: components of a composite measure (headlines.json)")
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


def reml_fit(y, X, blocks, start=(-4.0, -4.0)):
    """REML estimates of tau² (between studies) and omega² (within), then the GLS fit under them."""
    p = X.shape[1]

    def pieces(tau2, om2):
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

    def nll(params):
        tau2, om2 = np.exp(params)
        A, b, c, logdet, _ = pieces(tau2, om2)
        try:
            beta = np.linalg.solve(A, b)
        except np.linalg.LinAlgError:
            return 1e12
        sign, ldA = np.linalg.slogdet(A)
        rss = c - b @ beta
        return 0.5 * (logdet + ldA + rss)

    res = optimize.minimize(nll, np.array(start), method="Nelder-Mead", options={"xatol": 1e-6, "fatol": 1e-8, "maxiter": 4000})
    tau2, om2 = np.exp(res.x)
    A, b, c, logdet, inv = pieces(tau2, om2)
    M = np.linalg.inv(A)
    beta = M @ b
    return {"beta": beta, "M": M, "tau2": float(tau2), "omega2": float(om2), "inv": inv, "converged": bool(res.success)}


def sym_pow(S, power):
    """A symmetric PSD matrix to a power through its eigendecomposition (pseudo-inverse where singular)."""
    w, U = np.linalg.eigh((S + S.T) / 2)
    w = np.where(w > 1e-10 * max(1.0, w.max()), w, 0.0)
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


def summarise(rows, X, blocks, rho):
    y = np.array([r["y"] for r in rows])
    fit = reml_fit(y, X, blocks)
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
    """One row per study: the first headline unit (headlines.json: by task, arm, outcome) where the paper has one; else the
    page's rule (primary horizon, first arm, first outcome, first estimate) on the study's first task, among the main
    full-sample rows."""
    by = defaultdict(list)
    for r in rows:
        if r.get("headline") is True or (r.get("headline") is None and r["role"] == "main" and r["full"]):
            by[r["study"]].append(r)
    out = []
    nat = lambda s: [int(t) if t.isdigit() else t for t in __import__("re").split(r"(\d+)", str(s))]
    for study, rs in by.items():
        if any(r.get("headline") is True for r in rs):            # the sidecar's headlines: the first unit by task, arm, outcome
            rs.sort(key=lambda r: (nat(r["task"]), nat(r["arm"]), nat(r["outcome_id"]), nat(r["estimate"])))
            out.append(rs[0]); continue
        tasks = sorted({r["task"] for r in rs}, key=nat)
        rs = [r for r in rs if r["task"] == tasks[0]]
        hz = Counter(r["horizon"] for r in rs).most_common(1)[0][0]
        rs = [r for r in rs if r["horizon"] == hz]
        rs.sort(key=lambda r: (nat(r["arm"]), nat(r["outcome_id"]), nat(r["estimate"])))
        out.append(rs[0])
    return out


def analyse(rows, rho, min_studies=5):
    by_out = defaultdict(list)
    for r in rows:
        by_out[r["outcome"]].append(r)
    result = {}
    for outcome, rs in by_out.items():
        full = [r for r in rs if r["role"] == "main" and r["full"]]
        withv = [r for r in full if r["var"] is not None and r["var"] > 0]
        studies = {r["study"] for r in withv}
        entry = {"rows_on_scale": len(full), "rows_with_variance": len(withv), "studies_with_variance": len(studies),
                 "direction": Counter(r["direction"] for r in full).most_common(1)[0][0] if full else "up",
                 "variance_from": dict(Counter(r["how"] for r in withv))}
        if len(studies) < min_studies:
            entry["note"] = f"fewer than {min_studies} studies with a variance"
            result[outcome] = entry
            continue
        d = entry["direction"]
        X = np.ones((len(withv), 1))
        blocks = che_blocks(withv, rho)
        s = summarise(withv, X, blocks, rho)
        c = s["coef"][0]
        entry["overall"] = {**c, "pct": pct_of(c["beta"], d), "pct_low": pct_of(c["ci_low"], d), "pct_high": pct_of(c["ci_high"], d),
                            "tau": math.sqrt(s["tau2"]), "omega": math.sqrt(s["omega2"]), "studies": s["G"], "estimates": s["m"], "converged": s["converged"]}
        # rho sensitivity
        entry["rho_sensitivity"] = {}
        for r2 in (0.3, 0.9):
            s2 = summarise(withv, X, che_blocks(withv, r2), r2)
            entry["rho_sensitivity"][str(r2)] = {"pct": pct_of(s2["coef"][0]["beta"], d), "se_cr2": s2["coef"][0]["se_cr2"]}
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
                                 "estimates": int(Xm[:, i].sum()), **sm["coef"][i], "pct": pct_of(sm["coef"][i]["beta"], d), "pct_low": pct_of(sm["coef"][i]["ci_low"], d), "pct_high": pct_of(sm["coef"][i]["ci_high"], d)}
                                for i, k in enumerate(keys)]
        # PET / PEESE
        ses = np.array([math.sqrt(r["var"]) for r in withv])
        pet = summarise(withv, np.column_stack([np.ones(len(withv)), ses]), blocks, rho)
        peese = summarise(withv, np.column_stack([np.ones(len(withv)), ses ** 2]), blocks, rho)
        use = "peese" if (pet["coef"][0]["p"] is not None and pet["coef"][0]["p"] < 0.10) else "pet"
        corrected = (peese if use == "peese" else pet)["coef"][0]
        entry["pet_peese"] = {"pet_intercept": pet["coef"][0]["beta"], "pet_intercept_pct": pct_of(pet["coef"][0]["beta"], d), "egger_slope": pet["coef"][1]["beta"], "egger_p": pet["coef"][1]["p"],
                              "peese_intercept": peese["coef"][0]["beta"], "peese_intercept_pct": pct_of(peese["coef"][0]["beta"], d),
                              "used": use, "corrected_pct": pct_of(corrected["beta"], d), "corrected_low": pct_of(corrected["ci_low"], d), "corrected_high": pct_of(corrected["ci_high"], d)}
        # one per study: a plain random-effects model (each study its own cluster of one)
        one = [r for r in headline_per_study(withv) if r["var"]]
        if len(one) >= 3:
            s1 = summarise(one, np.ones((len(one), 1)), che_blocks(one, rho), rho)
            c1 = s1["coef"][0]
            entry["one_per_study"] = {"studies": len(one), "pct": pct_of(c1["beta"], d), "pct_low": pct_of(c1["ci_low"], d), "pct_high": pct_of(c1["ci_high"], d), "tau": math.sqrt(s1["tau2"])}
        result[outcome] = entry
    return result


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
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--release")
    ap.add_argument("--rho", type=float, default=0.6)
    ap.add_argument("--selftest", action="store_true")
    a = ap.parse_args()
    if a.selftest:
        selftest(); return 0
    folder = Path(a.release) if a.release else DATA / json.loads((DATA / "config.json").read_text())["release"]
    rows = rows_of(folder)
    res = analyse(rows, a.rho)
    out = {"release": folder.name, "built_at": datetime.now(timezone.utc).isoformat(timespec="seconds"), "rho": a.rho,
           "method": "correlated-and-hierarchical effects model (REML; estimates nested in studies, sampling errors within a study correlated at rho), "
                     "cluster-robust CR2 standard errors with Satterthwaite df on the study; PET-PEESE on the same model; one-per-study sensitivity",
           "outcomes": res}
    (folder / "meta.json").write_text(json.dumps(out, indent=1, ensure_ascii=False), encoding="utf-8")
    for k, v in res.items():
        o = v.get("overall")
        print(f"{k}: {v['rows_on_scale']} rows on scale, {v['rows_with_variance']} with a variance from {v['studies_with_variance']} studies"
              + (f" | pooled {o['pct']:+.1f}% [{o['pct_low']:+.1f}, {o['pct_high']:+.1f}] (CR2, df {o['df']:.1f}); tau {o['tau']:.2f} omega {o['omega']:.2f}"
                 f" | PET-PEESE ({v['pet_peese']['used']}) {v['pet_peese']['corrected_pct']:+.1f}%, Egger p {v['pet_peese']['egger_p']:.2f}"
                 + (f" | one per study {v['one_per_study']['pct']:+.1f}% [{v['one_per_study']['pct_low']:+.1f}, {v['one_per_study']['pct_high']:+.1f}]" if v.get("one_per_study") else "") if o else f" | {v.get('note')}"))
        for t in v.get("by_task") or []:
            print(f"    {t['task_label']}: {t['studies']} studies, {t['estimates']} estimates, {t['pct']:+.1f}% [{t['pct_low']:+.1f}, {t['pct_high']:+.1f}]")
    print(f"-> {folder / 'meta.json'}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
