#!/usr/bin/env python3
"""Deterministic checks over the pass files of one paper: do the cells the estimates cite exist in the transcribed
exhibits, is every number where the estimate says it is, which rows and columns of a table in use were never
extracted, which arm × outcome cells of the estimand grid are empty, which estimates duplicate a cell or each other,
and whether the reported statistics agree with each other (the interval against the SE on the raw or, for a ratio,
the log scale; p, stars, inequalities and the t or z statistic against effect/se, within what the printed rounding
allows), with the table (the SE row, the Observations row, the note's parentheses convention) and with the two arms'
SDs and n (an SE equal to sqrt(sd² + sd²) means the SDs are SEs; a ± value without an SD/SE label; an SD below the SE),
and whether the sentence that states an estimate agrees with its sign. --triage scores every estimate from these codes
and its instability across runs.

    python3 -m scripts.extraction.pass_checks --rid RID [--rid …]   # print the issues of extracted papers
    python3 -m scripts.extraction.pass_checks --all                 # counts of every code over labeling/split/
    python3 -m scripts.extraction.pass_checks --triage --all        # labeling/split/triage.csv: one row per estimate, score = 2·fails + warns + unstable fields (+2 when a run lacks it)
    python3 -m scripts.extraction.pass_checks --selftest

Called by split.run() after the quote verification; the issues join the record's issue list and review.md.
"""
import argparse
import difflib
import json
import math
import re
import sys
from collections import Counter, defaultdict
from pathlib import Path

if __package__ in (None, ""):
    sys.path.insert(0, str(Path(__file__).resolve().parents[2]))
    __package__ = "scripts.extraction"

from . import checks as C  # noqa: E402

ROOT = Path(__file__).resolve().parents[2]
SPLIT = ROOT / "labeling" / "split"
NUMS = ("n_ref", "mean_ref", "sd_ref", "n_treat", "mean_treat", "sd_treat", "n_obs", "effect_value", "se", "ci_low", "ci_high", "p_value")
NUM_RE = re.compile(r"-?\d+(?:[.,]\d+)*(?:\.\d+)?")
STAT_ROW = re.compile(r"^\s*(observations?|n\b|obs\.?\b|num(ber)? of|no\. of|r[-\s]?2|r[-\s]?squared|adj\.?\s*r|constant|intercept|mean of (the )?dep|f[-\s]?stat|controls?\b|fixed effects|\w+ fe\b|clusters?\b|sample\b|notes?\b|log[-\s]?lik|aic\b|bic\b|wald|chi)", re.I)
SPEC_COL = re.compile(r"^\s*(se|s\.?e\.?|std\.?|standard error|p[-\s]?value|p\b|t[-\s]?stat|t\b|z\b|ci\b|95|n\b|obs|df|\(se\))", re.I)


def issue(sev, path, code, msg):
    return {"severity": sev, "path": path, "code": code, "message": msg}


def norm(s):
    s = str(s or "").lower().replace("−", "-")
    s = re.sub(r"[\*†‡§]+", "", s)
    s = re.sub(r"\s+", " ", s).strip()
    return s


def best_match(target, options, floor=0.85):
    """The index of the option matching the target: exact, then substring either way, then difflib."""
    t = norm(target)
    if not t:
        return None, None
    opts = [norm(o) for o in options]
    for i, o in enumerate(opts):
        if o == t:
            return i, "exact"
    for i, o in enumerate(opts):
        if o and (t in o or o in t) and min(len(o), len(t)) >= 3:
            return i, "substring"
    scores = [(difflib.SequenceMatcher(None, t, o).ratio(), i) for i, o in enumerate(opts) if o]
    if scores:
        r, i = max(scores)
        if r >= floor:
            return i, "fuzzy"
    return None, None


def exhibit_of(ex, name, page=None):
    """(kind, exhibit) for an exhibit's name as a source writes it: the id as written, else the id as normalised, else
    one that contains the other. A paper may print the same id twice (Table 1 of the text and Table 1 of the
    appendix; six of the 122 papers do), and two ids may normalise to one ("Table 1-1", "Table 11"): among several
    the one that starts on the source's page or last before it, else the nearest, and the first without a page
    (which was the rule for all until 30 Nov 2026: 12 main estimates of one paper were looked up in the wrong
    tables)."""
    n = norm(name).replace("table ", "table ").replace("tab. ", "table ")
    raw = " ".join(str(name or "").lower().split())
    every = [(kind, t) for kind in ("tables", "figures") for t in ex.get(kind) or []]

    def pick(cands):
        if len(cands) < 2 or page is None:
            return cands[0] if cands else None
        try:
            pg = int(page)
        except (TypeError, ValueError):
            return cands[0]
        paged = [(c, int(c[1]["page"])) for c in cands if isinstance(c[1].get("page"), (int, float))]
        if not paged:
            return cands[0]
        before = [x for x in paged if x[1] <= pg]
        return (max(before, key=lambda x: x[1]) if before else min(paged, key=lambda x: abs(x[1] - pg)))[0]

    for same in (lambda t: " ".join(str(t.get("id") or "").lower().split()) == raw and bool(raw),
                 lambda t: norm(t.get("id")) == n,
                 lambda t: bool(norm(t.get("id")) and n and (norm(t.get("id")) in n or n in norm(t.get("id"))))):
        hit = pick([c for c in every if same(c[1])])
        if hit:
            return hit
    return None, None


def first_number(*vals):
    """The first value that is a number, or the first number printed in the first non-empty string (an effect cell "0.28*")."""
    for v in vals:
        if isinstance(v, (int, float)) and not isinstance(v, bool):
            return float(v)
    for v in vals:
        if isinstance(v, str) and v.strip():
            m = NUM_RE.search(v.replace("−", "-").replace("–", "-"))
            if m:
                try:
                    return float(m.group(0).replace(",", "."))
                except ValueError:
                    return None
            return None
    return None


def continuation_rows(rows, ri):
    """The row ri and the rows under it whose first cell is empty: one row label spanning several arms or sub-rows."""
    out = [ri]
    for j in range(ri + 1, len(rows)):
        r = rows[j]
        if not r or str(r[0]).strip() or not any(str(c).strip() for c in r[1:]):
            break
        out.append(j)
    return out


def resolve_source(ex, src, value=None):
    """{kind, table, panel_i, row_i, col_i, cell, how, codes}: where an estimate's source points in the exhibits. `value` (the effect
    as printed) picks the row when the cited row label spans several continuation rows, or when the label is in a later cell."""
    out = {"kind": None, "table": None, "panel_i": None, "row_i": None, "col_i": None, "cell": None, "codes": []}
    if not isinstance(src, dict) or not src.get("exhibit"):
        return out
    if norm(src["exhibit"]) in ("text", "main text", "body text", "abstract", "appendix text", "notes", "footnote"):
        out["kind"] = "text"; return out                       # a number quoted from the prose: checked by its text quote, not here
    kind, t = exhibit_of(ex, src["exhibit"], src.get("page"))
    if t is None:
        out["codes"].append("source_exhibit_unknown"); return out
    out["kind"], out["table"] = kind, t
    if kind != "tables":
        return out
    panels = t.get("panels") or []
    if not panels:
        out["codes"].append("source_row_unresolved"); return out
    pi = 0
    if src.get("panel") and len(panels) > 1:
        i, _ = best_match(src["panel"], [p.get("panel") or "" for p in panels], 0.6)
        if i is not None:
            pi = i
    out["panel_i"] = pi
    p = panels[pi]
    rows, header = p.get("rows") or [], p.get("header") or []
    if src.get("row"):
        ri, how = best_match(src["row"], [r[0] if r else "" for r in rows])
        if ri is None:
            # a row of another panel of the same table
            for j, q in enumerate(panels):
                rj, _ = best_match(src["row"], [r[0] if r else "" for r in q.get("rows") or []])
                if rj is not None:
                    pi, p, rows, header, ri = j, q, q.get("rows") or [], q.get("header") or [], rj
                    out["panel_i"] = j
                    break
        if ri is None:
            out["codes"].append("source_row_unresolved")
        out["row_i"] = ri
    if src.get("column") and header:
        ci, _ = best_match(src["column"], header, 0.7)
        if ci is None:
            out["codes"].append("source_column_unresolved")
        out["col_i"] = ci
    if out["row_i"] is not None and out["col_i"] is not None:
        cands = continuation_rows(rows, out["row_i"])
        if len(cands) > 1 and value not in (None, ""):
            hit = [j for j in cands if out["col_i"] < len(rows[j]) and C.number_in_quote(value, str(rows[j][out["col_i"]]))]
            if hit:
                out["row_i"] = hit[0]; out["codes"].append("source_row_continuation")
            else:
                lab = norm(src.get("row") or "")
                named = [j for j in cands if any(norm(c) and norm(c) in lab for c in rows[j][1:] if not NUM_RE.search(str(c)))]
                if named:
                    out["row_i"] = named[0]; out["codes"].append("source_row_continuation")
        if out["col_i"] < len(rows[out["row_i"]]):
            out["cell"] = rows[out["row_i"]][out["col_i"]]
    tp = t.get("page")
    if src.get("page") and tp and abs(int(src["page"]) - int(tp)) > 1:
        out["codes"].append("source_page_off")
    return out


def row_numbers(row):
    return " ".join(str(c) for c in (row or [])[1:])


def check_sources(ex, em):
    """Per estimate: the cited cell exists and prints the effect; every number sits in the row or its SE sibling."""
    issues, resolved = [], {}
    for e in em.get("estimates") or []:
        eid, src = e.get("estimate_id"), e.get("source") or {}
        r = resolve_source(ex, src, first_number(e.get("effect_value"), e.get("cell_as_printed"), e.get("effect_reported"))); resolved[eid] = r
        path = f"estimates[{eid}]"
        for code in r["codes"]:
            if code == "source_row_continuation":
                continue                                           # resolved to the continuation row; not an issue
            issues.append(issue("fail" if code == "source_exhibit_unknown" else "warn", path, code, f"{code.replace('_', ' ')}: {src}"))
        if r["kind"] != "tables" or r["row_i"] is None:
            continue
        rows = r["table"]["panels"][r["panel_i"]]["rows"]
        row = rows[r["row_i"]]
        sib = rows[r["row_i"] + 1] if r["row_i"] + 1 < len(rows) and (norm(rows[r["row_i"] + 1][0]).endswith("(se)") or norm(rows[r["row_i"] + 1][0]) == norm(row[0]) + " (se)") else None
        lab_i = r["row_i"]
        while lab_i > 0 and rows[lab_i] and not str(rows[lab_i][0]).strip():
            lab_i -= 1                                             # the labelled row of a continuation group
        group = [rows[j] for j in continuation_rows(rows, lab_i) if j != r["row_i"]]
        ev = e.get("effect_value")
        if r["cell"] is not None and ev not in (None, "") and not C.number_in_quote(ev, str(r["cell"])):
            issues.append(issue("fail", path, "source_cell_mismatch", f"effect {ev} is not printed in the cited cell “{r['cell']}” ({src.get('exhibit')}, row “{row[0]}”, column “{src.get('column')}”)"))
        hay = " ".join([row_numbers(row)] + [row_numbers(g) for g in group] + ([row_numbers(sib)] if sib else []))
        for k in ("se", "ci_low", "ci_high", "p_value", "mean_ref", "mean_treat", "sd_ref", "sd_treat"):   # the counts live in their own rows
            v = e.get(k)
            if v in (None, ""):
                continue
            if not C.number_in_quote(v, hay):
                issues.append(issue("warn", path, "number_not_in_source_row", f"{k} = {v} is not in the cited row “{row[0]}” nor its SE row"))
    return issues, resolved


def coefficient_rows(panel):
    """Indices of the rows that carry coefficients: rows followed by an SE row, else rows with 2+ numbers not a statistics row."""
    rows = panel.get("rows") or []
    out, has_se = [], False
    for i, r in enumerate(rows):
        nxt = rows[i + 1] if i + 1 < len(rows) else None
        if nxt and (norm(nxt[0]).endswith("(se)") or (len(nxt) > 1 and all(re.fullmatch(r"\s*[\(\[][^\)\]]*[\)\]]\s*", str(c)) for c in nxt[1:] if str(c).strip()))):
            out.append(i); has_se = True
    if has_se:
        return out, True
    for i, r in enumerate(rows):
        if r and not STAT_ROW.search(str(r[0])) and sum(1 for c in r[1:] if NUM_RE.search(str(c))) >= 2 and not norm(r[0]).endswith("(se)"):
            out.append(i)
    return out, False


def exhibit_coverage(ex, em, resolved):
    """Rows and columns of a panel in use that no estimate references."""
    issues = []
    ref = defaultdict(set)                                     # (table id, panel i) -> {(row_i, col_i)}
    for eid, r in resolved.items():
        if r["kind"] == "tables" and r["row_i"] is not None:
            ref[(r["table"]["id"], r["panel_i"])].add((r["row_i"], r["col_i"]))
    orphan = " ".join(norm(o.get("where")) for o in em.get("orphan_numbers") or [])
    tot = used = 0
    for t in ex.get("tables") or []:
        for pi, p in enumerate(t.get("panels") or []):
            coef, _ = coefficient_rows(p)
            hits = ref.get((t["id"], pi), set())
            hit_rows = {ri for ri, _ in hits}
            if not (hit_rows & set(coef)):
                continue                                       # the panel is not in use
            rows, header = p.get("rows") or [], p.get("header") or []
            tot += len(coef); used += len(set(coef) & hit_rows)
            for ri in coef:
                if ri not in hit_rows:
                    label = str(rows[ri][0])
                    sev = "info" if norm(label) and norm(label) in orphan else "warn"
                    issues.append(issue(sev, f"exhibits[{t['id']}].panels[{pi}].rows[{ri}]", "exhibit_row_unreferenced", f"row “{label}” of {t['id']}{(' ' + p['panel']) if p.get('panel') else ''} carries coefficients but no estimate cites it"))
            spec_cols = [ci for ci, h in enumerate(header) if ci > 0 and not SPEC_COL.search(str(h))]
            hit_cols = {ci for _, ci in hits if ci is not None}
            for ci in spec_cols:
                if ci not in hit_cols:
                    issues.append(issue("warn", f"exhibits[{t['id']}].panels[{pi}].header[{ci}]", "exhibit_column_unreferenced", f"column “{header[ci]}” of {t['id']}{(' ' + p['panel']) if p.get('panel') else ''} is never cited although the panel is in use"))
        if t.get("check") not in (None, "", "table_cells", "empty") and t.get("cells_checked"):
            issues.append(issue("warn", f"exhibits[{t['id']}]", "exhibit_unverified", f"{t['id']}: {t.get('cells_found')} of {t.get('cells_checked')} transcribed cells found on the page"))
    return issues, {"coefficient_rows_in_use": tot, "referenced": used, "ratio": (used / tot) if tot else None}


def grid_gaps(es, em):
    issues = []
    ests = em.get("estimates") or []
    by_estimand = defaultdict(list)
    for e in ests:
        by_estimand[e.get("estimand_id")].append(e)
    known = {x.get("estimand_id") for x in es.get("estimands") or []}
    unmatched = {x.get("estimand_id") for x in em.get("unmatched_estimands") or []}
    for e in ests:
        if e.get("estimand_id") not in known:
            issues.append(issue("fail", f"estimates[{e.get('estimate_id')}]", "estimate_unknown_estimand", f"estimand {e.get('estimand_id')} is not in pass a"))
    for x in es.get("estimands") or []:
        eid = x.get("estimand_id")
        if eid not in by_estimand and eid not in unmatched:
            issues.append(issue("warn", f"estimands[{eid}]", "estimand_unmapped", f"no estimate and not declared unmatched: {str(x.get('statement'))[:100]}"))
        elif eid in by_estimand and not any(e.get("role") == "main" for e in by_estimand[eid]):
            issues.append(issue("warn", f"estimands[{eid}]", "no_main", f"{len(by_estimand[eid])} estimates, none marked main"))
    # the grid: per task, every treatment arm × reference × outcome should have an estimand at some subgroup/horizon
    arms = es.get("arms") or []
    refs = [a for a in arms if a.get("is_reference")]
    pairs = {(x.get("task_id"), x.get("arm_id"), x.get("vs_arm_id"), x.get("outcome_id")) for x in es.get("estimands") or []}
    for t in es.get("tasks") or []:
        tid = t.get("task_id")
        t_arms = [a for a in arms if tid in (a.get("task_ids") or [])] or arms
        t_refs = [a for a in t_arms if a.get("is_reference")] or refs
        t_out = {x.get("outcome_id") for x in es.get("estimands") or [] if x.get("task_id") == tid}
        for a in t_arms:
            if a.get("is_reference"):
                continue
            for r in t_refs:
                for o in t_out:
                    if (tid, a.get("arm_id"), r.get("arm_id"), o) not in pairs:
                        issues.append(issue("info", f"estimands[{tid}]", "grid_gap", f"task {tid}: no estimand for {a.get('arm_id')} vs {r.get('arm_id')} on {o}"))
    return issues


def duplicates(em, resolved):
    issues = []
    by_cell = defaultdict(list)
    for e in em.get("estimates") or []:
        r = resolved.get(e.get("estimate_id")) or {}
        if r.get("kind") == "tables" and r.get("row_i") is not None and r.get("col_i") is not None:
            by_cell[(r["table"]["id"], r["panel_i"], r["row_i"], r["col_i"])].append(e)
    same_cell = set()
    for key, es_ in by_cell.items():
        if len(es_) > 1:
            same = len({e.get("estimand_id") for e in es_}) == 1
            same_cell |= {e.get("estimate_id") for e in es_}
            issues.append(issue("warn" if same else "fail", f"estimates[{es_[0].get('estimate_id')}]", "duplicate_source_cell",
                                f"{len(es_)} estimates cite the same cell ({key[0]}, row {key[2]}, column {key[3]}): " + ", ".join(str(e.get("estimate_id")) for e in es_)))
    by_est = defaultdict(list)
    for e in em.get("estimates") or []:
        by_est[e.get("estimand_id")].append(e)
    for eid, es_ in by_est.items():
        seen = {}
        for e in es_:
            sig = tuple(e.get(k) for k in NUMS)
            if any(v not in (None, "") for v in sig) and sig in seen:
                issues.append(issue("warn", f"estimates[{e.get('estimate_id')}]", "duplicate_estimate", f"same numbers as {seen[sig]} under estimand {eid}"))
            seen.setdefault(sig, e.get("estimate_id"))
    # the same numbers (two or more of them) under different estimands, from different cells: one estimate copied to two outcomes
    by_sig = defaultdict(list)
    for e in em.get("estimates") or []:
        sig = tuple(num(e.get(k)) for k in SIG_FIELDS)
        if sum(v is not None for v in sig) >= 2:
            by_sig[sig].append(e)
    for sig, es_ in by_sig.items():
        ids = {e.get("estimand_id") for e in es_}
        if len(ids) > 1 and not all(e.get("estimate_id") in same_cell for e in es_):
            shown = ", ".join(f"{k} = {v:g}" for k, v in zip(SIG_FIELDS, sig) if v is not None)
            issues.append(issue("warn", f"estimates[{es_[0].get('estimate_id')}]", "duplicate_numbers_across_estimands",
                                f"the same numbers ({shown}) under estimands {', '.join(sorted(str(i) for i in ids))}: " + ", ".join(str(e.get("estimate_id")) for e in es_)))
    return issues


def num(v):
    try:
        return float(str(v).replace(",", "").replace("−", "-"))
    except (TypeError, ValueError):
        return None


SIG_FIELDS = ("effect_value", "se", "ci_low", "ci_high", "p_value", "mean_treat", "sd_treat", "mean_ref")
SIGNED_TYPES = {"mean_difference", "regression_coefficient", "difference_in_differences", "interaction", "percent_change", "elasticity"}
STAR_DEFAULT = {3: 0.01, 2: 0.05, 1: 0.1}                 # the usual convention, used one way only (fewer stars than printed)
_CUT = r"(0?\.\d+|\d+(?:\.\d+)?\s*%)"
STAR_LIST = re.compile(r"(\*{1,3})\s*,\s*(\*{1,3})\s*(?:,|and|&)\s*(\*{1,3})[^.;]*?" + _CUT + r"\s*,\s*" + _CUT + r"\s*,?\s*(?:and|&)?\s*" + _CUT, re.I)
STAR_CONV = re.compile(r"(\*{1,3})\s*[:=]?\s*(?:denotes?|indicates?|significan\w*|p)?\s*(?:<|≤|at|below|the)?\s*(?:the\s+)?" + _CUT, re.I)
STAR_CONV2 = re.compile(r"p\s*(?:<|≤)\s*" + _CUT + r"\s*[:=]?\s*\(?\s*(\*{1,3})", re.I)
PAREN_SE = re.compile(r"\b(standard errors?|s\.?\s?e\.?s?|SEs?)\b[^.;]{0,50}\b(in|within)\s+(parentheses|brackets|parenthesis)|\b(parentheses|brackets)\b[^.;]{0,50}\b(standard errors?|SEs?)\b", re.I)
PAREN_SD = re.compile(r"\b(standard deviations?|s\.?\s?d\.?s?|SDs?)\b[^.;]{0,50}\b(in|within)\s+(parentheses|brackets|parenthesis)|\b(parentheses|brackets)\b[^.;]{0,50}\b(standard deviations?|SDs?)\b", re.I)
SPREAD_LABEL = re.compile(r"\b(sd|s\.\s?d\.|std\.?|standard deviation|se|s\.\s?e\.|standard error|sem|std\.? ?err\w*|std\.? ?dev\w*|95% ci|confidence interval)\b", re.I)
PAREN_NUM = re.compile(r"[\(\[]\s*([-−]?\d[\d.,]*)\s*[\)\]]")
UP_WORDS = re.compile(r"\b(increas\w*|rais\w*|higher|rose|grew|grow\w*|boost\w*)\b", re.I)
DOWN_WORDS = re.compile(r"\b(reduc\w*|decreas\w*|lower\w*|fewer|declin\w*|dropp?\w*|fell|fall\w*|shrank)\b", re.I)
NEGATION = re.compile(r"\b(no|not|never|neither|nor|without)\b|n't", re.I)
STAT_RE = re.compile(r"^\s*(?:(F|chi[- ]?2|chi[- ]?sq\w*|wald|χ2?|[tz](?:[- ]?(?:stat\w*|value|ratio))?)\s*(?:\([^)]*\))?\s*[=:]?\s*)?([-−]?\d+(?:\.\d+)?)\s*$", re.I)


def _cut(s):
    try:
        return float(s.replace("%", "").strip()) / (100 if "%" in s else 1)
    except (TypeError, ValueError):
        return None


def star_convention(text):
    """{stars: cut} from a table's notes ("*** p<0.01, ** p<0.05, * p<0.1"; "*, **, *** denote significance at the
    10%, 5%, 1% level"); None when the notes do not state one (two cuts at least)."""
    conv = {}
    m = STAR_LIST.search(text or "")
    if m:
        for stars, cut in zip(m.group(1, 2, 3), m.group(4, 5, 6)):
            conv.setdefault(len(stars), _cut(cut))
    else:
        for m in STAR_CONV.finditer(text or ""):
            conv.setdefault(len(m.group(1)), _cut(m.group(2)))
        for m in STAR_CONV2.finditer(text or ""):
            conv.setdefault(len(m.group(2)), _cut(m.group(1)))
    conv = {k: v for k, v in conv.items() if v is not None and 0 < v < 0.5}
    return conv if len(conv) >= 2 else None


def parse_p(s):
    """('stars', k) | ('lt', cut) | ('eq', p) | ('ns', None) | None from a printed significance ("***", "<0.01", "p = .03", "n.s.")."""
    if s in (None, ""):
        return None
    s = str(s).strip().replace("−", "-")
    if re.fullmatch(r"\*{1,3}", s):
        return ("stars", len(s))
    m = re.search(r"(?:^|\bp\s*)(?:<|≤|<=|below)\s*" + _CUT, s, re.I)
    if m:
        return ("lt", _cut(m.group(1)))
    m = re.fullmatch(r"[\[\(]?\s*(?:p\s*[=:]?\s*)?(0?\.\d+|1\.0+|0|1)\s*[\]\)]?", s, re.I)
    if m:
        return ("eq", float(m.group(1)))
    if re.fullmatch(r"n\.?\s?s\.?|not significant|insignificant", s, re.I):
        return ("ns", None)
    return None


def implied_p(ev, se, n_obs=None):
    """Two-sided p from effect/se: Student t with n_obs − 2 degrees of freedom when n_obs is known, else normal."""
    z = abs(ev / se)
    if n_obs and n_obs > 2:
        try:
            from scipy import stats
            return float(2 * stats.t.sf(z, n_obs - 2))
        except Exception:                                      # pragma: no cover
            pass
    return math.erfc(z / math.sqrt(2))


def _dec(printed, v):
    """Decimals of a number as printed (the string when given, else the float's own)."""
    m = re.search(r"[-−]?\d+\.(\d+)", str(printed or ""))
    if m:
        return len(m.group(1))
    s = f"{float(v):g}"
    return len(s.split(".")[1]) if "." in s else 0


def z_bounds(e, ev, se):
    """The range of |effect/se| allowed by the rounding of the two printed numbers (half a unit of the last digit each)."""
    h_ev = 0.5 * 10 ** -_dec(e.get("cell_as_printed") or e.get("effect_reported"), ev)
    h_se = 0.5 * 10 ** -_dec(e.get("se_cell_as_printed"), se)
    a = abs(ev)
    lo = max(a - h_ev, 0.0) / (se + h_se)
    hi = (a + h_ev) / max(se - h_se, 1e-12)
    return lo, hi


def p_range(e, ev, se, n_obs):
    """[smallest, largest] two-sided p consistent with the rounding of effect and se."""
    z_lo, z_hi = z_bounds(e, ev, se)
    return implied_p(z_hi * se, se, n_obs), implied_p(z_lo * se, se, n_obs)


def significance_issues(e, path, p, implied, conv):
    """The printed significance (stars, an inequality, a p given only as text, 'n.s.') against the p the effect and
    its standard error imply; the table's own star convention when its notes state one, else the usual one."""
    out = []
    rep = parse_p(e.get("p_reported"))
    if rep is None:
        tail = re.search(r"(\*{1,3})\s*$", str(e.get("cell_as_printed") or e.get("effect_reported") or ""))
        if tail:
            rep = ("stars", len(tail.group(1)))
    if rep is None or implied is None:
        return out
    kind, v = rep
    used = conv or STAR_DEFAULT
    p_min, p_max = implied                                    # what the rounding of effect and se allows
    shown = f"p ≈ {p_min:.3g}" if p_min == p_max else f"p between {p_min:.3g} and {p_max:.3g}"
    if kind == "eq" and p is None and v is not None:
        if cutoff_disagreement(v, p_min) and cutoff_disagreement(v, p_max):
            out.append(issue("warn", path, "p_se_inconsistent", f"p printed as {e.get('p_reported')!r} but effect/se implies {shown}"))
    elif kind == "lt" and v:
        if p_min > 2 * v:
            out.append(issue("warn", path, "stars_se_inconsistent", f"p < {v:g} printed but effect/se implies {shown}"))
    elif kind == "stars":
        cut = used.get(v)
        if cut and p_min > 2 * cut:
            out.append(issue("warn", path, "stars_se_inconsistent", f"{'*' * v} (p < {cut:g}{'' if conv else ', the usual convention'}) but effect/se implies {shown}"))
        nxt = used.get(v + 1) if conv else None
        if nxt and p_max < nxt / 2:
            out.append(issue("warn", path, "stars_se_inconsistent", f"{'*' * v} but effect/se implies {shown}, below the {'*' * (v + 1)} cut {nxt:g}"))
    elif kind == "ns" and p_max < 0.025:
        out.append(issue("warn", path, "stars_se_inconsistent", f"printed as not significant but effect/se implies {shown}"))
    return out


def cutoff_disagreement(p, implied):
    """Whether a reported p and the implied one fall on different sides of 0.01, 0.05 or 0.1 (with a margin), or differ
    threefold above 0.1."""
    for cut in (0.01, 0.05, 0.1):
        if (implied < cut) != (p < cut) and abs(implied - cut) > 0.3 * cut and abs(p - cut) > 0.3 * cut:
            return True
    return p > 0.1 and implied > 0.1 and (p / implied > 3 or implied / p > 3)


def spread_issues(e, path, ev, se, r):
    """Standard deviations against standard errors: a reported SE against sqrt(sd²/n + sd²/n) of the two arms (a
    raw difference's SE should be near it; equality with sqrt(sd² + sd²) means the 'SDs' are SEs); an SD below the
    SE of the difference; a ± value with no SD/SE label; a parenthesised value read against the table's stated
    convention ("standard errors in parentheses")."""
    out = []
    sd_t, sd_c, n_t, n_c = (num(e.get(k)) for k in ("sd_treat", "sd_ref", "n_treat", "n_ref"))
    sds = [x for x in (sd_t, sd_c) if x is not None]
    if se and se > 0 and sd_t is not None and sd_c is not None and sd_t >= 0 and sd_c >= 0:
        if n_t and n_c and n_t >= 2 and n_c >= 2:
            naive = math.sqrt(sd_t ** 2 / n_t + sd_c ** 2 / n_c)
            as_se = math.sqrt(sd_t ** 2 + sd_c ** 2)
            if as_se > 0 and abs(se - as_se) / se < 0.1 and naive > 0 and abs(se - naive) / se > 0.5:
                out.append(issue("fail", path, "sd_looks_like_se", f"se {se:g} equals sqrt(sd_treat² + sd_ref²): the values in sd_treat/sd_ref ({sd_t:g}, {sd_c:g}) are standard errors of the arm means, not SDs"))
            elif e.get("effect_type") == "mean_difference" and naive > 0 and not 0.5 <= se / naive <= 2.0:
                out.append(issue("warn", path, "se_vs_sd_inconsistent", f"se {se:g} but the arms' SDs and n give sqrt(sd²/n + sd²/n) = {naive:.3g}"))
        if max(sd_t, sd_c) < se * (1 - 1e-9):
            out.append(issue("warn", path, "sd_below_se", f"both SDs ({sd_t:g}, {sd_c:g}) are below the SE of the difference {se:g}: an SD of the outcome cannot be, an SE of a mean can"))
    printed = " ".join(str(e.get(k) or "") for k in ("cell_as_printed", "se_cell_as_printed", "effect_reported", "quote"))
    t = r.get("table") if r.get("kind") == "tables" else None
    notes = f"{(t or {}).get('caption') or ''} {(t or {}).get('notes') or ''}"
    if "±" in printed and (sds or se is not None):
        labels = notes
        if t is not None and r.get("row_i") is not None:
            p_ = t["panels"][r["panel_i"]]; row = p_["rows"][r["row_i"]]
            labels += " " + " ".join(p_.get("header") or []) + " " + str(row[0] if row else "")
        if not SPREAD_LABEL.search(labels + " " + str(e.get("quote") or "")):
            out.append(issue("warn", path, "pm_unlabelled", "a ± value with no SD or SE label in the table: check which it is before it enters a standardised difference"))
    if t is not None and r.get("row_i") is not None:
        se_paren, sd_paren = bool(PAREN_SE.search(notes)), bool(PAREN_SD.search(notes))
        if se_paren != sd_paren:
            rows = t["panels"][r["panel_i"]]["rows"]; ri = r["row_i"]
            cells = " ".join(str(c) for c in rows[ri][1:]) + (" " + " ".join(str(c) for c in rows[ri + 1][1:]) if ri + 1 < len(rows) else "")
            parens = [num(m.group(1)) for m in PAREN_NUM.finditer(cells.replace("−", "-"))]
            parens = [x for x in parens if x is not None]
            if se_paren and sds:
                hit = [x for x in sds if any(abs(x - y) <= 1e-9 * max(1, abs(y)) for y in parens)]
                if hit:
                    out.append(issue("fail", path, "sd_from_se_parentheses", f"the table's note says standard errors are in parentheses; the parenthesised {hit[0]:g} was read as an SD"))
            if sd_paren and se is not None and any(abs(se - y) <= 1e-9 * max(1, abs(y)) for y in parens):
                out.append(issue("fail", path, "se_from_sd_parentheses", f"the table's note says standard deviations are in parentheses; the parenthesised {se:g} was read as an SE"))
    return out


def sign_issue(e, path, ev):
    """The sign of the effect against the sentence that states it, when that sentence uses words of one direction only."""
    tq = str(e.get("text_quote") or "")
    et = e.get("effect_type")
    if not tq or ev in (None, 0) or e.get("sign_as_printed") == "effect_of_removal" or not (et in SIGNED_TYPES or et == "ratio"):
        return None
    up, down = bool(UP_WORDS.search(tq)), bool(DOWN_WORDS.search(tq))
    ctx = " ".join(str(e.get(k) or "") for k in ("effect_units",)) + " " + " ".join(str((e.get("source") or {}).get(k) or "") for k in ("row", "column"))
    if up == down or NEGATION.search(tq) or UP_WORDS.search(ctx) or DOWN_WORDS.search(ctx):
        return None
    sign = (ev - 1) if et == "ratio" or e.get("effect_scale") == "ratio" else ev      # an incidence rate ratio under a difference-in-differences
    if (sign > 0 and down) or (sign < 0 and up):
        return issue("warn", path, "sign_vs_text", f"effect {ev:g} but the sentence says it went {'down' if down else 'up'}: “{tq[:100]}”")
    return None


def stats_consistency(em, resolved):
    issues = []
    for e in em.get("estimates") or []:
        eid = e.get("estimate_id"); path = f"estimates[{eid}]"
        ev, se, lo, hi, p, n_obs = (num(e.get(k)) for k in ("effect_value", "se", "ci_low", "ci_high", "p_value", "n_obs"))
        r = resolved.get(eid) or {}
        t = r.get("table") if r.get("kind") == "tables" else None
        if se and se > 0 and lo is not None and hi is not None and hi > lo:
            h = 0.5 * 10 ** -max(_dec(None, lo), _dec(None, hi)); h_se = 0.5 * 10 ** -_dec(e.get("se_cell_as_printed"), se)
            ratio = (hi - lo) / (2 * se)
            r_lo, r_hi = max(hi - lo - 2 * h, 0) / (2 * (se + h_se)), (hi - lo + 2 * h) / (2 * max(se - h_se, 1e-12))
            log_ratio = (math.log(hi) - math.log(lo)) / (2 * se) if e.get("effect_type") == "ratio" and lo > 0 else None
            if (r_hi < 1.9 or r_lo > 2.3) and not (log_ratio is not None and 1.9 <= log_ratio <= 2.3):
                hint = " (a 90% interval gives 1.64)" if r_lo <= 1.645 <= r_hi else (f" (log scale {log_ratio:.2f})" if log_ratio is not None else "")
                issues.append(issue("warn", path, "ci_se_inconsistent", f"(ci_high − ci_low)/(2·se) = {ratio:.2f}{hint}"))
        implied = p_range(e, ev, se, n_obs) if se and se > 0 and ev is not None else None
        if implied is not None and p is not None and cutoff_disagreement(p, implied[0]) and cutoff_disagreement(p, implied[1]):
            issues.append(issue("warn", path, "p_se_inconsistent", f"p = {p} but effect/se implies p between {implied[0]:.3g} and {implied[1]:.3g}"))
        if implied is not None:
            issues += significance_issues(e, path, p, implied, star_convention(f"{t.get('caption') or ''} {t.get('notes') or ''}") if t else None)
        m = STAT_RE.match(str(e.get("statistic") or "").replace("−", "-"))
        if m and se and se > 0 and ev is not None and not (m.group(1) or "").lower().startswith(("f", "chi", "wald", "χ")):
            t_rep = abs(float(m.group(2))); z_lo, z_hi = z_bounds(e, ev, se)
            if t_rep < z_lo - max(0.15, 0.1 * z_lo) or t_rep > z_hi + max(0.15, 0.1 * z_hi):
                issues.append(issue("warn", path, "t_se_inconsistent", f"statistic {e.get('statistic')!r} but effect/se = {abs(ev / se):.2f}"))
        er = e.get("effect_reported")
        if ev is not None and er not in (None, "") and not C.number_in_quote(e.get("effect_value"), str(er)):
            issues.append(issue("fail", path, "effect_reported_mismatch", f"effect_value {e.get('effect_value')} is not in effect_reported “{er}”"))
        issues += spread_issues(e, path, ev, se, r)
        si = sign_issue(e, path, ev)
        if si:
            issues.append(si)
        if t is not None and r.get("row_i") is not None and r.get("col_i") is not None:
            rows = t["panels"][r["panel_i"]]["rows"]; ri, ci = r["row_i"], r["col_i"]
            notes = f"{t.get('caption') or ''} {t.get('notes') or ''}"
            sd_in_parens = bool(PAREN_SD.search(notes)) and not PAREN_SE.search(notes)
            sib = rows[ri + 1] if ri + 1 < len(rows) and (norm(rows[ri + 1][0]).endswith("(se)") or (len(rows[ri + 1]) > ci and re.fullmatch(r"\s*\([^\)]*\)\s*", str(rows[ri + 1][ci] or "")))) else None
            if sib is not None and ci < len(sib) and not sd_in_parens:
                cell = str(sib[ci]); tv = num(re.sub(r"[\(\)\[\]\*]", "", cell))
                if se is not None and tv is not None and abs(tv - se) > 1e-6 * max(1, abs(se)) and not C.number_in_quote(e.get("se"), cell):
                    issues.append(issue("fail", path, "se_differs_from_table", f"se {e.get('se')} but the table prints “{cell}”"))
                elif se is None and tv is not None:
                    issues.append(issue("warn", path, "se_missing_from_table", f"the table prints an SE “{cell}” that the estimate does not carry"))
            if n_obs is not None:
                for row in rows:
                    if row and re.match(r"^\s*(observations?|n\b|obs\.?\b|no\. of obs)", str(row[0]), re.I) and ci < len(row):
                        tv = num(row[ci])
                        if tv is not None and abs(tv - n_obs) > 0.5:
                            issues.append(issue("warn", path, "n_obs_differs_from_table", f"n_obs {e.get('n_obs')} but the Observations row prints {row[ci]}"))
                        break
    return issues


RATIO_TYPE = re.compile(r"\bratio\b|\brelative risk\b", re.I)
DIFFERENCES = ("mean_difference", "regression_coefficient", "difference_in_differences")
FULL_SAMPLE = re.compile(r"^(|full sample|all|overall|pooled|whole sample|entire sample|all participants|total)$", re.I)


def scale_checks(es, em):
    """What an effect cannot be, and what the later reading of it needs (30 Nov 2026). A ratio at or below zero and a fall of
    more than 100% are impossible; a difference larger than the reference mean it is set against is a mismatch of units; a
    change beyond a factor of ten is checked by a person; two main estimates of one comparison cannot both be the treatment
    effect. For pass files that carry the fields (prompt f4f0947559 on): an effect without a scale, a main estimate that is not
    the contrast of the two arms, a reference mean that is not the reference arm's outcome mean, and an estimate for a subgroup
    or a horizon with nothing that places its cell."""
    issues = []
    estimand = {x.get("estimand_id"): x for x in es.get("estimands") or []}
    mains = defaultdict(list)
    by_estimand = defaultdict(list)
    for e in em.get("estimates") or []:
        by_estimand[e.get("estimand_id")].append(e)
    for e in em.get("estimates") or []:
        path, ev, mr = f"estimates[{e.get('estimate_id')}]", num(e.get("effect_value")), num(e.get("mean_ref"))
        et = f"{e.get('effect_type') or ''} {e.get('effect_type_proposed') or ''}"
        scale, x = e.get("effect_scale"), estimand.get(e.get("estimand_id")) or {}
        is_ratio = bool(RATIO_TYPE.search(et)) or scale == "ratio"
        ratio = None                                                   # the response ratio the effect stands for, where it has one
        if ev is not None:
            if is_ratio:
                if ev <= 0:
                    issues.append(issue("fail", path, "ratio_not_positive", f"a ratio printed as {ev:g}: a ratio is positive, and its null is one"))
                elif not re.search(r"odds|hazard", et, re.I):
                    ratio = ev
            elif e.get("effect_type") == "percent_change":
                if ev < -100:
                    issues.append(issue("fail", path, "change_below_minus_100", f"a percent change of {ev:g}: an outcome cannot fall by more than 100%"))
                else:
                    ratio = 1 + ev / 100
            elif e.get("effect_type") in DIFFERENCES:
                if scale == "log_points" or re.search(r"\blogs?\b", str(e.get("effect_units") or ""), re.I):
                    ratio = math.exp(ev) if abs(ev) < 50 else float("inf")
                elif mr is not None and mr > 0 and scale in (None, "outcome_units", "percentage_points"):
                    if ev < -mr:
                        issues.append(issue("warn", path, "difference_exceeds_reference_mean", f"effect {ev:g} against a reference mean of {mr:g}: the two are not in the same units, or the mean is not this outcome's"))
                    else:
                        ratio = 1 + ev / mr
            if ratio is not None and ratio > 0 and not 0.1 <= ratio <= 10:
                issues.append(issue("warn", path, "implausible_ratio", f"the effect amounts to a factor of {ratio:.3g} against the reference arm: check the units, the reference mean and whether a person did the work in both arms"))
        if e.get("role") == "main" and x:
            mains[(x.get("task_id"), x.get("arm_id"), x.get("vs_arm_id"), x.get("outcome_id"), x.get("subgroup") or "", x.get("horizon") or "")].append(e)
        if "effect_scale" in e:                                        # the fields of prompt f4f0947559
            if ev is not None and not scale:
                issues.append(issue("warn", path, "effect_scale_missing", "an effect without its scale: outcome units, percentage points, percent, log points, SD units, a ratio"))
            if e.get("role") == "main" and e.get("regressor") not in (None, "assignment") and any(o.get("regressor") == "assignment" for o in by_estimand[e.get("estimand_id")]):
                issues.append(issue("warn", path, "main_not_assignment", f"the main estimate is a coefficient on {e.get('regressor')} while the estimand has a contrast of the two arms"))
            if mr is not None and e.get("mean_ref_kind") in ("baseline", "pooled"):
                issues.append(issue("info", path, "mean_ref_not_outcome_mean", f"the reference mean is a {e['mean_ref_kind']} mean"))
            if e.get("effect_type") in DIFFERENCES and scale in ("outcome_units", "percentage_points") and mr is None and ev is not None:
                issues.append(issue("info", path, "no_reference_mean", "a difference in the outcome's units with no reference mean printed: no relative change can be read from it"))
            if x and (not FULL_SAMPLE.match(str(x.get("subgroup") or "").strip()) or x.get("horizon")) and not e.get("placement_quote"):
                issues.append(issue("info", path, "placement_missing", "an estimate for a subgroup or a horizon with no words that place its cell there"))
    for key, ests in mains.items():
        if len(ests) > 1:
            issues.append(issue("warn", f"estimates[{ests[0].get('estimate_id')}]", "several_main_for_one_contrast",
                                f"{len(ests)} main estimates for one task, arm pair, outcome, subgroup and horizon ({', '.join(str(e.get('estimate_id')) for e in ests)}): one of them is not the treatment effect"))
    return issues


def run_all(ex, es, em):
    """Every check; returns (issues, summary)."""
    issues, resolved = check_sources(ex, em)
    cov_issues, cov = exhibit_coverage(ex, em, resolved)
    issues += cov_issues + grid_gaps(es, em) + duplicates(em, resolved) + stats_consistency(em, resolved) + scale_checks(es, em)
    return issues, {"exhibit_coverage": cov, "codes": dict(Counter(i["code"] for i in issues))}


EST_LEVEL_SKIP = {"grid_gap", "exhibit_row_unreferenced", "exhibit_column_unreferenced", "exhibit_unverified", "estimand_unmapped", "no_main",
                  "runs_settled", "runs_unsettled", "runs_wording", "not_in_options", "other_without_term", "kind_off_performance",
                  "kind_finding_mismatch", "low_confidence", "no_results", "bad_date", "duplicate_task_id", "duplicate_arm_id",
                  "several_baselines", "no_baseline", "no_control_type", "baseline_ai_role", "control_type_on_treatment",
                  "arm_sample_missing", "n_arm_exceeds_sample", "task_count_differs", "not_in_all_runs", "runs_disagree"}


def triage(rid):
    """One row per estimate of the paper: the fail and warn codes that bear on it, the fields its runs disagree on,
    whether every run found it, and a score (2 per fail, 1 per warn, 1 per unstable field, 2 when a run lacks it)."""
    f = SPLIT / rid / "record.json"
    if not f.exists():
        return []
    rf = json.loads(f.read_text(encoding="utf-8")); rec = rf.get("record") or {}
    by_path, rows, meta = {}, {}, {}
    for i, t in enumerate(rec.get("tasks") or []):
        for j, r in enumerate(t.get("results") or []):
            eid = r.get("estimate_id") or r.get("estimate")
            by_path[f"tasks[{i}].results[{j}]"] = eid
            if eid:
                rows.setdefault(eid, []).append(r)
                meta.setdefault(eid, (t.get("task_id"), r.get("estimand_id")))
    agg = defaultdict(lambda: {"fail": set(), "warn": set()})
    for iss in rf.get("issues") or []:
        if iss["code"] in EST_LEVEL_SKIP or iss["severity"] not in ("fail", "warn"):
            continue
        m = re.match(r"(tasks\[\d+\]\.results\[\d+\])", iss.get("path") or "")
        eid = by_path.get(m.group(1)) if m else None
        if eid is None:
            m = re.match(r"estimates\[([^\]]+)\]", iss.get("path") or "")
            eid = m.group(1) if m else None
        if eid is None or eid not in rows:
            continue
        agg[eid][iss["severity"]].add(iss["code"])
    out = []
    for eid, rs in rows.items():
        alt, found, of = set(), None, None
        for r in rs:
            rn = r.get("_runs") or {}
            alt |= set((rn.get("alt") or {}).keys())
            if rn:
                found, of = rn.get("found"), rn.get("of")
        a = agg.get(eid) or {"fail": set(), "warn": set()}
        try:
            missing = found is not None and of is not None and int(found) < int(of)
        except (TypeError, ValueError):
            missing = False
        est = next((r for r in rs if r.get("role") != "reference"), rs[0])
        v = lambda x: x.get("value") if isinstance(x, dict) else x
        out.append({"record_id": rid, "estimate_id": eid, "task_id": meta[eid][0], "estimand_id": meta[eid][1], "role": est.get("role"),
                    "is_main": v(est.get("is_main")), "fails": ";".join(sorted(a["fail"])), "warns": ";".join(sorted(a["warn"])),
                    "unstable_fields": ";".join(sorted(alt)), "runs_found": found, "runs_of": of,
                    "score": 2 * len(a["fail"]) + len(a["warn"]) + len(alt) + (2 if missing else 0)})
    return out


def selftest():
    ex = {"tables": [{"id": "Table 2", "page": 12, "panels": [{"panel": "Panel A", "header": ["", "(1) Time", "(2) Score"],
          "rows": [["Used AI", "0.12", "0.30"], ["Used AI (SE)", "(0.05)", "(0.10)"], ["Treatment x High", "0.20", "0.11"], ["Treatment x High (SE)", "(0.07)", "(0.09)"], ["Observations", "100", "100"]]}], "check": "table_cells", "cells_checked": 10, "cells_found": 10}], "figures": [], "text_numbers": []}
    es = {"tasks": [{"task_id": "T1"}], "arms": [{"arm_id": "C", "is_reference": True, "task_ids": ["T1"]}, {"arm_id": "T1", "is_reference": False, "task_ids": ["T1"]}],
          "outcomes": [{"outcome_id": "O1"}, {"outcome_id": "O2"}],
          "estimands": [{"estimand_id": "E1", "task_id": "T1", "arm_id": "T1", "vs_arm_id": "C", "outcome_id": "O1"}, {"estimand_id": "E2", "task_id": "T1", "arm_id": "T1", "vs_arm_id": "C", "outcome_id": "O2"}]}
    em = {"estimates": [
        {"estimate_id": "E1_main", "estimand_id": "E1", "role": "main", "source": {"exhibit": "Table 2", "panel": "Panel A", "column": "(1) Time", "row": "Treatment x High", "page": 12}, "effect_value": 0.20, "se": 0.07, "n_obs": 100, "effect_reported": "0.20 (0.07)"},
        {"estimate_id": "E2_main", "estimand_id": "E2", "role": "main", "source": {"exhibit": "Table 2", "panel": "Panel A", "column": "(1) Time", "row": "Treatment x High", "page": 12}, "effect_value": 0.99, "se": 0.07, "ci_low": 0.1, "ci_high": 0.2, "p_value": 0.9},
        {"estimate_id": "E3", "estimand_id": "E9", "role": "main", "source": {"exhibit": "Table 7"}, "effect_value": 1}],
          "unmatched_estimands": [], "orphan_numbers": []}
    issues, summary = run_all(ex, es, em)
    codes = Counter(i["code"] for i in issues)
    want = {"exhibit_row_unreferenced": 1, "exhibit_column_unreferenced": 1, "source_cell_mismatch": 1, "duplicate_source_cell": 1, "ci_se_inconsistent": 1, "p_se_inconsistent": 1, "source_exhibit_unknown": 1, "estimate_unknown_estimand": 1, "number_not_in_source_row": 2}
    bad = {k: (codes.get(k, 0), v) for k, v in want.items() if codes.get(k, 0) != v}
    unexpected = {k: v for k, v in codes.items() if k not in want}
    print("codes:", dict(codes)); print("coverage:", summary["exhibit_coverage"])
    assert not bad, f"expected counts differ: {bad}"
    assert summary["exhibit_coverage"]["ratio"] == 0.5
    assert not {k for k in unexpected if k in ("effect_reported_mismatch", "se_differs_from_table")}, unexpected
    # the statistics checks: stars and t against effect/se, SD against SE, the parentheses convention, ±, sign vs text, duplicates across estimands
    assert star_convention("*, **, *** denote significance at the 10%, 5%, and 1% levels") == {1: 0.1, 2: 0.05, 3: 0.01}
    assert star_convention("Standard errors in parentheses. *** p<0.01, ** p<0.05, * p<0.1.") == {3: 0.01, 2: 0.05, 1: 0.1}
    assert star_convention("Standard errors in parentheses.") is None
    assert parse_p("<0.01") == ("lt", 0.01) and parse_p("p = .03") == ("eq", 0.03) and parse_p("***") == ("stars", 3) and parse_p("n.s.") == ("ns", None)
    ex2 = {"tables": [
        {"id": "Table 3", "page": 5, "caption": "Effects", "notes": "Standard errors in parentheses. *** p<0.01, ** p<0.05, * p<0.1.",
         "panels": [{"panel": None, "header": ["", "(1) Output", "(2) Errors"], "rows": [["AI", "0.50***", "0.40"], ["AI (SE)", "(0.10)", "(0.30)"], ["Observations", "200", "200"]]}]},
        {"id": "Table 1", "page": 3, "caption": "Descriptives", "notes": "Standard deviations in parentheses.",
         "panels": [{"panel": None, "header": ["", "Control", "Treatment"], "rows": [["Output", "10.0 (2.0)", "12.0 (2.5)"], ["N", "100", "100"]]}]},
        {"id": "Table 4", "page": 4, "caption": "Means", "notes": "", "panels": [{"panel": None, "header": ["", "Mean"], "rows": [["Output", "12.0 ± 2.5"]]}]}],
        "figures": [], "text_numbers": []}
    es2 = {"tasks": [{"task_id": "T1"}], "arms": [{"arm_id": "C", "is_reference": True, "task_ids": ["T1"]}, {"arm_id": "T", "is_reference": False, "task_ids": ["T1"]}],
           "outcomes": [{"outcome_id": "O1"}, {"outcome_id": "O2"}, {"outcome_id": "O3"}],
           "estimands": [{"estimand_id": f"E{i}", "task_id": "T1", "arm_id": "T", "vs_arm_id": "C", "outcome_id": f"O{i}"} for i in (1, 2, 3)]}
    t3 = {"exhibit": "Table 3", "panel": None, "column": "(1) Output", "row": "AI", "page": 5}
    t3b = dict(t3, column="(2) Errors")
    t1 = {"exhibit": "Table 1", "panel": None, "column": "Treatment", "row": "Output", "page": 3}
    em2 = {"estimates": [
        {"estimate_id": "A", "estimand_id": "E1", "role": "main", "source": t3, "effect_value": 0.5, "se": 0.10, "p_reported": "***", "statistic": "t = 5.0", "text_quote": "AI increased output.", "effect_type": "regression_coefficient"},
        {"estimate_id": "B", "estimand_id": "E2", "role": "main", "source": t3b, "effect_value": 0.4, "se": 0.30, "cell_as_printed": "0.40", "se_cell_as_printed": "(0.30)", "p_reported": "**", "statistic": "t = 3.0", "text_quote": "AI reduced errors.", "effect_type": "regression_coefficient"},
        {"estimate_id": "Cc", "estimand_id": "E3", "role": "main", "source": t1, "mean_treat": 12.0, "sd_treat": 2.5, "n_treat": 100, "mean_ref": 10.0, "sd_ref": 2.0, "n_ref": 100, "effect_value": 2.0, "effect_type": "mean_difference", "se": 3.2016},
        {"estimate_id": "D", "estimand_id": "E3", "role": "supporting", "source": t1, "mean_treat": 12.0, "sd_treat": 2.5, "effect_value": 2.0, "se": 2.5},
        {"estimate_id": "Ee", "estimand_id": "E2", "role": "robustness", "source": {"exhibit": "text", "panel": None, "column": None, "row": None, "page": 6}, "effect_value": 0.5, "se": 0.10},
        {"estimate_id": "F", "estimand_id": "E1", "role": "robustness", "source": {"exhibit": "text", "panel": None, "column": None, "row": None, "page": 6}, "effect_type": "ratio", "effect_value": 1.5, "ci_low": 1.2, "ci_high": 1.875, "se": 0.1138},
        {"estimate_id": "H", "estimand_id": "E3", "role": "robustness", "source": {"exhibit": "Table 4", "panel": None, "column": "Mean", "row": "Output", "page": 4}, "mean_treat": 12.0, "sd_treat": 2.5, "cell_as_printed": "12.0 ± 2.5"},
        {"estimate_id": "I", "estimand_id": "E1", "role": "supporting", "source": t3, "effect_value": 0.5, "sd_treat": 0.10}],
        "unmatched_estimands": [], "orphan_numbers": []}
    issues2, _ = run_all(ex2, es2, em2)
    codes2 = Counter(i["code"] for i in issues2)
    by_path = defaultdict(set)
    for i in issues2:
        by_path[i["path"]].add(i["code"])
    want2 = {"stars_se_inconsistent": 1, "t_se_inconsistent": 1, "sign_vs_text": 1, "sd_looks_like_se": 1, "sd_below_se": 1, "se_from_sd_parentheses": 1,
             "duplicate_numbers_across_estimands": 1, "pm_unlabelled": 1, "sd_from_se_parentheses": 1}
    bad2 = {k: (codes2.get(k, 0), v) for k, v in want2.items() if codes2.get(k, 0) != v}
    print("codes (statistics case):", dict(codes2))
    assert not bad2, f"expected counts differ: {bad2}"
    assert "ci_se_inconsistent" not in by_path["estimates[F]"], "a ratio with a log-symmetric interval is consistent"
    # rounding: 0.4 (0.3) printed to one decimal allows z from 1.0 to 1.8, so ** is not contradicted; printed to two decimals it is
    loose = dict(em2["estimates"][1], cell_as_printed=None, se_cell_as_printed=None)
    assert not [i for i in stats_consistency({"estimates": [loose]}, {}) if i["code"] == "stars_se_inconsistent"]   # t = 3.0 stays contradicted
    assert z_bounds({"cell_as_printed": "0.40", "se_cell_as_printed": "(0.30)"}, 0.4, 0.3) == (0.395 / 0.305, 0.405 / 0.295)
    assert {"stars_se_inconsistent", "t_se_inconsistent", "sign_vs_text"} <= by_path["estimates[B]"] and not by_path["estimates[A]"] & {"stars_se_inconsistent", "t_se_inconsistent", "sign_vs_text"}
    tri = triage.__doc__ and True
    assert tri
    print("selftest ok")


def main() -> int:
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--rid", action="append"); ap.add_argument("--all", action="store_true"); ap.add_argument("--selftest", action="store_true")
    ap.add_argument("--triage", action="store_true", help="per estimate: the codes that bear on it, run instability and a score -> labeling/split/triage.csv (with --all) or printed")
    a = ap.parse_args()
    if a.selftest:
        selftest(); return 0
    if a.triage:
        import csv
        rids = a.rid or [d.name for d in sorted(SPLIT.iterdir()) if (d / "record.json").exists()]
        rows = [r for rid in rids for r in triage(rid)]
        if not rows:
            print("no estimates"); return 1
        if a.all or len(rids) > 3:
            with (SPLIT / "triage.csv").open("w", newline="") as f:
                w = csv.DictWriter(f, fieldnames=list(rows[0].keys())); w.writeheader(); w.writerows(sorted(rows, key=lambda r: -r["score"]))
            print(f"{len(rows)} estimates over {len(rids)} papers -> {SPLIT / 'triage.csv'}")
        else:
            for r in sorted(rows, key=lambda r: -r["score"])[:40]:
                print(f"  {r['score']:3d} {r['estimate_id']:14s} {r['role'] or '':10s} fails: {r['fails'] or '-'}; warns: {r['warns'] or '-'}; unstable: {r['unstable_fields'] or '-'}; runs {r['runs_found']}/{r['runs_of']}")
        sc = Counter(min(r["score"], 6) for r in rows)
        print("score distribution:", " ".join(f"{k}{'+' if k == 6 else ''}: {sc[k]}" for k in sorted(sc)))
        print("codes:", dict(Counter(c for r in rows for c in (r["fails"].split(";") + r["warns"].split(";")) if c).most_common(20)))
        return 0
    rids = a.rid or ([d.name for d in sorted(SPLIT.iterdir()) if (d / "estimates.json").exists()] if a.all else [])
    total = Counter(); sev = Counter()
    for rid in rids:
        d = SPLIT / rid
        ex, es, em = (json.loads((d / f"{n}.json").read_text(encoding="utf-8")) for n in ("exhibits", "estimands", "estimates"))
        issues, summary = run_all(ex, es, em)
        total.update(i["code"] for i in issues); sev.update(i["severity"] for i in issues)
        cov = summary["exhibit_coverage"]
        if not a.all or len(rids) <= 3:
            print(f"{rid}: {len(issues)} issues; coverage {cov['referenced']}/{cov['coefficient_rows_in_use']} coefficient rows in panels in use")
            for i in issues[:25]:
                print(f"   {i['severity']:4s} {i['code']:28s} {i['path']}: {i['message'][:120]}")
        else:
            print(f"{rid}: {len(issues)} issues ({', '.join(f'{k} {v}' for k, v in Counter(i['code'] for i in issues).most_common(4))}); coverage {cov['referenced']}/{cov['coefficient_rows_in_use']}")
    if len(rids) > 1:
        print("over all:", dict(sev), "|", dict(total.most_common()))
    return 0


if __name__ == "__main__":
    sys.exit(main())
