#!/usr/bin/env python3
"""The prompt pass's measurement table: the same counts over the 37 pilot records before and after a prompt change.

    python3 -m scripts.extraction.compare_runs --rev HEAD --save before.json     # the records as committed at a revision
    python3 -m scripts.extraction.compare_runs --save after.json                 # the working tree
    python3 -m scripts.extraction.compare_runs --table before.json step0.json after.json

Counts over labeling/split/<rid>/ (record.json, estimates.json, stability.json, claims.json) and labeling/split/design_unsettled.csv:
estimands and estimates, unmatched estimands by reason, orphan numbers, exhibit coverage, estimates with no effect field
(levels only), the issue codes the plan watches, the stability shares, the design cells no majority settles, the abstract
claims, tokens and cost. A revision is read with `git show`, so the baseline survives the rerun.
"""
import argparse
import csv
import io
import json
import subprocess
import sys
from collections import Counter
from pathlib import Path

if __package__ in (None, ""):
    sys.path.insert(0, str(Path(__file__).resolve().parents[2]))
    __package__ = "scripts.extraction"

from . import taxonomy as T  # noqa: E402

SPLIT = T.EXTRACTION / "split"
CODES = ("other_without_term", "not_in_options", "contrast_mismatch", "vs_self", "several_baselines", "duplicate_main", "no_main",
         "source_cell_mismatch", "cell_text_mismatch", "se_differs_from_table", "duplicate_source_cell", "quote_not_found",
         "number_not_in_quote", "number_not_in_source_row", "effect_outside_ci", "sign_disagrees", "not_in_all_runs", "runs_disagree")
EFFECT = ("effect_value", "se", "ci_low", "ci_high", "p_value")


def reader(rev):
    def read(path):
        p = Path(path)
        if rev:
            r = subprocess.run(["git", "show", f"{rev}:{p.relative_to(T.ROOT)}"], capture_output=True, text=True, cwd=T.ROOT)
            return r.stdout if r.returncode == 0 else None
        return p.read_text(encoding="utf-8") if p.exists() else None
    return read


def rids(rev):
    if rev:
        r = subprocess.run(["git", "ls-tree", "--name-only", rev, "labeling/split/"], capture_output=True, text=True, cwd=T.ROOT)
        return sorted(Path(x).name for x in r.stdout.split() if (Path(T.ROOT) / x / "record.json").exists() or True) if r.stdout else []
    return sorted(p.parent.name for p in SPLIT.glob("*/record.json"))


def measure(rev=None):
    read = reader(rev)
    out = {"papers": 0, "estimands": 0, "estimates": 0, "estimates_main": 0, "levels_only": 0, "unmatched": 0, "unmatched_by_reason": Counter(),
           "orphans": 0, "coverage_sum": 0.0, "coverage_n": 0, "issues": Counter(), "fails": 0, "tasks": 0, "arms": 0, "rows": 0,
           "input_tokens": 0, "output_tokens": 0, "thinking_tokens": 0, "cost": 0.0, "quotes_total": 0, "quotes_failed": 0,
           "estimates_primary": 0, "estimates_stable": 0, "design_agree": 0, "design_cells": 0, "design_settled": 0, "stability_papers": 0,
           "claims": Counter(), "claims_papers": 0, "contrast_rederived": 0, "second_reference_arms": 0}
    for rid in rids(rev):
        rec_s = read(SPLIT / rid / "record.json")
        if not rec_s:
            continue
        d = json.loads(rec_s); out["papers"] += 1
        out["tasks"] += d.get("n_tasks", 0); out["arms"] += d.get("n_arms", 0); out["rows"] += d.get("n_results", 0)
        out["quotes_total"] += d.get("quotes_total", 0); out["quotes_failed"] += d.get("quotes_failed", 0)
        for i in d.get("issues") or []:
            out["issues"][i["code"]] += 1; out["fails"] += i["severity"] == "fail"
        cov = d.get("exhibit_coverage") or {}
        if cov.get("ratio") is not None:
            out["coverage_sum"] += cov["ratio"]; out["coverage_n"] += 1
        u = d.get("usage") or {}
        for k in ("input_tokens", "output_tokens", "thinking_tokens"):
            out[k] += u.get(k) or 0
        for t in d["record"]["tasks"]:
            out["second_reference_arms"] += any(a.get("arm_id") == "C2" for a in t["arms"])
        es_s = read(SPLIT / rid / "estimands.json")
        if es_s:
            es = json.loads(es_s); out["estimands"] += len(es.get("estimands") or [])
            out["contrast_rederived"] += sum(1 for e in es.get("estimands") or [] if e.get("contrast_type_model"))
        em_s = read(SPLIT / rid / "estimates.json")
        if em_s:
            em = json.loads(em_s); ests = em.get("estimates") or []
            out["estimates"] += len(ests); out["estimates_main"] += sum(1 for e in ests if e.get("role") == "main")
            out["levels_only"] += sum(1 for e in ests if all(e.get(k) is None for k in EFFECT))
            um = em.get("unmatched_estimands") or []; out["unmatched"] += len(um)
            for x in um:
                out["unmatched_by_reason"][x.get("reason") or "unstated"] += 1
            out["orphans"] += len(em.get("orphan_numbers") or [])
        st_s = read(SPLIT / rid / "stability.json")
        if st_s:
            st = json.loads(st_s); m = st.get("metrics") or {}; out["stability_papers"] += 1
            out["estimates_primary"] += m.get("estimates_primary") or 0; out["estimates_stable"] += m.get("estimates_stable") or 0
            def walk(node):                              # a cell = a list of the runs' readings; agree when all equal
                if isinstance(node, dict):
                    for v in node.values():
                        walk(v)
                elif isinstance(node, list) and node and not any(isinstance(x, dict) for x in node):
                    out["design_cells"] += 1
                    out["design_agree"] += len({json.dumps(x, sort_keys=True) for x in node}) == 1
                elif isinstance(node, list):
                    for x in node:
                        walk(x)
            walk(st.get("design") or {})
            dm = st.get("design_majority") or {}
            out["design_settled"] += dm.get("settled") or 0
        cl_s = read(SPLIT / rid / "claims.json")
        if cl_s:
            cl = json.loads(cl_s); out["claims_papers"] += 1
            for k, v in (cl.get("counts") or {}).items():
                if isinstance(v, (int, float)):
                    out["claims"][k] += v
            out["cost"] += cl.get("cost") or 0
    un_s = read(SPLIT / "design_unsettled.csv")
    out["design_unsettled"] = sum(1 for _ in csv.DictReader(io.StringIO(un_s))) if un_s else None
    out["unmatched_by_reason"] = dict(out["unmatched_by_reason"]); out["issues"] = dict(out["issues"]); out["claims"] = dict(out["claims"])
    return out


def row(label, vals, fmt="{}"):
    return f"{label:34s}" + "".join(f"{fmt.format(v) if v is not None else '—':>12s}" for v in vals)


def table(files):
    runs = [json.load(open(f)) for f in files]
    names = [Path(f).stem for f in files]
    print(f"{'':34s}" + "".join(f"{n[:11]:>12s}" for n in names))
    g = lambda k: [r.get(k) for r in runs]
    n = [r["papers"] or 1 for r in runs]
    print(row("papers", g("papers"))); print(row("tasks / arms / rows", [f"{r['tasks']}/{r['arms']}/{r['rows']}" for r in runs]))
    print(row("estimands", g("estimands"))); print(row("estimates (main)", [f"{r['estimates']} ({r['estimates_main']})" for r in runs]))
    print(row("levels only (no effect field)", g("levels_only"))); print(row("unmatched estimands", g("unmatched")))
    reasons = sorted({k for r in runs for k in r["unmatched_by_reason"]})
    for k in reasons:
        print(row(f"   {k}", [r["unmatched_by_reason"].get(k, 0) for r in runs]))
    print(row("orphan numbers", g("orphans")))
    print(row("exhibit coverage (mean)", [r["coverage_sum"] / r["coverage_n"] if r["coverage_n"] else None for r in runs], "{:.2f}"))
    print(row("quotes failed / total", [f"{r['quotes_failed']}/{r['quotes_total']}" for r in runs]))
    print(row("fails", g("fails")))
    for c in CODES:
        print(row(f"   {c}", [r["issues"].get(c, 0) for r in runs]))
    print(row("contrast re-derived", g("contrast_rederived"))); print(row("tasks with a 2nd reference arm", g("second_reference_arms")))
    print(row("estimates stable share", [r["estimates_stable"] / r["estimates_primary"] if r["estimates_primary"] else None for r in runs], "{:.2f}"))
    print(row("design cells agree share", [r["design_agree"] / r["design_cells"] if r["design_cells"] else None for r in runs], "{:.3f}"))
    print(row("design unsettled rows", g("design_unsettled"))); print(row("stability papers", g("stability_papers")))
    ck = sorted({k for r in runs for k in r["claims"]})
    for k in ck:
        print(row(f"   claims {k}", [r["claims"].get(k, 0) for r in runs]))
    print(row("input tokens / paper", [r["input_tokens"] // n[i] for i, r in enumerate(runs)]))
    print(row("output+thinking / paper", [(r["output_tokens"] + r["thinking_tokens"]) // n[i] for i, r in enumerate(runs)]))


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--rev"); ap.add_argument("--save"); ap.add_argument("--table", nargs="+")
    a = ap.parse_args()
    if a.table:
        table(a.table); return 0
    m = measure(a.rev)
    if a.save:
        json.dump(m, open(a.save, "w"), indent=1)
        print(f"{m['papers']} papers measured -> {a.save}")
    else:
        print(json.dumps(m, indent=1)[:3000])
    return 0


if __name__ == "__main__":
    sys.exit(main())
