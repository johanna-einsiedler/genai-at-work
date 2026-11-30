#!/usr/bin/env python3
"""Turn screening runs into decisions, score them against the reference labels,
and write the pool's reading lists.

    python3 -m scripts.screening.evaluate --prompt v0 --split tune_dev     # pick the prompt here
    python3 -m scripts.screening.evaluate --prompt v3 --split test         # report this, once
    python3 -m scripts.screening.evaluate --prompt v3 --pool --audit 150   # decisions + queues
    python3 -m scripts.screening.evaluate --elusion [--found K]            # after the audit sheet is filled

Decision rule (common.decide), fixed and reported in the methods section:
  criterion over runs   all true -> true; all false -> false; otherwise unclear
  tier                  all true -> include directly; any false -> exclude; else full text
  record                excluded only if every tier excludes it

Metrics against the reference labels (labels_reference.csv), per criterion and
at the decision level, reweighted by each record's stratum weight so they
describe the pool rather than the oversampled labelled set. The test split is
scored once; a repeat is logged and warned about.

The audit of exclusions estimates what the screener loses: a human reads a
random sample of the records it excluded, and the share found relevant times the
number excluded is the estimated number of misses (an "elusion" test). Records
without an abstract are screened from the title alone, so their exclusions are
audited separately (--audit-title-only): the reader retrieves the abstract by
hand and judges from it, which is the validation the title cannot give.
"""

import argparse
import json
import random
import statistics
import sys
from collections import Counter
from datetime import datetime, timezone
from pathlib import Path

if __package__ in (None, ""):
    sys.path.insert(0, str(Path(__file__).resolve().parents[2]))
    __package__ = "scripts.screening"

from ..paths import FULLTEXT_T1  # noqa: E402
from .common import (ALL_CRITERIA, CRITERIA, LABEL_COLS, N_GATE_SINCE, SCREEN, TIERS, TRI,  # noqa: E402
                     abstract_n_gate, aggregate, decide, kappa, load_pool, load_reference, load_sample, record_labelled,
                     tier_labelled,
                     mean, read_csv, reference_agg, wilson, write_csv, write_jsonl)
from .llm_screen import MODEL, request_hash, schema_for  # noqa: E402
from .prompts import approvals, load_prompt  # noqa: E402

ROOT = Path(__file__).resolve().parents[2]
REPORTS = SCREEN / "reports"
QUEUES = SCREEN / "queues"
TUNING = SCREEN / "tuning"


# ------------------------------------------------------------------ decisions

def run_dir(prompt, model, effort, root=None):
    d = (root or SCREEN / "llm") / f"{request_hash(prompt['text'], schema_for(prompt.get('tiers')))}_{model}_{effort}"
    if not d.exists():
        raise SystemExit(f"no runs under {d}; run llm_screen.py with this prompt first")
    return d


def record_decision(runs):
    """Aggregate a record's runs: per-criterion answers, recorded fields, decision."""
    ans = [r["answer"] for r in runs if r.get("answer")]
    if not ans:
        return None
    # the tiers this run screened: those whose criteria the answers carry
    tiers = [t for t in TIERS if all(c in ans[0] for c in CRITERIA[t])] or list(TIERS)
    crits = [c for t in tiers for c in CRITERIA[t]]
    agg = {c: aggregate([a.get(c) for a in ans]) for c in crits}
    ns = [a["t1_n"] for a in ans if isinstance(a.get("t1_n"), int) and a["t1_n"] >= 0]
    ns_all = [a.get("t1_n") if isinstance(a.get("t1_n"), int) else -1 for a in ans]
    gate = abstract_n_gate(ns_all)                                 # every run reads N_GATE_ABSTRACT people or fewer
    first_at = min((r.get("at") or "" for r in runs if r.get("answer")), default="")
    applied = gate and first_at[:10] >= N_GATE_SINCE               # in force for records screened from that day on
    return {"agg": agg, "decision": decide(agg, tiers, n_gate=applied), "tiers": tiers, "runs": len(ans),
            "t1_n_runs": ns_all, "n_gate_abstract": gate, "n_gate_applied": applied,
            "per_run": {c: [a.get(c) for a in ans] for c in crits},
            "unanimous": {c: len(set(a.get(c) for a in ans)) == 1 for c in crits},
            "t1_n": int(statistics.median(ns)) if ns else -1,
            "rationale": ans[0].get("rationale", ""),
            "errors": [r["error"] for r in runs if r.get("error")]}


def load_decisions(d):
    out = {}
    for f in d.glob("*.jsonl"):
        if f.name == "batches.jsonl":
            continue
        dec = record_decision([json.loads(l) for l in f.open(encoding="utf-8")])
        if dec:
            out[f.stem] = dec
    return out


# -------------------------------------------------------------------- metrics

def binary(pairs):
    """pairs: (reference_positive, predicted_positive, weight) -> counts and rates."""
    c = Counter()
    w = Counter()
    for ref, pred, wt in pairs:
        k = ("tp" if pred else "fn") if ref else ("fp" if pred else "tn")
        c[k] += 1
        w[k] += wt

    def rate(a, b, wa, wb):
        p, lo, hi = wilson(a, a + b)
        return {"n": a + b, "value": p, "ci": [lo, hi],
                "weighted": wa / (wa + wb) if wa + wb else float("nan")}
    return {"counts": dict(c),
            "sensitivity": rate(c["tp"], c["fn"], w["tp"], w["fn"]),
            "specificity": rate(c["tn"], c["fp"], w["tn"], w["fp"]),
            "ppv": rate(c["tp"], c["fp"], w["tp"], w["fp"]),
            "npv": rate(c["tn"], c["fn"], w["tn"], w["fn"])}


def metrics(decisions, reference, sample, tiers=None):
    """Score model decisions against the reference labels, record by record.

    tiers: restrict the tier-level metrics and the primary metric (lost_total) to these
    tiers, e.g. ["T1"] for a T1-only tuning run; per-criterion metrics stay complete."""
    tiers = list(tiers or TIERS)
    ids = [rid for rid in reference if rid in decisions]
    weight = {rid: float(sample.get(rid, {}).get("weight", 1) or 1) for rid in ids}
    ref_agg = {rid: reference_agg(reference[rid]) for rid in ids}
    # A tier is compared only where the model assessed it AND the reference labelled
    # it (humans label the tiers whose search retrieved the record, and stop at the
    # first false: a tier is labelled when all criteria are filled or one is false;
    # the model answers all three). Per criterion, only cells the reference holds.
    assessed = {rid: [t for t in decisions[rid]["decision"]["verdicts"]
                      if tier_labelled(ref_agg[rid], t)] for rid in ids}
    ref_dec = {rid: decide(ref_agg[rid], assessed[rid]) for rid in ids}
    # the model's decision as record_decision takes it, the abstract's size gate included (left out here until 30 Nov 2026:
    # a record the gate excludes counted as kept; none of the 200 reference records was gated, 4 of the next batch's 27 are)
    mod_dec = {rid: decide(decisions[rid]["agg"], assessed[rid], n_gate=bool(decisions[rid].get("n_gate_applied"))) for rid in ids}
    out = {"n": len(ids), "criteria": {}, "tiers": {}, "record": {}, "lost": [],
           "run_to_run": {}}

    for c in ALL_CRITERIA:
        conf = {r: {m: 0 for m in TRI} for r in TRI}
        agree = wagree = wtot = 0.0
        xr, xm = [], []
        lost_n = ref_true = unclear_n = decided = 0
        for rid in ids:
            r, m = ref_agg[rid].get(c), decisions[rid]["agg"].get(c)
            if not r or not m:
                continue
            conf[r][m] += 1
            xr.append(r)
            xm.append(m)
            wtot += weight[rid]
            if r == m:
                agree += 1
                wagree += weight[rid]
            if r == "true":
                ref_true += 1
                lost_n += m == "false"
            if r != "unclear":
                decided += 1
                unclear_n += m == "unclear"
        n = len(xr)
        p, lo, hi = wilson(lost_n, ref_true)
        out["criteria"][c] = {
            "n": n, "confusion": conf,
            "agreement": agree / n if n else float("nan"),
            "agreement_weighted": wagree / wtot if wtot else float("nan"),
            "kappa": kappa(xr, xm),
            "lost": {"n": ref_true, "count": lost_n, "rate": p, "ci": [lo, hi]},
            "unclear_when_decided": unclear_n / decided if decided else float("nan")}
    out["mean_agreement"] = mean(v["agreement"] for v in out["criteria"].values() if v["n"])

    lost_total = 0
    for t in tiers:
        ids_t = [rid for rid in ids if t in assessed[rid]]
        rv = {rid: ref_dec[rid]["verdicts"][t] for rid in ids_t}
        mv = {rid: mod_dec[rid]["verdicts"][t] for rid in ids_t}
        not_excl = binary([(rv[r] != "exclude", mv[r] != "exclude", weight[r]) for r in ids_t])
        incl = binary([(rv[r] == "include", mv[r] == "include", weight[r]) for r in ids_t])
        lost = [r for r in ids_t if rv[r] == "include" and mv[r] == "exclude"]
        lost_total += len(lost)
        out["tiers"][t] = {"reference": dict(Counter(rv.values())),
                           "model": dict(Counter(mv.values())),
                           "not_excluded": not_excl, "included_directly": incl,
                           "lost": lost}
        for r in lost:
            out["lost"].append({"record_id": r, "tier": t,
                                "criteria": mod_dec[r]["reasons"].get(t),
                                "title": reference[r].get("title", ""),
                                "rationale": decisions[r]["rationale"]})
    ids_r = [r for r in ids if assessed[r]]
    out["record"] = {
        "not_excluded": binary([(not ref_dec[r]["excluded"], not mod_dec[r]["excluded"], weight[r])
                                for r in ids_r]),
        "lost_records": sum(1 for r in ids_r if not ref_dec[r]["excluded"] and mod_dec[r]["excluded"])}
    out["lost_total"] = lost_total
    una = [decisions[r]["unanimous"][c] for r in ids for c in ALL_CRITERIA
           if c in decisions[r]["unanimous"]]
    mixed = sum(1 for r in ids for c in ALL_CRITERIA if c in decisions[r]["per_run"]
                and decisions[r]["agg"].get(c) == "unclear"
                and "unclear" not in decisions[r]["per_run"][c])
    out["run_to_run"] = {"unanimous_share": mean(una),
                         "unclear_from_disagreement": mixed}
    return out


def fmt_rate(r):
    return (f"{r['value']:.2f} [{r['ci'][0]:.2f}, {r['ci'][1]:.2f}] "
            f"(weighted {r['weighted']:.2f}, n={r['n']})")


def report(m, title):
    lines = [f"# {title}", "", f"{m['n']} labelled records with decisions.", "",
             f"Primary tuning metric: reference includes the model excludes = {m['lost_total']} "
             f"(records lost from the review: {m['record']['lost_records']}); "
             f"mean per-criterion agreement {m['mean_agreement']:.3f}.", "",
             "## Per criterion", "",
             "| criterion | n | agreement | weighted | kappa | lost (ref true -> model false) "
             "| unclear when ref decided |",
             "|---|---|---|---|---|---|---|"]
    for c, v in m["criteria"].items():
        lines.append(f"| {c} | {v['n']} | {v['agreement']:.2f} | {v['agreement_weighted']:.2f} | "
                     f"{v['kappa']:.2f} | {v['lost']['count']}/{v['lost']['n']} = "
                     f"{v['lost']['rate']:.2f} [{v['lost']['ci'][0]:.2f}, {v['lost']['ci'][1]:.2f}] | "
                     f"{v['unclear_when_decided']:.2f} |")
    lines += ["", "## Decision level", ""]
    for t in TIERS:
        v = m["tiers"][t]
        lines += [f"### {t}  (reference {v['reference']}; model {v['model']})", "",
                  f"- not excluded: sensitivity {fmt_rate(v['not_excluded']['sensitivity'])}; "
                  f"specificity {fmt_rate(v['not_excluded']['specificity'])}; "
                  f"PPV {fmt_rate(v['not_excluded']['ppv'])}; NPV {fmt_rate(v['not_excluded']['npv'])}",
                  f"- included directly: sensitivity "
                  f"{fmt_rate(v['included_directly']['sensitivity'])}; "
                  f"PPV {fmt_rate(v['included_directly']['ppv'])}",
                  f"- reference includes the model excludes: {len(v['lost'])}", ""]
    r = m["record"]["not_excluded"]
    lines += ["### Record (any tier)", "",
              f"- not excluded: sensitivity {fmt_rate(r['sensitivity'])}; "
              f"specificity {fmt_rate(r['specificity'])}", "",
              "## Run to run", "",
              f"- share of (record, criterion) with unanimous runs: "
              f"{m['run_to_run']['unanimous_share']:.2f}",
              f"- aggregated 'unclear' caused by run disagreement alone: "
              f"{m['run_to_run']['unclear_from_disagreement']}", ""]
    if m["lost"]:
        lines += ["## Read these: reference includes the model excluded", ""]
        for x in m["lost"]:
            lines.append(f"- [{x['tier']}] {x['title'][:90]} — {x['criteria']}: "
                         f"{x['rationale'][:120]}")
    return "\n".join(lines) + "\n"


# ---------------------------------------------------------------------- pool

def pool_decisions(decisions, pool):
    rows = []
    for rid, e in pool.items():
        d = decisions.get(rid)
        base = {"record_id": rid, "title": e.get("title"), "doi": e.get("doi"),
                "url": e.get("url"), "retrieved_by": "|".join(e.get("retrieved_by", []))}
        if not d:
            rows.append({**base, "status": "no_decision"})
            continue
        dec = d["decision"]
        rows.append({**base, "status": "excluded" if dec["excluded"] else "kept",
                     "included_tiers": "|".join(dec["included_tiers"]),
                     "fulltext_tiers": "|".join(dec["fulltext_tiers"]),
                     "verdicts": dec["verdicts"], "reasons": dec["reasons"],
                     "exclusion_code": dec["exclusion_code"], "agg": d["agg"],
                     "t1_n": d["t1_n"], "runs": d["runs"],
                     "t1_n_runs": d["t1_n_runs"], "n_gate_abstract": d["n_gate_abstract"], "n_gate_applied": d["n_gate_applied"],
                     "rationale": d["rationale"]})
    return rows


def elusion(found=None, tiers=("T1",)):
    """Misses estimated from the audit sheets: elusion rate x number excluded, separately
    for exclusions judged from an abstract and from a title alone. The audit judges the
    tiers given (the Work experiments criteria by default): a row counts once those tiers are
    labelled (every criterion set, or one false), and it is relevant when the reference rule
    would not exclude it on those tiers."""
    tiers = list(tiers)
    pool = load_pool()
    dec = [json.loads(l) for l in (SCREEN / "decisions.jsonl").open()]
    n_kept = sum(1 for r in dec if r["status"] == "kept")
    parts, lines = [], ["# Audit of exclusions (elusion)", ""]
    for name, label, has_abs in (("audit_excludes", "with an abstract", True),
                                 ("audit_title_only", "screened from the title alone", False)):
        sheet = QUEUES / f"{name}.csv"
        rows = [r for r in read_csv(sheet)
                if record_labelled(reference_agg(r), tiers)] if sheet.exists() else []
        n_excl = sum(1 for r in dec if r["status"] == "excluded"
                     and bool(pool.get(r["record_id"], {}).get("abstract")) == has_abs)
        if not rows:
            lines.append(f"- exclusions {label}: {n_excl:,}; audit sheet not filled yet")
            continue
        relevant = sum(1 for r in rows if not decide(reference_agg(r), tiers)["excluded"])
        p, lo, hi = wilson(relevant, len(rows))
        parts.append((p * n_excl, lo * n_excl, hi * n_excl))
        lines += [f"- exclusions {label}: {n_excl:,}; audit {len(rows)} read, {relevant} relevant "
                  f"-> elusion {p:.3f} [{lo:.3f}, {hi:.3f}] -> misses "
                  f"{p * n_excl:.0f} [{lo * n_excl:.0f}, {hi * n_excl:.0f}]"]
    if not parts:
        print("\n".join(lines), file=sys.stderr)
        return 1
    misses = tuple(sum(x[i] for x in parts) for i in range(3))
    note = ""
    if found is None:
        tests = sorted(REPORTS.glob("eval_test_*.json"))
        ppv = json.loads(tests[-1].read_text())["record"]["not_excluded"]["ppv"]["weighted"] \
            if tests else float("nan")
        found = ppv * n_kept
        note = (f" (estimated as PPV of 'not excluded' on the test split, {ppv:.2f}, x "
                f"{n_kept:,} kept; pass --found K once full text has confirmed the includes)")
    recall = (found / (found + misses[0]), found / (found + misses[2]),
              found / (found + misses[1]))
    lines += [f"- estimated misses, all exclusions: {misses[0]:.0f} [{misses[1]:.0f}, {misses[2]:.0f}]",
              f"- relevant records found: {found:.0f}{note}",
              f"- recall of the abstract stage: {recall[0]:.2f} [{recall[1]:.2f}, {recall[2]:.2f}]",
              ""]
    REPORTS.mkdir(parents=True, exist_ok=True)
    (REPORTS / "elusion.md").write_text("\n".join(lines))
    print("\n".join(lines))
    return 0


def main() -> int:
    ap = argparse.ArgumentParser(description=__doc__,
                                 formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--prompt", help="prompt version whose runs to evaluate")
    ap.add_argument("--model", default=MODEL)
    ap.add_argument("--effort", default="low")
    ap.add_argument("--mock", action="store_true", help="use the mock runs")
    ap.add_argument("--split", help="score this split (tune_seen, tune_dev, test, or all)")
    ap.add_argument("--pool", action="store_true", help="write decisions and queues for the pool")
    ap.add_argument("--audit", type=int, default=150,
                    help="with --pool: size of the exclusion audit sheet (records with an abstract)")
    ap.add_argument("--audit-title-only", type=int, default=50,
                    help="with --pool: size of the audit of exclusions screened from the title alone")
    ap.add_argument("--seed", type=int, default=20260919)
    ap.add_argument("--pool-dir", help="with --pool: write decisions.jsonl, queues/ and fulltext_set.csv under this folder instead of the main ones (a tier's own results, 29 Nov 2026)")
    ap.add_argument("--pool-file", help="with --pool: the pool file to decide (default: the whole pool)")
    ap.add_argument("--elusion", action="store_true",
                    help="estimate misses from the filled audit sheet")
    ap.add_argument("--found", type=int,
                    help="with --elusion: relevant records confirmed at full text")
    ap.add_argument("--no-check", action="store_true",
                    help="read the prompt version as it was applied although criteria.md has changed since "
                         "(a regeneration of the pool's decisions from the recorded runs)")
    a = ap.parse_args()

    if a.elusion:
        return elusion(a.found)
    if not a.prompt:
        ap.error("--prompt is required unless --elusion")
    prompt = load_prompt(a.prompt, check=not a.no_check)
    d = run_dir(prompt, "mock" if a.mock else a.model, a.effort)
    decisions = load_decisions(d)
    print(f"{d.name}: decisions for {len(decisions):,} records")

    if a.split:
        reference, sample = load_reference(), load_sample()
        if not reference:
            print("no labels_reference.csv yet (run adjudicate.py)", file=sys.stderr)
            return 1
        if a.split != "all":
            reference = {rid: r for rid, r in reference.items()
                         if sample.get(rid, {}).get("split") == a.split}
        m = metrics(decisions, reference, sample)
        if a.split == "test":
            if not approvals(a.prompt):
                print(f"WARNING: prompt {a.prompt} has no recorded human approval; the test split "
                      "is meant to be scored once, with the approved prompt", file=sys.stderr)
            TUNING.mkdir(parents=True, exist_ok=True)
            marker = TUNING / "test_scored.jsonl"
            prior = [json.loads(l) for l in marker.open()] if marker.exists() else []
            if prior:
                print("WARNING: the test split has been scored before:\n" +
                      "\n".join(f"   {p['at']}  prompt {p['prompt']}" for p in prior) +
                      "\nreport only the first scoring, or justify the repeat", file=sys.stderr)
            with marker.open("a") as f:
                f.write(json.dumps({"prompt": a.prompt, "hash": d.name,
                                    "at": datetime.now(timezone.utc).isoformat(timespec="seconds"),
                                    "lost_total": m["lost_total"],
                                    "mean_agreement": m["mean_agreement"]}) + "\n")
        REPORTS.mkdir(parents=True, exist_ok=True)
        text = report(m, f"Screener {a.prompt} ({d.name}) on split '{a.split}'")
        (REPORTS / f"eval_{a.split}_{a.prompt}.md").write_text(text)
        (REPORTS / f"eval_{a.split}_{a.prompt}.json").write_text(
            json.dumps(m, indent=1, default=str))
        print(text)

    if a.pool:
        pool = load_pool(Path(a.pool_file)) if a.pool_file else load_pool()
        rows = pool_decisions(decisions, pool)
        out_dir = Path(a.pool_dir) if a.pool_dir else SCREEN
        queues_dir = out_dir / "queues" if a.pool_dir else QUEUES
        ft_dir = out_dir if a.pool_dir else FULLTEXT_T1
        out_dir.mkdir(parents=True, exist_ok=True)
        write_jsonl(out_dir / "decisions.jsonl", rows)
        kept = [r for r in rows if r["status"] == "kept"]
        excl = [r for r in rows if r["status"] == "excluded"]
        none = [r for r in rows if r["status"] == "no_decision"]
        queues_dir.mkdir(parents=True, exist_ok=True)
        cols = ["record_id", "title", "doi", "url", "retrieved_by", "included_tiers",
                "fulltext_tiers", "exclusion_code", "t1_n", "runs", "rationale"]
        write_csv(queues_dir / "fulltext_queue.csv", kept, cols)
        write_csv(queues_dir / "excluded.csv", excl, cols)
        write_csv(ft_dir / "fulltext_set.csv",
                  [{"record_id": r["record_id"], "fulltext_tiers": r["fulltext_tiers"]}
                   for r in kept if r["fulltext_tiers"]], ["record_id", "fulltext_tiers"])
        labelled = set(load_sample())
        rng = random.Random(a.seed)
        with_abs = sorted(r["record_id"] for r in excl
                          if r["record_id"] not in labelled and pool[r["record_id"]].get("abstract"))
        title_only = sorted(r["record_id"] for r in excl
                            if r["record_id"] not in labelled and not pool[r["record_id"]].get("abstract"))
        audit = rng.sample(with_abs, min(a.audit, len(with_abs)))
        audit_t = rng.sample(title_only, min(a.audit_title_only, len(title_only)))

        def sheet(ids):
            return [{"record_id": rid, "title": pool[rid].get("title"),
                     "abstract": pool[rid].get("abstract") or "",
                     "link": f"https://doi.org/{pool[rid]['doi']}" if pool[rid].get("doi")
                     else (pool[rid].get("url") or ""),
                     **{c: "" for c in LABEL_COLS}, "notes": ""} for rid in ids]
        cols = ["record_id", "title", "abstract", "link"] + LABEL_COLS + ["notes"]
        if a.audit:                                            # --audit 0: a regeneration that leaves the closed audit's sheets alone
            write_csv(queues_dir / "audit_excludes.csv", sheet(audit), cols)
        if a.audit_title_only:                                 # title-only exclusions: the reader pastes the abstract they find into the sheet
            write_csv(queues_dir / "audit_title_only.csv", sheet(audit_t), cols)
        direct = sum(1 for r in kept if r["included_tiers"])
        ft = sum(1 for r in kept if r["fulltext_tiers"])
        print(f"pool {len(rows):,}: excluded {len(excl):,}, kept {len(kept):,} "
              f"(included directly in some tier {direct:,}; to full text {ft:,}); "
              f"no decision {len(none):,}")
        print(f"   -> decisions.jsonl, fulltext_set.csv, queues/fulltext_queue.csv, "
              f"queues/excluded.csv, queues/audit_excludes.csv ({len(audit)} to read), "
              f"queues/audit_title_only.csv ({len(audit_t)} excluded from the title alone: "
              f"look the abstract up, paste it in, then judge)")
    return 0


if __name__ == "__main__":
    sys.exit(main())
