#!/usr/bin/env python3
"""Deterministic checks over the pass files of one paper: do the cells the estimates cite exist in the transcribed
exhibits, is every number where the estimate says it is, which rows and columns of a table in use were never
extracted, which arm × outcome cells of the estimand grid are empty, which estimates duplicate a cell or each other,
and whether the reported statistics agree with each other and with the table.

    python3 -m scripts.extraction.pass_checks --rid RID [--rid …]   # print the issues of extracted papers
    python3 -m scripts.extraction.pass_checks --all                 # counts of every code over labeling/split/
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


def exhibit_of(ex, name):
    n = norm(name).replace("table ", "table ").replace("tab. ", "table ")
    for kind in ("tables", "figures"):
        for t in ex.get(kind) or []:
            if norm(t.get("id")) == n:
                return kind, t
    for kind in ("tables", "figures"):
        for t in ex.get(kind) or []:
            a, b = norm(t.get("id")), n
            if a and b and (a in b or b in a):
                return kind, t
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
    kind, t = exhibit_of(ex, src["exhibit"])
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
    for key, es_ in by_cell.items():
        if len(es_) > 1:
            same = len({e.get("estimand_id") for e in es_}) == 1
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
    return issues


def num(v):
    try:
        return float(str(v).replace(",", "").replace("−", "-"))
    except (TypeError, ValueError):
        return None


def stats_consistency(em, resolved):
    issues = []
    for e in em.get("estimates") or []:
        eid = e.get("estimate_id"); path = f"estimates[{eid}]"
        ev, se, lo, hi, p = (num(e.get(k)) for k in ("effect_value", "se", "ci_low", "ci_high", "p_value"))
        if se and se > 0 and lo is not None and hi is not None and hi > lo:
            ratio = (hi - lo) / (2 * se)
            if not 1.9 <= ratio <= 2.3:
                issues.append(issue("warn", path, "ci_se_inconsistent", f"(ci_high − ci_low)/(2·se) = {ratio:.2f}"))
        if se and se > 0 and ev is not None and p is not None:
            z = abs(ev / se); implied = math.erfc(z / math.sqrt(2))
            for cut in (0.01, 0.1):
                if (implied < cut) != (p < cut) and abs(implied - cut) > 0.3 * cut:
                    issues.append(issue("warn", path, "p_se_inconsistent", f"p = {p} but effect/se implies p ≈ {implied:.3g}"))
                    break
        er = e.get("effect_reported")
        if ev is not None and er not in (None, "") and not C.number_in_quote(e.get("effect_value"), str(er)):
            issues.append(issue("fail", path, "effect_reported_mismatch", f"effect_value {e.get('effect_value')} is not in effect_reported “{er}”"))
        r = resolved.get(eid) or {}
        if r.get("kind") == "tables" and r.get("row_i") is not None and r.get("col_i") is not None:
            rows = r["table"]["panels"][r["panel_i"]]["rows"]; ri, ci = r["row_i"], r["col_i"]
            sib = rows[ri + 1] if ri + 1 < len(rows) and (norm(rows[ri + 1][0]).endswith("(se)") or (len(rows[ri + 1]) > ci and re.fullmatch(r"\s*\([^\)]*\)\s*", str(rows[ri + 1][ci] or "")))) else None
            if sib is not None and ci < len(sib):
                cell = str(sib[ci]); tv = num(re.sub(r"[\(\)\[\]\*]", "", cell))
                if se is not None and tv is not None and abs(tv - se) > 1e-6 * max(1, abs(se)) and not C.number_in_quote(e.get("se"), cell):
                    issues.append(issue("fail", path, "se_differs_from_table", f"se {e.get('se')} but the table prints “{cell}”"))
                elif se is None and tv is not None:
                    issues.append(issue("warn", path, "se_missing_from_table", f"the table prints an SE “{cell}” that the estimate does not carry"))
            n_obs = num(e.get("n_obs"))
            if n_obs is not None:
                for row in rows:
                    if row and re.match(r"^\s*(observations?|n\b|obs\.?\b|no\. of obs)", str(row[0]), re.I) and ci < len(row):
                        tv = num(row[ci])
                        if tv is not None and abs(tv - n_obs) > 0.5:
                            issues.append(issue("warn", path, "n_obs_differs_from_table", f"n_obs {e.get('n_obs')} but the Observations row prints {row[ci]}"))
                        break
    return issues


def run_all(ex, es, em):
    """Every check; returns (issues, summary)."""
    issues, resolved = check_sources(ex, em)
    cov_issues, cov = exhibit_coverage(ex, em, resolved)
    issues += cov_issues + grid_gaps(es, em) + duplicates(em, resolved) + stats_consistency(em, resolved)
    return issues, {"exhibit_coverage": cov, "codes": dict(Counter(i["code"] for i in issues))}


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
    print("selftest ok")


def main() -> int:
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--rid", action="append"); ap.add_argument("--all", action="store_true"); ap.add_argument("--selftest", action="store_true")
    a = ap.parse_args()
    if a.selftest:
        selftest(); return 0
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
