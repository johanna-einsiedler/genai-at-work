#!/usr/bin/env python3
"""Static pilot figures on expertise and on the three-way comparison, for the analysis page (the user, 30 Nov 2026).

    python3 -m scripts.analysis.expertise_pilot            # dashboard/img/pilot_*.png, pilot.json; team_notes/figures/expertise_pilot.json

Two pictures, drawn once from the release and shown on the page as images (js/charts/pilot.js reads pilot.json):

  three_way     people with the AI against people alone (x) and against the AI alone (y), one point per outcome and
                team arm, for the papers that report all three (scripts/analysis/team_vs_solo.py's points)
  aggregate     four comparisons, each as two medians over faint dots, one dot per unit (the user, 30 Nov 2026: one
                figure at the aggregate level in place of four per-study pictures):
                1 within a study: the effect of the AI for the higher-skilled and for the lower-skilled group of the
                  same study, each scaled to the study's larger effect (the comparisons of "Who benefits" that give both
                  groups' effects in one unit);
                2 across studies: the change in percent in studies whose sample is expert and in studies whose sample is
                  not, for time saved and for output quality (a unit is a study and task type);
                3 experts, and 4 non-experts: people with the AI and the AI alone, each against people working alone
                  (Hedges' g; dots are outcomes, the marker is the median of the studies' medians).

The numbers of 1 and 2 are the page's own: the page is opened headless and its calculation modules are called on its
model (js/calc/direction.js directionFigure with the expertise comparison, and the units the who-benefits figure
computed), so that a static picture cannot drift from the figures beside it. The three-way numbers are
team_notes/figures/team_vs_solo_points.csv, with the expertise of the people's arm from the record.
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
  const K = await import(at('js/calc/common.js'));
  const one = (g) => ({ n: g.n, studies: g.studies, better: g.better, worse: g.worse, share: g.share ?? null, pct: g.pct ?? null, pctN: g.pctN });
  const S = (rows) => { const g = D.groupSummary(rows, split); return { a: one(g.a), b: one(g.b) }; };
  const across = {};
  for (const kind of ['productivity_time', 'productivity_quality']) {
    const fig = D.directionFigure(core, { outcome: kind, mode: 'main', countBy: 'studies', split });
    across[kind] = { kind: fig.kind, all: S(fig.rows), types: fig.sectors.map(([k, rs]) => ({ k, ...S(rs) })),
      units: fig.rows.filter((d) => K.isTested(d)).map((d) => ({ g: split.of(d), study: d.study, type: d.taskLabel || 'other', dir: K.directionOf(d), pct: d.pct ? d.pct.v : null })) };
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


def signed(x):
    return f"{'+' if x > 0 else '−' if x < 0 else ''}{abs(x):.2f}"


def med(xs):
    xs = sorted(x for x in xs if x is not None)
    if not xs:
        return None
    k = len(xs) // 2
    return xs[k] if len(xs) % 2 else (xs[k - 1] + xs[k]) / 2


def aggregate_numbers(page, pts):
    """The four comparisons as rows of (label, colour, marker, values behind the dots, the aggregate, its note)."""
    bells = [u for u in page["within"] if u["source"] == "paired" and u["sameUnit"]]
    scaled = [((u["highV"] / (max(abs(u["lowV"]), abs(u["highV"])) or 1)), (u["lowV"] / (max(abs(u["lowV"]), abs(u["highV"])) or 1))) for u in bells]
    v = Counter(u["verdict"] for u in page["within"])
    blocks = [{"title": f"1 · Within a study: the two skill groups of the same study ({len(bells)} comparisons that give both effects in one unit)",
               "axis": "effect of the AI, as a share of the study's larger effect", "fmt": signed, "unit": "comparisons",
               "rows": [("higher-skilled or more experienced", DARK, "o", [h for h, _ in scaled], med([h for h, _ in scaled]), None),
                        ("lower-skilled or less experienced", LIGHT, "o", [l for _, l in scaled], med([l for _, l in scaled]), None)],
               "note": f"all {len(page['within'])} comparisons: the lower-skilled gained more in {v['equalizing']}, the higher-skilled in {v['experts']}, no clear difference in {v['null']}"}]
    rows = []
    for kind in ("productivity_time", "productivity_quality"):
        us = (page["across"].get(kind) or {}).get("units") or []
        for g, lab, col in (("a", "expert samples", DARK), ("b", "non-expert samples", LIGHT)):
            xs = [u["pct"] for u in us if u["g"] == g and u["pct"] is not None]
            rows.append((f"{KIND_NAME[kind]} · {lab}", col, "o", xs, med(xs), None))
    blocks.append({"title": "2 · Across studies: studies with expert samples against studies with non-expert samples", "axis": "change against the reference arm, in percent (right = better with the AI)",
                   "fmt": pct, "unit": "units", "rows": rows, "clip": (-60, 120), "note": "a unit is one study and task type; the two groups are different studies"})
    for n, (who, key, col) in enumerate((("Experts", ("expert",), DARK), ("Non-experts", ("novice", "intermediate", "mixed"), LIGHT)), 3):
        ps = [p for p in pts if p["expertise"] in key]
        by = {}
        for p in ps:
            by.setdefault(p["study"], []).append(p)
        team = med([med([p["g_team_vs_human"] for p in v_]) for v_ in by.values()]); ai = med([med([p["g_ai_vs_human"] for p in v_]) for v_ in by.values()])
        blocks.append({"title": f"{n} · {who}: with the AI, and the AI alone, against {who.lower()} working alone ({len(ps)} outcomes of {len(by)} studies)",
                       "axis": "standardised difference against people working alone (Hedges' g; right = better)", "fmt": signed, "unit": "outcomes", "g": True,
                       "rows": [(f"{who.lower()} with the AI", col, "o", [p["g_team_vs_human"] for p in ps], team, f"median of {len(by)} studies"),
                                ("the AI alone", AI_C, "s", [p["g_ai_vs_human"] for p in ps], ai, f"median of {len(by)} studies")],
                       "studies": sorted(by), "note": "; ".join(sorted(by))})
    return blocks, bells


def draw_aggregate(plt, blocks):
    import numpy as np
    from matplotlib.gridspec import GridSpec
    heights = [len(b["rows"]) + 1.25 for b in blocks]
    fig = plt.figure(figsize=(9.4, 0.42 * sum(heights) + 0.9))
    gs = GridSpec(len(blocks), 1, height_ratios=heights, hspace=0.95, left=0.27, right=0.80, top=0.965, bottom=0.07)
    glim = None
    gv = [x for b in blocks if b.get("g") for r in b["rows"] for x in r[3]]
    if gv:
        glim = (min(gv + [0]) - 0.25, max(gv + [0]) + 0.25)
    rng = np.random.default_rng(3)
    for k, b in enumerate(blocks):
        ax = fig.add_subplot(gs[k])
        vals = [x for r in b["rows"] for x in r[3]]
        lo, hi = b.get("clip") or (glim if b.get("g") else (min(vals + [0]) - 0.12, max(vals + [0]) + 0.12))
        ax.axvline(0, color=STROKE, lw=0.9, zorder=1); ax.grid(axis="x", color=GRIDC, lw=0.6); ax.set_axisbelow(True)
        for y, (lab, col, mk, xs, m, how) in enumerate(b["rows"]):
            inside = [x for x in xs if lo <= x <= hi]; out_hi = sum(x > hi for x in xs); out_lo = sum(x < lo for x in xs)
            ax.scatter(inside, y + rng.uniform(-0.16, 0.16, len(inside)), s=13, color=MUTED, alpha=0.38, linewidths=0, zorder=2)
            if out_hi:
                ax.text(hi, y + 0.02, f"{out_hi} ›", fontsize=7.5, color=MUTED, ha="right", va="center")
            if out_lo:
                ax.text(lo, y + 0.02, f"‹ {out_lo}", fontsize=7.5, color=MUTED, ha="left", va="center")
            if m is not None:
                ax.scatter([min(max(m, lo), hi)], [y], marker=mk, s=118, color=col, edgecolor=STROKE, linewidth=0.9, zorder=4)
            ax.text(1.025, y, ("—" if m is None else b["fmt"](m)) + f"  ·  {how + ', ' if how else 'median of '}{len(xs)} {b['unit']}", transform=ax.get_yaxis_transform(), fontsize=8.2, color=INK, va="center", clip_on=False)
        ax.set_yticks(range(len(b["rows"]))); ax.set_yticklabels([r[0] for r in b["rows"]], fontsize=8.8); ax.tick_params(axis="y", length=0)
        ax.set_ylim(len(b["rows"]) - 0.45, -0.6); ax.set_xlim(lo, hi)
        ax.set_title(b["title"], fontsize=9.2, loc="left", color=INK, pad=5, x=-0.36, fontweight="bold")
        ax.set_xlabel(b["axis"] + (f"   ·   {b['note']}" if b.get("note") and len(b["note"]) < 70 else ""), fontsize=8.2)
        if b["fmt"] is pct:
            ax.xaxis.set_major_formatter(lambda v_, _: f"{'+' if v_ > 0 else '−' if v_ < 0 else ''}{abs(v_):.0f}%")
        ax.tick_params(axis="x", labelsize=8)
    save(fig, "pilot_aggregate.png")


def main() -> int:
    plt = setup()
    release, names = task_names()
    page = page_numbers()
    pts = three_way_points()
    draw_three_way(plt, pts)
    blocks, bells = aggregate_numbers(page, pts)
    draw_aggregate(plt, blocks)
    for old in ("pilot_within.png", "pilot_across.png", "pilot_three_expert.png", "pilot_three_nonexpert.png"):      # the four per-study pictures the aggregate replaces
        (IMG / old).unlink(missing_ok=True)

    n_st = lambda ps: len({p["study"] for p in ps})
    beats = lambda ps: (sum(1 for p in ps if p["g_team_vs_human"] > 0), sum(1 for p in ps if p["g_team_vs_ai"] > 0), sum(1 for p in ps if p["g_ai_vs_human"] > 0))
    v = Counter(u["verdict"] for u in page["within"])
    row = {r[0]: r for b in blocks for r in b["rows"]}
    f2 = lambda x: "—" if x is None else signed(x)
    w_hi, w_lo = row["higher-skilled or more experienced"], row["lower-skilled or less experienced"]
    t_e, t_n = row["Time saved · expert samples"], row["Time saved · non-expert samples"]
    q_e, q_n = row["Output quality · expert samples"], row["Output quality · non-expert samples"]
    e_t, e_a = blocks[2]["rows"]; n_t, n_a = blocks[3]["rows"]
    figs = [
        {"id": "three_way", "file": "img/pilot_three_way.png", "title": "People with the AI, people alone, the AI alone",
         "caption": (f"{len(pts)} outcomes of {n_st(pts)} studies in the set report all three conditions with enough to put them on one scale. Right of the vertical line the team of a person and the AI "
                     f"did better than people alone ({beats(pts)[0]} of {len(pts)}); above the horizontal line it did better than the AI alone ({beats(pts)[1]} of {len(pts)}). "
                     "The colour says which of the two worked better without the other. Standardised differences (Hedges' g); where a paper prints no standard deviations the scale is approximate."),
         "alt": "Scatter of the team's advantage over people alone against its advantage over the AI alone"},
        {"id": "aggregate", "file": "img/pilot_aggregate.png", "title": "Expertise and the AI: four comparisons, each as two medians",
         "caption": (f"Within a study, the lower-skilled group gained more from the AI in {v['equalizing']} of {len(page['within'])} comparisons and the higher-skilled in {v['experts']}; in the {len(bells)} that give both effects in one unit, "
                     f"the median effect is {f2(w_lo[4])} of the study's larger effect for the lower-skilled against {f2(w_hi[4])} for the higher-skilled. "
                     f"Across studies the order differs by measure: time saved has a median of {pct(t_e[4])} in {len(t_e[3])} units with expert samples against {pct(t_n[4])} in {len(t_n[3])} with non-expert samples, "
                     f"output quality {pct(q_e[4])} in {len(q_e[3])} against {pct(q_n[4])} in {len(q_n[3])}; these are different studies, not two parts of one sample. "
                     f"Where a study also ran the AI alone, experts with the AI stand at {f2(e_t[4])} standard deviations against experts alone and the AI alone at {f2(e_a[4])} ({len(e_t[3])} outcomes of {len(blocks[2]['studies'])} studies); "
                     f"non-experts with the AI at {f2(n_t[4])} and the AI alone at {f2(n_a[4])} ({len(n_t[3])} outcomes of {len(blocks[3]['studies'])} studies). "
                     "Each large marker is a median; each faint dot is one unit behind it. The last two comparisons rest on two studies each and should be read as examples."),
         "alt": "Four stacked panels, each with two rows: a median marker over faint dots, one per unit"},
    ]
    out = {"release": release, "built_at": time.strftime("%Y-%m-%d %H:%M"), "note": "static pilot figures, scripts/analysis/expertise_pilot.py", "figures": figs}
    (IMG / "pilot.json").write_text(json.dumps(out, indent=1, ensure_ascii=False), encoding="utf-8")
    NOTES.mkdir(parents=True, exist_ok=True)
    (NOTES / "expertise_pilot.json").write_text(json.dumps({"release": release, "across": page["across"], "within": page["within"],
                                                            "aggregate": [{"title": b["title"], "rows": [{"label": r[0], "values": r[3], "median": r[4]} for r in b["rows"]]} for b in blocks],
                                                            "three_way": [{k: p[k] for k in ("record", "study", "task", "measure", "team", "team_label", "human", "ai", "expertise", "g_team_vs_human", "g_team_vs_ai", "g_ai_vs_human", "stronger_solo")} for p in pts]},
                                                           indent=1, ensure_ascii=False), encoding="utf-8")
    for f in figs:
        print(f"{f['file']}: {f['caption']}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
