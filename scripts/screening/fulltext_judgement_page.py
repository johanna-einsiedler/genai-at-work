#!/usr/bin/env python3
"""An offline page for judging a few papers from their full text against the Work experiments criteria.

    python3 -m scripts.screening.fulltext_judgement_page --ids FILE [--out PATH] [--title TEXT]

One card per paper: title, links (the PDF on disk when there is one, the paper's page), the
abstract, the coders' abstract-stage labels and adjudication note, and, for reference, the
full-text model's reading (probability per criterion, its reason, a few of its quotes). The
reviewer records for each criterion whether the paper meets it, and a note; the page keeps the
answers in the browser and exports them as CSV.
"""

import argparse
import html
import json
import sys
from pathlib import Path

if __package__ in (None, ""):
    sys.path.insert(0, str(Path(__file__).resolve().parents[2]))
    __package__ = "scripts.screening"

from .common import CRITERIA, SCREEN, load_pool, read_csv, tri  # noqa: E402
from .metalens_preset import HELP  # noqa: E402

ROOT = Path(__file__).resolve().parents[2]
from ..paths import FULLTEXT_T1 as FULL, PDFS, PDF_DIR, TXT_DIR  # noqa: E402


def page_link(e):
    d = (e.get("doi") or "").lower()
    if d.startswith("10.2139/ssrn."):
        return f"https://papers.ssrn.com/sol3/papers.cfm?abstract_id={d.split('ssrn.')[1]}"
    return f"https://doi.org/{e['doi']}" if e.get("doi") else (e.get("url") or "")


def main() -> int:
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--ids", required=True)
    ap.add_argument("--out", default=str(SCREEN / "labelling" / "fulltext_judgement.html"))
    ap.add_argument("--title", default="Full-text judgement: Work experiments")
    a = ap.parse_args()
    ids = [x for x in Path(a.ids).read_text().split() if x]
    pool = load_pool()
    long = {}
    for r in read_csv(SCREEN / "labels_long.csv"):
        long.setdefault(r["record_id"], []).append(r)
    ref = {r["record_id"]: r for r in read_csv(SCREEN / "labels_reference.csv")}
    adj = {r["record_id"]: r for r in read_csv(SCREEN / "adjudication.csv")}
    model = {}
    if (FULL / "fulltext_scores.jsonl").exists():
        for line in (FULL / "fulltext_scores.jsonl").open():
            r = json.loads(line)
            if r.get("status") == "done":
                model[r["record_id"]] = r
    crits = CRITERIA["T1"]
    show = lambda v: tri(v) or "–"
    cards = []
    for i, rid in enumerate(ids, 1):
        e = pool.get(rid, {})
        pdf = PDF_DIR / f"{rid}.pdf"
        links = [f'<a href="{html.escape(page_link(e))}" target="_blank" rel="noopener">paper page</a>']
        if pdf.exists():
            links.insert(0, f'<a href="file://{html.escape(str(pdf))}" target="_blank">PDF on disk</a>')
        else:
            links.append("<span class=warn>no PDF on disk: open the paper page</span>")
        head = "".join(f"<th>{html.escape(HELP[c][0])}</th>" for c in crits)
        rows = "".join(f"<tr><td>{html.escape(x['labeler'])}</td>"
                       + "".join(f"<td class='{show(x.get(c))}'>{show(x.get(c))}</td>" for c in crits) + "</tr>"
                       for x in long.get(rid, []))
        rows += ("<tr class=ref><td>reference (abstract)</td>"
                 + "".join(f"<td class='{show(ref.get(rid, {}).get(c))}'>{show(ref.get(rid, {}).get(c))}</td>" for c in crits)
                 + "</tr>")
        m = model.get(rid)
        if m:
            rows += ("<tr class=model><td>full-text model, probability</td>"
                     + "".join(f"<td>{m['judge'][c]:.2f}</td>" for c in crits) + "</tr>")
            quotes = []
            for c in crits:
                qs = [q for q in m["quotes"] if q["criterion"] == c and q["check"] != "not_found"][:2]
                for q in qs:
                    quotes.append(f"<li><b>{html.escape(HELP[c][0])}</b> ({q['side']}, p. {q['page']}): "
                                  f"“{html.escape((q['quote'] or '')[:300])}”</li>")
            reasons = "".join(f"<li><b>{html.escape(HELP[c][0])}:</b> {html.escape(m['reasons_extractor'].get(c, ''))}</li>"
                              for c in crits)
            mod = (f"<details><summary>Full-text model's reading (score {m['score']:.2f}) — for reference only</summary>"
                   f"<ul>{reasons}</ul><p class=muted>Some of its quotes:</p><ul>{''.join(quotes)}</ul></details>")
        else:
            mod = "<p class=muted>No full-text model reading for this paper.</p>"
        note = (adj.get(rid, {}).get("rationale") or "").strip()
        decisions = "".join(
            f"<div class=crit><span>{html.escape(HELP[c][0])}</span>"
            f"<label><input type=radio name='{rid}:{c}' value=true> met</label>"
            f"<label><input type=radio name='{rid}:{c}' value=false> not met</label></div>" for c in crits)
        cards.append(f"""
<section class=card data-rid="{rid}">
  <div class=top><span class=n>{i}</span>{html.escape(e.get('title') or rid)} <span class=rid>{rid}</span></div>
  <p class=links>{' &middot; '.join(links)}</p>
  <p class=abs>{html.escape(e.get('abstract') or '(no abstract)')}</p>
  <table class=labels><thead><tr><th></th>{head}</tr></thead><tbody>{rows}</tbody></table>
  {f'<p class=adj><b>Adjudication note:</b> {html.escape(note)}</p>' if note else ''}
  {mod}
  <div class=dec><b>Your judgement from the full text</b>{decisions}
    <input type=text class=txt placeholder="note: what decides it (section, page)"></div>
</section>""")
    data = json.dumps({"ids": ids, "crits": crits})
    page = f"""<!doctype html><html><head><meta charset="utf-8"><title>{html.escape(a.title)}</title>
<style>
body{{font:14px/1.45 system-ui,sans-serif;margin:0;background:#f6f6f4;color:#222}}
.bar{{position:sticky;top:0;background:#fff;border-bottom:1px solid #ccc;padding:10px 18px;z-index:2}} button{{margin-left:8px}}
main{{max-width:980px;margin:0 auto;padding:16px}}
.card{{background:#fff;border:1px solid #ddd;border-radius:8px;padding:14px 16px;margin-bottom:16px;border-left:5px solid #c0c0c0}}
.card.done{{border-left-color:#2e7d32}}
.top{{font-size:15px;font-weight:600}} .n{{color:#888;margin-right:6px}} .rid{{font:12px ui-monospace,monospace;color:#999;font-weight:400}}
.links{{margin:4px 0 8px}} .warn{{color:#b00020}} .abs{{margin:0 0 10px}} .muted{{color:#666}}
table.labels{{border-collapse:collapse;margin:6px 0 10px;font-size:13px}} table.labels th,table.labels td{{border:1px solid #e3e3e3;padding:3px 8px;text-align:center}}
table.labels td:first-child{{text-align:left;color:#555}} tr.ref td{{font-weight:600;background:#fafafa}} tr.model td{{color:#555;font-style:italic}}
td.true{{color:#2e7d32}} td.false{{color:#b00020}} td.unclear{{color:#8a6d00}}
details{{margin:6px 0 10px}} summary{{cursor:pointer;color:#444}}
.dec{{background:#f3f7fb;border:1px solid #d8e4ef;border-radius:6px;padding:8px 10px}}
.crit{{display:flex;gap:14px;align-items:center;margin:4px 0}} .crit span{{width:330px}} .txt{{width:100%;margin-top:6px;padding:5px}}
</style></head><body>
<div class=bar><b>{html.escape(a.title)}</b> <span id=count></span><button id=csv>Export CSV</button>
<div class=muted style="font-size:13px;margin-top:4px">For each paper, judge the four criteria from the full text: does the paper meet them?
The coders' abstract labels and the model's full-text reading are shown for reference. Answers stay in this browser.</div></div>
<main>{"".join(cards)}</main>
<script>
const D={data}; const K='fulltext_judgement:'+location.pathname.split('/').pop();
let st=JSON.parse(localStorage.getItem(K)||'{{}}');
const cards=[...document.querySelectorAll('.card')];
function save(){{localStorage.setItem(K,JSON.stringify(st));paint()}}
function paint(){{let n=0;for(const c of cards){{const s=st[c.dataset.rid]||{{}};const ok=D.crits.every(k=>s[k]);c.classList.toggle('done',ok);if(ok)n++}}
 document.getElementById('count').textContent=n+' of '+cards.length+' judged'}}
for(const c of cards){{const id=c.dataset.rid;st[id]=st[id]||{{}};
 for(const r of c.querySelectorAll('input[type=radio]')){{const k=r.name.split(':')[1];if(st[id][k]===r.value)r.checked=true;
  r.addEventListener('change',()=>{{st[id][k]=r.value;save()}})}}
 const t=c.querySelector('.txt');t.value=st[id].note||'';t.addEventListener('input',()=>{{st[id].note=t.value;save()}})}}
document.getElementById('csv').addEventListener('click',()=>{{
 const q=v=>'"'+String(v??'').replace(/"/g,'""')+'"';
 const lines=['record_id,'+D.crits.join(',')+',meets_all,note'];
 for(const id of D.ids){{const s=st[id]||{{}};const all=D.crits.every(k=>s[k]==='true')?'yes':(D.crits.some(k=>s[k]==='false')?'no':'');
  lines.push([id,...D.crits.map(k=>s[k]||''),all,s.note||''].map(q).join(','))}}
 const a=document.createElement('a');a.href=URL.createObjectURL(new Blob([lines.join('\\n')+'\\n'],{{type:'text/csv'}}));
 a.download='fulltext_judgement.csv';a.click()}});
paint();
</script></body></html>"""
    out = Path(a.out)
    out.parent.mkdir(parents=True, exist_ok=True)
    out.write_text(page, encoding="utf-8")
    print(f"{len(ids)} papers -> {out}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
