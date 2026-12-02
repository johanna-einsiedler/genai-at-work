#!/usr/bin/env python3
"""Task complexity by pairwise comparison: task cards, the model's judgments on pairs, a Bradley–Terry ranking
per dimension, and the pairs for the coders.

    python3 -m scripts.extraction.pairwise --cards            # write the cards only
    python3 -m scripts.extraction.pairwise --judge [--per-task 16] [--yes]
    python3 -m scripts.extraction.pairwise --fit              # the ranking and the coders' pairs from the cached judgments

One card per task of every four-pass record (labeling/split/<rid>/): its name, what was done, who did it, the four
descriptive complexity fields with their quotes, and the sentences a reader needs to judge the task (the headline
plan's task evidence). Instead of scoring each card yes/no on the four rubric dimensions (knowledge and education,
goal and path, interdependence, resources and context), the model is shown two cards and asked, per dimension, which
task is the more complex one, or that they are the same. Every pair is judged in both orders (a position check),
four pairs per call, each task in about --per-task pairs. The judgments feed a Bradley–Terry model per dimension
(ties as half a win each, a small ridge), giving each task a position with a standard error. A set of pairs for the
coders is drawn with small, middling and large gaps between the model's positions; the page dashboard/compare.html
shows them. Outputs under labeling/complexity/pairwise/ and a bundle in dashboard/data/<release>/pairwise.json.
"""
import argparse
import hashlib
import json
import random
import re
import sys
from collections import defaultdict
from pathlib import Path

if __package__ in (None, ""):
    sys.path.insert(0, str(Path(__file__).resolve().parents[2]))
    __package__ = "scripts.extraction"

from . import batch as B  # noqa: E402
from .llm import MODEL, Cache, cached_call, client as make_client, cost  # noqa: E402
from ..paths import ROOT  # noqa: E402

OUT = ROOT / "labeling" / "complexity" / "pairwise"
SPLIT = ROOT / "labeling" / "split"
PLAN = ROOT / "labeling" / "headline_plan"
STORE = ROOT / "labeling" / "llm"
DIMS = [("K", "knowledge_education", "Knowledge and education"), ("G", "goal_path_specification", "Goal definition and path specification"),
        ("I", "interdependence", "Task interdependence"), ("R", "resources_context", "Resources and context")]


def rubric():
    """The four dimensions' definitions from labeling/complexity_rubric.md (the Yes and No lines)."""
    txt = (ROOT / "labeling" / "complexity_rubric.md").read_text(encoding="utf-8")
    out = {}
    for i, (code, field, title) in enumerate(DIMS, 1):
        m = re.search(rf"### Dimension {i}:.*?\n(.*?)(?=### Dimension|\Z)", txt, re.S)
        block = m.group(1) if m else ""
        yes = re.search(r"Yes\s*[—-]\s*(.*?)\n\s*\n", block, re.S); no = re.search(r"No\s*[—-]\s*(.*?)\n\s*\n", block, re.S)
        out[code] = {"title": title, "more": (yes.group(1) if yes else "").strip(), "less": (no.group(1) if no else "").strip()}
    return out


def val(x):
    return x.get("value") if isinstance(x, dict) else x


def cards():
    pool = {}
    for l in (ROOT / "data" / "abstracts" / "pool.jsonl").open():
        d = json.loads(l); pool[d["record_id"]] = d
    out = []
    for rec_dir in sorted(SPLIT.iterdir()):
        rf = rec_dir / "record.json"
        if not rf.exists():
            continue
        rid = rec_dir.name
        rec = json.loads(rf.read_text(encoding="utf-8")); rec = rec.get("record", rec)
        plan = json.loads((PLAN / f"trial_{rid}.json").read_text(encoding="utf-8")) if (PLAN / f"trial_{rid}.json").exists() else {}
        ptasks = {t["task_id"]: t for t in plan.get("tasks") or []}
        tev = plan.get("task_evidence") or {}
        p = pool.get(rid, {})
        authors = p.get("authors") or []
        study = (f"{str(authors[0]).split(',')[0].split()[-1]} et al." if len(authors) > 2 else " and ".join(str(a).split(",")[0].split()[-1] for a in authors) if authors else (p.get("title") or rid)[:40]) + (f" ({str(p.get('date') or p.get('year') or '')[:4]})" if (p.get("date") or p.get("year")) else "")
        for t in rec.get("tasks") or []:
            tid = val(t.get("task_id")); pt = ptasks.get(tid, {})
            ev = [x["text"] for x in tev.get(tid, []) if x.get("found")][:8]
            out.append({"id": f"{rid}:{tid}", "rid": rid, "task": tid, "study": study, "title": p.get("title") or plan.get("title") or "",
                        "name": val(t.get("task_name")) or pt.get("name") or tid, "description": pt.get("description") or "", "sample": pt.get("sample") or "",
                        "fields": {code: {"value": val(t.get(field)) or "", "quote": (t.get(field) or {}).get("quote", "") if isinstance(t.get(field), dict) else ""} for code, field, _ in DIMS},
                        "evidence": ev, "task_label": val(t.get("task_label")) or ""})
    return out


def neutral_cards(rids, skip=()):
    """One card per task of the given papers from the neutral card pass (task_card.py, cards_neutral/<rid>.json): the task's
    name, what was done, who did it and the verified passages, nothing of the model's reading (the user, 24 Nov 2026). A card
    with fewer than two verified passages, or one named in `skip` (rid:task), is left out."""
    from .pairwise_round import study_names
    from .task_card import OUT as CARDS
    names = study_names(); out = []
    for rid in rids:
        o = json.loads((CARDS / f"{rid}.json").read_text(encoding="utf-8"))
        for c in o["cards"]:
            cid = f"{rid}:{c['task_id']}"
            if len(c["passages"]) < 2 or cid in skip:
                continue
            out.append({"id": cid, "rid": rid, "task": c["task_id"], "study": names.get(rid, rid), "title": o["title"], "name": c["name"],
                        "description": c["what_was_done"], "sample": c["who_did_it"], "fields": {}, "evidence": [],
                        "passages": [{"text": p["text"], "page": p["page"]} for p in c["passages"]], "neutral": True})
    return out


def load_cards(a):
    """The judge's and the fit's cards: the neutral cards of --ids (minus --skip) with --neutral, else the record cards."""
    if not getattr(a, "neutral", False):
        return cards()
    rids = [l.split("#")[0].strip() for l in Path(a.ids).read_text().splitlines() if l.split("#")[0].strip()]
    skip = set(l.split("#")[0].strip() for l in Path(a.skip).read_text().splitlines() if l.split("#")[0].strip()) if a.skip else set()   # "rid:T2  # a comment"
    return neutral_cards(rids, skip)


def out_dir(a):
    return Path(a.out) if getattr(a, "out", None) else OUT


def card_text(c):
    lines = [f"Task: {c['name']}", f"What was done: {c['description']}" if c["description"] else "", f"Who did it: {c['sample']}" if c["sample"] else ""]
    for code, _, title in DIMS:
        f = c["fields"].get(code)                   # a neutral card carries no dimension fields
        if f and f["value"]:
            lines.append(f"{title}: {f['value']}" + (f' — "{f["quote"][:200]}"' if f["quote"] else ""))
    if c["evidence"]:
        lines.append("From the paper: " + " | ".join(e[:260] for e in c["evidence"][:6]))
    if c.get("passages"):
        lines.append("From the paper: " + " | ".join(f"\u201c{p['text']}\u201d (p. {p['page']})" for p in c["passages"]))
    return "\n".join(l for l in lines if l)


SYSTEM_HEAD = """# Which task is the more complex one?

You are shown pairs of task cards from studies of people working with generative AI. For each pair and each of the
four dimensions below, say which task is the more complex one on that dimension — A, B, or same when nothing in the
cards separates them — with one short reason. Judge the task as the people in the study faced it, from the cards
alone; do not reward longer cards. Identical or near-identical tasks are "same".

"""


def judge(a):
    cs = load_cards(a); by = {c["id"]: c for c in cs}
    rub = rubric()
    system = SYSTEM_HEAD + "\n".join(f"- **{code} — {r['title']}.** More complex: {r['more']} Less complex: {r['less']}" for code, r in rub.items()) + \
        "\n\nAnswer as JSON: {\"pairs\": [{\"pair_id\": ..., \"K\": \"A\"|\"B\"|\"same\", \"K_why\": ..., \"G\": ..., \"G_why\": ..., \"I\": ..., \"I_why\": ..., \"R\": ..., \"R_why\": ...}]}, one item per pair, in the order given."
    rng = random.Random(a.seed)
    ids = [c["id"] for c in cs]
    pairs = set()
    for i in ids:
        others = [j for j in ids if j != i and j.split(":")[0] != i.split(":")[0]] or [j for j in ids if j != i]
        for j in rng.sample(others, min(a.per_task, len(others))):
            pairs.add(tuple(sorted((i, j))))
    pairs = sorted(pairs)
    jobs = []
    for pid, (i, j) in enumerate(pairs):
        jobs.append((f"p{pid}", i, j)); jobs.append((f"p{pid}r", j, i))         # both orders
    rng.shuffle(jobs)
    batches = [jobs[k:k + 4] for k in range(0, len(jobs), 4)]
    print(f"{len(cs)} cards, {len(pairs)} pairs, {len(jobs)} ordered judgments in {len(batches)} calls of 4")
    if not a.yes:
        print("pass --yes to run"); return 0
    schema = {"type": "object", "properties": {"pairs": {"type": "array", "items": {"type": "object", "properties": {
        **{"pair_id": {"type": "string"}}, **{k: {"type": "string"} for code, _, _ in DIMS for k in (code, f"{code}_why")}},
        "required": ["pair_id"] + [k for code, _, _ in DIMS for k in (code, f"{code}_why")]}}}, "required": ["pairs"]}
    cache = Cache(STORE / f"pairwise_{a.model}" / "calls.jsonl"); cache.path.parent.mkdir(parents=True, exist_ok=True)
    client = B.Collector() if a.batch else make_client()
    usage = defaultdict(int); results = {}
    from concurrent.futures import ThreadPoolExecutor, as_completed

    def one(batch):
        user = "\n\n".join(f"## pair {pid}\n\n### Card A\n{card_text(by[i])}\n\n### Card B\n{card_text(by[j])}" for pid, i, j in batch)
        key = "pairs:" + hashlib.sha256((system + user).encode()).hexdigest()[:12]
        ans = cached_call(cache, client, key, system, user, schema, model=a.model, max_tokens=24000)
        u = (cache.get(key) or {}).get("usage") or {}
        return batch, ans, u

    with ThreadPoolExecutor(max_workers=a.workers) as ex:
        futs = [ex.submit(one, b) for b in batches]
        for n, f in enumerate(as_completed(futs), 1):
            try:
                batch, ans, u = f.result()
            except Exception as e:  # noqa: BLE001
                print("   call failed:", str(e)[:100]); continue
            usage["input_tokens"] += u.get("input_tokens") or 0
            usage["output_tokens"] += (u.get("output_tokens") or 0) + (u.get("thinking_tokens") or 0)      # thinking is billed as output
            got = {x["pair_id"]: x for x in ans.get("pairs", [])}
            for pid, i, j in batch:
                x = got.get(pid)
                if x:
                    results[pid] = {"a": i, "b": j, **{code: x.get(code, "").strip().lower() for code, _, _ in DIMS}, **{f"{code}_why": x.get(f"{code}_why", "") for code, _, _ in DIMS}}
            if n % 25 == 0:
                print(f"   {n}/{len(batches)} calls", flush=True)
    if a.batch:                                     # the calls the cache lacks go out as one job; nothing written until --collect
        B.submit(client, a.model, a.batch, thinking_budget=a.thinking)
        return 0
    od = out_dir(a); od.mkdir(parents=True, exist_ok=True)
    (od / "judgments.json").write_text(json.dumps({"model": a.model, "seed": a.seed, "cards": "neutral" if a.neutral else "record", "pairs": [list(p) for p in pairs], "judgments": results}, indent=0, ensure_ascii=False), encoding="utf-8")
    print(f"{len(results)} ordered judgments kept; ${cost(usage['input_tokens'], usage['output_tokens'], a.model):.2f} -> {od / 'judgments.json'}")
    return 0


def bradley_terry(ids, comps, ridge=0.5):
    """comps: (winner, loser, weight). Log-strengths by penalised maximum likelihood, centred on their mean; SEs from the
    inverse of the full Hessian, for the centred strengths (C H⁻¹ C with C = I − 11'/n). Until 30 Nov 2026 the SE was
    1/sqrt of the Hessian's diagonal, which treats every other task's position as known: 1.3% to 5.6% too small on the
    full ranking (the code audit); no position depends on it."""
    import numpy as np
    from scipy import optimize
    idx = {t: k for k, t in enumerate(ids)}; n = len(ids)
    W = np.zeros((n, n))
    for w, l, wt in comps:
        W[idx[w], idx[l]] += wt
    def nll(th):
        d = th[:, None] - th[None, :]
        return float(-(W * (d - np.logaddexp(0, d))).sum() + ridge * (th ** 2).sum())
    def grad(th):
        d = th[:, None] - th[None, :]; p = 1 / (1 + np.exp(-d))
        g = -(W - (W + W.T) * p).sum(axis=1) + 2 * ridge * th
        return g
    res = optimize.minimize(nll, np.zeros(n), jac=grad, method="L-BFGS-B")
    th = res.x - res.x.mean()
    d = th[:, None] - th[None, :]; p = 1 / (1 + np.exp(-d))
    A = (W + W.T) * p * (1 - p)
    H = np.diag(A.sum(axis=1) + 2 * ridge) - A
    C = np.eye(n) - np.ones((n, n)) / n
    se = np.sqrt(np.clip(np.diag(C @ np.linalg.inv(H) @ C), 0, None))
    return th, se


def fit(a):
    cs = load_cards(a); by = {c["id"]: c for c in cs}
    od = out_dir(a)
    J = json.loads((od / "judgments.json").read_text(encoding="utf-8"))
    pairs, res = J["pairs"], J["judgments"]
    known = set(by)
    dropped = sum(1 for i, j in pairs if i not in known or j not in known)
    if dropped:
        keep = {k for k, (i, j) in enumerate(pairs) if i in known and j in known}
        res = {pid: v for pid, v in res.items() if int(pid.lstrip("p").rstrip("r")) in keep}
        pairs = [p if k in keep else [None, None] for k, p in enumerate(pairs)]
        print(f"{dropped} judged pairs involve cards outside the card set and are left out of the fit")
    scores, agree = {}, {}
    for code, _, title in DIMS:
        comps = []; ag = [0, 0]
        for k, (i, j) in enumerate(pairs):
            f, r = res.get(f"p{k}"), res.get(f"p{k}r")
            votes = []
            if f: votes.append({"a": i, "b": j, "same": None}.get(f[code], None) if f[code] in ("a", "b") else ("same" if f[code] == "same" else None))
            if r: votes.append({"a": j, "b": i}.get(r[code], None) if r[code] in ("a", "b") else ("same" if r[code] == "same" else None))
            votes = [v for v in votes if v is not None]
            if len(votes) == 2:
                ag[1] += 1; ag[0] += votes[0] == votes[1]
            for v in votes:
                if v == "same":
                    comps.append((i, j, 0.5)); comps.append((j, i, 0.5))
                else:
                    comps.append((v, j if v == i else i, 1.0))
        ids = [c["id"] for c in cs]
        th, se = bradley_terry(ids, comps)
        npairs = defaultdict(int)
        for w, l, wt in comps:
            npairs[w] += wt; npairs[l] += wt
        scores[code] = {"title": title, "tasks": [{"id": t, "theta": float(th[k]), "se": float(se[k]), "n": float(npairs[t])} for k, t in enumerate(ids)],
                        "position_agreement": (ag[0] / ag[1]) if ag[1] else None, "judgments": len(comps)}
        agree[code] = ag
    # the coders' pairs: 60 judged pairs with small, middling and large mean gaps across the dimensions
    rng = random.Random(a.seed + 1)
    th = {code: {t["id"]: t["theta"] for t in scores[code]["tasks"]} for code, _, _ in DIMS}
    gaps = sorted((sum(abs(th[c][i] - th[c][j]) for c, _, _ in DIMS) / 4, k) for k, (i, j) in enumerate(pairs) if f"p{k}" in res)
    third = max(1, len(gaps) // 3)
    chosen = [k for g, k in rng.sample(gaps[:third], min(20, third))] + [k for g, k in rng.sample(gaps[third:2 * third], min(20, third))] + [k for g, k in rng.sample(gaps[2 * third:], min(20, len(gaps) - 2 * third))]
    human = [{"pair_id": f"p{k}", "a": pairs[k][0], "b": pairs[k][1], "model": {c: res[f"p{k}"][c] for c, _, _ in DIMS}, "model_reversed": {c: res[f"p{k}r"][c] for c, _, _ in DIMS} if f"p{k}r" in res else None} for k in chosen]
    rng.shuffle(human)
    public = [{"pair_id": h["pair_id"], "a": h["a"], "b": h["b"]} for h in human]            # the model's answers and ranking stay out of the page (the coders judge without the model)
    bundle = {"dims": [{"code": c, "title": t, **rubric()[c]} for c, _, t in DIMS], "cards": cs, "human_pairs": public, "scores": {}, "model": None, "built_at": __import__("datetime").datetime.now().isoformat(timespec="seconds")}
    (od / "scores.json").write_text(json.dumps(scores, indent=1), encoding="utf-8")
    (od / "human_pairs.json").write_text(json.dumps(human, indent=1), encoding="utf-8")
    # the ranking: one row per task, the position and its standard error per dimension, the mean position, the rank
    import csv as _csv
    rows = []
    for c in cs:
        r = {"rank": None, "id": c["id"], "study": c["study"], "task": c["name"][:80]}
        for code, _, _ in DIMS:
            t = next(t for t in scores[code]["tasks"] if t["id"] == c["id"])
            r[f"{code}_theta"] = round(t["theta"], 3); r[f"{code}_se"] = round(t["se"], 3)
        r["mean_theta"] = round(sum(r[f"{code}_theta"] for code, _, _ in DIMS) / len(DIMS), 3)
        rows.append(r)
    rows.sort(key=lambda r: -r["mean_theta"])
    for i, r in enumerate(rows, 1):
        r["rank"] = i
    with (od / "ranking.csv").open("w", newline="") as f:
        w = _csv.DictWriter(f, fieldnames=list(rows[0].keys())); w.writeheader(); w.writerows(rows)
    if not getattr(a, "out", None):                 # the main run feeds the dashboard's compare page; a trial stays in its directory
        cfg = json.loads((ROOT / "dashboard" / "data" / "config.json").read_text())
        dest = ROOT / "dashboard" / "data" / cfg["release"] / "pairwise.json"
        dest.write_text(json.dumps(bundle, ensure_ascii=False), encoding="utf-8")
        print(f"{len(human)} pairs for the coders -> {dest.relative_to(ROOT)}")
    for code, _, title in DIMS:
        s = scores[code]; top = sorted(s["tasks"], key=lambda t: -t["theta"])[:3]
        print(f"{code} {title}: {s['judgments']:.0f} comparisons, position agreement {s['position_agreement']:.2f}; top: " + "; ".join(f"{by[t['id']]['name'][:28]} ({t['theta']:+.2f}±{t['se']:.2f})" for t in top))
    print(f"ranking of {len(rows)} tasks -> {od / 'ranking.csv'}")
    return 0


def pairs_only(a, n_pairs=60):
    """The coders' pairs drawn at random from the cards, without the model: the bundle for the page, no scores."""
    cs = cards(); rng = random.Random(a.seed + 2)
    ids = [c["id"] for c in cs]; seen = set(); human = []
    while len(human) < min(n_pairs, len(ids) * (len(ids) - 1) // 2):
        i, j = rng.sample(ids, 2)
        if i.split(":")[0] == j.split(":")[0] or tuple(sorted((i, j))) in seen:
            continue
        seen.add(tuple(sorted((i, j)))); human.append({"pair_id": f"r{len(human)}", "a": i, "b": j})
    bundle = {"dims": [{"code": c, "title": t, **rubric()[c]} for c, _, t in DIMS], "cards": cs, "human_pairs": human, "scores": {}, "model": None,
              "built_at": __import__("datetime").datetime.now().isoformat(timespec="seconds"), "note": "pairs drawn at random; the model's judgments and ranking are not in yet"}
    cfg = json.loads((ROOT / "dashboard" / "data" / "config.json").read_text())
    dest = ROOT / "dashboard" / "data" / cfg["release"] / "pairwise.json"
    OUT.mkdir(parents=True, exist_ok=True)
    (OUT / "human_pairs.json").write_text(json.dumps(human, indent=1), encoding="utf-8")
    dest.write_text(json.dumps(bundle, ensure_ascii=False), encoding="utf-8")
    print(f"{len(human)} random pairs for the coders, no model scores -> {dest.relative_to(ROOT)}")
    return 0


def main() -> int:
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--cards", action="store_true"); ap.add_argument("--judge", action="store_true"); ap.add_argument("--fit", action="store_true")
    ap.add_argument("--pairs-only", action="store_true", help="the coders' pairs at random, without the model (the page works before the judgments)")
    ap.add_argument("--per-task", type=int, default=16); ap.add_argument("--seed", type=int, default=20261102)
    ap.add_argument("--neutral", action="store_true", help="the neutral cards (task_card.py) of the papers in --ids instead of the record cards")
    ap.add_argument("--ids", help="with --neutral: a file of record ids, one per line"); ap.add_argument("--skip", help="with --neutral: a file of card ids (rid:task) to leave out")
    ap.add_argument("--out", help="write judgments.json, scores.json, human_pairs.json and ranking.csv under this directory (a trial), not labeling/complexity/pairwise/")
    ap.add_argument("--batch", help="--judge: collect the calls the cache lacks and submit them as one batch job of this name (batch.py --collect NAME later)")
    ap.add_argument("--thinking", type=int, help="thinking budget for a batch job (-1 = the model decides); the model's default otherwise")
    ap.add_argument("--workers", type=int, default=6); ap.add_argument("--model", default=MODEL); ap.add_argument("--yes", action="store_true")
    a = ap.parse_args()
    if a.pairs_only:
        return pairs_only(a)
    if a.cards or not (a.judge or a.fit):
        cs = cards(); OUT.mkdir(parents=True, exist_ok=True)
        (OUT / "cards.json").write_text(json.dumps(cs, indent=1, ensure_ascii=False), encoding="utf-8")
        print(f"{len(cs)} cards -> {OUT / 'cards.json'}; e.g.\n" + card_text(cs[0])[:700])
    if a.judge:
        judge(a)
    if a.fit:
        fit(a)
    return 0


if __name__ == "__main__":
    sys.exit(main())
