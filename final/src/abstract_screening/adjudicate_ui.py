#!/usr/bin/env python3
"""The adjudication page, and the collector that turns its export into the reference labels.

    python3 -m scripts.screening.adjudicate_ui             # write labelling/adjudication.html
    python3 -m scripts.screening.adjudicate_ui --collect   # exports/adjudication_*.json -> reference

The page (one self-contained file, offline) lists every record of the sample with
both coders' labels side by side — the rule-applied value, and greyed out the raw
answer where the stop-at-first-false rule blanked it — the verdict each coder's
labelling implies per tier, and the final labels to settle in the meeting. Finals
are prefilled wherever the two coders agree, so only the contested cells need a
decision. For every contested cell the adjudicators pick a reason (slip, abstract
ambiguous, boundary case, different reading, stop order only), and per record they
can write the rationale that decides it and, optionally, a general rule. Those two
texts are what the prompt-improvement loop gets to see — for tuning records only;
the page never shows the split, and --collect filters by it.

Queue: records are grouped by adjudicate.py's category (verdict disagreement,
same verdict but different criteria, only t1_n differs, flagged, agreed, pending
= not yet labelled by both); the page opens on the verdict disagreements. State
is saved in localStorage (adj:<record_id>) and exported as JSON or CSV; the
exports go to screening/abstract/labelling/exports/adjudication_<date>.json.

--collect reads those exports (newest change per record wins), applies the stop
rule to the final labels (a false blanks the other criteria of its tier, as in the
coders' sheets), and writes:
  labels_reference.csv   resolved records (same shape as adjudicate.py's)
  adjudication.csv       per record: split, category, contested cells, reasons,
                         rationale, guidance, final verdicts — the tuning agent's
                         extra context (tune_seen rows only; see tune_prompt.py)
  reports/adjudication.md  reasons by type and by criterion
"""

import argparse
import json
import sys
from collections import Counter
from pathlib import Path

if __package__ in (None, ""):
    sys.path.insert(0, str(Path(__file__).resolve().parents[2]))
    __package__ = "scripts.screening"

from ..paths import CRITERIA_FILE  # noqa: E402
from .common import (ALL_CRITERIA, CRITERIA, LABEL_COLS, SCREEN, TIERS, apply_stop_rule,  # noqa: E402
                     decide, load_pool, load_sample, parse_n, read_csv, record_labelled,
                     reference_agg, row_tiers, tri, write_csv)
from .label_ui import TIER_LABEL  # noqa: E402
from .metalens_preset import HELP  # noqa: E402

EXPORTS = SCREEN / "labelling" / "exports"
REASONS = [("slip", "slip — the abstract is clear, one coder overlooked it"),
           ("ambiguous", "ambiguous — the abstract does not settle it"),
           ("boundary", "boundary case — the criterion needs a rule for cases like this"),
           ("reading", "different reading — both defensible, one chosen"),
           ("order", "stop order only — both exclude, different first false")]
THEMES = {  # discussion themes for the contested records (adjudication_themes.csv); one rule settles a theme
    "classroom": "Classroom studies: learning outcome or work outcome",
    "clinicians": "Clinicians using LLMs: work outcome or medical outcome",
    "laypeople": "Laypeople doing a non-work task",
    "not_genai": "AI that is not generative (diagnostic AI, robots)",
    "contrast": "AI-vs-AI comparison without a no-AI arm",
    "ai_method": "AI as the researchers' method, or a system evaluated on its own",
    "behaviour": "Preferences, perceptions, intentions as the outcome",
    "design": "Protocols, pilots, dissertations, single-group, qualitative",
    "t2_contribution": "T2: applying vs contributing a measure; adoption vs exposure",
    "t3_data": "T3: essays, white papers, syntheses, theory",
    "t3_outcome": "T3: firm performance or HR process, not a labour-market outcome",
    "period": "Pre-generative-AI data period",
    "routing": "Fits a tier other than the one that retrieved it",
    "language": "Non-English",
    "tutor_check": "Agreed records the tutor rule may flip (re-check)",
}
CAT_LABEL = {"verdict": "verdict differs", "reason": "same verdict, different criteria",
             "recorded": "only t1_n differs", "flagged": "flagged by a coder", "agreed": "agreed",
             "pending": "not yet labelled by both"}
REF_COLS = ["record_id", "stratum", "weight", "split", "tiers", "title", "link"] + LABEL_COLS + ["notes"]
ADJ_COLS = ["record_id", "split", "tiers", "category", "theme", "cells", "reasons", "rationale", "guidance",
            "final_verdicts", "adjudicated_at", "adjudicators"]

TEMPLATE = r"""<!doctype html>
<html lang="en"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">
<title>Adjudication</title>
<style>
:root{--line:#d9d9d9;--muted:#666;--acc:#1b5e9e;--t:#1e7f3c;--f:#b3261e;--u:#8a6d00;--bg:#fafafa}
*{box-sizing:border-box} body{margin:0;font:15px/1.45 system-ui,-apple-system,Segoe UI,Roboto,sans-serif;color:#111;background:var(--bg)}
header{position:sticky;top:0;z-index:5;background:#fff;border-bottom:1px solid var(--line);padding:8px 16px;display:flex;flex-wrap:wrap;gap:8px 14px;align-items:center}
header b{font-size:16px} header .sp{flex:1} button{font:inherit;padding:5px 10px;border:1px solid var(--line);background:#fff;border-radius:6px;cursor:pointer}
button:hover{border-color:#999} button.primary{background:var(--acc);color:#fff;border-color:var(--acc)} button.sel{background:#eef5fb;border-color:var(--acc)}
input[type=text],input[type=number],select,textarea{font:inherit;padding:5px 7px;border:1px solid var(--line);border-radius:6px;background:#fff}
nav{display:flex;flex-wrap:wrap;gap:6px;padding:8px 16px;background:#fff;border-bottom:1px solid var(--line);align-items:center;font-size:13.5px}
main{display:grid;grid-template-columns:minmax(0,1.1fr) minmax(420px,1.2fr);gap:20px;padding:16px;max-width:1600px;margin:0 auto}
@media(max-width:1000px){main{grid-template-columns:1fr}}
.card{background:#fff;border:1px solid var(--line);border-radius:10px;padding:16px}
h2{font-size:18px;margin:0 0 6px} .meta{color:var(--muted);font-size:13px;margin-bottom:10px} .chip{display:inline-block;padding:1px 8px;border:1px solid var(--line);border-radius:999px;font-size:12px;margin-right:4px;background:#f3f3f3}
.chip.v{font-weight:600} .chip.include{background:#e3f3e8;border-color:var(--t);color:var(--t)} .chip.exclude{background:#fbe9e7;border-color:var(--f);color:var(--f)} .chip.full_text{background:#fff6dc;border-color:var(--u);color:var(--u)}
.abstract{white-space:pre-wrap;line-height:1.55} .notes{font-size:13px;color:#333;background:#f6f6f6;border-radius:8px;padding:8px 10px;margin-top:8px} .notes b{color:var(--acc)}
.tier{margin:12px 0 4px;font-weight:600;color:var(--acc);font-size:13px;text-transform:uppercase;letter-spacing:.03em;display:flex;gap:8px;align-items:center}
table.g{width:100%;border-collapse:collapse;font-size:13.5px} table.g th{font-weight:600;color:var(--muted);text-align:left;padding:4px 6px;border-bottom:1px solid var(--line);font-size:12px}
table.g td{padding:5px 6px;border-bottom:1px solid #eee;vertical-align:middle} tr.diff td{background:#fff8f0} tr.diff td:first-child{border-left:3px solid var(--f)}
.lab{font-weight:600} .help{color:var(--muted);font-size:12px} .l{display:inline-block;min-width:52px;padding:1px 7px;border-radius:5px;font-size:12.5px;text-align:center;border:1px solid var(--line)}
.l.true{background:#e3f3e8;color:var(--t);border-color:#b8dec4} .l.false{background:#fbe9e7;color:var(--f);border-color:#eebbb6} .l.unclear{background:#fff6dc;color:var(--u);border-color:#eedc9a} .l.na{color:#999;background:#f6f6f6}
.raw{color:#aaa;font-size:11.5px;text-decoration:line-through;margin-left:4px}
.tog{display:inline-flex;border:1px solid var(--line);border-radius:6px;overflow:hidden} .tog button{border:0;border-radius:0;padding:3px 8px;background:#fff;min-width:40px;font-size:12.5px}
.tog button+button{border-left:1px solid var(--line)} .tog button.on.t{background:var(--t);color:#fff} .tog button.on.f{background:var(--f);color:#fff} .tog button.on.u{background:var(--u);color:#fff} .tog button.on.x{background:#777;color:#fff}
.tog.auto button.on{opacity:.55}
.row{display:flex;gap:10px;align-items:center;margin:8px 0;flex-wrap:wrap} .row label{min-width:110px;font-weight:600}
textarea{width:100%;min-height:56px} .prog{font-size:13px;color:var(--muted)} .bar{height:6px;background:#e5e5e5;border-radius:3px;overflow:hidden;width:180px;display:inline-block;vertical-align:middle;margin-left:8px}
.bar i{display:block;height:100%;background:var(--acc)} details{margin-top:12px} details pre{white-space:pre-wrap;font:13px/1.45 ui-monospace,Menlo,monospace;max-height:60vh;overflow:auto;background:#f6f6f6;padding:10px;border-radius:8px}
.status{font-size:12px;color:var(--muted)} .done{color:var(--t);font-weight:600} .open{color:var(--f);font-weight:600} kbd{font:12px ui-monospace,Menlo,monospace;background:#eee;padding:1px 5px;border-radius:4px;border:1px solid #ddd}
.keys{font-size:12.5px;color:var(--muted);margin-top:10px} .warn{color:var(--f);font-weight:600} select.reason{font-size:12px;max-width:260px}
.verd{display:flex;gap:6px;flex-wrap:wrap;align-items:center;font-size:12.5px;color:var(--muted);margin:6px 0}
</style></head><body>
<header>
 <b>Adjudication</b> <span>adjudicators: <input type="text" id="who" size="16" placeholder="names"></span>
 <span class="prog" id="prog"></span>
 <span>theme: <select id="theme"></select></span>
 <span class="sp"></span>
 <button id="prev" title="k / ←">◀ prev</button><button id="next" title="j / →">next ▶</button><button id="nextun" title="n">next unresolved</button>
 <button id="expjson" class="primary">export JSON</button><button id="expcsv">export CSV</button>
 <label><button id="impbtn">import JSON</button><input type="file" id="imp" accept=".json" style="display:none"></label>
 <span class="status" id="status"></span>
</header>
<nav id="nav"></nav>
<main>
 <section class="card">
  <div class="meta"><span id="pos"></span> · record <span id="rid"></span> · retrieved by <span id="tiers"></span> · <span id="cat"></span> <span id="thm"></span></div>
  <h2 id="title"></h2>
  <div class="meta"><a id="link" href="#" target="_blank" rel="noopener">open the paper</a></div>
  <div class="abstract" id="abstract"></div>
  <div id="cnotes"></div>
  <details><summary>Screening criteria (the protocol)</summary><pre id="proto"></pre></details>
  <p class="keys">Keys: <kbd>j</kbd>/<kbd>→</kbd> next · <kbd>k</kbd>/<kbd>←</kbd> previous · <kbd>n</kbd> next unresolved in this queue. Finals are prefilled (faded) where the coders agree or where only one coder assessed the criterion and the other stopped earlier; contested rows are marked. A final <b>false</b> ends its tier, as for the coders. Everything is saved as you go; <b>export JSON at the end of the session</b>.</p>
 </section>
 <section class="card" id="form"></section>
</main>
<script>
const DATA=__DATA__;
const CRIT=DATA.criteria, RECS=DATA.records, CATS=DATA.categories, REASONS=DATA.reasons, THEMES=DATA.themes;
const LS={get(k){try{return localStorage.getItem(k)}catch(e){return null}},set(k,v){try{localStorage.setItem(k,v)}catch(e){document.getElementById('status').innerHTML='<span class=warn>cannot save in this browser — export often</span>'}}};
const key=id=>`adj:${id}`;
function blank(){return {final:{},t1_n:null,reasons:{},rationale:"",guidance:"",adjudicated_at:null,last_changed:null}}
function stored(id){const s=LS.get(key(id));return s?Object.assign(blank(),JSON.parse(s)):blank()}
function crits(r){const ts=r.tiers.split('|');return CRIT.filter(c=>ts.includes(c.tier))}
function prefill(r){const f={};if(r.coders.length<2)return f;for(const c of crits(r)){const a=r.coders[0].labels[c.name]||'',b=r.coders[1].labels[c.name]||'';if(a&&b){if(a===b)f[c.name]=a}else if(a||b)f[c.name]=a||b}return f}
function finals(r,st){return Object.assign({},prefill(r),st.final)}   // stored decisions override prefills
function t1n(r,st){if(st.t1_n!==null&&st.t1_n!=='')return st.t1_n;if(r.coders.length<2)return '';const a=r.coders[0].t1_n,b=r.coders[1].t1_n;return (a===b&&a!==null&&a!==undefined)?a:''}
function verdict(labels,tier){const cs=CRIT.filter(c=>c.tier===tier).map(c=>labels[c.name]);if(cs.some(v=>v==='false'))return 'exclude';if(cs.every(v=>v==='true'))return 'include';return cs.every(v=>v)?'full_text':'open'}
function tierDone(labels,tier){return verdict(labels,tier)!=='open'}
function resolved(r,st){if(r.coders.length<2)return false;const f=finals(r,st);return r.tiers.split('|').every(t=>tierDone(f,t))}
function save(r,st){st.last_changed=new Date().toISOString();if(resolved(r,st)&&!st.adjudicated_at)st.adjudicated_at=st.last_changed;LS.set(key(r.id),JSON.stringify(st));status('saved '+st.last_changed.slice(11,19));progress()}
let cat=LS.get('adj:cat')||'verdict', idx=parseInt(LS.get('adj:pos:'+cat)||'0',10)||0, onlyOpen=LS.get('adj:onlyopen')==='1', theme=LS.get('adj:theme')||'';
const $=s=>document.querySelector(s);
function status(t){$('#status').textContent=t}
function queue(){let q=RECS.filter(r=>cat==='all'?true:r.category===cat);if(theme)q=q.filter(r=>r.theme===theme);if(onlyOpen)q=q.filter(r=>!resolved(r,stored(r.id)));return q}
function themeMenu(){const s=$('#theme');const counts={};for(const r of RECS)if(r.theme)counts[r.theme]=(counts[r.theme]||0)+1;
 s.innerHTML='<option value="">all themes</option>'+Object.keys(THEMES).filter(k=>counts[k]).map(k=>`<option value="${k}"${theme===k?' selected':''}>${THEMES[k]} (${counts[k]})</option>`).join('');
 s.onchange=e=>{theme=e.target.value;LS.set('adj:theme',theme);idx=0;render()}}
function progress(){const both=RECS.filter(r=>r.coders.length>=2);const done=both.filter(r=>resolved(r,stored(r.id))).length;const contested=RECS.filter(r=>r.category==='verdict'||r.category==='reason');const cd=contested.filter(r=>resolved(r,stored(r.id))).length;
 $('#prog').innerHTML=`${cd} / ${contested.length} contested resolved <span class=bar><i style="width:${contested.length?100*cd/contested.length:0}%"></i></span> &nbsp; ${done} / ${both.length} records final`;
 $('#nav').innerHTML=CATS.map(c=>{const n=RECS.filter(r=>r.category===c).length;const o=RECS.filter(r=>r.category===c&&!resolved(r,stored(r.id))).length;return `<button data-cat="${c}" class="${cat===c?'sel':''}">${DATA.cat_label[c]} <b>${n}</b>${c!=='pending'&&c!=='agreed'?` <span class=status>(${o} open)</span>`:''}</button>`}).join('')+
  `<button data-cat="all" class="${cat==='all'?'sel':''}">all ${RECS.length}</button> <label style="margin-left:10px"><input type=checkbox id=onlyopen ${onlyOpen?'checked':''}> unresolved only</label>`;
 $('#nav').querySelectorAll('button').forEach(b=>b.onclick=()=>{cat=b.dataset.cat;LS.set('adj:cat',cat);idx=parseInt(LS.get('adj:pos:'+cat)||'0',10)||0;render()});
 $('#onlyopen').onchange=e=>{onlyOpen=e.target.checked;LS.set('adj:onlyopen',onlyOpen?'1':'0');idx=0;render()}}
function L(v,raw){const s=v||'';return `<span class="l ${s||'na'}">${s||'—'}</span>${(!s&&raw)?`<span class=raw title="raw answer, blanked by the stop rule">${raw}</span>`:''}`}
function esc(s){return String(s??'').replace(/&/g,'&amp;').replace(/</g,'&lt;')}
function render(){progress();const q=queue();const f=$('#form');
 if(!q.length){$('#pos').textContent='0 of 0';$('#rid').textContent='';$('#title').textContent='(no records in this queue)';$('#abstract').textContent='';$('#cnotes').innerHTML='';$('#tiers').textContent='';$('#cat').textContent='';f.innerHTML='';return}
 idx=Math.max(0,Math.min(q.length-1,idx));LS.set('adj:pos:'+cat,String(idx));const r=q[idx], st=stored(r.id), fin=finals(r,st);
 $('#pos').textContent=`${idx+1} of ${q.length}`;$('#rid').textContent=r.id;$('#tiers').textContent=r.tiers.replace(/\|/g,', ');$('#cat').textContent=DATA.cat_label[r.category];$('#thm').innerHTML=r.theme?`· <span class=chip title="discussion theme">${THEMES[r.theme]||r.theme}</span>${r.group?`<span class=chip title="sub-group">${r.group}</span>`:''}`:'';
 $('#title').textContent=r.title;$('#link').href=r.link||'#';$('#link').style.display=r.link?'':'none';$('#abstract').textContent=r.abstract||'(no abstract)';
 $('#cnotes').innerHTML=r.coders.filter(c=>c.notes||c.flag).map(c=>`<div class=notes><b>${c.name}${c.flag?' ⚑':''}</b> ${esc(c.notes)}</div>`).join('');
 if(r.coders.length<2){f.innerHTML=`<p class=status>Not yet labelled by both coders (${r.coders.map(c=>c.name).join(', ')||'nobody'} so far). Regenerate the page once the exports are in.</p>`;return}
 const [A,B]=r.coders;let h='';
 for(const tier of r.tiers.split('|')){const cs=crits(r).filter(c=>c.tier===tier);
  h+=`<div class=tier>${DATA.tier_label[tier]}</div><div class=verd>${A.name}: <span class="chip v ${verdict(A.labels,tier)}">${verdict(A.labels,tier).replace('_',' ')}</span> ${B.name}: <span class="chip v ${verdict(B.labels,tier)}">${verdict(B.labels,tier).replace('_',' ')}</span> final: <span class="chip v ${verdict(fin,tier)}">${verdict(fin,tier).replace('_',' ')}</span></div>`;
  h+=`<table class=g><tr><th style="width:38%">criterion</th><th>${A.name}</th><th>${B.name}</th><th>final</th><th>why they differ</th></tr>`;
  const stopped=cs.some(c=>fin[c.name]==='false');
  for(const c of cs){const a=A.labels[c.name]||'',b=B.labels[c.name]||'';const diff=a&&b&&a!==b;const v=fin[c.name]||'';const auto=!st.final[c.name]&&!!v;const moot=stopped&&v!=='false';
   h+=`<tr class="${diff?'diff':''}"><td><div class=lab>${c.label}</div><div class=help>${c.help}</div></td><td>${L(a,A.raw[c.name])}</td><td>${L(b,B.raw[c.name])}</td>
   <td><div class="tog${auto?' auto':''}" data-c="${c.name}" style="${moot?'opacity:.45':''}">${['true','false','unclear'].map(o=>`<button class="${o[0]}${v===o?' on':''}" data-v="${o}">${o[0].toUpperCase()}</button>`).join('')}<button class="x" data-v="" title="not assessed">–</button></div></td>
   <td>${diff?`<select class=reason data-c="${c.name}"><option value="">— pick —</option>${REASONS.map(([k,l])=>`<option value="${k}"${st.reasons[c.name]===k?' selected':''}>${l}</option>`).join('')}</select>`:''}</td></tr>`}
  h+=`</table>`}
 if(r.tiers.split('|').includes('T1')){const n=t1n(r,st);h+=`<div class=row><label>t1_n</label><input type=number id=t1n placeholder="-1 if not stated" value="${n===null?'':n}"><span class=status>${A.name}: ${A.t1_n??'—'} · ${B.name}: ${B.t1_n??'—'}</span></div>`}
 h+=`<div class=row style="display:block"><label>rationale</label><textarea id=rat placeholder="what in the abstract decides the contested criteria — one or two sentences, quote where possible (this goes to the prompt-improvement loop)">${esc(st.rationale)}</textarea></div>`;
 h+=`<div class=row style="display:block"><label>general rule</label><textarea id=gui placeholder="optional: a rule this case suggests, stated so that it generalises ('X counts as a work outcome when …')">${esc(st.guidance)}</textarea></div>`;
 const open=r.tiers.split('|').filter(t=>!tierDone(fin,t));
 h+=`<div class=status>${open.length?'<span class=open>unresolved</span>: '+open.join(', ')+' still open':'<span class=done>resolved</span>'+(st.adjudicated_at?' — '+st.adjudicated_at.slice(0,16).replace('T',' '):' (prefilled from agreement)')}</div>`;
 f.innerHTML=h;
 f.querySelectorAll('.tog button').forEach(b=>b.addEventListener('click',()=>{const c=b.parentElement.dataset.c;const cur=stored(r.id);if(b.dataset.v==='')cur.final[c]='';else cur.final[c]=(finals(r,cur)[c]===b.dataset.v&&cur.final[c])?'':b.dataset.v;if(cur.final[c]===''&&!prefill(r)[c])delete cur.final[c];save(r,cur);render()}));
 f.querySelectorAll('select.reason').forEach(s=>s.addEventListener('change',e=>{const cur=stored(r.id);cur.reasons[s.dataset.c]=e.target.value;save(r,cur)}));
 if($('#t1n'))$('#t1n').addEventListener('change',e=>{const cur=stored(r.id);cur.t1_n=e.target.value;save(r,cur)});
 let t1=null,t2=null;$('#rat').addEventListener('input',e=>{clearTimeout(t1);t1=setTimeout(()=>{const cur=stored(r.id);cur.rationale=e.target.value;save(r,cur)},400)});
 $('#gui').addEventListener('input',e=>{clearTimeout(t2);t2=setTimeout(()=>{const cur=stored(r.id);cur.guidance=e.target.value;save(r,cur)},400)})}
function go(i){idx=i;render();window.scrollTo(0,0)}
function nextUnresolved(){const q=queue();for(let k=1;k<=q.length;k++){const j=(idx+k)%q.length;if(!resolved(q[j],stored(q[j].id))){go(j);return}}status('nothing unresolved in this queue')}
document.addEventListener('keydown',e=>{const tag=document.activeElement.tagName;if(tag==='TEXTAREA'||tag==='INPUT'||tag==='SELECT'){if(e.key==='Escape')document.activeElement.blur();return}
 const k=e.key;if(k==='j'||k==='ArrowRight')go(idx+1);else if(k==='k'||k==='ArrowLeft')go(idx-1);else if(k==='n')nextUnresolved()});
$('#prev').onclick=()=>go(idx-1);$('#next').onclick=()=>go(idx+1);$('#nextun').onclick=nextUnresolved;
function rows(){return RECS.filter(r=>r.coders.length>=2).map(r=>{const st=stored(r.id);const fin=finals(r,st);const ex={};for(const c of CRIT)ex[c.name]=fin[c.name]||'';const rs={};for(const c of CRIT)rs['reason_'+c.name]=st.reasons[c.name]||'';
 return {record_id:r.id,resolved:resolved(r,st)?1:0,adjudicated_at:st.adjudicated_at,last_changed:st.last_changed,adjudicators:$('#who').value,tiers:r.tiers,category:r.category,theme:r.theme||'',group:r.group||'',cells:r.cells,...ex,t1_n:t1n(r,st),...rs,rationale:st.rationale,guidance:st.guidance}})}
function download(name,text,type){const a=document.createElement('a');a.href=URL.createObjectURL(new Blob([text],{type}));a.download=name;document.body.appendChild(a);a.click();setTimeout(()=>{URL.revokeObjectURL(a.href);a.remove()},500)}
const stamp=()=>new Date().toISOString().slice(0,10);
$('#expjson').onclick=()=>download(`adjudication_${stamp()}.json`,JSON.stringify({adjudication:true,adjudicators:$('#who').value,exported_at:new Date().toISOString(),records:rows()},null,1),'application/json');
$('#expcsv').onclick=()=>{const rs=rows();const cols=Object.keys(rs[0]);const q=v=>'"'+String(v??'').replace(/"/g,'""')+'"';download(`adjudication_${stamp()}.csv`,[cols.join(',')].concat(rs.map(r=>cols.map(c=>q(r[c])).join(','))).join('\n'),'text/csv')};
$('#impbtn').onclick=()=>$('#imp').click();
$('#imp').addEventListener('change',e=>{const f=e.target.files[0];if(!f)return;f.text().then(t=>{const d=JSON.parse(t);let n=0;for(const row of (d.records||[])){const cur=stored(row.record_id);if(row.last_changed&&(!cur.last_changed||row.last_changed>cur.last_changed)){const st=blank();for(const c of CRIT)if(row[c.name])st.final[c.name]=row[c.name];for(const c of CRIT)if(row['reason_'+c.name])st.reasons[c.name]=row['reason_'+c.name];st.t1_n=row.t1_n??null;st.rationale=row.rationale||'';st.guidance=row.guidance||'';st.adjudicated_at=row.adjudicated_at;st.last_changed=row.last_changed;LS.set(key(row.record_id),JSON.stringify(st));n++}}
 status(`imported ${n} newer records`);render()})});
$('#who').value=LS.get('adj:who')||'';$('#who').addEventListener('change',e=>LS.set('adj:who',e.target.value));
$('#proto').textContent=DATA.protocol;
themeMenu();
render();
</script></body></html>
"""


def build_page(out):
    pool = load_pool()
    sample = load_sample()
    assignment = {r["record_id"]: r for r in read_csv(SCREEN / "labels_assignment.csv")}
    rule = {(r["labeler"], r["record_id"]): r for r in read_csv(SCREEN / "labels_long.csv")}
    raw = {(r["labeler"], r["record_id"]): r for r in read_csv(SCREEN / "labels_long_raw.csv")} \
        if (SCREEN / "labels_long_raw.csv").exists() else {}
    queue = {r["record_id"]: r for r in read_csv(SCREEN / "adjudication_queue.csv")} \
        if (SCREEN / "adjudication_queue.csv").exists() else {}
    themes, groups = {}, {}
    if (SCREEN / "adjudication_themes.csv").exists():
        for r in read_csv(SCREEN / "adjudication_themes.csv"):
            themes[r["record_id"]], groups[r["record_id"]] = r["theme"], r.get("group", "")
    recs = []
    for rid, asg in assignment.items():
        e = pool.get(rid, {})
        tiers = row_tiers(sample.get(rid, {}))
        coders = []
        for coder in (asg["coder_a"], asg["coder_b"]):
            r = rule.get((coder, rid))
            if not r or not int(r.get("complete") or 0):
                continue
            x = raw.get((coder, rid), {})
            n = parse_n(r.get("t1_n")) if (r.get("t1_n") or "").strip() else None
            coders.append({"name": coder, "labels": {c: r.get(c, "") for c in ALL_CRITERIA},
                           "raw": {c: x.get(c, "") for c in ALL_CRITERIA}, "t1_n": n,
                           "flag": str(r.get("flag") or "") in ("1", "true", "True"), "notes": r.get("notes", "")})
        q = queue.get(rid)
        recs.append({"id": rid, "title": e.get("title") or sample.get(rid, {}).get("title", ""),
                     "abstract": e.get("abstract") or "",
                     "link": f"https://doi.org/{e['doi']}" if e.get("doi") else (e.get("url") or ""),
                     "tiers": "|".join(tiers), "category": q["category"] if (q and len(coders) == 2) else "pending",
                     "cells": q["cells"] if q else "", "theme": themes.get(rid, ""), "group": groups.get(rid, ""),
                     "coders": coders})
    order = {"verdict": 0, "reason": 1, "recorded": 2, "flagged": 3, "agreed": 4, "pending": 5}
    torder = {k: i for i, k in enumerate(THEMES)}
    recs.sort(key=lambda r: (order[r["category"]], torder.get(r["theme"], 99), r["group"], r["tiers"], r["id"]))
    data = {"criteria": [{"name": c, "tier": t, "label": HELP[c][0], "help": HELP[c][1]}
                         for t in TIERS for c in CRITERIA[t]],
            "tier_label": TIER_LABEL, "categories": list(order), "cat_label": CAT_LABEL,
            "reasons": REASONS, "themes": THEMES, "records": recs,
            "protocol": (CRITERIA_FILE).read_text(encoding="utf-8")}
    html = TEMPLATE.replace("__DATA__", json.dumps(data, ensure_ascii=False).replace("</", "<\\/"))
    out.parent.mkdir(parents=True, exist_ok=True)
    out.write_text(html, encoding="utf-8")
    cats = Counter(r["category"] for r in recs)
    print(f"{out}  ({len(recs)} records, {out.stat().st_size // 1024} KB; {dict(cats)}; "
          f"{sum(1 for r in recs if r['theme'])} with a theme)")


def collect(exports):
    """Newest export row per record from adjudication_*.json / .csv (JSON flagged adjudication,
    CSV with a 'resolved' column)."""
    latest = {}
    files = []
    for f in sorted(p for p in Path(exports).glob("*") if p.suffix.lower() in (".json", ".csv")):
        if f.suffix.lower() == ".csv":
            recs = read_csv(f)
            if not recs or "resolved" not in recs[0]:
                continue
        else:
            try:
                d = json.loads(f.read_text(encoding="utf-8"))
            except ValueError:
                continue
            if not d.get("adjudication"):
                continue
            recs = d.get("records", [])
        files.append(f)
        for r in recs:
            rid = r.get("record_id")
            if not rid:
                continue
            if rid not in latest or (r.get("last_changed") or "") >= (latest[rid].get("last_changed") or ""):
                latest[rid] = r                       # ties: the later export file wins
    return files, latest


def write_reference(latest):
    sample = load_sample()
    long = {(r["labeler"], r["record_id"]): r for r in read_csv(SCREEN / "labels_long.csv")}
    assignment = {r["record_id"]: r for r in read_csv(SCREEN / "labels_assignment.csv")}
    ref, adj, unresolved = [], [], []
    for rid, r in sorted(latest.items()):
        tiers = row_tiers(sample.get(rid, {}))
        agg = apply_stop_rule(reference_agg(r), tiers)
        if not int(r.get("resolved") or 0) or not record_labelled(agg, tiers):
            unresolved.append(rid)
            continue
        s = sample.get(rid, {})
        row = {"record_id": rid, "stratum": s.get("stratum", ""), "weight": s.get("weight", ""),
               "split": s.get("split", ""), "tiers": "|".join(tiers), "title": s.get("title", ""),
               "link": s.get("link", "")}
        row.update({c: agg.get(c, "") for c in ALL_CRITERIA})
        row["t1_n"] = str(parse_n(r.get("t1_n"))) if "T1" in tiers else ""
        asg = assignment.get(rid, {})
        notes = [f"{coder}: {long[(coder, rid)].get('notes', '')}" for coder in
                 (asg.get("coder_a"), asg.get("coder_b")) if (coder, rid) in long
                 and (long[(coder, rid)].get("notes") or "").strip()]
        if (r.get("rationale") or "").strip():
            notes.append(f"adjudication: {r['rationale'].strip()}")
        row["notes"] = " | ".join(notes)
        ref.append(row)
        reasons = {c: r.get(f"reason_{c}") for c in ALL_CRITERIA if (r.get(f"reason_{c}") or "").strip()}
        adj.append({"record_id": rid, "split": s.get("split", ""), "tiers": "|".join(tiers),
                    "category": r.get("category", ""), "theme": r.get("theme", ""), "cells": r.get("cells", ""),
                    "reasons": "|".join(f"{c}={v}" for c, v in reasons.items()),
                    "rationale": (r.get("rationale") or "").strip(), "guidance": (r.get("guidance") or "").strip(),
                    "final_verdicts": " ".join(f"{t}:{v}" for t, v in decide(agg, tiers)["verdicts"].items()),
                    "adjudicated_at": r.get("adjudicated_at") or "", "adjudicators": r.get("adjudicators") or ""})
    write_csv(SCREEN / "labels_reference.csv", ref, REF_COLS)
    write_csv(SCREEN / "adjudication.csv", adj, ADJ_COLS)
    return ref, adj, unresolved


def adjudication_report(adj, unresolved):
    lines = ["# Adjudication", "", f"{len(adj)} records resolved; {len(unresolved)} exported but unresolved.", ""]
    by_type, by_crit = Counter(), Counter()
    for a in adj:
        for pair in filter(None, a["reasons"].split("|")):
            c, v = pair.split("=", 1)
            by_type[v] += 1
            by_crit[(c, v)] += 1
    lines += ["| reason | contested cells |", "|---|---|"]
    lines += [f"| {k} | {n} |" for k, n in by_type.most_common()]
    lines += ["", "| criterion | " + " | ".join(k for k, _ in REASONS) + " |", "|---|" + "---|" * len(REASONS)]
    for c in ALL_CRITERIA:
        row = [by_crit[(c, k)] for k, _ in REASONS]
        if sum(row):
            lines.append(f"| {c} | " + " | ".join(str(x) for x in row) + " |")
    by_theme = Counter(a["theme"] for a in adj if a["theme"])
    if by_theme:
        lines += ["", "| theme | records | final: include / full text / exclude (first tier) |", "|---|---|---|"]
        for k, n in by_theme.most_common():
            v = Counter(a["final_verdicts"].split()[0].split(":")[1] for a in adj if a["theme"] == k and a["final_verdicts"])
            lines.append(f"| {THEMES.get(k, k)} | {n} | {v['include']} / {v['full_text']} / {v['exclude']} |")
    lines += ["", "| split | resolved | with rationale | with a general rule |", "|---|---|---|---|"]
    for split in ("tune_seen", "tune_dev", "test"):
        rows = [a for a in adj if a["split"] == split]
        lines.append(f"| {split} | {len(rows)} | {sum(bool(a['rationale']) for a in rows)} | "
                     f"{sum(bool(a['guidance']) for a in rows)} |")
    rules = [a for a in adj if a["guidance"] and a["split"] == "tune_seen"]
    if rules:
        lines += ["", "## General rules written on tuning records (what the agent may see)", ""]
        lines += [f"- {a['record_id']}: {a['guidance']}" for a in rules]
    held = sum(1 for a in adj if a["guidance"] and a["split"] != "tune_seen")
    if held:
        lines += ["", f"{held} general rules were written on dev or test records; they are kept in "
                  "adjudication.csv but not shown to the agent."]
    return lines


def main() -> int:
    ap = argparse.ArgumentParser(description=__doc__,
                                 formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--collect", action="store_true", help="exports -> labels_reference.csv, adjudication.csv")
    ap.add_argument("--exports", default=str(EXPORTS))
    ap.add_argument("--out", default=str(SCREEN / "labelling" / "adjudication.html"))
    a = ap.parse_args()
    if not a.collect:
        build_page(Path(a.out))
        return 0
    files, latest = collect(a.exports)
    if not files:
        print(f"no adjudication exports under {a.exports}", file=sys.stderr)
        return 1
    ref, adj, unresolved = write_reference(latest)
    lines = adjudication_report(adj, unresolved)
    rep = SCREEN / "reports" / "adjudication.md"
    rep.parent.mkdir(parents=True, exist_ok=True)
    rep.write_text("\n".join(lines) + "\n")
    print(f"{len(files)} adjudication export(s); {len(ref)} records -> labels_reference.csv; "
          f"adjudication.csv; {rep.relative_to(SCREEN)}")
    if unresolved:
        print(f"unresolved (not in the reference): {len(unresolved)}: {' '.join(unresolved[:10])}"
              f"{' …' if len(unresolved) > 10 else ''}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
