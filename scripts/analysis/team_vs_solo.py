"""Does the human+AI team beat each solo condition? (the user, 28 Nov 2026)

For the papers of the analysis that have an arm in which the AI worked alone (taxonomy.ai_alone_arm), one point per outcome:
x = Hedges' g of the team against people without the AI, y = Hedges' g of the team against the AI alone, coloured by which
solo condition was stronger (g of the AI alone against people). g comes, in this order, from (1) both arms' means, SDs and n,
(2) a reported standardised difference, (3) a mean difference or regression coefficient with a standard error or confidence
interval and both arms' sizes, read as g = difference / (SE · sqrt(n1 n2 / (n1 + n2))) — approximate, a coefficient's SE is
conditional on the controls. A missing team-against-AI contrast is derived as g(team vs people) − g(AI vs people) when both
stand against the same reference arm. Signs are turned so that positive = better. Writes team_notes/figures/team_vs_solo.png
and team_vs_solo_inventory.csv (what each paper offers).

    python3 -m scripts.analysis.team_vs_solo
"""
import csv, json, math, sys
from collections import defaultdict
from pathlib import Path
from ..extraction.taxonomy import ai_alone_arm
from ..extraction.route import noai_reference
from ..extraction.checks import value_of as V
from ..extraction.merge import hedges_g, norm_s
from ..extraction.pairwise_round import study_names
from ..paths import ROOT

OUT = ROOT / "team_notes" / "figures"
num = lambda x: (float(V(x)) if isinstance(V(x), (int, float)) and not isinstance(V(x), bool) else None)
key = lambda r: (norm_s(str(V(r.get("measure")) or "")), norm_s(str(V(r.get("subgroup")) or "full sample")), norm_s(str(V(r.get("horizon")) or "")))


def analysis_ids():
    ids = [l.split("#")[0].strip() for l in (ROOT / "labeling/complexity/pairwise/full_neon/ids.txt").read_text().splitlines() if l.split("#")[0].strip()]
    cfg = json.loads((ROOT / "dashboard/data/config.json").read_text())
    dropped = set(json.load(open(ROOT / "dashboard/data" / cfg["release"] / "exclusions.json"))["dropped"])
    return [r for r in ids if r not in dropped]


def g_of(row, base, n_of):
    """(g, how) for a contrast row against its reference arm's base row; None when nothing standardises it."""
    sign = -1 if V(row.get("direction")) == "down" else 1
    if V(row.get("direction")) == "neutral":
        return None
    a, v = V(row.get("arm")), V(row.get("vs_arm"))
    n1, n2 = num(row.get("n")) or n_of.get(a), (num(base.get("n")) if base else None) or n_of.get(v)
    if base:
        out = hedges_g(num(row.get("mean")), num(base.get("mean")), num(row.get("sd")), num(base.get("sd")), n1, n2)
        if out:
            return sign * out[0], "arm statistics"
    et, ev = V(row.get("effect_type")), num(row.get("effect_value"))
    if et == "standardized_difference" and ev is not None:
        return sign * ev, "reported d"
    if et in ("mean_difference", "regression_coefficient") and ev is not None and n1 and n2:
        se = num(row.get("se"))
        lo, hi = num(row.get("ci_low")), num(row.get("ci_high"))
        if se is None and lo is not None and hi is not None:
            se = (hi - lo) / (2 * 1.959964)
        if se:
            sp = se * math.sqrt(n1 * n2 / (n1 + n2))
            return sign * ev / sp, f"{'coefficient' if et == 'regression_coefficient' else 'difference'} ÷ SD from its SE"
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
        A = {k for k, a in arms.items() if ai_alone_arm(a)}
        if not A:
            continue
        H = {k for k, a in arms.items() if noai_reference(a)}
        T = {k for k, a in arms.items() if k not in A | H and V(a.get("ai_role")) not in (None, "none")}
        n_of = {k: num(a.get("n_arm")) for k, a in arms.items()}
        inv = {"record": rid, "study": names.get(rid, rid), "ai_alone_arms": " ".join(sorted(A)), "human_arms": " ".join(sorted(H)), "team_arms": " ".join(sorted(T)),
               "rows_with_ai_arm": 0, "team_vs_ai_rows": 0, "ai_vs_human_rows": 0, "g_team_vs_people": 0, "g_ai_vs_people": 0, "g_team_vs_ai": 0, "points": 0, "why_not": ""}
        for t in rec["tasks"]:
            rows = t.get("results") or []
            base = {}; byk = defaultdict(dict)
            for r in rows:
                if V(r.get("vs_arm")) is None:
                    base.setdefault((V(r.get("arm")), key(r)), r)
                else:
                    byk[key(r)].setdefault((V(r.get("arm")), V(r.get("vs_arm"))), r)
            for k, d in byk.items():
                inv["rows_with_ai_arm"] += sum(1 for (a, v) in d if a in A or v in A)
                inv["team_vs_ai_rows"] += sum(1 for (a, v) in d if a in T and v in A)
                inv["ai_vs_human_rows"] += sum(1 for (a, v) in d if a in A and v in H)
                for (a, v), r in d.items():                       # what standardises, contrast by contrast
                    g = g_of(r, base.get((v, k)), n_of)
                    if g and a in T and v in H: inv["g_team_vs_people"] += 1
                    if g and a in A and v in H: inv["g_ai_vs_people"] += 1
                    if g and a in T and v in A: inv["g_team_vs_ai"] += 1
                for tm in T:
                    for h in H:
                        r_th = d.get((tm, h))
                        if not r_th:
                            continue
                        g_th = g_of(r_th, base.get((h, k)), n_of)
                        if not g_th:
                            continue
                        # the AI against the same people
                        g_ah = None
                        for ai in A:
                            r_ah = d.get((ai, h))
                            if r_ah:
                                g_ah = g_of(r_ah, base.get((h, k)), n_of)
                        # the team against the AI: a direct row, else derived
                        g_ta, how_ta = None, ""
                        for ai in A:
                            r_ta = d.get((tm, ai))
                            if r_ta:
                                x = g_of(r_ta, base.get((ai, k)), n_of)
                                if x:
                                    g_ta, how_ta = x[0], x[1]
                        if g_ta is None and g_ah:
                            g_ta, how_ta = g_th[0] - g_ah[0], "derived: g(team vs people) − g(AI vs people)"
                        if g_ta is None:
                            continue
                        if g_ah is None:
                            g_ah = (g_th[0] - g_ta, "derived")
                        points.append({"record": rid, "study": names.get(rid, rid), "task": t["task_id"], "measure": k[0], "subgroup": k[1], "horizon": k[2],
                                       "team": tm, "human": h, "ai": " ".join(sorted(A)), "g_team_vs_human": round(g_th[0], 3), "g_team_vs_ai": round(g_ta, 3),
                                       "g_ai_vs_human": round(g_ah[0], 3), "how_x": g_th[1], "how_y": how_ta, "stronger_solo": "AI" if g_ah[0] > 0 else "human"})
                        inv["points"] += 1
        if inv["points"] == 0:
            if inv["team_vs_ai_rows"] == 0 and inv["ai_vs_human_rows"] == 0:
                inv["why_not"] = "no row puts the AI arm against people or the team"
            else:
                missing = [n for n, c in (("team vs people", inv["g_team_vs_people"]), ("AI vs people", inv["g_ai_vs_people"]), ("team vs AI", inv["g_team_vs_ai"])) if c == 0]
                inv["why_not"] = "nothing standardises (no SD, SE or arm size) for: " + ", ".join(missing) + ("; the contrasts that do are on different outcomes" if len(missing) < 2 else "")
        inventory.append(inv)
    return points, inventory


def draw(points, path):
    import matplotlib
    matplotlib.use("Agg")
    import matplotlib.pyplot as plt
    import numpy as np
    fig, ax = plt.subplots(figsize=(9, 8))
    col = {"AI": "#2c6fb3", "human": "#d9644a"}
    xs = np.array([p["g_team_vs_human"] for p in points]); ys = np.array([p["g_team_vs_ai"] for p in points])
    if len(points) >= 10:
        lo = np.percentile(np.r_[xs, ys], 1); hi = np.percentile(np.r_[xs, ys], 99)
        xs, ys = np.clip(xs, lo, hi), np.clip(ys, lo, hi)
    ax.axhline(0, color="#999", lw=1); ax.axvline(0, color="#999", lw=1)
    for grp, name in (("AI", "AI stronger solo"), ("human", "Human stronger solo")):
        m = np.array([p["stronger_solo"] == grp for p in points])
        if not m.any():
            continue
        ax.scatter(xs[m], ys[m], s=42, color=col[grp], alpha=.75, edgecolor="white", lw=.6, label=f"{name} (n = {m.sum()})")
        if m.sum() >= 3:
            b, a = np.polyfit(xs[m], ys[m], 1); xx = np.linspace(xs[m].min(), xs[m].max(), 20)
            ax.plot(xx, a + b * xx, ls="--", color=col[grp], lw=1.6)
    if len(points) <= 30:
        for p, x, y in zip(points, xs, ys):
            ax.annotate(f"{p['study']} · {p['measure'][:28]}", (x, y), xytext=(5, 4), textcoords="offset points", fontsize=7.5, color="#444")
    ax.set_xlabel("Team advantage over people without the AI (Hedges' g)\n… team worse   |   team better …", fontsize=12)
    ax.set_ylabel("Team advantage over the AI alone (Hedges' g)\n… team worse   |   team better …", fontsize=12)
    ax.set_title("Does the human+AI team outperform each solo condition?", loc="left", fontsize=15, pad=46)
    ax.text(0, 1.1, "x: how much better (or worse) the team performs than people without the AI; y: than the AI alone.\n"
            "Standardised units (Hedges' g); 0 = no difference, 1 = one SD better. Dashed lines: group linear fits (3+ points).\n"
            f"Our records, {len(points)} outcomes of {len({p['record'] for p in points})} papers with an AI-alone arm; approximations flagged in the inventory.",
            transform=ax.transAxes, fontsize=9.5, color="#555", va="bottom")
    for s, (x, y, ha) in {"Strong synergy": (.97, .97, "right"), "Negative synergy": (.03, .03, "left"), "H+AI beats AI\npeople beat H+AI": (.03, .97, "left"), "H+AI beats people\nAI beats H+AI": (.97, .03, "right")}.items():
        ax.text(x, y, s, transform=ax.transAxes, fontsize=9, style="italic", color="#666", ha=ha, va="top" if y > .5 else "bottom")
    ax.legend(loc="upper center", bbox_to_anchor=(.5, 1.02), ncol=2, frameon=False, fontsize=10)
    ax.grid(True, color="#eee"); ax.set_axisbelow(True)
    for sp in ("top", "right"): ax.spines[sp].set_visible(False)
    fig.tight_layout(); fig.savefig(path, dpi=180); plt.close(fig)


def main():
    points, inventory = collect()
    OUT.mkdir(parents=True, exist_ok=True)
    with (OUT / "team_vs_solo_inventory.csv").open("w", newline="") as f:
        w = csv.DictWriter(f, fieldnames=list(inventory[0].keys())); w.writeheader(); w.writerows(inventory)
    with (OUT / "team_vs_solo_points.csv").open("w", newline="") as f:
        if points:
            w = csv.DictWriter(f, fieldnames=list(points[0].keys())); w.writeheader(); w.writerows(points)
    print(f"{len(inventory)} papers of the analysis with an AI-alone arm; {len(points)} outcomes placed")
    for i in inventory:
        print(f"  {i['study'][:34]:<34} AI {i['ai_alone_arms']:<9} rows with the AI arm {i['rows_with_ai_arm']:>2} (team vs AI {i['team_vs_ai_rows']}, AI vs people {i['ai_vs_human_rows']}) · g: team-people {i['g_team_vs_people']}, AI-people {i['g_ai_vs_people']}, team-AI {i['g_team_vs_ai']} · points {i['points']}  {i['why_not']}")
    for p in points:
        print(f"  {p['study'][:28]:<28} {p['measure'][:36]:<36} x={p['g_team_vs_human']:+.2f} ({p['how_x']}) y={p['g_team_vs_ai']:+.2f} ({p['how_y']}) solo stronger: {p['stronger_solo']}")
    if points:
        draw(points, OUT / "team_vs_solo.png"); print("->", OUT / "team_vs_solo.png")
    return 0


if __name__ == "__main__":
    sys.exit(main())
