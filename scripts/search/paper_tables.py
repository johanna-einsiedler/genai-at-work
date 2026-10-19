#!/usr/bin/env python3
"""Regenerate the search-terms table and the search-string appendix in the paper.

    python3 -m scripts.search.paper_tables --tex overleaf/main.tex

The paper's Table of terms and its appendix of full strings are generated from
scripts/search/blocks.json, and its table of sources from the result files and
the screening pool, so what the paper reports is what the code ran. Run this
after any change to the terms or any new search run; it rewrites only those
blocks (found by \\label{tab:terms}, \\label{tab:sources_<tier>} for each tier
whose pool exists, \\label{tab:taxonomy} from variable_taxonomy.xlsx, and
\\label{app:strings}) and leaves the prose alone.
"""

import argparse
import glob
import json
import os
import re
import sys
from datetime import date
from pathlib import Path

if __package__ in (None, ""):
    sys.path.insert(0, str(Path(__file__).resolve().parents[2]))
    __package__ = "scripts.search"

from .render import frozen_entry, load_blocks, render_openalex, variant_groups  # noqa: E402

ROOT = Path(__file__).resolve().parents[2]
RESULTS = ROOT / "search" / "results"
POOL = ROOT / "search" / "screening"

# The paper reports two tiers under these names (exposure measures, T2, are curated by hand
# and are not part of the search reported).
NAME = {"T1": "Work experiments", "T3": "Labour market effects"}
ROWS = [("Technology, generic (A1)", "both", "A1_generic"),
        ("Technology, named systems (A2)", "both", "A2_systems"),
        ("Technology, broad AI (A3)", NAME["T3"], "A3_broad_ai"),
        ("Population", NAME["T1"], "T1_B_population"),
        ("Population", NAME["T3"], "T3_B_population"),
        ("Outcome", NAME["T1"], "T1_C_outcome"),
        ("Outcome", NAME["T3"], "T3_C_outcome"),
        ("Design", NAME["T1"], "T1_D_design")]
TIERS = [("T1.primary", "T1"), ("T3.primary", "T3")]


def esc(s):
    return re.sub(r"([&%#_])", r"\\\1", s)


def terms_table(blocks):
    body, prev = [], None
    for role, tier, key in ROWS:
        if key not in blocks["blocks"]:
            continue
        if prev and role.split(",")[0] != prev.split(",")[0]:
            body.append("\\midrule")
        body.append(f"{role} & {tier} & \\terms{{{esc('; '.join(blocks['blocks'][key]['terms']))}}} \\\\[3pt]")
        prev = role
    return ("\\begin{longtable}{@{}>{\\raggedright\\arraybackslash}p{3.2cm}"
            ">{\\raggedright\\arraybackslash}p{2.5cm}>{\\raggedright\\arraybackslash}p{9.7cm}@{}}\n"
            "\\caption{Search terms by role and tier. Within a row the terms are joined by OR; "
            "a record must match every row of its tier's search. Matching is exact and "
            "whole-word on title and abstract. The full search strings are given in "
            "Appendix~\\ref{app:strings}.}\\label{tab:terms}\\\\\n"
            "\\toprule\nRole & Tier & Terms \\\\\n\\midrule\n\\endfirsthead\n"
            "\\toprule\nRole & Tier & Terms \\\\\n\\midrule\n\\endhead\n"
            + "\n".join(body) + "\n\\bottomrule\n\\end{longtable}")


# (group, [(name in the paper, how it is accessed, result-file source names)])
SOURCES = [
    ("General indexes", [
        ("arXiv", "API", ["arxiv"]),
        ("Semantic Scholar", "API", ["s2"]),
        ("OpenAlex", "API", ["openalex"])]),
    ("Working-paper series", [
        ("NBER", "full series, OpenAlex API", ["nber"]),
        ("IMF", "full series, OpenAlex API", ["imf"]),
        ("Brookings", "full series, OpenAlex API", ["bpea", "brookings"]),
        ("ILO", "full series, Crossref API", ["ilo"]),
        ("CEPR", "full series, EconPapers", ["cepr"]),
        ("SSRN", "OpenAlex API", ["ssrn"])]),
    ("Searched by hand", [
        ("Scopus", "manual export", ["scopus"]),
        ("Web of Science", "manual export", ["wos"])]),
]


def _num(x):
    return f"{x:,}".replace(",", "{,}")


def _long_date(iso):
    d = date.fromisoformat(str(iso)[:10])
    return f"{d.day} {d.strftime('%B %Y')}"


def _date_range(a, b):
    """'16 to 19 October 2026' (or one date when the runs share a day)."""
    if a == b:
        return _long_date(a)
    la, lb = _long_date(a).split(" "), _long_date(b).split(" ")
    if la[1:] == lb[1:]:
        return f"{la[0]} to {_long_date(b)}"
    return f"{_long_date(a)} to {_long_date(b)}"


def _found(variant):
    """Records each source returned for one tier (latest result file per source), summed."""
    total = 0
    for _, rows in SOURCES:
        for _, _, keys in rows:
            for k in keys:
                fs = glob.glob(str(RESULTS / f"{k}_{variant}_*.json"))
                if fs:
                    d = json.load(open(max(fs, key=os.path.getmtime)))
                    total += len(d["records"]) + len(d.get("unverified", []))
    return total


def pool_table(label="tab:pool_all"):
    """Totals once the three tier searches are merged into one de-duplicated pool."""
    rd = lambda name: [json.loads(l) for l in (POOL / name).open()] if (POOL / name).exists() else []
    pool, dropped = rd("pool.jsonl"), rd("pool_dropped.jsonl")
    excluded, na = rd("pool_excluded.jsonl"), rd("pool_no_abstract.jsonl")
    tiers = ("T1", "T2", "T3")
    found = {tier: _found(f"{tier}.primary") for tier in tiers}
    filled = sum(1 for p in pool + excluded if p.get("abstract_source") not in ("search", None)) + len(dropped)
    rows = [("All tier searches, before de-duplication", sum(found.values())),
            ("Unique records", len(pool) + len(dropped) + len(excluded) + len(na)),
            ("\\quad missing abstracts filled in", filled),
            ("\\quad removed: failed the search terms once the abstract was filled in", len(dropped)),
            ("\\quad set aside: no abstract retrievable", len(na)),
            ("Records for screening", len(pool) + len(excluded)),
            ("\\quad of which in a journal on the predatory-journal list (flagged)",
             sum(1 for p in pool if p.get("predatory_list")) + len(excluded))]
    rows += [(f"\\quad retrieved by the {tier} search", sum(1 for p in pool if tier in p["retrieved_by"]))
             for tier in tiers]
    rows.append(("\\quad retrieved by more than one tier search", sum(1 for p in pool if len(p["retrieved_by"]) > 1)))
    return ("\\begin{longtable}{@{}>{\\raggedright\\arraybackslash}p{10.4cm}r@{}}\n"
            "\\caption{The pool for screening: the three tier searches of "
            "Tables~\\ref{tab:sources_T1}--\\ref{tab:sources_T3} merged and de-duplicated on DOI, arXiv "
            "identifier and normalised title. A record retrieved by several tier searches is counted "
            f"once.}}\\label{{{label}}}\\\\\n"
            "\\toprule\n & Records \\\\\n\\midrule\n\\endfirsthead\n"
            "\\toprule\n & Records \\\\\n\\midrule\n\\endhead\n"
            + "\n".join(f"{name} & {_num(v)} \\\\" for name, v in rows)
            + "\n\\bottomrule\n\\end{longtable}")


def sources_table(blocks, variant="T1.primary", label="tab:sources"):
    """Per-source counts for one tier, from the latest result files and the pool."""
    tier = variant.split(".")[0]
    pool_file = POOL / f"{tier}_pool.jsonl"
    pool = [json.loads(line) for line in pool_file.open()]
    dropped = sum(1 for _ in (POOL / f"{tier}_pool_dropped.jsonl").open())
    ex_file = POOL / f"{tier}_pool_excluded.jsonl"      # journal on the predatory list
    excluded = [json.loads(line) for line in ex_file.open()] if ex_file.exists() else []
    na_file = POOL / f"{tier}_pool_no_abstract.jsonl"   # not retrievable
    unretrievable = [json.loads(line) for line in na_file.open()] if na_file.exists() else []
    body, total, run_dates, newest = [], 0, [], 0.0
    for group, rows in SOURCES:
        body.append(f"\\multicolumn{{5}}{{@{{}}l}}{{\\emph{{{group}}}}} \\\\")
        for name, access, keys in rows:
            files = [max(fs, key=os.path.getmtime) for fs in
                     (glob.glob(str(RESULTS / f"{k}_{variant}_*.json")) for k in keys) if fs]
            if not files:
                body.append(f"\\quad {name} & {access} & \\multicolumn{{3}}{{c}}{{pending}} \\\\")
                continue
            found = flagged = 0
            for f in files:
                d = json.load(open(f))
                found += len(d["records"]) + len(d.get("unverified", []))
                flagged += len(d.get("unverified", []))
                run_dates.append(d["run_at"][:10])
                newest = max(newest, os.path.getmtime(f))
            only = sum(1 for p in pool if set(p["sources"]) <= set(keys))
            total += found
            body.append(f"\\quad {name} & {access} & {_num(found)} & {_num(flagged)} & {_num(only)} \\\\")
    if newest > os.path.getmtime(pool_file):
        print("WARNING: a result file is newer than the pool; rebuild it first "
              "(scripts.screening.build_pool), or the last column is out of date",
              file=sys.stderr)
    filled = sum(1 for p in pool + excluded
                 if p["abstract_source"] not in ("search", None)) + dropped
    missing = sum(1 for p in pool if not p["abstract"])
    fz = frozen_entry(variant, blocks)
    window = (f"{_long_date(fz['window'][0])} to {_long_date(fz['window'][1])}" if fz
              else "not yet frozen")
    tail = [("All sources, before de-duplication", total),
            ("Unique records", len(pool) + dropped + len(excluded) + len(unretrievable)),
            ("\\quad missing abstracts filled in", filled),
            ("\\quad removed: failed the search terms once the abstract was filled in", dropped),
            ("\\quad set aside: no abstract retrievable", len(unretrievable)),
            ("Records for screening", len(pool) + len(excluded)),
            ("\\quad of which in a journal on the predatory-journal list (flagged)",
             sum(1 for p in pool if p.get("predatory_list")) + len(excluded))]
    if missing:
        tail.append(("\\quad of which still without an abstract", missing))
    return ("\\begin{longtable}{@{}>{\\raggedright\\arraybackslash}p{4.6cm}"
            ">{\\raggedright\\arraybackslash}p{5.6cm}rrr@{}}\n"
            f"\\caption{{Sources searched for {tier} and the records each returned (window {window}; "
            f"searched {_date_range(min(run_dates), max(run_dates))}). \\emph{{Records}} match the {tier} search terms of "
            "Table~\\ref{tab:terms}. \\emph{No abstract} counts those among them that the "
            "source returned without an abstract, so the match is the source's own and "
            "is verified once the abstract is filled in. \\emph{Only here} counts records "
            "for screening that no other source returned. \\emph{Full series}: every paper "
            f"issued since 2022.}}\\label{{{label}}}\\\\\n"
            "\\toprule\nSource & Access & Records & No abstract & Only here \\\\\n\\midrule\n\\endfirsthead\n"
            "\\toprule\nSource & Access & Records & No abstract & Only here \\\\\n\\midrule\n\\endhead\n"
            + "\n".join(body) + "\n\\midrule\n"
            + "\n".join(f"\\multicolumn{{2}}{{@{{}}l}}{{{label}}} & {_num(v)} & & \\\\"
                        for label, v in tail)
            + "\n\\bottomrule\n\\end{longtable}")


def _tier_stats(tier):
    rd = lambda name: [json.loads(l) for l in (POOL / name).open()] if (POOL / name).exists() else []
    pool, dropped = rd(f"{tier}_pool.jsonl"), rd(f"{tier}_pool_dropped.jsonl")
    excluded, na = rd(f"{tier}_pool_excluded.jsonl"), rd(f"{tier}_pool_no_abstract.jsonl")
    filled = sum(1 for p in pool + excluded if p["abstract_source"] not in ("search", None)) + len(dropped)
    return {"unique": len(pool) + len(dropped) + len(excluded) + len(na), "filled": filled,
            "dropped": len(dropped), "na": len(na), "screen": len(pool) + len(excluded),
            "flagged": sum(1 for p in pool if p.get("predatory_list")) + len(excluded)}


def sources_table_both(blocks, label="tab:sources"):
    """One table for both tiers: records per source and tier, and the records each source
    returned without an abstract (summed over the tiers)."""
    tiers = [t for _, t in TIERS]
    body, total, no_ab, dates = [], {t: 0 for t in tiers}, 0, {t: [] for t in tiers}
    for group, rows in SOURCES:
        body.append(f"\\multicolumn{{5}}{{@{{}}l}}{{\\emph{{{group}}}}} \\\\")
        for name, access, keys in rows:
            cells, na = [], 0
            for t in tiers:
                files = [max(fs, key=os.path.getmtime) for fs in
                         (glob.glob(str(RESULTS / f"{k}_{t}.primary_*.json")) for k in keys) if fs]
                if not files:
                    cells.append("--")
                    continue
                found = 0
                for f in files:
                    d = json.load(open(f))
                    found += len(d["records"]) + len(d.get("unverified", []))
                    na += len(d.get("unverified", []))
                    dates[t].append(d["run_at"][:10])
                total[t] += found
                cells.append(_num(found))
            no_ab += na
            body.append(f"\\quad {name} & {access} & {cells[0]} & {cells[1]} & {_num(na)} \\\\")
    st = {t: _tier_stats(t) for t in tiers}
    tail = [("All sources, before de-duplication", [total[t] for t in tiers], _num(no_ab)),
            ("Unique records", [st[t]["unique"] for t in tiers], ""),
            ("\\quad missing abstracts filled in", [st[t]["filled"] for t in tiers], ""),
            ("\\quad removed: failed the search terms once the abstract was filled in",
             [st[t]["dropped"] for t in tiers], ""),
            ("\\quad set aside: no abstract retrievable", [st[t]["na"] for t in tiers], ""),
            ("Records for screening", [st[t]["screen"] for t in tiers], ""),
            ("\\quad of which in a journal on the predatory-journal list (flagged)",
             [st[t]["flagged"] for t in tiers], "")]
    fz = frozen_entry("T1.primary", blocks)
    window = f"{_long_date(fz['window'][0])} to {_long_date(fz['window'][1])}" if fz else "not yet frozen"
    searched = "; ".join(f"{NAME[t]} searched {_date_range(min(dates[t]), max(dates[t]))}" for t in tiers)
    head = ("Source & Access & \\multicolumn{1}{c}{\\begin{tabular}[b]{@{}c@{}}Work\\\\ experiments\\end{tabular}} & "
            "\\multicolumn{1}{c}{\\begin{tabular}[b]{@{}c@{}}Labour market\\\\ effects\\end{tabular}} & "
            "\\multicolumn{1}{c}{\\begin{tabular}[b]{@{}c@{}}No\\\\ abstract\\end{tabular}} \\\\")
    return ("\\begin{longtable}{@{}>{\\raggedright\\arraybackslash}p{3.2cm}"
            ">{\\raggedright\\arraybackslash}p{4.1cm}rrr@{}}\n"
            f"\\caption{{Sources searched and the records each returned, by tier (window {window}; {searched}). "
            "The tier columns count records that match that tier's search terms of Table~\\ref{tab:terms}. "
            "\\emph{No abstract} counts, over both tiers, the records the source returned without an "
            "abstract, so the match is the source's own and is verified once the abstract is filled in. "
            f"\\emph{{Full series}}: every paper issued since 2022.}}\\label{{{label}}}\\\\\n"
            f"\\toprule\n{head}\n\\midrule\n\\endfirsthead\n"
            f"\\toprule\n{head}\n\\midrule\n\\endhead\n"
            + "\n".join(body) + "\n\\midrule\n"
            + "\n".join(f"\\multicolumn{{2}}{{@{{}}>{{\\raggedright\\arraybackslash}}p{{7.3cm}}}}{{{lab}}} & {_num(v[0])} & {_num(v[1])} & {x} \\\\"
                         for lab, v, x in tail)
            + "\n\\bottomrule\n\\end{longtable}")


# ---------------------------------------------------------------- taxonomy

TAXONOMY = ROOT / "variable_taxonomy.xlsx"
# which level of the extraction each variable of the workbook belongs to
LEVEL = {
    "study": ["Scale", "Research design", "is_agentic", "AI Model", "AI measure",
              "Data Source", "Unit of analysis", "sample population type", "sample population expertise",
              "sample size", "Sample representativeness", "countries", "Time period of data",
              "focus topic", "focus dimension", "peer-reviewed"],
    "task": ["Task label", "Open task label", "SOC major group (2 digit)", "Task structure",
             "Task embodiment", "Intermediate Work Activities (IWA from O*NET)", "AI role",
             "experimental design", "Task complexity"],
}
SKIP = {"sample population type - free text", "finding type labels"}   # effect level: see EFFECT_ROWS
EFFECT_ROWS = [
    ("Claim", "one per finding the abstract states: a directional statement, its sign, the verbatim "
              "abstract sentence, the number the abstract gives, the introduction sentence that completes it"),
    ("Finding type", "productivity: time, volume or quality; employment or hiring; wages or earnings; "
                     "labour demand; skill split; task shift; output diversity; performance dispersion; "
                     "adoption or usage; secondary outcome; other"),
    ("Outcome, contrast, subgroup, horizon", "free text, as the paper names them; together they define "
                                             "the estimand"),
    ("Claim and role", "the claim the estimate operationalises; main (the estimate the authors point "
                       "to for that claim, exactly one per estimand), supporting (another specification "
                       "of the same estimand) or unclaimed (reported, not claimed)"),
    ("Effect", "as printed; as a number; type (mean difference, percent change, ratio, standardised "
               "difference, regression coefficient, difference-in-differences, elasticity, "
               "interaction, simulated, other); units; sign"),
    ("Uncertainty", "standard error, 95\\% interval, $p$, as printed"),
    ("Arm statistics", "$n$, mean and SD of the treated and the comparison arm, as printed; Hedges' $g$ "
                       "is derived from them in code"),
    ("Provenance", "estimated (read from a figure or computed); table, figure or page"),
]


def _tex_cell(s):
    return esc(" ".join(str(s).split()))


def taxonomy_rows():
    """[(level, variable, categories)] from the workbook, in its order."""
    import openpyxl
    ws = openpyxl.load_workbook(TAXONOMY, read_only=True, data_only=True)["taxonomy"]
    rows = list(ws.iter_rows(values_only=True))[1:]
    by, order, var = {}, [], None
    for r in rows:
        if r[0] and str(r[0]).strip():
            var = str(r[0]).strip()
        if not var or var in SKIP or not (r[1] and str(r[1]).strip()):
            continue
        if var not in by:
            by[var], order = [], order + [var]
        by[var].append(str(r[1]).strip())
    level = {v: lvl for lvl, vs in LEVEL.items() for v in vs}
    out = []
    for v in order:
        cats = by[v]
        if v == "Task complexity":
            cats = cats[:-1] + [cats[-1] + " (each yes/no, scored blind from the descriptive fields)"]
        if v == "SOC major group (2 digit)":
            cats = [c.replace(" Occupations", "") for c in cats]
        out.append((level.get(v, "study"), v, "; ".join(cats)))
    return out


def taxonomy_table():
    rows = taxonomy_rows()
    body = []
    for lvl, head in (("study", "Study (once per paper)"),
                      ("task", "Unit (one per task or analysis population)")):
        body.append(f"\\multicolumn{{2}}{{@{{}}l}}{{\\emph{{{head}}}}} \\\\")
        body += [f"\\quad {_tex_cell(v)} & {_tex_cell(c)} \\\\" for l, v, c in rows if l == lvl]
    body.append("\\multicolumn{2}{@{}l}{\\emph{Effect (one per reported estimate)}} \\\\")
    body += [f"\\quad {v} & {c} \\\\" for v, c in EFFECT_ROWS]
    return ("\\begin{longtable}{@{}>{\\raggedright\\arraybackslash}p{4.3cm}"
            ">{\\raggedright\\arraybackslash}p{11.1cm}@{}}\n"
            "\\caption{Variables labelled or extracted per included paper, by level. Study and unit "
            "variables follow the review's variable taxonomy; effect variables follow the effect "
            "record of Section~\\ref{sec:effects}. Categorical variables list their categories; the "
            "others are free text or numbers, always with a verbatim quote and page.}"
            "\\label{tab:taxonomy}\\\\\n"
            "\\toprule\nVariable & Categories or content \\\\\n\\midrule\n\\endfirsthead\n"
            "\\toprule\nVariable & Categories or content \\\\\n\\midrule\n\\endhead\n"
            + "\n".join(body) + "\n\\bottomrule\n\\end{longtable}")


def agreement_table():
    """Coder agreement before discussion, by tier and by coder pair, from the labelling files."""
    sys.path.insert(0, str(ROOT))
    from scripts.screening.common import (CRITERIA, decide, kappa, read_csv, reference_agg,  # noqa
                                          tri)
    from scripts.screening.common import row_tiers as _row_tiers
    TIERS = [t for _, t in globals()["TIERS"]]
    row_tiers = lambda r: [t for t in _row_tiers(r) if t in TIERS]
    screen = ROOT / "search" / "screening"
    long = {(r["labeler"], r["record_id"]): r for r in read_csv(screen / "labels_long.csv")}
    asg = {r["record_id"]: r for r in read_csv(screen / "labels_assignment.csv")}
    sample = {r["record_id"]: r for r in read_csv(screen / "labels_sample.csv")}
    both = [rid for rid, a in asg.items() if all((c, rid) in long and int(long[(c, rid)]["complete"])
                                                 for c in (a["coder_a"], a["coder_b"]))
            and rid in sample and sample[rid].get("stratum") in TIERS and row_tiers(sample[rid])]
    V = ("keep", "exclude")

    def verdicts(rid, t):                     # keep (include or full text) vs exclude
        a = asg[rid]
        k = lambda c: "exclude" if decide(reference_agg(long[(c, rid)]), [t])["verdicts"][t] == "exclude" else "keep"
        return k(a["coder_a"]), k(a["coder_b"])

    rows = []
    for t in TIERS:
        ids = [rid for rid in both if t in row_tiers(sample[rid])]
        vs = [verdicts(rid, t) for rid in ids]
        cells = [(tri(long[(asg[rid]["coder_a"], rid)][c]), tri(long[(asg[rid]["coder_b"], rid)][c]))
                 for rid in ids for c in CRITERIA[t]]
        cells = [(x, y) for x, y in cells if x and y]
        rows.append((t, len(ids), sum(x == y for x, y in vs) / len(vs),
                     kappa([v[0] for v in vs], [v[1] for v in vs], classes=V),
                     len(cells), sum(x == y for x, y in cells) / len(cells),
                     kappa([c[0] for c in cells], [c[1] for c in cells])))
    ea, eb = [], []
    for rid in both:
        a = asg[rid]; ts = row_tiers(sample[rid])
        ea.append(all(v == "exclude" for v in decide(reference_agg(long[(a["coder_a"], rid)]), ts)["verdicts"].values()))
        eb.append(all(v == "exclude" for v in decide(reference_agg(long[(a["coder_b"], rid)]), ts)["verdicts"].values()))
    pairs = []
    for pair in sorted({tuple(sorted((a["coder_a"], a["coder_b"]))) for a in asg.values()}):
        ids = [rid for rid in both if tuple(sorted((asg[rid]["coder_a"], asg[rid]["coder_b"]))) == pair]
        vs = [verdicts(rid, t) for rid in ids for t in row_tiers(sample[rid])]
        pairs.append((pair, len(ids), sum(x == y for x, y in vs) / len(vs),
                      kappa([v[0] for v in vs], [v[1] for v in vs], classes=V)))
    body = ["\\multicolumn{7}{@{}l}{\\emph{By tier}} \\\\"]
    for t, n, po, k2, nc, pc, kc in rows:
        body.append(f"\\quad {NAME[t]} & {n} & {po:.2f} & {k2:.2f} & {nc} & {pc:.2f} & {kc:.2f} \\\\")
    po = sum(x == y for x, y in zip(ea, eb)) / len(both)
    body.append(f"\\quad Record excluded from the review & {len(both)} & {po:.2f} & "
                f"{kappa(ea, eb, classes=(True, False)):.2f} & & & \\\\")
    body.append("\\multicolumn{7}{@{}l}{\\emph{By coder pair (all tiers of each record)}} \\\\")
    for pair, n, pv, k3 in pairs:
        body.append(f"\\quad {' and '.join(pair)} & {n} & {pv:.2f} & {k3:.2f} & & & \\\\")
    return ("\\begin{longtable}{@{}>{\\raggedright\\arraybackslash}p{5.6cm}rrrrrr@{}}\n"
            "\\caption{Agreement between the two coders of each record before discussion. Decisions are each "
            "coder's own labels through the decision rule: a record is kept for full text screening (all criteria "
            "true, or some unclear) or excluded (a criterion false); $\\kappa$ is Cohen's kappa; criterion cells "
            "are the criteria both coders assessed (coders stop at the first false of a tier).}"
            "\\label{tab:agreement}\\\\\n"
            "\\toprule\n"
            " & records & \\multicolumn{2}{c}{keep or exclude} & \\multicolumn{3}{c}{criterion cells} \\\\\n"
            "\\cmidrule(lr){3-4}\\cmidrule(lr){5-7}\n"
            " & & agreement & $\\kappa$ & n & agreement & $\\kappa$ \\\\\n"
            "\\midrule\n\\endfirsthead\n"
            "\\toprule\n & records & agreement & $\\kappa$ & n & agreement & $\\kappa$ \\\\\n"
            "\\midrule\n\\endhead\n"
            + "\n".join(body) + "\n\\bottomrule\n\\end{longtable}")


def _ci(r):
    return f"{r['value']:.2f} [{r['ci'][0]:.2f}, {r['ci'][1]:.2f}]"


def t1_tuning_table():
    """Rounds of the T1 prompt-optimisation loops, from tuning/tuning_log.jsonl."""
    log = ROOT / "search" / "screening" / "tuning" / "tuning_log.jsonl"
    rows = [json.loads(l) for l in log.open()]
    rows = [r for r in rows if r.get("tiers") == ["T1"] and r.get("stage") == "abstract"]
    body, loop, prev = [], 0, 99
    for r in rows:
        if r["iter"] == 1 and r["iter"] <= prev:
            loop += 1
        prev = r["iter"]
        star = " $\\ast$" if r.get("improved") else ""
        body.append(f"{loop} & {r['iter']} & {esc(r['version'])} & {r['seen']['mean_agreement']:.3f} & "
                    f"{r['dev']['mean_agreement']:.3f} & {r['dev']['lost_total']}{star} \\\\")
    return ("\\begin{longtable}{@{}rrlrrr@{}}\n"
            "\\caption{Rounds of the prompt-improvement loop for T1 (Gemini 3.1 Pro screener, 5 runs per abstract; "
            "Opus agent). Agreement is the mean per-criterion agreement with the reference labels over the 69 "
            "records shown to the agent (seen) and the 30 held-out tuning records; $\\ast$ marks a new best on the "
            "held-out records. Loop 2 showed the agent the trajectory of loop 1 and of its own rounds, with "
            "whole-sample scores only.}\\label{tab:t1_tuning}\\\\\n"
            "\\toprule\nloop & round & prompt & seen & held-out & held-out includes lost \\\\\n\\midrule\n\\endfirsthead\n"
            "\\toprule\nloop & round & prompt & seen & held-out & held-out includes lost \\\\\n\\midrule\n\\endhead\n"
            + "\n".join(body) + "\n\\bottomrule\n\\end{longtable}")


def t1_test_table(version="t1v0", model="gemini-3.1-pro-preview", effort="default"):
    """The one-time scoring of the T1 test split with the approved prompt."""
    sys.path.insert(0, str(ROOT))
    from scripts.screening.common import CRITERIA, decide, load_reference, load_sample, reference_agg, row_tiers
    from scripts.screening.evaluate import load_decisions, metrics, run_dir
    from scripts.screening.prompts import load_prompt
    from scripts.screening.metalens_preset import HELP
    marker = ROOT / "search" / "screening" / "tuning" / "test_scored.jsonl"
    if not marker.exists() or version not in marker.read_text():
        raise SystemExit(f"the test split has not been scored with {version} yet")
    ref, sample = load_reference(), load_sample()
    prompt = load_prompt(version)
    dec = load_decisions(run_dir(prompt, model, effort))
    # all labelled records: the prompt is the criteria text as written, so no labelled record
    # was used to change it (the tuning split only tested rewrites that were not adopted)
    test = {rid: r for rid, r in ref.items() if sample.get(rid, {}).get("stratum") == "T1" and "T1" in row_tiers(r)}
    m = metrics(dec, test, sample, ["T1"])
    body = ["\\multicolumn{5}{@{}l}{\\emph{Per criterion (cells the coders assessed)}} \\\\"]
    for c in CRITERIA["T1"]:
        v = m["criteria"][c]
        body.append(f"\\quad {esc(HELP[c][0])} & {v['n']} & {v['agreement']:.2f} & {v['kappa']:.2f} & "
                    f"{v['lost']['count']}/{v['lost']['n']} \\\\")
    t1 = m["tiers"]["T1"]; ne, inc = t1["not_excluded"], t1["included_directly"]
    ids = [rid for rid in test if rid in dec]
    kept = lambda v: v != "exclude"
    same = sum(kept(decide(reference_agg(ref[rid]), ["T1"])["verdicts"]["T1"]) == kept(dec[rid]["decision"]["verdicts"]["T1"])
               for rid in ids)
    lost = sum(kept(decide(reference_agg(ref[rid]), ["T1"])["verdicts"]["T1"]) and not kept(dec[rid]["decision"]["verdicts"]["T1"])
               for rid in ids)
    n_kept = sum(kept(decide(reference_agg(ref[rid]), ["T1"])["verdicts"]["T1"]) for rid in ids)
    body += ["\\multicolumn{5}{@{}l}{\\emph{Decision level: keep for full text or exclude}} \\\\",
             f"\\quad same keep-or-exclude decision as the coders & {len(ids)} & {same / len(ids):.2f} & & \\\\",
             f"\\quad records the coders kept that the screener excludes & {n_kept} & & & {lost} \\\\",
             f"\\quad recall: share of the records the coders kept that the screener keeps & {ne['sensitivity']['n']} & {_ci(ne['sensitivity'])} & & \\\\",
             f"\\quad specificity: share of the records the coders excluded that the screener excludes & {ne['specificity']['n']} & {_ci(ne['specificity'])} & & \\\\",
             "\\multicolumn{5}{@{}l}{\\emph{Stability across the 5 runs}} \\\\",
             f"\\quad criterion cells answered identically in all runs & & {m['run_to_run']['unanimous_share']:.2f} & & \\\\"]
    return ("\\begin{longtable}{@{}>{\\raggedright\\arraybackslash}p{7.2cm}rrrr@{}}\n"
            f"\\caption{{The {NAME['T1']} prompt ({esc(version)}, Gemini 3.1 Pro, 5 runs per abstract, unanimity "
            f"aggregation) scored on all labelled {NAME['T1']} records; the prompt is the criteria text as written, "
            "so no labelled record was used to change it. Per criterion: agreement and "
            "Cohen's $\\kappa$ with the adjudicated reference labels over the cells the coders assessed, and the "
            "number of reference \\emph{true} cells answered \\emph{false} (a lost paper if it decides the "
            "tier). Decision level: each record is kept for full text screening (all criteria true, or some unclear) "
            "or excluded (a criterion false). Recall counts lost papers, specificity extra full-text reading; ranges in "
            "brackets are 95\\% Wilson intervals, and $n$ is the number of records each share is taken over.}\\label{tab:t1_test}\\\\\n"
            "\\toprule\n & n & agreement & $\\kappa$ & true $\\to$ false \\\\\n\\midrule\n\\endfirsthead\n"
            "\\toprule\n & n & agreement & $\\kappa$ & true $\\to$ false \\\\\n\\midrule\n\\endhead\n"
            + "\n".join(body) + "\n\\bottomrule\n\\end{longtable}")


def appendix(blocks):
    out = ["\\section{Search strings}\\label{app:strings}\n"
           "%==========================================================================\n\n"
           "The strings below are the searches of Table~\\ref{tab:terms} as rendered for "
           "OpenAlex; the\nother sources use the same terms in their own syntax. They are "
           "generated from the term\ndefinitions used by the search code, so the two cannot "
           "diverge.\n"]
    for variant, label in TIERS:
        q = esc(render_openalex(variant_groups(variant, blocks))[0])
        out.append(f"\\subsection*{{{NAME[label]}}}\n\n{{\\footnotesize\\ttfamily\\sloppy\\noindent {q}\\par}}\n")
    out.append(prompt_appendix())
    return "\n".join(out)


def _verbatim(text, width=95):
    """Text for a verbatim block: lines wrapped at spaces beyond `width`, nothing else changed."""
    import textwrap
    lines = []
    for line in text.splitlines():
        if len(line) <= width:
            lines.append(line)
            continue
        indent = len(line) - len(line.lstrip())
        lines += textwrap.wrap(line, width=width, subsequent_indent=" " * (indent + 2),
                               break_long_words=False, break_on_hyphens=False, drop_whitespace=True)
    return "\n".join(lines)


def prompt_appendix(version="t1v0"):
    """The abstract screener's request, verbatim: system prompt, user message, answer schema."""
    sys.path.insert(0, str(ROOT))
    from scripts.screening.llm_screen import INSTRUCTION, request_hash, schema_for, user_message
    from scripts.screening.prompts import load_prompt
    p = load_prompt(version)
    schema = schema_for(p.get("tiers"))
    msg = user_message({"title": "<title>", "abstract": "<abstract>"})
    return ("%==========================================================================\n"
            "\\section{Abstract screening prompt}\\label{app:prompt}\n"
            "%==========================================================================\n\n"
            f"The {NAME['T1']} screener (Gemini 3.1 Pro, default reasoning, 5 runs per abstract) receives the "
            f"text below as its system instruction, verbatim (prompt version {esc(version)}, request hash "
            f"{request_hash(p['text'], schema)}); lines longer than 95 characters are wrapped here. Each "
            "record is sent as the user message that follows, and the answer must match the JSON schema at "
            "the end. The criteria are those of Section~\\ref{sec:inclusion_criteria}; the Guidance block is empty "
            "because the criteria text is used as it stands.\n\n"
            "\\subsection*{System instruction}\n{\\footnotesize\n\\begin{verbatim}\n" + _verbatim(p["text"])
            + "\n\\end{verbatim}\n}\n\n\\subsection*{User message}\n{\\footnotesize\n\\begin{verbatim}\n"
            + _verbatim(msg) + "\n\\end{verbatim}\n}\n\n\\subsection*{Answer schema}\n{\\footnotesize\n\\begin{verbatim}\n"
            + _verbatim(json.dumps(schema, indent=1)) + "\n\\end{verbatim}\n}\n")


def main() -> int:
    ap = argparse.ArgumentParser(description=__doc__,
                                 formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--tex", required=True)
    a = ap.parse_args()
    blocks = load_blocks()
    p = Path(a.tex)
    t = p.read_text()

    lab = t.index("\\label{tab:terms}")
    s = t.rindex("\\begin{longtable}", 0, lab)
    e = t.index("\\end{longtable}", lab) + len("\\end{longtable}")
    t = t[:s] + terms_table(blocks) + t[e:]

    if "\\label{tab:sources}" in t:
        lab = t.index("\\label{tab:sources}")
        s = t.rindex("\\begin{longtable}", 0, lab)
        e = t.index("\\end{longtable}", lab) + len("\\end{longtable}")
        t = t[:s] + sources_table_both(blocks) + t[e:]

    for variant, tier in TIERS:
        label = f"\\label{{tab:sources_{tier}}}"
        if label not in t:
            continue
        if not (POOL / f"{tier}_pool.jsonl").exists():
            print(f"no {tier} pool yet; leaving {label} as it is", file=sys.stderr)
            continue
        lab = t.index(label)
        s = t.rindex("\\begin{longtable}", 0, lab)
        e = t.index("\\end{longtable}", lab) + len("\\end{longtable}")
        t = t[:s] + sources_table(blocks, variant, f"tab:sources_{tier}") + t[e:]

    if "\\label{tab:pool_all}" in t:
        lab = t.index("\\label{tab:pool_all}")
        s = t.rindex("\\begin{longtable}", 0, lab)
        e = t.index("\\end{longtable}", lab) + len("\\end{longtable}")
        t = t[:s] + pool_table() + t[e:]
    if "\\label{tab:taxonomy}" in t and TAXONOMY.exists():
        lab = t.index("\\label{tab:taxonomy}")
        s = t.rindex("\\begin{longtable}", 0, lab)
        e = t.index("\\end{longtable}", lab) + len("\\end{longtable}")
        t = t[:s] + taxonomy_table() + t[e:]

    if "\\label{tab:agreement}" in t and (ROOT / "search" / "screening" / "labels_long.csv").exists():
        lab = t.index("\\label{tab:agreement}")
        s = t.rindex("\\begin{longtable}", 0, lab)
        e = t.index("\\end{longtable}", lab) + len("\\end{longtable}")
        t = t[:s] + agreement_table() + t[e:]

    for label, fn in (("\\label{tab:t1_tuning}", t1_tuning_table), ("\\label{tab:t1_test}", t1_test_table)):
        if label in t:
            try:
                table = fn()
            except SystemExit as e:
                print(f"{label}: left as it is ({e})", file=sys.stderr)
                continue
            lab = t.index(label)
            s = t.rindex("\\begin{longtable}", 0, lab)
            e = t.index("\\end{longtable}", lab) + len("\\end{longtable}")
            t = t[:s] + table + t[e:]

    s = t.index("\\section{Search strings}")
    e = t.index("\\end{document}")
    t = t[:s] + appendix(blocks) + "\n" + t[e:]

    p.write_text(t)
    print(f"rewrote the terms table, the sources table and the string appendix in {p}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
