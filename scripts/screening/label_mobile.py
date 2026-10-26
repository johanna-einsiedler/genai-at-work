#!/usr/bin/env python3
"""Phone-friendly labelling pages for one labelling batch, one page per coder.

    python3 -m scripts.screening.label_mobile --batch 2 --tier T3            # write the pages
    python3 -m scripts.screening.label_mobile --collect DIR --coder coder1   # store documents -> an export file

One record per screen: title, link, abstract, then the tier's criteria as large true / false /
unclear buttons; previous / next in a bar at the bottom, swipe to move, a map of all records.
Published as a claude.ai artifact, a page saves every label to the artifact's store (collection
`labels`, one document per record) and keeps a copy in the browser; opened from disk, or by a
viewer who cannot write to the store, it saves in the browser only and offers a JSON export in
the shape collect_labels.py reads. The pages are written without <html>/<head>/<body>: the
publish step adds them.

--collect turns the documents pulled from a page's store (one JSON file per record, as the
Artifact tool saves them) into labels_<coder>_<date>.json in screening/abstract/labelling/exports/,
where collect_labels.py picks it up like any other export.
"""

import argparse
import csv
import json
import random
import sys
from datetime import datetime, timezone
from pathlib import Path

if __package__ in (None, ""):
    sys.path.insert(0, str(Path(__file__).resolve().parents[2]))
    __package__ = "scripts.screening"

from ..paths import ABSTRACT_T3, CRITERIA_FILE  # noqa: E402
from .common import CRITERIA, SCREEN, load_pool, read_csv  # noqa: E402
from .label_ui import TIER_LABEL  # noqa: E402
from .metalens_preset import HELP  # noqa: E402

N_FIELD = ('<label class="field">Analytic sample of human participants (\u22121 if not stated)'
           '<input type="number" id="t1n" inputmode="numeric"></label>')

TEMPLATE = r"""<title>__TITLE__</title>
<meta name="claude:viewport-fit-sides" content="cover">
<link rel="preconnect" href="https://fonts.googleapis.com">
<link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link rel="stylesheet" href="https://fonts.googleapis.com/css2?family=IBM+Plex+Mono&family=IBM+Plex+Sans:wght@400;500;600&family=Literata:opsz,wght@7..72,400;7..72,600&display=swap">
<style>
/* Layout: one record per screen. Reading column (title, abstract), then the four criteria as
   thumb-sized buttons; previous / next in a bar at the bottom. Two columns from 900px. */
:root{
  --bg:#eef0f4; --surface:#ffffff; --ink:#1b2130; --muted:#5b6476; --line:#d6dbe4; --accent:#2c4c9c; --on-accent:#ffffff;
  --yes:#1d7247; --yes-bg:#e3f2ea; --no:#b02a1d; --no-bg:#fbe8e5; --maybe:#8f6200; --maybe-bg:#f8eed6;
  --scrim:rgba(17,21,30,.45); --shadow:0 -6px 24px rgba(17,21,30,.08);
  --read:"Literata", Georgia, "Times New Roman", serif;
  --ui:"IBM Plex Sans", system-ui, -apple-system, "Segoe UI", Roboto, sans-serif;
  --mono:"IBM Plex Mono", ui-monospace, Menlo, Consolas, monospace;
  --bar-h:64px;
}
@media (prefers-color-scheme: dark){:root:not([data-theme="light"]){
  --bg:#11141b; --surface:#1a1f29; --ink:#e5e8ef; --muted:#9ba3b4; --line:#2d3441; --accent:#93abf0; --on-accent:#0e1320;
  --yes:#62c897; --yes-bg:#163326; --no:#f2907f; --no-bg:#3a1d1a; --maybe:#e2b552; --maybe-bg:#372c13;
  --scrim:rgba(0,0,0,.6); --shadow:0 -6px 24px rgba(0,0,0,.4); color-scheme:dark}}
:root[data-theme="dark"]{
  --bg:#11141b; --surface:#1a1f29; --ink:#e5e8ef; --muted:#9ba3b4; --line:#2d3441; --accent:#93abf0; --on-accent:#0e1320;
  --yes:#62c897; --yes-bg:#163326; --no:#f2907f; --no-bg:#3a1d1a; --maybe:#e2b552; --maybe-bg:#372c13;
  --scrim:rgba(0,0,0,.6); --shadow:0 -6px 24px rgba(0,0,0,.4); color-scheme:dark}
*{box-sizing:border-box}
body{background:var(--bg);color:var(--ink);font:16px/1.45 var(--ui);-webkit-text-size-adjust:100%}
body::before{content:"";position:fixed;inset:0 0 auto;height:env(safe-area-inset-top,0px);z-index:10;background:var(--surface)}
button{font:inherit;color:inherit;cursor:pointer}
:focus-visible{outline:2px solid var(--accent);outline-offset:2px}
.gutter{padding-left:max(16px,env(safe-area-inset-left,0px));padding-right:max(16px,env(safe-area-inset-right,0px))}

/* top bar */
.top{position:sticky;top:env(safe-area-inset-top,0px);z-index:9;background:var(--surface);border-bottom:1px solid var(--line)}
.top-in{display:flex;align-items:center;gap:12px;padding-block:10px;max-width:1120px;margin:0 auto}
.brand{display:flex;flex-direction:column;min-width:0;flex:1}
.brand b{font-size:12px;letter-spacing:.08em;text-transform:uppercase;color:var(--muted);font-weight:600}
.count{font-variant-numeric:tabular-nums;font-weight:600;font-size:15px;display:flex;align-items:center;gap:10px}
.meter{flex:1;max-width:220px;height:6px;border-radius:3px;background:var(--line);overflow:hidden}
.meter i{display:block;height:100%;width:0;background:var(--accent)}
.dot{width:9px;height:9px;border-radius:50%;background:var(--muted);flex:none}
.dot.ok{background:var(--yes)} .dot.busy{background:var(--maybe)} .dot.err{background:var(--no)}
.tbtn{border:1px solid var(--line);background:var(--surface);border-radius:8px;padding:8px 12px;font-size:14px;font-weight:500;min-height:40px}

/* record */
main{max-width:1120px;margin:0 auto;padding-block:16px calc(var(--bar-h) + 28px + env(safe-area-inset-bottom,0px));display:grid;gap:16px}
@media (min-width:900px){main{grid-template-columns:minmax(0,1.3fr) minmax(320px,1fr);align-items:start}
  .judge{position:sticky;top:calc(env(safe-area-inset-top,0px) + 76px)}}
.rec{min-width:0}
.meta{display:flex;flex-wrap:wrap;gap:4px 12px;color:var(--muted);font-size:13px;margin-bottom:8px}
.mono{font-family:var(--mono);font-size:12px}
h1{font:600 1.3rem/1.3 var(--read);margin:0 0 6px;text-wrap:balance;overflow-wrap:anywhere}
.open{display:inline-block;font-size:14px;color:var(--accent);margin-bottom:14px;text-decoration:none;font-weight:500}
.open:hover{text-decoration:underline}
.abs{font:400 1.06rem/1.62 var(--read);max-width:65ch;margin:0;white-space:pre-wrap;overflow-wrap:anywhere}

/* criteria */
.judge{background:var(--surface);border:1px solid var(--line);border-radius:12px;padding:14px;display:grid;gap:14px;min-width:0}
.judge h2{margin:0;font-size:12px;letter-spacing:.08em;text-transform:uppercase;color:var(--muted);font-weight:600}
.crit{display:grid;gap:7px}
.crit-head{display:flex;align-items:center;gap:8px}
.num{font:600 12px var(--mono);color:var(--muted);width:16px;flex:none}
.lab{font-weight:600;flex:1;min-width:0}
.help-btn{border:1px solid var(--line);background:transparent;border-radius:50%;width:30px;height:30px;font-size:14px;color:var(--muted);flex:none}
.help{margin:0 0 0 24px;font-size:14px;color:var(--muted)}
.seg{display:grid;grid-template-columns:repeat(3,1fr);gap:6px;margin-left:24px}
.seg button{min-height:46px;border-radius:9px;border:1px solid var(--line);background:var(--surface);font-weight:500;font-size:15px}
.seg button.t[aria-pressed="true"]{background:var(--yes-bg);border-color:var(--yes);color:var(--yes)}
.seg button.f[aria-pressed="true"]{background:var(--no-bg);border-color:var(--no);color:var(--no)}
.seg button.u[aria-pressed="true"]{background:var(--maybe-bg);border-color:var(--maybe);color:var(--maybe)}
.crit.moot .seg button[aria-pressed="false"]{opacity:.45}
.state{font-size:14px;color:var(--muted);margin:0}
.state.done{color:var(--yes);font-weight:600}
details.more{border-top:1px solid var(--line);padding-top:10px}
details.more summary{cursor:pointer;font-size:14px;color:var(--muted);min-height:32px;display:flex;align-items:center}
.field{display:grid;gap:4px;margin-top:10px;font-size:14px}
.field input[type=number],.field textarea{font:inherit;font-size:16px;color:var(--ink);background:var(--bg);border:1px solid var(--line);border-radius:8px;padding:8px 10px;width:100%}
.field textarea{min-height:84px;resize:vertical}
.check{display:flex;align-items:center;gap:8px;margin-top:10px;font-size:15px}
.check input{width:20px;height:20px}

/* bottom bar */
.bar{position:fixed;left:0;right:0;bottom:0;z-index:9;background:var(--surface);border-top:1px solid var(--line);box-shadow:var(--shadow);padding-bottom:env(safe-area-inset-bottom,0px)}
.bar-in{display:grid;grid-template-columns:1fr 1.3fr 1fr;gap:8px;padding-block:9px;max-width:1120px;margin:0 auto}
.bar button{min-height:46px;border-radius:10px;border:1px solid var(--line);background:var(--surface);font-weight:600;font-size:15px}
.bar button.primary{background:var(--accent);border-color:var(--accent);color:var(--on-accent)}
.bar button:disabled{opacity:.4;cursor:default}

/* sheets */
.scrim{position:fixed;inset:0;background:var(--scrim);z-index:20}
.sheet{position:fixed;left:0;right:0;bottom:0;z-index:21;background:var(--surface);border-top:1px solid var(--line);border-radius:16px 16px 0 0;max-height:85vh;overflow:auto;padding-bottom:calc(16px + env(safe-area-inset-bottom,0px))}
.sheet-in{max-width:720px;margin:0 auto;padding-block:14px;display:grid;gap:14px}
.sheet-head{display:flex;align-items:center;justify-content:space-between;gap:10px}
.sheet-head h2{margin:0;font-size:17px}
.legend{display:flex;flex-wrap:wrap;gap:6px 14px;font-size:13px;color:var(--muted)}
.legend span::before{content:"";display:inline-block;width:10px;height:10px;border-radius:3px;margin-right:6px;vertical-align:-1px;background:var(--line)}
.legend .l-done::before{background:var(--accent)} .legend .l-part::before{background:var(--maybe)}
.grid{display:grid;grid-template-columns:repeat(auto-fill,minmax(40px,1fr));gap:6px}
.grid button{min-height:40px;border-radius:7px;border:1px solid var(--line);background:var(--bg);font:500 13px var(--mono);font-variant-numeric:tabular-nums}
.grid button.done{background:var(--accent);border-color:var(--accent);color:var(--on-accent)}
.grid button.part{background:var(--maybe-bg);border-color:var(--maybe);color:var(--maybe)}
.grid button.cur{outline:2px solid var(--ink);outline-offset:1px}
.note{font-size:14px;color:var(--muted);margin:0}
.wide{width:100%;min-height:46px;border-radius:10px;border:1px solid var(--accent);background:var(--accent);color:var(--on-accent);font-weight:600}
pre.proto{white-space:pre-wrap;font:13px/1.5 var(--mono);background:var(--bg);border:1px solid var(--line);border-radius:10px;padding:12px;margin:0;max-height:50vh;overflow:auto}
@media (prefers-reduced-motion:no-preference){.sheet{animation:up .18s ease-out}@keyframes up{from{transform:translateY(24px);opacity:.6}to{transform:none;opacity:1}}}
</style>

<header class="top"><div class="top-in gutter">
  <div class="brand"><b>__HEADING__</b>
    <span class="count"><span id="count">0 / 0</span><span class="meter" aria-hidden="true"><i id="meter"></i></span><span class="dot" id="dot" title="saving status"></span></span></div>
  <button class="tbtn" id="open-map" type="button">Map</button>
  <button class="tbtn" id="open-more" type="button">More</button>
</div></header>

<main class="gutter">
  <article class="rec" id="rec">
    <div class="meta"><span id="pos"></span><span class="mono" id="rid"></span></div>
    <h1 id="title"></h1>
    <a class="open" id="link" target="_blank" rel="noopener">Open the paper</a>
    <p class="abs" id="abstract"></p>
  </article>
  <section class="judge" aria-label="Criteria">
    <h2>Judge from the title and abstract</h2>
    <div id="crits"></div>
    <p class="state" id="state"></p>
    <details class="more" id="more-fields"><summary>__MORE_LABEL__</summary>
      __N_FIELD__
      <label class="check"><input type="checkbox" id="flag"> Flag for discussion</label>
      <label class="field">Note<textarea id="notes" placeholder="anything a second reader should know"></textarea></label>
    </details>
  </section>
</main>

<nav class="bar" aria-label="Move between records"><div class="bar-in gutter">
  <button type="button" id="prev">Previous</button>
  <button type="button" id="nextun">Next unlabelled</button>
  <button type="button" id="next">Next</button>
</div></nav>

<div class="scrim" id="scrim" hidden></div>
<section class="sheet" id="map" hidden aria-label="All records"><div class="sheet-in gutter">
  <div class="sheet-head"><h2>All records</h2><button class="tbtn" type="button" data-close>Close</button></div>
  <div class="legend"><span class="l-done">labelled</span><span class="l-part">started</span><span>not yet</span></div>
  <div class="grid" id="grid"></div>
</div></section>
<section class="sheet" id="more" hidden aria-label="More"><div class="sheet-in gutter">
  <div class="sheet-head"><h2>Saving and criteria</h2><button class="tbtn" type="button" data-close>Close</button></div>
  <p class="note" id="save-note"></p>
  <button class="wide" type="button" id="export">Save labels as JSON</button>
  <p class="note" id="export-note" hidden></p>
  <p class="note">Swipe left or right on the abstract to move. On a keyboard, use the arrow keys, and N for the next unlabelled record. A false on any criterion completes the record.</p>
  <details><summary>Screening criteria (the protocol)</summary><pre class="proto" id="proto"></pre></details>
</div></section>

<script>
(function(){
const DATA = __DATA__;
const CRIT = DATA.criteria, CN = CRIT.map(c => c.name), RECS = DATA.records;
const KEY = "__KEY__";
const $ = s => document.querySelector(s);
const store = {
  get(k){ try { return localStorage.getItem(KEY + ":" + k) } catch (e) { return null } },
  set(k, v){ try { localStorage.setItem(KEY + ":" + k, v); return true } catch (e) { return false } }
};
let labels = {}, pending = new Set();
try { labels = JSON.parse(store.get("labels") || "{}") || {} } catch (e) { labels = {} }
try { pending = new Set(JSON.parse(store.get("pending") || "[]")) } catch (e) { pending = new Set() }
let idx = parseInt(store.get("pos") || "0", 10); if (!(idx >= 0 && idx < RECS.length)) idx = 0;
let mode = "starting", coll = null, uid = null, downloads = null, lastError = "";
const inflight = {}, dirty = {}, noteTimers = {};

const blank = id => ({ record_id: id, t1_n: "", notes: "", flag: false, labelled_at: null, last_changed: null });
const get = id => labels[id] || blank(id);
const complete = l => CN.some(c => l[c] === "false") || CN.every(c => l[c]);
const started = l => CN.some(c => l[c]);
function persist(){ store.set("labels", JSON.stringify(labels)); store.set("pending", JSON.stringify([...pending])) }

function change(id, patch, delayWrite){
  const l = Object.assign({}, get(id), patch);
  l.last_changed = new Date().toISOString();
  if (complete(l) && !l.labelled_at) l.labelled_at = l.last_changed;
  if (uid) l.by = uid;
  labels[id] = l; pending.add(id); persist();
  if (delayWrite){ clearTimeout(noteTimers[id]); noteTimers[id] = setTimeout(() => queueWrite(id), 700) }
  else queueWrite(id);
  status();
}

/* one write at a time per record; a change made during a write is written after it */
function queueWrite(id){
  if (!coll) return;
  if (inflight[id]) { dirty[id] = true; return }
  inflight[id] = write(id).finally(() => {
    inflight[id] = null;
    if (dirty[id]) { dirty[id] = false; queueWrite(id) }
    status();
  });
  status();
}
async function write(id){
  const body = JSON.parse(JSON.stringify(labels[id]));
  const attempt = () => coll.doc(id).set(body);
  try {
    try { await attempt() }
    catch (e) {
      if (e && e.code === "unavailable") { await new Promise(r => setTimeout(r, 600 + Math.random() * 1200)); await attempt() }
      else throw e;
    }
    if ((labels[id] || {}).last_changed === body.last_changed) { pending.delete(id); persist() }
    lastError = "";
  } catch (e) {
    lastError = (e && e.code) || "unavailable";
  }
}
function flushPending(){ for (const id of [...pending]) queueWrite(id) }

function status(){
  const dot = $("#dot"), note = $("#save-note");
  const busy = Object.values(inflight).some(Boolean);
  dot.className = "dot";
  if (mode === "account") {
    if (lastError) { dot.classList.add("err"); note.textContent = "Some labels have not reached your account yet (" + lastError + "). They are kept in this browser and are sent with your next change, or when you reload the page." }
    else if (busy || pending.size) { dot.classList.add("busy"); note.textContent = "Saving to your account…" }
    else { dot.classList.add("ok"); note.textContent = "Every label is saved to your account as you tap, so you can switch between phone and computer." }
  } else if (mode === "device") {
    note.textContent = "Labels are saved in this browser only. Save them as JSON before clearing the browser, and send the file on.";
  } else note.textContent = "Connecting…";
  const canExport = !!downloads || !(window.claude && typeof window.claude.use === "function");
  $("#export").hidden = !canExport;
}

/* static parts, built once */
const critBox = $("#crits");
CRIT.forEach((c, i) => {
  const row = document.createElement("div"); row.className = "crit"; row.dataset.c = c.name;
  const head = document.createElement("div"); head.className = "crit-head";
  const num = document.createElement("span"); num.className = "num"; num.textContent = String(i + 1);
  const lab = document.createElement("span"); lab.className = "lab"; lab.textContent = c.label;
  const hb = document.createElement("button"); hb.type = "button"; hb.className = "help-btn"; hb.textContent = "?";
  hb.setAttribute("aria-label", "What counts for " + c.label); hb.setAttribute("aria-expanded", "false");
  const help = document.createElement("p"); help.className = "help"; help.id = "help-" + c.name; help.textContent = c.help; help.hidden = true;
  hb.setAttribute("aria-controls", help.id);
  hb.addEventListener("click", () => { help.hidden = !help.hidden; hb.setAttribute("aria-expanded", String(!help.hidden)) });
  head.append(num, lab, hb);
  const seg = document.createElement("div"); seg.className = "seg"; seg.setAttribute("role", "group"); seg.setAttribute("aria-label", c.label);
  [["true", "t", "True"], ["false", "f", "False"], ["unclear", "u", "Unclear"]].forEach(([v, cls, text]) => {
    const b = document.createElement("button"); b.type = "button"; b.className = cls; b.dataset.v = v; b.textContent = text; b.setAttribute("aria-pressed", "false");
    b.addEventListener("click", () => { const id = RECS[idx].id; const cur = get(id)[c.name]; change(id, { [c.name]: cur === v ? "" : v }); render(false) });
    seg.append(b);
  });
  row.append(head, help, seg); critBox.append(row);
});
const grid = $("#grid");
RECS.forEach((r, i) => {
  const b = document.createElement("button"); b.type = "button"; b.textContent = String(i + 1); b.setAttribute("aria-label", "Record " + (i + 1));
  b.addEventListener("click", () => { closeSheets(); go(i) }); grid.append(b);
});
$("#proto").textContent = DATA.protocol;

function progress(){
  let done = 0;
  RECS.forEach((r, i) => {
    const l = get(r.id), c = complete(l), s = started(l) || l.notes;
    if (c) done++;
    const b = grid.children[i];
    b.className = (c ? "done" : s ? "part" : "") + (i === idx ? " cur" : "");
  });
  $("#count").textContent = done + " / " + RECS.length;
  $("#meter").style.width = (100 * done / RECS.length) + "%";
  return done;
}

function render(scroll){
  const r = RECS[idx], l = get(r.id);
  store.set("pos", String(idx));
  $("#pos").textContent = "Record " + (idx + 1) + " of " + RECS.length;
  $("#rid").textContent = r.id;
  $("#title").textContent = r.title || "(no title)";
  const a = $("#link"); if (r.link) { a.href = r.link; a.hidden = false } else { a.removeAttribute("href"); a.hidden = true }
  $("#abstract").textContent = r.abstract || "(no abstract)";
  const anyFalse = CN.some(c => l[c] === "false");
  critBox.querySelectorAll(".crit").forEach(row => {
    const v = l[row.dataset.c] || "";
    row.classList.toggle("moot", anyFalse && v !== "false");
    row.querySelectorAll(".seg button").forEach(b => b.setAttribute("aria-pressed", String(b.dataset.v === v)));
  });
  const st = $("#state"), left = CN.filter(c => !l[c]).length;
  if (complete(l)) { st.className = "state done"; st.textContent = anyFalse ? "Complete: a criterion is false" : "Complete: no criterion is false" }
  else { st.className = "state"; st.textContent = left + (left === 1 ? " criterion" : " criteria") + " left. A false completes the record." }
  const t1n = $("#t1n"), notes = $("#notes"), flag = $("#flag");
  if (t1n && document.activeElement !== t1n) t1n.value = (l.t1_n === null || l.t1_n === undefined) ? "" : l.t1_n;
  if (document.activeElement !== notes) notes.value = l.notes || "";
  flag.checked = !!l.flag;
  $("#prev").disabled = idx === 0; $("#next").disabled = idx === RECS.length - 1;
  $("#nextun").classList.toggle("primary", complete(l));
  progress();
  if (scroll) window.scrollTo(0, 0);
}
function go(i){ if (i < 0 || i >= RECS.length) return; idx = i; render(true) }
function nextUnlabelled(){
  for (let k = 1; k <= RECS.length; k++) { const j = (idx + k) % RECS.length; if (!complete(get(RECS[j].id))) { go(j); return } }
  $("#state").textContent = "Every record is labelled.";
}
$("#prev").addEventListener("click", () => go(idx - 1));
$("#next").addEventListener("click", () => go(idx + 1));
$("#nextun").addEventListener("click", nextUnlabelled);
if ($("#t1n")) $("#t1n").addEventListener("change", e => { change(RECS[idx].id, { t1_n: e.target.value }); render(false) });
$("#flag").addEventListener("change", e => { change(RECS[idx].id, { flag: e.target.checked }); render(false) });
$("#notes").addEventListener("input", e => { change(RECS[idx].id, { notes: e.target.value }, true); progress() });

/* swipe on the record to move */
let sx = null, sy = null;
$("#rec").addEventListener("touchstart", e => { const t = e.changedTouches[0]; sx = t.clientX; sy = t.clientY }, { passive: true });
$("#rec").addEventListener("touchend", e => {
  if (sx === null) return; const t = e.changedTouches[0], dx = t.clientX - sx, dy = t.clientY - sy; sx = sy = null;
  if (Math.abs(dx) > 70 && Math.abs(dy) < 45) go(idx + (dx < 0 ? 1 : -1));
}, { passive: true });
document.addEventListener("keydown", e => {
  const tag = (document.activeElement && document.activeElement.tagName) || "";
  if (tag === "TEXTAREA" || tag === "INPUT") return;
  if (e.key === "ArrowRight") go(idx + 1); else if (e.key === "ArrowLeft") go(idx - 1);
  else if (e.key === "n" || e.key === "N") nextUnlabelled(); else if (e.key === "Escape") closeSheets();
});

/* sheets */
function openSheet(id){ closeSheets(); $("#scrim").hidden = false; $(id).hidden = false; status(); progress() }
function closeSheets(){ $("#scrim").hidden = true; $("#map").hidden = true; $("#more").hidden = true }
$("#open-map").addEventListener("click", () => openSheet("#map"));
$("#open-more").addEventListener("click", () => openSheet("#more"));
$("#scrim").addEventListener("click", closeSheets);
document.querySelectorAll("[data-close]").forEach(b => b.addEventListener("click", closeSheets));

/* export, in the shape audit_page.py --collect reads */
function exportText(){
  const rows = RECS.map(r => { const l = get(r.id); const o = { record_id: r.id, labeler: "__CODER__", labelled_at: l.labelled_at, last_changed: l.last_changed, title: r.title, abstract: r.abstract, link: r.link, tiers: "__TIER__" };
    CN.forEach(c => o[c] = l[c] || ""); o.t1_n = l.t1_n; o.flag = l.flag ? 1 : 0; o.notes = l.notes || ""; return o });
  return JSON.stringify({ coder: "__CODER__", exported_at: new Date().toISOString(), records: rows }, null, 1);
}
$("#export").addEventListener("click", async () => {
  const name = "labels___CODER___" + new Date().toISOString().slice(0, 10) + ".json", note = $("#export-note");
  note.hidden = false;
  if (downloads) {
    try { await downloads.save({ filename: name, data: exportText() }); note.textContent = "Saved " + name + "." }
    catch (e) { const code = e && e.code; note.textContent = code === "declined" ? "Not saved: the save was cancelled." : code === "rate_limited" ? "A save is already open. Finish it, then try again." : "Saving a file is not available here. Your labels are still saved to your account." }
    return;
  }
  const a = document.createElement("a"); a.href = URL.createObjectURL(new Blob([exportText()], { type: "application/json" })); a.download = name;
  document.body.append(a); a.click(); setTimeout(() => { URL.revokeObjectURL(a.href); a.remove() }, 500);
  note.textContent = "Downloaded " + name + ".";
});

render(false); status();

/* the artifact's store, when the page runs as a published artifact */
(async () => {
  const c = window.claude;
  if (!c || typeof c.use !== "function") { mode = "device"; status(); return }
  let db = null, user = null;
  try { [db, user, downloads] = await Promise.all([c.use("db"), c.use("user"), c.use("downloads")]) } catch (e) { db = null }
  if (!db) { mode = "device"; status(); return }
  try { uid = user ? await user.id() : null } catch (e) { uid = null }
  coll = db.collection("labels"); mode = "account"; status();
  let first = true;
  coll.onSnapshot(snap => {
    let changed = false;
    for (const d of snap.docs) {
      const r = d.data(); if (!r) continue;
      const cur = labels[d.id];
      if (!cur || (r.last_changed || "") > (cur.last_changed || "")) { labels[d.id] = Object.assign(blank(d.id), r); pending.delete(d.id); changed = true }
    }
    if (changed) { persist(); render(false) }
    if (first) { first = false; setTimeout(flushPending, 0) }
    status();
  }, err => { coll = null; mode = "device"; lastError = (err && err.code) || "unavailable"; status() });
})();
})();
</script>
"""


def build_page(records, tier, coder, title, heading, protocol):
    crits = CRITERIA[tier]
    data = {"criteria": [{"name": c, "label": HELP[c][0], "help": HELP[c][1]} for c in crits],
            "records": records, "protocol": protocol}
    has_n = tier == "T1"
    page = (TEMPLATE.replace("__TITLE__", title).replace("__HEADING__", heading)
            .replace("__MORE_LABEL__", "Sample size, flag, note" if has_n else "Flag, note")
            .replace("__N_FIELD__", N_FIELD if has_n else "")
            .replace("__KEY__", f"labels_{coder}_batch_{tier}_v1").replace("__CODER__", coder).replace("__TIER__", tier))
    return page.replace("__DATA__", json.dumps(data, ensure_ascii=False).replace("</", "<\\/"))


def records_for(coder, batch, tier, pool, seed):
    sample = [r for r in read_csv(SCREEN / "labels_sample.csv") if (r.get("batch") or "1") == str(batch) and r["stratum"] == tier]
    asg = {r["record_id"]: r for r in read_csv(SCREEN / "labels_assignment.csv")}
    ids = [r["record_id"] for r in sample if coder in (asg[r["record_id"]]["coder_a"], asg[r["record_id"]]["coder_b"])]
    random.Random(f"{seed}|{coder}").shuffle(ids)
    out = []
    for rid in ids:
        e = pool.get(rid)
        if not e:
            continue
        out.append({"id": rid, "title": e.get("title") or "", "abstract": e.get("abstract") or "",
                    "link": f"https://doi.org/{e['doi']}" if e.get("doi") else (e.get("url") or "")})
    return out


def collect(folder, coder, tier):
    pool = load_pool()
    recs = []
    for f in sorted(Path(folder).glob("*.json")):
        d = json.loads(f.read_text())
        d = d.get("data") if isinstance(d.get("data"), dict) else d
        rid = d.get("record_id")
        if not rid or not d.get("last_changed"):
            continue
        e = pool.get(rid, {})
        row = {"record_id": rid, "labeler": coder, "labelled_at": d.get("labelled_at"), "last_changed": d["last_changed"],
               "title": e.get("title") or "", "abstract": e.get("abstract") or "",
               "link": f"https://doi.org/{e['doi']}" if e.get("doi") else (e.get("url") or ""), "tiers": tier}
        for c in CRITERIA[tier]:
            row[c] = d.get(c) or ""
        row["t1_n"] = d.get("t1_n", "")
        row["flag"] = 1 if d.get("flag") else 0
        row["notes"] = d.get("notes") or ""
        recs.append(row)
    out = SCREEN / "labelling" / "exports" / f"labels_{coder}_{datetime.now(timezone.utc).strftime('%Y-%m-%d')}_mobile.json"
    out.write_text(json.dumps({"coder": coder, "exported_at": datetime.now(timezone.utc).isoformat(timespec="seconds"),
                               "records": recs}, ensure_ascii=False, indent=1))
    print(f"{len(recs)} labels -> {out.relative_to(SCREEN.parent.parent)}")
    return 0


def main() -> int:
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--batch", type=int, default=2)
    ap.add_argument("--tier", default="T3")
    ap.add_argument("--coders", default="coder1,coder2,coder3")
    ap.add_argument("--seed", type=int, default=20260921)
    ap.add_argument("--collect", help="folder of store documents to turn into an export file")
    ap.add_argument("--coder", help="with --collect: whose labels they are")
    a = ap.parse_args()
    if a.collect:
        if not a.coder:
            ap.error("--collect needs --coder")
        return collect(a.collect, a.coder, a.tier)
    pool = load_pool()
    protocol = (CRITERIA_FILE).read_text(encoding="utf-8")
    out = (ABSTRACT_T3 if a.tier == "T3" and a.batch >= 2 else SCREEN) / "labelling" / f"batch{a.batch}"
    out.mkdir(parents=True, exist_ok=True)
    for coder in a.coders.split(","):
        recs = records_for(coder, a.batch, a.tier, pool, a.seed)
        label = TIER_LABEL.get(a.tier, a.tier)
        page = build_page(recs, a.tier, coder, f"{label}, {coder}", f"{label}: labelling, {coder}", protocol)
        p = out / f"{coder}_mobile.html"
        p.write_text(page, encoding="utf-8")
        print(f"{coder}: {len(recs)} records -> {p.relative_to(SCREEN.parent.parent)}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
