#!/usr/bin/env python3
"""An offline page for deciding on a list of suggested label corrections.

    python3 -m scripts.screening.label_review_page [--review screening/abstract/t3_label_review.csv]

One card per record: title and link, the abstract, each coder's labels, the reference labels
and the adjudication note, the suggested change with the rule behind it. The reviewer accepts
the suggestion, keeps the reference as it is, or records another decision with a note; the
page remembers the decisions in the browser and exports them as CSV, which
correct_adjudication.py's corrections file takes up.
"""

import argparse
import csv
import html
import json
import sys
from pathlib import Path

if __package__ in (None, ""):
    sys.path.insert(0, str(Path(__file__).resolve().parents[2]))
    __package__ = "scripts.screening"

from ..paths import ABSTRACT_T3  # noqa: E402
from .common import CRITERIA, SCREEN, load_pool, read_csv, tri  # noqa: E402
from .metalens_preset import HELP  # noqa: E402

TIER = {"t3": "T3", "t1": "T1"}


def main() -> int:
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--review", default=str(ABSTRACT_T3 / "t3_label_review.csv"))
    ap.add_argument("--tier", default="T3")
    ap.add_argument("--out", default=str(ABSTRACT_T3 / "labelling" / "t3_label_review.html"))
    a = ap.parse_args()
    rows = read_csv(a.review)
    pool = load_pool()
    long = {}
    for r in read_csv(SCREEN / "labels_long.csv"):
        long.setdefault(r["record_id"], []).append(r)
    ref = {r["record_id"]: r for r in read_csv(SCREEN / "labels_reference.csv")}
    adj = {r["record_id"]: r for r in read_csv(SCREEN / "adjudication.csv")}
    crits = CRITERIA[a.tier]
    show = lambda v: {"true": "true", "false": "false", "unclear": "unclear"}.get(tri(v) or "", "–")

    def cell(v):
        v = show(v)
        return f'<td class="v {v}">{v}</td>'

    cards = []
    for i, r in enumerate(rows, 1):
        rid = r["record_id"]
        e = pool.get(rid, {})
        link = f"https://doi.org/{e['doi']}" if e.get("doi") else (e.get("url") or "")
        head = "".join(f"<th>{html.escape(HELP[c][0])}</th>" for c in crits)
        trs = "".join(f"<tr><td>{html.escape(x['labeler'])}</td>{''.join(cell(x.get(c)) for c in crits)}</tr>"
                      for x in long.get(rid, []))
        trs += f"<tr class=ref><td>reference</td>{''.join(cell(ref.get(rid, {}).get(c)) for c in crits)}</tr>"
        note = (adj.get(rid, {}).get("rationale") or "").strip()
        cards.append(f"""
<section class="card" data-rid="{rid}">
  <div class="top"><span class="n">{i}</span>
    <a href="{html.escape(link)}" target="_blank" rel="noopener">{html.escape(e.get('title') or rid)}</a>
    <span class="rid">{rid}</span></div>
  <p class="meta">{html.escape(str(e.get('venue') or ''))} {html.escape(str(e.get('date') or '')[:4])}</p>
  <p class="abs">{html.escape(e.get('abstract') or '(no abstract)')}</p>
  <table class="labels"><thead><tr><th></th>{head}</tr></thead><tbody>{trs}</tbody></table>
  {f'<p class="adj"><b>Adjudication note:</b> {html.escape(note)}</p>' if note else ''}
  <div class="sugg"><b>Suggested:</b> {html.escape(r['suggested_verdict'])} &middot; {html.escape(r['suggested_change'])}<br>
    <b>Rule:</b> {html.escape(r['rule'])}<br><span class="note">{html.escape(r['note'])}</span></div>
  <div class="dec">
    <label><input type="radio" name="d{i}" value="accept"> accept the suggestion</label>
    <label><input type="radio" name="d{i}" value="keep"> keep the reference as it is</label>
    <label><input type="radio" name="d{i}" value="other"> other (say what in the note)</label>
    <input type="text" class="txt" placeholder="note (required for 'other')">
  </div>
</section>""")
    data = json.dumps([{"record_id": r["record_id"], "suggested_change": r["suggested_change"],
                        "suggested_verdict": r["suggested_verdict"]} for r in rows])
    page = f"""<!doctype html><html><head><meta charset="utf-8"><title>Label review: Labour market effects</title>
<style>
body{{font:14px/1.45 system-ui,sans-serif;margin:0;background:#f6f6f4;color:#222}}
.bar{{position:sticky;top:0;background:#fff;border-bottom:1px solid #ccc;padding:10px 18px;z-index:2}}
.bar b{{margin-right:10px}} button{{margin-left:8px}}
main{{max-width:980px;margin:0 auto;padding:16px}}
.card{{background:#fff;border:1px solid #ddd;border-radius:8px;padding:14px 16px;margin-bottom:16px}}
.card.done{{border-left:5px solid #2e7d32}} .card.todo{{border-left:5px solid #c0c0c0}}
.top{{font-size:15px;font-weight:600}} .n{{color:#888;margin-right:6px}} .rid{{font:12px ui-monospace,monospace;color:#999;margin-left:8px;font-weight:400}}
.meta{{color:#777;margin:2px 0 8px}} .abs{{margin:0 0 10px}}
table.labels{{border-collapse:collapse;margin:6px 0 10px;font-size:13px}} table.labels th,table.labels td{{border:1px solid #e3e3e3;padding:3px 8px;text-align:center}}
table.labels td:first-child{{text-align:left;color:#555}} tr.ref td{{font-weight:600;background:#fafafa}}
td.v.true{{color:#2e7d32}} td.v.false{{color:#b00020}} td.v.unclear{{color:#8a6d00}}
.adj{{color:#444;font-size:13px}} .sugg{{background:#fff8e1;border:1px solid #f1e3b0;border-radius:6px;padding:8px 10px;margin:8px 0}}
.note{{color:#555;font-size:13px}} .dec label{{display:inline-block;margin-right:16px}} .dec .txt{{width:100%;margin-top:6px;padding:5px}}
</style></head><body>
<div class="bar"><b>Label review — Labour market effects</b><span id="count"></span>
<button id="csv">Export CSV</button><button id="hide">Hide decided</button>
<div style="color:#555;font-size:13px;margin-top:4px">Each card shows the coders' labels, the reference and a suggested change with the rule behind it.
Decide on each; decisions stay in this browser. Export the CSV when done.</div></div>
<main>{"".join(cards)}</main>
<script>
const ROWS={data}; const K='label_review_t3';
let st=JSON.parse(localStorage.getItem(K)||'{{}}');
const cards=[...document.querySelectorAll('.card')]; let hide=false;
function save(){{localStorage.setItem(K,JSON.stringify(st));paint()}}
function paint(){{let n=0;for(const c of cards){{const s=st[c.dataset.rid]||{{}};const ok=s.d&&(s.d!=='other'||(s.note||'').trim());
 c.classList.toggle('done',!!ok);c.classList.toggle('todo',!ok);if(ok)n++;c.style.display=(hide&&ok)?'none':'';}}
 document.getElementById('count').textContent=n+' of '+cards.length+' decided';}}
for(const c of cards){{const id=c.dataset.rid;const s=st[id]||{{}};
 for(const r of c.querySelectorAll('input[type=radio]')){{if(s.d===r.value)r.checked=true;
  r.addEventListener('change',()=>{{st[id]=Object.assign(st[id]||{{}},{{d:r.value}});save()}})}}
 const t=c.querySelector('.txt');t.value=s.note||'';t.addEventListener('input',()=>{{st[id]=Object.assign(st[id]||{{}},{{note:t.value}});save()}})}}
document.getElementById('hide').addEventListener('click',e=>{{hide=!hide;e.target.textContent=hide?'Show all':'Hide decided';paint()}});
document.getElementById('csv').addEventListener('click',()=>{{
 const q=v=>'"'+String(v??'').replace(/"/g,'""')+'"';
 const lines=['record_id,decision,suggested_verdict,suggested_change,note'];
 for(const r of ROWS){{const s=st[r.record_id]||{{}};lines.push([r.record_id,s.d||'',r.suggested_verdict,r.suggested_change,s.note||''].map(q).join(','))}}
 const a=document.createElement('a');a.href=URL.createObjectURL(new Blob([lines.join('\\n')+'\\n'],{{type:'text/csv'}}));
 a.download='t3_label_review_decisions.csv';a.click()}});
paint();
</script></body></html>"""
    out = Path(a.out)
    out.parent.mkdir(parents=True, exist_ok=True)
    out.write_text(page, encoding="utf-8")
    print(f"{len(rows)} records -> {out}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
