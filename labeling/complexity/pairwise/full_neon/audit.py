"""Audit of the full Neon pairwise complexity ranking and the binary labels (27 Nov 2026): position and order effects, transitivity,
the fit against the judgments, refits on half the data and bootstrap resamples, card length, the floor, labels; writes OUT_DIR/cx_overview.json,
the data behind binary_neon_20261127/overview/ (tasks.js = "window.CX=" + a slimmed copy)."""
import json, csv, random, re, sys
from collections import defaultdict, Counter
from pathlib import Path
import numpy as np
from scipy import stats
sys.path.insert(0, str(Path(__file__).resolve().parents[4]))   # the repo root
from scripts.extraction.pairwise import neutral_cards, card_text, bradley_terry, DIMS
ROOT = Path(__file__).resolve().parents[4]; S = Path(sys.argv[1])   # python3 labeling/complexity/pairwise/full_neon/audit.py OUT_DIR
FN = ROOT / "labeling/complexity/pairwise/full_neon"; BN = ROOT / "labeling/complexity/binary_neon_20261127"
codes = [c for c, _, _ in DIMS]; titles = {c: t for c, _, t in DIMS}
ids = [l.split("#")[0].strip() for l in (FN / "ids.txt").read_text().splitlines() if l.split("#")[0].strip()]
skip = {l.split("#")[0].strip() for l in (FN / "skip.txt").read_text().splitlines() if l.split("#")[0].strip()}
cards = neutral_cards(ids, skip); by = {c["id"]: c for c in cards}
rank = {r["id"]: r for r in csv.DictReader((FN / "ranking.csv").open())}
assert set(rank) == set(by), (len(rank), len(by))
J = json.loads((FN / "judgments.json").read_text()); pairs, res = J["pairs"], J["judgments"]
B = json.loads((BN / "labels.json").read_text())["tasks"]
cfg = json.loads((ROOT / "dashboard/data/config.json").read_text()); TT = json.loads((ROOT / f"dashboard/data/{cfg['release']}/task_types.json").read_text())
out = {"audit": {}}
# ---------- A. judgments ----------
A = out["audit"]
pos = {c: Counter() for c in codes}; flips = {c: Counter() for c in codes}; agree_gap = {c: [] for c in codes}
known = set(by)
for k, (i, j) in enumerate(pairs):
    if i not in known or j not in known: continue
    f, r = res.get(f"p{k}"), res.get(f"p{k}r")
    for c in codes:
        if f: pos[c][f[c]] += 1
        if r: pos[c][r[c]] += 1
        if f and r:
            vf = {"a": i, "b": j}.get(f[c], "same"); vr = {"a": j, "b": i}.get(r[c], "same")
            kind = "agree" if vf == vr else ("flip" if "same" not in (vf, vr) else "one_same")
            flips[c][kind] += 1
            gap = abs(float(rank[i][f"{c}_theta"]) - float(rank[j][f"{c}_theta"]))
            agree_gap[c].append((gap, vf == vr))
A["position"] = {c: {"a_first": pos[c]["a"], "b_second": pos[c]["b"], "same": pos[c]["same"], "share_first_among_decisive": round(pos[c]["a"] / max(1, pos[c]["a"] + pos[c]["b"]), 3), "share_same": round(pos[c]["same"] / max(1, sum(pos[c].values())), 3)} for c in codes}
A["order"] = {c: {"agree": flips[c]["agree"], "one_same": flips[c]["one_same"], "flip": flips[c]["flip"], "pairs": sum(flips[c].values())} for c in codes}
def agree_by_gap(c):
    g = sorted(agree_gap[c]); n = len(g); q = [g[:n // 3], g[n // 3:2 * n // 3], g[2 * n // 3:]]
    return [{"gap_max": round(x[-1][0], 2), "agree": round(sum(a for _, a in x) / len(x), 3)} for x in q]
A["agree_by_gap"] = {c: agree_by_gap(c) for c in codes}
# ---------- B. fit ----------
th = {c: {t: float(rank[t][f"{c}_theta"]) for t in by} for c in codes}; se = {c: {t: float(rank[t][f"{c}_se"]) for t in by} for c in codes}
mean = {t: float(rank[t]["mean_theta"]) for t in by}
scores = json.loads((FN / "scores.json").read_text())
ncomp = {t["id"]: t["n"] for t in scores["K"]["tasks"]}
A["comparisons_per_task"] = {"min": min(ncomp.values()), "median": float(np.median(list(ncomp.values()))), "max": max(ncomp.values())}
A["dim_spearman"] = {f"{a}-{b}": round(stats.spearmanr([th[a][t] for t in by], [th[b][t] for t in by])[0], 2) for x, a in enumerate(codes) for b in codes[x + 1:]}
A["dim_spearman_with_mean"] = {c: round(stats.spearmanr([th[c][t] for t in by], [mean[t] for t in by])[0], 2) for c in codes}
# floor: tasks within one median SE of the dimension's minimum, and tasks whose 95% band includes the minimum task's band
A["floor"] = {}
for c in codes:
    v = sorted(th[c].values()); lo = v[0]; mse = float(np.median(list(se[c].values())))
    A["floor"][c] = {"within_1se_of_min": sum(1 for x in v if x < lo + mse), "within_2se_of_min": sum(1 for x in v if x < lo + 2 * mse), "range": [round(lo, 2), round(v[-1], 2)], "median_se": round(mse, 2)}
# in-sample fit: share of decisive judgments the fitted order agrees with
A["fit_agreement"] = {}
for c in codes:
    ok = n = 0
    for k, (i, j) in enumerate(pairs):
        if i not in known or j not in known: continue
        for key, (x, y) in ((f"p{k}", (i, j)), (f"p{k}r", (j, i))):
            v = res.get(key)
            if not v or v[c] not in ("a", "b"): continue
            w, l = (x, y) if v[c] == "a" else (y, x); n += 1; ok += th[c][w] > th[c][l]
    A["fit_agreement"][c] = round(ok / n, 3)
# transitivity: majority outcome per pair, cycles among fully judged triads
A["triads"] = {}
for c in codes:
    outcome = {}
    for k, (i, j) in enumerate(pairs):
        if i not in known or j not in known: continue
        s = 0
        for key, (x, y) in ((f"p{k}", (i, j)), (f"p{k}r", (j, i))):
            v = res.get(key)
            if not v: continue
            if v[c] == "a": s += 1 if x == i else -1
            elif v[c] == "b": s += 1 if y == i else -1
        outcome[(i, j)] = 1 if s > 0 else (-1 if s < 0 else 0)
    def beats(x, y):
        if (x, y) in outcome: return outcome[(x, y)]
        if (y, x) in outcome: return -outcome[(y, x)]
        return None
    adj = defaultdict(set)
    for (i, j) in outcome: adj[i].add(j); adj[j].add(i)
    tri = cyc = strict = 0
    for i in adj:
        for j in adj[i]:
            if j <= i: continue
            for k in adj[i] & adj[j]:
                if k <= j: continue
                a, b, d = beats(i, j), beats(j, k), beats(i, k)
                tri += 1
                if a and b and d:
                    strict += 1
                    # a cycle: i>j>k>i  or i<j<k<i
                    if (a == 1 and b == 1 and d == -1) or (a == -1 and b == -1 and d == 1): cyc += 1
    A["triads"][c] = {"fully_judged": tri, "all_decisive": strict, "cycles": cyc, "cycle_share": round(cyc / strict, 3) if strict else None}
# robustness: forward-only vs reversed-only refits; bootstrap over pairs
def refit(which, seed=None):
    rng = random.Random(seed)
    keys = [k for k, (i, j) in enumerate(pairs) if i in known and j in known]
    if seed is not None: keys = [rng.choice(keys) for _ in keys]
    thetas = {}
    for c in codes:
        comps = []
        for k in keys:
            i, j = pairs[k]
            for key, (x, y) in ((f"p{k}", (i, j)), (f"p{k}r", (j, i))):
                if which == "fwd" and key.endswith("r"): continue
                if which == "rev" and not key.endswith("r"): continue
                v = res.get(key)
                if not v: continue
                if v[c] == "same": comps.append((x, y, .5)); comps.append((y, x, .5))
                elif v[c] in ("a", "b"): w, l = (x, y) if v[c] == "a" else (y, x); comps.append((w, l, 1.0))
        t, _ = bradley_terry(list(by), comps); thetas[c] = dict(zip(list(by), t))
    return {t: sum(thetas[c][t] for c in codes) / 4 for t in by}
ids_ = list(by)
fwd, rev = refit("fwd"), refit("rev")
A["forward_vs_reversed_spearman"] = round(stats.spearmanr([fwd[t] for t in ids_], [rev[t] for t in ids_])[0], 3)
A["forward_vs_full_spearman"] = round(stats.spearmanr([fwd[t] for t in ids_], [mean[t] for t in ids_])[0], 3)
NB = 60; ranks = {t: [] for t in by}
for b in range(NB):
    m = refit("all", seed=1000 + b); order = sorted(ids_, key=lambda t: -m[t])
    for r, t in enumerate(order, 1): ranks[t].append(r)
boot = {t: {"lo": int(np.percentile(v, 5)), "hi": int(np.percentile(v, 95)), "sd": round(float(np.std(v)), 1)} for t, v in ranks.items()}
A["bootstrap"] = {"resamples": NB, "median_rank_sd": round(float(np.median([b["sd"] for b in boot.values()])), 1), "median_90_width": float(np.median([b["hi"] - b["lo"] for b in boot.values()])),
                  "top38_sd": round(float(np.median([boot[t]["sd"] for t in ids_ if int(rank[t]["rank"]) <= 38])), 1), "bottom50_sd": round(float(np.median([boot[t]["sd"] for t in ids_ if int(rank[t]["rank"]) > 104])), 1)}
# within-paper clustering (tasks of one paper are never compared with each other)
papers = defaultdict(list)
for t in by: papers[by[t]["rid"]].append(mean[t])
multi = [v for v in papers.values() if len(v) > 1]
within = float(np.mean([np.var(v, ddof=1) for v in multi])); total = float(np.var(list(mean.values()), ddof=1))
A["within_paper"] = {"papers_with_2plus_tasks": len(multi), "within_var": round(within, 2), "total_var": round(total, 2), "ratio": round(within / total, 2)}
# ---------- C. confounds ----------
L = {t: {"chars": len(card_text(by[t])), "passages": len(by[t]["passages"]), "words": len(card_text(by[t]).split())} for t in by}
A["length"] = {"spearman_words_mean": round(stats.spearmanr([L[t]["words"] for t in ids_], [mean[t] for t in ids_])[0], 2),
               "spearman_passages_mean": round(stats.spearmanr([L[t]["passages"] for t in ids_], [mean[t] for t in ids_])[0], 2),
               "per_dim_words": {c: round(stats.spearmanr([L[t]["words"] for t in ids_], [th[c][t] for t in ids_])[0], 2) for c in codes},
               "words": {"min": min(x["words"] for x in L.values()), "median": float(np.median([x["words"] for x in L.values()])), "max": max(x["words"] for x in L.values())}}
# within pairs: does the longer card win more often than the fitted strengths predict? Every judgment, a "same" as half a win, which
# is how the fit scores it; the share and the prediction are then like for like (until 30 Nov 2026 the share was over the decisive
# judgments only and the prediction over the same, although the fitted probability includes the ties: 49.0% against 48.9%)
longer_wins = n = pred = decisive = 0
for k, (i, j) in enumerate(pairs):
    if i not in known or j not in known or L[i]["words"] == L[j]["words"]: continue
    lo, sh = (i, j) if L[i]["words"] > L[j]["words"] else (j, i)
    for c in codes:
        for key, (x, y) in ((f"p{k}", (i, j)), (f"p{k}r", (j, i))):
            v = res.get(key)
            if not v or v[c] not in ("a", "b", "same"): continue
            n += 1; decisive += v[c] != "same"
            longer_wins += 0.5 if v[c] == "same" else ((x if v[c] == "a" else y) == lo)
            pred += 1 / (1 + np.exp(-(th[c][lo] - th[c][sh])))
A["length"]["longer_card_wins"] = {"share": round(longer_wins / n, 3), "predicted_by_fit": round(pred / n, 3), "judgments": n, "decisive_judgments": decisive}
# labels and entry types
lab = {}; ent = {}
for t in by:
    rid, tid = t.split(":"); x = TT["tasks"].get(f"{rid}|{tid}", {})
    lab[t] = x.get("task_label") or x.get("entry_type") or "unknown"; ent[t] = x.get("entry_type") or "unknown"
names = dict(TT["labels"]) if isinstance(TT["labels"], list) else TT["labels"]
names.update({"bundle": "Bundle of tasks", "general_work": "General work"})
bylab = defaultdict(list)
for t in by: bylab[lab[t]].append(t)
A["by_label"] = sorted([{"label": names.get(k, k), "n": len(v), "median_mean": round(float(np.median([mean[t] for t in v])), 2), "complex": sum(1 for t in v if B[t]["complex"] == "yes"),
                         "median_rank": float(np.median([int(rank[t]["rank"]) for t in v]))} for k, v in bylab.items()], key=lambda d: -d["median_mean"])
# ---------- D. binary vs pairwise ----------
def auc(pos_, neg_):
    return round(stats.mannwhitneyu(pos_, neg_, alternative="greater")[0] / (len(pos_) * len(neg_)), 3)
A["binary"] = {"complex": sum(1 for t in by if B[t]["complex"] == "yes"), "auc_mean": auc([mean[t] for t in by if B[t]["complex"] == "yes"], [mean[t] for t in by if B[t]["complex"] == "no"]),
               "auc_dim": {c: auc([th[c][t] for t in by if B[t]["runs"]["r1"][c] == "yes"], [th[c][t] for t in by if B[t]["runs"]["r1"][c] == "no"]) for c in codes},
               "yes_r1": {c: sum(1 for t in by if B[t]["runs"]["r1"][c] == "yes") for c in codes},
               "runs_agree_dim": {c: sum(1 for t in by if B[t]["runs"]["r1"][c] == B[t]["runs"]["r2"][c]) for c in codes},
               "yes_count_hist": Counter(max(B[t]["yes_count"]) for t in by)}
# a complex-by-rank curve: share complex per block of 20 ranks
order = sorted(ids_, key=lambda t: int(rank[t]["rank"]))
A["binary"]["complex_by_rank_block"] = [{"from": i + 1, "to": min(i + 20, len(order)), "complex": sum(1 for t in order[i:i + 20] if B[t]["complex"] == "yes")} for i in range(0, len(order), 20)]
# ---------- the per-task records ----------
tasks = []
for t in by:
    c = by[t]; b = B[t]; r = rank[t]
    tasks.append({"id": t, "rid": c["rid"], "study": c["study"], "title": c["title"], "name": c["name"], "what": c["description"], "who": c["sample"],
                  "label": names.get(lab[t], lab[t]), "label_code": lab[t], "entry_type": ent[t],
                  "rank": int(r["rank"]), "mean": float(r["mean_theta"]), **{f"{d}": float(r[f"{d}_theta"]) for d in codes}, **{f"{d}_se": float(r[f"{d}_se"]) for d in codes},
                  "n": ncomp[t], "rank_lo": boot[t]["lo"], "rank_hi": boot[t]["hi"],
                  "complex": b["complex"], "yes": b["yes_count"], "confidence": b["confidence"],
                  "runs": {rk: {**{d: rv[d] for d in codes}, **{f"{d}_why": rv[f"{d}_why"] for d in codes}, "reason": rv["reason"], "confidence": rv["confidence"]} for rk, rv in b["runs"].items()},
                  "words": L[t]["words"], "passages": [{"text": p["text"], "page": p["page"]} for p in c["passages"]]})
tasks.sort(key=lambda x: x["rank"])
out["tasks"] = tasks; out["dims"] = [{"code": c, "title": titles[c]} for c in codes]; out["agreement"] = {c: scores[c]["position_agreement"] for c in codes}
(S / "cx_overview.json").write_text(json.dumps(out, ensure_ascii=False, indent=0), encoding="utf-8")
print(json.dumps(A, indent=1, ensure_ascii=False, default=str))
print("\nTOP 12"); [print(f"{x['rank']:>3} {x['mean']:+.2f} [{x['rank_lo']}-{x['rank_hi']}] {x['complex']:>3} {x['label'][:22]:<22} {x['study'][:26]:<26} {x['name'][:60]}") for x in tasks[:12]]
print("BOTTOM 12"); [print(f"{x['rank']:>3} {x['mean']:+.2f} [{x['rank_lo']}-{x['rank_hi']}] {x['complex']:>3} {x['label'][:22]:<22} {x['study'][:26]:<26} {x['name'][:60]}") for x in tasks[-12:]]
