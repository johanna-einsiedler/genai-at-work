"""Task complexity against who gained more (the user, 28 Nov 2026): the dashboard's expertise comparisons (js/calc/who-benefits.js skillComparisons, exported by js/charts/who-benefits.js as root.__units,
read headlessly from the page through root.__units: one per study and kind of outcome, the less and the more experienced
subgroup's gains and the verdict) joined with the pairwise complexity positions. Takes a directory holding expertise_units.json
(team_notes/figures/cx_expertise_units_raw.json is the 28 Nov 2026 dump) and writes cx_expertise.png and cx_expertise_units.csv there.

    python3 scripts/analysis/cx_expertise.py DIR
"""
import json, csv, re, unicodedata, sys
import numpy as np
import matplotlib; matplotlib.use("Agg")
import matplotlib.pyplot as plt
from scipy import stats
S = sys.argv[1]; ROOT = "/Users/einsie0004/Documents/research/49_AI_review"
norm = lambda t: re.sub(r"[^a-z0-9 ]+", " ", unicodedata.normalize("NFKD", str(t or "")).encode("ascii", "ignore").decode().lower()).strip()
rid_of = {norm(json.loads(l)["title"]): json.loads(l)["record_id"] for l in open(f"{ROOT}/data/abstracts/pool.jsonl")}
rel = json.load(open(f"{ROOT}/dashboard/data/config.json"))["release"]
cx = {(t["rid"], t["task"]): t for t in json.load(open(f"{ROOT}/dashboard/data/{rel}/complexity.json"))["tasks"]}
binary = {r["id"]: r for r in csv.DictReader(open(f"{ROOT}/labeling/complexity/binary_neon_20261127/labels.csv"))}
units = json.load(open(f"{S}/expertise_units.json"))
rows = []
for u in units:
    rid = rid_of.get(norm(u["title"]))
    c = cx.get((rid, u["task"])) if rid else None
    if not c:
        # the unit's task may not be in the fit (not a task, dropped paper): try any task of the paper
        c = next((v for (r, t), v in cx.items() if r == rid), None) if rid else None
        if c: u["task_note"] = f"paper's task {c['task']} used (unit task {u['task']})"
    if not c:
        print("no complexity:", u["study"], u["task"], u["measure"]); continue
    b = binary.get(f"{rid}:{c['task']}", {})
    rows.append({**u, "rid": rid, "cx_task": c["task"], "cx_name": c["name"], "mean": c["mean"], "rank": c["rank"], "K": c["K"], "G": c["G"], "I": c["I"], "R": c["R"], "complex": b.get("complex", "")})
print(f"{len(rows)} of {len(units)} units joined")
with open(f"{S}/cx_expertise_units.csv", "w", newline="") as f:
    w = csv.DictWriter(f, fieldnames=["study", "rid", "cx_task", "cx_name", "measure", "kind", "source", "lowLabel", "highLabel", "lowV", "highV", "sameUnit", "bothPct", "verdict", "rel", "detail", "mean", "rank", "complex", "K", "G", "I", "R"], extrasaction="ignore"); w.writeheader(); w.writerows(rows)
COL = {"equalizing": "#1f77b4", "experts": "#d62728", "null": "#8c8c8c", "unclear": "#8c8c8c"}
NAME = {"equalizing": "less experienced gained more", "experts": "more experienced gained more", "null": "no clear difference", "unclear": "not comparable"}
fig, (ax1, ax2) = plt.subplots(2, 1, figsize=(11, 10), gridspec_kw={"height_ratios": [1.2, 1]})
# panel 1: paired units in one unit: the gap (less experienced gain − more experienced gain) relative to the larger of the two
paired = sorted([r for r in rows if r["source"] == "paired" and r.get("sameUnit") and r.get("rel") is not None], key=lambda r: r["mean"])
for i, r in enumerate(paired):
    x, y = r["mean"], r["rel"]
    ax1.scatter([x], [y], s=60, color=COL[r["verdict"]], zorder=3, edgecolor="white", lw=.6)
    dy = 8 if i % 2 == 0 else -11
    ax1.annotate(r["study"].replace(" et al.", ""), (x, y), xytext=(0, dy), textcoords="offset points", fontsize=6.8, color="#444", ha="center")
ax1.axhline(0, color="#999", lw=1); ax1.set_ylim(-2.2, 2.2)
ax1.set_xlabel("Task complexity (mean pairwise position; higher = more complex)")
ax1.set_ylabel("Gap in the gain from the AI\n(less experienced − more experienced) ÷ the larger of the two")
ax1.set_title(f"Who gained more, by task complexity: {len(paired)} paired subgroup comparisons (one per study and kind of outcome)", loc="left", fontsize=12)
ax1.text(0.01, 0.97, "above 0: the less experienced gained more", transform=ax1.transAxes, fontsize=8.5, color="#444", va="top")
ax1.text(0.01, 0.03, "below 0: the more experienced gained more", transform=ax1.transAxes, fontsize=8.5, color="#444", va="bottom")
for v in ("equalizing", "experts", "null"):
    ax1.scatter([], [], color=COL[v], label=NAME[v])
ax1.legend(loc="upper right", frameon=False, fontsize=9); ax1.grid(True, color="#eee"); ax1.set_axisbelow(True)
# panel 2: every unit, verdict on y, complexity on x; interactions hollow
ylev = {"equalizing": 2, "null": 1, "unclear": 1, "experts": 0}
rng = np.random.default_rng(3)
for r in rows:
    y = ylev[r["verdict"]] + rng.uniform(-.22, .22); x = r["mean"]
    if r["source"] == "paired": ax2.scatter([x], [y], s=46, color=COL[r["verdict"]], edgecolor="white", lw=.6, zorder=3)
    else: ax2.scatter([x], [y], s=46, facecolor="white", edgecolor=COL[r["verdict"]], lw=1.5, zorder=3)
ax2.set_yticks([0, 1, 2]); ax2.set_yticklabels(["more experienced\ngained more", "no clear difference", "less experienced\ngained more"])
ax2.set_xlabel("Task complexity (mean pairwise position)"); ax2.grid(True, color="#eee"); ax2.set_axisbelow(True)
ax2.set_title(f"All {len(rows)} comparisons (filled = paired subgroup estimates, hollow = interaction or contrast terms)", loc="left", fontsize=12)
for v in ("equalizing", "experts", "null"):
    xs = [r["mean"] for r in rows if r["verdict"] == v]
    if xs: ax2.text(max(x["mean"] for x in rows) + .15, ylev[v], f"n = {len(xs)}\nmedian {np.median(xs):+.2f}", fontsize=8.5, color="#444", va="center")
ax2.set_xlim(min(r["mean"] for r in rows) - .3, max(r["mean"] for r in rows) + .9)
fig.tight_layout(); fig.savefig(f"{S}/cx_expertise.png", dpi=170); print("->", f"{S}/cx_expertise.png")
# a summary
for v in ("equalizing", "null", "experts"):
    xs = [r["mean"] for r in rows if r["verdict"] == v]; print(f"  {NAME[v]:<32} n={len(xs):>2} median complexity {np.median(xs):+.2f}  complex (binary) {sum(1 for r in rows if r['verdict'] == v and r['complex'] == 'yes')}")
eq = [r for r in rows if r["verdict"] in ("equalizing", "experts")]
print("  Mann-Whitney test, complexity of 'less experienced gained more' against 'more experienced gained more', p:", round(stats.mannwhitneyu([r['mean'] for r in eq if r['verdict']=='equalizing'], [r['mean'] for r in eq if r['verdict']=='experts'])[1], 3))
