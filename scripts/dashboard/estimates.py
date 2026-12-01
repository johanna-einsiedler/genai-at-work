#!/usr/bin/env python3
"""Every number the site derives from one reported estimate, computed once.

    python3 -m scripts.dashboard.estimates [--release DIR]      # writes dashboard/data/<release>/estimates.json

The page (dashboard/js/derive.js) and the pooled model (scripts/analysis/meta.py) both read what this module computes;
neither derives a number from an estimate on its own. For every contrast row of the release's results table (a row
with a reference arm) it gives:

  role, vs, full   the row's role (main, supporting, robustness); whether it compares people with the AI against people
                   without it (the contrast's code, and the row's own arm had the AI); whether it is for the full sample
  neutral          the outcome has no better direction: its numbers are as printed, it has no direction, and the
                   figures of better and worse leave it out
  ref              the reference arm's mean, SD and n: from the record's reference row (marked where it is the outcome
                   before the treatment), else from the targeted pass (ref_means.json), and which
  native           the reported effect in the paper's units, signed so that positive means the AI arm did better
  sig, dir         whether the paper's test rejects at 5% (p, else the printed bound or stars, else the interval, else
                   effect / SE), and the direction: improved, worse, null (no clear effect), notest; none for a
                   neutral outcome, an interaction term, or an effect size without a sign and without both means
  pct              the percent change against the reference arm in the better direction, with the interval where one
                   is reported, and how it was obtained (the ladder below)
  g                a standardised difference: reported, or Hedges' g from both arms' mean, SD and n
  y, se            the log response ratio in the better direction and its standard error, for the pooled model, with
                   where the standard error came from

The ladder to a percent change, first rule that applies: (1) a reported percent change; (2) a mean difference, regression
coefficient or difference-in-differences on the log of the outcome, which is a log ratio itself: exp(b) − 1; (3) one in
the outcome's units, over the reference arm's mean; (4) a ratio of means or rates, minus one (an odds or hazard ratio is
not one); (5) the two arms' means, whatever effect size the paper gives beside them (not for an adjusted estimate that
the earlier rules could not use). Rules 3 and 5 need a ratio scale: a positive reference mean, and a unit and measure
that are not a score, rating, scale, index, time of day or standardised quantity. A ratio must not be negative (a fall of
more than 100% is a mismatch of units, not an effect). A coefficient of a count model, or on the inverse hyperbolic sine
of the outcome, goes down rule 2; a logit or probit coefficient down none. A row whose sign the stating sentence
contradicts ("sign unverified"), or whose adjusted coefficient or ratio contradicts the two arms' means, gets no percent
and no direction. The same rule gives the log ratio y, where the ratio is positive.

Before the ladder the effect is held against the two arms' means where the record has both (derive): sign, scale, and
the side of an effect size that has no sign.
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
from ..extraction.taxonomy import ai_alone_codes as AI_ALONE  # noqa: E402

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
# (whole words since 30 Nov 2026: "rating" stood in "generating"; a share's "percentage points" is taken out before the test,
# since the points of a share are on a ratio scale)
NOT_RATIO = re.compile(r"\bscales?\b|\blikert\b|\bcoefficients?\b|standardi[sz]ed|\bsds?\b|\bind(ex|ices)\b|z-?scores?\b|\bcorrelations?\b|\bslopes?\b|\bgrades?\b|"
                       r"\bscores?\b|\bratings?\b|\bpoints?\b", A)
SHARE_POINTS = re.compile(r"percentage[- ]points?|\bpp\b|\bp\.p\.", A)
# a time of day (the hour of a day's first activity) is no ratio scale either
CLOCK = re.compile(r"\b(first|last) activity\b|time of (the )?day|hour of (the )?day|o'?clock|\bclock time\b", A)
# what a difference (a mean difference, a regression coefficient, a difference-in-differences) is measured in
LOG_UNITS = re.compile(r"\blogs?\b|\bln\b", A)
SD_UNITS = re.compile(r"\b(sds?|standard deviations?|sd units?)\b", A)
ODDS = re.compile(r"\bodds\b|\blogit\b|\bhazard\b", A)
# an effect type that is a ratio has its null at one (an odds ratio and a rate ratio alike); a ratio of means or of rates is a
# response ratio, whatever the paper calls it
RATIO_TYPE = re.compile(r"\bratio\b|\brelative risk\b", A)
RESPONSE_RATIO = re.compile(r"^(ratio|(incidence )?rate ratio|risk ratio|relative risk|ratio of means)$", A)
DIFFERENCE = {"mean_difference": "mean difference", "regression_coefficient": "coefficient", "difference_in_differences": "difference-in-differences"}
# an effect size that has no sign (η², an F or χ² statistic, a p-value given as the effect, r from a rank test printed as a
# magnitude): which arm did better is read from the two arms' means, never from the value
UNSIGNED = re.compile(r"\beta\b|η|\bf[- ]?(statistic|test|value)\b|^p-?value|\bchi\b|χ|\br effect size\b|cram[eé]r|omega squared", re.I)
# a relative change printed as a proportion (−0.10 for ten percent less)
PROPORTIONAL = re.compile(r"^(relative )?proportional change$|^relative (proportional )?change$", A)
# what the specification says of the model, where the units do not: a count model's coefficient is a difference of logs, a
# logit's or probit's is on the index and gives no percent; an inverse hyperbolic sine is read as a log
COUNT_MODEL = re.compile(r"\b(poisson|negative[- ]binomial|ppml)\b", A)
INDEX_MODEL = re.compile(r"\b(logit|logistic|probit)\b", A)
ASINH = re.compile(r"\basinh\b|\barcsinh\b|inverse hyperbolic sine|\bihs\b", A)
# effects that are not the raw difference of the two arms, so that the arms' means cannot stand in for them
ADJUSTED = {"regression_coefficient", "difference_in_differences", "interaction", "trend_change", "percent_change"}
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
        return AI_ALONE(pop, code(g("control_type")), code(g("ai_role")))      # the one rule, scripts/extraction/taxonomy.ai_alone_codes
    return {(a["rec"], a["get"]("arm_id")) for a in arms if alone(a["get"])}


def no_ai_arms(folder):
    _, arms = table(folder, "arms")
    return {(a["rec"], a["get"]("arm_id")) for a in arms if code(a["get"]("control_type")) in NO_AI}


def no_role_arms(folder):
    """{(record, arm)} of the arms whose AI role is none: nobody in them had the AI."""
    _, arms = table(folder, "arms")
    return {(a["rec"], a["get"]("arm_id")) for a in arms if code(a["get"]("ai_role")) == "none"}


def is_ai_vs_no_ai(r, no_ai, without=frozenset()):
    """People with the AI against people without it (the user, 25 Nov 2026): the contrast ai_vs_no_ai, or pre_vs_post (the same
    people before they had the AI), or an interaction whose reference arm is a no-AI arm. And the arm compared must have had
    the AI: a contrast coded ai_vs_no_ai whose own arm is a no-AI arm or has no AI role (teams without AI against individuals
    without AI; a control group after against before) is not an effect of the AI. Until 30 Nov 2026 the contrast code alone
    decided, and 108 such rows of 12 studies counted (the review of this file)."""
    ct = code(r["get"]("contrast_type"))
    arm = (r["rec"], r["get"]("arm"))
    if arm in no_ai or arm in without:
        return False
    return ct in AI_VS_NO_AI or (ct == "interaction" and (r["rec"], r["get"]("vs_arm")) in no_ai)


NOT_THE_ARMS = {"interaction", "association", "dose", "vs_benchmark", "human_ai_vs_ai"}   # contrasts that do not set the two arms against each other


def reversed_contrast(r, no_ai, without, alone, roles, printed_sign, has_effect):
    """People without the AI set against people with it (the user, 1 Dec 2026): a ban or a withdrawal whose treated group is the
    one that lost the AI, a no-AI group compared with the AI group as the reference. The row's own arm had no AI, its reference
    arm had it, and no arm is the AI alone. It counts as an effect of the AI, read the other way round. Which way round the
    printed number is, pass 3 says (`effect_of_removal`: turned round; `effect_of_ai`: as printed); a row that gives the two
    arms' levels and no effect needs no such word. A row with an effect and no word on its sign is not counted: pass 3 leaves
    the word out where the comparison is not with a no-AI arm (the weeks after a ban was lifted).
    Returns None, "turn" or "keep"."""
    g = r["get"]
    arm, vs = (r["rec"], g("arm")), (r["rec"], g("vs_arm"))
    if not g("vs_arm") or arm in alone or vs in alone or code(g("contrast_type")) in NOT_THE_ARMS:
        return None
    if not (arm in no_ai or arm in without) or vs in no_ai or vs in without or roles.get(vs) in (None, "", "none"):
        return None
    if printed_sign == "effect_of_ai":
        return "keep"
    if printed_sign == "effect_of_removal" or not has_effect:
        return "turn"
    return None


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


def pass_codes(folder):
    """{(title, estimate id): (pass 3's code for what the effect is measured in, its code for what the printed sign means)} from
    labeling/split/<rid>/estimates.json. The release row carries the scale only as its units, and "percent" there is both a
    relative change (the code `percent`) and an outcome that is itself a percentage (the code `outcome_units`), so the code is
    read where it was written. The sign's code (`effect_of_ai`, `effect_of_removal`) says which way round a comparison with a
    no-AI arm is printed; the release rows do not carry it."""
    out = {}
    for rid, st in read(folder, "studies.json").get("studies", {}).items():
        f = SPLIT / rid / "estimates.json"
        if not f.exists():
            continue
        for e in json.loads(f.read_text(encoding="utf-8")).get("estimates") or []:
            if e.get("effect_scale") or e.get("sign_as_printed"):
                out[(st.get("title"), str(e.get("estimate_id")))] = (e.get("effect_scale"), e.get("sign_as_printed"))
    # a recorded hand correction of the sign's code (labeling/split/fixes.jsonl, a row fix that sets sign_as_printed) stands
    # in place of pass 3's
    fixes = SPLIT / "fixes.jsonl"
    titles = {rid: st.get("title") for rid, st in read(folder, "studies.json").get("studies", {}).items()}
    for line in (fixes.read_text(encoding="utf-8").splitlines() if fixes.exists() else []):
        f = json.loads(line) if line.strip() and not line.startswith("#") else {}
        word = (f.get("set") or {}).get("sign_as_printed") if f.get("kind") == "row" else None
        if word and f.get("rid") in titles:
            k = (titles[f["rid"]], str(f.get("estimate_id")))
            out[k] = ((out.get(k) or (None, None))[0], word)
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
                tasks[(title, k.split("|", 1)[1])] = (t["entry_type"], t.get("task_label"), set(t.get("counts_for") or ()))
    gone = {v.get("title") for d in ("dropped", "auto") for v in (ex.get(d) or {}).values()}
    return tasks, types, gone


# ------------------------------------------------------------------ the test a row reports
def printed_p(pr):
    """True, False or None from a p as printed: a bound, stars, a dagger, n.s., a number. A bound above 0.05 that is not at
    or above it ("p > 0.01") decides nothing; a bound below a looser level ("p < 0.10") is not significant at 5%. Until 30 Nov 2026 "n.s." was looked for inside words ("Wilcoxon signed",
    "between subjects"), "p > 0.01" read as significant, and a dagger or a plus (the 10% mark) was left to the standard
    error (the review of this file)."""
    pr = str(pr or "").replace("∗", "*").replace("−", "-").strip()
    if not pr:
        return None
    if re.search(r"(?<![a-z])n\.?\s?s\.?(?![a-z])|not\s+sig|insignificant", pr, re.I) or pr in ("†", "+", "‡", "."):
        return False
    num_ = r"(\d*[.,]\d+(?:e-?\d+)?|\d+e-\d+|0|1)"
    m = re.search(r"(<|≤|<=|>|≥|>=|=)?\s*" + num_, pr, re.I)
    if re.search(r"\*{2,3}", pr) and not m:
        return True
    if m:
        try:
            v = float(m.group(2).replace(",", "."))
        except ValueError:
            return None
        op = m.group(1) or "="
        if op in ("<", "≤", "<="):
            return v <= 0.05                                            # "p < 0.10": the paper would have printed the stricter bound had it held
        if op in (">", "≥", ">="):
            return False if v >= 0.05 else None
        return v < 0.05
    if re.search(r"\*{2,3}", pr):
        return True
    if re.fullmatch(r"\*", pr):
        return None                                                     # one star: 10% in most tables, 5% in some
    return None


def significant(g, zero, ev, lo, hi, se, test_only=False):
    """True when the paper's test rejects at 5%, False when it does not, None when the row carries no test. In order: the
    p-value; the p as printed (a bound, stars, n.s.); the confidence interval against the null; |effect / SE| >= 1.96.
    `test_only`: the p alone (an effect size without a sign, or a row of means whose interval is the arm mean's)."""
    pv = num(g("p_value"))
    if pv is not None:
        return pv < 0.05
    sig = printed_p(g("p_reported"))
    if test_only:
        return sig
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


def derive(g, ref, side, test, sib_mean=None, scale_code=None, reverse=None):
    """Everything derived from one contrast row. g: the row's getter; ref: the record's reference row (or None); side: the
    targeted pass's reference mean for this row (or None); test: the printed |t| or |z| (or None); sib_mean: the treated arm's
    mean from another row of the same comparison, where this row has none (for the checks against the means only);
    scale_code: pass 3's code for what the effect is measured in (or None, for a record made before the code existed).

    A coefficient or a difference whose scale is `percent` is a relative change in percent of the reference level (a paper
    that prints its estimates as percent of the control mean): it is read as a percent change, never divided by a mean again
    (1 Dec 2026: 208 estimates of 9 papers under the current prompt). A difference the pass coded as a `ratio` (an incidence
    rate ratio under a difference-in-differences) is a ratio whose null is one.

    reverse (reversed_contrast): the row sets people without the AI against people with it. The two arms change places (the
    row's own level is the reference level, the reference row's the level with the AI), and with "turn" the effect is turned
    round: a difference changes sign, a ratio becomes its reciprocal, a percent change is turned on the ratio.

    Since 30 Nov 2026 (the review of this file) an effect is held against the two arms' means where the record has both:
    its sign (a difference printed as a magnitude takes the sign of the means; a coefficient or a ratio that contradicts them
    is set aside as sign unverified), its scale (a difference a hundred times the gap of the means or a hundredth of it is
    brought to the means' scale), and an effect size without a sign (η², F) takes its side from the means or has none. An
    outcome with no better direction gets no side, an interaction term no direction."""
    direction = code(g("direction"))
    neutral = direction not in ("up", "down")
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
    if reverse:                                                          # the row's own arm is the one without the AI
        mean, sd, n, rm, rsd, rn = rm, rsd, rn, mean, sd, n
        ref_from, sib_mean = ("record" if rm is not None else ""), None
    unit, measure, eff_units = str(g("measure_unit") or ""), str(g("measure") or ""), str(g("effect_units") or "")
    plain = lambda t: SHARE_POINTS.sub(" ", LOG_UNITS.sub(" ", t))       # a log is dealt with by the ladder, a share's points are a ratio scale
    countable = not NOT_RATIO.search(plain(unit)) and not NOT_RATIO.search(plain(measure)) and code(g("measure_kind")) != "rating" and not CLOCK.search(measure)
    ratio_scale = rm is not None and rm > 0 and countable and not LOG_UNITS.search(unit) and not LOG_UNITS.search(measure)
    notes = str(g("result_notes") or "")
    spec = re.split(r"\s+—\s+", notes, 1)[0]                           # "main: <the specification>"
    sign_ok = not re.search(r"sign unverified", notes, re.I)
    contrast = code(g("contrast_type"))
    interaction = et == "interaction" or contrast == "interaction"
    unsigned = bool(UNSIGNED.search(et))
    # a coefficient per unit of use, or an interaction term, is not the contrast of the two arms: no percent change
    scale = difference_scale(eff_units, unit) if et in DIFFERENCE and not re.search(r"regressor: (use intensity|interaction|other)", notes) else None
    if scale is not None and scale_code == "percent":                    # in percent of the reference level, not in the outcome's units
        scale = "percent"
    relative = et == "percent_change" or scale == "percent"
    log_how = "on the log of the outcome: exp(b) − 1"
    if scale == "units":                                                # what the model says where the units do not
        where = " ".join((unit, measure, eff_units, spec))
        marginal = re.search(r"marginal|percentage[- ]points?|\bpp\b|probabilit", " ".join((eff_units, spec)), re.I)
        if ASINH.search(where):
            scale, log_how = "log", "on the inverse hyperbolic sine of the outcome, read as its log: exp(b) − 1"
        elif COUNT_MODEL.search(spec) and not marginal:
            scale, log_how = "log", "of a count model, a difference of logs: exp(b) − 1"
        elif INDEX_MODEL.search(spec) and not marginal:
            scale = "odds"
    ratio_coded = scale_code == "ratio" and et in DIFFERENCE             # an incidence rate ratio printed for a difference-in-differences
    if ratio_coded:
        scale = "ratio"
    is_ratio = bool(RATIO_TYPE.search(et)) or ratio_coded
    if is_ratio and ev is not None and ev < 0 and re.search(r"sign reversed", str(g("result_notes") or ""), re.I):
        # the paper reports the effect of losing the AI, and the record turned the printed ratio round by negating it (records
        # built before 30 Nov 2026; scripts/extraction/split.py now takes the reciprocal): the effect of having the AI is the
        # reciprocal of the printed ratio, its interval likewise, its standard error by the delta method
        printed = -ev
        ev, se = 1 / printed, (se / printed ** 2 if se is not None else None)
        lo, hi = (1 / -lo if lo is not None and lo < 0 else None), (1 / -hi if hi is not None and hi < 0 else None)
    response_ratio = (bool(RESPONSE_RATIO.match(et)) or (ratio_coded and bool(COUNT_MODEL.search(spec)))) and not (ODDS.search(eff_units) or ODDS.search(unit))
    if reverse == "turn" and ev is not None and not unsigned:
        if is_ratio:                                                    # the ratio the other way round is its reciprocal
            if ev > 0:
                printed = ev
                ev, se = 1 / printed, (se / printed ** 2 if se is not None else None)
                lo, hi = (1 / hi if hi is not None and hi > 0 else None), (1 / lo if lo is not None and lo > 0 else None)
            else:
                sign_ok = False
        elif relative or PROPORTIONAL.match(et):                        # −20% on losing the AI is +25% on having it
            one = 100.0 if relative else 1.0
            if ev > -one:
                turn = lambda v: None if v is None or v <= -one else -one * v / (one + v)
                se = se * one ** 2 / (one + ev) ** 2 if se is not None else None
                ev, lo, hi = turn(ev), turn(hi), turn(lo)
            else:
                sign_ok = False
        else:                                                           # a difference, a coefficient, a difference of logs, a standardised difference
            ev, lo, hi = -ev, (-hi if hi is not None else None), (-lo if lo is not None else None)
    zero = 1.0 if is_ratio else 0.0
    out = {"ref_from": ref_from, "ref_mean": rm}
    if neutral:
        out["neutral"] = True

    # the effect against the two arms' means. Not for a difference-in-differences or an interaction (levels say nothing of a
    # change in a change), nor where the reference mean is a baseline and the contrast is not before against after.
    arm_mean = mean if mean is not None else sib_mean
    gap = (arm_mean - rm) if arm_mean is not None and rm is not None else None
    comparable = gap not in (None, 0) and not interaction and et not in ("difference_in_differences", "trend_change") \
        and not (ref_from == "baseline" and contrast != "pre_vs_post")
    rescaled = ""
    if unsigned:
        # η², F, a p-value: no sign of its own. The side is the means' and the test the paper's p; without both means, no side.
        ev = lo = hi = se = None
        if not comparable:
            sign_ok = False
    elif comparable and ev is not None and ev != zero and sign_ok:
        if (ev - zero) * gap < 0:
            # the size the means imply on the effect's scale; an adjusted estimate of that very size is the same number printed
            # the other way round (a coefficient on the no-AI indicator, a reduction given as a magnitude)
            implied = (gap / rm * 100 if rm else None) if relative else gap
            same = implied not in (None, 0) and any(0.85 <= abs(ev) * k / abs(implied) <= 1.18 for k in ((1,) if relative else (1, 100, 0.01)))
            if is_ratio or (et in ADJUSTED and not same):
                sign_ok, out["sign_conflict"] = False, True               # set aside until a coder has looked
            else:                                                       # a difference or a standardised difference printed as a magnitude
                ev, lo, hi = -ev, (-hi if hi is not None else None), (-lo if lo is not None else None)
                out["sign_from"] = "means"
        if sign_ok and scale == "units" and not is_ratio:
            q = abs(ev / gap)
            f = 0.01 if 33 <= q <= 300 else 100.0 if 1 / 300 <= q <= 1 / 33 else None
            if f:                                                       # a proportion against a percent, or the reverse
                ev, se, lo, hi = (None if x is None else x * f for x in (ev, se, lo, hi))
                rescaled = f" (the effect is printed {'in hundredths of' if f == 100.0 else 'at a hundred times'} the means' unit and brought to it)"
                out["rescaled"] = f

    # the reported effect in the paper's units, in the better direction, and what the paper's test says about it
    if unsigned:
        raw = gap if comparable else None
    else:
        raw = (ev - zero) if ev is not None else (mean - rm) if mean is not None and rm is not None else None
    if sign_ok and raw is not None:
        better = raw * sign
        sig = significant(g, zero, ev, lo, hi, se, test_only=unsigned or ev is None)
        out["native"], out["sig"] = better, sig
        if not neutral and not interaction:
            out["dir"] = "notest" if sig is None else "null" if better == 0 or sig is False else ("improved" if better > 0 else "worse")

    # the ladder: the percent change against the reference arm (v, lo, hi), the response ratio rr it stands for, the effect b on
    # the scale its standard error is on, and var_of, which turns that standard error into the variance of ln(rr)
    pct = rr = b = var_of = None
    how = via = ""
    passed = " (read from the paper's text by the targeted pass)" if ref_from == "pass" else " (the outcome before the treatment)" if ref_from == "baseline" else ""
    cols, ref_cols = ["effect_value", "ci_low", "ci_high"], None
    at = lambda f, x: None if x is None else f(x)
    as_percent = relative
    if PROPORTIONAL.match(et) and ev is not None:                       # a relative change printed as a proportion: −0.10 is ten percent less
        ev, se, lo, hi = (None if x is None else x * 100 for x in (ev, se, lo, hi))
        as_percent = True
    if as_percent and ev is not None and sign_ok and ev >= -100:
        via, how, rr = "percent", (f"{DIFFERENCE[et]} printed in percent of the reference level" if scale == "percent" else "reported as a percent change"), 1 + ev / 100
        pct = (ev, lo, hi)
        b, var_of = ev, (lambda s_: (s_ / 100) ** 2 / rr ** 2)
    elif scale == "log" and ev is not None and sign_ok and countable:
        via, how, rr = "log", f"{DIFFERENCE[et]} {log_how}", math.exp(ev)
        pct = tuple(at(lambda x: (math.exp(x) - 1) * 100, x) for x in (ev, lo, hi))
        b, var_of = ev, (lambda s_: s_ ** 2)
    elif scale == "units" and ev is not None and sign_ok and ratio_scale and 1 + ev / rm >= 0:
        f = 100 / rm
        via, how, rr = ("difference" if et == "mean_difference" else "coefficient" if et == "regression_coefficient" else "did"), f"{DIFFERENCE[et]} ÷ the reference arm's mean{passed}{rescaled}", 1 + ev / rm
        pct = (ev * f, at(lambda x: x * f, lo), at(lambda x: x * f, hi))
        b, var_of, ref_cols = ev, (lambda s_: (s_ / rm) ** 2 / rr ** 2), ([] if ref_from == "pass" else ["mean"])
    elif response_ratio and ev is not None and sign_ok and ev >= 0:
        via, how, rr = "ratio", "ratio − 1", ev
        pct = tuple(at(lambda x: (x - 1) * 100, x) for x in (ev, lo, hi))
        b, var_of = (math.log(ev) if ev > 0 else None), (lambda s_: s_ ** 2)        # a ratio's test is on its log
    elif mean is not None and ratio_scale and (et not in ADJUSTED or scale == "odds") and not interaction and scale in (None, "units", "sd", "odds") \
            and not (ref_from == "baseline" and contrast != "pre_vs_post"):
        # the two arms' means: where the row gives no effect, a mean difference, or an effect the ladder cannot use (a
        # standardised difference, a change in the median, η², an odds ratio or a logit coefficient beside the two shares).
        # Not where the record's reference mean is the outcome before the treatment: the treated arm's level against a
        # level from before is the contrast of the two arms only in a before-and-after design (1 Dec 2026).
        via, rr = "means", mean / rm
        how = "the two arms' means (the reference mean read from the paper's text by the targeted pass)" if ref_from == "pass" else "the two arms' means"
        pct = ((mean - rm) / rm * 100, None, None)
        b, var_of, cols, ref_cols = mean - rm, (lambda s_: (s_ / rm) ** 2 / rr ** 2), ["mean"], ([] if ref_from == "pass" else ["mean"])
    turned = " (the paper sets people without the AI against people with it; read the other way round)" if reverse else ""
    if reverse:
        out["reversed"] = True
    if pct:
        out["pct"] = {"v": pct[0], "lo": pct[1], "hi": pct[2], "how": how + turned, "cols": cols, "ref_cols": ref_cols, "via": via}

    # a standardised difference: reported; Hedges' g from both arms' mean, SD and n; a difference or a coefficient in SD units
    hg = hedges_g(mean, rm, sd, rsd, n, rn)
    if et == "standardized_difference" and ev is not None and sign_ok:
        out["g"] = {"v": ev, "lo": lo, "hi": hi, "how": "reported as a standardised difference" + (" (its sign from the two arms' means)" if out.get("sign_from") else "") + turned,
                    "cols": ["effect_value", "ci_low", "ci_high"]}
    elif hg:
        out["g"] = {**hg, "how": "Hedges' g from the two arms' mean, SD and n" + turned, "cols": ["mean", "sd", "n"], "ref_cols": ([] if ref_from == "pass" else ["mean", "sd", "n"])}
    elif et in DIFFERENCE and scale == "sd" and ev is not None and sign_ok:
        out["g"] = {"v": ev, "lo": lo, "hi": hi, "how": f"{DIFFERENCE[et]} in SD units" + turned, "cols": ["effect_value", "ci_low", "ci_high"]}
    for k in ("pct", "g"):                                               # positive = the AI arm did better (an outcome with no better direction: as printed)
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
        elif via == "ratio" and ci and ci[0] > 0:
            # a ratio's interval before its standard error: the interval is unambiguous, while the printed standard error is
            # that of the log in the rows that give both (five of five)
            var, var_how = ((math.log(ci[1]) - math.log(ci[0])) / (2 * Z)) ** 2, "confidence interval"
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
    alone, no_ai, without = ai_alone_keys(folder), no_ai_arms(folder), no_role_arms(folder)
    heads, side, tests, codes = headline_sidecar(folder), ref_means_sidecar(folder), printed_tests(folder), pass_codes(folder)
    _, arm_rows = table(folder, "arms")
    roles = {(a["rec"], a["get"]("arm_id")): code(a["get"]("ai_role")) for a in arm_rows}
    tasks, types, gone = task_types(folder)
    # one trial reported twice (exclusions.json same_trial): the member report counts under the primary's title, as on the page
    trial = {v.get("title"): v.get("primary_title") for v in (read(folder, "exclusions.json").get("same_trial") or {}).values() if v.get("title") and v.get("primary_title")}
    label_of = {}
    for r in results:
        label_of.setdefault(str(r["get"]("_title") or ""), str(r["get"]("_study") or ""))
    key = lambda r, arm: (r["rec"], r["get"]("task_id"), arm, r["get"]("outcome"), r["get"]("subgroup") or "", r["get"]("horizon") or "")
    refs = {key(r, r["get"]("arm")): r for r in results if role_of(r) == "reference"}
    # the treated arm's mean as another row of the same comparison gives it (a row of raw means beside the regression's row)
    sib = {}
    for r in results:
        m = num(r["get"]("mean"))
        if role_of(r) != "reference" and m is not None:
            sib.setdefault(key(r, r["get"]("arm")) + (r["get"]("vs_arm"),), set()).add(m)
    # a study label that stands for several studies (two papers of one first author and year) takes the title's first words
    per_label = {}
    for r in results:
        per_label.setdefault(str(r["get"]("_study") or ""), set()).add(trial.get(str(r["get"]("_title") or ""), str(r["get"]("_title") or "")))
    unique = lambda label, title: label if len(per_label.get(label, ())) < 2 else f"{label}: {' '.join(str(title).split()[:6])}"
    out = []
    for r in results:
        role = role_of(r)
        if role == "reference":
            continue
        g = r["get"]
        title, est = str(g("_title") or ""), str(g("estimate") or "")
        s = side.get("|".join([title, str(g("task_id") or ""), str(g("vs_arm") or ""), norm_s(g("measure")), norm_s(g("subgroup") or "full sample"), norm_s(g("horizon"))]))
        ms = sib.get(key(r, g("arm")) + (g("vs_arm"),), ())
        scale_code, printed_sign = codes.get((title, est)) or (None, None)
        rev = reversed_contrast(r, no_ai, without, alone, roles, printed_sign, num(g("effect_value")) is not None)
        d = derive(g, refs.get(key(r, g("vs_arm"))), s, tests.get((title, est)), sib_mean=next(iter(ms)) if len(ms) == 1 else None, scale_code=scale_code, reverse=rev)
        hl = heads.get(title)
        t = tasks.get((title, str(g("task_id") or "")))
        kind_of_outcome = code(g("finding_type")) or "other"
        # a work task, or a pooled entry for a kind of outcome no task of the paper has an estimate of (task_types.py)
        counts = bool(t) and (t[0] in types or (t[0] == "pooled" and kind_of_outcome in t[2]))
        d.update({
            "i": r["i"], "rec": r["rec"], "title": title, "label": str(g("_study") or ""), "estimate": est, "role": role,
            "trial": trial.get(title, title), "trial_label": unique(label_of.get(trial.get(title, title), str(g("_study") or "")), trial.get(title, title)),
            "ai_alone": (r["rec"], g("arm")) in alone or (r["rec"], g("vs_arm")) in alone, "vs": bool(rev) or is_ai_vs_no_ai(r, no_ai, without),
            "full": bool(FULL.match(str(g("subgroup") or "").strip())),
            "headline": (est in hl[0]) if hl else None, "component": bool(hl and est in hl[1]),
            "dropped": title in gone, "entry_type": t[0] if t else None, "is_task": counts if t else True,
            "task": g("task_id"), "task_name": str(g("task_name") or ""),
            "task_label": ("bundle" if t[0] == "pooled" else t[1] or (t[0] if t[0] in ("bundle", "general_work") else "other")) if counts else (code(g("task_label")) or "other"),
            "outcome": kind_of_outcome, "kind": code(g("measure_kind")), "dir_code": code(g("direction")),
            "horizon": str(g("horizon") or ""), "arm": str(g("arm") or ""), "vs_arm": str(g("vs_arm") or ""), "measure": str(g("measure") or ""),
            "outcome_id": str(g("outcome") or ""), "sign_unverified": bool(d.get("sign_conflict")) or bool(re.search(r"sign unverified", str(g("result_notes") or ""), re.I)),
        })
        out.append(d)
    return out


PAGE_KEYS = ("role", "vs", "reversed", "full", "sign_unverified", "neutral", "ref_from", "ref_mean", "native", "sig", "dir", "pct", "g")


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
           "results_rows": len(table(folder, "results")[1]),          # the page refuses a file that is not of its tables (js/load.js)
           "ai_alone_arms": sorted(f"{rec}|{arm}" for rec, arm in ai_alone_keys(folder)), "rows": page}
    (folder / "estimates.json").write_text(json.dumps(out, ensure_ascii=False, separators=(",", ":")), encoding="utf-8")
    n = lambda k: sum(1 for d in rs if d.get(k) is not None)
    print(f"{len(rs)} contrast rows: {n('pct')} with a percent change, {n('g')} with a standardised difference, {n('dir')} with a direction, "
          f"{n('y')} with a log ratio ({sum(1 for d in rs if d.get('var'))} with a variance) -> {folder / 'estimates.json'} ({(folder / 'estimates.json').stat().st_size // 1024} KB)")
    return 0


if __name__ == "__main__":
    sys.exit(main())
