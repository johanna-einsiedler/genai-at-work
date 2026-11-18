#!/usr/bin/env python3
"""Match the estimands of a second extraction chain to the primary's where the deterministic alignment leaves them
unmatched (stability.align: tasks, arms and outcomes by wording and use, estimands by structure and the wording of
subgroup and horizon). One request per paper: the two unmatched lists, each estimand described in words (its task,
its two arms, its outcome, subgroup, horizon, the statement); the model pairs the same estimand worded differently
and leaves the rest, with a reason for every run-only estimand — not_in_primary (a likely miss of the primary),
split_or_merge (one reading pools what the other splits), other. Written to labeling/split/<rid>/runs/<run>/match.json;
stability.one() takes the pairs on top of the alignment, and the values import lists the estimates of the
not_in_primary estimands as candidate rows for the coder (18 Nov 2026).

    python3 -m scripts.extraction.match_runs --rid RID [--run r2] [--yes] [--dry]
    python3 -m scripts.extraction.match_runs --all [--run r2] --yes       # every paper with a genuine second estimates chain
    python3 -m scripts.extraction.match_runs --selftest
"""
import argparse
import hashlib
import json
import sys
import time
from pathlib import Path

if __package__ in (None, ""):
    sys.path.insert(0, str(Path(__file__).resolve().parents[2]))
    __package__ = "scripts.extraction"

from . import llm as L  # noqa: E402
from . import stability as ST  # noqa: E402

ROOT = Path(__file__).resolve().parents[2]
SPLIT = ROOT / "labeling" / "split"
CACHE = ROOT / "labeling" / "llm" / "match_runs"
MODEL = L.MODEL
REASONS = ("not_in_primary", "split_or_merge", "other")
CHUNK = 60                       # B estimands per request: the answer names each of them

SYSTEM = """# Matching two readings of one paper's estimands

Two independent readings of the same paper each listed what the paper estimates: its tasks (distinct work
by a distinct sample), the arms of each task, its outcomes, and one estimand per task × arm × reference
arm × outcome × subgroup × horizon. Most estimands were paired by a program. You are given the ones it
could not pair: list A from the first reading, list B from the second, each estimand described in words.

Pair an estimand of A with an estimand of B when they are the same estimand: the same task, the same two
arms compared the same way round, the same outcome measure, the same subgroup (the full sample however it
is called is one subgroup) and the same horizon (the post-treatment effect however it is called is one
horizon). Wording differs between the readings; names and ids do not matter, meaning does. Each estimand
is paired at most once. Do not pair when one side pools what the other splits (a subgroup against the full
sample, one horizon against several, two outcomes against one composite), when the arms differ, or when
the outcome differs.

Then, for every estimand of B left unpaired, give the reason: `not_in_primary` when nothing in A estimates
it (the first reading missed it or chose not to list it), `split_or_merge` when A has the same comparison
at another level of pooling, `other` when you cannot tell. One sentence of reason each; be brief."""

SCHEMA = {"type": "object", "properties": {
    "pairs": {"type": "array", "items": {"type": "object", "properties": {
        "a": {"type": "string"}, "b": {"type": "string"}, "why": {"type": "string"}}, "required": ["a", "b", "why"]}},
    "b_unpaired": {"type": "array", "items": {"type": "object", "properties": {
        "b": {"type": "string"}, "reason": {"type": "string"}, "why": {"type": "string"}}, "required": ["b", "reason", "why"]}}},
    "required": ["pairs", "b_unpaired"]}


def h8(s):
    return hashlib.sha1(s.encode("utf-8")).hexdigest()[:10]


def has_estimates_chain(rid, run):
    """Whether the run called pass c itself (a design-only run copies the primary's estimates)."""
    for f in (ROOT / "labeling" / "llm").glob(f"split_*/{rid}.jsonl"):
        for line in f.open(encoding="utf-8"):
            try:
                k = json.loads(line).get("key", "")
            except ValueError:
                continue
            if k.startswith(f"estimates:1:run={run}"):
                return True
    return False


def describe(E, x):
    """One estimand in words, from its own reading's lists."""
    tasks = {t.get("task_id"): t for t in E.get("tasks") or []}
    arms = {a.get("arm_id"): a for a in E.get("arms") or []}
    outs = {o.get("outcome_id"): o for o in E.get("outcomes") or []}
    t, a, v, o = tasks.get(x.get("task_id")) or {}, arms.get(x.get("arm_id")) or {}, arms.get(x.get("vs_arm_id")) or {}, outs.get(x.get("outcome_id")) or {}
    arm = lambda z: f"{z.get('label') or z.get('arm_id') or '?'}" + (f" ({z.get('treatment')})" if z.get("treatment") else "")
    unit = f" ({o.get('unit')})" if o.get("unit") else ""
    return (f"{x.get('estimand_id')} | task: {t.get('name') or x.get('task_id')} | arms: {arm(a)} vs {arm(v)} | outcome: {o.get('measure') or x.get('outcome_id')}{unit}"
            f" | subgroup: {x.get('subgroup') or 'full sample'} | horizon: {x.get('horizon') or 'post-treatment'} | {str(x.get('statement') or '')[:220]}")


def unmatched(P, R, al):
    pes, res = P["estimands"], R["estimands"]
    only_p, only_r = set(al["estimands_only_primary"]), set(al["estimands_only_run"])
    A = [x for x in pes.get("estimands") or [] if x.get("estimand_id") in only_p]
    B = [x for x in res.get("estimands") or [] if x.get("estimand_id") in only_r]
    return A, B


def user_text(title, P, R, A, B):
    return (f"Title: {title}\n\n# List A (first reading): {len(A)} unpaired estimands\n\n" + "\n".join(describe(P["estimands"], x) for x in A)
            + f"\n\n# List B (second reading): {len(B)} unpaired estimands\n\n" + "\n".join(describe(R["estimands"], x) for x in B))


def validate(ans, A, B):
    """Pairs within the lists, each id once; every B id with a reason."""
    a_ids, b_ids = {x["estimand_id"] for x in A}, {x["estimand_id"] for x in B}
    pairs, rejected, used_a, used_b = [], [], set(), set()
    for p in ans.get("pairs") or []:
        a, b = str(p.get("a")), str(p.get("b"))
        if a in a_ids and b in b_ids and a not in used_a and b not in used_b:
            pairs.append({"a": a, "b": b, "why": p.get("why")}); used_a.add(a); used_b.add(b)
        else:
            rejected.append(p)
    reasons = {str(u.get("b")): u for u in ans.get("b_unpaired") or []}
    run_only = []
    for b in b_ids - used_b:
        u = reasons.get(b) or {}
        reason = u.get("reason") if u.get("reason") in REASONS else "other"
        run_only.append({"estimand_id": b, "reason": reason, "why": u.get("why") or ("not given" if not u else "")})
    return pairs, rejected, run_only


def match(rid, run="r2", client=None, yes=False, dry=False, title=""):
    P, R = ST.load(rid, run)
    al = ST.align(P, R)
    A, B = unmatched(P, R, al)
    out = {"run": run, "at": time.strftime("%Y-%m-%d %H:%M"), "model": MODEL, "deterministic_pairs": len(al["estimands"]),
           "tid_map": al["tid_map"], "aid_map": al["aid_map"], "oid_map": al["oid_map"], "a_unpaired": len(A), "b_unpaired": len(B),
           "pairs": {}, "model_pairs": [], "rejected": [], "run_only": [], "primary_only": [x["estimand_id"] for x in A], "usage": {}, "cost": 0.0}
    if not B:
        pass                                                               # nothing of the run is unmatched: nothing to route
    elif not A:
        out["run_only"] = [{"estimand_id": x["estimand_id"], "reason": "not_in_primary", "why": "the first reading has no unpaired estimand left"} for x in B]
    else:
        # list B in chunks of CHUNK when long (the answer names every B estimand), list A whole each time
        chunks = [B[i:i + CHUNK] for i in range(0, len(B), CHUNK)]
        users = [user_text(title, P, R, A, Bc) for Bc in chunks]
        est_in = sum(len(SYSTEM) + len(u) for u in users) / 4
        est_cost = L.cost(est_in, 3000 * len(users), MODEL)
        print(f"  {rid}: {len(A)} vs {len(B)} unpaired estimands, {len(users)} request(s), ~{est_in:,.0f} input tokens, ~${est_cost:.2f}", flush=True)
        if dry:
            return out
        if not yes and sys.stdin.isatty() and input("  call? [y/N] ").strip().lower() != "y":
            return None
        CACHE.mkdir(parents=True, exist_ok=True)
        cache = L.Cache(CACHE / f"{rid}.jsonl")
        ans = {"pairs": [], "b_unpaired": []}; usage = {}
        for user in users:
            key = f"match:{run}:{h8(SYSTEM + user)}"
            part = L.cached_call(cache, client or L.client(), key, SYSTEM, user, SCHEMA, model=MODEL, max_tokens=48000)
            ans["pairs"] += part.get("pairs") or []; ans["b_unpaired"] += part.get("b_unpaired") or []
            for k, v in ((cache.get(key) or {}).get("usage") or {}).items():
                if isinstance(v, (int, float)):
                    usage[k] = usage.get(k, 0) + v
        pairs, rejected, run_only = validate(ans, A, B)                  # an A id paired in two chunks: the first pair stays
        out.update(pairs={p["a"]: p["b"] for p in pairs}, model_pairs=pairs, rejected=rejected, run_only=run_only,
                   primary_only=[x["estimand_id"] for x in A if x["estimand_id"] not in {p["a"] for p in pairs}],
                   usage=usage, cost=L.cost(usage.get("input_tokens", 0), usage.get("output_tokens", 0) + usage.get("thinking_tokens", 0), MODEL))
    d = SPLIT / rid / "runs" / run
    d.mkdir(parents=True, exist_ok=True)
    (d / "match.json").write_text(json.dumps(out, indent=1, ensure_ascii=False), encoding="utf-8")
    n_miss = sum(x["reason"] == "not_in_primary" for x in out["run_only"])
    print(f"  {rid}: {out['deterministic_pairs']} paired by the program, {len(out['pairs'])} by the model, {len(out['rejected'])} rejected; "
          f"run-only {len(out['run_only'])} ({n_miss} not in the primary), primary-only {len(out['primary_only'])}; ${out['cost']:.2f}", flush=True)
    return out


def load_match(rid, run="r2"):
    f = SPLIT / rid / "runs" / run / "match.json"
    return json.loads(f.read_text(encoding="utf-8")) if f.exists() else None


def runs_with_match(rid):
    d = SPLIT / rid / "runs"
    return sorted(p.name for p in d.iterdir() if (p / "match.json").exists()) if d.exists() else []


def apply_match(al, mt):
    """The model's pairs on top of the deterministic alignment (in place); returns how many were added."""
    taken_b = set(al["estimands"].values()); n = 0
    for a, b in (mt.get("pairs") or {}).items():
        if a not in al["estimands"] and b not in taken_b:
            al["estimands"][a] = b; taken_b.add(b); n += 1
    only_p = set(al["estimands_only_primary"]) - set(al["estimands"]); only_r = set(al["estimands_only_run"]) - taken_b
    al["estimands_only_primary"] = [x for x in al["estimands_only_primary"] if x in only_p]
    al["estimands_only_run"] = [x for x in al["estimands_only_run"] if x in only_r]
    return n


def run_only_candidates(rid, run="r2"):
    """The estimands the second reading found and the first did not (reason not_in_primary), with their estimates:
    the run's estimand entries and the run's record rows, the ids mapped to the primary's where the alignment maps
    them. {"estimands": [...], "rows": [...], "maps": {...}}; empty when there is no match file."""
    mt = load_match(rid, run)
    if not mt:
        return {"estimands": [], "rows": [], "maps": {}}
    ids = {x["estimand_id"]: x for x in mt["run_only"] if x["reason"] == "not_in_primary"}
    d = SPLIT / rid / "runs" / run
    es = json.loads((d / "estimands.json").read_text(encoding="utf-8"))
    rec = json.loads((d / "record.json").read_text(encoding="utf-8"))["record"] if (d / "record.json").exists() else {"tasks": []}
    outs = {o["outcome_id"]: o for o in es.get("outcomes") or []}
    ests = []
    for x in es.get("estimands") or []:
        if x["estimand_id"] in ids:
            ests.append(dict(x, _outcome=outs.get(x["outcome_id"]) or {}, _reason=ids[x["estimand_id"]]["reason"], _why=ids[x["estimand_id"]]["why"]))
    rows = []
    for t in rec.get("tasks") or []:
        for r in t.get("results") or []:
            if r.get("estimand_id") in ids:
                rows.append(dict(r, _run_task=t.get("task_id")))
    return {"estimands": ests, "rows": rows, "maps": {k: mt[k] for k in ("tid_map", "aid_map", "oid_map")}}


def selftest():
    A = [{"estimand_id": "E1"}, {"estimand_id": "E2"}]; B = [{"estimand_id": "F1"}, {"estimand_id": "F2"}, {"estimand_id": "F3"}]
    ans = {"pairs": [{"a": "E1", "b": "F2", "why": "same"}, {"a": "E1", "b": "F3", "why": "dup a"}, {"a": "E9", "b": "F1", "why": "unknown a"}],
           "b_unpaired": [{"b": "F1", "reason": "not_in_primary", "why": "x"}, {"b": "F3", "reason": "nonsense", "why": "y"}]}
    pairs, rejected, run_only = validate(ans, A, B)
    assert [p["a"] + p["b"] for p in pairs] == ["E1F2"] and len(rejected) == 2, (pairs, rejected)
    assert {x["estimand_id"]: x["reason"] for x in run_only} == {"F1": "not_in_primary", "F3": "other"}, run_only
    al = {"estimands": {"E0": "F0"}, "estimands_only_primary": ["E1", "E2"], "estimands_only_run": ["F1", "F2", "F3"]}
    n = apply_match(al, {"pairs": {"E1": "F2", "E2": "F0"}})
    assert n == 1 and al["estimands"] == {"E0": "F0", "E1": "F2"} and al["estimands_only_primary"] == ["E2"] and al["estimands_only_run"] == ["F1", "F3"], al
    E = {"tasks": [{"task_id": "T1", "name": "Email task"}], "arms": [{"arm_id": "C", "label": "Control"}, {"arm_id": "T", "label": "AI", "treatment": "ChatGPT"}],
         "outcomes": [{"outcome_id": "O1", "measure": "time", "unit": "min"}]}
    s = describe(E, {"estimand_id": "E1", "task_id": "T1", "arm_id": "T", "vs_arm_id": "C", "outcome_id": "O1", "subgroup": None, "horizon": None, "statement": "AI vs control on time"})
    assert s.startswith("E1 | task: Email task | arms: AI (ChatGPT) vs Control | outcome: time (min) | subgroup: full sample | horizon: post-treatment |"), s
    print("selftest ok")


def main() -> int:
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--rid", action="append"); ap.add_argument("--all", action="store_true"); ap.add_argument("--run", default="r2")
    ap.add_argument("--yes", action="store_true"); ap.add_argument("--dry", action="store_true", help="print the request sizes and cost estimate, no call")
    ap.add_argument("--selftest", action="store_true")
    a = ap.parse_args()
    if a.selftest:
        selftest(); return 0
    rids = a.rid or ([d.name for d in sorted(SPLIT.iterdir()) if (d / "runs" / a.run / "estimates.json").exists() and has_estimates_chain(d.name, a.run)] if a.all else [])
    if not rids:
        print("no paper with a second estimates chain"); return 1
    from .split import titles
    tt = titles()
    client = None if a.dry else L.client()
    total = 0.0; summary = {"program": 0, "model": 0, "run_only": 0, "miss": 0, "primary_only": 0}
    failed = []
    for rid in rids:
        try:
            out = match(rid, a.run, client, yes=a.yes, dry=a.dry, title=tt.get(rid, ""))
        except Exception as e:                                             # the next paper still runs; the cache keeps what succeeded
            print(f"  {rid}: error: {str(e)[:200]}", flush=True); failed.append(rid); continue
        if out is None:
            continue
        total += out["cost"]; summary["program"] += out["deterministic_pairs"]; summary["model"] += len(out["pairs"]); summary["run_only"] += len(out["run_only"])
        summary["miss"] += sum(x["reason"] == "not_in_primary" for x in out["run_only"]); summary["primary_only"] += len(out["primary_only"])
    print(f"{len(rids)} papers: estimands paired by the program {summary['program']}, by the model {summary['model']}; run-only {summary['run_only']} "
          f"({summary['miss']} not in the primary: candidates for the coders), primary-only {summary['primary_only']}; ${total:.2f}")
    if failed:
        print(f"{len(failed)} paper(s) failed: {' '.join(failed)}")
    return 1 if failed else 0


if __name__ == "__main__":
    sys.exit(main())
