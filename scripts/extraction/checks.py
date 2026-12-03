#!/usr/bin/env python3
"""Checks on one extracted record: quotes found in the PDF text, numbers present in their
quotes, the structure the rules require, categories in the taxonomy, one main row per
estimand, plausibility ranges (SE, SD and counts positive, a ratio positive, |SMD| ≤ 3, the p
against the interval), the effect against the two arms' means on its own scale (a percent
change that is a proportion or a reduction printed positive), Hedges' g from the arms'
statistics (|g| > 3: a standard error read as a standard deviation) and GRIM on means of
integer counts. Each issue is {"path", "code", "severity", "message"}; a `fail` routes the
paper to a human, a `warn` is recorded.

    python3 -m scripts.extraction.checks --selftest
"""

import argparse
import re
import sys
from pathlib import Path

if __package__ in (None, ""):
    sys.path.insert(0, str(Path(__file__).resolve().parents[2]))
    __package__ = "scripts.extraction"

from ..screening.fulltext_judge import FOUND, check_quote, snap_quote  # noqa: E402
from ..textnorm import norm  # noqa: E402
from . import taxonomy as T  # noqa: E402
from .schema import QUOTE_GROUPS, model_fields, wrapped  # noqa: E402

NUMERIC = ("integer", "number")
FOUND_ALL = FOUND | {"table_cells"}     # a quote of table cells: every number on the cited page (or next to it)
NUM_TOKEN = re.compile(r"-?\d[\d.,]*\d|\d")


def table_cells(quote, page, pages):
    """A table cell and its standard error sit on different lines of the text layer, with other
    columns between them, so a quote like "0.138*** (0.0199)" is never contiguous. It passes
    when every number of the quote is on one page and there are at most twelve of them (a row
    of a table, not a paragraph).
    Returns the page the cells were found on (the cited page or its neighbours first, then any
    page: printed page numbers and PDF indices differ), or None."""
    nums = [norm(x) for x in NUM_TOKEN.findall(quote or "")]
    nums = [x for x in nums if x]
    if not nums or len(nums) > 12:
        return None
    words = [w for w in re.findall(r"[A-Za-z]{4,}", quote or "")]
    order = [page, page - 1, page + 1] + [p for p in sorted(pages) if abs(p - page) > 1]
    for p in order:
        body = pages.get(p, "")
        if body and all(x in body for x in nums) and all(norm(w) in body for w in words[:3]):
            return p
    return None


def value_of(cell):
    """The plain value of a cell, wrapped or not."""
    if isinstance(cell, dict) and "value" in cell:
        return cell["value"]
    return cell


def cells(rec):
    """Every cell of a record as (path, variable, cell, parent) — study fields, then per task,
    its fields, arms and results."""
    out = []
    study = rec.get("study") or {}
    for v in model_fields("study"):
        out.append((f"study.{v['field']}", v, study.get(v["field"]), study))
    for i, t in enumerate(rec.get("tasks") or []):
        for v in model_fields("task"):
            out.append((f"tasks[{i}].{v['field']}", v, t.get(v["field"]), t))
        for j, a in enumerate(t.get("arms") or []):
            for v in model_fields("arm"):
                out.append((f"tasks[{i}].arms[{j}].{v['field']}", v, a.get(v["field"]), a))
        for j, r in enumerate(t.get("results") or []):
            for v in model_fields("result"):
                out.append((f"tasks[{i}].results[{j}].{v['field']}", v, r.get(v["field"]), r))
    return out


# ------------------------------------------------------------------ quotes

def quote_sites(rec):
    """Every quote of a record: (path, holder dict, quote key, page key, the values it backs)."""
    out = []
    for path, v, cell, parent in cells(rec):
        if wrapped(v) and v["ev"] == "value" and not v["qg"] and isinstance(cell, dict) and cell.get("quote"):
            out.append((path, cell, "quote", "page", [(v, cell.get("value"))]))
    for i, t in enumerate(rec.get("tasks") or []):
        for j, r in enumerate(t.get("results") or []):
            for grp, (qk, pk) in QUOTE_GROUPS.items():
                if r.get(qk):
                    backed = [(v, r.get(v["field"])) for v in model_fields("result") if v["qg"] == grp]
                    out.append((f"tasks[{i}].results[{j}].{grp}", r, qk, pk, backed))
    return out


def verify_quotes(rec, pages, rpages):
    """Check every quote against the page text; snap an edited quote to the paper's passage.
    Edits the record in place (snapped quotes replace the model's, the model's kept under
    `model_quote`). Returns the list of quote records."""
    out = []
    for path, holder, qk, pk, backed in quote_sites(rec):
        q, pg = holder.get(qk) or "", int(holder.get(pk) or 0)
        st = check_quote(q, pg, pages)
        rec_q = {"path": path, "quote": q, "page": pg, "check": st}
        if st in ("not_found", "empty"):
            hit = snap_quote(q, pg, rpages) if st == "not_found" else None
            # a snapped passage that lost a number the cell needs is no match: keep the model's quote
            if hit and any(v["type"] in NUMERIC and val is not None and number_in_quote(val, q) and not number_in_quote(val, hit[0])
                           for v, val in backed):
                hit = None
            if hit:
                holder["model_" + qk] = q
                holder[qk], holder[pk] = hit[0], hit[1]
                rec_q.update(model_quote=q, quote=hit[0], page=hit[1], check="snapped")
            else:
                tp = table_cells(q, pg, pages)
                if tp is not None:
                    rec_q["check"], rec_q["page"] = "table_cells", tp
                    holder[pk] = tp
        out.append(rec_q)
    return out


# ------------------------------------------------------------------ numbers in quotes

def _renderings(v):
    """Ways a number may be printed without changing it: as is, padded with zeros (0.090), with thousands separators
    (1,571), as a percentage of a share or the share of a percentage, the absolute value. A form with fewer decimals than
    the number has is not one of them: until 30 Nov 2026 the fixed-decimal forms rounded (0.14 gave "0.1", an SE of
    0.0061 gave "0.01" and was found in "p < 0.01"), which let 184 numbers pass that stand in no quote (the code audit)."""
    out = set()
    for x in ({abs(v), v} if v else {0.0}):                         # a zero has no sign to print ("-0.0" would never be found in "0.000")
        cands = [(f"{x}", x), (f"{x:g}", x), (f"{x:,}", x)]
        cands += [(f"{x:.{k}f}", x) for k in (1, 2, 3, 4)] + [(f"{x:,.{k}f}", x) for k in (1, 2, 3)]
        cands += [(f"{x * 100:g}", x * 100), (f"{x / 100:g}", x / 100), (f"{x * 100:.1f}", x * 100), (f"{x * 100:.2f}", x * 100)]
        for form, target in cands:
            try:
                same = abs(float(form.replace(",", "")) - target) <= 1e-9 * max(1.0, abs(target))
            except ValueError:
                same = False
            if same:
                out.add(form)
        if float(x).is_integer():
            out |= {str(int(x)), f"{int(x):,}", f"{int(x) / 100:g}"}
    return {s for s in out if s and s != "."}


def _printed(v, text):
    """Whether a rendering of the number stands in the text as a number of its own: not preceded by a digit, a point or
    a comma, and not followed by a digit or by a point or comma with a digit (so 0.4 is not found in 10.45, 130 not in
    0.61130, and 4 not in 4.1 or 4,100: the last two passed until 30 Nov 2026). A dropped leading zero (".45") and a
    decimal comma count; signs are ignored."""
    q = text.replace("−", "-").replace("–", "-").replace("\u202f", " ").replace("\xa0", " ")
    for s in _renderings(float(v)):
        forms = {s}
        if s.startswith("0."):
            forms.add(s[1:])
        if "." in s:
            forms.add(s.replace(".", ","))
        for form in forms:
            if re.search(r"(?<![\d.,])" + re.escape(form) + r"(?!\d)(?![.,]\d)", q):
                return True
    return False


def number_in_quote(v, quote):
    """Whether the number is printed in the quote (_printed)."""
    if v is None or quote is None:
        return True
    try:
        float(v)
    except (TypeError, ValueError):
        # a cell handed over as printed that is no plain number ("<0.001 **", "0.45***"): its first number is looked for, and
        # where it holds none, the text itself (a paper stopped here on 3 Dec 2026: could not convert string to float)
        m = re.search(r"\d[\d,]*\.?\d*|\.\d+", str(v))
        if not m:
            return str(v).strip() in str(quote)
        try:
            v = float(m.group(0).replace(",", ""))
        except ValueError:
            return str(v).strip() in str(quote)
    return _printed(v, quote)


SOFT = {"se", "ci_low", "ci_high", "p_value", "n", "n_obs"}     # printed apart from the quoted cell more often than not


def number_on_page(v, page, pages, rpages=None):
    """Whether the number is printed on the cited page or a neighbouring one. With the raw pages (`rpages`) it is looked
    for as a number of its own (_printed); without them, as a run of characters in the folded text, which has no
    decimal points left and so also finds 0.148 in "10148" (the only form until 30 Nov 2026, with the rounded renderings
    on top: an SE of 0.148 was "on the page" as "01")."""
    for p in (page, page - 1, page + 1):
        raw = (rpages or {}).get(p)
        if raw:
            if _printed(v, raw):
                return True
            continue
        body = pages.get(p, "")
        if body and any(norm(s) and len(norm(s)) >= 3 and norm(s) in body for s in _renderings(float(v))):
            return True
    return False


def numbers_in_quotes(rec, pages=None, rpages=None):
    issues = []
    for path, holder, qk, pk, backed in quote_sites(rec):
        for v, val in backed:
            text = holder.get(qk) or ""
            if holder.get(qk + "_cells"):                       # pass 2: the cited items' text and table cells
                text = text + " \n " + holder[qk + "_cells"]
            if v["type"] in NUMERIC and val is not None and not number_in_quote(val, text):
                at = path if path.endswith(v["field"]) else f"{path}:{v['field']}"
                if v["field"] in SOFT and pages is not None and number_on_page(val, int(holder.get(pk) or 0), pages, rpages):
                    issues.append({"path": at, "code": "number_on_page_not_in_quote", "severity": "warn",
                                   "message": f"{v['field']} = {val} is on the cited page but not in the quote"})
                elif v["field"] in ("n", "n_obs") and pages is not None:
                    issues.append({"path": at, "code": "n_not_in_quote", "severity": "warn",
                                   "message": f"{v['field']} = {val} is not in the quote (counts are often stated elsewhere)"})
                else:
                    issues.append({"path": at, "code": "number_not_in_quote", "severity": "fail",
                                   "message": f"{v['field']} = {val} does not appear in its quote"})
    return issues


# ------------------------------------------------------------------ structure

def _num(x):
    return x if isinstance(x, (int, float)) and not isinstance(x, bool) else None


def estimand_key(task_id, r):
    return (task_id, value_of(r.get("arm")), value_of(r.get("vs_arm")), (value_of(r.get("measure")) or "").strip().lower(),
            (value_of(r.get("subgroup")) or "full sample").strip().lower(), (value_of(r.get("horizon")) or "").strip().lower())


DATE_RE = re.compile(r"^\d{4}(-\d{2}(-\d{2})?)?$")
MONTHS = {m: i for i, m in enumerate(("jan", "feb", "mar", "apr", "may", "jun", "jul", "aug", "sep", "oct", "nov", "dec"), 1)}


def normalize_date(x):
    """A period as the paper words it -> 'YYYY', 'YYYY-MM' or 'YYYY-MM-DD' when it can be read
    ('Jan 2022', 'March 15, 2023', '2023/03', 2023); otherwise the value as given."""
    if x is None:
        return None
    s = str(x).strip()
    if DATE_RE.match(s):
        return s
    if re.fullmatch(r"\d{4}", s.split(".")[0]) and isinstance(x, (int, float)):
        return s.split(".")[0]
    m = re.fullmatch(r"(\d{4})[/.](\d{1,2})(?:[/.](\d{1,2}))?", s)
    if m:
        y, mo, d = m.groups()
        return f"{y}-{int(mo):02d}" + (f"-{int(d):02d}" if d else "")
    m = re.fullmatch(r"(?:(\d{1,2})\s+)?([A-Za-z]{3,9})\.?\s+(\d{4})", s) or re.fullmatch(r"([A-Za-z]{3,9})\.?\s+(\d{1,2}),?\s+(\d{4})", s)
    if m:
        g = m.groups()
        day, mon, year = (g[0], g[1], g[2]) if g[1] and g[1][0].isalpha() else (g[1], g[0], g[2])
        mo = MONTHS.get((mon or "")[:3].lower())
        if mo:
            return f"{year}-{mo:02d}" + (f"-{int(day):02d}" if day else "")
    return s
NO_AI_CONTROLS = {None, "no_ai_concurrent", "no_ai_prior", "no_ai_after", "placebo_tool", "external_norm", "none"}
# the contrast a row against the reference arm may carry, by what the reference arm is
CONTRAST_FOR = {"no_ai_concurrent": {"ai_vs_no_ai"}, "no_ai_prior": {"pre_vs_post", "ai_vs_no_ai"}, "no_ai_after": {"pre_vs_post", "ai_vs_no_ai"},
                "placebo_tool": {"ai_vs_no_ai"}, "other_ai": {"ai_vs_ai", "ai_variant", "dose"},
                "expert_benchmark": {"vs_benchmark"}, "external_norm": {"vs_benchmark"}, "ai_alone": {"human_ai_vs_ai"}}
ROW_OWN_CONTRASTS = {"interaction", "association", "other", None}
def structure(rec, iwa_ids=None):
    issues = []

    def fail(path, code, msg):
        issues.append({"path": path, "code": code, "severity": "fail", "message": msg})

    def warn(path, code, msg):
        issues.append({"path": path, "code": code, "severity": "warn", "message": msg})

    study = rec.get("study") or {}
    tasks = rec.get("tasks") or []
    if not any(t.get("results") for t in tasks):
        fail("tasks", "no_results", "no result row was extracted")
    for f in ("period_start_year", "period_end_year"):
        y = _num(value_of(study.get(f)))
        if y is not None and not 1990 <= y <= 2035:
            warn(f"study.{f}", "bad_date", f"{f} {y!r} is not a year")
    for f in ("period_start_month", "period_end_month"):
        m = _num(value_of(study.get(f)))
        if m is not None and not 1 <= m <= 12:
            warn(f"study.{f}", "bad_date", f"{f} {m!r} is not a month (1-12)")
    sample_size = _num(value_of(study.get("sample_size")))
    task_ids = [value_of(t.get("task_id")) for t in tasks]
    if len(set(task_ids)) != len(task_ids):
        fail("tasks", "duplicate_task_id", f"task ids repeat: {task_ids}")
    for i, t in enumerate(tasks):
        at = f"tasks[{i}]"
        tid = value_of(t.get("task_id"))
        arms = t.get("arms") or []
        results = t.get("results") or []
        arm_ids = [value_of(a.get("arm_id")) for a in arms]
        if len(set(arm_ids)) != len(arm_ids):
            fail(f"{at}.arms", "duplicate_arm_id", f"arm ids repeat: {arm_ids}")
        baselines = [a for a in arms if value_of(a.get("is_baseline")) is True]
        base_ids = {value_of(a.get("arm_id")) for a in baselines}
        if len(baselines) > 1:                   # allowed since 17 Nov 2026 (a no-AI control beside a placebo tool): every contrast names one of them
            off = sorted({str(value_of(r.get("vs_arm"))) for r in results if value_of(r.get("vs_arm")) not in base_ids | {None}})
            if off:
                warn(f"{at}.arms", "several_baselines", f"{len(baselines)} reference arms and rows compared with a non-reference arm: {off[:4]}")
        contrasts = {value_of(r.get("contrast_type")) for r in results}
        if not baselines and contrasts & {"ai_vs_no_ai", "pre_vs_post"}:
            fail(f"{at}.arms", "no_baseline", "a no-AI contrast is reported but no arm is the baseline")
        ref_type = None
        ref_types = {value_of(a.get("arm_id")): value_of(a.get("control_type")) for a in baselines}
        for a in baselines:
            ref_type = value_of(a.get("control_type"))
            if ref_type is None:
                warn(f"{at}.arms", "no_control_type", "the reference arm has no control_type")
            if ref_type in NO_AI_CONTROLS and value_of(a.get("ai_role")) not in (None, "none"):
                warn(f"{at}.arms", "baseline_ai_role", "a no-AI reference arm has an AI role")
        for k, a in enumerate(arms):
            if value_of(a.get("is_baseline")) is not True and value_of(a.get("control_type")) is not None:
                fail(f"{at}.arms[{k}]", "control_type_on_treatment", "control_type is set on an arm that is not the reference arm")
            if _num(value_of(a.get("n_arm"))) is not None and value_of(a.get("sample_population_type")) is None:
                warn(f"{at}.arms[{k}]", "arm_sample_missing", "the arm has people but no population type")
        n_arms = [_num(value_of(a.get("n_arm"))) for a in arms]
        if sample_size and sample_size > 0 and value_of(study.get("experimental_design")) == "across_person" \
                and arms and all(n is not None for n in n_arms) and sum(n_arms) > sample_size * 1.02:
            fail(f"{at}.arms", "n_arm_exceeds_sample", f"sum of n_arm {sum(n_arms)} exceeds sample_size {sample_size}")
        by_arm = {value_of(a.get("arm_id")): a for a in arms}
        base_rows = {}
        mains = {}
        for j, r in enumerate(results):
            rat = f"{at}.results[{j}]"
            aid, vs = value_of(r.get("arm")), value_of(r.get("vs_arm"))
            if aid not in by_arm:
                fail(rat, "arm_unknown", f"arm {aid!r} is not an arm of the task")
            if vs is not None and vs not in by_arm:
                fail(rat, "vs_arm_unknown", f"vs_arm {vs!r} is not an arm of the task")
            if vs is not None and vs == aid:
                fail(rat, "vs_self", "vs_arm equals arm")
            eff = {k: _num(value_of(r.get(k))) for k in ("effect_value", "se", "ci_low", "ci_high", "p_value")}
            if vs is None:
                if any(x is not None for x in eff.values()) or value_of(r.get("effect_reported")):
                    fail(rat, "baseline_with_effect", "a baseline row (no vs_arm) carries effect fields")
                if value_of(r.get("contrast_type")) is not None:
                    warn(rat, "baseline_contrast", "a baseline row has a contrast_type")
                k = (value_of(r.get("measure")) or "").strip().lower(), (value_of(r.get("subgroup")) or "full sample").strip().lower(), (value_of(r.get("horizon")) or "").strip().lower()
                base_rows.setdefault((aid, k), r)
            else:
                ct = value_of(r.get("contrast_type"))
                if ct is None:
                    warn(rat, "no_contrast_type", "a treatment row without contrast_type")
                elif ref_types.get(vs) in CONTRAST_FOR and ct not in CONTRAST_FOR[ref_types[vs]] | ROW_OWN_CONTRASTS:
                    warn(rat, "contrast_mismatch", f"contrast_type {ct!r} against a reference arm of type {ref_types[vs]!r}")
                if eff["effect_value"] is not None and value_of(r.get("estimand_type")) is None:
                    warn(rat, "no_estimand_type", "a treatment row with an effect but no estimand_type")
            n, n_arm = _num(value_of(r.get("n"))), _num(value_of((by_arm.get(aid) or {}).get("n_arm")))
            n_obs = _num(value_of(r.get("n_obs")))
            if n is not None and n_obs is not None and n_obs < n:
                fail(rat, "n_obs_below_n", f"n_obs {n_obs} is below n {n}")
            if n is not None and n_arm is not None and n > n_arm * 1.02:
                warn(rat, "n_exceeds_arm", f"n {n} exceeds the arm's n_arm {n_arm}")
            if eff["ci_low"] is not None and eff["ci_high"] is not None and eff["ci_low"] > eff["ci_high"]:
                fail(rat, "ci_reversed", "ci_low is above ci_high")
            if eff["effect_value"] is not None and eff["ci_low"] is not None and eff["ci_high"] is not None \
                    and not (eff["ci_low"] - 1e-9 <= eff["effect_value"] <= eff["ci_high"] + 1e-9):
                fail(rat, "effect_outside_ci", "effect_value lies outside its interval")
            if eff["p_value"] is not None and not (0 <= eff["p_value"] <= 1):
                fail(rat, "p_out_of_range", f"p_value {eff['p_value']}")
            if value_of(r.get("is_main")) is True:
                k = estimand_key(tid, r)
                if k in mains:
                    fail(rat, "duplicate_main", "a second main row for the same estimand")
                mains[k] = j
        # sign of a mean difference against the arm means; baseline rows to compute g
        for j, r in enumerate(results):
            rat = f"{at}.results[{j}]"
            vs = value_of(r.get("vs_arm"))
            if vs is None:
                continue
            k = (value_of(r.get("measure")) or "").strip().lower(), (value_of(r.get("subgroup")) or "full sample").strip().lower(), (value_of(r.get("horizon")) or "").strip().lower()
            b = base_rows.get((vs, k))
            m_t, m_c = _num(value_of(r.get("mean"))), _num(value_of((b or {}).get("mean")))
            if m_t is not None and b is None:
                warn(rat, "no_baseline_row", "the arm mean has no baseline row with the same measure, subgroup and horizon")
            ev = _num(value_of(r.get("effect_value")))
            if m_t is not None and m_c is not None and ev is not None and value_of(r.get("effect_type")) == "mean_difference" \
                    and (m_t - m_c) * ev < 0 and abs(m_t - m_c) > 1e-9:
                fail(rat, "sign_disagrees", f"effect_value {ev} has the opposite sign of mean difference {m_t - m_c:g}")
    return issues


# ------------------------------------------------------------------ plausibility, scale, granularity

DIFF_TYPES = {"mean_difference", "regression_coefficient", "difference_in_differences", "interaction", "percent_change", "elasticity"}
COUNT_KINDS = {"output_count", "error_count"}          # a mean of integers per person: GRIM applies


def _decimals(v, text):
    """Decimals of the number as printed in `text` (the shortest rendering found), else of the float itself."""
    for s in sorted(_renderings(float(v)), key=len):
        if "." in s and re.search(r"(?<![\d.,])" + re.escape(s) + r"(?![\d])", text or ""):
            return len(s.split(".")[1])
    s = f"{float(v):g}"
    return len(s.split(".")[1]) if "." in s else 0


def grim_ok(mean, n, d):
    """Whether a mean of n integers can round to `mean` at d decimals (Brown & Heathers 2017); True when uninformative."""
    if n is None or n < 2 or d is None or n >= 10 ** d:
        return True
    k = round(mean * n)
    return any(abs(kk / n - mean) <= 0.5 * 10 ** -d + 1e-9 for kk in (k - 1, k, k + 1))


def hedges_g(m_t, m_c, s_t, s_c, n_t, n_c):
    if None in (m_t, m_c, s_t, s_c, n_t, n_c) or n_t < 2 or n_c < 2 or s_t < 0 or s_c < 0:
        return None
    pooled = ((n_t - 1) * s_t ** 2 + (n_c - 1) * s_c ** 2) / (n_t + n_c - 2)
    if pooled <= 0:
        return None
    return (m_t - m_c) / pooled ** 0.5 * (1 - 3 / (4 * (n_t + n_c) - 9))


def plausibility(rec):
    """Ranges per field (SE, SD and counts positive; a ratio positive; a percent change above −100; |SMD| ≤ 3), the
    p-value against the interval, the effect against the two arms' means on its own scale (a percent change that is
    a proportion; a raw difference that is not the difference of the means), Hedges' g from the arms' statistics
    (|g| > 3 is the signature of a standard error read as a standard deviation), GRIM on means of integer counts."""
    issues = []

    def add(sev, path, code, msg):
        issues.append({"path": path, "code": code, "severity": sev, "message": msg})

    for ti, t in enumerate(rec.get("tasks") or []):
        at = f"tasks[{ti}]"
        results = t.get("results") or []
        base_rows = {}
        for r in results:
            if value_of(r.get("vs_arm")) is None:
                k = (value_of(r.get("measure")) or "").strip().lower(), (value_of(r.get("subgroup")) or "full sample").strip().lower(), (value_of(r.get("horizon")) or "").strip().lower()
                base_rows.setdefault((value_of(r.get("arm")), k), r)
        for j, r in enumerate(results):
            rat = f"{at}.results[{j}]"
            se, sd, n, n_obs = (_num(value_of(r.get(k))) for k in ("se", "sd", "n", "n_obs"))
            ev, lo, hi, p = (_num(value_of(r.get(k))) for k in ("effect_value", "ci_low", "ci_high", "p_value"))
            m_t, et = _num(value_of(r.get("mean"))), value_of(r.get("effect_type"))
            if se is not None and se <= 0:
                if se == 0 and re.fullmatch(r"\(?\s*[-−]?0[\s.0]*\)?", str(value_of(r.get("_se_cell_as_printed")) or "")):
                    add("warn", f"{rat}.se", "se_rounds_to_zero", "the SE is printed as zero: unusable as a variance (the CI or p, if printed, is not)")
                else:
                    add("fail", f"{rat}.se", "se_nonpositive", f"se = {se}")
            if sd is not None and sd < 0:
                add("fail", f"{rat}.sd", "sd_negative", f"sd = {sd}")
            for f, v in (("n", n), ("n_obs", n_obs)):
                if v is not None and v <= 0:
                    add("fail", f"{rat}.{f}", "n_nonpositive", f"{f} = {v}")
            if et == "ratio":
                if ev is not None and ev <= 0:
                    add("fail", f"{rat}.effect_value", "ratio_nonpositive", f"a ratio of {ev}")
                if (lo is not None and lo <= 0) or (hi is not None and hi <= 0):
                    add("fail", f"{rat}.ci_low", "ratio_nonpositive", f"a ratio with an interval bound ≤ 0: [{lo}, {hi}]")
            if et == "percent_change" and ev is not None and ev < -100:
                add("fail", f"{rat}.effect_value", "percent_below_minus_100", f"a percent change of {ev}")
            if et == "standardized_difference" and ev is not None and abs(ev) > 3:
                add("warn", f"{rat}.effect_value", "implausible_smd", f"a standardised difference of {ev}: check the scale and the denominator")
            # the p-value against the 95% interval (a null of 0 for differences, 1 for ratios)
            if p is not None and lo is not None and hi is not None and (et in DIFF_TYPES or et == "ratio") and abs(p - 0.05) > 0.01:
                null = 1.0 if et == "ratio" else 0.0
                covers = lo < null < hi
                if p < 0.05 and covers:
                    add("warn", f"{rat}.p_value", "p_ci_inconsistent", f"p = {p} but the interval [{lo}, {hi}] covers {null:g}")
                if p > 0.05 and not covers and lo != null and hi != null:
                    hint = " (it covers 1: a ratio coded as a difference?)" if et != "ratio" and lo < 1 < hi else ""
                    add("warn", f"{rat}.p_value", "p_ci_inconsistent", f"p = {p} but the interval [{lo}, {hi}] excludes {null:g}{hint}")
            if "sign corrected:" in str(value_of(r.get("result_notes")) or ""):
                add("info", f"{rat}.effect_value", "sign_corrected", "the sign of the percent change was corrected from the two arms' means (see result_notes)")
            vs = value_of(r.get("vs_arm"))
            if vs is None:
                # GRIM on the reference arm's own mean
                if m_t is not None and n is not None and value_of(r.get("measure_kind")) in COUNT_KINDS:
                    d = _decimals(m_t, value_of(r.get("stats_quote")) or "")
                    if not grim_ok(m_t, n_obs or n, d):
                        add("warn", f"{rat}.mean", "grim_inconsistent", f"a mean of {m_t} over {n_obs or n} integer counts cannot round to {d} decimals (GRIM)")
                continue
            k = (value_of(r.get("measure")) or "").strip().lower(), (value_of(r.get("subgroup")) or "full sample").strip().lower(), (value_of(r.get("horizon")) or "").strip().lower()
            b = base_rows.get((vs, k)) or {}
            m_c, s_c, n_c = (_num(value_of(b.get(x))) for x in ("mean", "sd", "n"))
            if m_t is not None and n is not None and value_of(r.get("measure_kind")) in COUNT_KINDS:
                d = _decimals(m_t, value_of(r.get("stats_quote")) or "")
                if not grim_ok(m_t, n_obs or n, d):
                    add("warn", f"{rat}.mean", "grim_inconsistent", f"a mean of {m_t} over {n_obs or n} integer counts cannot round to {d} decimals (GRIM)")
            if m_t is not None and m_c not in (None, 0) and ev is not None:
                diff = m_t - m_c
                if et == "percent_change":
                    implied = diff / abs(m_c) * 100
                    tol = max(2.0, 0.25 * abs(implied))
                    if abs(abs(implied) - abs(ev)) > tol:
                        if abs(abs(implied) - abs(ev) * 100) <= max(2.0, 0.1 * abs(implied)):
                            add("fail", f"{rat}.effect_value", "percent_as_proportion", f"effect_value {ev} is a proportion: the means imply {implied:.1f} percent")
                        else:
                            add("warn", f"{rat}.effect_value", "percent_vs_means", f"a percent change of {ev} but the means {m_t} vs {m_c} imply {implied:.1f}")
                    elif implied * ev < 0 and abs(ev) > tol / 2:
                        add("fail", f"{rat}.effect_value", "sign_disagrees", f"a percent change of {ev:+g} but the means go from {m_c} to {m_t} ({implied:+.1f}%): a reduction printed as a positive number")
                elif et == "mean_difference" and abs(diff) > 1e-9:
                    d = max(_decimals(m_t, value_of(r.get("stats_quote")) or ""), _decimals(m_c, value_of(b.get("stats_quote")) or ""))
                    if abs(abs(ev) - abs(diff)) > max(0.05 * abs(diff), 1.5 * 10 ** -d):
                        hint = " (a proportion where the means are percent?)" if abs(abs(ev) * 100 - abs(diff)) <= max(0.05 * abs(diff), 1.5 * 10 ** -d) else ""
                        add("warn", f"{rat}.effect_value", "effect_vs_means", f"a raw difference of {ev} but the means {m_t} vs {m_c} differ by {diff:g}{hint}")
            g = hedges_g(m_t, m_c, sd, s_c, n, n_c)
            if g is not None and abs(g) > 3:
                add("warn", f"{rat}.sd", "implausible_g", f"Hedges' g from the arms' means, SDs and n is {g:.2f}: an SD this small beside the means is usually a standard error")
    return issues


def categories(rec):
    """Values of coded fields in the taxonomy, or `other` with a proposed term."""
    issues = []
    for path, v, cell, parent in cells(rec):
        if v["type"] not in ("enum", "multi") or cell is None:
            continue
        val = value_of(cell)
        if val is None:
            continue
        codes = {o["code"] for o in v["options"]}
        retired = T.RETIRED.get(v["field"], {})
        vals = val if isinstance(val, list) else [val]
        for x in vals:
            if x in retired and x not in codes:                   # a code of an earlier version of the option set, until the rerun
                issues.append({"path": path, "code": "retired_code", "severity": "info",
                               "message": f"{x!r} is a retired category of {v['field']}" + (f" (now {retired[x]})" if retired[x] else "")})
            elif x not in codes:
                issues.append({"path": path, "code": "not_in_options", "severity": "fail",
                               "message": f"{x!r} is not a category of {v['field']}"})
            elif x == "other" and v["open"] and not (isinstance(cell, dict) and (cell.get("proposed") or "").strip()):
                issues.append({"path": path, "code": "other_without_term", "severity": "warn",
                               "message": f"{v['field']} is other without a proposed term"})
    return issues


def confidence(rec):
    """Low ratings, as issues (they route the paper)."""
    issues = []

    def scan(node, at):
        for g, c in ((node or {}).get("confidence") or {}).items():
            if (c or {}).get("level") == "low":
                issues.append({"path": f"{at}.confidence.{g}", "code": "low_confidence", "severity": "fail",
                               "message": (c or {}).get("notes") or "low confidence"})
    scan(rec.get("study"), "study")
    for i, t in enumerate(rec.get("tasks") or []):
        scan(t, f"tasks[{i}]")
        for j, a in enumerate(t.get("arms") or []):
            scan(a, f"tasks[{i}].arms[{j}]")
        for j, r in enumerate(t.get("results") or []):
            scan(r, f"tasks[{i}].results[{j}]")
    return issues


def quote_issues(quotes):
    return [{"path": q["path"], "code": "quote_not_found", "severity": "fail",
             "message": f"quote not found in the PDF text (p. {q['page']}): \"{q['quote'][:120]}\""}
            for q in quotes if q["check"] not in FOUND_ALL]


def measure_kinds(rec):
    """A performance outcome's finding type follows from its measure kind; a kind on an outcome of
    another class is spurious."""
    issues = []
    for ti, t in enumerate(rec.get("tasks") or []):
        for ri, r in enumerate(t.get("results") or []):
            kind, cls, ft = value_of(r.get("measure_kind")), value_of(r.get("outcome_class")), value_of(r.get("finding_type"))
            at = f"tasks[{ti}].results[{ri}]"
            if kind and cls != "performance":
                issues.append({"path": f"{at}.measure_kind", "code": "kind_off_performance", "severity": "warn",
                               "message": f"measure_kind {kind!r} on a {cls} outcome"})
            elif kind in T.KIND_FINDING and ft != T.KIND_FINDING[kind]:
                issues.append({"path": f"{at}.finding_type", "code": "kind_finding_mismatch", "severity": "warn",
                               "message": f"finding_type {ft!r} does not follow from measure_kind {kind!r} ({T.KIND_FINDING[kind]})"})
    return issues


def run_all(rec, quotes, pages=None, rpages=None):
    return quote_issues(quotes) + numbers_in_quotes(rec, pages, rpages) + structure(rec) + plausibility(rec) + categories(rec) + measure_kinds(rec) + confidence(rec)


def review_reasons(issues):
    fails = [i for i in issues if i["severity"] == "fail"]
    codes = {}
    for i in fails:
        codes[i["code"]] = codes.get(i["code"], 0) + 1
    return "; ".join(f"{c} x{n}" if n > 1 else c for c, n in sorted(codes.items()))


# ------------------------------------------------------------------ selftest

def _selftest():
    rec = {"study": {"period_start_year": {"value": 2023, "quote": "q", "page": 1}, "period_start_month": 14,
                     "sample_size": {"value": 100, "quote": "100 participants", "page": 2},
                     "experimental_design": {"value": "across_person", "quote": "q", "page": 1},
                     "confidence": {"design": {"level": "low", "notes": "guess"}}},
           "tasks": [{"task_id": "T1",
                      "arms": [{"arm_id": "C", "is_baseline": True, "n_arm": {"value": 60, "quote": "60", "page": 1},
                                "control_type": {"value": "no_ai_concurrent", "items": [], "proposed": None}},
                               {"arm_id": "T1", "is_baseline": False, "n_arm": {"value": 60, "quote": "60", "page": 1},
                                "control_type": {"value": "other_ai", "items": [], "proposed": None}}],
                      "results": [
                          {"arm": "C", "vs_arm": None, "measure": "time (min)", "subgroup": "full sample", "horizon": None,
                           "n": 60, "mean": 30.0, "sd": 5.0, "stats_quote": "30.0 (5.0) n=60", "stats_page": 3,
                           "effect_value": None, "se": None, "ci_low": None, "ci_high": None, "p_value": None, "effect_reported": None,
                           "is_main": False, "contrast_type": None, "effect_type": None},
                          {"arm": "T1", "vs_arm": "C", "measure": "time (min)", "subgroup": "full sample", "horizon": None,
                           "n": 70, "mean": 20.0, "sd": 5.0, "stats_quote": "20.0 (5.0) n=70", "stats_page": 3,
                           "effect_reported": "-10 min", "effect_value": 10.0, "effect_type": {"value": "mean_difference", "proposed": None},
                           "se": 1.0, "ci_low": 8.0, "ci_high": 12.0, "p_value": 1.5, "effect_quote": "difference of 10 minutes (SE 1.0), CI [8, 12]", "effect_page": 3,
                           "n_obs": 50, "is_main": True, "contrast_type": {"value": "ai_vs_ai", "proposed": None}},
                          {"arm": "T1", "vs_arm": "C", "measure": "time (min)", "subgroup": "full sample", "horizon": None,
                           "n": None, "mean": None, "sd": None, "effect_reported": "-9", "effect_value": -9.0, "effect_type": {"value": "mean_difference", "proposed": None},
                           "effect_quote": "-9 with controls", "effect_page": 4, "is_main": True, "contrast_type": {"value": "other", "proposed": ""},
                           "se": None, "ci_low": None, "ci_high": None, "p_value": None},
                          {"arm": "T9", "vs_arm": "C", "measure": "quality", "subgroup": "full sample", "horizon": None,
                           "n": 70, "mean": 4.0, "sd": None, "stats_quote": "mean 4.1", "stats_page": 5, "effect_value": None,
                           "se": None, "ci_low": None, "ci_high": None, "p_value": None, "effect_reported": None, "is_main": False,
                           "contrast_type": {"value": "ai_vs_no_ai", "proposed": None}, "effect_type": None}]}]}
    issues = numbers_in_quotes(rec) + structure(rec) + categories(rec) + confidence(rec)
    codes = sorted(i["code"] for i in issues)
    # plausibility, scale and granularity on a second task
    rec2 = {"study": {}, "tasks": [{"task_id": "T2", "arms": [{"arm_id": "C", "is_baseline": True}, {"arm_id": "T", "is_baseline": False}], "results": [
        {"arm": "C", "vs_arm": None, "measure": "commits", "subgroup": "full sample", "horizon": None, "measure_kind": "output_count",
         "n": 50, "mean": 10.0, "sd": 0.2, "stats_quote": "10.0 (0.2)", "effect_type": None},
        {"arm": "T", "vs_arm": "C", "measure": "commits", "subgroup": "full sample", "horizon": None, "measure_kind": "output_count",
         "n": 20, "mean": 3.37, "sd": 0.2, "stats_quote": "3.37 (0.2)", "effect_value": 5.0, "effect_type": {"value": "mean_difference", "proposed": None},
         "se": 0.0, "ci_low": -1.0, "ci_high": 1.0, "p_value": 0.01},
        {"arm": "T", "vs_arm": "C", "measure": "commits", "subgroup": "full sample", "horizon": None, "n": 50, "mean": 12.0, "sd": 0.2,
         "stats_quote": "12.0 (0.2)", "effect_value": 0.2, "effect_type": {"value": "percent_change", "proposed": None}},
        {"arm": "T", "vs_arm": "C", "measure": "commits", "subgroup": "men", "horizon": None, "effect_value": -0.5, "effect_type": {"value": "ratio", "proposed": None}},
        {"arm": "T", "vs_arm": "C", "measure": "commits", "subgroup": "women", "horizon": None, "effect_value": 4.5, "effect_type": {"value": "standardized_difference", "proposed": None}},
        {"arm": "T", "vs_arm": "C", "measure": "commits", "subgroup": "old", "horizon": None, "effect_value": -120, "effect_type": {"value": "percent_change", "proposed": None}}]}]}
    codes2 = sorted(i["code"] for i in plausibility(rec2))
    for w in ("se_nonpositive", "p_ci_inconsistent", "grim_inconsistent", "effect_vs_means", "implausible_g", "percent_as_proportion", "ratio_nonpositive",
              "implausible_smd", "percent_below_minus_100"):
        assert w in codes2, f"missing {w}; got {codes2}"
    assert grim_ok(3.35, 20, 2) and not grim_ok(3.37, 20, 2) and grim_ok(3.37, 1000, 2)
    want = ["arm_unknown", "arm_sample_missing", "bad_date", "contrast_mismatch", "control_type_on_treatment", "duplicate_main",
            "low_confidence", "n_arm_exceeds_sample", "n_exceeds_arm", "n_obs_below_n", "no_baseline_row",
            "no_estimand_type", "number_not_in_quote", "other_without_term", "p_out_of_range", "sign_disagrees"]
    missing = [w for w in want if w not in codes]
    assert not missing, f"missing {missing}; got {codes}"
    assert [normalize_date(x) for x in ("Jan 2022", "March 15, 2023", "2023/03", 2023, "2024-11-11", "15 Apr 2024", "spring 2023")] \
        == ["2022-01", "2023-03-15", "2023-03", "2023", "2024-11-11", "2024-04-15", "spring 2023"]
    assert number_in_quote(0.41, "an effect of 0.41 SDs") and number_in_quote(40, "by 40%") \
        and number_in_quote(0.4, "by 40%") and number_in_quote(1475, "n = 1,475 agents") \
        and not number_in_quote(0.4, "by 10.45") and number_in_quote(-0.18, "−0.18 (0.05)") \
        and number_in_quote(130, "0.52 129 5.68 0.61 130 4.38 0.45") and number_in_quote(0.09, "GPT only 0.090*** (0.021)") \
        and number_in_quote(2260, "Timing 125 1,571 920 119 1,853 995 129 2,260 917") and not number_in_quote(130, "0.61130 4.38") \
        and number_in_quote(-407.329, "GPT only - 407.329*** (121.833)")
    print(f"selftest ok: {len(issues)} issues on the synthetic record: {codes}")


def main() -> int:
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--selftest", action="store_true")
    a = ap.parse_args()
    if a.selftest:
        _selftest()
    return 0


if __name__ == "__main__":
    sys.exit(main())
