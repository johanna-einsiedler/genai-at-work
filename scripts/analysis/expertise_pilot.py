#!/usr/bin/env python3
"""A static pilot figure on expertise, for the analysis page (the user, 30 Nov 2026).

    python3 -m scripts.analysis.expertise_pilot            # dashboard/img/pilot_aggregate.png, pilot.json; team_notes/figures/expertise_pilot.json

One picture, drawn once from the release and shown on the page as an image (js/charts/pilot.js reads pilot.json): two
comparisons, each as two medians over faint dots, one dot per unit, with the number of studies behind each median.

  1 within a study: the effect of the AI for the higher-skilled and for the lower-skilled group of the same study,
    each scaled to the study's larger effect (the comparisons of "Who benefits" that give both groups' effects in one
    unit);
  2 across studies: the change in percent in studies whose sample is expert and in studies whose sample is not, for
    time saved and for output quality (a unit is a study and task type).

The numbers are the page's own: the page is opened headless and its calculation modules are called on its model
(js/calc/direction.js directionFigure with the expertise comparison, and the units the who-benefits figure computed),
so that a static picture cannot drift from the figures beside it. The three-way comparison (people with the AI, people
alone, the AI alone: scripts/analysis/team_vs_solo.py) was shown here too and is off the page for now (the user,
30 Nov 2026); its figure stays in team_notes/figures/.
"""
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


def signed(x):
    return f"{'+' if x > 0 else '−' if x < 0 else ''}{abs(x):.2f}"


def med(xs):
    xs = sorted(x for x in xs if x is not None)
    if not xs:
        return None
    k = len(xs) // 2
    return xs[k] if len(xs) % 2 else (xs[k - 1] + xs[k]) / 2


def aggregate_numbers(page):
    """The two comparisons as rows of (label, colour, marker, the values behind the dots, the median, the number of studies)."""
    bells = [u for u in page["within"] if u["source"] == "paired" and u["sameUnit"]]
    scaled = [((u["highV"] / (max(abs(u["lowV"]), abs(u["highV"])) or 1)), (u["lowV"] / (max(abs(u["lowV"]), abs(u["highV"])) or 1))) for u in bells]
    n_within = len({u["study"] for u in bells})
    blocks = [{"title": "1 · Within a study: the two skill groups of the same study", "axis": "effect of the AI, as a share of the study's larger effect (right = better with the AI)",
               "fmt": signed, "unit": "comparisons",
               "rows": [("higher-skilled or more experienced", DARK, "o", [h for h, _ in scaled], med([h for h, _ in scaled]), n_within),
                        ("lower-skilled or less experienced", LIGHT, "o", [l for _, l in scaled], med([l for _, l in scaled]), n_within)]}]
    rows = []
    for kind in ("productivity_time", "productivity_quality"):
        us = (page["across"].get(kind) or {}).get("units") or []
        for g, lab, col in (("a", "expert samples", DARK), ("b", "non-expert samples", LIGHT)):
            sel = [u for u in us if u["g"] == g and u["pct"] is not None]
            rows.append((f"{KIND_NAME[kind]} · {lab}", col, "o", [u["pct"] for u in sel], med([u["pct"] for u in sel]), len({u["study"] for u in sel})))
    blocks.append({"title": "2 · Across studies: studies with expert samples against studies with non-expert samples", "axis": "change against the reference arm, in percent (right = better with the AI)",
                   "fmt": pct, "unit": "units", "rows": rows, "clip": (-60, 120)})
    return blocks, bells


def draw_aggregate(plt, blocks):
    import numpy as np
    from matplotlib.gridspec import GridSpec
    heights = [len(b["rows"]) + 1.25 for b in blocks]
    fig = plt.figure(figsize=(9.4, 0.42 * sum(heights) + 0.9))
    gs = GridSpec(len(blocks), 1, height_ratios=heights, hspace=0.95, left=0.27, right=0.78, top=0.94, bottom=0.11)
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
            ax.text(1.025, y, ("—" if m is None else b["fmt"](m)) + f"  ·  {len(xs)} {b['unit']} of {how} stud{'y' if how == 1 else 'ies'}", transform=ax.get_yaxis_transform(), fontsize=8.2, color=INK, va="center", clip_on=False)
        ax.set_yticks(range(len(b["rows"]))); ax.set_yticklabels([r[0] for r in b["rows"]], fontsize=8.8); ax.tick_params(axis="y", length=0)
        ax.set_ylim(len(b["rows"]) - 0.45, -0.6); ax.set_xlim(lo, hi)
        ax.set_title(b["title"], fontsize=9.2, loc="left", color=INK, pad=5, x=-0.36, fontweight="bold")
        ax.set_xlabel(b["axis"], fontsize=8.2)
        if b["fmt"] is pct:
            ax.xaxis.set_major_formatter(lambda v_, _: f"{'+' if v_ > 0 else '−' if v_ < 0 else ''}{abs(v_):.0f}%")
        ax.tick_params(axis="x", labelsize=8)
    save(fig, "pilot_aggregate.png")


def main() -> int:
    plt = setup()
    release, names = task_names()
    page = page_numbers()
    blocks, bells = aggregate_numbers(page)
    draw_aggregate(plt, blocks)
    for old in ("pilot_within.png", "pilot_across.png", "pilot_three_expert.png", "pilot_three_nonexpert.png", "pilot_three_way.png"):      # earlier pictures of this section
        (IMG / old).unlink(missing_ok=True)

    v = Counter(u["verdict"] for u in page["within"]); n_all = len({u["study"] for u in page["within"]})
    row = {r[0]: r for b in blocks for r in b["rows"]}
    f2 = lambda x: "—" if x is None else signed(x)
    w_hi, w_lo = row["higher-skilled or more experienced"], row["lower-skilled or less experienced"]
    t_e, t_n = row["Time saved · expert samples"], row["Time saved · non-expert samples"]
    q_e, q_n = row["Output quality · expert samples"], row["Output quality · non-expert samples"]
    of = lambda r: f"{len(r[3])} units of {r[5]} stud{'y' if r[5] == 1 else 'ies'}"
    figs = [
        {"id": "aggregate", "file": "img/pilot_aggregate.png", "title": "Expertise and the AI: within a study and across studies",
         "caption": (f"Within a study, the lower-skilled group gained more from the AI in {v['equalizing']} of {len(page['within'])} comparisons from {n_all} studies and the higher-skilled in {v['experts']}; "
                     f"in the {len(bells)} comparisons of {w_lo[5]} studies that give both effects in one unit, the median effect is {f2(w_lo[4])} of the study's larger effect for the lower-skilled against {f2(w_hi[4])} for the higher-skilled. "
                     f"Across studies the order differs by measure: time saved has a median of {pct(t_e[4])} with expert samples ({of(t_e)}) against {pct(t_n[4])} with non-expert samples ({of(t_n)}); "
                     f"output quality {pct(q_e[4])} ({of(q_e)}) against {pct(q_n[4])} ({of(q_n)}). The second comparison sets different studies side by side, not two parts of one sample. "
                     "Each large marker is a median; each faint dot is one comparison or one unit (a study and task type) behind it."),
         "alt": "Two stacked panels: a median marker over faint dots for each group, within a study and across studies"},
    ]
    out = {"release": release, "built_at": time.strftime("%Y-%m-%d %H:%M"), "note": "a static pilot figure, scripts/analysis/expertise_pilot.py", "figures": figs}
    (IMG / "pilot.json").write_text(json.dumps(out, indent=1, ensure_ascii=False), encoding="utf-8")
    NOTES.mkdir(parents=True, exist_ok=True)
    (NOTES / "expertise_pilot.json").write_text(json.dumps({"release": release, "across": page["across"], "within": page["within"],
                                                            "aggregate": [{"title": b["title"], "rows": [{"label": r[0], "values": r[3], "median": r[4], "studies": r[5]} for r in b["rows"]]} for b in blocks]},
                                                           indent=1, ensure_ascii=False), encoding="utf-8")
    for f in figs:
        print(f"{f['file']}: {f['caption']}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
