#!/usr/bin/env python3
"""Build the dashboard page from the canonical dataset and the PPI estimates.

    python3 -m scripts.extraction.dashboard [--out labeling/dashboard.html]

One self-contained HTML file (no external libraries): the state of the pipeline (papers per
stage and stratum), the headline statistics with their prediction-powered intervals, the
classical interval, lambda and the labelled-paper count (cells with too few labelled papers
show the model value with the ai_only badge and no interval), mean g by category, a searchable
table of papers with their tasks and main rows, the synthesis drafts, and the validation
status. Open it in a browser; publish it as a private page when it is to be shared.
"""

import argparse
import csv
import html
import json
import math
import sys
from pathlib import Path

if __package__ in (None, ""):
    sys.path.insert(0, str(Path(__file__).resolve().parents[2]))
    __package__ = "scripts.extraction"

from . import taxonomy as T  # noqa: E402

DATASET = T.EXTRACTION / "dataset"
RESULTS = T.EXTRACTION
OUT = RESULTS / "dashboard.html"


def rows(path):
    if not Path(path).exists():
        return []
    with Path(path).open(encoding="utf-8") as f:
        return list(csv.DictReader(f))


def num(x):
    try:
        v = float(x)
        return None if math.isnan(v) else v
    except (TypeError, ValueError):
        return None


def build():
    papers = rows(DATASET / "papers.csv")
    study = {r["record_id"]: r for r in rows(DATASET / "study.csv")}
    tasks = rows(DATASET / "tasks.csv")
    results = rows(DATASET / "results.csv")
    checks = rows(DATASET / "checks.csv")
    frame = rows(T.EXTRACTION / "sampling_frame.csv")
    est = json.loads((RESULTS / "ppi_estimates.json").read_text()).get("estimates", []) if (RESULTS / "ppi_estimates.json").exists() else []
    synth = []
    sdir = RESULTS / "synthesis"
    if sdir.exists():
        for p in sorted(sdir.glob("*.md")):
            if p.name != "index.md":
                txt = p.read_text(encoding="utf-8")
                synth.append({"name": p.stem, "title": txt.splitlines()[0].lstrip("# ").strip(), "text": txt.split("\n## Statements")[0].split("\n", 2)[-1].strip()})
    labelled = rows(RESULTS / "papers_labelled.csv")
    main_rows = [r for r in results if r.get("is_main") in ("1", "True", "true") and r.get("vs_arm")]
    data = {
        "generated": __import__("time").strftime("%Y-%m-%d %H:%M"),
        "schema": T.schema_hash(),
        "stages": {s: sum(1 for p in papers if p["stage"] == s) for s in ("extracted", "imported", "reviewed")},
        "strata": {s: sum(1 for f in frame if f["stratum"] == s) for s in ("T", "U", "R")},
        "sampled": sum(1 for f in frame if f["stratum"] == "U" and f["sampled"] == "1"),
        "reviewed": len({p["record_id"] for p in labelled if p.get("reviewed") == "1"}),
        "n_tasks": len(tasks), "n_results": len(results), "n_g": sum(1 for r in results if num(r.get("g")) is not None),
        "routed": sum(1 for p in papers if p.get("human_review") == "1"),
        "estimates": [{k: e.get(k) for k in ("id", "label", "kind", "N", "n_labelled_random", "model_only", "theta", "se", "ci", "classical", "classical_ci", "lam", "G", "n_eff", "badge")} for e in est],
        "papers": [{"record_id": p["record_id"], "title": p.get("title", ""), "stage": p["stage"], "stratum": p.get("stratum", ""),
                    "routed": p.get("human_review") == "1", "why": p.get("human_review_why", ""), "n_tasks": p.get("n_tasks"), "n_results": p.get("n_results"),
                    "year": study.get(p["record_id"], {}).get("year", ""), "design": study.get(p["record_id"], {}).get("research_design", ""),
                    "population": study.get(p["record_id"], {}).get("sample_population_type", ""), "n": study.get(p["record_id"], {}).get("sample_size", ""),
                    "summary": study.get(p["record_id"], {}).get("summary", ""),
                    "tasks": [{"task_id": t["task_id"], "name": t.get("task_name", ""), "label": t.get("task_label", ""), "design": study.get(p["record_id"], {}).get("research_design", ""),
                               "complex": t.get("complex_model", "")} for t in tasks if t["record_id"] == p["record_id"]],
                    "main": [{"task": r["task_id"], "arm": r["arm"], "measure": r["measure"], "subgroup": r.get("subgroup", ""), "effect": r.get("effect_reported", ""),
                              "g": num(r.get("g")), "finding": r.get("finding_type", ""), "contrast": r.get("contrast_type", ""),
                              "cls": r.get("outcome_class", "")} for r in main_rows if r["record_id"] == p["record_id"]],
                    "fails": sum(1 for c in checks if c["record_id"] == p["record_id"] and c["severity"] == "fail")} for p in papers],
        "by_category": {},
        "synthesis": synth,
    }
    for field in ("outcome_class", "measured_on", "task_label", "ai_role", "sample_expertise", "research_design", "finding_type"):
        groups = {}
        for r in main_rows:
            g = num(r.get("g"))
            if g is None or r.get("contrast_type") != "ai_vs_no_ai":
                continue
            if field not in ("outcome_class", "measured_on") and r.get("outcome_class") != "performance":
                continue
            groups.setdefault(r.get(field) or "?", []).append((r["record_id"], g))
        data["by_category"][field] = [{"value": k, "papers": len({x[0] for x in v}), "rows": len(v), "mean_g": sum(x[1] for x in v) / len(v)}
                                      for k, v in sorted(groups.items(), key=lambda kv: -len(kv[1]))]
    return data


PAGE = """<!doctype html>
<html lang="en"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width, initial-scale=1">
<title>GenAI at work — extraction dashboard</title>
<style>
:root{--bg:#fbfaf7;--fg:#1d1d1b;--mut:#6b6a66;--line:#e2dfd7;--acc:#1f5f8b;--ok:#2d7d46;--warn:#b7791f;--bad:#b23a3a;--card:#fff}
@media (prefers-color-scheme: dark){:root:not([data-theme=light]){--bg:#15161a;--fg:#ecebe6;--mut:#a5a39c;--line:#2d2f36;--acc:#7fb3dd;--ok:#6cc48a;--warn:#e0b25c;--bad:#e07a7a;--card:#1d1f25}}
body{margin:0;background:var(--bg);color:var(--fg);font:15px/1.5 -apple-system,Segoe UI,Helvetica,Arial,sans-serif;padding:0 16px 48px}
main{max-width:1100px;margin:0 auto}h1{font-size:1.5rem;margin:24px 0 4px}h2{font-size:1.15rem;margin:32px 0 8px;border-bottom:1px solid var(--line);padding-bottom:4px}
.mut{color:var(--mut)}.cards{display:grid;grid-template-columns:repeat(auto-fit,minmax(150px,1fr));gap:10px}
.card{background:var(--card);border:1px solid var(--line);border-radius:8px;padding:10px 12px}.card b{font-size:1.4rem;display:block}
table{border-collapse:collapse;width:100%;font-size:14px}th,td{text-align:left;padding:6px 8px;border-bottom:1px solid var(--line);vertical-align:top}
th{color:var(--mut);font-weight:600}td.num,th.num{text-align:right;font-variant-numeric:tabular-nums}
.badge{display:inline-block;font-size:11px;padding:1px 6px;border-radius:10px;border:1px solid var(--line);color:var(--mut)}
.badge.ppi{color:var(--ok);border-color:var(--ok)}.badge.ai_only{color:var(--warn);border-color:var(--warn)}.badge.bad{color:var(--bad);border-color:var(--bad)}
.bar{height:10px;background:var(--acc);border-radius:3px;display:inline-block;vertical-align:middle}
input[type=search]{width:100%;max-width:420px;padding:6px 8px;border:1px solid var(--line);border-radius:6px;background:var(--card);color:var(--fg)}
details{margin:4px 0}summary{cursor:pointer}.small{font-size:13px}.wrap{overflow-x:auto}
pre{white-space:pre-wrap;font:inherit}
</style></head><body><main>
<h1>GenAI at work — extraction dashboard</h1>
<div class="mut" id="gen"></div>
<h2>Pipeline</h2><div class="cards" id="cards"></div>
<h2>Headline statistics</h2>
<p class="mut small">Prediction-powered estimates: the model's value on every paper, corrected by the coders' labels on the random validation sample; λ is the weight the model gets (0 = labelled papers only). A cell with fewer than five labelled random papers shows the model value only (<span class="badge ai_only">ai_only</span>).</p>
<div class="wrap"><table id="est"><thead><tr><th>statistic</th><th class="num">model only</th><th class="num">classical [CI]</th><th class="num">PPI [CI]</th><th class="num">λ</th><th class="num">n / N</th><th></th></tr></thead><tbody></tbody></table></div>
<h2>Mean g by category (main AI-vs-no-AI rows; work-performance outcomes except in the first block)</h2><div id="cats"></div>
<h2>Papers</h2><input type="search" id="q" placeholder="search title, task, measure…"><div class="wrap"><table id="papers"><thead><tr><th>paper</th><th>stage</th><th>design</th><th class="num">n</th><th>tasks</th><th>main rows</th><th></th></tr></thead><tbody></tbody></table></div>
<h2>Synthesis drafts</h2><div id="synth" class="small"></div>
</main>
<script id="data" type="application/json">__DATA__</script>
<script>
const D=JSON.parse(document.getElementById('data').textContent);
const f=(x,d=2)=>x==null||Number.isNaN(x)?'–':Number(x).toFixed(d);
document.getElementById('gen').textContent=`generated ${D.generated} · taxonomy schema ${D.schema}`;
const cards=[['papers extracted',D.stages.extracted+D.stages.imported+D.stages.reviewed],['reviewed by a coder',D.reviewed],['routed by the checks',D.routed],['tasks',D.n_tasks],['result rows',D.n_results],['rows with g',D.n_g],['frame T / U / R',`${D.strata.T} / ${D.strata.U} / ${D.strata.R}`],['blind sample drawn',D.sampled]];
document.getElementById('cards').innerHTML=cards.map(([k,v])=>`<div class="card"><b>${v}</b><span class="mut">${k}</span></div>`).join('');
const tb=document.querySelector('#est tbody');
tb.innerHTML=D.estimates.filter(e=>!e.id.startsWith('share_')||e.id==='share_positive_main').map(e=>`<tr><td>${e.label}</td><td class="num">${f(e.model_only)}</td><td class="num">${f(e.classical)} [${f(e.classical_ci?.[0])}, ${f(e.classical_ci?.[1])}]</td><td class="num">${f(e.theta)} [${f(e.ci?.[0])}, ${f(e.ci?.[1])}]</td><td class="num">${f(e.lam)}</td><td class="num">${e.n_labelled_random} / ${e.N}</td><td><span class="badge ${e.badge}">${e.badge}</span></td></tr>`).join('')||'<tr><td colspan=7 class="mut">no estimates yet</td></tr>';
const cats=document.getElementById('cats');
for(const [field,items] of Object.entries(D.by_category)){const max=Math.max(0.1,...items.map(i=>Math.abs(i.mean_g)));cats.innerHTML+=`<h3 class="small" style="margin:12px 0 4px">${field}</h3><table class="small">`+items.map(i=>`<tr><td style="width:40%">${i.value}</td><td class="num" style="width:12%">${f(i.mean_g)}</td><td><span class="bar" style="width:${Math.round(Math.abs(i.mean_g)/max*200)}px;opacity:${i.mean_g<0?.5:1}"></span></td><td class="num mut">${i.papers} papers, ${i.rows} rows</td></tr>`).join('')+'</table>';}
const pt=document.querySelector('#papers tbody');
function render(q){q=(q||'').toLowerCase();pt.innerHTML=D.papers.filter(p=>!q||JSON.stringify(p).toLowerCase().includes(q)).map(p=>`<tr><td><b>${p.title}</b><div class="mut small">${p.record_id} · ${p.year} · ${p.population}${p.summary?`<details><summary>summary</summary><pre>${p.summary}</pre></details>`:''}</div></td><td>${p.stage}${p.stratum?` <span class="badge">${p.stratum}</span>`:''}${p.routed?` <span class="badge bad" title="${p.why}">routed</span>`:''}</td><td>${p.design}</td><td class="num">${p.n}</td><td class="small">${p.tasks.map(t=>`${t.task_id} ${t.name} <span class="mut">(${t.label}; ${t.design}${t.complex==='1'||t.complex==='True'?'; complex':''})</span>`).join('<br>')}</td><td class="small">${p.main.map(m=>`${m.task}/${m.arm} ${m.measure}${m.subgroup&&m.subgroup!=='full sample'?` [${m.subgroup}]`:''}: ${m.effect||''}${m.g!=null?` <span class="mut">g=${f(m.g)}</span>`:''}${m.cls&&m.cls!=='performance'?` <span class="badge">${m.cls}</span>`:''}`).join('<br>')}</td><td>${p.fails?`<span class="badge bad">${p.fails} checks</span>`:''}</td></tr>`).join('');}
render('');document.getElementById('q').addEventListener('input',e=>render(e.target.value));
document.getElementById('synth').innerHTML=D.synthesis.map(s=>`<details><summary>${s.title}</summary><pre>${s.text}</pre></details>`).join('')||'<span class="mut">no drafts yet</span>';
</script></body></html>
"""


def main() -> int:
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--out", default=str(OUT))
    a = ap.parse_args()
    data = build()
    page = PAGE.replace("__DATA__", json.dumps(data, ensure_ascii=False).replace("</", "<\\/"))
    Path(a.out).write_text(page, encoding="utf-8")
    print(f"dashboard: {len(data['papers'])} papers, {len(data['estimates'])} estimates, {len(data['synthesis'])} drafts -> {a.out}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
