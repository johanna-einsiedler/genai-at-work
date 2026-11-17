#!/usr/bin/env python3
"""Regenerate the search-terms table and the search-string appendix in the paper.

    python3 -m scripts.search.paper_tables --tex overleaf/main.tex            # Work experiments (T1)
    python3 -m scripts.search.paper_tables --tex overleaf/T3.tex --tiers T3   # Labour market effects

The paper's Table of terms and its appendix of full strings are generated from
scripts/search/blocks.json, and its table of sources from the result files and
the screening pool, so what the paper reports is what the code ran. Run this
after any change to the terms or any new search run; it rewrites only those
blocks (found by \\label{tab:terms}, \\label{tab:sources}, \\label{tab:agreement},
\\label{tab:sources_<tier>} for each tier whose pool exists, \\label{tab:taxonomy}
from the taxonomy module, and \\label{app:strings}) and leaves the prose alone.
--tiers names the tiers the file reports: main.tex reports T1 (the default) and
T3.tex, where the labels end in _T3 (tab:terms_T3, ...), reports T3. With one
tier the tables drop their tier column and the agreement table its cross-tier row.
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
from ..paths import ABSTRACT, ABSTRACTS, ABSTRACT_T1, LABELING, SEARCH_RESULTS  # noqa: E402
RESULTS = SEARCH_RESULTS
POOL = ABSTRACTS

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


def terms_table(blocks, tiers=None, label="tab:terms", strings="app:strings"):
    """The terms by role, and by tier when more than one tier is shown."""
    tiers = tiers or [t for _, t in TIERS]
    shown = {NAME[t] for t in tiers} | {"both"}
    body, prev = [], None
    for role, tier, key in ROWS:
        if key not in blocks["blocks"] or tier not in shown:
            continue
        if prev and role.split(",")[0] != prev.split(",")[0]:
            body.append("\\midrule")
        cell = f" & {tier}" if len(tiers) > 1 else ""
        body.append(f"{role}{cell} & \\terms{{{esc('; '.join(blocks['blocks'][key]['terms']))}}} \\\\[3pt]")
        prev = role
    if len(tiers) > 1:
        cols = ("@{}>{\\raggedright\\arraybackslash}p{3.2cm}>{\\raggedright\\arraybackslash}p{2.5cm}"
                ">{\\raggedright\\arraybackslash}p{9.7cm}@{}")
        caption = ("Search terms by role and tier. Within a row the terms are joined by OR; "
                   "a record must match every row of its tier's search.")
        head = "Role & Tier & Terms \\\\"
    else:
        cols = "@{}>{\\raggedright\\arraybackslash}p{3.2cm}>{\\raggedright\\arraybackslash}p{12.2cm}@{}"
        caption = "Search terms by role. Within a row the terms are joined by OR; a record must match every row."
        head = "Role & Terms \\\\"
    return (f"\\begin{{longtable}}{{{cols}}}\n"
            f"\\caption{{{caption} Matching is exact and whole-word on title and abstract. "
            f"The full search strings are given in Appendix~\\ref{{{strings}}}.}}\\label{{{label}}}\\\\\n"
            f"\\toprule\n{head}\n\\midrule\n\\endfirsthead\n"
            f"\\toprule\n{head}\n\\midrule\n\\endhead\n"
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
    dup = sum(1 for d in dropped if ((d.get("dropped_tiers") or {}).get(tier, "")).startswith("duplicate"))
    return {"unique": len(pool) + len(dropped) + len(excluded) + len(na), "filled": filled,
            "dropped": len(dropped), "dropped_terms": len(dropped) - dup, "dropped_duplicates": dup,
            "na": len(na), "screen": len(pool) + len(excluded),
            "flagged": sum(1 for p in pool if p.get("predatory_list")) + len(excluded)}


HEAD = {"T1": "Work\\\\ experiments", "T3": "Labour market\\\\ effects"}   # column heads, two lines


def sources_table_both(blocks, label="tab:sources", tiers=None, terms="tab:terms"):
    """Records per source, one column per tier shown, and the records each source returned
    without an abstract (summed over the tiers shown)."""
    tiers = tiers or [t for _, t in TIERS]
    body, total, no_ab, dates = [], {t: 0 for t in tiers}, 0, {t: [] for t in tiers}
    ncol = len(tiers) + 3
    for group, rows in SOURCES:
        body.append(f"\\multicolumn{{{ncol}}}{{@{{}}l}}{{\\emph{{{group}}}}} \\\\")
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
            body.append(f"\\quad {name} & {access} & {' & '.join(cells)} & {_num(na)} \\\\")
    st = {t: _tier_stats(t) for t in tiers}
    tail = [("All sources, before de-duplication", [total[t] for t in tiers], _num(no_ab)),
            ("Unique records", [st[t]["unique"] for t in tiers], ""),
            ("\\quad missing abstracts filled in", [st[t]["filled"] for t in tiers], ""),
            ("\\quad removed: failed the search terms once the abstract was filled in",
             [st[t]["dropped_terms"] for t in tiers], ""),
            ("\\quad removed: found to duplicate another record once the abstract was filled in",
             [st[t]["dropped_duplicates"] for t in tiers], ""),
            ("\\quad set aside: no abstract retrievable", [st[t]["na"] for t in tiers], ""),
            ("Records for screening", [st[t]["screen"] for t in tiers], ""),
            ("\\quad of which in a journal on the predatory-journal list (flagged)",
             [st[t]["flagged"] for t in tiers], "")]
    fz = frozen_entry(f"{tiers[0]}.primary", blocks)
    window = f"{_long_date(fz['window'][0])} to {_long_date(fz['window'][1])}" if fz else "not yet frozen"
    col = lambda s: f"\\multicolumn{{1}}{{c}}{{\\begin{{tabular}}[b]{{@{{}}c@{{}}}}{s}\\end{{tabular}}}}"
    if len(tiers) > 1:
        searched = "; ".join(f"{NAME[t]} searched {_date_range(min(dates[t]), max(dates[t]))}" for t in tiers)
        caption = (f"Sources searched and the records each returned, by tier (window {window}; {searched}). "
                   f"The tier columns count records that match that tier's search terms of Table~\\ref{{{terms}}}. "
                   "\\emph{No abstract} counts, over the tiers, the records the source returned without an abstract, ")
        head = ("Source & Access & " + " & ".join(col(HEAD[t]) for t in tiers)
                + " & " + col("No\\\\ abstract") + " \\\\")
    else:
        t = tiers[0]
        caption = (f"Sources searched and the records each returned (window {window}; searched "
                   f"{_date_range(min(dates[t]), max(dates[t]))}). \\emph{{Records}} match the search terms of "
                   f"Table~\\ref{{{terms}}}. \\emph{{No abstract}} counts the records the source returned without "
                   "an abstract, ")
        head = "Source & Access & Records & " + col("No\\\\ abstract") + " \\\\"
    caption += ("so the match is the source's own and is verified once the abstract is filled in. "
                "\\emph{Full series}: every paper issued since 2022.")
    return ("\\begin{longtable}{@{}>{\\raggedright\\arraybackslash}p{3.2cm}"
            ">{\\raggedright\\arraybackslash}p{4.1cm}" + "r" * (len(tiers) + 1) + "@{}}\n"
            f"\\caption{{{caption}}}\\label{{{label}}}\\\\\n"
            f"\\toprule\n{head}\n\\midrule\n\\endfirsthead\n"
            f"\\toprule\n{head}\n\\midrule\n\\endhead\n"
            + "\n".join(body) + "\n\\midrule\n"
            + "\n".join(f"\\multicolumn{{2}}{{@{{}}>{{\\raggedright\\arraybackslash}}p{{7.3cm}}}}{{{lab}}} & "
                        + " & ".join(_num(x) for x in v) + f" & {x} \\\\" for lab, v, x in tail)
            + "\n\\bottomrule\n\\end{longtable}")


# ---------------------------------------------------------------- taxonomy

TAXONOMY = LABELING / "taxonomy" / "base.csv"     # the taxonomy module reads it


def _tex_cell(s):
    return esc(" ".join(str(s).split()))


def taxonomy_rows():
    """[(level, variable, categories)] from scripts.extraction.taxonomy, the module the
    extraction prompt, the Metalens preset and the codebook are built from."""
    from ..extraction import taxonomy as T
    return T.manuscript_rows()


def taxonomy_table():
    rows = taxonomy_rows()
    body = []
    for lvl, head in (("study", "Study (once per paper)"), ("task", "Task (one per distinct task)"),
                      ("arm", "Arm (one per condition of a task, the reference arm included)"),
                      ("outcome", "Outcome (one per measure the task is scored on)"),
                      ("result", "Result (one row per arm, outcome measure, subgroup and horizon)")):
        body.append(f"\\multicolumn{{2}}{{@{{}}l}}{{\\emph{{{head}}}}} \\\\")
        body += [f"\\quad {_tex_cell(v)} & {_tex_cell(c)} \\\\" for l, v, c in rows if l == lvl]
    return ("\\begin{longtable}{@{}>{\\raggedright\\arraybackslash}p{4.3cm}"
            ">{\\raggedright\\arraybackslash}p{11.1cm}@{}}\n"
            "\\caption{Variables extracted per included paper, by level, from the review's variable taxonomy "
            "(scripts/extraction/taxonomy.py). Categorical variables list their categories; open fields also "
            "accept the paper's own term; the others are free text or numbers, always with a verbatim quote "
            "and page.}"
            "\\label{tab:taxonomy}\\\\\n"
            "\\toprule\nVariable & Categories or content \\\\\n\\midrule\n\\endfirsthead\n"
            "\\toprule\nVariable & Categories or content \\\\\n\\midrule\n\\endhead\n"
            + "\n".join(body) + "\n\\bottomrule\n\\end{longtable}")


def agreement_table(tiers=None, label="tab:agreement"):
    """Coder agreement before discussion, by tier and by coder pair, from the labelling files;
    with one tier shown, over that tier's verdicts only."""
    sys.path.insert(0, str(ROOT))
    from scripts.screening.common import (CRITERIA, decide, kappa, read_csv, reference_agg,  # noqa
                                          tri)
    from scripts.screening.common import row_tiers as _row_tiers
    ALL = [t for _, t in globals()["TIERS"]]
    tiers = tiers or ALL
    row_tiers = lambda r: [t for t in _row_tiers(r) if t in tiers]
    screen = ABSTRACT
    long = {(r["labeler"], r["record_id"]): r for r in read_csv(screen / "labels_long.csv")}
    asg = {r["record_id"]: r for r in read_csv(screen / "labels_assignment.csv")}
    sample = {r["record_id"]: r for r in read_csv(screen / "labels_sample.csv")}
    both = [rid for rid, a in asg.items() if all((c, rid) in long and int(long[(c, rid)]["complete"])
                                                 for c in (a["coder_a"], a["coder_b"]))
            and rid in sample and sample[rid].get("stratum") in ALL and row_tiers(sample[rid])]
    V = ("keep", "exclude")

    def verdicts(rid, t):                     # keep (include or full text) vs exclude
        a = asg[rid]
        k = lambda c: "exclude" if decide(reference_agg(long[(c, rid)]), [t])["verdicts"][t] == "exclude" else "keep"
        return k(a["coder_a"]), k(a["coder_b"])

    rows = []
    for t in tiers:
        ids = [rid for rid in both if t in row_tiers(sample[rid])]
        vs = [verdicts(rid, t) for rid in ids]
        cells = [(tri(long[(asg[rid]["coder_a"], rid)][c]), tri(long[(asg[rid]["coder_b"], rid)][c]))
                 for rid in ids for c in CRITERIA[t]]
        cells = [(x, y) for x, y in cells if x and y]
        rows.append((t, len(ids), sum(x == y for x, y in vs) / len(vs),
                     kappa([v[0] for v in vs], [v[1] for v in vs], classes=V),
                     len(cells), sum(x == y for x, y in cells) / len(cells),
                     kappa([c[0] for c in cells], [c[1] for c in cells])))
    pairs = []
    for pair in sorted({tuple(sorted((a["coder_a"], a["coder_b"]))) for a in asg.values()}):
        ids = [rid for rid in both if tuple(sorted((asg[rid]["coder_a"], asg[rid]["coder_b"]))) == pair]
        vs = [verdicts(rid, t) for rid in ids for t in row_tiers(sample[rid])]
        pairs.append((pair, len(ids), sum(x == y for x, y in vs) / len(vs),
                      kappa([v[0] for v in vs], [v[1] for v in vs], classes=V)))
    body = ["\\multicolumn{7}{@{}l}{\\emph{By tier}} \\\\"] if len(tiers) > 1 else []
    for t, n, po, k2, nc, pc, kc in rows:
        body.append(f"\\quad {NAME[t]} & {n} & {po:.2f} & {k2:.2f} & {nc} & {pc:.2f} & {kc:.2f} \\\\")
    if len(tiers) > 1:                        # excluded for every tier: a cross-tier verdict
        ea, eb = [], []
        for rid in both:
            a = asg[rid]; ts = row_tiers(sample[rid])
            ea.append(all(v == "exclude" for v in decide(reference_agg(long[(a["coder_a"], rid)]), ts)["verdicts"].values()))
            eb.append(all(v == "exclude" for v in decide(reference_agg(long[(a["coder_b"], rid)]), ts)["verdicts"].values()))
        po = sum(x == y for x, y in zip(ea, eb)) / len(both)
        body.append(f"\\quad Record excluded from the review & {len(both)} & {po:.2f} & "
                    f"{kappa(ea, eb, classes=(True, False)):.2f} & & & \\\\")
        body.append("\\multicolumn{7}{@{}l}{\\emph{By coder pair (all tiers of each record)}} \\\\")
        stop = "coders stop at the first false of a tier"
    else:
        body.append("\\multicolumn{7}{@{}l}{\\emph{By coder pair}} \\\\")
        stop = "coders stop at the first false"
    for pair, n, pv, k3 in pairs:
        body.append(f"\\quad {' and '.join(pair)} & {n} & {pv:.2f} & {k3:.2f} & & & \\\\")
    return ("\\begin{longtable}{@{}>{\\raggedright\\arraybackslash}p{5.6cm}rrrrrr@{}}\n"
            "\\caption{Agreement between the two coders of each record before discussion. Decisions are each "
            "coder's own labels through the decision rule: a record is kept for full text screening (all criteria "
            "true, or some unclear) or excluded (a criterion false); $\\kappa$ is Cohen's kappa; criterion cells "
            f"are the criteria both coders assessed ({stop}).}}"
            f"\\label{{{label}}}\\\\\n"
            "\\toprule\n"
            " & records & \\multicolumn{2}{c}{keep or exclude} & \\multicolumn{3}{c}{criterion cells} \\\\\n"
            "\\cmidrule(lr){3-4}\\cmidrule(lr){5-7}\n"
            " & & agreement & $\\kappa$ & n & agreement & $\\kappa$ \\\\\n"
            "\\midrule\n\\endfirsthead\n"
            "\\toprule\n & records & agreement & $\\kappa$ & n & agreement & $\\kappa$ \\\\\n"
            "\\midrule\n\\endhead\n"
            + "\n".join(body) + "\n\\bottomrule\n\\end{longtable}")


APPENDIX_END = "%== end of the generated appendix (scripts/search/paper_tables.py); the text below is the authors' =="


def appendix(blocks, tiers=None, label="app:strings", terms="tab:terms"):
    tiers = tiers or [t for _, t in TIERS]
    out = [f"\\subsection{{Search strings}}\\label{{{label}}}\n"       # a subsection of the Search appendix (the user, 17 Nov 2026)
           "%==========================================================================\n\n"
           f"The strings below are the searches of Table~\\ref{{{terms}}} as rendered for "
           "OpenAlex; the\nother sources use the same terms in their own syntax. They are "
           "generated from the term\ndefinitions used by the search code, so the two cannot "
           "diverge.\n"]
    for variant, t in TIERS:
        if t not in tiers:
            continue
        q = esc(render_openalex(variant_groups(variant, blocks))[0])
        out.append(f"\\subsection*{{{NAME[t]}}}\n\n{{\\footnotesize\\ttfamily\\sloppy\\noindent {q}\\par}}\n")
    if "T1" in tiers:
        out.append(prompt_appendix())
        stats = ABSTRACT_T1 / "tables" / "appendix_t1_screening.tex"
        if stats.exists():                   # written by screening/abstract/T1/compare.py
            out.append("%==========================================================================\n"
                       + stats.read_text())
    if "T3" in tiers:
        stats3 = ABSTRACT_T1.parent / "T3" / "tables" / "appendix_t3_screening.tex"
        if stats3.exists():                  # written by screening/abstract/T3/compare.py once the pool is screened
            out.append("%==========================================================================\n"
                       + stats3.read_text())
    if "T1" in tiers:
        ext = LABELING / "tables" / "appendix_extraction.tex"
        if ext.exists():                     # written by labeling/compare.py
            out.append("%==========================================================================\n"
                       + ext.read_text())
    out.append(APPENDIX_END + "\n")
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
    p = load_prompt(version, check=False)      # the prompt as applied, whatever the criteria say today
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


def _caption_of(text, label):
    """The \\caption{...} that precedes \\label{label}, or None."""
    tag = "\\label{" + label + "}"
    i = text.find(tag)
    if i < 0:
        return None
    j = text.rfind("\\caption{", 0, i)
    if j < 0:
        return None
    depth, k = 0, j + len("\\caption")
    while k < len(text):
        if text[k] == "{":
            depth += 1
        elif text[k] == "}":
            depth -= 1
            if depth == 0:
                break
        k += 1
    if text[k + 1:i].strip():
        return None                          # something else sits between the caption and the label
    return text[j:k + 1]


def keep_captions(before, after):
    """Captions edited in the manuscript win over generated ones: for every table label that exists
    in both texts, the caption from `before` replaces the generated caption in `after`."""
    import re
    for label in sorted(set(re.findall(r"\\label\{(tab:[^}]+)\}", after))):
        old, new = _caption_of(before, label), _caption_of(after, label)
        if old and new and old != new:
            after = after.replace(new, old, 1)
    return after


GATE = ROOT / "screening" / "fulltext" / "T1" / "sample_size"


def gate_table(label="tab:t1_gate"):
    """The sample-size gate on the papers read in full: the two runs' answers and the decision rule's outcome (second rule
    where n_first_routing_v2.csv exists: both runs over 200 pass, both at 200 or under exclude, the rest routed)."""
    import csv
    rt = list(csv.DictReader((GATE / "n_first_routing.csv").open()))
    yes, no = ("true", "true_firms"), ("false",)
    both = lambda s: sum(1 for r in rt if r["over_r1"] in s and r["over_r2"] in s)
    differ = sum(1 for r in rt if r["over_r1"] != r["over_r2"] and not (r["over_r1"] in yes and r["over_r2"] in yes))
    rows = [("Papers read in full", len(rt)), ("\\emph{The two runs}", None),
            ("\\quad both: a study of more than 200 people", both(yes)), ("\\quad both: no study of more than 200", both(no)),
            ("\\quad both: no count established", both(("unknown",))), ("\\quad differ on the gate", differ)]
    v2f = GATE / "n_first_routing_v2.csv"
    if v2f.exists():
        v2 = list(csv.DictReader(v2f.open())); g = lambda *names: sum(1 for r in v2 if r["group"] in names)
        rows += [("\\emph{Decided by the rule}", None),
                 ("\\quad passed: both runs over 200", g("certain_pass", "D")),
                 ("\\quad \\quad of which a run unsure, or a unit other than individuals", g("D")),
                 ("\\quad excluded: both runs at 200 or under, or statistics per recipient only", g("certain_exclude", "A", "B", "C")),
                 ("\\quad \\quad of which individuals, a run unsure", g("A")), ("\\quad \\quad of which statistics per recipient or document only", g("B")),
                 ("\\quad \\quad of which teams or firms with the people counted", g("C")),
                 ("\\emph{Routed to a reader}", g("E")),
                 ("\\quad no count established", sum(1 for r in v2 if r["route_reason"] == "no count")),
                 ("\\quad the runs disagree on the gate or by more than 5\\% on $n$", sum(1 for r in v2 if r["route_reason"] == "runs disagree")),
                 ("\\quad mixed units", sum(1 for r in v2 if r["route_reason"] == "mixed units"))]
        cap = ("The sample-size gate on the Work experiments papers read in full. Two runs of the same prompt per paper; the rule passes a paper both runs "
               "put over 200 people, excludes one both runs put at 200 or under (or whose statistics both runs find reported per recipient or document only), "
               "and routes the rest to a reader.")
    else:
        routed = [r for r in rt if r["route"] == "1"]; auto = [r for r in rt if r["route"] == "0"]
        rows += [("\\emph{Routed to a coder}", len(routed)),
                 ("\\quad runs differ on the gate or by more than 5\\% on $n$", sum(r["disagree"] == "1" for r in routed)),
                 ("\\quad a run less than certain", sum(r["uncertain"] == "1" for r in routed)),
                 ("\\quad a unit other than individuals", sum(r["not_individual"] == "1" for r in routed)),
                 ("\\quad no count established, or no answer", sum(r["unknown"] == "1" for r in routed)),
                 ("\\emph{Decided by the two runs}", len(auto)),
                 ("\\quad excluded", sum(r["verdict"] in no for r in auto)), ("\\quad passed", sum(r["verdict"] in yes for r in auto))]
        cap = ("The sample-size gate on the Work experiments papers read in full. Two runs of the same prompt per paper; "
               "a paper is routed to a coder for any of the four reasons, which overlap.")
    body = "\n".join(f"{a} & {'' if b is None else f'{b:,}'} \\\\" for a, b in rows)
    return ("\\begin{longtable}{@{}>{\\raggedright\\arraybackslash}p{9cm}r@{}}\n"
            "\\caption{" + cap + "}\\label{" + label + "}\\\\\n"
            "\\toprule\n & papers \\\\\n\\midrule\n\\endfirsthead\n\\toprule\n & papers \\\\\n\\midrule\n\\endhead\n"
            + body + "\n\\bottomrule\n\\end{longtable}")


def gate_check_table(label="tab:t1_gate_check"):
    """The blind checks of the gate: the pilot (labels_pilot.json against n_sample_key.csv) and the second set,
    automatic exclusions (labels_set2.json against n_sample_excluded_key.csv; the passes the key also lists were added to
    the page after the reader had labelled the exclusions, never seen, and are left out)."""
    import csv
    sys.path.insert(0, str(ROOT))
    from scripts.screening.n_first import upper95
    rt = {r["record_id"]: r for r in csv.DictReader((GATE / "n_first_routing.csv").open())}
    sets = [("pilot", GATE / "n_sample_key.csv", GATE / "n_sample" / "labels_pilot.json"),
            ("second set", GATE / "n_sample_excluded_key.csv", GATE / "n_sample" / "labels_set2.json")]
    cols = []
    for _, key, lab in sets:
        drawn = sum(1 for r in csv.DictReader(key.open()) if r.get("gate") != "passed") if key.exists() else 0
        if not lab.exists():
            cols.append({"drawn": drawn}); continue
        L = json.load(lab.open()).get("labels", {})
        c = {"drawn": drawn, "labelled": len(L)}
        ans = {rid: s["over_200"].strip().lower().startswith("yes") for rid, s in L.items()
               if (s.get("over_200") or "").strip() and not s["over_200"].lower().startswith("cannot") and rid in rt}
        verdict = lambda rid: {"true": True, "true_firms": True, "false": False}.get(rt[rid]["verdict"])
        c["na"] = sum(1 for s in L.values() if s.get("unit") == "not_applicable")
        c["na_pass"] = sum(1 for rid, s in L.items() if s.get("unit") == "not_applicable" and rid in rt and verdict(rid) is True)
        c["answered"] = len(ans); c["agree"] = sum(verdict(r) == h for r, h in ans.items())
        rr = [r for r in ans if rt[r]["route"] == "1"]; au = [r for r in ans if rt[r]["route"] == "0"]
        c["routed"] = len(rr); c["routed_wrong"] = sum(verdict(r) != ans[r] for r in rr)
        ex = [r for r in au if verdict(r) is False]; ps = [r for r in au if verdict(r) is True]
        c["ex"] = len(ex); c["ex_wrong"] = sum(ans[r] for r in ex); c["ps"] = len(ps); c["ps_wrong"] = sum(not ans[r] for r in ps)
        c["bound"] = f"{upper95(c['ex_wrong'], len(ex)):.2f}" if ex else ""
        c["snips"] = sum(1 for r in ans if (L[r].get("from_snippets") or "").startswith("yes"))
        cols.append(c)
    rows = [("Papers drawn", "drawn"), ("Papers labelled", "labelled"), ("\\quad gate answered by the reader", "answered"),
            ("\\qquad settled from the listed sentences alone", "snips"), ("\\qquad gate agrees with the reader", "agree"),
            ("\\emph{Routed by the gate}", "routed"), ("\\quad gate differs from the reader", "routed_wrong"),
            ("\\emph{Excluded by the two runs}", "ex"), ("\\quad more than 200 people by the reader", "ex_wrong"),
            ("\\quad one-sided 95\\% upper bound on the error rate", "bound"),
            ("\\emph{Passed by the two runs}", "ps"), ("\\quad 200 people or fewer by the reader", "ps_wrong"),
            ("\\emph{Unit not applicable by the reader}", "na"), ("\\quad passed by the two runs", "na_pass")]
    body = "\n".join(f"{a} & " + " & ".join(str(c.get(k, "")) for c in cols) + " \\\\" for a, k in rows)
    return ("\\begin{longtable}{@{}>{\\raggedright\\arraybackslash}p{8cm}rr@{}}\n"
            "\\caption{Blind checks of the sample-size gate. The reader sees every sentence of the paper that carries an integer "
            "and nothing of the model's numbers or reasoning. Pilot: a stratified draw of 30 papers; second set: 60 papers "
            "the gate excludes on its own, which the reader knew. The routed, excluded and passed rows count "
            "the papers for which the reader answered the gate; a paper whose outcome is not measured per person, team or "
            "firm (unit not applicable) fails the per-unit criterion whatever its size. The bound is "
            "Clopper--Pearson.}\\label{" + label + "}\\\\\n"
            "\\toprule\n & pilot & second set \\\\\n\\midrule\n\\endfirsthead\n\\toprule\n & pilot & second set \\\\\n\\midrule\n\\endhead\n"
            + body + "\n\\bottomrule\n\\end{longtable}")


def flow_counts():
    """The counts of the Work experiments flow, stage by stage, from the files each stage writes."""
    import csv
    st = _tier_stats("T1")
    pool_ids = {json.loads(l)["record_id"] for l in (POOL / "T1_pool.jsonl").open()}
    dec = [json.loads(l) for l in (ROOT / "screening" / "abstract" / "decisions.jsonl").open()]
    kept = [d for d in dec if d.get("status") == "kept" and ("T1" in (d.get("included_tiers") or "") or "T1" in (d.get("fulltext_tiers") or ""))]
    c = {"raw": _found("T1.primary"), "unique": st["unique"], "dropped": st["dropped"], "na": st["na"], "screened": st["screen"],
         "abs_excluded": sum(1 for d in dec if d["record_id"] in pool_ids and d.get("status") == "excluded"),
         "kept": len(kept), "kept_all": sum(1 for d in kept if "T1" in (d.get("included_tiers") or "")),
         "kept_open": sum(1 for d in kept if "T1" not in (d.get("included_tiers") or ""))}
    miss = ROOT / "screening" / "fulltext" / "T1" / "pdf_missing.csv"
    c["missing"] = sum(1 for _ in csv.DictReader(miss.open())) if miss.exists() else None
    rt = {r["record_id"]: r for r in csv.DictReader((GATE / "n_first_routing.csv").open())}
    dropped = [json.loads(l) for l in (POOL / "T1_pool_dropped.jsonl").open()] if (POOL / "T1_pool_dropped.jsonl").exists() else []
    c["dropped_duplicates"] = sum(1 for d in dropped if ((d.get("dropped_tiers") or {}).get("T1", "")).startswith("duplicate"))
    v2f = GATE / "n_first_routing_v2.csv"
    if v2f.exists():                                       # the gate's second rule (17 Nov 2026)
        v2 = {r["record_id"]: r for r in csv.DictReader(v2f.open())}
        c["read"] = len(v2); c["gate_excluded"] = sum(1 for r in v2.values() if r["verdict_v2"] == "exclude")
        c["gate_passed"] = sum(1 for r in v2.values() if r["verdict_v2"] == "pass"); c["routed"] = sum(1 for r in v2.values() if r["verdict_v2"] == "route")
        c["gate_excluded_rule"] = sum(1 for r in v2.values() if r["group"] in ("A", "B", "C"))
        surv = {rid for rid, r in v2.items() if r["verdict_v2"] != "exclude"}; rt = {rid: {"route": "1" if v2[rid]["verdict_v2"] == "route" else "0"} for rid in v2}
    else:
        c["read"] = len(rt); c["gate_excluded"] = sum(1 for r in rt.values() if r["route"] == "0" and r["verdict"] == "false")
        c["gate_passed"] = sum(1 for r in rt.values() if r["route"] == "0" and r["verdict"] == "true"); c["routed"] = sum(1 for r in rt.values() if r["route"] == "1")
        c["gate_excluded_rule"] = 0
        surv = {rid for rid, r in rt.items() if r["route"] == "1" or r["verdict"] == "true"}
    sf = ROOT / "screening" / "fulltext" / "T1" / "other_criteria" / "fulltext_scores.csv"
    sc = {r["record_id"]: min(float(r[k + "_judge"]) for k in ("t1_ai_treatment", "t1_work_outcome", "t1_design"))
          for r in csv.DictReader(sf.open()) if r["status"] == "done" and r["record_id"] in surv} if sf.exists() else {}
    gold = ROOT / "screening" / "fulltext" / "T1" / "other_criteria" / "gold_v2" / "calibration_gold_v2_2.csv"
    gv = {r["record_id"]: r["verdict_v2"] for r in csv.DictReader(gold.open())} if gold.exists() else {}
    low = [rid for rid, v in sc.items() if v < 0.05]
    c["pass2"] = len(sc); c["below"] = len(low); c["below_gold_exclude"] = sum(1 for rid in low if gv.get(rid) == "exclude")
    c["below_gold_open"] = sum(1 for rid in low if gv.get(rid) == "open"); c["below_audit"] = sum(1 for rid in low if rid not in gv)
    c["kept2"] = sum(1 for rid, v in sc.items() if v >= 0.05)
    c["kept2_routed"] = sum(1 for rid, v in sc.items() if v >= 0.05 and rt[rid]["route"] == "1")
    po = ROOT / "screening" / "fulltext" / "T1" / "other_criteria" / "excl_audit" / "passed_on.txt"
    c["passed_on"] = len([l for l in po.read_text().split() if l]) if po.exists() else None
    rd = ROOT / "screening" / "fulltext" / "T1" / "sample_size" / "n_sample" / "set3_decisions.csv"
    c["routed_settled"] = sum(1 for r in csv.DictReader(rd.open()) if r["stratum"] == "settle" and r["decision"].startswith("exclude")) if rd.exists() else None
    return c


def flow_figure(label="fig:t1_flow"):
    """A PRISMA-style flow of the Work experiments records, every count read from the stage files (flow_counts)."""
    c = flow_counts(); n = lambda k: f"{c[k]:,}"
    audit = (f"{n('below_audit')} read in the audit: {n('passed_on')} pass on" if c["passed_on"] is not None else f"{n('below_audit')} read in the audit (pending)")
    settled = (f"{n('kept2_routed')} with the sample size settled by a reader: {n('routed_settled')} excluded" if c["routed_settled"] is not None
               else f"{n('kept2_routed')} routed by the gate, sample size to be settled by a reader")
    missing = n("missing") if c["missing"] is not None else f"{c['kept'] - c['read']:,}"
    tex = r"""\begin{figure}[htbp]
\centering
\begin{tikzpicture}[node distance=3mm and 6mm, every node/.style={font=\footnotesize},
  box/.style={draw, rounded corners=2pt, align=left, inner sep=4pt, text width=6.4cm, minimum height=7mm},
  excl/.style={box, text width=5.6cm, fill=gray!8},
  arr/.style={-{Latex[length=2mm]}, thick, gray!60!black}]
\node[box] (s) {\textbf{Identification.} Records returned by the sources: """ + n("raw") + r"""\\ unique after de-duplication: """ + n("unique") + r"""};
\node[excl, right=of s] (s_out) {Removed once the abstract was filled in: """ + f"{c['dropped'] - c['dropped_duplicates']:,}" + r""" failing the search terms, """ + f"{c['dropped_duplicates']:,}" + r""" duplicates; """ + n("na") + r""" without a retrievable abstract};
\node[box, below=of s] (a) {\textbf{Abstract screening}: """ + n("screened") + r""" records (model, five runs)};
\node[excl, right=of a] (a_out) {Excluded at the abstract: """ + n("abs_excluded") + r""" (unanimous in five runs; 0 of 150 random exclusions found relevant)};
\node[box, below=of a] (k) {Kept for full text: """ + n("kept") + r""" (""" + n("kept_all") + r""" meet every criterion at the abstract, """ + n("kept_open") + r""" undecided on one)};
\node[excl, right=of k] (k_out) {Full text not retrieved: """ + missing + r"""};
\node[box, below=of k] (g) {\textbf{Full text, pass 1 --- the sample-size gate}: """ + n("read") + r""" papers, two runs each};
\node[excl, right=of g] (g_out) {Excluded by the gate: """ + n("gate_excluded") + r""" (""" + n("gate_excluded_rule") + r""" of them by the rule on papers its first version had routed); audit: 0 of 58 read, and a random 30 of the latter};
\node[box, below=of g] (p) {\textbf{Full text, pass 2 --- criteria 1, 2 and 4}: """ + n("pass2") + r""" papers (""" + n("gate_passed") + r""" passed by the gate, """ + n("routed") + r""" routed: no count, runs disagree or mixed units)};
\node[excl, right=of p] (p_out) {Below the cut of 0.05: """ + n("below") + r""" --- """ + n("below_gold_exclude") + r""" calibration excludes, """ + audit + r""", """ + n("below_gold_open") + r""" open};
\node[box, below=of p] (e) {Kept: """ + n("kept2") + r""" papers; """ + settled + r"""};
\node[box, below=of e] (x) {\textbf{Extraction}, routing flags and the validation sample (pending)};
\draw[arr] (s) -- (a); \draw[arr] (a) -- (k); \draw[arr] (k) -- (g); \draw[arr] (g) -- (p); \draw[arr] (p) -- (e); \draw[arr] (e) -- (x);
\draw[arr] (s) -- (s_out); \draw[arr] (a) -- (a_out); \draw[arr] (k) -- (k_out); \draw[arr] (g) -- (g_out); \draw[arr] (p) -- (p_out);
\end{tikzpicture}
\caption{Flow of the Work experiments records, from the searches to extraction. Every count is read from the files the stages write; the figure is regenerated by \texttt{paper\_tables}.}\label{""" + label + r"""}
\end{figure}"""
    return tex


def decision_tree(label="fig:t1_tree"):
    """The Work experiments records as a decision tree: one question per stage, the records that continue on the
    downward edge, the records removed in the grey box beside it; every count from flow_counts()."""
    c = flow_counts(); n = lambda k: f"{c[k]:,}"
    terms = c["dropped"] - c["dropped_duplicates"]
    after_terms = c["unique"] - terms
    after_dup = after_terms - c["dropped_duplicates"]
    included = c["kept2"] - c["routed_settled"] + (c["passed_on"] or 0)
    final = f"{included:,} papers" + ("" if c["passed_on"] is not None else f" (the {c['below_audit']} exclusions in the audit may add a few back)")
    crit_out = (f"Excluded: {n('below')} ({n('below_gold_exclude')} decided by the coders in the calibration, {n('below_audit')} read in the exclusion audit"
                + (f", {n('below_gold_open')} left open" if c["below_gold_open"] else "") + ")")
    steps = [  # (name, stage text, out text, count on the edge to the next stage)
        ("s", r"\textbf{Records returned by the searches}\\ " + n("raw") + r" returned; " + n("unique") + r" distinct once a record returned by several sources is merged", None, n("unique")),
        ("q1", r"\textbf{Search terms confirmed on the abstract?}", f"No: {terms:,} removed", f"{after_terms:,}"),
        ("q2", r"\textbf{Duplicate of another record?}", f"Yes: {n('dropped_duplicates')} removed", f"{after_dup:,}"),
        ("q3", r"\textbf{Abstract retrievable?}", f"No: {n('na')} removed", n("screened")),
        ("a", r"\textbf{Abstract screening}: " + n("screened") + r" records, five model runs each; a record with a criterion false in every run is excluded", f"Excluded: {n('abs_excluded')}", n("kept")),
        ("f", r"\textbf{Full text retrieved?} " + n("kept") + r" records", f"No: {n('missing')} missing", n("read")),
        ("g", r"\textbf{Full text screening, sample size}: " + n("read") + r" papers, two model runs each, a fixed rule on the counts", f"Excluded by the rule: {n('gate_excluded')} (audited: 0 of 88 read were over 200)", n("pass2")),
        ("p", r"\textbf{Full text screening, other criteria}: " + n("pass2") + r" papers (" + n("gate_passed") + r" passed by the rule, " + n("routed") + r" routed to the coder), a model judge against the calibration cut", crit_out, n("kept2")),
        ("r", r"\textbf{Routed papers, sample size settled by the coder}: " + n("kept2_routed") + r" of the " + n("kept2") + r" kept papers", f"Excluded: {n('routed_settled')}", f"{included:,}"),
        ("x", r"\textbf{Included for extraction}: " + final, None, None),
    ]
    out = [r"\begin{figure}[htbp]", r"\centering",
           r"\begin{tikzpicture}[node distance=3.5mm and 7mm, every node/.style={font=\footnotesize},",
           r"  stage/.style={draw, rounded corners=2pt, align=left, inner sep=4pt, text width=6.4cm},",
           r"  gone/.style={draw, rounded corners=2pt, align=left, inner sep=4pt, text width=5cm, fill=gray!8},",
           r"  arr/.style={-{Latex[length=2mm]}, thick, gray!60!black}, lab/.style={font=\scriptsize, inner sep=1pt, fill=white}]"]
    prev = None
    for name, text, removed, _ in steps:
        pos = f", below=of {prev}" if prev else ""
        out.append(f"\\node[stage{pos}] ({name}) {{{text}}};")
        if removed:
            out.append(f"\\node[gone, right=of {name}] ({name}_out) {{{removed}}};")
            out.append(f"\\draw[arr] ({name}) -- ({name}_out);")
        prev = name
    for (name, _, _, cnt), (nxt, _, _, _) in zip(steps, steps[1:]):
        out.append(f"\\draw[arr] ({name}) -- node[lab, right] {{{cnt}}} ({nxt});")
    out += [r"\end{tikzpicture}",
            r"\caption{The Work experiments records from the searches to extraction, one decision per stage: the records that continue are counted on the downward edge, the records removed in the box beside it. "
            r"Every count is read from the files the stages write; the figure is regenerated by \texttt{paper\_tables}.}\label{" + label + "}",
            r"\end{figure}"]
    return "\n".join(out)


def prisma_figure(label="fig:t1_prisma"):
    """The Work experiments records as a PRISMA 2020 flow: identification, screening (abstracts, retrieval, eligibility),
    included; the phase on the left, exclusions with their reasons on the right; every count from flow_counts()."""
    c = flow_counts(); n = lambda k: f"{c[k]:,}"
    terms = c["dropped"] - c["dropped_duplicates"]
    included = c["kept2"] - c["routed_settled"] + (c["passed_on"] or 0)
    excluded_ft = c["gate_excluded"] + c["below"] + c["routed_settled"]
    pending = "" if c["passed_on"] is not None else f"\\\\ (the exclusion audit of {n('below_audit')} papers is pending)"
    tex = r"""\begin{figure}[htbp]
\centering
\begin{tikzpicture}[node distance=4mm and 6mm, every node/.style={font=\footnotesize},
  box/.style={draw, rounded corners=2pt, align=left, inner sep=4pt, text width=6.2cm},
  excl/.style={box, text width=5.6cm, fill=gray!8},
  phase/.style={draw, rounded corners=2pt, fill=gray!15, font=\footnotesize\bfseries, inner sep=3pt, rotate=90, anchor=south},
  arr/.style={-{Latex[length=2mm]}, thick, gray!60!black}]
\node[box] (id) {Records identified from nine sources:\\ """ + n("raw") + r""" returned, """ + n("unique") + r""" once a record returned by several sources is merged};
\node[excl, right=of id] (id_out) {Records removed before screening:\\ """ + f"{terms:,}" + r""" not matching the search terms once the abstract was filled in\\ """ + n("dropped_duplicates") + r""" duplicates of another record\\ """ + n("na") + r""" without a retrievable abstract};
\node[box, below=of id] (scr) {Records screened on the abstract: """ + n("screened") + r"""\\ (five model runs each)};
\node[excl, right=of scr] (scr_out) {Records excluded: """ + n("abs_excluded") + r"""\\ (a criterion false in every run)};
\node[box, below=of scr] (ret) {Reports sought for retrieval: """ + n("kept") + r"""};
\node[excl, right=of ret] (ret_out) {Reports not retrieved: """ + n("missing") + r"""};
\node[box, below=of ret] (elig) {Reports assessed for eligibility: """ + n("read") + r"""\\ (sample size: two model runs and a rule, the routed papers settled by a coder; criteria 1, 2 and 4: a model judge against the calibration cut)};
\node[excl, right=of elig] (elig_out) {Reports excluded: """ + f"{excluded_ft:,}" + r"""\\ """ + n("gate_excluded") + r""" sample size, by the rule\\ """ + n("below") + r""" criteria 1, 2 or 4, by the judge\\ """ + n("routed_settled") + r""" sample size, by the coder (routed papers)};
\node[box, below=of elig] (inc) {Studies included: """ + f"{included:,}" + r""" papers""" + pending + r"""};
\node[phase, left=5mm of id] {Identification};
\node[phase, left=5mm of ret] {Screening};
\node[phase, left=5mm of inc] {Included};
\draw[arr] (id) -- (scr); \draw[arr] (scr) -- (ret); \draw[arr] (ret) -- (elig); \draw[arr] (elig) -- (inc);
\draw[arr] (id) -- (id_out); \draw[arr] (scr) -- (scr_out); \draw[arr] (ret) -- (ret_out); \draw[arr] (elig) -- (elig_out);
\end{tikzpicture}
\caption{PRISMA 2020 flow of the Work experiments records. Every count is read from the files the stages write; the figure is regenerated by \texttt{paper\_tables}.}\label{""" + label + r"""}
\end{figure}"""
    return tex


def flow_table(label="tab:t1_flow"):
    """The flow of the Work experiments records as a table, stage by stage, from flow_counts()."""
    c = flow_counts(); n = lambda k: f"{c[k]:,}"
    dropped_terms = c["dropped"] - c["dropped_duplicates"]   # the rest of the removals after backfill are duplicates (identity.py)
    audit = (f"{n('below_audit')} read in the audit ({n('passed_on')} pass on)" if c["passed_on"] is not None else f"{n('below_audit')} read in the audit")
    settled = (f"{n('kept2_routed')} routed, {n('routed_settled')} of them excluded once the reader settled their size" if c["routed_settled"] is not None
               else f"{n('kept2_routed')} routed, their sample size settled by a reader")
    missing = c["missing"] if c["missing"] is not None else c["kept"] - c["read"]
    rows = [("\\emph{(1) Search}: nine sources, 1 January 2022 to 4 October 2026", f"{n('raw')} records"),
            ("\\quad unique after de-duplication", n("unique")),
            (f"\\quad removed once the abstract was filled in ({dropped_terms:,} failed the terms, {c['dropped_duplicates']} duplicates) / set aside, no abstract retrievable", f"$-$\\,{n('dropped')} / $-$\\,{n('na')}"),
            ("\\quad records screened at the abstract", n("screened")),
            ("\\emph{(2) Abstract screening} (prompt t1v0, five runs)", f"excluded {n('abs_excluded')}"),
            (f"\\quad kept for full text ({n('kept_all')} met every criterion, {n('kept_open')} undecided on one)", n("kept")),
            ("\\quad full text not retrieved", f"$-$\\,{missing:,}"),
            ("\\quad read in full", n("read")),
            ("\\emph{(3) Sample-size gate} (two runs; more than 200 people in a with-versus-without-AI study)", f"excluded {n('gate_excluded')}"),
            (f"\\quad of which {n('gate_excluded_rule')} by the rule on papers its first version had routed; audit: 0 of 58 read, and a random 30 of these", ""),
            (f"\\quad survivors ({n('gate_passed')} passed, {n('routed')} routed: no count, runs disagree, mixed units)", n("pass2")),
            ("\\emph{(4) Criteria 1, 2 and 4} (the judge under t1v3, cut 0.05)", f"below the cut {n('below')}"),
            (f"\\quad of which: {n('below_gold_exclude')} calibration excludes, {n('below_gold_open')} calibration paper left open (passes on), {audit}", ""),
            (f"\\quad kept ({c['kept2'] - c['kept2_routed']:,} passed by the gate; {settled})", n("kept2")),
            ("\\emph{(5) Extraction}, routing flags and the validation sample", "pending")]
    body = "\n".join(f"{a} & {b} \\\\" for a, b in rows)
    return ("\\begin{longtable}{@{}>{\\raggedright\\arraybackslash}p{11.2cm}>{\\raggedleft\\arraybackslash}p{3.4cm}@{}}\n"
            "\\caption{The flow of the Work experiments records, stage by stage. Every count is read from the files the stages write; "
            "the table is regenerated by \\texttt{paper\\_tables} together with Figure~\\ref{fig:t1_flow}.}\\label{" + label + "}\\\\\n"
            "\\toprule\nStage & Records \\\\\n\\midrule\n\\endfirsthead\n\\toprule\nStage & Records \\\\\n\\midrule\n\\endhead\n"
            + body + "\n\\bottomrule\n\\end{longtable}")


def _swap_fig(t, label, make):
    """The figure environment that carries \\label{label} replaced by make(); t unchanged when absent."""
    tag = f"\\label{{{label}}}"
    if tag not in t:
        return t
    lab = t.index(tag)
    s = t.rindex("\\begin{figure}", 0, lab)
    e = t.index("\\end{figure}", lab) + len("\\end{figure}")
    return t[:s] + make() + t[e:]


def _swap(t, label, make):
    """The longtable that carries \\label{label} replaced by make(); t unchanged when absent."""
    tag = f"\\label{{{label}}}"
    if tag not in t:
        return t
    lab = t.index(tag)
    s = t.rindex("\\begin{longtable}", 0, lab)
    e = t.index("\\end{longtable}", lab) + len("\\end{longtable}")
    return t[:s] + make() + t[e:]


def main() -> int:
    ap = argparse.ArgumentParser(description=__doc__,
                                 formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--tex", required=True)
    ap.add_argument("--tiers", nargs="+", choices=list(NAME), default=["T1"],
                    help="the tiers the file reports (default T1, main.tex; T3 for T3.tex, "
                         "whose labels end in _T3)")
    a = ap.parse_args()
    blocks = load_blocks()
    tiers = [t for _, t in TIERS if t in a.tiers]
    suffix = "" if "T1" in tiers else "_" + "".join(tiers)
    L = lambda name: f"{name}{suffix}"
    p = Path(a.tex)
    t = p.read_text()
    t0 = t                                   # the manuscript as the authors left it

    t = _swap(t, L("tab:terms"), lambda: terms_table(blocks, tiers, L("tab:terms"), L("app:strings")))
    t = _swap(t, L("tab:sources"), lambda: sources_table_both(blocks, L("tab:sources"), tiers, L("tab:terms")))

    for variant, tier in TIERS:              # per-tier tables with the "only here" column
        label = f"tab:sources_{tier}"
        if label == L("tab:sources") or f"\\label{{{label}}}" not in t:
            continue
        if not (POOL / f"{tier}_pool.jsonl").exists():
            print(f"no {tier} pool yet; leaving {label} as it is", file=sys.stderr)
            continue
        t = _swap(t, label, lambda: sources_table(blocks, variant, label))

    t = _swap(t, "tab:pool_all", pool_table)
    if TAXONOMY.exists():
        t = _swap(t, "tab:taxonomy", taxonomy_table)
    if (ABSTRACT / "labels_long.csv").exists():
        t = _swap(t, L("tab:agreement"), lambda: agreement_table(tiers, L("tab:agreement")))

    if "T1" in tiers and (GATE / "n_first_routing.csv").exists():
        t = _swap(t, "tab:t1_gate", gate_table)
        t = _swap(t, "tab:t1_gate_check", gate_check_table)
        t = _swap_fig(t, "fig:t1_flow", flow_figure)
        t = _swap_fig(t, "fig:t1_tree", decision_tree)
        t = _swap_fig(t, "fig:t1_prisma", prisma_figure)
        t = _swap(t, "tab:t1_flow", flow_table)
        main_tab = ABSTRACT_T1 / "tables" / "t1_main.tex"
        if main_tab.exists():                # written by screening/abstract/T1/compare.py
            t = _swap(t, "tab:t1_abstract", lambda: main_tab.read_text().rstrip("\n"))

    tag = f"\\label{{{L('app:strings')}}}"
    if tag in t:                             # the appendix: from the strings section to the end
        i = t.index(tag)
        s = max(t.rfind("\\section{", 0, i), t.rfind("\\subsection{", 0, i))   # the strings heading, section or subsection
        if APPENDIX_END in t:                # the authors' own sections follow the marker and stay
            e = t.index(APPENDIX_END) + len(APPENDIX_END) + 1
        else:
            e = t.index("\\end{document}") if "\\end{document}" in t else len(t)
        t = t[:s] + appendix(blocks, tiers, L("app:strings"), L("tab:terms")) + "\n" + t[e:]

    t = keep_captions(t0, t)
    p.write_text(t)
    print(f"rewrote the terms table, the sources table, the agreement table and the appendix in {p} "
          f"({', '.join(NAME[t] for t in tiers)})")
    return 0


if __name__ == "__main__":
    sys.exit(main())
