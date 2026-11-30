#!/usr/bin/env python3
"""Write one self-contained labelling page per coder.

    python3 -m scripts.screening.label_ui [--coders coder1,coder2,coder3] [--out screening/abstract/labelling]

Each page (coder1.html, ...) carries the coder's records (from labels_assignment.csv
and the pool), the criteria with short help, the protocol text (criteria.md), and
the labelling interface: title, link, abstract; one true / false / unclear toggle
per criterion of the tiers whose search retrieved the record (a T1-only record
shows the four T1 criteria); t1_n, a flag, notes. A tier is complete once every
criterion is set or one of them is false (coders stop at the first false). Every change is
saved in the browser's localStorage at once (key label:<coder>:<record_id>, with
timestamps); the page exports CSV or JSON at any time and can import a JSON
export to continue on another machine (the newer change wins per record).

No external resources: the file works from disk, offline. localStorage is per
browser, so coders export JSON at the end of each session; the exports go to
screening/abstract/labelling/exports/ and collect_labels.py reads them.
"""

import argparse
import json
import random
import sys
from pathlib import Path

if __package__ in (None, ""):
    sys.path.insert(0, str(Path(__file__).resolve().parents[2]))
    __package__ = "scripts.screening"

from ..paths import ABSTRACT_T3, CRITERIA_FILE  # noqa: E402
from .common import ALL_CRITERIA, CRITERIA, SCREEN, TIERS, load_pool, read_csv  # noqa: E402
from .metalens_preset import HELP  # noqa: E402  (short label + help per criterion)

TIER_LABEL = {"T1": "Work experiments", "T2": "Exposure measures (curated by hand; not labelled)",
              "T3": "Labour market effects"}

TEMPLATE = r"""<!doctype html>
<html lang="en"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">
<title>Labelling — __CODER__</title>
<style>
:root{--line:#d9d9d9;--muted:#666;--acc:#1b5e9e;--t:#1e7f3c;--f:#b3261e;--u:#8a6d00;--bg:#fafafa}
*{box-sizing:border-box} body{margin:0;font:15px/1.45 system-ui,-apple-system,Segoe UI,Roboto,sans-serif;color:#111;background:var(--bg)}
header{position:sticky;top:0;z-index:5;background:#fff;border-bottom:1px solid var(--line);padding:8px 16px;display:flex;flex-wrap:wrap;gap:8px 14px;align-items:center}
header b{font-size:16px} header .sp{flex:1} button{font:inherit;padding:5px 10px;border:1px solid var(--line);background:#fff;border-radius:6px;cursor:pointer}
button:hover{border-color:#999} button.primary{background:var(--acc);color:#fff;border-color:var(--acc)}
input[type=text],input[type=number],select,textarea{font:inherit;padding:5px 7px;border:1px solid var(--line);border-radius:6px;background:#fff}
main{display:grid;grid-template-columns:minmax(0,1.3fr) minmax(360px,1fr);gap:20px;padding:16px;max-width:1500px;margin:0 auto}
@media(max-width:980px){main{grid-template-columns:1fr}}
.card{background:#fff;border:1px solid var(--line);border-radius:10px;padding:16px}
h2{font-size:18px;margin:0 0 6px} .meta{color:var(--muted);font-size:13px;margin-bottom:10px} .chip{display:inline-block;padding:1px 8px;border:1px solid var(--line);border-radius:999px;font-size:12px;margin-right:4px;background:#f3f3f3}
.abstract{white-space:pre-wrap;line-height:1.55}
.tier{margin:10px 0 4px;font-weight:600;color:var(--acc);font-size:13px;text-transform:uppercase;letter-spacing:.03em}
.crit{display:grid;grid-template-columns:1fr auto;gap:6px 10px;align-items:start;padding:7px 8px;border-radius:8px;border:1px solid transparent}
.crit.focus{border-color:var(--acc);background:#eef5fb} .crit .n{color:var(--muted);font-size:12px;margin-right:4px} .crit .lab{font-weight:600} .crit .help{color:var(--muted);font-size:12.5px;grid-column:1/-1;margin-top:-2px}
.tog{display:inline-flex;border:1px solid var(--line);border-radius:6px;overflow:hidden} .tog button{border:0;border-radius:0;padding:4px 10px;background:#fff;min-width:46px}
.tog button+button{border-left:1px solid var(--line)} .tog button.on.t{background:var(--t);color:#fff} .tog button.on.f{background:var(--f);color:#fff} .tog button.on.u{background:var(--u);color:#fff}
.row{display:flex;gap:10px;align-items:center;margin:8px 0;flex-wrap:wrap} .row label{min-width:120px;font-weight:600}
textarea{width:100%;min-height:70px} .prog{font-size:13px;color:var(--muted)} .bar{height:6px;background:#e5e5e5;border-radius:3px;overflow:hidden;width:200px;display:inline-block;vertical-align:middle;margin-left:8px}
.bar i{display:block;height:100%;background:var(--acc)} details{margin-top:12px} details pre{white-space:pre-wrap;font:13px/1.45 ui-monospace,Menlo,monospace;max-height:60vh;overflow:auto;background:#f6f6f6;padding:10px;border-radius:8px}
.status{font-size:12px;color:var(--muted)} .done{color:var(--t);font-weight:600} kbd{font:12px ui-monospace,Menlo,monospace;background:#eee;padding:1px 5px;border-radius:4px;border:1px solid #ddd}
.keys{font-size:12.5px;color:var(--muted);margin-top:10px} .warn{color:var(--f);font-weight:600}
</style></head><body>
<header>
 <b>Labelling</b> <span>coder: <input type="text" id="coder" size="9"></span>
 <span class="prog" id="prog"></span>
 <span class="sp"></span>
 <button id="prev" title="k / ←">◀ prev</button><button id="next" title="j / →">next ▶</button><button id="nextun" title="n">next unlabelled</button>
 <button id="expjson" class="primary">export JSON</button><button id="expcsv">export CSV</button>
 <label><button id="impbtn">import JSON</button><input type="file" id="imp" accept=".json" style="display:none"></label>
 <span class="status" id="status"></span>
</header>
<main>
 <section class="card">
  <div class="meta"><span id="pos"></span> · record <span id="rid"></span> · retrieved by <span id="tiers"></span></div>
  <h2 id="title"></h2>
  <div class="meta"><a id="link" href="#" target="_blank" rel="noopener">open the paper</a></div>
  <div class="abstract" id="abstract"></div>
  <details><summary>Screening criteria (the protocol)</summary><pre id="proto"></pre></details>
  <p class="keys">Only the criteria of the tiers that retrieved this record are shown. Keys: <kbd>j</kbd>/<kbd>→</kbd> next · <kbd>k</kbd>/<kbd>←</kbd> previous · <kbd>n</kbd> next unlabelled · <kbd>1</kbd>–<kbd>9</kbd> pick a criterion · <kbd>t</kbd>/<kbd>f</kbd>/<kbd>u</kbd> set it. Everything is saved as you go; <b>export JSON at the end of each session</b>.</p>
 </section>
 <section class="card" id="form"></section>
</main>
<script>
const CODER="__CODER__", DATA=__DATA__;
const CRIT=DATA.criteria, RECS=DATA.records;
const LS={get(k){try{return localStorage.getItem(k)}catch(e){return null}},set(k,v){try{localStorage.setItem(k,v)}catch(e){document.getElementById('status').innerHTML='<span class=warn>cannot save in this browser — export often</span>'}}};
const key=id=>`label:${CODER}:${id}`;
function blank(){return {labels:{},t1_n:"",notes:"",flag:false,labelled_at:null,last_changed:null}}
function load(id){const s=LS.get(key(id));return s?Object.assign(blank(),JSON.parse(s)):blank()}
function crits(r){const ts=r.tiers.split('|');return CRIT.filter(c=>ts.includes(c.tier))}
function complete(st,r){const ts=r.tiers.split('|');return ts.every(t=>{const cs=crits(r).filter(c=>c.tier===t);return cs.some(c=>st.labels[c.name]==='false')||cs.every(c=>st.labels[c.name])})}
function save(r,st){st.last_changed=new Date().toISOString();if(complete(st,r)&&!st.labelled_at)st.labelled_at=st.last_changed;LS.set(key(r.id),JSON.stringify(st));status('saved '+st.last_changed.slice(11,19));progress()}
let idx=parseInt(LS.get(`pos:${CODER}`)||'0',10)||0, focusIdx=0;
const $=s=>document.querySelector(s);
function status(t){$('#status').textContent=t}
function progress(){const done=RECS.filter(r=>complete(load(r.id),r)).length;const by={};for(const r of RECS){const t=r.tiers.split('|')[0];by[t]=by[t]||[0,0];by[t][1]++;if(complete(load(r.id),r))by[t][0]++}
 $('#prog').innerHTML=`${done} / ${RECS.length} labelled <span class=bar><i style="width:${100*done/RECS.length}%"></i></span> &nbsp; `+Object.keys(by).sort().map(t=>`${t} ${by[t][0]}/${by[t][1]}`).join(' · ')}
function render(){const r=RECS[idx], st=load(r.id);LS.set(`pos:${CODER}`,String(idx));
 $('#pos').textContent=`${idx+1} of ${RECS.length}`;$('#rid').textContent=r.id;$('#tiers').textContent=r.tiers.replace(/\|/g,', ');
 $('#title').textContent=r.title;$('#link').href=r.link||'#';$('#link').style.display=r.link?'':'none';$('#abstract').textContent=r.abstract||'(no abstract)';
 const f=$('#form');let h='';let n=0;const shown=crits(r);
 for(const tier of DATA.tiers){if(!shown.some(c=>c.tier===tier))continue;h+=`<div class=tier>${DATA.tier_label[tier]}</div>`;
  for(const c of shown.filter(c=>c.tier===tier)){const v=st.labels[c.name]||'';const i=n++;
   h+=`<div class="crit${i===focusIdx?' focus':''}" data-i="${i}"><div><span class=n>${DATA.keys[i]}</span><span class=lab>${c.label}</span></div>
   <div class=tog data-c="${c.name}">${['true','false','unclear'].map(o=>`<button class="${o[0]}${v===o?' on':''}" data-v="${o}">${o}</button>`).join('')}</div>
   <div class=help>${c.help}</div></div>`}}
 if(shown.some(c=>c.tier==='T1'))h+=`<div class=row><label>t1_n</label><input type=number id=t1n placeholder="-1 if not stated" value="${st.t1_n===''||st.t1_n===null?'':st.t1_n}"><span class=status>analytic sample of human participants; −1 if not stated</span></div>`;
 h+=`<div class=row><label><input type=checkbox id=flag${st.flag?' checked':''}> flag for discussion</label></div>`;
 h+=`<div class=row style="display:block"><label>notes</label><textarea id=notes placeholder="anything a second reader should know">${esc(st.notes||'')}</textarea></div>`;
 h+=`<div class=status>${complete(st,r)?'<span class=done>complete</span> — labelled '+st.labelled_at.slice(0,16).replace('T',' '):'incomplete: '+shown.filter(c=>!st.labels[c.name]).length+' criteria left (a false ends its tier)'}</div>`;
 f.innerHTML=h;
 f.querySelectorAll('.tog button').forEach(b=>b.addEventListener('click',e=>{const c=b.parentElement.dataset.c;const cur=load(r.id);cur.labels[c]=(cur.labels[c]===b.dataset.v)?'':b.dataset.v;if(!cur.labels[c])delete cur.labels[c];focusIdx=+b.closest('.crit').dataset.i;save(r,cur);render()}));
 f.querySelectorAll('.crit').forEach(d=>d.addEventListener('click',e=>{if(e.target.tagName!=='BUTTON'){focusIdx=+d.dataset.i;f.querySelectorAll('.crit').forEach(x=>x.classList.toggle('focus',+x.dataset.i===focusIdx))}}));
 if($('#t1n'))$('#t1n').addEventListener('change',e=>{const cur=load(r.id);cur.t1_n=e.target.value;save(r,cur)});
 $('#flag').addEventListener('change',e=>{const cur=load(r.id);cur.flag=e.target.checked;save(r,cur)});
 let tmr=null;$('#notes').addEventListener('input',e=>{clearTimeout(tmr);tmr=setTimeout(()=>{const cur=load(r.id);cur.notes=e.target.value;save(r,cur)},400)});
 progress()}
function esc(s){return String(s).replace(/&/g,'&amp;').replace(/</g,'&lt;')}
function go(i){idx=Math.max(0,Math.min(RECS.length-1,i));focusIdx=0;render();window.scrollTo(0,0)}
function nextUnlabelled(){for(let k=1;k<=RECS.length;k++){const j=(idx+k)%RECS.length;if(!complete(load(RECS[j].id),RECS[j])){go(j);return}}status('all records labelled')}
function setFocused(v){const r=RECS[idx];const shown=crits(r);const c=shown[focusIdx];if(!c)return;const cur=load(r.id);cur.labels[c.name]=v;save(r,cur);focusIdx=Math.min(shown.length-1,focusIdx+1);render()}
document.addEventListener('keydown',e=>{if(e.ctrlKey||e.metaKey||e.altKey)return;const tag=document.activeElement.tagName;if(tag==='TEXTAREA'||tag==='INPUT'||tag==='SELECT'){if(e.key==='Escape')document.activeElement.blur();return}
 const k=e.key;if(k==='j'||k==='ArrowRight'){go(idx+1)}else if(k==='k'||k==='ArrowLeft'){go(idx-1)}else if(k==='n'){nextUnlabelled()}
 else if(k==='t'){setFocused('true')}else if(k==='f'){setFocused('false')}else if(k==='u'){setFocused('unclear')}
 else{const p=DATA.keys.indexOf(k);if(p>=0){focusIdx=p;render()}}});
$('#prev').onclick=()=>go(idx-1);$('#next').onclick=()=>go(idx+1);$('#nextun').onclick=nextUnlabelled;
function rows(){return RECS.map(r=>{const st=load(r.id);return {record_id:r.id,labeler:$('#coder').value||CODER,labelled_at:st.labelled_at,last_changed:st.last_changed,title:r.title,abstract:r.abstract,link:r.link,tiers:r.tiers,
 ...Object.fromEntries(CRIT.map(c=>[c.name,st.labels[c.name]||''])),t1_n:st.t1_n,flag:st.flag?1:0,notes:st.notes}})}
function download(name,text,type){const a=document.createElement('a');a.href=URL.createObjectURL(new Blob([text],{type}));a.download=name;document.body.appendChild(a);a.click();setTimeout(()=>{URL.revokeObjectURL(a.href);a.remove()},500)}
const stamp=()=>new Date().toISOString().slice(0,10);
$('#expjson').onclick=()=>download(`labels_${$('#coder').value||CODER}_${stamp()}.json`,JSON.stringify({coder:$('#coder').value||CODER,exported_at:new Date().toISOString(),records:rows()},null,1),'application/json');
$('#expcsv').onclick=()=>{const rs=rows();const cols=Object.keys(rs[0]);const q=v=>'"'+String(v??'').replace(/"/g,'""')+'"';download(`labels_${$('#coder').value||CODER}_${stamp()}.csv`,[cols.join(',')].concat(rs.map(r=>cols.map(c=>q(r[c])).join(','))).join('\n'),'text/csv')};
$('#impbtn').onclick=()=>$('#imp').click();
$('#imp').addEventListener('change',e=>{const f=e.target.files[0];if(!f)return;f.text().then(t=>{const d=JSON.parse(t);let n=0;for(const row of (d.records||[])){const cur=load(row.record_id);if(row.last_changed&&(!cur.last_changed||row.last_changed>cur.last_changed)){const st=blank();for(const c of CRIT)if(row[c.name])st.labels[c.name]=row[c.name];st.t1_n=row.t1_n??'';st.notes=row.notes||'';st.flag=!!(+row.flag);st.labelled_at=row.labelled_at;st.last_changed=row.last_changed;LS.set(key(row.record_id),JSON.stringify(st));n++}}
 status(`imported ${n} newer records`);render()})});
$('#coder').value=LS.get(`name:${CODER}`)||CODER;$('#coder').addEventListener('change',e=>LS.set(`name:${CODER}`,e.target.value));
$('#proto').textContent=DATA.protocol;
render();
</script></body></html>
"""


def build(coder, assignment, pool, protocol, seed, only=None):
    """only: tiers to show (default every tier); a record shows the shown tiers that retrieved it."""
    ids = [r["record_id"] for r in assignment if coder in (r["coder_a"], r["coder_b"])]
    rng = random.Random(f"{seed}|{coder}")
    rng.shuffle(ids)
    recs = []
    for rid in ids:
        e = pool.get(rid)
        if not e:
            continue
        recs.append({"id": rid, "title": e.get("title") or "", "abstract": e.get("abstract") or "",
                     "link": f"https://doi.org/{e['doi']}" if e.get("doi") else (e.get("url") or ""),
                     "tiers": "|".join(t for t in (e.get("retrieved_by") or []) if not only or t in only)})
    tiers = [t for t in TIERS if not only or t in only]
    keys = list("1234567890-=")
    data = {"criteria": [{"name": c, "tier": t, "label": HELP[c][0], "help": HELP[c][1]}
                         for t in tiers for c in CRITERIA[t]],
            "tiers": tiers, "tier_label": TIER_LABEL, "keys": keys[:len(ALL_CRITERIA)],
            "records": recs, "protocol": protocol}
    html = TEMPLATE.replace("__CODER__", coder).replace(
        "__DATA__", json.dumps(data, ensure_ascii=False).replace("</", "<\\/"))
    return html, len(recs)


def main() -> int:
    ap = argparse.ArgumentParser(description=__doc__,
                                 formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--coders", default="coder1,coder2,coder3")
    ap.add_argument("--out", default=str(SCREEN / "labelling"))
    ap.add_argument("--design", default=str(SCREEN / "sample_design.json"))
    ap.add_argument("--batch", type=int, help="only the records of this batch of labels_sample.csv (pages go to <out>/batch<N>/)")
    ap.add_argument("--tier", help="with --batch: only this stratum, showing only its criteria (T3 for the labour-market batch)")
    a = ap.parse_args()
    out = Path(a.out)
    (out / "exports").mkdir(parents=True, exist_ok=True)
    pool = load_pool()
    assignment = read_csv(SCREEN / "labels_assignment.csv")
    only = None
    if a.batch:
        sample = {r["record_id"] for r in read_csv(SCREEN / "labels_sample.csv")
                  if (r.get("batch") or "1") == str(a.batch) and (not a.tier or r["stratum"] == a.tier)}
        assignment = [r for r in assignment if r["record_id"] in sample]
        only = (a.tier,) if a.tier else None
        out = (ABSTRACT_T3 / "labelling" if a.tier == "T3" and a.batch >= 2 else out) / f"batch{a.batch}"
        out.mkdir(parents=True, exist_ok=True)
    protocol = (CRITERIA_FILE).read_text(encoding="utf-8")
    seed = json.loads(Path(a.design).read_text()).get("seed", 0)
    for coder in [c.strip() for c in a.coders.split(",")]:
        html, n = build(coder, assignment, pool, protocol, seed, only)
        p = out / f"{coder}.html"
        p.write_text(html, encoding="utf-8")
        print(f"{p}  ({n} records, {p.stat().st_size // 1024} KB)")
    return 0


if __name__ == "__main__":
    sys.exit(main())
