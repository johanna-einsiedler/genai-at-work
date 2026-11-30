#!/usr/bin/env python3
"""Every number the site derives from one reported estimate, computed once.

    python3 -m scripts.dashboard.estimates [--release DIR]      # writes dashboard/data/<release>/estimates.json

The page (dashboard/js/derive.js) and the pooled model (scripts/analysis/meta.py) both read what this module computes;
neither derives a number from an estimate on its own. For every contrast row of the release's results table (a row
with a reference arm) it gives:

  role, vs, full   the row's role (main, supporting, robustness); whether it compares people with the AI against people
                   without it; whether it is for the full sample
  ref              the reference arm's mean, SD and n: from the record's reference row (marked where it is the outcome
                   before the treatment), else from the targeted pass (ref_means.json), and which
  native           the reported effect in the paper's units, signed so that positive means the AI arm did better
  sig, dir         whether the paper's test rejects at 5% (p, else the printed bound or stars, else the interval, else
                   effect / SE), and the direction: improved, worse, null (no clear effect), notest
  pct              the percent change against the reference arm in the better direction, with the interval where one
                   is reported, and how it was obtained (the ladder below)
  g                a standardised difference: reported, or Hedges' g from both arms' mean, SD and n
  y, se            the log response ratio in the better direction and its standard error, for the pooled model, with
                   where the standard error came from

The ladder to a percent change, first rule that applies: (1) a reported percent change; (2) a mean difference, regression
coefficient or difference-in-differences on the log of the outcome, which is a log ratio itself: exp(b) − 1; (3) one in
the outcome's units, over the reference arm's mean; (4) a ratio of means or rates, minus one (an odds or hazard ratio is
not one); (5) the two arms' means. Rules 3 and 5 need a ratio scale: a positive reference mean, and a unit and measure
that are not a score, scale, index or standardised quantity. A ratio must not be negative (a fall of more than 100% is a
mismatch of units, not an effect). A row whose sign the stating sentence contradicts ("sign unverified") gets no percent
and no direction. The same rule gives the log ratio y, where the ratio is positive.
"""
import argparse
import json
import math
import re
import sys
from datetime import datetime, timezone
from pathlib import Path

from scipy import stats

if __package__ in (None, ""):
    sys.path.insert(0, str(Path(__file__).resolve().parents[2]))
    __package__ = "scripts.dashboard"

from ..extraction.pass_checks import STAR_DEFAULT, STAT_RE, parse_p  # noqa: E402

ROOT = Path(__file__).resolve().parents[2]
DATA = ROOT / "dashboard" / "data"
SPLIT = ROOT / "labeling" / "split"
Z = 1.959964
A = re.I | re.A                                                 # ASCII word boundaries
# a subgroup label that names the whole sample: the listed words, or "full / whole / entire / all / overall / pooled / total"
# before what the sample is made of ("Full Panel", "All sample", "All chats"; 30 Nov 2026: 60 full-sample estimates of three
# papers had been read as subgroup rows). A qualified label ("Full sample (controlled for time)") stays a variant.
FULL = re.compile(r"^(|all|overall|pooled|total|(the )?(full|whole|entire|all|overall|pooled|total)[ -](sample|panel|data|dataset|population|participants|users|workers|chats|"
                  r"observations|respondents|firms|developers|subjects))$", re.I)
# a unit or a measure that is no ratio scale: a score, a rating, an index, a standardised quantity
NOT_RATIO = re.compile(r"scale|likert|coefficient|standardi[sz]ed|\bsds?\b|index|z-?score|correlation|slope|grade|score|rating|points?\b", A)
# what a difference (a mean difference, a regression coefficient, a difference-in-differences) is measured in
LOG_UNITS = re.compile(r"\blogs?\b|\bln\b", A)
SD_UNITS = re.compile(r"\b(sds?|standard deviations?|sd units?)\b", A)
ODDS = re.compile(r"\bodds\b|\blogit\b|\bhazard\b", A)
# an effect type that is a ratio has its null at one (an odds ratio and a rate ratio alike); a ratio of means or of rates is a
# response ratio, whatever the paper calls it
RATIO_TYPE = re.compile(r"\bratio\b|\brelative risk\b", A)
RESPONSE_RATIO = re.compile(r"^(ratio|(incidence )?rate ratio|risk ratio|relative risk|ratio of means)$", A)
DIFFERENCE = {"mean_difference": "mean difference", "regression_coefficient": "coefficient", "difference_in_differences": "difference-in-differences"}
PEOPLE = {"students", "crowdworkers_online_panel", "general_population", "professionals_in_domain", "professionals_out_of_domain", "recipients"}
NO_AI = {"no_ai_concurrent", "no_ai_prior", "no_ai_after", "placebo_tool"}
AI_VS_NO_AI = {"ai_vs_no_ai", "pre_vs_post"}
TASK_TYPES = ("single_task", "bundle", "general_work")


# ------------------------------------------------------------------ the release's tables
def table(folder, unit):
    t = json.loads((Path(folder) / "tables" / f"{unit}.json").read_text(encoding="utf-8"))
    at = {c["name"]: i for i, c in enumerate(t["columns"])}
    rows = []
    for i, w in enumerate(t["rows"]):
        rec = t["records"][w["r"]]
        rows.append({"i": i, "rec": rec["id"], "status": rec.get("status"), "get": (lambda v: (lambda n: v[at[n]] if n in at else None))(w["v"])})
    return t, rows


def num(v):
    return float(v) if isinstance(v, (int, float)) and not isinstance(v, bool) else None


def code(v):
    """An option code: the first of a list, "other: term" as the term."""
    if isinstance(v, list):
        v = v[0] if v else None
    return re.sub(r"^other:\s*", "", str(v)).strip() if v not in (None, "") else ""


def norm_s(x):
    return " ".join(str("" if x is None else x).split()).strip().lower()


def read(folder, name):
    f = Path(folder) / name
    return json.loads(f.read_text(encoding="utf-8")) if f.exists() else {}


# ------------------------------------------------------------------ which rows are compared with which
def role_of(r):
    """A reference row has no reference arm of its own; the rest are main where the record says so, else by their note."""
    if r["get"]("vs_arm") in (None, ""):
        return "reference"
    if r["get"]("is_main") is True:
        return "main"
    m = re.match(r"^(?:\[runs:.*?\]\s*)?(main|supporting|robustness)\b", str(r["get"]("result_notes") or ""), re.I | re.S)
    return m.group(1).lower() if m else "supporting"


def ai_alone_keys(folder):
    """{(record, arm)} of the arms in which no person did the work: the participant type or the control type is ai_alone, or the
    AI's role is ai_only and the participant type is none of the coded kinds of people (blank, not applicable, or a free-text
    entry such as "prediction market questions"). A row with such an arm on either side is outside the analysis (the user,
    20 Nov 2026); the second clause since 30 Nov 2026."""
    _, arms = table(folder, "arms")
    def alone(g):
        pop = code(g("sample_population_type"))
        return pop == "ai_alone" or code(g("control_type")) == "ai_alone" or (code(g("ai_role")) == "ai_only" and pop not in PEOPLE)
    return {(a["rec"], a["get"]("arm_id")) for a in arms if alone(a["get"])}


def no_ai_arms(folder):
    _, arms = table(folder, "arms")
    return {(a["rec"], a["get"]("arm_id")) for a in arms if code(a["get"]("control_type")) in NO_AI}


def is_ai_vs_no_ai(r, no_ai):
    """People with the AI against people without it (the user, 25 Nov 2026): the contrast ai_vs_no_ai, or pre_vs_post (the same
    people before they had the AI), or an interaction whose reference arm is a no-AI arm."""
    ct = code(r["get"]("contrast_type"))
    return ct in AI_VS_NO_AI or (ct == "interaction" and (r["rec"], r["get"]("vs_arm")) in no_ai)


# ------------------------------------------------------------------ the sidecars a row is joined to
def headline_sidecar(folder):
    """{title: (headline estimate ids, the ids of components a composite headline aggregates)} from headlines.json."""
    heads = read(folder, "headlines.json").get("papers", {})
    studies = read(folder, "studies.json").get("studies", {})
    return {studies[rid]["title"]: (set(h.get("headlines") or []), set(h.get("excluded") or [])) for rid, h in heads.items() if rid in studies}


def ref_means_sidecar(folder):
    """{(title, task, reference arm, measure, subgroup, horizon): {mean, sd, n}} from the release's ref_means.json: the reference
    means the targeted pass read from the paper's text, each with its quote found on the page (scripts/dashboard/ref_means.py)."""
    out = {}
    for k, v in (read(folder, "ref_means.json").get("means") or {}).items():
        if v.get("mean") is not None:
            out[k] = v
    return out


def printed_tests(folder):
    """{(title, estimate id): |t| or |z| as pass 3 transcribed it} from labeling/split/<rid>/estimates.json (the release rows do not
    carry the statistic). F and chi-squared are not tests of one contrast and are left out."""
    out = {}
    for rid, st in read(folder, "studies.json").get("studies", {}).items():
        f = SPLIT / rid / "estimates.json"
        if not f.exists():
            continue
        for e in json.loads(f.read_text(encoding="utf-8")).get("estimates") or []:
            m = STAT_RE.match(str(e.get("statistic") or "").replace("−", "-").replace("–", "-"))
            if m and (m.group(1) or "t").lower()[0] in "tz":
                try:
                    out[(st.get("title"), str(e.get("estimate_id")))] = abs(float(m.group(2).replace("−", "-")))
                except ValueError:
                    pass
    return out


def task_types(folder):
    """{(title, task id): (entry type, task label)} from task_types.json, and the titles of the papers the analysis leaves out
    (exclusions.json: other reports of an included study, papers excluded on review, the automatic filter's)."""
    tt, ex = read(folder, "task_types.json"), read(folder, "exclusions.json")
    rid_of = {v.get("title"): rid for rid, v in read(folder, "studies.json").get("studies", {}).items()}
    types = set(tt.get("task_types") or TASK_TYPES)
    tasks = {}
    for title, rid in rid_of.items():
        for k, t in (tt.get("tasks") or {}).items():
            if k.startswith(f"{rid}|") and t.get("entry_type"):
                tasks[(title, k.split("|", 1)[1])] = (t["entry_type"], t.get("task_label"))
    gone = {v.get("title") for d in ("dropped", "auto") for v in (ex.get(d) or {}).values()}
    return tasks, types, gone


# ------------------------------------------------------------------ the test a row reports
def significant(g, zero, ev, lo, hi, se):
    """True when the paper's test rejects at 5%, False when it does not, None when the row carries no test. In order: the
    p-value; the p as printed (a bound, stars, n.s.); the confidence interval against the null; |effect / SE| >= 1.96."""
    pv = num(g("p_value"))
    if pv is not None:
        return pv < 0.05
    sig = None
    pr = str(g("p_reported") or "").replace("∗", "*").strip()
    if pr:
        if re.search(r"n\.?\s*s\.?|not\s+sig|>\s*0?\.05|>\s*0?\.[1-9]", pr, re.I):
            sig = False
        elif re.search(r"<\s*0?\.0[0-5]|<\s*\.0[0-5]|\*{2,3}", pr):
            sig = True
        else:
            m = re.search(r"([0-9]*\.[0-9]+)", pr)
            if m:
                sig = float(m.group(1)) < 0.05
    if sig is None and lo is not None and hi is not None:
        sig = lo > zero or hi < zero
    if sig is None and ev is not None and se is not None and se > 0:
        sig = abs((ev - zero) / se) >= 1.96
    return sig


def p_of(p_value, p_reported):
    """(p, exact) for the variance of a row that prints no standard error: the exact p-value, else the bound or the stars as
    printed (stars at the usual, loosest convention); None when nothing usable is printed. A p printed as 0 is a bound at 0.0005."""
    if isinstance(p_value, (int, float)) and not isinstance(p_value, bool):
        return ((0.0005, False) if p_value <= 0 else (float(p_value), True)) if p_value < 1 else None
    s = str(p_reported or "").replace("∗", "*").replace("p<", "<").strip()
    if not s:
        return None
    if s in ("†", "+"):
        return (0.10, False)
    stars = re.search(r"(\*{1,3})\s*$", s)
    got = parse_p(re.sub(r"\*+\s*$", "", s).strip() or stars.group(1)) if stars and len(s) > len(stars.group(1)) else parse_p(s)
    if got is None and stars:
        got = ("stars", len(stars.group(1)))
    if not got:
        return None
    kind, v = got
    if kind == "stars":
        return (STAR_DEFAULT.get(v), False)
    if kind == "lt" and v and 0 < v < 1:
        return (v, False)
    if kind == "eq" and v is not None:
        return ((0.0005, False) if v <= 0 else (v, True)) if v < 1 else None
    return None


def hedges_g(m1, m2, s1, s2, n1, n2):
    """Hedges' g from two arms' mean, SD and n, with the small-sample correction, and its 95% interval."""
    if any(x is None for x in (m1, m2, s1, s2, n1, n2)) or n1 < 2 or n2 < 2:
        return None
    df = n1 + n2 - 2
    sp = math.sqrt(((n1 - 1) * s1 * s1 + (n2 - 1) * s2 * s2) / df)
    if not sp > 0:
        return None
    j = 1 - 3 / (4 * df - 1)
    g = j * (m1 - m2) / sp
    se = math.sqrt((n1 + n2) / (n1 * n2) + g * g / (2 * (n1 + n2)))
    return {"v": g, "lo": g - Z * se, "hi": g + Z * se}


# ------------------------------------------------------------------ one estimate
def difference_scale(eff_units, unit):
    """What a difference is measured in, from the units the record gives the effect (else the outcome): "log" (a difference of
    logs), "sd" (standard deviations), "odds" (log odds, a hazard) or "units" (the outcome's own)."""
    eu = eff_units.strip()
    if ODDS.search(eu) or ODDS.search(unit):
        return "odds"
    if SD_UNITS.search(eu):
        return "sd"
    if LOG_UNITS.search(eu) or (not eu and LOG_UNITS.search(unit)):
        return "log"
    return "units"


def derive(g, ref, side, test):
    """Everything derived from one contrast row. g: the row's getter; ref: the record's reference row (or None); side: the
    targeted pass's reference mean for this row (or None); test: the printed |t| or |z| (or None)."""
    direction = code(g("direction"))
    sign = -1.0 if direction == "down" else 1.0
    et, ev = code(g("effect_type")), num(g("effect_value"))
    lo, hi, se = num(g("ci_low")), num(g("ci_high")), num(g("se"))
    mean, sd, n = num(g("mean")), num(g("sd")), num(g("n"))
    rm, rsd, rn = (num(ref["get"]("mean")), num(ref["get"]("sd")), num(ref["get"]("n"))) if ref else (None, None, None)
    ref_from = "record" if rm is not None else ""
    if rm is not None and re.search(r"measured before the treatment", str(ref["get"]("result_notes") or ""), re.I):
        ref_from = "baseline"                                           # the record's mean is the outcome before the treatment
    if rm is None and side:
        rm, rsd, rn, ref_from = float(side["mean"]), num(side.get("sd")), num(side.get("n")), "pass"
    unit, measure, eff_units = str(g("measure_unit") or ""), str(g("measure") or ""), str(g("effect_units") or "")
    countable = not NOT_RATIO.search(LOG_UNITS.sub(" ", unit)) and not NOT_RATIO.search(LOG_UNITS.sub(" ", measure))
    ratio_scale = rm is not None and rm > 0 and countable and not LOG_UNITS.search(unit) and not LOG_UNITS.search(measure)
    notes = str(g("result_notes") or "")
    sign_ok = not re.search(r"sign unverified", notes, re.I)
    # a coefficient per unit of use, or an interaction term, is not the contrast of the two arms: no percent change
    scale = difference_scale(eff_units, unit) if et in DIFFERENCE and not re.search(r"regressor: (use intensity|interaction|other)", notes) else None
    is_ratio = bool(RATIO_TYPE.search(et))
    if is_ratio and ev is not None and ev < 0 and re.search(r"sign reversed", str(g("result_notes") or ""), re.I):
        # the paper reports the effect of losing the AI, and the record turned the printed ratio round by negating it (records
        # built before 30 Nov 2026; scripts/extraction/split.py now takes the reciprocal): the effect of having the AI is the
        # reciprocal of the printed ratio, its interval likewise, its standard error by the delta method
        printed = -ev
        ev, se = 1 / printed, (se / printed ** 2 if se is not None else None)
        lo, hi = (1 / -lo if lo is not None and lo < 0 else None), (1 / -hi if hi is not None and hi < 0 else None)
    response_ratio = bool(RESPONSE_RATIO.match(et)) and not (ODDS.search(eff_units) or ODDS.search(unit))
    zero = 1.0 if is_ratio else 0.0
    out = {"ref_from": ref_from, "ref_mean": rm}

    # the reported effect in the paper's units, in the better direction, and what the paper's test says about it
    raw = (ev - zero) if ev is not None else (mean - rm) if mean is not None and rm is not None else None
    if sign_ok and raw is not None:
        better = raw * sign
        sig = significant(g, zero, ev, lo, hi, se)
        out["native"], out["sig"] = better, sig
        out["dir"] = "null" if better == 0 or sig is False else ("improved" if better > 0 else "worse") if sig is True else "notest"

    # the ladder: the percent change against the reference arm (v, lo, hi), the response ratio rr it stands for, the effect b on
    # the scale its standard error is on, and var_of, which turns that standard error into the variance of ln(rr)
    pct = rr = b = var_of = None
    how = via = ""
    passed = " (read from the paper's text by the targeted pass)" if ref_from == "pass" else " (the outcome before the treatment)" if ref_from == "baseline" else ""
    cols, ref_cols = ["effect_value", "ci_low", "ci_high"], None
    at = lambda f, x: None if x is None else f(x)
    if et == "percent_change" and ev is not None and sign_ok and ev >= -100:
        via, how, rr = "percent", "reported as a percent change", 1 + ev / 100
        pct = (ev, lo, hi)
        b, var_of = ev, (lambda s_: (s_ / 100) ** 2 / rr ** 2)
    elif scale == "log" and ev is not None and sign_ok and countable:
        via, how, rr = "log", f"{DIFFERENCE[et]} on the log of the outcome: exp(b) − 1", math.exp(ev)
        pct = tuple(at(lambda x: (math.exp(x) - 1) * 100, x) for x in (ev, lo, hi))
        b, var_of = ev, (lambda s_: s_ ** 2)
    elif scale == "units" and ev is not None and sign_ok and ratio_scale and 1 + ev / rm >= 0:
        f = 100 / rm
        via, how, rr = ("difference" if et == "mean_difference" else "coefficient" if et == "regression_coefficient" else "did"), f"{DIFFERENCE[et]} ÷ the reference arm's mean{passed}", 1 + ev / rm
        pct = (ev * f, at(lambda x: x * f, lo), at(lambda x: x * f, hi))
        b, var_of, ref_cols = ev, (lambda s_: (s_ / rm) ** 2 / rr ** 2), ([] if ref_from == "pass" else ["mean"])
    elif response_ratio and ev is not None and sign_ok and ev >= 0:
        via, how, rr = "ratio", "ratio − 1", ev
        pct = tuple(at(lambda x: (x - 1) * 100, x) for x in (ev, lo, hi))
        b, var_of = (math.log(ev) if ev > 0 else None), (lambda s_: s_ ** 2)        # a ratio's test is on its log
    elif mean is not None and ratio_scale and et in ("", "mean_difference"):
        via, rr = "means", mean / rm
        how = "the two arms' means (the reference mean read from the paper's text by the targeted pass)" if ref_from == "pass" else "the two arms' means"
        pct = ((mean - rm) / rm * 100, None, None)
        b, var_of, cols, ref_cols = mean - rm, (lambda s_: (s_ / rm) ** 2 / rr ** 2), ["mean"], ([] if ref_from == "pass" else ["mean"])
    if pct:
        out["pct"] = {"v": pct[0], "lo": pct[1], "hi": pct[2], "how": how, "cols": cols, "ref_cols": ref_cols, "via": via}

    # a standardised difference: reported; Hedges' g from both arms' mean, SD and n; a regression coefficient in SD units
    hg = hedges_g(mean, rm, sd, rsd, n, rn)
    if et == "standardized_difference" and ev is not None and sign_ok:
        out["g"] = {"v": ev, "lo": lo, "hi": hi, "how": "reported as a standardised difference", "cols": ["effect_value", "ci_low", "ci_high"]}
    elif hg:
        out["g"] = {**hg, "how": "Hedges' g from the two arms' mean, SD and n", "cols": ["mean", "sd", "n"], "ref_cols": ["mean", "sd", "n"]}
    elif et == "regression_coefficient" and scale == "sd" and ev is not None and sign_ok:
        out["g"] = {"v": ev, "lo": lo, "hi": hi, "how": "regression coefficient in SD units", "cols": ["effect_value", "ci_low", "ci_high"]}
    for k in ("pct", "g"):                                               # positive = the AI arm did better
        x = out.get(k)
        if not x:
            continue
        x["raw"] = x["v"]
        x["v"] = x["v"] * sign
        if sign < 0:
            x["lo"], x["hi"] = at(lambda v: -v, x["hi"]), at(lambda v: -v, x["lo"])
        x["flipped"] = sign < 0

    # the log response ratio and its variance, for the pooled model: where the ratio is positive
    if rr is not None and rr > 0 and (sign_ok or via == "means"):
        var, var_how = None, ""
        ci = None                                                        # the interval's ends as ratios
        if lo is not None and hi is not None and hi > lo and via != "means":
            ci = (1 + lo / 100, 1 + hi / 100) if via == "percent" else (math.exp(lo), math.exp(hi)) if via == "log" else (lo, hi) if via == "ratio" else (1 + lo / rm, 1 + hi / rm)
        if via == "means":
            if sd is not None and n and rsd is not None and rn and mean > 0:
                var, var_how = sd ** 2 / (n * mean ** 2) + rsd ** 2 / (rn * rm ** 2), "arms' SD and n"
        elif se is not None and se > 0:
            var, var_how = ((se / ev) ** 2 if via == "ratio" else var_of(se)), "standard error"
        elif ci and ci[0] > 0:
            var, var_how = ((math.log(ci[1]) - math.log(ci[0])) / (2 * Z)) ** 2, "confidence interval"
        if var is None and b:
            # no standard error, interval or SDs: the test the paper prints (22 Nov 2026). The t or z statistic; else the p-value,
            # a bound or stars taken at the bound, which gives the largest standard error the print allows. Normal quantiles.
            pp = p_of(g("p_value"), g("p_reported"))
            if test and test >= 0.05:
                var, var_how = var_of(abs(b) / test), "t or z statistic"
            elif pp and pp[0] and 0 < pp[0] < 0.999:
                var, var_how = var_of(abs(b) / float(stats.norm.isf(pp[0] / 2))), ("exact p-value" if pp[1] else "p-value bound")
        pooled_how = {"percent": "reported percent change", "log": f"{DIFFERENCE.get(et, '')} on the log outcome", "difference": "mean difference over the reference mean",
                      "coefficient": "coefficient over the reference mean", "did": "difference-in-differences over the reference mean", "ratio": "ratio", "means": "the two arms' means"}[via]
        out.update({"y": sign * math.log(rr), "var": var, "how": pooled_how + (" (targeted pass)" if ref_from == "pass" and via in ("difference", "coefficient", "did") else ""),
                    "var_how": var_how})
    return out


def rows(folder):
    """Every contrast row of the release with what derive() gives it and the fields the figures group by."""
    folder = Path(folder)
    _, results = table(folder, "results")
    alone, no_ai = ai_alone_keys(folder), no_ai_arms(folder)
    heads, side, tests = headline_sidecar(folder), ref_means_sidecar(folder), printed_tests(folder)
    tasks, types, gone = task_types(folder)
    # one trial reported twice (exclusions.json same_trial): the member report counts under the primary's title, as on the page
    trial = {v.get("title"): v.get("primary_title") for v in (read(folder, "exclusions.json").get("same_trial") or {}).values() if v.get("title") and v.get("primary_title")}
    label_of = {}
    for r in results:
        label_of.setdefault(str(r["get"]("_title") or ""), str(r["get"]("_study") or ""))
    key = lambda r, arm: (r["rec"], r["get"]("task_id"), arm, r["get"]("outcome"), r["get"]("subgroup") or "", r["get"]("horizon") or "")
    refs = {key(r, r["get"]("arm")): r for r in results if role_of(r) == "reference"}
    out = []
    for r in results:
        role = role_of(r)
        if role == "reference":
            continue
        g = r["get"]
        title, est = str(g("_title") or ""), str(g("estimate") or "")
        s = side.get("|".join([title, str(g("task_id") or ""), str(g("vs_arm") or ""), norm_s(g("measure")), norm_s(g("subgroup") or "full sample"), norm_s(g("horizon"))]))
        d = derive(g, refs.get(key(r, g("vs_arm"))), s, tests.get((title, est)))
        hl = heads.get(title)
        t = tasks.get((title, str(g("task_id") or "")))
        d.update({
            "i": r["i"], "rec": r["rec"], "title": title, "label": str(g("_study") or ""), "estimate": est, "role": role,
            "trial": trial.get(title, title), "trial_label": label_of.get(trial.get(title, title), str(g("_study") or "")),
            "ai_alone": (r["rec"], g("arm")) in alone or (r["rec"], g("vs_arm")) in alone, "vs": is_ai_vs_no_ai(r, no_ai),
            "full": bool(FULL.match(str(g("subgroup") or "").strip())),
            "headline": (est in hl[0]) if hl else None, "component": bool(hl and est in hl[1]),
            "dropped": title in gone, "entry_type": t[0] if t else None, "is_task": (t[0] in types) if t else True,
            "task": g("task_id"), "task_name": str(g("task_name") or ""),
            "task_label": (t[1] or (t[0] if t[0] in ("bundle", "general_work") else "other")) if t and t[0] in types else (code(g("task_label")) or "other"),
            "outcome": code(g("finding_type")) or "other", "kind": code(g("measure_kind")), "dir_code": code(g("direction")),
            "horizon": str(g("horizon") or ""), "arm": str(g("arm") or ""), "vs_arm": str(g("vs_arm") or ""), "measure": str(g("measure") or ""),
            "outcome_id": str(g("outcome") or ""), "sign_unverified": bool(re.search(r"sign unverified", str(g("result_notes") or ""), re.I)),
        })
        out.append(d)
    return out


PAGE_KEYS = ("role", "vs", "full", "sign_unverified", "ref_from", "ref_mean", "native", "sig", "dir", "pct", "g")


def main() -> int:
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--release")
    a = ap.parse_args()
    folder = Path(a.release) if a.release else DATA / json.loads((DATA / "config.json").read_text())["release"]
    rs = rows(folder)
    page = {}
    for d in rs:
        o = {k: d[k] for k in PAGE_KEYS if d.get(k) is not None and d[k] != "" and not (d[k] is False and k != "sig")}
        for k in ("pct", "g"):
            if k in o:
                o[k] = {a_: b for a_, b in o[k].items() if b is not None and a_ != "via"}
        page[str(d["i"])] = o
    out = {"release": folder.name, "built_at": datetime.now(timezone.utc).isoformat(timespec="seconds"),
           "note": "rows: one object per contrast row of tables/results.json, keyed by the row's index; ai_alone_arms: the record|arm of the arms in which no person did the work. Computed by scripts/dashboard/estimates.py and read by js/derive.js",
           "ai_alone_arms": sorted(f"{rec}|{arm}" for rec, arm in ai_alone_keys(folder)), "rows": page}
    (folder / "estimates.json").write_text(json.dumps(out, ensure_ascii=False, separators=(",", ":")), encoding="utf-8")
    n = lambda k: sum(1 for d in rs if d.get(k) is not None)
    print(f"{len(rs)} contrast rows: {n('pct')} with a percent change, {n('g')} with a standardised difference, {n('dir')} with a direction, "
          f"{n('y')} with a log ratio ({sum(1 for d in rs if d.get('var'))} with a variance) -> {folder / 'estimates.json'} ({(folder / 'estimates.json').stat().st_size // 1024} KB)")
    return 0


if __name__ == "__main__":
    sys.exit(main())
