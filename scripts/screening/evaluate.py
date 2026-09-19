#!/usr/bin/env python3
"""Turn LLM screening runs into decisions, score them against human labels, and
produce the reading lists.

    python3 -m scripts.screening.evaluate --tier T1 --split train     # tune the prompt here
    python3 -m scripts.screening.evaluate --tier T1 --split test      # report this, once
    python3 -m scripts.screening.evaluate --tier T1 --pool --audit 150

Decision rule, per run (fixed, and the thing to report in the methods section):
  T1 candidate  <=>  ai_as_treatment in {yes, unclear}
                 AND population in {workers_professionals, students_work_task, unclear}
                 AND work_outcome in {yes, unclear}
                 AND design in {rct_or_randomized, lab_experiment, field_experiment,
                                natural_or_quasi_experiment, unclear}
Across a record's runs:
  include    every run says candidate
  exclude    no run says candidate
  uncertain  runs disagree  -> read by a human
The n >= 100 rule is not applied here; n is reported so it can be applied, and
varied (>=100, >=50, none) as a sensitivity analysis, at full text.

Metrics are reported twice: as sampled, and reweighted by each labelled record's
stratum weight so they describe the pool rather than the oversampled label set.
"""

import argparse
import csv
import json
import math
import random
import sys
from collections import Counter
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
SCREEN = ROOT / "search" / "screening"
OK_POP = {"workers_professionals", "students_work_task", "unclear"}
OK_DESIGN = {"rct_or_randomized", "lab_experiment", "field_experiment",
             "natural_or_quasi_experiment", "unclear"}


def candidate(a):
    return (a["ai_as_treatment"] in ("yes", "unclear") and a["population"] in OK_POP
            and a["work_outcome"] in ("yes", "unclear") and a["design"] in OK_DESIGN)


def run_dir(tier, which):
    base = SCREEN / "llm" / tier
    dirs = sorted(base.glob("*"), key=lambda p: p.stat().st_mtime) if base.exists() else []
    if which:
        dirs = [d for d in dirs if d.name.startswith(which)]
    if not dirs:
        raise SystemExit(f"no LLM runs under {base}; run llm_screen.py first")
    return dirs[-1]


def decide(runs):
    ans = [r["answer"] for r in runs if r.get("answer")]
    if not ans:
        return None
    c = sum(candidate(a) for a in ans)
    verdict = "include" if c == len(ans) else "exclude" if c == 0 else "uncertain"
    tiers = Counter(a["tier"] for a in ans)
    codes = Counter(a["exclusion_code"] for a in ans if a["exclusion_code"] != "none")
    ns = sorted(a["n_participants"] for a in ans if a["n_participants"] >= 0)
    return {"verdict": verdict, "share_candidate": round(c / len(ans), 2), "runs": len(ans),
            "tier": tiers.most_common(1)[0][0],
            "exclusion_code": codes.most_common(1)[0][0] if codes else "none",
            "n_participants": ns[len(ns) // 2] if ns else None,
            "rationale": ans[0]["rationale"]}


def load_decisions(d):
    out = {}
    for f in d.glob("*.jsonl"):
        runs = [json.loads(l) for l in f.open()]
        dec = decide(runs)
        if dec:
            out[f.stem] = dec
    return out


def wilson(k, n, z=1.96):
    if n == 0:
        return (float("nan"),) * 3
    p = k / n
    den = 1 + z * z / n
    c = (p + z * z / (2 * n)) / den
    h = z * math.sqrt(p * (1 - p) / n + z * z / (4 * n * n)) / den
    return p, max(0.0, c - h), min(1.0, c + h)


def score(pairs, rule):
    """pairs: (human_include, decision, weight). rule maps a decision to predicted include."""
    tp = fn = tn = fp = 0
    wtp = wfn = wtn = wfp = 0.0
    for h, dec, w in pairs:
        pred = rule(dec)
        if h and pred:
            tp += 1; wtp += w
        elif h:
            fn += 1; wfn += w
        elif pred:
            fp += 1; wfp += w
        else:
            tn += 1; wtn += w
    sens, slo, shi = wilson(tp, tp + fn)
    spec, plo, phi = wilson(tn, tn + fp)
    wsens = wtp / (wtp + wfn) if wtp + wfn else float("nan")
    wspec = wtn / (wtn + wfp) if wtn + wfp else float("nan")
    return dict(tp=tp, fn=fn, tn=tn, fp=fp, sens=sens, sens_ci=(slo, shi),
                spec=spec, spec_ci=(plo, phi), w_sens=wsens, w_spec=wspec)


def main() -> int:
    ap = argparse.ArgumentParser(description=__doc__,
                                 formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--tier", default="T1")
    ap.add_argument("--split", choices=["train", "test", "all"])
    ap.add_argument("--pool", action="store_true", help="write the reading lists for the pool")
    ap.add_argument("--audit", type=int, default=150, help="random sample of excludes to audit")
    ap.add_argument("--seed", type=int, default=20260919)
    ap.add_argument("--run", help="prompt-hash prefix of the run directory (default: latest)")
    a = ap.parse_args()

    d = run_dir(a.tier, a.run)
    dec = load_decisions(d)
    print(f"run {d.name}: decisions for {len(dec):,} records")

    if a.split:
        labels = list(csv.DictReader((SCREEN / f"{a.tier}_labels.csv").open()))
        labels = [r for r in labels if (r["label_include"] or "").strip()
                  and (a.split == "all" or r["split"] == a.split)]
        pairs = [((r["label_include"].strip().lower() in ("y", "yes", "1", "true")),
                  dec[r["record_id"]], float(r["weight"] or 1))
                 for r in labels if r["record_id"] in dec]
        if not pairs:
            print("no labelled records with LLM decisions yet", file=sys.stderr)
            return 1
        unc = sum(1 for _, x, _ in pairs if x["verdict"] == "uncertain")
        print(f"{a.split}: {len(pairs)} labelled records "
              f"({sum(h for h, _, _ in pairs)} human includes); "
              f"uncertain {unc} ({unc / len(pairs):.0%})")
        # Two readings of 'uncertain': sent to a human (treated as include), or a
        # strict majority vote. The first is how the procedure is actually run.
        for name, rule in [("uncertain -> human (as run)", lambda x: x["verdict"] != "exclude"),
                           ("majority vote", lambda x: x["share_candidate"] >= 0.5)]:
            s = score(pairs, rule)
            print(f"  {name:<28} sensitivity {s['sens']:.2f} [{s['sens_ci'][0]:.2f}-"
                  f"{s['sens_ci'][1]:.2f}]  specificity {s['spec']:.2f} "
                  f"[{s['spec_ci'][0]:.2f}-{s['spec_ci'][1]:.2f}]   "
                  f"pool-weighted {s['w_sens']:.2f} / {s['w_spec']:.2f}   "
                  f"(TP {s['tp']} FN {s['fn']} TN {s['tn']} FP {s['fp']})")
        misses = [(r, dec[r["record_id"]]) for r in labels if r["record_id"] in dec
                  and r["label_include"].strip().lower() in ("y", "yes", "1", "true")
                  and dec[r["record_id"]]["verdict"] == "exclude"]
        if misses:
            print("  human includes the LLM excluded (read these to fix the prompt):")
            for r, x in misses:
                print(f"    - {r['title'][:80]}  [{x['exclusion_code']}] {x['rationale'][:90]}")

    if a.pool:
        pool = {json.loads(l)["record_id"]: json.loads(l)
                for l in (SCREEN / f"{a.tier}_pool.jsonl").open()}
        missing = [rid for rid in pool if rid not in dec]
        if missing:
            print(f"warning: {len(missing):,} pool records have no LLM decision yet")
        rows = {"include": [], "exclude": [], "uncertain": []}
        for rid, x in dec.items():
            if rid in pool:
                rows[x["verdict"]].append({**{k: pool[rid].get(k) for k in
                                              ("record_id", "title", "doi", "url")}, **x})
        routed = [r for r in rows["exclude"] if r["tier"] in ("T2", "T3")]
        rng = random.Random(a.seed)
        audit = rng.sample(sorted(rows["exclude"], key=lambda r: r["record_id"]),
                           min(a.audit, len(rows["exclude"])))
        outdir = SCREEN / f"{a.tier}_queues"
        outdir.mkdir(exist_ok=True)
        for name, rs, extra in [("fulltext_queue", rows["include"], []),
                                ("review_uncertain", rows["uncertain"], ["label_include"]),
                                ("audit_excludes", audit, ["label_include"]),
                                ("routed_T2_T3", routed, [])]:
            with (outdir / f"{name}.csv").open("w", newline="") as f:
                cols = ["record_id", "title", "doi", "url", "verdict", "share_candidate",
                        "tier", "exclusion_code", "n_participants", "rationale"] + extra
                w = csv.DictWriter(f, fieldnames=cols, extrasaction="ignore")
                w.writeheader()
                w.writerows(rs)
        print(f"pool: include {len(rows['include']):,}  exclude {len(rows['exclude']):,}  "
              f"uncertain {len(rows['uncertain']):,}  (routed to T2/T3: {len(routed):,})")
        print(f"   human reading: {len(rows['uncertain']):,} uncertain + {len(audit)} audit "
              f"sample of excludes -> {outdir.relative_to(ROOT)}/")
    return 0


if __name__ == "__main__":
    sys.exit(main())
