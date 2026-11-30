#!/usr/bin/env python3
"""Static pilot figures on expertise and on the three-way comparison, for the analysis page (the user, 30 Nov 2026).

    python3 -m scripts.analysis.expertise_pilot            # dashboard/img/pilot_*.png, pilot.json; team_notes/figures/expertise_pilot.json

Five pictures, drawn once from the release and shown on the page as images (js/charts/pilot.js reads pilot.json):

  three_way     people with the AI against people alone (x) and against the AI alone (y), one point per outcome and
                team arm, for the papers that report all three (scripts/analysis/team_vs_solo.py's points)
  within        experts against non-experts within a study: the comparisons of the section "Who benefits" whose two
                groups' effects are in one unit, each scaled to the study's larger effect
  across        experts against non-experts across studies, by task type: the median change in percent of the studies
                whose sample is expert and of those whose sample is not, for time saved and for output quality
  three_expert, three_nonexpert
                the three-way comparison on one axis, for expert samples and for non-expert samples: the AI alone and
                people with the AI, each against people working alone (Hedges' g)

The numbers of `within` and `across` are the page's own: the page is opened headless and its calculation modules are
called on its model (js/calc/direction.js directionFigure and groupSummary with the expertise comparison, and the units
the who-benefits figure computed), so that a static picture cannot drift from the figures beside it. The three-way
numbers are team_notes/figures/team_vs_solo_points.csv, with the expertise of the people's arm from the record.
"""
import csv
import json
import socket
import subprocess
import sys
import time
from collections import Counter
from pathlib import Path

if __package__ in (None, ""):
    sys.path.insert(0, str(Path(__file__).resolve().parents[2]))
    __package__ = "scripts.analysis"

from ..paths import ROOT  # noqa: E402

DASH = ROOT / "dashboard"
IMG = DASH / "img"
NOTES = ROOT / "team_notes" / "figures"
GATE_KEY = "gate:ack:937b7aab297a"
INK, MUTED, GRIDC, STROKE = "#1f1f1f", "#5f6368", "#e6e6e6", "#4a4a4a"
DARK, LIGHT = "#5a9bdc", "#c1e2ff"            # the first group and the second, as on the page (a dark and a light blue)
AI_C, TEAM_C = "#e07a5f", "#3b78c4"           # the AI alone, people with the AI
KIND_NAME = {"productivity_time": "Time saved", "productivity_quality": "Output quality"}

PAGE_JS = """async () => {
  const at = (p) => new URL(p, location.href).href;
  const D = await import(at('js/calc/direction.js')), C = await import(at('js/calc/corpus.js'));
  const model = window.__model;
  const core = { ...model, rows: model.rows.filter((d) => d.role === 'reference' || (d.aiVsNoAi && !d.neutral)) };
  const split = { of: (d) => { const v = C.valueOf.sample_expertise(d); return v === 'expert' ? 'a' : ['novice', 'intermediate', 'mixed'].includes(v) ? 'b' : null; } };
  const one = (g) => ({ n: g.n, studies: g.studies, better: g.better, worse: g.worse, share: g.share ?? null, pct: g.pct ?? null, pctN: g.pctN });
  const S = (rows) => { const g = D.groupSummary(rows, split); return { a: one(g.a), b: one(g.b) }; };
  const across = {};
  for (const kind of ['productivity_time', 'productivity_quality']) {
    const fig = D.directionFigure(core, { outcome: kind, mode: 'main', countBy: 'studies', split });
    across[kind] = { kind: fig.kind, all: S(fig.rows), types: fig.sectors.map(([k, rs]) => ({ k, ...S(rs) })) };
  }
  const el = [...document.querySelectorAll('#sub, #sub *')].find((e) => e.__units);
  return { across, within: el ? el.__units : null };
}"""


def free_port():
    with socket.socket() as s:
        s.bind(("127.0.0.1", 0))
        return s.getsockname()[1]


def page_numbers():
    from playwright.sync_api import sync_playwright
    port = free_port()
    srv = subprocess.Popen([sys.executable, "-m", "http.server", str(port), "--bind", "127.0.0.1", "-d", str(DASH)], stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)
    try:
        time.sleep(0.8)
        with sync_playwright() as p:
            b = p.chromium.launch()
            pg = b.new_page(viewport={"width": 1280, "height": 900})
            pg.add_init_script(f"try{{sessionStorage.setItem('{GATE_KEY}','ok')}}catch(e){{}}")
            pg.goto(f"http://127.0.0.1:{port}/analysis.html")
            pg.wait_for_function("window.__model && window.__sections && window.__sections['subgroups.skill']", timeout=120_000)
            out = pg.evaluate(PAGE_JS)
            b.close()
    finally:
        srv.terminate()
    if not out.get("within"):
        raise SystemExit("the who-benefits figure exposed no units (root.__units)")
    return out


def task_names():
    cfg = json.loads((DASH / "data" / "config.json").read_text())
    tt = json.loads((DASH / "data" / cfg["release"] / "task_types.json").read_text())
    labels = dict(tt["labels"]) if isinstance(tt.get("labels"), list) else dict(tt.get("labels") or {})
    labels.update({"bundle": "Bundle of tasks", "general_work": "General work", "other": "Other"})
    return cfg["release"], labels


def three_way_points():
    """The points of team_vs_solo.py with the expertise of the people's arm and the team arm's name, from the record."""
    val = lambda c: c.get("value") if isinstance(c, dict) else c
    rows, arms = list(csv.DictReader((NOTES / "team_vs_solo_points.csv").open(encoding="utf-8"))), {}
    for r in rows:
        rid = r["record"]
        if rid not in arms:
            rec = json.loads((ROOT / "labeling" / "split" / rid / "record.json").read_text(encoding="utf-8"))["record"]
            arms[rid] = {(val(t.get("task_id")), val(a.get("arm_id"))): a for t in rec["tasks"] for a in t["arms"]}
        h, t = arms[rid].get((r["task"], r["human"])) or {}, arms[rid].get((r["task"], r["team"])) or {}
        r["expertise"] = val(h.get("sample_expertise")) or ""
        r["team_label"] = str(val(t.get("arm_label")) or val(t.get("label")) or r["team"])
        for k in ("g_team_vs_human", "g_team_vs_ai", "g_ai_vs_human"):
            r[k] = float(r[k])
    return rows


# ------------------------------------------------------------------ drawing
def setup():
    import matplotlib
    matplotlib.use("Agg")
    import matplotlib.pyplot as plt
    plt.rcParams.update({"font.family": "DejaVu Sans", "font.size": 9.5, "axes.edgecolor": STROKE, "axes.linewidth": 0.8, "axes.spines.top": False, "axes.spines.right": False,
                         "xtick.color": MUTED, "ytick.color": INK, "axes.labelcolor": MUTED, "figure.dpi": 100, "savefig.dpi": 200, "savefig.facecolor": "white"})
    return plt


def save(fig, name):
    IMG.mkdir(parents=True, exist_ok=True)
    fig.savefig(IMG / name, bbox_inches="tight", pad_inches=0.15)
    import matplotlib.pyplot as plt
    plt.close(fig)


def pct(v):
    return "—" if v is None else f"{'+' if v > 0 else '−' if v < 0 else ''}{abs(v):.1f}%"


def draw_three_way(plt, pts):
    studies = sorted({p["study"] for p in pts})
    marks = dict(zip(studies, ["o", "s", "^", "D", "v", "P", "X"]))
    fig, ax = plt.subplots(figsize=(7.4, 6.0))
    ax.axhline(0, color=MUTED, lw=0.8); ax.axvline(0, color=MUTED, lw=0.8)
    ax.grid(color=GRIDC, lw=0.6); ax.set_axisbelow(True)
    for p in pts:
        ax.scatter(p["g_team_vs_human"], p["g_team_vs_ai"], marker=marks[p["study"]], s=58, color=AI_C if p["stronger_solo"] == "AI" else "#8d99ae", edgecolor="white", linewidth=0.9, zorder=3)
    from matplotlib.lines import Line2D
    handles = [Line2D([], [], marker=marks[s], ls="", color=MUTED, markersize=7, label=s) for s in studies]
    handles += [Line2D([], [], marker="o", ls="", color=AI_C, markersize=7, label="the AI alone beats people alone"), Line2D([], [], marker="o", ls="", color="#8d99ae", markersize=7, label="people alone beat the AI alone")]
    ax.legend(handles=handles, frameon=False, fontsize=8.5, loc="upper center", bbox_to_anchor=(0.5, -0.13), ncol=3)
    xs, ys = [p["g_team_vs_human"] for p in pts], [p["g_team_vs_ai"] for p in pts]
    px, py = (max(xs) - min(xs)) * 0.12, (max(ys) - min(ys)) * 0.16                 # room for the four corners' names
    x0, x1, y0, y1 = min(xs + [0]) - px, max(xs + [0]) + px, min(ys + [0]) - py, max(ys + [0]) + py
    ax.set_xlim(x0, x1); ax.set_ylim(y0, y1)
    kw = dict(color=MUTED, fontsize=8.5, style="italic")
    pad_x, pad_y = (x1 - x0) * 0.012, (y1 - y0) * 0.012
    ax.text(x1 - pad_x, y1 - pad_y, "better than both", ha="right", va="top", **kw)
    ax.text(x1 - pad_x, y0 + pad_y, "better than people alone,\nworse than the AI alone", ha="right", va="bottom", **kw)
    ax.text(x0 + pad_x, y1 - pad_y, "worse than people alone,\nbetter than the AI alone", ha="left", va="top", **kw)
    ax.text(x0 + pad_x, y0 + pad_y, "worse than both", ha="left", va="bottom", **kw)
    ax.set_xlabel("people with the AI against people alone (Hedges' g; right = better)")
    ax.set_ylabel("people with the AI against the AI alone (Hedges' g; up = better)")
    save(fig, "pilot_three_way.png")


def draw_within(plt, units):
    bells = [u for u in units if u["source"] == "paired" and u["sameUnit"]]
    order = {"equalizing": 0, "null": 1, "experts": 2}
    bells.sort(key=lambda u: (order.get(u["verdict"], 3), -(u.get("rel") or 0), u["study"]))
    fig, ax = plt.subplots(figsize=(8.6, 0.34 * len(bells) + 1.5))
    ax.axvline(0, color=MUTED, lw=0.8, ls=(0, (3, 3)))
    ax.grid(axis="x", color=GRIDC, lw=0.6); ax.set_axisbelow(True)
    head = {"equalizing": "lower-skilled gained more", "null": "no clear difference", "experts": "higher-skilled gained more"}
    last, y, ticks, names = None, 0, [], []
    for u in bells:
        if u["verdict"] != last:
            if last is not None:
                y += 0.6
            ax.text(-1.27, y - 0.7, head.get(u["verdict"], u["verdict"]).upper(), fontsize=7.6, color=MUTED, va="center", clip_on=False, backgroundcolor="white")
            last = u["verdict"]
        m = max(abs(u["lowV"]), abs(u["highV"])) or 1
        xl, xh = u["lowV"] / m, u["highV"] / m
        ax.plot([xl, xh], [y, y], color=STROKE, lw=1.0, zorder=2)
        ax.scatter([xh], [y], s=62, color=LIGHT, edgecolor=STROKE, linewidth=0.8, zorder=3)
        ax.scatter([xl], [y], s=62, color=DARK, edgecolor=STROKE, linewidth=0.8, zorder=4)
        ax.text(1.36, y, u["detail"], fontsize=8, color=MUTED, va="center", clip_on=False)
        ticks.append(y); names.append(f"{u['study']} · {str(u.get('kind') or '').replace('productivity_time', 'time saved').replace('productivity_quality', 'output quality').replace('_', ' ')}")
        y += 1
    ax.set_yticks(ticks); ax.set_yticklabels(names, fontsize=8.6)
    ax.set_ylim(y - 0.4, -1.3); ax.set_xlim(-1.3, 1.3)
    ax.set_xticks([-1, -0.5, 0, 0.5, 1]); ax.set_xticklabels(["−1", "−0.5", "0", "0.5", "1"])
    ax.set_xlabel("effect of the AI in each group, as a share of the study's larger effect (right = better with the AI)")
    from matplotlib.lines import Line2D
    ax.legend(handles=[Line2D([], [], marker="o", ls="", markerfacecolor=DARK, markeredgecolor=STROKE, markersize=7, label="lower-skilled or less experienced"),
                       Line2D([], [], marker="o", ls="", markerfacecolor=LIGHT, markeredgecolor=STROKE, markersize=7, label="higher-skilled or more experienced")],
              frameon=False, fontsize=8.5, loc="lower center", bbox_to_anchor=(0.5, 1.0), ncol=2)
    ax.tick_params(axis="y", length=0)
    save(fig, "pilot_within.png")
    return bells


def draw_across(plt, across, names):
    kinds = [k for k in ("productivity_time", "productivity_quality") if k in across]
    keys = []
    for k in kinds:
        for t in across[k]["types"]:
            if (t["a"]["pctN"] or t["b"]["pctN"]) and t["k"] not in keys:
                keys.append(t["k"])
    tail = {"bundle": 1, "general_work": 2, "other": 3}
    keys.sort(key=lambda k: (tail.get(k, 0), -sum((t["a"]["pctN"] + t["b"]["pctN"]) for kk in kinds for t in across[kk]["types"] if t["k"] == k)))
    rows = ["__all__"] + keys
    fig, axes = plt.subplots(1, len(kinds), figsize=(5.3 * len(kinds) + 1.6, 0.36 * len(rows) + 1.6), sharey=True)
    axes = [axes] if len(kinds) == 1 else list(axes)
    for ax, k in zip(axes, kinds):
        by = {t["k"]: t for t in across[k]["types"]}; by["__all__"] = across[k]["all"]
        vals = [g["pct"] for r in rows for g in ((by.get(r) or {}).get("a") or {}, (by.get(r) or {}).get("b") or {}) if g.get("pct") is not None]
        lo, hi = min(vals + [0]) - 6, max(vals + [0]) + 6
        ax.axvline(0, color=MUTED, lw=0.8, ls=(0, (3, 3))); ax.grid(axis="x", color=GRIDC, lw=0.6); ax.set_axisbelow(True)
        for y, r in enumerate(rows):
            t = by.get(r)
            if not t:
                continue
            a, b = t["a"], t["b"]
            if a["pct"] is not None and b["pct"] is not None:
                ax.plot([a["pct"], b["pct"]], [y, y], color=STROKE, lw=1.3 if min(a["pctN"], b["pctN"]) >= 3 else 0.6, zorder=2)
            for g, colour, z in ((b, LIGHT, 3), (a, DARK, 4)):
                if g["pct"] is None:
                    continue
                few = g["pctN"] < 3
                ax.scatter([g["pct"]], [y], s=34 if few else 70, facecolor="white" if few else colour, edgecolor=colour if few else STROKE, linewidth=1.6 if few else 0.8, zorder=z)
            ax.text(hi + (hi - lo) * 0.03, y, f"{pct(a['pct'])} ({a['pctN']}) · {pct(b['pct'])} ({b['pctN']})", fontsize=8, color=INK if r == "__all__" else MUTED, va="center", clip_on=False,
                    fontweight="bold" if r == "__all__" else "normal")
        ax.set_xlim(lo, hi); ax.set_title(KIND_NAME.get(k, k), fontsize=10.5, loc="left", color=INK, pad=8)
        ax.set_xlabel("median change in percent, experts · non-experts (units: study × task type)")
        ax.xaxis.set_major_formatter(lambda v, _: f"{'+' if v > 0 else '−' if v < 0 else ''}{abs(v):.0f}%")
        ax.tick_params(axis="y", length=0)
    axes[0].set_yticks(range(len(rows))); axes[0].set_yticklabels(["All task types"] + [names.get(k, k.replace("_", " ").capitalize()) for k in keys], fontsize=9)
    axes[0].get_yticklabels()[0].set_fontweight("bold")
    axes[0].set_ylim(len(rows) - 0.5, -0.6)
    from matplotlib.lines import Line2D
    fig.legend(handles=[Line2D([], [], marker="o", ls="", markerfacecolor=DARK, markeredgecolor=STROKE, markersize=7, label="studies with expert samples"),
                        Line2D([], [], marker="o", ls="", markerfacecolor=LIGHT, markeredgecolor=STROKE, markersize=7, label="studies with non-expert samples"),
                        Line2D([], [], marker="o", ls="", markerfacecolor="white", markeredgecolor=DARK, markeredgewidth=1.6, markersize=5, label="fewer than three units")],
               frameon=False, fontsize=8.5, loc="lower left", bbox_to_anchor=(0.08, 0.98), ncol=3)
    fig.subplots_adjust(wspace=0.75)
    save(fig, "pilot_across.png")
    return rows


def draw_three(plt, pts, name):
    pts = sorted(pts, key=lambda p: (p["study"], p["measure"], p["team"]))
    fig, ax = plt.subplots(figsize=(8.6, 0.36 * len(pts) + 1.5))
    ax.axvline(0, color=STROKE, lw=1.0); ax.grid(axis="x", color=GRIDC, lw=0.6); ax.set_axisbelow(True)
    labels = []
    for y, p in enumerate(pts):
        ai, team = p["g_ai_vs_human"], p["g_team_vs_human"]
        ax.plot([ai, team], [y, y], color=STROKE, lw=0.8, zorder=2)
        ax.scatter([ai], [y], marker="s", s=52, color=AI_C, edgecolor="white", linewidth=0.9, zorder=3)
        ax.scatter([team], [y], marker="o", s=62, color=TEAM_C, edgecolor="white", linewidth=0.9, zorder=4)
        team_name = p["team_label"] if len(p["team_label"]) <= 26 else p["team_label"][:25] + "…"
        labels.append(f"{p['study'].split(' (')[0]} · {p['measure'][:34]}{'…' if len(p['measure']) > 34 else ''} ({team_name})")
    ax.set_yticks(range(len(pts))); ax.set_yticklabels(labels, fontsize=8.4); ax.tick_params(axis="y", length=0)
    ax.set_ylim(len(pts) - 0.5, -0.9)
    ax.text(0, -0.72, "people alone", fontsize=8, color=MUTED, ha="center", va="center", backgroundcolor="white")
    ax.set_xlabel("against people working alone (Hedges' g; right = better)")
    from matplotlib.lines import Line2D
    ax.legend(handles=[Line2D([], [], marker="s", ls="", color=AI_C, markersize=7, label="the AI alone"), Line2D([], [], marker="o", ls="", color=TEAM_C, markersize=7, label="people with the AI")],
              frameon=False, fontsize=8.5, loc="lower center", bbox_to_anchor=(0.5, 1.0), ncol=2)
    save(fig, name)


def main() -> int:
    plt = setup()
    release, names = task_names()
    page = page_numbers()
    pts = three_way_points()
    experts = [p for p in pts if p["expertise"] == "expert"]
    others = [p for p in pts if p["expertise"] in ("novice", "intermediate", "mixed")]
    draw_three_way(plt, pts)
    bells = draw_within(plt, page["within"])
    draw_across(plt, page["across"], names)
    if experts:
        draw_three(plt, experts, "pilot_three_expert.png")
    if others:
        draw_three(plt, others, "pilot_three_nonexpert.png")

    units = page["within"]
    v = Counter(u["verdict"] for u in units); vb = Counter(u["verdict"] for u in bells)
    rest = [u for u in units if u not in bells]
    vr = Counter(u["verdict"] for u in rest)
    t_all, q_all = page["across"]["productivity_time"]["all"], page["across"].get("productivity_quality", {}).get("all")
    n_st = lambda ps: len({p["study"] for p in ps})
    beats = lambda ps: (sum(1 for p in ps if p["g_team_vs_human"] > 0), sum(1 for p in ps if p["g_team_vs_ai"] > 0), sum(1 for p in ps if p["g_ai_vs_human"] > 0))
    grp = lambda g: f"a median of {pct(g['pct'])} over {g['pctN']} units ({round(g['share']) if g['share'] is not None else '—'}% of {g['n']} tested units significantly better)"

    def three_caption(ps, who):
        t, a, s = beats(ps)
        return (f"{len(ps)} outcomes of {n_st(ps)} studies whose participants are {who}. In {t} of {len(ps)} people with the AI did better than people alone, in {a} better than the AI alone; "
                f"the AI alone did better than people alone in {s}. Each row sets the AI alone (square) and people with the AI (circle) against people working alone (the line at zero), in standard deviations.")
    figs = [
        {"id": "three_way", "file": "img/pilot_three_way.png", "title": "People with the AI, people alone, the AI alone",
         "caption": (f"{len(pts)} outcomes of {n_st(pts)} studies in the set report all three conditions with enough to put them on one scale. Right of the vertical line the team of a person and the AI "
                     f"did better than people alone ({beats(pts)[0]} of {len(pts)}); above the horizontal line it did better than the AI alone ({beats(pts)[1]} of {len(pts)}). "
                     "The colour says which of the two worked better without the other. Standardised differences (Hedges' g); where a paper prints no standard deviations the scale is approximate."),
         "alt": "Scatter of the team's advantage over people alone against its advantage over the AI alone"},
        {"id": "within", "file": "img/pilot_within.png", "title": "Experts against non-experts within a study",
         "caption": (f"Of {len(units)} within-study comparisons by skill or experience (one per study and kind of outcome), the lower-skilled gained more in {v['equalizing']}, the higher-skilled in {v['experts']}, "
                     f"and {v['null']} show no clear difference. Drawn are the {len(bells)} that report both groups' effects in one unit ({vb['equalizing']}, {vb['experts']} and {vb['null']}), each scaled to the study's larger effect; "
                     f"the other {len(rest)} report an interaction term or two units ({vr['equalizing']} lower-skilled gained more, {vr['experts']} higher-skilled, {vr['null']} no clear difference)."),
         "alt": "One row per study: the effect of the AI for the lower-skilled and for the higher-skilled group"},
        {"id": "across", "file": "img/pilot_across.png", "title": "Experts against non-experts across studies, by task type",
         "caption": (f"Studies whose sample is expert against studies whose sample is not: different studies, not two parts of one sample. Time saved: experts {grp(t_all['a'])}, non-experts {grp(t_all['b'])}."
                     + (f" Output quality: experts {grp(q_all['a'])}, non-experts {grp(q_all['b'])}." if q_all else "")
                     + " A unit is one study and task type, counted once at the median of its headline estimates; a hollow marker stands on fewer than three units."),
         "alt": "Per task type, the median percent change for studies with expert samples and with non-expert samples"},
    ]
    if experts:
        figs.append({"id": "three_expert", "file": "img/pilot_three_expert.png", "title": "Experts with the AI, the AI alone, experts alone", "caption": three_caption(experts, "experts in the task's domain"),
                     "alt": "Per outcome, the AI alone and experts with the AI against experts working alone"})
    if others:
        figs.append({"id": "three_nonexpert", "file": "img/pilot_three_nonexpert.png", "title": "Non-experts with the AI, the AI alone, non-experts alone", "caption": three_caption(others, "not experts in the task's domain"),
                     "alt": "Per outcome, the AI alone and non-experts with the AI against non-experts working alone"})
    out = {"release": release, "built_at": time.strftime("%Y-%m-%d %H:%M"), "note": "static pilot figures, scripts/analysis/expertise_pilot.py", "figures": figs}
    (IMG / "pilot.json").write_text(json.dumps(out, indent=1, ensure_ascii=False), encoding="utf-8")
    NOTES.mkdir(parents=True, exist_ok=True)
    (NOTES / "expertise_pilot.json").write_text(json.dumps({"release": release, "across": page["across"], "within": units,
                                                            "three_way": [{k: p[k] for k in ("record", "study", "task", "measure", "team", "team_label", "human", "ai", "expertise", "g_team_vs_human", "g_team_vs_ai", "g_ai_vs_human", "stronger_solo")} for p in pts]},
                                                           indent=1, ensure_ascii=False), encoding="utf-8")
    for f in figs:
        print(f"{f['file']}: {f['caption'][:150]}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
