"""Does the human+AI team beat each solo condition? (the user, 28 Nov 2026)

For the papers of the analysis with an arm in which the AI worked alone (taxonomy.ai_alone_arm), one point per outcome and
team arm: x = Hedges' g of the team against people without the AI, y = g of the team against the AI alone, coloured by which
solo condition was stronger (g of the AI alone against people). The statistics come from the targeted pass
scripts/extraction/arm_stats.py (labeling/ai_alone/stats/<rid>.json: every arm's n, mean, SD per outcome and the reported
contrasts, quotes checked against the page). Per outcome one scale (a pooled SD) is set, in this order: the human arms' SDs;
a contrast's SE or CI with both arms' sizes (sp = SE · sqrt(n1 n2 / (n1 + n2)); a coefficient's SE is conditional on its
controls, so this overstates g a little); a reported d between two arms whose means are known; coefficients already in SD
units count as g. g between two arms is then the difference of means over that scale (with Hedges' small-sample factor
where sizes are known), or a reported d. An AI-alone arm with a single run has no SD and is read as a fixed benchmark on
the human arms' scale. Signs are turned so that positive = better. Writes team_notes/figures/team_vs_solo.png,
team_vs_solo_points.csv (every point with how each g was obtained) and team_vs_solo_inventory.csv (what each paper offers).

    python3 -m scripts.analysis.team_vs_solo
"""
import csv, json, math, re, sys
from collections import defaultdict
from pathlib import Path
from ..extraction.taxonomy import ai_alone_arm
from ..extraction.route import noai_reference
from ..extraction.checks import value_of as V
from ..extraction.pairwise_round import study_names
from ..paths import ROOT

OUT = ROOT / "team_notes" / "figures"
STATS = ROOT / "labeling" / "ai_alone" / "stats"
TIME = re.compile(r"\btime\b|minutes|seconds|duration|speed", re.I)
num = lambda x: (float(V(x)) if isinstance(V(x), (int, float)) and not isinstance(V(x), bool) else None)


def analysis_ids():
    ids = [l.split("#")[0].strip() for l in (ROOT / "labeling/complexity/pairwise/full_neon/ids.txt").read_text().splitlines() if l.split("#")[0].strip()]
    cfg = json.loads((ROOT / "dashboard/data/config.json").read_text())
    dropped = set(json.load(open(ROOT / "dashboard/data" / cfg["release"] / "exclusions.json"))["dropped"])
    return [r for r in ids if r not in dropped]


def J(n1, n2):
    return 1 - 3 / (4 * (n1 + n2) - 9) if n1 and n2 and n1 + n2 > 2 else 1.0


def se_of(c):
    se = c.get("se")
    if se is None and c.get("ci_low") is not None and c.get("ci_high") is not None:
        se = (c["ci_high"] - c["ci_low"]) / (2 * 1.959964)
    return se


class Outcome:
    def __init__(self, rid, o, arms, n_arm, kinds):
        self.rid, self.o, self.kinds = rid, o, kinds
        self.cells = {}
        for c in o["cells"]:
            if c["arm_id"] not in kinds:
                continue
            n = c.get("n") or n_arm.get(c["arm_id"])
            sd = c.get("sd")
            if sd is None and c.get("se") is not None and n:
                sd = c["se"] * math.sqrt(n)
            self.cells[c["arm_id"]] = {"n": n, "mean": c.get("mean"), "sd": sd, "single": c.get("n") == 1}
        self.contrasts = [c for c in o["contrasts"] if c["arm_id"] in kinds and c["vs_arm_id"] in kinds]
        self.sign = -1 if o["direction"] == "down" else 1
        self.in_sd = str(o.get("measure_unit") or "").strip().lower() in ("sd", "sds", "sd units", "standard deviations")
        self.sp, self.sp_how = self.scale(n_arm)

    def scale(self, n_arm):
        # 1. the human arms' SDs, pooled
        hs = [c for k, c in self.cells.items() if self.kinds[k] in ("H", "T") and c["sd"] and c["n"] and c["n"] > 1]
        if hs:
            df = sum(c["n"] - 1 for c in hs)
            return math.sqrt(sum((c["n"] - 1) * c["sd"] ** 2 for c in hs) / df), "the human arms' SDs"
        # 2. a contrast's SE with both sizes (mean differences first, people-against-people first)
        order = lambda c: (c["effect_type"] != "mean_difference", "A" in (self.kinds[c["arm_id"]], self.kinds[c["vs_arm_id"]]))
        for c in sorted(self.contrasts, key=order):
            if c["effect_type"] not in ("mean_difference", "regression_coefficient"):
                continue
            se = se_of(c); n1 = (self.cells.get(c["arm_id"]) or {}).get("n") or n_arm.get(c["arm_id"]); n2 = (self.cells.get(c["vs_arm_id"]) or {}).get("n") or n_arm.get(c["vs_arm_id"])
            if se and n1 and n2:
                return se * math.sqrt(n1 * n2 / (n1 + n2)), f"the SE of a {'difference' if c['effect_type'] == 'mean_difference' else 'coefficient'} and both sizes"
        # 3. a reported d between two arms with known means
        for c in self.contrasts:
            if c["effect_type"] == "standardized_difference" and c.get("effect"):
                a, b = self.cells.get(c["arm_id"]), self.cells.get(c["vs_arm_id"])
                if a and b and a["mean"] is not None and b["mean"] is not None and a["mean"] != b["mean"]:
                    return abs(a["mean"] - b["mean"]) / abs(c["effect"]), "a reported d and the two means"
        return None, None

    def g(self, a, b):
        """g of arm a against arm b (positive = a better), with how; None when nothing gives it."""
        ca, cb = self.cells.get(a), self.cells.get(b)
        if ca and cb and ca["mean"] is not None and cb["mean"] is not None and self.sp:
            j = J(ca["n"], cb["n"]) if not (ca["single"] or cb["single"]) else 1.0
            how = f"means ÷ {self.sp_how}" + (" (the AI alone as a single-run benchmark)" if ca["single"] or cb["single"] else "")
            return self.sign * j * (ca["mean"] - cb["mean"]) / self.sp, how
        for c in self.contrasts:
            pair = (c["arm_id"], c["vs_arm_id"])
            if pair not in ((a, b), (b, a)) or c.get("effect") is None:
                continue
            s = 1 if pair == (a, b) else -1
            if c["effect_type"] == "standardized_difference":
                return self.sign * s * c["effect"], "a reported d"
            if c["effect_type"] in ("mean_difference", "regression_coefficient"):
                if self.in_sd:
                    return self.sign * s * c["effect"], "a coefficient in SD units"
                if self.sp:
                    return self.sign * s * c["effect"] / self.sp, f"a {'difference' if c['effect_type'] == 'mean_difference' else 'coefficient'} ÷ {self.sp_how}"
        return None


def collect():
    names = study_names(); points, inventory = [], []
    for rid in analysis_ids():
        f = ROOT / "labeling/split" / rid / "record.json"
        if not f.exists():
            continue
        rec = json.load(open(f)); rec = rec.get("record", rec)
        arms = {}
        for t in rec["tasks"]:
            for a in t.get("arms") or []:
                arms.setdefault(V(a.get("arm_id")), a)
        kinds = {k: ("A" if ai_alone_arm(a) else "H" if noai_reference(a) else "T" if V(a.get("ai_role")) not in (None, "none") else "?") for k, a in arms.items()}
        if "A" not in kinds.values():
            continue
        n_arm = {k: num(a.get("n_arm")) for k, a in arms.items()}
        # which AI-alone arm goes with which reference arm: a row or contrast that puts them side by side
        a_of_h = {}; th_pairs = set()
        for t in rec["tasks"]:
            for r in t.get("results") or []:
                x, y = V(r.get("arm")), V(r.get("vs_arm"))
                if kinds.get(x) == "A" and kinds.get(y) == "H": a_of_h.setdefault(y, x)
                if kinds.get(x) == "H" and kinds.get(y) == "A": a_of_h.setdefault(x, y)
                if kinds.get(x) == "T" and kinds.get(y) == "H": th_pairs.add((x, y))
                if kinds.get(x) == "H" and kinds.get(y) == "T": th_pairs.add((y, x))
        sf = STATS / f"{rid}.json"
        inv = {"record": rid, "study": names.get(rid, rid), "ai_alone_arms": " ".join(k for k, v in kinds.items() if v == "A"), "stats_pass": sf.exists(),
               "outcomes_with_ai_arm": 0, "scale_set": 0, "points": 0, "why_not": ""}
        if not sf.exists():
            inv["why_not"] = "no targeted pass"; inventory.append(inv); continue
        st = json.load(open(sf))
        reasons = set()
        if not st["outcomes"]:
            inv["why_not"] = st.get("notes", "")[:160]
        for o in st["outcomes"]:
            oc = Outcome(rid, o, arms, n_arm, kinds)
            if not any(kinds.get(k) == "A" for k in list(oc.cells) + [c["arm_id"] for c in oc.contrasts] + [c["vs_arm_id"] for c in oc.contrasts]):
                continue
            inv["outcomes_with_ai_arm"] += 1
            if o["direction"] == "neutral":
                reasons.add("a neutral measure (no better side)"); continue
            if oc.sp or oc.in_sd or any(c["effect_type"] == "standardized_difference" for c in oc.contrasts):
                inv["scale_set"] += 1
            else:
                reasons.add("no scale: no SD, no SE with sizes, no d"); continue
            for c_a in oc.contrasts:
                x, y = c_a["arm_id"], c_a["vs_arm_id"]
                if {kinds[x], kinds[y]} == {"A", "H"}: a_of_h.setdefault(x if kinds[x] == "H" else y, y if kinds[x] == "H" else x)
                if {kinds[x], kinds[y]} == {"T", "H"}: th_pairs.add((x, y) if kinds[x] == "T" else (y, x))
            if TIME.search(o["measure"]):
                reasons.add("a time outcome (left out: the AI alone's time is on another scale)"); continue
            As = [k for k, v in kinds.items() if v == "A"]
            for tm in [k for k, v in kinds.items() if v == "T"]:
                for h in [k for k, v in kinds.items() if v == "H"]:
                    if (tm, h) not in th_pairs:          # only the pairs the paper itself contrasts
                        continue
                    g_th = oc.g(tm, h)
                    if not g_th:
                        continue
                    cands = [a_of_h[h]] if h in a_of_h else As
                    for ai in cands:
                        g_ta = oc.g(tm, ai); g_ah = oc.g(ai, h)
                        if g_ta is None and g_ah is not None:
                            g_ta = (g_th[0] - g_ah[0], "g(team vs people) − g(AI vs people)")
                        if g_ta is None:
                            reasons.add("no team-vs-AI contrast and no AI-vs-people contrast"); continue
                        if g_ah is None:
                            g_ah = (g_th[0] - g_ta[0], "derived")
                        points.append({"record": rid, "study": names.get(rid, rid), "task": o["task_id"], "measure": o["measure"], "unit": o.get("measure_unit", ""), "subgroup": o["subgroup"], "horizon": o["horizon"],
                                       "team": tm, "human": h, "ai": ai, "g_team_vs_human": round(g_th[0], 3), "g_team_vs_ai": round(g_ta[0], 3), "g_ai_vs_human": round(g_ah[0], 3),
                                       "how_x": g_th[1], "how_y": g_ta[1], "stronger_solo": "AI" if g_ah[0] > 0 else "human", "note": "several AI arms, all paired" if len(cands) > 1 else ""})
                        inv["points"] += 1
        if inv["points"] == 0 and not inv["why_not"]:
            inv["why_not"] = "; ".join(sorted(reasons)) or "no team arm against people on an outcome the AI arm has"
        inventory.append(inv)
    return points, inventory


def draw(points, path):
    import matplotlib
    matplotlib.use("Agg")
    import matplotlib.pyplot as plt
    import numpy as np
    fig, ax = plt.subplots(figsize=(10, 9.2))
    fig.subplots_adjust(top=0.80, bottom=0.11, left=0.11, right=0.97)
    col = {"AI": "#2c6fb3", "human": "#d9644a"}
    xs = np.array([p["g_team_vs_human"] for p in points]); ys = np.array([p["g_team_vs_ai"] for p in points])
    ax.axhline(0, color="#999", lw=1); ax.axvline(0, color="#999", lw=1)
    for grp, name in (("AI", "AI stronger solo"), ("human", "Human stronger solo")):
        m = np.array([p["stronger_solo"] == grp for p in points])
        if not m.any():
            continue
        ax.scatter(xs[m], ys[m], s=46, color=col[grp], alpha=.8, edgecolor="white", lw=.6, label=f"{name} (n = {m.sum()})", zorder=3)
        if m.sum() >= 3:
            b, a = np.polyfit(xs[m], ys[m], 1); xx = np.linspace(xs[m].min(), xs[m].max(), 20)
            ax.plot(xx, a + b * xx, ls="--", color=col[grp], lw=1.5)
    short = lambda p: f"{p['study'].split(' (')[0].replace(' et al.', '').replace(' and ', ' & ')} · {p['measure'][:22]}" + (f" ({p['team']})" if sum(1 for q in points if q['record'] == p['record'] and q['measure'] == p['measure']) > 1 else "")
    for i, (p, x, y) in enumerate(zip(points, xs, ys)):
        ax.annotate(short(p), (x, y), xytext=(5, 4 if i % 2 else -9), textcoords="offset points", fontsize=6.3, color="#555")
    ax.set_xlabel("Team advantage over people without the AI (Hedges' g)\n… team worse   |   team better …", fontsize=11)
    ax.set_ylabel("Team advantage over the AI alone (Hedges' g)\n… team worse   |   team better …", fontsize=11)
    npap = len({p["record"] for p in points})
    fig.text(0.11, 0.955, "Does the human+AI team outperform each solo condition?", fontsize=15, ha="left", va="top")
    fig.text(0.11, 0.915, "x: how much better (or worse) the team performs than people without the AI; y: than the AI alone.\n"
             f"Standardised units (Hedges' g); 0 = no difference. Dashed lines: group linear fits (3 or more points).\n"
             f"{len(points)} outcome × team-arm points of {npap} papers with an AI-alone arm in our set, from the targeted extraction of 28 Nov 2026;\n"
             "the scale of an outcome is approximate where the paper prints no SDs (how each g was obtained: team_vs_solo_points.csv).",
             fontsize=9, color="#555", ha="left", va="top", linespacing=1.4)
    ax.legend(loc="lower center", bbox_to_anchor=(.5, 1.0), ncol=2, frameon=False, fontsize=10)
    for s_, (x, y, ha, va) in {"Strong synergy": (.98, .98, "right", "top"), "Negative synergy": (.02, .02, "left", "bottom"), "H+AI beats AI, people beat H+AI": (.02, .98, "left", "top"), "H+AI beats people, AI beats H+AI": (.98, .02, "right", "bottom")}.items():
        ax.text(x, y, s_, transform=ax.transAxes, fontsize=8.5, style="italic", color="#888", ha=ha, va=va)
    ax.margins(x=.12, y=.08)
    ax.grid(True, color="#eee"); ax.set_axisbelow(True)
    for sp in ("top", "right"): ax.spines[sp].set_visible(False)
    fig.savefig(path, dpi=180); plt.close(fig)


def main():
    points, inventory = collect()
    OUT.mkdir(parents=True, exist_ok=True)
    with (OUT / "team_vs_solo_inventory.csv").open("w", newline="") as f:
        w = csv.DictWriter(f, fieldnames=list(inventory[0].keys())); w.writeheader(); w.writerows(inventory)
    with (OUT / "team_vs_solo_points.csv").open("w", newline="") as f:
        if points:
            w = csv.DictWriter(f, fieldnames=list(points[0].keys())); w.writeheader(); w.writerows(points)
    print(f"{len(inventory)} papers of the analysis with an AI-alone arm; {len(points)} points of {len({p['record'] for p in points})} papers")
    for i in inventory:
        print(f"  {i['study'][:34]:<34} outcomes with the AI arm {i['outcomes_with_ai_arm']:>2} · scale set {i['scale_set']:>2} · points {i['points']:>2}  {i['why_not'][:120]}")
    for p in points:
        print(f"  {p['study'][:26]:<26} {p['team']:<3} {p['measure'][:30]:<30} x={p['g_team_vs_human']:+.2f} y={p['g_team_vs_ai']:+.2f} AI-vs-people={p['g_ai_vs_human']:+.2f} | x: {p['how_x']} | y: {p['how_y']}")
    if points:
        draw(points, OUT / "team_vs_solo.png"); print("->", OUT / "team_vs_solo.png")
    return 0


if __name__ == "__main__":
    sys.exit(main())
