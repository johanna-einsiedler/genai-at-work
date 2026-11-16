#!/usr/bin/env python3
"""An offline page for adjudicating one labelling batch from the coders' export files.

    python3 -m scripts.screening.batch_review_page [--exports archive/screening/abstract/T3/batch2/labelling/batch2]
                                                   [--review archive/screening/abstract/T3/batch2/t3_label_review_batch2.csv]

Unlike label_review_page.py, which reads the collected label sheets and the adjudicated
reference, this page reads the coders' JSON exports of one batch directly (the newest file per
coder) and a review file of suggestions (record_id, group, suggested_cells, suggested_verdict,
rule, note; cells are one letter per criterion, t / f / u / -). One card per suggested record,
grouped: open (a judgement call), settled (a rule decides, confirm), reason (the verdict is
agreed, the suggestion puts the reason on the first failing criterion; accept the group in one
click). The reviewer takes the suggestion, one coder's labels, or another decision with a note;
decisions stay in the browser and export as CSV (record_id, group, decision, final_cells,
verdict, note) for the reference sheet.
"""

import argparse
import glob
import html
import json
import sys
from pathlib import Path

if __package__ in (None, ""):
    sys.path.insert(0, str(Path(__file__).resolve().parents[2]))
    __package__ = "scripts.screening"

from ..paths import ABSTRACT_T3, ARCHIVE  # noqa: E402
from .common import CRITERIA, load_pool, read_csv, tri  # noqa: E402
from .metalens_preset import HELP  # noqa: E402

SYM = {"true": "t", "false": "f", "unclear": "u"}
GROUPS = [("open", "Open: a judgement call", "The suggestion is my best reading; the abstract is reproduced in full."),
          ("settled", "Settled by a rule: confirm", "A rule agreed in batch 1 or in your notes decides these; accept, or say otherwise."),
          ("reason", "Reason only: the verdict is agreed", "Both coders exclude; the suggested cells put the reason on the first failing criterion, so the exclusion codes compare across coders. Accept the group, or open a card to change one.")]


def newest_exports(folder):
    """{coder: {record_id: record}} from the newest export file of each coder in the folder."""
    out = {}
    for f in sorted(glob.glob(str(Path(folder) / "labels_*.json"))):
        d = json.loads(Path(f).read_text(encoding="utf-8"))
        out[d.get("coder") or Path(f).stem.split("_")[1]] = {r["record_id"]: r for r in d["records"]}   # sorted: the newest wins
    return out


def cells_of(rec, crits):
    return "".join(SYM.get(tri(rec.get(c)) or "", "-") for c in crits)


def main() -> int:
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--exports", default=str(ARCHIVE / "screening" / "abstract" / "T3" / "batch2" / "labelling" / "batch2"))
    ap.add_argument("--review", default=str(ARCHIVE / "screening" / "abstract" / "T3" / "batch2" / "t3_label_review_batch2.csv"))
    ap.add_argument("--tier", default="T3")
    ap.add_argument("--out", default=None, help="default: <exports>/<review stem>.html")
    a = ap.parse_args()
    crits = CRITERIA[a.tier]
    rows = read_csv(a.review)
    coders = newest_exports(a.exports)
    pool = load_pool()
    head = "".join(f"<th>{html.escape(HELP[c][0])}</th>" for c in crits)
    cell = lambda ch: f'<td class="v {dict(t="true", f="false", u="unclear").get(ch, "none")}">{dict(t="true", f="false", u="unclear").get(ch, "–")}</td>'
    sections, data = [], []
    n = 0
    for gid, gtitle, gtext in GROUPS:
        cards = []
        for r in [x for x in rows if x["group"] == gid]:
            rid = r["record_id"]
            n += 1
            have = {c: recs[rid] for c, recs in coders.items() if rid in recs}
            rec = next(iter(have.values()), {})
            e = pool.get(rid, {})
            link = rec.get("link") or (f"https://doi.org/{e['doi']}" if e.get("doi") else (e.get("url") or ""))
            trs = "".join(f"<tr><td>{html.escape(c)}</td>{''.join(cell(ch) for ch in cells_of(x, crits))}</tr>" for c, x in have.items())
            trs += f"<tr class=ref><td>suggested</td>{''.join(cell(ch) for ch in r['suggested_cells'])}</tr>"
            notes = "".join(f"<p class=cnote><b>{html.escape(c)}:</b> {html.escape(x['notes'])}</p>" for c, x in have.items() if (x.get("notes") or "").strip())
            opts = "".join(f'<label><input type="radio" name="d{n}" value="{html.escape(c)}"> {html.escape(c)}\'s labels</label>' for c in have)
            cards.append(f"""
<section class="card" data-rid="{rid}" data-group="{gid}">
  <div class="top"><span class="n">{n}</span>
    <a href="{html.escape(link)}" target="_blank" rel="noopener">{html.escape(rec.get('title') or e.get('title') or rid)}</a>
    <span class="rid">{rid}</span></div>
  <p class="meta">{html.escape(str(e.get('venue') or ''))} {html.escape(str(e.get('date') or '')[:4])}</p>
  <p class="abs">{html.escape(" ".join((rec.get('abstract') or e.get('abstract') or '(no abstract)').split()))}</p>
  <table class="labels"><thead><tr><th></th>{head}</tr></thead><tbody>{trs}</tbody></table>
  {notes}
  <div class="sugg"><b>Suggested:</b> {html.escape(r['suggested_verdict'])} &middot; {html.escape(r['suggested_cells'])}<br>
    <b>Rule:</b> {html.escape(r['rule'])}<br><span class="note">{html.escape(r['note'])}</span></div>
  <div class="dec">
    <label><input type="radio" name="d{n}" value="accept"> accept the suggestion</label>
    {opts}
    <label><input type="radio" name="d{n}" value="other"> other (say what in the note)</label>
    <input type="text" class="txt" placeholder="note (required for 'other')">
  </div>
</section>""")
            data.append({"record_id": rid, "group": gid, "suggested_cells": r["suggested_cells"], "suggested_verdict": r["suggested_verdict"],
                         "coders": {c: cells_of(x, crits) for c, x in have.items()}})
        if cards:
            button = f' <button class="acceptall" data-group="{gid}">accept all in this group</button>' if gid == "reason" else ""
            sections.append(f'<h2>{html.escape(gtitle)} <span class="gn">({len(cards)})</span>{button}</h2>'
                            f'<p class="gtext">{html.escape(gtext)}</p>' + "".join(cards))
    page = f"""<!doctype html><html><head><meta charset="utf-8"><title>Label review: {html.escape(a.tier)} batch</title>
<style>
body{{font:14px/1.45 system-ui,sans-serif;margin:0;background:#f6f6f4;color:#222}}
.bar{{position:sticky;top:0;background:#fff;border-bottom:1px solid #ccc;padding:10px 18px;z-index:2}}
.bar b{{margin-right:10px}} button{{margin-left:8px}}
main{{max-width:980px;margin:0 auto;padding:16px}}
h2{{font-size:17px;margin:26px 0 4px}} .gn{{color:#888;font-weight:400}} .gtext{{color:#555;margin:0 0 12px}}
.card{{background:#fff;border:1px solid #ddd;border-radius:8px;padding:14px 16px;margin-bottom:16px}}
.card.done{{border-left:5px solid #2e7d32}} .card.todo{{border-left:5px solid #c0c0c0}}
.top{{font-size:15px;font-weight:600}} .n{{color:#888;margin-right:6px}} .rid{{font:12px ui-monospace,monospace;color:#999;margin-left:8px;font-weight:400}}
.meta{{color:#777;margin:2px 0 8px}} .abs{{margin:0 0 10px}}
table.labels{{border-collapse:collapse;margin:6px 0 10px;font-size:13px}} table.labels th,table.labels td{{border:1px solid #e3e3e3;padding:3px 8px;text-align:center}}
table.labels td:first-child{{text-align:left;color:#555}} tr.ref td{{font-weight:600;background:#fafafa}}
td.v.true{{color:#2e7d32}} td.v.false{{color:#b00020}} td.v.unclear{{color:#8a6d00}} td.v.none{{color:#bbb}}
.cnote{{color:#444;font-size:13px;margin:0 0 6px}} .sugg{{background:#fff8e1;border:1px solid #f1e3b0;border-radius:6px;padding:8px 10px;margin:8px 0}}
.note{{color:#555;font-size:13px}} .dec label{{display:inline-block;margin-right:16px}} .dec .txt{{width:100%;margin-top:6px;padding:5px}}
</style></head><body>
<div class="bar"><b>Label review — {html.escape(a.tier)} batch</b><span id="count"></span>
<button id="csv">Export CSV</button><button id="hide">Hide decided</button>
<div style="color:#555;font-size:13px;margin-top:4px">Each card shows the coders' labels and a suggested set of cells with the rule behind it.
Decide on each; decisions stay in this browser. Export the CSV when done.</div></div>
<main>{"".join(sections)}</main>
<script>
const ROWS={json.dumps(data)}; const K='label_review_{html.escape(a.tier.lower())}_{Path(a.review).stem}';
let st=JSON.parse(localStorage.getItem(K)||'{{}}');
const cards=[...document.querySelectorAll('.card')]; let hide=false;
function save(){{localStorage.setItem(K,JSON.stringify(st));paint()}}
function paint(){{let n=0;for(const c of cards){{const s=st[c.dataset.rid]||{{}};const ok=s.d&&(s.d!=='other'||(s.note||'').trim());
 c.classList.toggle('done',!!ok);c.classList.toggle('todo',!ok);if(ok)n++;c.style.display=(hide&&ok)?'none':'';
 for(const r of c.querySelectorAll('input[type=radio]'))r.checked=(s.d===r.value);}}
 document.getElementById('count').textContent=n+' of '+cards.length+' decided';}}
for(const c of cards){{const id=c.dataset.rid;const s=st[id]||{{}};
 for(const r of c.querySelectorAll('input[type=radio]')){{
  r.addEventListener('change',()=>{{st[id]=Object.assign(st[id]||{{}},{{d:r.value}});save()}})}}
 const t=c.querySelector('.txt');t.value=s.note||'';t.addEventListener('input',()=>{{st[id]=Object.assign(st[id]||{{}},{{note:t.value}});save()}})}}
for(const b of document.querySelectorAll('.acceptall'))b.addEventListener('click',()=>{{
 for(const c of cards)if(c.dataset.group===b.dataset.group&&!(st[c.dataset.rid]||{{}}).d)st[c.dataset.rid]=Object.assign(st[c.dataset.rid]||{{}},{{d:'accept'}});save()}});
document.getElementById('hide').addEventListener('click',e=>{{hide=!hide;e.target.textContent=hide?'Show all':'Hide decided';paint()}});
const verdict=cells=>!cells?'':cells.includes('f')?'exclude':/^[tu]+$/.test(cells)?'include':'';
document.getElementById('csv').addEventListener('click',()=>{{
 const q=v=>'"'+String(v??'').replace(/"/g,'""')+'"';
 const lines=['record_id,group,decision,final_cells,verdict,note'];
 for(const r of ROWS){{const s=st[r.record_id]||{{}};const cells=s.d==='accept'?r.suggested_cells:(r.coders[s.d]||'');
  lines.push([r.record_id,r.group,s.d||'',cells,verdict(cells),s.note||''].map(q).join(','))}}
 const a=document.createElement('a');a.href=URL.createObjectURL(new Blob([lines.join('\\n')+'\\n'],{{type:'text/csv'}}));
 a.download=K+'_decisions.csv';a.click()}});
paint();
</script></body></html>"""
    out = Path(a.out) if a.out else Path(a.exports) / f"{Path(a.review).stem}.html"
    out.write_text(page, encoding="utf-8")
    print(f"{n} records in {len(sections)} groups -> {out}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
