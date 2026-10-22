#!/usr/bin/env python3
"""Evaluation of the data extraction against the coders' labels: accuracy per variable group,
result-row recall and precision, checks and routing, and the inference over the dataset.

    python3 results/extraction/compare.py

Self-contained: reads results/extraction/{human_cells,papers_labelled,row_alignment}.csv
(scripts/extraction/collect_labels.py), search/extraction/extractions.jsonl, dataset/papers.csv,
sampling_frame.csv and results/extraction/ppi_estimates.json; writes tables/*.tex and summary.md.
Accuracy comes from the random validation stratum U (one coder per paper, blind), the ceiling
from the double-coded papers, routed papers (R) and the test set (T) are reported apart.
Wilson intervals; Cohen's kappa per field, the median over fields of a level.
"""

import csv
import json
import math
import statistics
import sys
from collections import Counter, defaultdict
from difflib import SequenceMatcher
from pathlib import Path

HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[1]
EXTRACTION = ROOT / "search" / "extraction"
TABLES = HERE / "tables"
LEVELS = [("study", "Study"), ("task", "Task"), ("arm", "Arm"), ("result", "Result")]


def wilson(k, n, z=1.96):
    if n == 0:
        return float("nan"), float("nan")
    p = k / n
    d = 1 + z * z / n
    c = (p + z * z / (2 * n)) / d
    h = z * math.sqrt(p * (1 - p) / n + z * z / (4 * n * n)) / d
    return c - h, c + h


def kappa(a, b):
    n = len(a)
    if n == 0:
        return float("nan")
    po = sum(x == y for x, y in zip(a, b)) / n
    cats = set(a) | set(b)
    pe = sum((a.count(c) / n) * (b.count(c) / n) for c in cats)
    return (po - pe) / (1 - pe) if pe < 1 else 1.0


def rows(path):
    if not Path(path).exists():
        return []
    with Path(path).open(encoding="utf-8") as f:
        return list(csv.DictReader(f))


def fmt(x, d=2):
    return "--" if x is None or (isinstance(x, float) and math.isnan(x)) else f"{x:.{d}f}"


def interval(k, n):
    lo, hi = wilson(k, n)
    return f"{fmt(k / n if n else float('nan'))} [{fmt(lo)}, {fmt(hi)}]" if n else "--"


def esc(s):
    return str(s).replace("&", "\\&").replace("%", "\\%").replace("_", "\\_").replace("#", "\\#")


# ------------------------------------------------------------------ accuracy

def _num(x):
    try:
        return float(x)
    except (TypeError, ValueError):
        return None


def accuracy(cells, strata=("U",)):
    """Per level: categoricals (agreement, median kappa), numbers (exact, within 1%, median
    abs. relative error among mismatches), free text (kept / edited / replaced)."""
    out = {}
    cells = [c for c in cells if c["stratum"] in strata and c["reviewed"] == "1" and c["role"] in ("primary", "other")
             and c["filled"] == "model"]
    for lvl, _ in LEVELS:
        cs = [c for c in cells if c["level"] == lvl]
        cat = [c for c in cs if c["type"] in ("enum", "multi", "boolean")]
        num = [c for c in cs if c["type"] in ("integer", "number")]
        txt = [c for c in cs if c["type"] in ("string", "text", "list")]
        agree = sum(1 for c in cat if c["changed"] == "0")
        by_field = defaultdict(lambda: ([], []))
        for c in cat:
            by_field[c["field"]][0].append(str(c["model_value"]))
            by_field[c["field"]][1].append(str(c["human_value"]))
        kappas = [kappa(a, b) for a, b in by_field.values() if len(a) >= 20]
        exact = sum(1 for c in num if c["changed"] == "0")
        within = sum(1 for c in num if c["changed"] == "0" or (_num(c["model_value"]) is not None and _num(c["human_value"]) is not None
                                                             and _num(c["human_value"]) != 0 and abs(_num(c["model_value"]) - _num(c["human_value"])) / abs(_num(c["human_value"])) <= 0.01))
        errs = [abs(_num(c["model_value"]) - _num(c["human_value"])) / abs(_num(c["human_value"])) for c in num
                if c["changed"] == "1" and _num(c["model_value"]) is not None and _num(c["human_value"]) not in (None, 0)]
        kept = sum(1 for c in txt if c["changed"] == "0")
        edited = sum(1 for c in txt if c["changed"] == "1" and SequenceMatcher(None, str(c["model_value"]), str(c["human_value"])).ratio() >= 0.6)
        out[lvl] = {"cat_n": len(cat), "cat_agree": agree, "kappa": statistics.median(kappas) if kappas else float("nan"),
                    "num_n": len(num), "num_exact": exact, "num_within": within,
                    "num_medrelerr": statistics.median(errs) if errs else float("nan"),
                    "txt_n": len(txt), "txt_kept": kept, "txt_edited": edited, "txt_replaced": len(txt) - kept - edited,
                    "papers": len({c["record_id"] for c in cs})}
    return out


def ceiling(cells):
    """Agreement between the two coders of double-coded papers, per level (categoricals)."""
    by = defaultdict(dict)
    for c in cells:
        if c["reviewed"] == "1" and c["role"] in ("primary", "second"):
            by[(c["record_id"], c["path"])][c["role"]] = c
    out = {}
    for lvl, _ in LEVELS:
        pairs = [(d["primary"], d["second"]) for d in by.values() if "primary" in d and "second" in d
                 and d["primary"]["level"] == lvl and d["primary"]["type"] in ("enum", "multi", "boolean")]
        agree = sum(1 for a, b in pairs if str(a["human_value"]) == str(b["human_value"]))
        out[lvl] = (agree, len(pairs), len({d["primary"]["record_id"] for d in by.values() if "primary" in d and "second" in d}))
    return out


def accuracy_table(acc, ceil, acc_t):
    body = []
    for lvl, name in LEVELS:
        a, c, t = acc[lvl], ceil.get(lvl, (0, 0, 0)), acc_t[lvl]
        body.append(f"\\multicolumn{{4}}{{@{{}}l}}{{\\emph{{{name} ({a['papers']} random papers)}}}} \\\\")
        body.append(f"\\quad categorical cells: agreement (n = {a['cat_n']}) & {interval(a['cat_agree'], a['cat_n'])} & {interval(t['cat_agree'], t['cat_n']) if t['cat_n'] else '--'} & {interval(c[0], c[1]) if c[1] else '--'} \\\\")
        body.append(f"\\quad median $\\kappa$ over fields & {fmt(a['kappa'])} & {fmt(t['kappa'])} & \\\\")
        body.append(f"\\quad numbers: exact match (n = {a['num_n']}) & {interval(a['num_exact'], a['num_n'])} & {interval(t['num_exact'], t['num_n']) if t['num_n'] else '--'} & \\\\")
        body.append(f"\\quad numbers: within 1\\% & {interval(a['num_within'], a['num_n'])} & {interval(t['num_within'], t['num_n']) if t['num_n'] else '--'} & \\\\")
        body.append(f"\\quad numbers: median rel. error of mismatches & {fmt(a['num_medrelerr'])} & {fmt(t['num_medrelerr'])} & \\\\")
        body.append(f"\\quad free text kept / edited / replaced (n = {a['txt_n']}) & {a['txt_kept']} / {a['txt_edited']} / {a['txt_replaced']} & {t['txt_kept']} / {t['txt_edited']} / {t['txt_replaced']} & \\\\")
    return ("\\begin{longtable}{@{}>{\\raggedright\\arraybackslash}p{6.6cm}>{\\raggedright\\arraybackslash}p{3cm}"
            ">{\\raggedright\\arraybackslash}p{3cm}>{\\raggedright\\arraybackslash}p{2.3cm}@{}}\n"
            "\\caption{Accuracy of the extraction against the coders' labels, by level. Random validation sample "
            "(blind, one coder per paper), the test set (two authors, adjudicated) and the agreement between two "
            "coders on the double-coded papers; Wilson 95\\% intervals.}\\label{tab:extraction_accuracy}\\\\\n"
            "\\toprule\n & random sample & test set & two coders \\\\\n\\midrule\n\\endfirsthead\n"
            "\\toprule\n & random sample & test set & two coders \\\\\n\\midrule\n\\endhead\n"
            + "\n".join(body) + "\n\\bottomrule\n\\end{longtable}")


# ------------------------------------------------------------------ rows

def row_stats(papers, align, model_counts, strata=("U",)):
    """Recall and precision of result rows per paper, pooled; paper-cluster bootstrap intervals."""
    per = []
    for p in papers:
        if p["stratum"] not in strata or p["reviewed"] != "1" or p["role"] not in ("primary", "other"):
            continue
        n_model = model_counts.get(p["record_id"], 0)
        added = sum(1 for a in align if a["record_id"] == p["record_id"] and a["coder"] == p["coder"] and a["what"] == "added" and a["level"] == "result")
        deleted = sum(1 for a in align if a["record_id"] == p["record_id"] and a["coder"] == p["coder"] and a["what"] == "deleted" and a["level"] == "result")
        matched = max(n_model - deleted, 0)
        per.append((matched, added, deleted))
    if not per:
        return None
    m, a, d = (sum(x[i] for x in per) for i in range(3))
    recall = m / (m + a) if m + a else float("nan")
    precision = m / (m + d) if m + d else float("nan")
    import random
    rng = random.Random(0)
    rec_b, pre_b = [], []
    for _ in range(2000):
        s = [per[rng.randrange(len(per))] for _ in per]
        mm, aa, dd = (sum(x[i] for x in s) for i in range(3))
        rec_b.append(mm / (mm + aa) if mm + aa else float("nan"))
        pre_b.append(mm / (mm + dd) if mm + dd else float("nan"))
    rec_b = sorted(x for x in rec_b if not math.isnan(x)); pre_b = sorted(x for x in pre_b if not math.isnan(x))
    q = lambda v, p: v[int(p * (len(v) - 1))] if v else float("nan")
    return {"papers": len(per), "matched": m, "added": a, "deleted": d, "recall": recall, "precision": precision,
            "recall_ci": (q(rec_b, 0.025), q(rec_b, 0.975)), "precision_ci": (q(pre_b, 0.025), q(pre_b, 0.975))}


def rows_table(rs, cells):
    main_cells = [c for c in cells if c["field"] == "is_main" and c["stratum"] == "U" and c["reviewed"] == "1" and c["role"] in ("primary", "other")]
    main_ok = sum(1 for c in main_cells if c["changed"] == "0")
    num_paths = defaultdict(list)
    for c in cells:
        if c["level"] == "result" and c["type"] in ("integer", "number") and c["stratum"] == "U" and c["reviewed"] == "1" and c["role"] in ("primary", "other"):
            num_paths[(c["record_id"], c["path"].rsplit(".", 1)[0])].append(c["changed"] == "0")
    rows_all_ok = sum(1 for v in num_paths.values() if all(v))
    body = []
    if rs:
        body.append(f"result rows the model found that the coder kept (n = {rs['matched'] + rs['added']} coder rows) & {fmt(rs['recall'])} [{fmt(rs['recall_ci'][0])}, {fmt(rs['recall_ci'][1])}] \\\\")
        body.append(f"model rows the coder kept (n = {rs['matched'] + rs['deleted']} model rows) & {fmt(rs['precision'])} [{fmt(rs['precision_ci'][0])}, {fmt(rs['precision_ci'][1])}] \\\\")
    else:
        body.append("result rows: recall and precision & -- (no labels yet) \\\\")
    body.append(f"matched rows with every number confirmed (n = {len(num_paths)}) & {interval(rows_all_ok, len(num_paths))} \\\\")
    body.append(f"main-estimate marks confirmed (n = {len(main_cells)}) & {interval(main_ok, len(main_cells))} \\\\")
    return ("\\begin{longtable}{@{}>{\\raggedright\\arraybackslash}p{10.5cm}>{\\raggedright\\arraybackslash}p{4.5cm}@{}}\n"
            "\\caption{Result rows: the model's rows against the coders' on the random validation sample. Rows are "
            "matched on their estimand (arm, comparison arm, measure, subgroup, horizon); paper-cluster bootstrap "
            "intervals for recall and precision, Wilson intervals otherwise.}\\label{tab:extraction_rows}\\\\\n"
            "\\toprule\n & share [95\\% interval] \\\\\n\\midrule\n\\endfirsthead\n"
            "\\toprule\n & share [95\\% interval] \\\\\n\\midrule\n\\endhead\n"
            + "\n".join(body) + "\n\\bottomrule\n\\end{longtable}")


# ------------------------------------------------------------------ checks and routing

def checks_table(ext, papers_lab, cells):
    done = [e for e in ext if e.get("status") == "done"]
    N = len(done)
    q_tot = sum(e.get("quotes_total", 0) for e in done); q_fail = sum(e.get("quotes_failed", 0) for e in done)
    codes = Counter()
    for e in done:
        for i in e.get("issues") or []:
            codes[(i["code"], i["severity"])] += 1
    n_struct_ok = sum(1 for e in done if not any(i["severity"] == "fail" and i["code"] not in ("quote_not_found", "number_not_in_quote", "low_confidence") for i in e.get("issues") or []))
    routed = [e for e in done if e.get("human_review")]
    why = Counter()
    for e in routed:
        for part in (e.get("human_review_why") or "").split(";"):
            part = part.strip().split(" x")[0]
            if part:
                why[part] += 1
    # routing precision: among reviewed random papers, share with any corrected cell, routed vs not
    changed = defaultdict(int); seen = set()
    for c in cells:
        if c["stratum"] == "U" and c["reviewed"] == "1" and c["role"] in ("primary", "other"):
            seen.add(c["record_id"])
            if c["changed"] == "1":
                changed[c["record_id"]] += 1
    rout_ids = {e["record_id"] for e in routed}
    unr = [r for r in seen if r not in rout_ids]; rou = [r for r in seen if r in rout_ids]
    body = [f"papers extracted & {N} \\\\",
            f"quotes found in the PDF text (n = {q_tot}) & {interval(q_tot - q_fail, q_tot)} \\\\",
            f"papers with every quote found & {interval(sum(1 for e in done if not e.get('quotes_failed')), N)} \\\\",
            f"papers passing every structural check & {interval(n_struct_ok, N)} \\\\",
            f"papers routed to a human & {interval(len(routed), N)} \\\\"]
    for k, v in why.most_common(8):
        body.append(f"\\quad because of {esc(k)} & {v} \\\\")
    body.append(f"random papers with a corrected cell, routed (n = {len(rou)}) & {interval(sum(1 for r in rou if changed[r]), len(rou)) if rou else '--'} \\\\")
    body.append(f"random papers with a corrected cell, not routed (n = {len(unr)}) & {interval(sum(1 for r in unr if changed[r]), len(unr)) if unr else '--'} \\\\")
    return ("\\begin{longtable}{@{}>{\\raggedright\\arraybackslash}p{10.5cm}>{\\raggedright\\arraybackslash}p{4.5cm}@{}}\n"
            "\\caption{Automatic checks and routing over every extracted paper, and the residual error among "
            "random validation papers the checks did not route; Wilson 95\\% intervals.}\\label{tab:extraction_checks}\\\\\n"
            "\\toprule\n & count or share [95\\% interval] \\\\\n\\midrule\n\\endfirsthead\n"
            "\\toprule\n & count or share [95\\% interval] \\\\\n\\midrule\n\\endhead\n"
            + "\n".join(body) + "\n\\bottomrule\n\\end{longtable}")


# ------------------------------------------------------------------ inference

def inference_table(est):
    body = []
    for e in est[:12]:
        ci = e.get("ci") or [None, None]
        cci = e.get("classical_ci") or [None, None]
        body.append(f"{esc(e['label'])} & {fmt(e.get('model_only'))} & {fmt(e.get('classical'))} [{fmt(cci[0])}, {fmt(cci[1])}] & "
                    f"{fmt(e.get('theta'))} [{fmt(ci[0])}, {fmt(ci[1])}] & {fmt(e.get('lam'))} & {e.get('n_labelled_random', 0)} / {e.get('N', 0)} & {fmt(e.get('G'))} \\\\")
    if not body:
        body.append("(no estimates yet) & & & & & & \\\\")
    return ("\\begin{longtable}{@{}>{\\raggedright\\arraybackslash}p{5.2cm}rllrlr@{}}\n"
            "\\caption{Inference over the extracted dataset: the model-only value, the classical estimate from the "
            "labelled random papers alone, the prediction-powered estimate with its 95\\% interval, the weight "
            "$\\lambda$ given to the model, labelled and total papers, and the variance ratio $G$.}\\label{tab:extraction_ppi}\\\\\n"
            "\\toprule\nstatistic & model only & classical [CI] & PPI [CI] & $\\lambda$ & $n$ / $N$ & $G$ \\\\\n\\midrule\n\\endfirsthead\n"
            "\\toprule\nstatistic & model only & classical [CI] & PPI [CI] & $\\lambda$ & $n$ / $N$ & $G$ \\\\\n\\midrule\n\\endhead\n"
            + "\n".join(body) + "\n\\bottomrule\n\\end{longtable}")


def main() -> int:
    TABLES.mkdir(parents=True, exist_ok=True)
    cells = rows(HERE / "human_cells.csv")
    papers = rows(HERE / "papers_labelled.csv")
    align = rows(HERE / "row_alignment.csv")
    ext = [json.loads(l) for l in (EXTRACTION / "extractions.jsonl").open()] if (EXTRACTION / "extractions.jsonl").exists() else []
    model_counts = {e["record_id"]: e.get("n_results", 0) for e in ext}
    est = (json.loads((HERE / "ppi_estimates.json").read_text()).get("estimates") if (HERE / "ppi_estimates.json").exists() else []) or []
    acc, acc_t, ceil = accuracy(cells, ("U",)), accuracy(cells, ("T",)), ceiling(cells)
    rs = row_stats(papers, align, model_counts)
    t1, t2, t3, t4 = accuracy_table(acc, ceil, acc_t), rows_table(rs, cells), checks_table(ext, papers, cells), inference_table(est)
    for name, t in (("accuracy", t1), ("rows", t2), ("checks", t3), ("ppi", t4)):
        (TABLES / f"{name}.tex").write_text(t + "\n")
    app = ("\\section{Data extraction statistics}\\label{app:extraction}\n"
           "%==========================================================================\n\n"
           "Generated by results/extraction/compare.py from the coders' Metalens exports and the extraction run.\n\n"
           + t3 + "\n\n" + t1 + "\n\n" + t2 + "\n\n" + t4 + "\n")
    (TABLES / "appendix_extraction.tex").write_text(app)
    n_lab = len({p["record_id"] for p in papers if p["reviewed"] == "1"})
    md = ["# Extraction evaluation\n", f"- extracted papers: {sum(1 for e in ext if e.get('status') == 'done')}",
          f"- labelled papers (reviewed): {n_lab}; random stratum U: {sum(1 for p in papers if p['reviewed'] == '1' and p['stratum'] == 'U')}",
          f"- row recall / precision: {fmt(rs['recall']) if rs else '--'} / {fmt(rs['precision']) if rs else '--'}"]
    for lvl, name in LEVELS:
        a = acc[lvl]
        md.append(f"- {name}: categorical agreement {interval(a['cat_agree'], a['cat_n'])}, numbers exact {interval(a['num_exact'], a['num_n'])}")
    (HERE / "summary.md").write_text("\n".join(md) + "\n")
    print("\n".join(md))
    print(f"tables -> {TABLES.relative_to(ROOT)}/")
    return 0


if __name__ == "__main__":
    sys.exit(main())
