#!/usr/bin/env python3
"""Render results/overview.json into a publishable HTML overview page."""

import html
import json
from pathlib import Path

import sys
sys.path.insert(0, str(Path(__file__).resolve().parent.parent))
from scripts.paths import LABELING_ARCHIVE, ROOT  # noqa: E402
DATA = LABELING_ARCHIVE / "results" / "overview.json"
OUT = LABELING_ARCHIVE / "results" / "overview.html"

DIMS = [
    ("knowledge_education", "K", "Knowledge &amp; education"),
    ("goal_path_specification", "G", "Goal &amp; path specification"),
    ("interdependence", "I", "Task interdependence"),
    ("resources_context", "R", "Resources &amp; context"),
]

E = html.escape


def dim_cell(scores):
    cells = []
    for key, letter, label in DIMS:
        s = scores.get(key)
        state = "yes" if s == "Yes" else "no" if s == "No" else "unk"
        cells.append(
            f'<span class="dim dim--{state}" title="{label}: {s or "unscored"}">'
            f'<span class="dim__l">{letter}</span></span>'
        )
    return '<span class="dims">' + "".join(cells) + "</span>"


def results_cell(key_results):
    if not key_results:
        return '<span class="muted">—</span>'
    rows = []
    for k in key_results:
        outcome = E(k["outcome"])
        effect = E(k["effect"])
        comp = E(k.get("comparison") or "")
        rows.append(
            f'<li><span class="kr__o">{outcome}</span>'
            f'<span class="kr__e">{effect}</span>'
            + (f'<span class="kr__c">{comp}</span>' if comp else "")
            + "</li>"
        )
    return f'<ul class="kr">{"".join(rows)}</ul>'


def build():
    data = json.loads(DATA.read_text())
    papers, na = data["papers"], data["no_task"]
    n_tasks = sum(len(p["tasks"]) for p in papers)
    all_labels = [t["label"] for p in papers for t in p["tasks"]]
    nC = all_labels.count("Complex")
    nS = all_labels.count("Simple")

    body = []
    for p in papers:
        n = f"{p['n']:,}" if isinstance(p["n"], int) else (p["n"] or "—")
        labels = [t["label"] for t in p["tasks"]]
        pc, ps = labels.count("Complex"), labels.count("Simple")
        mix = (
            f"{pc} complex" if not ps else f"{ps} simple" if not pc else f"{pc} complex · {ps} simple"
        )
        body.append(
            '<tr class="grp">'
            f'<th colspan="4" scope="colgroup">'
            f'<span class="grp__cite">{E(p["cite"])}</span>'
            f'<span class="grp__title">{E(p["title"])}</span>'
            f'<span class="grp__meta">'
            f'<span>{E(p["study_type"])}</span>'
            f'<span>n&nbsp;=&nbsp;{n}</span>'
            f'<span>{E(p["setting"])}</span>'
            f'<span>{len(p["tasks"])} task{"s" if len(p["tasks"]) != 1 else ""} · {mix}</span>'
            f"</span></th></tr>"
        )
        for t in p["tasks"]:
            lab = t["label"] or "?"
            body.append(
                '<tr class="task">'
                f'<td class="c-task">{E(t["name"])}'
                f'<span class="c-task__n">{t["n_results"]} results captured'
                + (
                    f' · {E(t["confidence"])} confidence' if t.get("confidence") else ""
                )
                + "</span></td>"
                f'<td class="c-dims">{dim_cell(t["scores"])}</td>'
                f'<td class="c-lab"><span class="chip chip--{lab.lower()}">{E(lab)}</span>'
                f'<span class="c-lab__n">{t["yes_count"]}/4</span></td>'
                f'<td class="c-res">{results_cell(t["key_results"])}</td>'
                "</tr>"
            )

    na_rows = "".join(
        f"<li><span class=\"na__cite\">{E(x['cite'])}</span>"
        f"<span class=\"na__title\">{E(x['title'])}</span>"
        f"<span class=\"na__type\">{E(x['study_type'])}</span>"
        f"<p>{E(x['reason'])}</p></li>"
        for x in na
    )

    page = PAGE.format(
        n_papers=len(papers),
        n_tasks=n_tasks,
        nC=nC,
        nS=nS,
        n_na=len(na),
        rows="".join(body),
        na_rows=na_rows,
    )
    OUT.write_text(page, encoding="utf-8")
    print(f"wrote {OUT} ({len(page):,} bytes)")


PAGE = """<title>Task Complexity Atlas</title>
<link rel="preconnect" href="https://fonts.googleapis.com">
<link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link rel="stylesheet" href="https://fonts.googleapis.com/css2?family=Newsreader:opsz,wght@6..72,400;6..72,500;6..72,600&family=IBM+Plex+Mono:wght@400;500&family=IBM+Plex+Sans:wght@400;500;600&display=swap">
<style>
:root {{
  --paper:#f6f7f9; --surface:#ffffff; --surface-2:#eef1f5;
  --ink:#14181e; --ink-2:#4a5361; --ink-3:#7b8595;
  --rule:#dce1e8; --rule-2:#c3ccd7;
  --accent:#1c5d63; --accent-soft:#e2eef0;
  --complex:#8a3a1e; --complex-soft:#f6e8e2;
  --shadow:0 1px 2px rgba(20,24,30,.05);
}}
@media (prefers-color-scheme: dark) {{
  :root:not([data-theme="light"]) {{
    --paper:#0f1317; --surface:#161b21; --surface-2:#1d242b;
    --ink:#e8ecf1; --ink-2:#a3aebc; --ink-3:#6e7a89;
    --rule:#252d36; --rule-2:#36414d;
    --accent:#63c1c8; --accent-soft:#102f34;
    --complex:#e2946e; --complex-soft:#37211a;
    --shadow:0 1px 2px rgba(0,0,0,.4);
  }}
}}
:root[data-theme="dark"] {{
  --paper:#0f1317; --surface:#161b21; --surface-2:#1d242b;
  --ink:#e8ecf1; --ink-2:#a3aebc; --ink-3:#6e7a89;
  --rule:#252d36; --rule-2:#36414d;
  --accent:#63c1c8; --accent-soft:#102f34;
  --complex:#e2946e; --complex-soft:#37211a;
  --shadow:0 1px 2px rgba(0,0,0,.4);
}}

*,*::before,*::after {{ box-sizing:border-box; }}
body {{
  margin:0; background:var(--paper); color:var(--ink);
  font-family:"IBM Plex Sans",-apple-system,BlinkMacSystemFont,"Segoe UI",sans-serif;
  font-size:15px; line-height:1.55; -webkit-font-smoothing:antialiased;
}}
.wrap {{ max-width:1180px; margin:0 auto; padding:56px 28px 96px; }}

/* ---- masthead ---- */
.mast {{ display:flex; flex-direction:column; gap:14px; margin-bottom:36px; }}
.eyebrow {{
  font-size:11.5px; letter-spacing:.13em; text-transform:uppercase;
  color:var(--accent); font-weight:600;
}}
h1 {{
  font-family:Newsreader,Georgia,serif; font-weight:500; font-size:clamp(34px,5vw,50px);
  line-height:1.08; letter-spacing:-.015em; margin:0; text-wrap:balance;
}}
.lede {{ max-width:64ch; color:var(--ink-2); font-size:16.5px; margin:0; }}
.lede em {{ color:var(--ink); font-style:normal; font-weight:500; }}

/* ---- stat strip ---- */
.stats {{
  display:flex; flex-wrap:wrap; gap:0; margin:30px 0 42px;
  border-top:1px solid var(--rule); border-bottom:1px solid var(--rule);
}}
.stat {{ padding:16px 26px 15px 0; margin-right:26px; border-right:1px solid var(--rule); }}
.stat:last-child {{ border-right:0; }}
.stat__n {{
  font-family:"IBM Plex Mono",ui-monospace,monospace; font-size:26px; font-weight:500;
  line-height:1.1; font-variant-numeric:tabular-nums; display:block;
}}
.stat__l {{ font-size:12px; color:var(--ink-3); letter-spacing:.04em; }}
.stat--c .stat__n {{ color:var(--complex); }}

/* ---- legend ---- */
.legend {{
  display:flex; flex-wrap:wrap; gap:8px 22px; align-items:center;
  padding:14px 18px; margin-bottom:26px;
  background:var(--surface); border:1px solid var(--rule); border-radius:3px;
  font-size:12.5px; color:var(--ink-2);
}}
.legend b {{ color:var(--ink); font-weight:600; }}
.legend__k {{ display:flex; align-items:center; gap:7px; }}

/* ---- table ---- */
.tablewrap {{ overflow-x:auto; border:1px solid var(--rule); border-radius:3px; background:var(--surface); }}
table {{ width:100%; min-width:900px; border-collapse:collapse; }}
thead th {{
  position:sticky; top:0; z-index:2; background:var(--surface-2);
  font-size:11px; letter-spacing:.1em; text-transform:uppercase; color:var(--ink-3);
  font-weight:600; text-align:left; padding:11px 16px; border-bottom:1px solid var(--rule-2);
  white-space:nowrap;
}}
tr.grp th {{
  text-align:left; padding:22px 16px 11px; border-top:2px solid var(--rule-2);
  background:var(--surface); vertical-align:baseline;
}}
tbody tr.grp:first-child th {{ border-top:0; }}
.grp__cite {{
  font-family:Newsreader,Georgia,serif; font-size:20px; font-weight:600;
  letter-spacing:-.005em; margin-right:11px;
}}
.grp__title {{ color:var(--ink-2); font-weight:400; font-size:14.5px; }}
.grp__meta {{
  display:flex; flex-wrap:wrap; gap:6px 14px; margin-top:6px;
  font-size:12px; color:var(--ink-3); font-weight:400; letter-spacing:.01em;
}}
.grp__meta span::after {{ content:""; }}
.grp__meta span + span {{ padding-left:14px; border-left:1px solid var(--rule); }}

tr.task td {{ padding:13px 16px; border-top:1px solid var(--rule); vertical-align:top; }}
tr.task:hover td {{ background:var(--surface-2); }}
.c-task {{ width:29%; font-weight:500; line-height:1.4; }}
.c-task__n {{
  display:block; margin-top:5px; font-size:11.5px; font-weight:400; color:var(--ink-3);
  font-family:"IBM Plex Mono",monospace;
}}
.c-dims {{ width:1%; white-space:nowrap; }}
.c-lab {{ width:1%; white-space:nowrap; }}
.c-res {{ width:auto; }}

/* dimension marks */
.dims {{ display:inline-flex; gap:3px; }}
.dim {{
  width:22px; height:22px; border-radius:2px; display:grid; place-items:center;
  font-family:"IBM Plex Mono",monospace; font-size:11px; font-weight:500;
  border:1px solid var(--rule-2);
}}
.dim--yes {{ background:var(--ink); border-color:var(--ink); color:var(--paper); }}
.dim--no  {{ background:transparent; color:var(--ink-3); }}
.dim--unk {{ background:repeating-linear-gradient(45deg,var(--rule),var(--rule) 2px,transparent 2px,transparent 4px); color:var(--ink-3); }}

.chip {{
  display:inline-block; padding:2.5px 9px; border-radius:2px;
  font-size:11.5px; font-weight:600; letter-spacing:.03em;
}}
.chip--complex {{ background:var(--complex-soft); color:var(--complex); border:1px solid var(--complex); }}
.chip--simple  {{ background:transparent; color:var(--ink-2); border:1px solid var(--rule-2); }}
.c-lab__n {{
  display:block; margin-top:5px; font-family:"IBM Plex Mono",monospace;
  font-size:11.5px; color:var(--ink-3); font-variant-numeric:tabular-nums;
}}

/* key results */
.kr {{ list-style:none; margin:0; padding:0; display:flex; flex-direction:column; gap:7px; }}
.kr li {{ display:grid; gap:1px; }}
.kr__o {{ font-size:12.5px; color:var(--ink-2); }}
.kr__e {{
  font-family:"IBM Plex Mono",monospace; font-size:12.5px; font-weight:500;
  color:var(--ink); font-variant-numeric:tabular-nums;
}}
.kr__c {{ font-size:11.5px; color:var(--ink-3); }}
.muted {{ color:var(--ink-3); }}

/* ---- no-task section ---- */
h2 {{
  font-family:Newsreader,Georgia,serif; font-weight:500; font-size:27px;
  margin:56px 0 6px; letter-spacing:-.01em;
}}
.sub {{ color:var(--ink-2); max-width:66ch; margin:0 0 22px; font-size:14.5px; }}
.na {{ list-style:none; margin:0; padding:0; display:grid; gap:12px; }}
.na li {{
  background:var(--surface); border:1px solid var(--rule); border-left:3px solid var(--rule-2);
  border-radius:3px; padding:14px 18px;
}}
.na__cite {{ font-family:Newsreader,Georgia,serif; font-size:17px; font-weight:600; margin-right:9px; }}
.na__title {{ color:var(--ink-2); font-size:13.5px; }}
.na__type {{
  font-family:"IBM Plex Mono",monospace; font-size:11px; color:var(--ink-3);
  margin-left:9px; padding:1px 6px; border:1px solid var(--rule); border-radius:2px;
}}
.na li p {{ margin:7px 0 0; font-size:13.5px; color:var(--ink-2); max-width:78ch; }}

/* ---- method ---- */
.method {{
  margin-top:52px; padding-top:26px; border-top:1px solid var(--rule);
  display:grid; gap:26px; grid-template-columns:repeat(auto-fit,minmax(258px,1fr));
}}
.method h3 {{
  font-size:11.5px; letter-spacing:.11em; text-transform:uppercase; color:var(--accent);
  margin:0 0 7px; font-weight:600;
}}
.method p {{ margin:0; font-size:13.5px; color:var(--ink-2); }}
.method code {{
  font-family:"IBM Plex Mono",monospace; font-size:12.5px;
  background:var(--surface-2); padding:1px 4px; border-radius:2px; color:var(--ink);
}}
a {{ color:var(--accent); }}
:focus-visible {{ outline:2px solid var(--accent); outline-offset:2px; }}
@media (prefers-reduced-motion:reduce) {{ *{{animation:none!important;transition:none!important}} }}
@media (max-width:640px) {{ .wrap {{ padding:36px 16px 64px; }} }}
</style>

<div class="wrap">
  <header class="mast">
    <span class="eyebrow">Generative AI &amp; productivity · task-level extraction</span>
    <h1>What task was actually measured?</h1>
    <p class="lede">Seventeen empirical studies of generative AI at work, read down to the
    <em>task</em> participants were actually given — then scored for complexity on four
    binary dimensions. A task is <em>complex</em> when it scores Yes on at least three.</p>
  </header>

  <div class="stats">
    <div class="stat"><span class="stat__n">{n_papers}</span><span class="stat__l">papers with a task</span></div>
    <div class="stat"><span class="stat__n">{n_tasks}</span><span class="stat__l">distinct tasks</span></div>
    <div class="stat stat--c"><span class="stat__n">{nC}</span><span class="stat__l">complex</span></div>
    <div class="stat"><span class="stat__n">{nS}</span><span class="stat__l">simple</span></div>
    <div class="stat"><span class="stat__n">{n_na}</span><span class="stat__l">assign no task</span></div>
  </div>

  <div class="legend">
    <span><b>Dimensions</b></span>
    <span class="legend__k"><span class="dim dim--yes"><span class="dim__l">K</span></span> Knowledge &amp; education</span>
    <span class="legend__k"><span class="dim dim--yes"><span class="dim__l">G</span></span> Goal &amp; path specification</span>
    <span class="legend__k"><span class="dim dim--yes"><span class="dim__l">I</span></span> Interdependence</span>
    <span class="legend__k"><span class="dim dim--yes"><span class="dim__l">R</span></span> Resources &amp; context</span>
    <span class="legend__k"><span class="dim dim--no"><span class="dim__l">K</span></span> scored No</span>
  </div>

  <div class="tablewrap">
    <table>
      <thead>
        <tr>
          <th scope="col">Task</th>
          <th scope="col">K·G·I·R</th>
          <th scope="col">Score</th>
          <th scope="col">Key results</th>
        </tr>
      </thead>
      <tbody>
        {rows}
      </tbody>
    </table>
  </div>

  <h2>Papers that assign no task</h2>
  <p class="sub">Not failures of extraction. These randomize <em>access to a tool</em>, or
  observe naturally occurring work, or review a literature — so there is no assigned task
  whose demands could be scored. Recording that is more useful than inventing one.</p>
  <ul class="na">{na_rows}</ul>

  <div class="method">
    <div>
      <h3>Blinded scoring</h3>
      <p>Extraction and classification are separate agents. The extractor reads the paper but
      never the rubric, so it cannot shape evidence to flatter a score. The classifier reads
      only the extraction and the rubric, never the paper.</p>
    </div>
    <div>
      <h3>Key results</h3>
      <p>First reported headline estimates, one per distinct outcome — not the authors' own
      summary of their contribution. Full result sets, with page-cited quotes, live in each
      workspace's <code>extraction.json</code>.</p>
    </div>
    <div>
      <h3>Verification</h3>
      <p>All records are internally consistent, and 470 of 484 page-cited quotes were machine
      verified against the page they cite. The residue is table rows reconstructed from
      column-interleaved text, one scanned image, and sentences spanning a page break.</p>
    </div>
    <div>
      <h3>Known gap</h3>
      <p>Noy, Caplin, Dell'Acqua 2023, Choi 2023 and Schwarcz keep their participant-facing
      instrument in an online appendix absent from the PDF. Those tasks are scored from
      authors' descriptions, and carry lower extraction confidence.</p>
    </div>
  </div>
</div>
"""


if __name__ == "__main__":
    build()
