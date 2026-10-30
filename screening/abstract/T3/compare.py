#!/usr/bin/env python3
"""Compare the Labour market effects abstract screener with the human labels in this folder.

    python3 compare.py            # writes llm_decisions.csv, tables/*.tex, tables/summary.md
    python3 compare.py --quiet    # files only

A twin of screening/abstract/T1/compare.py. Reads only the files next to it (see README.md):
labels.csv (both labelling rounds' coders and the reference, the full-text verdicts, later the
follow-up reader) and llm_labels.csv (the screener's runs). The screener's decision per record is
recomputed here from llm_labels.csv: a criterion is "true"
or "false" only if all runs say so and "unclear" otherwise; a record is excluded when a
criterion is false, kept for full text otherwise (included directly when every criterion is true).

Recall is taken over the records that meet the criteria when read in full: the coders'
includes (every criterion true) count as meeting; coder-unclear kept records count only when
read in full and found to meet (fulltext_resolutions.csv); unclear records not yet read are
left out and counted in the caption.

Tables written to tables/:
  t3_initial.tex    both labelling rounds (two coders per record, the reference) against the
                    screener: per criterion and at the decision level
  t3_followup.tex   the follow-up reading of screener exclusions and decoys by one author
                    (once labels_audit_reader.csv exists)
  t3_recall.tex     recall of the abstract stage: labelled sample, audit of the exclusions,
                    both pooled (the elusion rows once the pool is screened and the audit read)
  t3_summary.tex    the one table the manuscript carries
  appendix_t3_screening.tex   the summary table with a short introduction, for the appendix,
                    written once the pool is screened (paper_tables.py inserts it then)
Wilson intervals follow Wilson (1927) with z = 1.96; one-sided bounds are Clopper-Pearson.
"""

import argparse
import csv
import math
from collections import Counter, defaultdict
from pathlib import Path

HERE = Path(__file__).resolve().parent
TABLES = HERE / "tables"
C = ["t3_ai_treatment_exposure", "t3_labour_outcome", "t3_data", "t3_mapped_units"]
NAME = {"t3_ai_treatment_exposure": "AI as the treatment or exposure", "t3_labour_outcome": "A labour-market outcome",
        "t3_data": "Quantitative evidence from data", "t3_mapped_units": "Mapped to work units"}
TRI = ("true", "false", "unclear")
PROMPT = "t3v1"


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
    p = HERE / name
    if not p.exists():
        return []
    with p.open(newline="", encoding="utf-8") as f:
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
                    "exclusion_criterion": first_false(agg), "unanimous_cells": sum(unanimous.values())}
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
    """The labelled records that meet the criteria (the recall's denominator): coder includes count
    as meeting without a full-text read; coder-unclear kept records only when read in full and found
    to meet; coder-unclear kept records with no resolution are left out."""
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


def initial_table(labels, dec, resolutions, summary):
    ref = {r["record_id"]: {c: r[f"ref_{c}"] for c in C} for r in labels}
    ids = [rid for rid in ref if labelled(ref[rid]) and rid in dec]
    batches = Counter(r["set"].replace("batch", "") for r in labels if r["record_id"] in ids)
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
    summary.update({"n_labelled": len(ids), "batches": dict(batches), "n_coder_kept": n_kept, "lost": lost,
                    "n_coder_excluded": n_excl, "criteria": crit_rows,
                    "meets": (n_meets - len(lost), n_meets), "unresolved": m["unresolved"], "not_meeting": m["not_meeting"],
                    "screener_kept_labelled": sum(kept_m.values()),
                    "ppv": (sum(kept_h[r] and kept_m[r] for r in ids), sum(kept_m.values())),
                    "labelled_excluded_by_screener": sum(1 for r in ids if not kept_m[r]),
                    "labelled_excluded_relevant": len(lost), "same": same / len(ids), "unanimous": una,
                    "recall_ci": wilson(n_meets - len(lost), n_meets), "spec_ci": wilson(tn, n_excl)})
    rounds = " and ".join(f"{n} records of batch {b}" for b, n in sorted(batches.items()))
    cap = (f"The Labour market effects screener (prompt {PROMPT}, Gemini 3.1 Pro, 5 runs per abstract, unanimity "
           f"aggregation) against the reference labels of the two labelling rounds ({rounds}, each labelled by two "
           "coders). Per criterion: agreement and Cohen's $\\kappa$ over the cells the coders assessed (coders stop at "
           "the first false), and the number of reference \\emph{true} cells the screener answered \\emph{false} "
           "(a lost paper if it decides the record). Decision level: a record is kept for full text screening (all "
           "criteria true, or some unclear) or excluded (a criterion false). Recall is taken over the records that "
           "meet the criteria when read in full: the coders' includes, and their unclear records that pass at full "
           f"text ({len(m['unresolved'])} unclear records the screener kept are not yet read and are left out). "
           "Ranges in brackets are 95\\% Wilson intervals, and $n$ is the number of records each share is taken over.")
    return longtable("@{}>{\\raggedright\\arraybackslash}p{7.2cm}rrrr@{}", cap, "tab:t3_test",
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
    resolved = {r["record_id"]: r.get("fulltext_meets_criteria", "") for r in audit}
    kept_after = [r for r in kept if resolved.get(r, "") != "no"]
    body += [f"\\quad excluded on the same criterion as the screener & {n_reason} & {same_reason / n_reason if n_reason else float('nan'):.2f} & & \\\\",
             f"\\quad kept by the reader from the abstract & {len(excl)} & & & {len(kept)} \\\\",
             f"\\quad kept by the reader after reading the full text & {len(excl)} & & & {len(kept_after)} \\\\"]
    kept_d = sum(1 for r in decoy if verdict(reader[r]) != "exclude")
    if decoy:
        body.append(f"\\multicolumn{{5}}{{@{{}}l}}{{\\emph{{Decoys: screener keeps ({len(decoy)} records)}}}} \\\\")
        for name, n, agree, k, lost, ref_true in per_criterion_rows(decoy, reader, dec):
            body.append(f"\\quad {esc(name)} & {n} & {agree:.2f} & {k:.2f} & \\\\")
        body.append(f"\\quad kept by the reader & {len(decoy)} & {ci(kept_d, len(decoy))} & & \\\\")
    corrected = sum(int(r.get("corrected_after_review") or 0) for r in audit)
    summary.update({"audit_n": len(excl), "audit_kept": kept, "audit_kept_after": kept_after,
                    "decoy_n": len(decoy), "decoy_kept": kept_d, "corrected": corrected,
                    "same_reason": (same_reason, n_reason)})
    cap = ("The follow-up reading by one author, after the labelling rounds: a random sample of the screener's "
           "exclusions and, mixed in unmarked, screener keeps, so that the reader could not tell exclusions from "
           "includes. Per criterion: agreement and Cohen's $\\kappa$ with the screener over the cells the reader "
           "assessed. An exclusion the reader keeps from the abstract is read in full before it counts as a loss.")
    return longtable("@{}>{\\raggedright\\arraybackslash}p{7.2cm}rrrr@{}", cap, "tab:t3_followup",
                     " & n & agreement & $\\kappa$ & kept", body)


def recall_table(summary):
    meets_kept, n_meets = summary["meets"]
    body = ["\\multicolumn{4}{@{}l}{\\emph{Labelled sample (both rounds)}} \\\\",
            f"\\quad records that meet the criteria when read in full that the screener keeps & {meets_kept}/{n_meets} & {ci(meets_kept, n_meets)} & \\\\"]
    rows = []
    if summary.get("pool_complete") and "audit_n" in summary:
        n_excl_pool = summary["n_pool"] - summary["n_kept_pool"]
        ppv_k, ppv_n = summary["ppv"]
        found = ppv_k / ppv_n * summary["n_kept_pool"]
        a_n, a_k = summary["audit_n"], len(summary["audit_kept_after"])
        l_n, l_k = summary["labelled_excluded_by_screener"], summary["labelled_excluded_relevant"]
        for label, k, n in (("audit of the exclusions", a_k, a_n),
                            ("audit and the labelled sample's exclusions, pooled", a_k + l_k, a_n + l_n)):
            p, lo, hi = wilson(k, n)
            up = cp_upper(k, n)
            rows.append((label, k, n, p, lo, hi, up, p * n_excl_pool, lo * n_excl_pool, hi * n_excl_pool, up * n_excl_pool,
                         found / (found + p * n_excl_pool), found / (found + hi * n_excl_pool),
                         found / (found + lo * n_excl_pool), found / (found + up * n_excl_pool)))
        body.append("\\multicolumn{4}{@{}l}{\\emph{Elusion: relevant records among the exclusions read}} \\\\")
        for label, k, n, p, lo, hi, up, *_ in rows:
            body.append(f"\\quad {label} & {k}/{n} & {p:.3f} [{lo:.3f}, {hi:.3f}] & {up:.3f} \\\\")
        body.append(f"\\multicolumn{{4}}{{@{{}}l}}{{\\emph{{Implied for the pool ({n_excl_pool:,} excluded, {summary['n_kept_pool']} kept, "
                    f"{found:.0f} relevant among the kept)}}}} \\\\")
        for label, k, n, p, lo, hi, up, m, mlo, mhi, mup, r, rlo, rhi, rup in rows:
            body.append(f"\\quad missed records, {label} & {m:.0f} & [{mlo:.0f}, {mhi:.0f}] & {mup:.0f} \\\\")
            body.append(f"\\quad recall, {label} & {r:.2f} & [{rlo:.2f}, {rhi:.2f}] & {rup:.2f} \\\\")
        summary["found"] = found
    else:
        body.append("\\multicolumn{4}{@{}l}{\\emph{Elusion rows follow once the pool is screened and the audit of the exclusions is read}} \\\\")
    summary["recall_rows"] = rows
    cap = ("Recall of the abstract stage for Labour market effects. A relevant record is one that meets the criteria "
           "when read in full: the coders' includes, and their unclear records that pass at full text (unclear "
           f"records not yet read are left out: {len(summary['unresolved'])}). The labelled sample gives recall "
           "directly; the elusion rows estimate the relevant records left among the exclusions from the exclusions "
           "read. Ranges in brackets are 95\\% Wilson intervals; the last column is the one-sided 95\\% Clopper-Pearson "
           "bound (an upper bound on the elusion and on the misses, a lower bound on recall).")
    return longtable("@{}>{\\raggedright\\arraybackslash}p{5.9cm}rlr@{}", cap, "tab:t3_recall",
                     " & count & estimate [95\\% interval] & one-sided bound", body)


def summary_table(s):
    ppv_k, ppv_n = s["ppv"]
    cr = s["criteria"]
    sec = lambda t: f"\\multicolumn{{3}}{{@{{}}l}}{{\\emph{{{t}}}}} \\\\"
    def rate(k, n, digits=2):
        p_, lo, hi = wilson(k, n)
        return f"{p_:.{digits}f}", f"[{lo:.{digits}f}, {hi:.{digits}f}]"
    n_cells = 4 * s["n_labelled"]
    meets_v, meets_i = rate(*s["meets"]); ppv_v, ppv_i = rate(ppv_k, ppv_n)
    body = []
    if s.get("pool_complete"):
        n_excl_pool = s["n_pool"] - s["n_kept_pool"]
        body += [sec("Pool and screener decisions"),
                 f"\\quad records in the Labour market effects pool & {s['n_pool']:,} & \\\\",
                 f"\\quad excluded by the screener & {n_excl_pool:,} & {n_excl_pool / s['n_pool']:.2f} \\\\",
                 f"\\quad kept for full text screening & {s['n_kept_pool']} & {s['n_kept_pool'] / s['n_pool']:.2f} \\\\",
                 "\\midrule"]
    rounds = " and ".join(f"{n} of batch {b}" for b, n in sorted(s["batches"].items()))
    body += [" & estimate & 95\\% interval \\\\", "\\midrule",
             sec(f"Labelling rounds: {s['n_labelled']} records ({rounds}), two coders each, adjudicated"),
             f"\\quad same keep-or-exclude decision as the coders & {s['same']:.2f} & \\\\",
             *[f"\\quad agreement with the coders on \\emph{{{esc(name[0].lower() + name[1:])}}} (n = {n} cells) & {agree:.2f} & "
               f"[{wilson(round(agree * n), n)[1]:.2f}, {wilson(round(agree * n), n)[2]:.2f}] \\\\"
               for name, n, agree, k, lost, ref_true in cr],
             f"\\quad recall: records that meet the criteria when read in full that the screener keeps (n = {s['meets'][1]}) & {meets_v} & {meets_i} \\\\",
             f"\\quad specificity: coder-excluded records the screener excludes (n = {s['n_coder_excluded']}) & {s['spec_ci'][0]:.2f} & [{s['spec_ci'][1]:.2f}, {s['spec_ci'][2]:.2f}] \\\\",
             f"\\quad precision: screener keeps the coders also kept (n = {ppv_n}) & {ppv_v} & {ppv_i} \\\\",
             f"\\quad criterion cells answered identically in all five runs (n = {n_cells}) & {s['unanimous']:.2f} & \\\\"]
    if "audit_n" in s:
        same_v, same_i = rate(*s["same_reason"])
        body += [sec(f"Follow-up reading by one author: {s['audit_n']} random exclusions and {s['decoy_n']} decoys"),
                 f"\\quad exclusions excluded on the same criterion as the screener & {same_v} & {same_i} \\\\"]
        if s["decoy_n"]:
            dec_v, dec_i = rate(s["decoy_kept"], s["decoy_n"])
            body.append(f"\\quad decoys (screener keeps) kept by the reader & {dec_v} & {dec_i} \\\\")
    if s.get("recall_rows"):
        r_audit, r_pool = s["recall_rows"]
        n_excl_pool = s["n_pool"] - s["n_kept_pool"]
        body += [sec(f"Recall of the stage ({s['found']:.0f} relevant expected among the kept, {n_excl_pool:,} exclusions)"),
                 f"\\quad elusion: relevant among the exclusions read, audit alone (n = {r_audit[2]}) & {r_audit[3]:.3f} & [{r_audit[4]:.3f}, {r_audit[5]:.3f}] \\\\",
                 f"\\quad elusion, pooled with the labelled sample's exclusions (n = {r_pool[2]}) & {r_pool[3]:.3f} & [{r_pool[4]:.3f}, {r_pool[5]:.3f}] \\\\",
                 f"\\quad recall, audit alone & {r_audit[11]:.2f} & [{r_audit[12]:.2f}, {r_audit[13]:.2f}] \\\\",
                 f"\\quad recall, pooled with the labelled sample's exclusions & {r_pool[11]:.2f} & [{r_pool[12]:.2f}, {r_pool[13]:.2f}] \\\\"]
    cap = (f"The Labour market effects abstract screener (prompt {PROMPT}, Gemini 3.1 Pro, 5 runs per abstract, unanimity "
           "aggregation) in numbers. A record is kept for full text screening when every criterion is true or some "
           "are unclear, and excluded when a criterion is false. The labels are the reference labels of two coders per "
           "record, adjudicated; per criterion, agreement and Cohen's $\\kappa$ are over the cells the coders assessed. "
           "A relevant record is one that meets the criteria when read in full (the coders' includes, and their unclear "
           "records that pass at full text). Intervals are 95\\% Wilson.")
    return longtable("@{}>{\\raggedright\\arraybackslash}p{10.5cm}rl@{}", cap, "tab:t3_summary",
                     " & records & share", body)


def appendix(tables):
    intro = ("\\section{Abstract screening statistics: Labour market effects}\\label{app:t3_screening}\n"
             "Table~\\ref{tab:t3_summary} gathers the statistics of the Labour market effects abstract screener "
             "against the human labels: the two labelling rounds, the follow-up reading of screener exclusions and "
             "decoys, and the recall estimates these give. It is produced by \\texttt{compare.py} from the files in "
             "\\texttt{results/abstract\\_screening\\_T3}, where the per-criterion tables behind it are kept as well.\n")
    return intro + "\n\n".join(tables) + "\n"


def summary_md(s):
    ppv_k, ppv_n = s["ppv"]
    lines = ["# Labour market effects abstract screening: summary", "",
             f"- labelled records: {s['n_labelled']} ({s['batches']}); coders kept {s['n_coder_kept']}; records that meet the criteria "
             f"when read in full {s['meets'][1]} (coder-unclear records read and not meeting: {len(s['not_meeting'])}; unresolved, left out: "
             f"{len(s['unresolved'])}); screener lost {len(s['lost'])} ({' '.join(s['lost'])}); "
             f"recall {s['recall_ci'][0]:.3f} [{s['recall_ci'][1]:.3f}, {s['recall_ci'][2]:.3f}]; "
             f"specificity {s['spec_ci'][0]:.3f} [{s['spec_ci'][1]:.3f}, {s['spec_ci'][2]:.3f}]; same decision {s['same']:.3f}; "
             f"unanimous cells {s['unanimous']:.3f}",
             f"- precision of the screener's keeps on the labelled sample: {ppv_k}/{ppv_n}",
             f"- pool: {s['n_pool']} records, {s['n_screened_pool']} screened"
             + (f", kept {s['n_kept_pool']}" if s.get("pool_complete") else " (not yet screened: the elusion rows wait)")]
    if "audit_n" in s:
        lines.append(f"- follow-up: {s['audit_n']} exclusions read, kept from the abstract {len(s['audit_kept'])}, kept after full text "
                     f"{len(s['audit_kept_after'])}; same exclusion criterion as the screener {s['same_reason'][0]}/{s['same_reason'][1]}; "
                     f"decoys kept {s['decoy_kept']}/{s['decoy_n']}")
    for label, k, n, p, lo, hi, up, m, mlo, mhi, mup, r, rlo, rhi, rup in s.get("recall_rows", []):
        lines.append(f"- {label}: {k}/{n}, elusion {p:.4f} [{lo:.4f}, {hi:.4f}] (one-sided upper {up:.4f}); "
                     f"misses {m:.0f} [{mlo:.0f}, {mhi:.0f}] (upper {mup:.0f}); recall {r:.3f} [{rlo:.3f}, {rhi:.3f}] (one-sided lower {rup:.3f})")
    return "\n".join(lines) + "\n"


def main() -> int:
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--quiet", action="store_true")
    a = ap.parse_args()
    rows_all = read("llm_labels.csv")                      # one row per record and run; a pool record not screened yet has a row with no run
    runs = [r for r in rows_all if r["run"]]
    all_labels = read("labels.csv")
    labels = [r for r in all_labels if r["set"].startswith("batch")]
    audit = [r for r in all_labels if r["set"].startswith("audit")]
    resolutions = [{"record_id": r["record_id"], "meets_criteria": r["fulltext_meets_criteria"]} for r in labels if r["fulltext_meets_criteria"]]
    dec = screener_decisions(runs)
    in_pool = {r["record_id"] for r in rows_all if r["in_pool"] == "1"}
    title = {r["record_id"]: r["title"] for r in rows_all}
    rows = [{**dec[rid], "in_pool": int(rid in in_pool), "title": title.get(rid, "")} for rid in sorted(dec)]
    TABLES.mkdir(exist_ok=True)
    with (TABLES / "llm_decisions.csv").open("w", newline="", encoding="utf-8") as f:
        w = csv.DictWriter(f, fieldnames=["record_id", "in_pool", "title", "runs"] + C + ["verdict", "exclusion_criterion", "unanimous_cells"])
        w.writeheader()
        w.writerows(rows)
    screened = sum(1 for r in rows if r["in_pool"])
    old = TABLES / "appendix_t3_screening.tex"
    summary = {"n_pool": len(in_pool), "n_screened_pool": screened, "pool_complete": screened >= 0.99 * len(in_pool),
               "n_kept_pool": sum(1 for r in rows if r["in_pool"] and r["verdict"] != "exclude")}
    t_initial = initial_table(labels, dec, resolutions, summary)
    TABLES.mkdir(exist_ok=True)
    (TABLES / "t3_initial.tex").write_text(t_initial + "\n")
    if audit:
        (TABLES / "t3_followup.tex").write_text(followup_table(audit, dec, summary) + "\n")
    (TABLES / "t3_recall.tex").write_text(recall_table(summary) + "\n")
    t_summary = summary_table(summary)
    (TABLES / "t3_summary.tex").write_text(t_summary + "\n")
    if summary["pool_complete"]:
        old.write_text(appendix([t_summary]))
    elif old.exists():
        old.unlink()                                       # never leave a stale appendix for paper_tables.py to insert
    md = summary_md(summary)
    (TABLES / "summary.md").write_text(md)
    if not a.quiet:
        print(md)
        print(f"-> tables/llm_decisions.csv ({len(rows)} records), tables/t3_initial.tex, tables/t3_recall.tex, tables/t3_summary.tex"
              + (", tables/t3_followup.tex" if audit else "") + (", tables/appendix_t3_screening.tex" if summary["pool_complete"] else "")
              + ", tables/summary.md")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
