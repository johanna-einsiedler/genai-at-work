#!/usr/bin/env python3
"""Compare the Work experiments abstract screener with the human labels in this folder.

    python3 compare.py            # writes llm_decisions.csv, tables/*.tex, tables/summary.md
    python3 compare.py --quiet    # files only

Reads only the files next to it (see README.md): abstracts.csv (the pool), labels.csv (the human
labels: the labelled sample's two coders and the adjudicated reference, the follow-up reader's
labels, the full-text verdicts) and llm_labels.csv (the screener's runs). The screener's decision per record is recomputed here
from llm_labels.csv: a criterion is "true" or "false" only if all runs say so and
"unclear" otherwise; a record is excluded when a criterion is false, kept for full text
otherwise (included directly when every criterion is true).

Tables written to tables/:
  t1_initial.tex    the first labelling round (two coders per record, adjudicated reference)
                    against the screener: per criterion and at the decision level
  t1_followup.tex   the follow-up reading of 150 screener exclusions and 30 decoys by one
                    author against the screener
  t1_recall.tex     recall of the abstract stage: labelled sample, audit of the exclusions,
                    both pooled; Wilson intervals and one-sided 95% bounds
  t1_summary.tex    the one table the manuscript carries: pool, first round, follow-up, recall
  appendix_t1_screening.tex   the summary table with a short introduction, for the appendix

Wilson intervals follow Wilson (1927) with z = 1.96; one-sided bounds are Clopper-Pearson.
Cohen's kappa is computed over the classes true / false / unclear for criterion cells and
keep / exclude for decisions.
"""

import argparse
import csv
import json
import math
from collections import Counter, defaultdict
from pathlib import Path

HERE = Path(__file__).resolve().parent
TABLES = HERE / "tables"
C = ["t1_ai_treatment", "t1_work_outcome", "t1_per_person_team", "t1_design"]
NAME = {"t1_ai_treatment": "AI as the treatment", "t1_work_outcome": "A work outcome",
        "t1_per_person_team": "Measured per person, team or firm",
        "t1_design": "Experimental or quasi-experimental design"}
TRI = ("true", "false", "unclear")


# ------------------------------------------------------------------ statistics
def wilson(k, n, z=1.96):
    if n == 0:
        return float("nan"), float("nan"), float("nan")
    p = k / n
    d = 1 + z * z / n
    c = (p + z * z / (2 * n)) / d
    h = z * math.sqrt(p * (1 - p) / n + z * z / (4 * n * n)) / d
    return p, max(0.0, c - h), min(1.0, c + h)


def binom_cdf(k, n, p):
    return sum(math.comb(n, i) * p ** i * (1 - p) ** (n - i) for i in range(k + 1))


def cp_upper(k, n, alpha=0.05):
    """One-sided (1 - alpha) Clopper-Pearson upper bound on a proportion."""
    lo, hi = 0.0, 1.0
    for _ in range(100):
        mid = (lo + hi) / 2
        if binom_cdf(k, n, mid) > alpha:
            lo = mid
        else:
            hi = mid
    return hi


def kappa(a, b, classes=TRI):
    n = len(a)
    if n == 0:
        return float("nan")
    po = sum(x == y for x, y in zip(a, b)) / n
    ca, cb = Counter(a), Counter(b)
    pe = sum((ca[c] / n) * (cb[c] / n) for c in classes)
    return 1.0 if pe == 1 else (po - pe) / (1 - pe)


def ci(k, n):
    p, lo, hi = wilson(k, n)
    return f"{p:.2f} [{lo:.2f}, {hi:.2f}]"


# ------------------------------------------------------------------ data
def read(name):
    with (HERE / name).open(newline="", encoding="utf-8") as f:
        return list(csv.DictReader(f))


def aggregate(values):
    vals = [v for v in values if v]
    if not vals:
        return ""
    if all(v == "true" for v in vals):
        return "true"
    if all(v == "false" for v in vals):
        return "false"
    return "unclear"


def verdict(agg):
    vals = [agg.get(c, "") for c in C]
    if any(v == "false" for v in vals):
        return "exclude"
    if all(v == "true" for v in vals):
        return "include"
    return "full_text"


def first_false(agg):
    return next((c for c in C if agg.get(c) == "false"), "")


def labelled(agg):
    """Stop-at-first-false: a record is labelled once a criterion is false or all four are set."""
    vals = [agg.get(c, "") for c in C]
    return any(v == "false" for v in vals) or all(vals)


def screener_decisions(runs):
    by = defaultdict(list)
    for r in runs:
        by[r["record_id"]].append(r)
    out = {}
    for rid, rs in by.items():
        agg = {c: aggregate(r[c] for r in rs) for c in C}
        unanimous = {c: len({r[c] for r in rs if r[c]}) == 1 for c in C}
        out[rid] = {"record_id": rid, "runs": len(rs), **agg, "verdict": verdict(agg),
                    "exclusion_criterion": first_false(agg),
                    "unanimous_cells": sum(unanimous.values())}
    return out


# ------------------------------------------------------------------ tables
def esc(s):
    return s.replace("&", "\\&").replace("%", "\\%").replace("_", "\\_")


def longtable(colspec, caption, label, head, body):
    return ("\\begin{longtable}{" + colspec + "}\n"
            f"\\caption{{{caption}}}\\label{{{label}}}\\\\\n"
            "\\toprule\n" + head + " \\\\\n\\midrule\n\\endfirsthead\n"
            "\\toprule\n" + head + " \\\\\n\\midrule\n\\endhead\n"
            + "\n".join(body) + "\n\\bottomrule\n\\end{longtable}")


def per_criterion_rows(records, human, model):
    """records: ids; human[rid][c], model[rid][c] -> rows (name, n, agreement, kappa, lost, ref_true)."""
    rows = []
    for c in C:
        xs = [(human[rid][c], model[rid][c]) for rid in records if human[rid].get(c) and model[rid].get(c)]
        n = len(xs)
        agree = sum(x == y for x, y in xs) / n if n else float("nan")
        ref_true = sum(x == "true" for x, _ in xs)
        lost = sum(x == "true" and y == "false" for x, y in xs)
        rows.append((NAME[c], n, agree, kappa([x for x, _ in xs], [y for _, y in xs]), lost, ref_true))
    return rows


def meets_criteria(ref, dec, resolutions):
    """The labelled records that meet the criteria, the recall's denominator: coder includes (every
    criterion true) count as meeting without a full-text read; coder-unclear kept records only when
    read in full and found to meet (fulltext_resolutions.csv); coder-unclear kept records with no
    resolution are left out. `lost` are the meeting records the screener excludes."""
    res = {r["record_id"]: r["meets_criteria"] for r in resolutions}
    meets, unresolved, not_meeting = [], [], []
    for rid in ref:
        if not labelled(ref[rid]) or rid not in dec or verdict(ref[rid]) == "exclude":
            continue
        if verdict(ref[rid]) == "include" or res.get(rid) == "yes":
            meets.append(rid)
        elif rid not in res:
            unresolved.append(rid)
        else:
            not_meeting.append(rid)
    return {"meets": meets, "unresolved": unresolved, "not_meeting": not_meeting,
            "lost": [r for r in meets if dec[r]["verdict"] == "exclude"]}


def initial_table(batch1, dec, resolutions, summary):
    ref = {r["record_id"]: {c: r[f"ref_{c}"] for c in C} for r in batch1}
    ids = [rid for rid in ref if labelled(ref[rid]) and rid in dec]
    body = ["\\multicolumn{5}{@{}l}{\\emph{Per criterion (cells the coders assessed)}} \\\\"]
    crit_rows = per_criterion_rows(ids, ref, dec)
    for name, n, agree, k, lost, ref_true in crit_rows:
        body.append(f"\\quad {esc(name)} & {n} & {agree:.2f} & {k:.2f} & {lost}/{ref_true} \\\\")
    kept_h = {rid: verdict(ref[rid]) != "exclude" for rid in ids}
    kept_m = {rid: dec[rid]["verdict"] != "exclude" for rid in ids}
    same = sum(kept_h[r] == kept_m[r] for r in ids)
    n_kept = sum(kept_h.values())
    m = meets_criteria(ref, dec, resolutions)
    n_meets, lost = len(m["meets"]), m["lost"]
    n_excl = len(ids) - n_kept
    tn = sum(1 for r in ids if not kept_h[r] and not kept_m[r])
    una = sum(dec[r]["unanimous_cells"] for r in ids) / (4 * len(ids))
    body += ["\\multicolumn{5}{@{}l}{\\emph{Decision level: keep for full text or exclude}} \\\\",
             f"\\quad same keep-or-exclude decision as the coders & {len(ids)} & {same / len(ids):.2f} & & \\\\",
             f"\\quad records that meet the criteria when read in full that the screener excludes & {n_meets} & & & {len(lost)} \\\\",
             f"\\quad recall: share of the records that meet the criteria when read in full that the screener keeps & {n_meets} & {ci(n_meets - len(lost), n_meets)} & & \\\\",
             f"\\quad specificity: share of the records the coders excluded that the screener excludes & {n_excl} & {ci(tn, n_excl)} & & \\\\",
             "\\multicolumn{5}{@{}l}{\\emph{Stability across the 5 runs}} \\\\",
             f"\\quad criterion cells answered identically in all runs & & {una:.2f} & & \\\\"]
    summary.update({"n_labelled": len(ids), "n_coder_kept": n_kept, "lost": lost, "n_coder_excluded": n_excl, "criteria": crit_rows,
                    "meets": (n_meets - len(lost), n_meets), "unresolved": m["unresolved"], "not_meeting": m["not_meeting"],
                    "screener_kept_labelled": sum(kept_m.values()),
                    "ppv": (sum(kept_h[r] and kept_m[r] for r in ids), sum(kept_m.values())),
                    "labelled_excluded_by_screener": sum(1 for r in ids if not kept_m[r]),
                    "labelled_excluded_relevant": len(lost), "same": same / len(ids), "unanimous": una,
                    "recall_ci": wilson(n_meets - len(lost), n_meets), "spec_ci": wilson(tn, n_excl)})
    cap = ("The Work experiments screener (prompt t1v0, Gemini 3.1 Pro, 5 runs per abstract, unanimity aggregation) "
           f"against the adjudicated labels of the first labelling round ({len(ids)} records labelled by two coders "
           "each). Per criterion: agreement and Cohen's $\\kappa$ over the cells the coders assessed (coders stop at "
           "the first false), and the number of reference \\emph{true} cells the screener answered \\emph{false} "
           "(a lost paper if it decides the record). Decision level: a record is kept for full text screening (all "
           "criteria true, or some unclear) or excluded (a criterion false). Recall is taken over the records that "
           "meet the criteria when read in full: the coders' includes, and their unclear records that pass at full "
           f"text ({len(m['unresolved'])} unclear records the screener kept are not yet read and are left out). "
           "Ranges in brackets are 95\\% Wilson intervals, and $n$ is the number of records each share is taken over.")
    return longtable("@{}>{\\raggedright\\arraybackslash}p{7.2cm}rrrr@{}", cap, "tab:t1_test",
                     " & n & agreement & $\\kappa$ & true $\\to$ false", body)


def followup_table(audit, dec, summary):
    reader = {r["record_id"]: {c: r[f"ref_{c}"] for c in C} for r in audit}
    excl = [r["record_id"] for r in audit if r["set"] == "audit_exclusion"]
    decoy = [r["record_id"] for r in audit if r["set"] != "audit_exclusion"]
    body = [f"\\multicolumn{{5}}{{@{{}}l}}{{\\emph{{Random screener exclusions ({len(excl)} records)}}}} \\\\"]
    for name, n, agree, k, lost, ref_true in per_criterion_rows(excl, reader, dec):
        body.append(f"\\quad {esc(name)} & {n} & {agree:.2f} & {k:.2f} & \\\\")
    same_reason = sum(first_false(reader[r]) == dec[r]["exclusion_criterion"] for r in excl if first_false(reader[r]))
    n_reason = sum(1 for r in excl if first_false(reader[r]))
    kept = [r for r in excl if labelled(reader[r]) and verdict(reader[r]) != "exclude"]
    resolved = {r["record_id"]: r["fulltext_meets_criteria"] for r in audit}
    kept_after = [r for r in kept if resolved.get(r, "") != "no"]
    body += [f"\\quad excluded on the same criterion as the screener & {n_reason} & {same_reason / n_reason:.2f} & & \\\\",
             f"\\quad kept by the reader from the abstract & {len(excl)} & & & {len(kept)} \\\\",
             f"\\quad kept by the reader after reading the full text & {len(excl)} & & & {len(kept_after)} \\\\",
             f"\\multicolumn{{5}}{{@{{}}l}}{{\\emph{{Decoys: screener keeps scored $\\geq 0.9$ at full text ({len(decoy)} records)}}}} \\\\"]
    for name, n, agree, k, lost, ref_true in per_criterion_rows(decoy, reader, dec):
        body.append(f"\\quad {esc(name)} & {n} & {agree:.2f} & {k:.2f} & \\\\")
    kept_d = sum(1 for r in decoy if verdict(reader[r]) != "exclude")
    body.append(f"\\quad kept by the reader & {len(decoy)} & {ci(kept_d, len(decoy))} & & \\\\")
    summary.update({"audit_n": len(excl), "audit_kept": kept, "audit_kept_after": kept_after,
                    "decoy_n": len(decoy), "decoy_kept": kept_d,
                    "same_reason": (same_reason, n_reason)})
    cap = ("The follow-up reading by one author, after the first round: a random sample of the screener's "
           "exclusions and, mixed in unmarked, screener keeps whose full text the model later scored highest, "
           "so that the reader could not tell exclusions from includes. Labels are those after a consistency "
           "review that was blind to the screener's decisions. Per criterion: agreement and Cohen's $\\kappa$ with the screener "
           "over the cells the reader assessed. The one exclusion the reader kept from the abstract was read in "
           "full and does not meet the criteria.")
    return longtable("@{}>{\\raggedright\\arraybackslash}p{7.2cm}rrrr@{}", cap, "tab:t1_followup",
                     " & n & agreement & $\\kappa$ & kept", body)


def recall_table(batch1, audit, dec, resolutions, summary):
    n_pool = summary["n_pool"]
    n_kept_pool = summary["n_kept_pool"]
    n_excl_pool = n_pool - n_kept_pool
    ppv_k, ppv_n = summary["ppv"]
    ft = HERE / "fulltext_counts.json"
    if ft.exists():                                       # the full-text passes have run: the kept share, scaled to the kept records
        c = json.loads(ft.read_text())
        found = c["kept_after_fulltext"] / c["with_fulltext"] * n_kept_pool
        summary["found_basis"] = (f"the {c['kept_after_fulltext']} records kept after full-text screening, scaled from the "
                                  f"{c['with_fulltext']} with a full text to the {n_kept_pool} kept")
    else:                                                 # before full text: the labelled keeps the coders also kept
        found = ppv_k / ppv_n * n_kept_pool
        summary["found_basis"] = f"{ppv_k} of {ppv_n} labelled keeps kept by the coders too, applied to the pool"
    # labelled sample: recall over the records that meet the criteria when read in full (initial_table)
    meets_kept, n_meets = summary["meets"]
    # audit; the labelled sample's exclusions count a relevant record the same way, read in full
    a_n, a_k = summary["audit_n"], len(summary["audit_kept_after"])
    l_n, l_k = summary["labelled_excluded_by_screener"], summary["labelled_excluded_relevant"]
    rows = []
    for label, k, n in (("audit of the exclusions", a_k, a_n),
                        ("audit and the labelled sample's exclusions, pooled", a_k + l_k, a_n + l_n)):
        p, lo, hi = wilson(k, n)
        up = cp_upper(k, n)
        rows.append((label, k, n, p, lo, hi, up, p * n_excl_pool, lo * n_excl_pool, hi * n_excl_pool, up * n_excl_pool,
                     found / (found + p * n_excl_pool), found / (found + hi * n_excl_pool),
                     found / (found + lo * n_excl_pool), found / (found + up * n_excl_pool)))
    body = ["\\multicolumn{4}{@{}l}{\\emph{Labelled sample (first round)}} \\\\",
            f"\\quad records that meet the criteria when read in full that the screener keeps & {meets_kept}/{n_meets} & {ci(meets_kept, n_meets)} & \\\\",
            "\\multicolumn{4}{@{}l}{\\emph{Elusion: relevant records among the exclusions read}} \\\\"]
    for label, k, n, p, lo, hi, up, m, mlo, mhi, mup, r, rlo, rhi, rup in rows:
        body.append(f"\\quad {label} & {k}/{n} & {p:.3f} [{lo:.3f}, {hi:.3f}] & {up:.3f} \\\\")
    body.append(f"\\multicolumn{{4}}{{@{{}}l}}{{\\emph{{Implied for the pool ({n_excl_pool:,} excluded, {n_kept_pool} kept, "
                f"{found:.0f} relevant among the kept)}}}} \\\\")
    for label, k, n, p, lo, hi, up, m, mlo, mhi, mup, r, rlo, rhi, rup in rows:
        body.append(f"\\quad missed records, {label} & {m:.0f} & [{mlo:.0f}, {mhi:.0f}] & {mup:.0f} \\\\")
        body.append(f"\\quad recall, {label} & {r:.2f} & [{rlo:.2f}, {rhi:.2f}] & {rup:.2f} \\\\")
    summary.update({"found": found, "recall_rows": rows})
    cap = ("Recall of the abstract stage for Work experiments. A relevant record is one that meets the criteria "
           "when read in full: the coders' includes, and their unclear records that pass at full text (unclear "
           f"records not yet read are left out: {len(summary['unresolved'])}). The labelled sample gives recall "
           "directly; the elusion rows estimate the relevant records left among the exclusions from the exclusions "
           "read (the audit alone, and pooled with the screener's exclusions in the labelled sample, which are a random "
           "sample of exclusions too). Ranges in brackets are 95\\% Wilson intervals; the last column is the "
           "one-sided 95\\% Clopper-Pearson bound (an upper bound on the elusion and on the misses, a lower bound on "
           f"recall). The number of relevant records among the kept is {summary['found_basis']}.")
    return longtable("@{}>{\\raggedright\\arraybackslash}p{5.9cm}rlr@{}", cap, "tab:t1_recall",
                     " & count & estimate [95\\% interval] & one-sided bound", body)


def summary_table(s):
    ppv_k, ppv_n = s["ppv"]
    n_excl_pool = s["n_pool"] - s["n_kept_pool"]
    cr = s["criteria"]
    ag = [r[2] for r in cr]; ka = [r[3] for r in cr]; ncell = [r[1] for r in cr]
    r_audit, r_pool = s["recall_rows"]
    def rr(row):
        label, k, n, p, lo, hi, up, m, mlo, mhi, mup, r, rlo, rhi, rup = row
        return k, n, p, lo, hi, up, m, mlo, mhi, mup, r, rlo, rhi, rup
    ak, an, ap_, alo, ahi, aup, am, amlo, amhi, amup, ar, arlo, arhi, arup = rr(r_audit)
    pk, pn, pp, plo, phi, pup, pm, pmlo, pmhi, pmup, pr, prlo, prhi, prup = rr(r_pool)
    sec = lambda t: f"\\multicolumn{{3}}{{@{{}}l}}{{\\emph{{{t}}}}} \\\\"
    def rate(k, n, digits=2):
        p_, lo, hi = wilson(k, n)
        return f"{p_:.{digits}f}", f"[{lo:.{digits}f}, {hi:.{digits}f}]"
    n_cells = 4 * s["n_labelled"]
    meets_v, meets_i = rate(*s["meets"]); ppv_v, ppv_i = rate(ppv_k, ppv_n)
    same_v, same_i = rate(*s["same_reason"]); dec_v, dec_i = rate(s["decoy_kept"], s["decoy_n"])

    body = [sec(f"First labelling round: {s['n_labelled']} records, two coders each, adjudicated"),
            f"\\quad same keep-or-exclude decision as the coders & {s['same']:.2f} & \\\\",
            f"\\quad recall: records that meet the criteria when read in full that the screener keeps (n = {s['meets'][1]}) & {meets_v} & {meets_i} \\\\",
            f"\\quad specificity: coder-excluded records the screener excludes (n = {s['n_coder_excluded']}) & {s['spec_ci'][0]:.2f} & [{s['spec_ci'][1]:.2f}, {s['spec_ci'][2]:.2f}] \\\\",
            f"\\quad precision: screener keeps the coders also kept (n = {ppv_n}) & {ppv_v} & {ppv_i} \\\\",
            f"\\quad criterion cells answered identically in all five runs (n = {n_cells}) & {s['unanimous']:.2f} & \\\\",
            sec(f"Follow-up reading by one author: {s['audit_n']} random exclusions and {s['decoy_n']} decoys"),
            f"\\quad exclusions excluded on the same criterion as the screener & {same_v} & {same_i} \\\\",
            f"\\quad decoys (screener keeps scored $\\geq 0.9$ at full text) kept by the reader & {dec_v} & {dec_i} \\\\"]
    cap = ("The Work experiments abstract screener (prompt t1v0, Gemini 3.1 Pro, 5 runs per abstract, unanimity "
           "aggregation) against the human labels. The first round's labels are the adjudicated labels of two coders "
           "per record; a relevant record is one that meets the criteria when read in full (the coders' includes, and "
           "their unclear records that pass at full text). The follow-up records are a random sample of the screener's "
           "exclusions and, mixed in unmarked, screener keeps whose full text the model later scored highest. Intervals "
           "are 95\\% Wilson.")
    return longtable("@{}>{\\raggedright\\arraybackslash}p{10.5cm}rl@{}", cap, "tab:t1_summary",
                     " & estimate & 95\\% interval", body)


def main_table(s):
    """The main-text table: the pool and the screener's decisions, and the recall of the stage."""
    n_excl_pool = s["n_pool"] - s["n_kept_pool"]
    sec = lambda t: f"\\multicolumn{{3}}{{@{{}}l}}{{\\emph{{{t}}}}} \\\\"
    r_audit, r_pool = s["recall_rows"]
    (_, ak, an, ap_, alo, ahi, aup, am, amlo, amhi, amup, ar, arlo, arhi, arup) = r_audit
    (_, pk, pn, pp, plo, phi, pup, pm, pmlo, pmhi, pmup, pr, prlo, prhi, prup) = r_pool
    body = [sec("Pool and screener decisions"),
            f"\\quad records in the Work experiments pool & {s['n_pool']:,} & \\\\",
            f"\\quad excluded by the screener & {n_excl_pool:,} & {n_excl_pool / s['n_pool']:.2f} \\\\",
            f"\\quad kept for full text screening & {s['n_kept_pool']} & {s['n_kept_pool'] / s['n_pool']:.2f} \\\\",
            f"\\quad \\quad every criterion true & {s['n_include_pool']} & \\\\",
            f"\\quad \\quad a criterion unclear & {s['n_fulltext_pool']} & \\\\",
            "\\midrule",
            " & estimate & 95\\% interval \\\\",
            "\\midrule",
            sec(f"Recall of the stage ({s['found']:.0f} relevant expected among the kept, {n_excl_pool:,} exclusions)"),
            f"\\quad elusion: relevant among the exclusions read, audit alone (n = {an}) & {ap_:.3f} & [{alo:.3f}, {ahi:.3f}] \\\\",
            f"\\quad elusion, pooled with the labelled sample's exclusions (n = {pn}) & {pp:.3f} & [{plo:.3f}, {phi:.3f}] \\\\",
            f"\\quad missed records, audit alone & {am:.0f} & [{amlo:.0f}, {amhi:.0f}] \\\\",
            f"\\quad missed records, pooled & {pm:.0f} & [{pmlo:.0f}, {pmhi:.0f}] \\\\",
            f"\\quad recall, audit alone & {ar:.2f} & [{arlo:.2f}, {arhi:.2f}] \\\\",
            f"\\quad recall, pooled with the labelled sample's exclusions & {pr:.2f} & [{prlo:.2f}, {prhi:.2f}] \\\\"]
    cap = ("The abstract screener on the Work experiments pool, and the recall of the stage. A record is kept when every "
           "criterion is true in all five runs or a criterion is unclear, and excluded when a criterion is false in every run. "
           "Elusion is the share of the exclusions read that meet the criteria when read in full (the audit of 150 random "
           "exclusions alone, and pooled with the screener's exclusions in the labelled sample); missed records and recall apply "
           f"it to all exclusions against the relevant records expected among the kept: {s['found_basis']}. Intervals are 95\\% Wilson.")
    return longtable("@{}>{\\raggedright\\arraybackslash}p{10.5cm}rl@{}", cap, "tab:t1_abstract", " & records & share", body)


def gold_table(batch1, dec, summary):
    """The screener and each coder against the gold standard (the adjudicated reference labels), at the decision level
    (keep for full text or exclude): records compared, agreement, Cohen's kappa, recall and specificity. A coder is
    compared on the records they labelled; the gold was adjudicated from the coders' own labels, so their agreement
    with it is not independent of it."""
    kept = lambda r, p: all(r.get(f"{p}{c}", "") != "false" for c in C)
    rows = [r for r in batch1 if r["record_id"] in dec and any(r.get(f"ref_{c}") for c in C)]
    pairs = {"screener": [(kept(r, "ref_"), dec[r["record_id"]]["verdict"] != "exclude") for r in rows]}
    for r in rows:
        g = kept(r, "ref_")
        for side in ("a", "b"):
            if labelled({c: r.get(f"{side}_{c}", "") for c in C}):          # a criterion false or all four set; a row left with a blank (one of coder1's) is not a decision and was counted as a keep until 30 Nov 2026
                pairs.setdefault(r.get(f"coder_{side}") or side, []).append((g, kept(r, f"{side}_")))
    def kap(x, y):
        n = len(x); po = sum(a == b for a, b in zip(x, y)) / n
        pe = sum((x.count(k) / n) * (y.count(k) / n) for k in (True, False))
        return (po - pe) / (1 - pe) if pe < 1 else float("nan")
    body = []
    for name in ["screener"] + sorted(k for k in pairs if k != "screener"):
        p_ = pairs[name]; n = len(p_); g = [a for a, _ in p_]; m = [b for _, b in p_]
        agree = sum(a == b for a, b in p_); gk = [b for a, b in p_ if a]; ge = [b for a, b in p_ if not a]
        rk, rn, sk, sn = sum(gk), len(gk), sum(not b for b in ge), len(ge)
        label = "screener (Gemini 3.1 Pro, t1v0)" if name == "screener" else esc(name)
        body.append(f"\\quad {label} & {n} & {ci(agree, n)} & {kap(g, m):.2f} & {rk / rn:.2f} ({rk}/{rn}) & {sk / sn:.2f} ({sk}/{sn}) \\\\")
    summary["gold_n"] = len(rows)
    cap = (f"The abstract screener and each coder against the gold standard: the adjudicated reference labels of the {len(rows)} "
           "labelled Work experiments records that carry one, at the decision level (a record is kept for full text screening when no "
           "criterion is false, excluded otherwise). Agreement is the share of records with the same keep-or-exclude decision as the "
           "gold standard (95\\% Wilson interval), $\\kappa$ Cohen's kappa, recall the share of the gold standard's kept records the "
           "rater keeps, specificity the share of its excluded records the rater excludes. Each coder is compared on the records they "
           "labelled; the gold standard was adjudicated from the coders' own labels, so a coder's agreement with it is not independent of it.")
    return longtable("@{}>{\\raggedright\\arraybackslash}p{4.4cm}rlrll@{}", cap, "tab:t1_summary",
                     " & records & agreement & $\\kappa$ & recall & specificity", body)


def appendix(tables):
    intro = ("\\section{Abstract screening statistics}\\label{app:t1_screening}\n"
             "Table~\\ref{tab:t1_summary} reports the Work experiments abstract screener and each coder against the gold "
             "standard, the adjudicated reference labels, at the decision level: agreement, Cohen's $\\kappa$, recall and "
             "specificity; the pool decisions and the recall of the stage are Table~\\ref{tab:t1_abstract} of the main text. "
             "It is produced by \\texttt{compare.py} from the files in "
             "\\texttt{results/abstract\\_screening\\_T1}, where the per-criterion tables behind it are kept as well.\n")
    return intro + "\n\n".join(tables) + "\n"


def summary_md(s):
    ppv_k, ppv_n = s["ppv"]
    lines = ["# Work experiments abstract screening: summary", "",
             f"- labelled records (first round): {s['n_labelled']}; coders kept {s['n_coder_kept']}; records that meet the criteria "
             f"when read in full {s['meets'][1]} (coder-unclear records read and not meeting: {len(s['not_meeting'])}; unresolved, left out: "
             f"{len(s['unresolved'])} {' '.join(s['unresolved'])}); screener lost {len(s['lost'])} ({' '.join(s['lost'])}); "
             f"recall {s['recall_ci'][0]:.3f} [{s['recall_ci'][1]:.3f}, {s['recall_ci'][2]:.3f}]; "
             f"specificity {s['spec_ci'][0]:.3f} [{s['spec_ci'][1]:.3f}, {s['spec_ci'][2]:.3f}]; same decision {s['same']:.3f}; "
             f"unanimous cells {s['unanimous']:.3f}",
             f"- precision of the screener's keeps on the labelled sample: {ppv_k}/{ppv_n}; pool kept {s['n_kept_pool']} of "
             f"{s['n_pool']} -> {s['found']:.0f} relevant expected among the kept",
             f"- follow-up: {s['audit_n']} exclusions read, kept from the abstract {len(s['audit_kept'])} "
             f"({' '.join(s['audit_kept'])}), kept after full text {len(s['audit_kept_after'])}; same exclusion criterion as the "
             f"screener {s['same_reason'][0]}/{s['same_reason'][1]}; decoys kept {s['decoy_kept']}/{s['decoy_n']}", ""]
    for label, k, n, p, lo, hi, up, m, mlo, mhi, mup, r, rlo, rhi, rup in s["recall_rows"]:
        lines.append(f"- {label}: {k}/{n}, elusion {p:.4f} [{lo:.4f}, {hi:.4f}] (one-sided upper {up:.4f}); "
                     f"misses {m:.0f} [{mlo:.0f}, {mhi:.0f}] (upper {mup:.0f}); recall {r:.3f} [{rlo:.3f}, {rhi:.3f}] "
                     f"(one-sided lower {rup:.3f})")
    return "\n".join(lines) + "\n"


def main() -> int:
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--quiet", action="store_true")
    a = ap.parse_args()
    abstracts = read("abstracts.csv")
    runs = read("llm_labels.csv")
    labels = read("labels.csv")
    batch1 = [r for r in labels if r["set"] == "labelled"]
    audit = [r for r in labels if r["set"].startswith("audit")]
    resolutions = [{"record_id": r["record_id"], "meets_criteria": r["fulltext_meets_criteria"]} for r in batch1 if r["fulltext_meets_criteria"]]
    dec = screener_decisions(runs)
    in_pool = {r["record_id"] for r in abstracts if r["in_pool"] == "1"}
    title = {r["record_id"]: r["title"] for r in abstracts}
    rows = [{**dec[rid], "in_pool": int(rid in in_pool), "title": title.get(rid, "")} for rid in sorted(dec)]
    TABLES.mkdir(exist_ok=True)
    with (TABLES / "llm_decisions.csv").open("w", newline="", encoding="utf-8") as f:
        w = csv.DictWriter(f, fieldnames=["record_id", "in_pool", "title", "runs"] + C
                           + ["verdict", "exclusion_criterion", "unanimous_cells"])
        w.writeheader()
        w.writerows(rows)
    summary = {"n_pool": len(in_pool), "n_kept_pool": sum(1 for r in rows if r["in_pool"] and r["verdict"] != "exclude"),
               "n_include_pool": sum(1 for r in rows if r["in_pool"] and r["verdict"] == "include"),
               "n_fulltext_pool": sum(1 for r in rows if r["in_pool"] and r["verdict"] == "full_text")}
    t_initial = initial_table(batch1, dec, resolutions, summary)
    t_follow = followup_table(audit, dec, summary)
    t_recall = recall_table(batch1, audit, dec, resolutions, summary)
    TABLES.mkdir(exist_ok=True)
    (TABLES / "t1_initial.tex").write_text(t_initial + "\n")
    (TABLES / "t1_followup.tex").write_text(t_follow + "\n")
    (TABLES / "t1_recall.tex").write_text(t_recall + "\n")
    (TABLES / "t1_followup_summary.tex").write_text(summary_table(summary) + "\n")   # the labelled-sample and follow-up statistics, kept on file
    t_summary = gold_table(batch1, dec, summary)
    (TABLES / "t1_summary.tex").write_text(t_summary + "\n")
    (TABLES / "t1_main.tex").write_text(main_table(summary) + "\n")
    (TABLES / "appendix_t1_screening.tex").write_text(appendix([t_summary]))
    md = summary_md(summary)
    (TABLES / "summary.md").write_text(md)
    if not a.quiet:
        print(md)
        print(f"-> tables/llm_decisions.csv ({len(rows)} records), tables/t1_initial.tex, tables/t1_followup.tex, "
              f"tables/t1_recall.tex, tables/appendix_t1_screening.tex, tables/summary.md")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
