#!/usr/bin/env python3
"""The sample-size gate as a first pass of its own: does at least one study of the paper analyse more than 200 people?
One call reads the whole text and lists every study in which people did work with versus without a generative AI
tool, with its analysed number of human participants, the unit the paper counts in, the evidence sentence, and a
certainty; run twice (an independent second answer under the same prompt). A paper is routed to a coder when the
two runs disagree on the gate or on the number, when either run is not certain, or when the paper's own count is
not individuals.

    python3 -m scripts.screening.n_first --rids-from screening/fulltext/T1/sample_size/labels_sample.csv --runs r1,r2 --yes
    python3 -m scripts.screening.n_first --all --runs r1,r2 --yes            # the whole scored pool
    python3 -m scripts.screening.n_first --score n_sample_coder.json          # the page's export against the two runs
    python3 -m scripts.screening.n_first --routing-v2                          # the second decision rule over the recorded runs -> n_first_routing_v2.csv

Cached under screening/fulltext/T1/sample_size/llm/n_first_<model>/<rid>.jsonl (key n_first:<prompt hash>[:run=<tag>]);
written to screening/fulltext/T1/sample_size/n_first.csv (one row per paper and run) and n_first_routing.csv (one per paper).
"""
import argparse
import csv
import hashlib
import json
import sys
from collections import Counter
from concurrent.futures import ThreadPoolExecutor, as_completed
from pathlib import Path

if __package__ in (None, ""):
    sys.path.insert(0, str(Path(__file__).resolve().parents[2]))
    __package__ = "scripts.screening"

from ..extraction.llm import MODEL, Cache, cached_call, client as make_client, cost  # noqa: E402
from ..paths import ROOT, TXT_DIR  # noqa: E402
from ..textnorm import norm  # noqa: E402

T1 = ROOT / "screening" / "fulltext" / "T1"                      # the judge's scores (fulltext_scores.jsonl) stay here
SS = ROOT / "screening" / "fulltext" / "T1" / "sample_size"             # everything of the sample-size gate
CUTOFF = 200
MAX_CHARS = 400_000

SYSTEM = f"""# The sample-size gate — a first pass

You read the full text of one paper (each page starts with a line `=== PAGE n ===`; n is the page you cite). One
question: does at least one study in this paper analyse more than {CUTOFF} people in a comparison of people doing
work with a generative AI tool against people doing it without (or against another AI condition)?

- A **study** is one experiment or data collection with its own sample: Study 1 and Study 2, a lab experiment and a
  field experiment, a replication with new participants. List every study that holds such a comparison, in the
  paper's order. A paper with one experiment has one study.
- The count is taken at the **work unit**: the people (or teams, or firms) who did the work with or without the AI,
  never the people the work was for. 500 patients seen by 30 physicians is a sample of 30; 2,000 customers served by
  120 agents is 120. An outcome measured on recipients (patients, customers, students taught, encounters) counts
  only when the paper reports a statistic at the worker level (a per-physician mean, worker fixed effects, a
  worker-level regression); when every statistic is per recipient, per document, per record or per region, the
  **unit** is not_applicable and the study fails the per-unit criterion.
- **unit**: the work unit the outcomes are reported on: individual, team, firm, not_applicable (see above), unclear.
- **n_units**: the analysed number of work units in the study's main AI-versus-no-AI comparison, across all its arms,
  in the paper's own unit (people, teams or firms): analysed, not invited, screened, enrolled or randomised before
  attrition; -1 when not stated.
- **n_people**: the people those units contain (equal to n_units for individuals; for teams or firms the number of
  people the text supports, the lower bound; -1 when the text does not say).
- **basis**: stated (the analysed number is printed as such), inferred (added up from arm sizes, read from a table's N,
  or enrolled with attrition the text gives), guessed (nothing in the text settles it).
- **quote**: the verbatim sentence or table row (one page, no paraphrase) that gives the number, with its **page**.
- **n_max**: the largest n_people over the studies (-1 when none is established).
- **over_{CUTOFF}**: "true" when at least one study analysed more than {CUTOFF} people at the work unit; "false" when every
  study's analysed people are {CUTOFF} or fewer; "unknown" when no study's count can be established.
- **certainty**: 1 when the text states the analysed numbers plainly; 0.5 when something was inferred, enrolled versus
  analysed is unclear, or the work unit is in doubt; 0 when guessed.
- **reasoning**: two or three sentences.

Answer as JSON. Nothing from the abstract alone: the numbers come from the body, the tables and the appendix."""
SCHEMA = {"type": "object", "properties": {
    "studies": {"type": "array", "items": {"type": "object", "properties": {
        "name": {"type": "string"}, "unit": {"type": "string"}, "n_units": {"type": "integer"}, "n_people": {"type": "integer"}, "basis": {"type": "string"},
        "quote": {"type": "string"}, "page": {"type": "integer"}, "note": {"type": "string"}},
        "required": ["name", "unit", "n_units", "n_people", "basis", "quote", "page", "note"]}},
    "n_max": {"type": "integer"}, f"over_{CUTOFF}": {"type": "string"}, "certainty": {"type": "number"}, "reasoning": {"type": "string"}},
    "required": ["studies", "n_max", f"over_{CUTOFF}", "certainty", "reasoning"]}
PHASH = hashlib.sha256((SYSTEM + json.dumps(SCHEMA, sort_keys=True)).encode()).hexdigest()[:10]
COLS = ["record_id", "run", "n_studies", "n_max", "n_units_max", "over", "certainty", "units", "basis", "quote", "page", "quote_check", "reasoning"]
FIRM_MIN = 20                                                     # R3: a firm-level study needs 20 firms (the people count rarely stated)


def raw_text(rid):
    p = TXT_DIR / f"{rid}.txt"
    return p.read_text(encoding="utf-8", errors="ignore")[:MAX_CHARS] if p.exists() else None


def page_norm(rid):
    out = {}
    for blk in (TXT_DIR / f"{rid}.txt").read_text(encoding="utf-8", errors="ignore").split("=== PAGE ")[1:]:
        n, _, body = blk.partition("===")
        try:
            out[int(n.strip())] = norm(body)
        except ValueError:
            pass
    return out


def one(rid, title, run, client, model, store):
    text = raw_text(rid)
    if text is None:
        return {"record_id": rid, "run": run, "n_studies": "", "n_max": "", "n_units_max": "", "over": "no_text", "certainty": "", "units": "", "basis": "", "quote": "", "page": "", "quote_check": "", "reasoning": ""}
    cache = Cache(store / f"{rid}.jsonl")
    key = f"n_first:{PHASH}" + (f":run={run}" if run != "r1" else "")
    ans = cached_call(cache, client, key, SYSTEM, f"Title: {title}\n\n{text}", SCHEMA, model=model, max_tokens=16000)
    rec = cache.get(key) or {}
    u = {**(rec.get("usage") or {}), "batch": bool(rec.get("batch"))}
    studies = ans.get("studies") or []
    big = max(studies, key=lambda s: s.get("n_people", -1), default={})
    pages = page_norm(rid)
    q = big.get("quote") or ""
    check = "" if not q else ("page" if norm(q)[:80] in pages.get(big.get("page") or 0, "") else "elsewhere" if any(norm(q)[:80] in t for t in pages.values()) else "not_found")
    firm_ok = any(s.get("unit") == "firm" and (s.get("n_units") or -1) >= FIRM_MIN for s in studies)
    over = ans.get(f"over_{CUTOFF}")
    if over == "false" and firm_ok:
        over = "true_firms"                                       # the firm rule, applied in code
    return {"record_id": rid, "run": run, "n_studies": len(studies), "n_max": ans.get("n_max"), "n_units_max": max((s.get("n_units", -1) for s in studies), default=-1), "over": over, "certainty": ans.get("certainty"),
            "units": "|".join(sorted({s.get("unit", "") for s in studies})), "basis": "|".join(sorted({s.get("basis", "") for s in studies})),
            "quote": q[:300], "page": big.get("page", ""), "quote_check": check, "reasoning": (ans.get("reasoning") or "")[:600], "_usage": u}


def routing(rows):
    """Per paper: the two runs' verdicts and whether the paper goes to a coder."""
    by = {}
    for r in rows:
        by.setdefault(r["record_id"], {})[r["run"]] = r
    out = []
    for rid, runs in sorted(by.items()):
        rs = list(runs.values())
        overs = {r["over"] for r in rs}; nmax = [r["n_max"] for r in rs if r["n_max"] not in ("", None)]
        try:
            nums = [int(x) for x in nmax]
        except (TypeError, ValueError):
            nums = []
        disagree = len(overs) > 1 or (len(nums) > 1 and abs(nums[0] - nums[1]) > 0.05 * max(1, max(nums)))
        uncertain = any(str(r["certainty"]) not in ("1", "1.0") for r in rs)
        not_indiv = any(r["units"] not in ("individual", "") for r in rs)                              # teams and firms need a people count or the firm rule; not_applicable fails the per-unit criterion
        unknown = "unknown" in overs or any(x == -1 for x in nums) or "error" in overs or "no_text" in overs
        out.append({"record_id": rid, "runs": len(rs), "over_r1": runs.get("r1", {}).get("over", ""), "over_r2": runs.get("r2", {}).get("over", ""),
                    "n_max_r1": runs.get("r1", {}).get("n_max", ""), "n_max_r2": runs.get("r2", {}).get("n_max", ""),
                    "disagree": int(disagree), "uncertain": int(uncertain), "not_individual": int(not_indiv), "unknown": int(unknown),
                    "route": int(disagree or uncertain or not_indiv or unknown), "verdict": (overs.pop() if len(overs) == 1 else "")})
    return out


GROUPS = {"certain_pass": "both runs over 200, both certain, individuals", "certain_exclude": "both runs at 200 or under, both certain, individuals",
          "A": "individuals, both runs at 200 or under, a run unsure", "B": "both runs find statistics per recipient or document only (criterion 3)",
          "C": "teams or firms with the people counted, both runs at 200 or under", "D": "both runs over 200, a run unsure or a unit other than individuals",
          "E": "routed: no count, runs disagree, mixed units"}
VERDICT_V2 = {"certain_pass": "pass", "D": "pass", "certain_exclude": "exclude", "A": "exclude", "B": "exclude", "C": "exclude", "E": "route"}


def routing_v2(rt, runs):
    """The gate's decision rule, second version (adopted 17 Nov 2026): both runs over 200 -> pass; both runs at 200 or under,
    whatever the certainty or the unit, or both runs finding statistics per recipient or document only -> exclude; no count in
    a run, runs disagreeing on the gate or by more than 5% on the number, or mixed units -> route to a reader. The first
    rule's automatic decisions are unchanged (certain_pass, certain_exclude); its routed papers fall into A-E (GROUPS)."""
    out = []
    for rid, g in sorted(rt.items()):
        rr = runs.get(rid, {}); us = {v["units"] for v in rr.values()}; ns = []
        for v in rr.values():
            try:
                ns.append(int(v["n_max"]))
            except (TypeError, ValueError):
                ns.append(-1)
        if g["route"] == "0":
            grp = "certain_pass" if g["verdict"] == "true" else "certain_exclude"
        elif g["disagree"] == "0" and g["unknown"] == "0" and g["not_individual"] == "0" and g["verdict"] == "false":
            grp = "A"
        elif us == {"not_applicable"}:
            grp = "B"
        elif us and us <= {"team", "firm"} and g["verdict"] == "false" and all(n > 0 for n in ns):
            grp = "C"
        elif g["verdict"] == "true" and g["disagree"] == "0" and g["unknown"] == "0":
            grp = "D"
        else:
            grp = "E"
        reason = "" if grp != "E" else ("no count" if g["unknown"] == "1" else "runs disagree" if g["disagree"] == "1" else "mixed units")
        out.append({"record_id": rid, "group": grp, "verdict_v2": VERDICT_V2[grp], "route_reason": reason, "over_r1": g["over_r1"], "over_r2": g["over_r2"],
                    "n_max_r1": g["n_max_r1"], "n_max_r2": g["n_max_r2"], "units": "|".join(sorted(us))})
    return out


def load_v2():
    """record_id -> the rule-v2 row, from n_first_routing_v2.csv (written by --routing-v2)."""
    f = SS / "n_first_routing_v2.csv"
    return {r["record_id"]: r for r in csv.DictReader(f.open())} if f.exists() else {}


def write_routing_v2():
    rt = {r["record_id"]: r for r in csv.DictReader((SS / "n_first_routing.csv").open())}
    runs = {}
    for r in csv.DictReader((SS / "n_first.csv").open()):
        runs.setdefault(r["record_id"], {})[r["run"]] = r
    rows = routing_v2(rt, runs)
    with (SS / "n_first_routing_v2.csv").open("w", newline="") as f:
        w = csv.DictWriter(f, fieldnames=list(rows[0].keys())); w.writeheader(); w.writerows(rows)
    c = Counter(r["group"] for r in rows); v = Counter(r["verdict_v2"] for r in rows)
    print(f"{len(rows)} papers -> {SS / 'n_first_routing_v2.csv'}: {dict(v)}; groups {dict(sorted(c.items()))}")
    return 0


def upper95(k, n):
    """One-sided 95% Clopper-Pearson upper bound for k errors in n."""
    if k >= n:
        return 1.0
    if k == 0:
        return 1 - 0.05 ** (1 / n)
    from scipy.stats import beta
    return float(beta.ppf(0.95, k + 1, n - k))


def score(a):
    lab = json.load(open(a.score)).get("labels", {})
    rt = {r["record_id"]: r for r in csv.DictReader((SS / "n_first_routing.csv").open())}
    n = agree = routed = routed_wrong = kept_wrong = 0
    rows = []
    for rid, s in lab.items():
        r = rt.get(rid)
        h = (s.get("over_200") or "").strip().lower()
        if not r or not h or h.startswith("cannot"):
            continue
        hv = "true" if h.startswith("yes") else "false"
        n += 1
        model = r["verdict"] or f"{r['over_r1']}/{r['over_r2']}"
        ok = (r["verdict"] == hv)
        agree += ok
        if r["route"] == "1":
            routed += 1; routed_wrong += (not ok)
        else:
            kept_wrong += (not ok)
        rows.append((rid, hv, model, s.get("sizes"), r["n_max_r1"], r["n_max_r2"], s.get("unit"), "route" if r["route"] == "1" else "auto", "ok" if ok else "WRONG"))
    print(f"{n} papers with a human gate label: model agrees on {agree}; routed {routed} (of them wrong {routed_wrong}); not routed and wrong: {kept_wrong}")
    for r in rows:
        print("  ", r)
    xk = SS / "labels_sample.csv"                                    # set 2: automatic exclusions with passes mixed in
    gate = {r["record_id"]: r["gate"] for r in csv.DictReader(xk.open()) if r["set"] == "2"} if xk.exists() else {}
    for g in ("excluded", "passed"):
        sub = [r for r in rows if gate.get(r[0]) == g]
        if sub:
            k = sum(r[-1] == "WRONG" for r in sub)
            print(f"the gate's automatic {g}: {len(sub)} labelled, {k} wrong; one-sided 95% upper bound on the error rate {upper95(k, len(sub)):.3f}")


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--rids-from", help="a CSV with a record_id column"); ap.add_argument("--all", action="store_true")
    ap.add_argument("--runs", default="r1,r2"); ap.add_argument("--workers", type=int, default=4); ap.add_argument("--model", default=MODEL)
    ap.add_argument("--score", metavar="LABELS_JSON"); ap.add_argument("--yes", action="store_true")
    ap.add_argument("--routing-v2", action="store_true", help="apply the second decision rule to the recorded runs -> n_first_routing_v2.csv")
    a = ap.parse_args()
    if a.routing_v2:
        return write_routing_v2()
    if a.score:
        return score(a)
    pool = {}
    for l in (ROOT / "data" / "abstracts" / "pool.jsonl").open():
        d = json.loads(l); pool[d["record_id"]] = d
    if a.rids_from:
        listed = list(csv.DictReader(open(a.rids_from)))
        rids = [r["record_id"] for r in listed]
        for r in listed:                                           # a record outside the pool brings its own title (the widened search's records, 2 Dec 2026)
            if r.get("title") and r["record_id"] not in pool:
                pool[r["record_id"]] = {"title": r["title"]}
    elif a.all:
        rids = [r["record_id"] for r in (json.loads(l) for l in (T1 / "fulltext_scores.jsonl").open() if l.strip()) if r.get("status") == "done"]
    else:
        ap.error("--rids-from or --all")
    runs = [x.strip() for x in a.runs.split(",") if x.strip()]
    jobs = [(rid, run) for rid in rids for run in runs]
    print(f"{len(rids)} papers × {len(runs)} runs = {len(jobs)} calls (prompt {PHASH})")
    if not a.yes:
        print("pass --yes to run"); return 0
    store = SS / "llm" / f"n_first_{a.model}"; store.mkdir(parents=True, exist_ok=True)
    client = make_client(); usage = Counter(); out = []
    with ThreadPoolExecutor(max_workers=a.workers) as ex:
        futs = {ex.submit(one, rid, (pool.get(rid) or {}).get("title", ""), run, client, a.model, store): (rid, run) for rid, run in jobs}
        for i, f in enumerate(as_completed(futs), 1):
            try:
                r = f.result(); u = r.pop("_usage", {}) or {}
                # thinking tokens are billed as output (the sum printed here left them out until 2 Dec 2026 and came out about 40% low); a batch answer cost half
                usage["dollars"] += cost(u.get("input_tokens") or 0, (u.get("output_tokens") or 0) + (u.get("thinking_tokens") or 0), a.model) * (0.5 if u.get("batch") else 1)
                out.append(r)
            except Exception as e:  # noqa: BLE001
                rid, run = futs[f]; out.append({"record_id": rid, "run": run, "n_studies": "", "n_max": "", "n_units_max": "", "over": "error", "certainty": "", "units": "", "basis": "", "quote": "", "page": "", "quote_check": "", "reasoning": str(e)[:200]})
            print(f"   {i}/{len(jobs)} {futs[f]}", flush=True)
    # merge with earlier rows of other papers
    old = list(csv.DictReader((SS / "n_first.csv").open())) if (SS / "n_first.csv").exists() else []
    done = {(r["record_id"], r["run"]) for r in out}
    rows = [r for r in old if (r["record_id"], r["run"]) not in done] + out
    rows.sort(key=lambda r: (r["record_id"], r["run"]))
    with (SS / "n_first.csv").open("w", newline="") as f:
        w = csv.DictWriter(f, fieldnames=COLS); w.writeheader(); w.writerows(rows)
    rt = routing(rows)
    with (SS / "n_first_routing.csv").open("w", newline="") as f:
        w = csv.DictWriter(f, fieldnames=list(rt[0].keys())); w.writeheader(); w.writerows(rt)
    print("verdicts:", Counter(r["over"] for r in out), "| routed:", sum(r["route"] for r in rt), "of", len(rt),
          "(disagree", sum(r["disagree"] for r in rt), ", uncertain", sum(r["uncertain"] for r in rt), ", not individual", sum(r["not_individual"] for r in rt), ", unknown", sum(r["unknown"] for r in rt), ")")
    print(f"${usage['dollars']:.2f} for these answers (thinking included, batch answers at half price; answers already stored count too) -> {SS / 'n_first.csv'}, {SS / 'n_first_routing.csv'}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
