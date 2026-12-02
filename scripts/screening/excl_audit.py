#!/usr/bin/env python3
"""The exclusion audit: the gate survivors the pass-2 judge (t1v3) puts below the cut, read blind, with ten kept
papers mixed in unmarked. Gold papers are left out (they are decided); the two the gold leaves open pass on.

    python3 -m scripts.screening.excl_audit --draw                 # -> other_criteria/audit/labels_sample.csv (never shared)
    python3 -m scripts.screening.excl_audit --page                 # -> audit/audit.html with file:// links to the PDFs
    python3 -m scripts.screening.excl_audit --page --bundle DIR    # the page with pdfs/<rid>.pdf beside it, zipped (no key)
    python3 -m scripts.screening.excl_audit --page --hosted DIR    # the hosted variant: labels saved in the artifact's store, PDFs linked in the bucket
    python3 -m scripts.screening.excl_audit --score EXPORT.json [EXPORT.json ...]   # the coders' exports against the key

The page shows criteria 1, 2 and 4 as t1v3 words them, the title, year and venue, the abstract and the PDF, nothing of the judge. A coder decides
each criterion (true / false / unclear); a paper is a confirmed exclusion when a coder finds a criterion false, and
passes on otherwise (all true, or anything unclear). With two coders a paper is confirmed only when both confirm;
--score counts, per group, confirmed and passed-on papers, the one-sided 95% Clopper-Pearson bound on the share of
judge exclusions that could not be confirmed, and writes labels_reference.csv: one row per paper read, passed_on = yes for
the papers that rejoin the pipeline; the full-text reads of those papers are typed into its last three columns.

Since 2 December 2026 (the user's decision) this reading is not repeated: it was done once, on every exclusion of the
first pool, and its result is the reference for every judge exclusion made afterwards (later pool records, the
widened search). Those exclusions are automatic and no one reads them; what is reported with them is the rate found
here:

    python3 -m scripts.screening.excl_audit --rate                 # the reference rate, and the exclusions it now stands for
"""
import argparse
import csv
import html
import json
import re
import random
import shutil
import sys
from collections import Counter
from pathlib import Path

if __package__ in (None, ""):
    sys.path.insert(0, str(Path(__file__).resolve().parents[2]))
    __package__ = "scripts.screening"

from ..paths import PDF_DIR, ROOT  # noqa: E402
from .gold_v2 import E, criteria_text  # noqa: E402
from .n_sample import CSS  # noqa: E402

T1 = ROOT / "screening" / "fulltext" / "T1"
SCORES = T1 / "other_criteria" / "fulltext_scores.csv"
GATE = T1 / "sample_size" / "n_first_routing.csv"
GOLD = T1 / "other_criteria" / "calibration" / "labels_reference.csv"
DECISIONS = ROOT / "screening" / "abstract" / "decisions.jsonl"
POOL = ROOT / "data" / "abstracts" / "pool.jsonl"           # the records with their abstracts
OUT = T1 / "other_criteria" / "audit"
KEY = OUT / "labels_sample.csv"                 # the draw (never shared)
REFERENCE = OUT / "labels_reference.csv"        # one row per paper read: the reader's labels and decision, the full-text reads
CUT = 0.05                      # fixed from the gold before any draw (screening/README.md)
DECOY_MIN = 0.5                 # decoys: papers the judge keeps with room to spare
N_DECOYS = 10
SEED = 11
CRITS = ["t1_ai_treatment", "t1_work_outcome", "t1_design"]
CELL = {"t1_ai_treatment": "c1", "t1_work_outcome": "c2", "t1_design": "c4"}


def survivors():
    """The papers the gate does not exclude: under its second rule (n_first_routing_v2.csv) when that file exists."""
    v2 = GATE.with_name("n_first_routing_v2.csv")
    if v2.exists():
        return {r["record_id"] for r in csv.DictReader(v2.open()) if r["verdict_v2"] != "exclude"}
    gate = {r["record_id"]: r for r in csv.DictReader(GATE.open())}
    return {rid for rid, g in gate.items() if g["route"] == "1" or g["verdict"] == "true"}


def titles():
    out = {}
    for line in DECISIONS.open():
        d = json.loads(line)
        out[d["record_id"]] = (d.get("title") or "", d.get("doi") or "")
    return out


def abstracts(ids):
    """record_id -> (abstract, year, venue) for the given papers, from the pool records."""
    out = {}
    for line in POOL.open():
        d = json.loads(line)
        if d.get("record_id") in ids:
            ab = re.sub(r"\s+", " ", re.sub(r"<[^>]+>", " ", html.unescape(d.get("abstract") or ""))).strip()   # some records carry markup
            out[d["record_id"]] = (ab, (d.get("date") or "")[:4], d.get("venue") or "")
    return out


def draw(a):
    surv = survivors()
    gold = {r["record_id"]: r for r in csv.DictReader(GOLD.open())}
    sc = {r["record_id"]: r for r in csv.DictReader(SCORES.open()) if r["status"] == "done" and r["record_id"] in surv}
    missing = sorted(surv - set(sc))
    if missing:
        print(f"WARNING: {len(missing)} survivors have no pass-2 score yet ({', '.join(missing[:5])}{' …' if len(missing) > 5 else ''}); the draw is incomplete")
    ms = lambda r: min(float(r[f"{c}_judge"]) for c in CRITS)
    low = sorted(rid for rid, r in sc.items() if ms(r) < CUT)
    gold_low = [rid for rid in low if rid in gold]
    excluded = [rid for rid in low if rid not in gold]
    pool = sorted(rid for rid, r in sc.items() if ms(r) >= DECOY_MIN and rid not in gold)
    decoys = random.Random(SEED).sample(pool, min(N_DECOYS, len(pool)))
    tt = titles()
    OUT.mkdir(parents=True, exist_ok=True)
    with KEY.open("w", newline="") as fh:
        w = csv.writer(fh)
        w.writerow(["record_id", "group", "score", "c1_judge", "c2_judge", "c4_judge", "title", "doi"])
        for grp, ids in (("judge_excluded", excluded), ("decoy", decoys)):
            for rid in ids:
                r = sc[rid]; t, doi = tt.get(rid, ("", ""))
                w.writerow([rid, grp, f"{ms(r):.3f}"] + [r[f"{c}_judge"] for c in CRITS] + [t[:160], doi])
    gold_open = [rid for rid in gold_low if gold[rid]["verdict"] not in ("include", "exclude")]
    print(f"{len(sc)} survivors scored; {len(low)} below {CUT}: {len(gold_low)} in the gold (decided; {len(gold_open)} open, pass on: {' '.join(gold_open)}), "
          f"{len(excluded)} to audit; {len(decoys)} decoys from {len(pool)} kept papers at or above {DECOY_MIN} -> {KEY}")
    return 0


JS = """
function key(){return 'excl_audit:'+(document.querySelector('#coder').value||'anon')}
function cid(){return (document.querySelector('#coder').value||'anon').replace(/[^A-Za-z0-9_.~:@+-]/g,'_')}
let st={}, db=null; const chains={}, timers={};
function done(s){return s.c1==='false'||s.c2==='false'||s.c4==='false'||!!(s.c1&&s.c2&&s.c4)}
function apply(){document.querySelectorAll('.paper').forEach(p=>{const s=st[p.dataset.rid]||{};p.querySelectorAll('[name]').forEach(el=>{el.value=s[el.name]||''});p.classList.toggle('done',done(s))});prog()}
function load(){try{st=JSON.parse(localStorage.getItem(key())||'{}')}catch(e){st={}} adopt(); apply(); if(db) pull()}
function adopt(){ // labels made before a name was typed sit under 'anon': the first named load takes them over
 const name=document.querySelector('#coder').value.trim(); if(!name||Object.keys(st).length) return;
 let a={}; try{a=JSON.parse(localStorage.getItem('excl_audit:anon')||'{}')}catch(e){} const rids=Object.keys(a); if(!rids.length) return;
 st=a; try{localStorage.setItem(key(),JSON.stringify(st));localStorage.removeItem('excl_audit:anon')}catch(e){}
 if(db) rids.forEach(rid=>{push(rid); chains[rid]=(chains[rid]||Promise.resolve()).then(()=>db.doc('labels/anon__'+rid).delete()).catch(()=>{})})}
function save(p){const s={};p.querySelectorAll('[name]').forEach(el=>{s[el.name]=el.value});s.ts=new Date().toISOString();st[p.dataset.rid]=s;try{localStorage.setItem(key(),JSON.stringify(st))}catch(e){}p.classList.toggle('done',done(s));prog();push(p.dataset.rid)}
function prog(){const n=document.querySelectorAll('.paper').length,d=document.querySelectorAll('.paper.done').length;document.querySelector('#prog').textContent=d+' of '+n+' decided'}
function status(t){const el=document.querySelector('#sync');if(el)el.textContent=t||(db?'saved on the server as you go':'saved in this browser as you go')}
function payload(){return JSON.stringify({coder:document.querySelector('#coder').value,labels:st},null,1)}
function dl(name,text,type){const a=document.createElement('a');a.href=URL.createObjectURL(new Blob([text],{type}));a.download=name;a.click()}
function exportJson(){dl('excl_audit_'+(document.querySelector('#coder').value||'anon')+'.json',payload(),'application/json')}
function copyJson(){const t=payload();const ok=()=>{document.querySelector('#copied').textContent='copied'};const fb=()=>{const ta=document.querySelector('#out');ta.hidden=false;ta.value=t;ta.select();document.querySelector('#copied').textContent='select and copy the text below'};
 if(navigator.clipboard&&navigator.clipboard.writeText){navigator.clipboard.writeText(t).then(ok,fb)}else{fb()}}
async function pull(){try{const snap=await db.collection('labels').where('coder','==',cid()).get();snap.docs.forEach(d=>{const b=d.data()||{};if(b.rid){st[b.rid]={c1:b.c1||'',c2:b.c2||'',c4:b.c4||'',note:b.note||'',ts:b.ts||''}}});apply();try{localStorage.setItem(key(),JSON.stringify(st))}catch(e){}status()}catch(e){status('server not reached ('+((e&&e.code)||'error')+'); saved in this browser')}}
function push(rid){if(!db)return;clearTimeout(timers[rid]);timers[rid]=setTimeout(()=>{const s=st[rid]||{};const body={coder:cid(),rid:rid,c1:s.c1||'',c2:s.c2||'',c4:s.c4||'',note:s.note||'',ts:s.ts||''};
 chains[rid]=(chains[rid]||Promise.resolve()).then(()=>db.doc('labels/'+cid()+'__'+rid).set(body)).then(()=>status(),e=>status('save failed ('+((e&&e.code)||'error')+'); kept in this browser'))},500)}
async function initDb(){if(!(window.claude&&window.claude.use))return;try{db=await window.claude.use('db')}catch(e){db=null}status();if(db)pull()}
function need(){document.querySelector('#need').hidden=!!document.querySelector('#coder').value.trim()}
document.querySelectorAll('.paper').forEach(p=>p.querySelectorAll('[name]').forEach(el=>el.addEventListener('input',()=>save(p))));
try{const c=localStorage.getItem('excl_audit:coder');if(c)document.querySelector('#coder').value=c}catch(e){}
document.querySelector('#coder').addEventListener('input',()=>{try{localStorage.setItem('excl_audit:coder',document.querySelector('#coder').value)}catch(e){}need()});
document.querySelector('#coder').addEventListener('change',load); need(); load(); status(); initDb();
"""
MOBILE = ("@media(max-width:600px){body{margin:10px auto;padding:0 12px;font-size:16px}.paper{padding:12px}form{grid-template-columns:1fr}"
          "form select,form input{font-size:16px;padding:8px}.top{gap:8px}.top .hint{display:none}}"
          "form select{min-height:36px} #out{width:100%;height:120px;font:12px ui-monospace,Menlo,monospace} .abs{font-size:13.5px;line-height:1.5;margin:8px 0 4px;max-width:70ch}")


HOSTED_CSS = (
    # layout: one column of paper cards under a sticky coder bar; colours as tokens so the viewer's dark theme reads
    ":root{--bg:#fff;--fg:#222;--muted:#777;--rule-bg:#f6f6f2;--rule-br:#c9c9b8;--card:#fff;--card-br:#ddd;--done:#f7faff;--done-br:#7a9cd8;"
    "--btn:#f4f4f4;--btn-br:#888;--link:#2b5bb0;--field-br:#bbb}"
    "@media(prefers-color-scheme:dark){:root:not([data-theme='light']){--bg:#17181a;--fg:#e6e6e3;--muted:#9a9a94;--rule-bg:#222420;--rule-br:#5a5a4c;"
    "--card:#1e1f22;--card-br:#3a3b3f;--done:#1c2433;--done-br:#5b7fc0;--btn:#2a2b2e;--btn-br:#666;--link:#8fb0ea;--field-br:#555;color-scheme:dark}}"
    ":root[data-theme='dark']{--bg:#17181a;--fg:#e6e6e3;--muted:#9a9a94;--rule-bg:#222420;--rule-br:#5a5a4c;--card:#1e1f22;--card-br:#3a3b3f;"
    "--done:#1c2433;--done-br:#5b7fc0;--btn:#2a2b2e;--btn-br:#666;--link:#8fb0ea;--field-br:#555;color-scheme:dark}"
    "body{background:var(--bg);color:var(--fg);margin:0 auto;padding-block:16px;padding-left:max(16px,env(safe-area-inset-left,0px));padding-right:max(16px,env(safe-area-inset-right,0px))}"
    ".muted{color:var(--muted)} .rule{background:var(--rule-bg);border-left-color:var(--rule-br)} .paper{background:var(--card);border-color:var(--card-br)}"
    ".paper.done{background:var(--done);border-color:var(--done-br)} button{background:var(--btn);border-color:var(--btn-br);color:var(--fg)} a{color:var(--link)}"
    "form input,form select,form textarea,#coder{border-color:var(--field-br);background:var(--card);color:var(--fg)}"
    ".top{background:var(--bg);border-bottom-color:var(--card-br);top:env(safe-area-inset-top,0px)}"
    "@media(max-width:600px){body{padding-block:10px;padding-left:max(16px,env(safe-area-inset-left,0px));padding-right:max(16px,env(safe-area-inset-right,0px))}}")
BUCKET = "genai-at-work-pdfs"       # private GCS bucket (project robustness-506221, EU); readers are granted by IAM, nothing is public
PDF_URL = f"https://storage.cloud.google.com/{BUCKET}/audit/{{rid}}.pdf"   # authenticated link: opens for a signed-in Google account with read access


def page(a):
    if not KEY.exists():
        print("no key yet: run --draw first"); return 1
    rows = list(csv.DictReader(KEY.open()))
    random.Random(SEED + 1).shuffle(rows)
    abs_ = abstracts({r["record_id"] for r in rows})
    hosted = bool(a.hosted)
    href = (lambda rid: PDF_URL.format(rid=rid)) if hosted else (lambda rid: f"pdfs/{rid}.pdf") if a.bundle else (lambda rid: f"file://{PDF_DIR / (rid + '.pdf')}")
    head = (f"<title>Exclusion Audit</title><style>{CSS}{MOBILE}{HOSTED_CSS}</style>" if hosted else
            f"<!doctype html><meta charset='utf-8'><meta name='viewport' content='width=device-width,initial-scale=1'><title>Full-text audit</title><style>{CSS}{MOBILE}</style>")
    out = [head, "<h1>Full-text audit: criteria 1, 2 and 4 under t1v3</h1>",
           f"<p class='muted'>{len(rows)} papers that passed the sample-size gate. For each, decide criteria 1, 2 and 4 as t1v3 words them, from the PDF. "
           "A paper is excluded when a criterion is false; once you find one false you may leave the others blank. "
           "Mark a criterion unclear when the paper does not let you decide; such papers go on to a full read.</p>",
           f"<div class='rule'>{criteria_text(with_c4=True)}</div>",
           "<div class='top'><label>Coder <input id='coder' placeholder='name' style='font:inherit;padding:3px 6px;border:1px solid #bbb;border-radius:4px'></label>"
           "<span id='need' class='muted'>type your name so your labels are kept under it</span><span id='prog' class='muted'></span>"
           + ("" if hosted else "<button onclick='exportJson()'>Export JSON</button>") + "<button onclick='copyJson()'>Copy JSON</button><span id='copied' class='muted'></span>"
           "<span id='sync' class='muted hint'></span></div><textarea id='out' hidden></textarea>"]
    for i, r in enumerate(rows, 1):
        rid = r["record_id"]
        ab, year, venue = abs_.get(rid, ("", "", ""))
        out.append(f"<div class='paper' data-rid='{E(rid)}'><h2>{i}. {E(r['title'])}</h2>"
                   f"<div class='muted'>{E(' · '.join(x for x in (year, venue) if x))}{' · ' if year or venue else ''}{E(rid)} · "
                   f"<a href='{E(href(rid))}' target='_blank' rel='noopener'>open the PDF</a></div>"
                   + (f"<p class='abs'>{E(ab)}</p>" if ab else "<p class='abs muted'>No abstract on record.</p>") +
                   "<form onsubmit='return false'>"
                   "<label>1. AI as the treatment<select name='c1'><option value=''></option><option>true</option><option>false</option><option>unclear</option></select></label>"
                   "<label>2. A work outcome<select name='c2'><option value=''></option><option>true</option><option>false</option><option>unclear</option></select></label>"
                   "<label>4. An experimental or quasi-experimental design<select name='c4'><option value=''></option><option>true</option><option>false</option><option>unclear</option></select></label>"
                   "<label class='wide'>note<input name='note' placeholder='why, when it is not obvious'></label></form></div>")
    js = "\n".join(l for l in JS.splitlines() if not (hosted and l.startswith(("function dl(", "function exportJson(")))) # no file offers on the hosted page
    out.append(f"<script>{js}</script>")
    if hosted:                                             # body-only HTML for the Artifact tool; the PDFs go to the bucket (pdfs/ is the upload set)
        dest = Path(a.hosted); (dest / "pdfs").mkdir(parents=True, exist_ok=True)
        (dest / "index.html").write_text("\n".join(out), encoding="utf-8")
        for r in rows:
            shutil.copy2(PDF_DIR / f"{r['record_id']}.pdf", dest / "pdfs" / f"{r['record_id']}.pdf")
        print(f"{len(rows)} papers -> {dest / 'index.html'}; {len(rows)} PDFs in {dest / 'pdfs'} ({sum(p.stat().st_size for p in (dest / 'pdfs').iterdir()) / 1e6:.0f} MB): "
              f"gsutil -m cp {dest / 'pdfs'}/*.pdf gs://{BUCKET}/audit/")
        return 0
    if a.bundle:                                           # the page and its PDFs, never the key
        dest = Path(a.bundle); (dest / "pdfs").mkdir(parents=True, exist_ok=True)
        (dest / "audit.html").write_text("\n".join(out), encoding="utf-8")
        for r in rows:
            shutil.copy2(PDF_DIR / f"{r['record_id']}.pdf", dest / "pdfs" / f"{r['record_id']}.pdf")
        z = shutil.make_archive(str(dest), "zip", dest.parent, dest.name)
        print(f"{len(rows)} papers -> {dest / 'audit.html'} with {len(rows)} PDFs; zipped -> {z}")
        return 0
    (OUT / "audit.html").write_text("\n".join(out), encoding="utf-8")
    print(f"{len(rows)} papers -> {OUT / 'audit.html'}")
    return 0


def decision(cells):
    v = [cells.get(c, "") for c in ("c1", "c2", "c4")]
    return "exclude" if "false" in v else "pass" if all(x == "true" for x in v) else "unsure"


def cp_upper(k, n, alpha=0.05):
    from scipy.stats import beta
    return 1.0 if k >= n else float(beta.ppf(1 - alpha, k + 1, n - k))


def reference():
    """The first review's result (audit/labels_reference.csv), the reference for the judge exclusions no one reads:
    of the exclusions read blind, how many the reader did not confirm, and how many of those were included once read
    in full; each with the one-sided 95% Clopper-Pearson bound on its share."""
    rows = [r for r in csv.DictReader(REFERENCE.open()) if r["group"] == "judge_excluded"]
    n = len(rows)
    nc = sum(1 for r in rows if r["passed_on"] == "yes")
    inc = sum(1 for r in rows if r["passed_on"] == "yes" and r["full_text_decision"] == "include")
    return {"read": n, "not_confirmed": nc, "not_confirmed_share": nc / n, "not_confirmed_bound": cp_upper(nc, n),
            "included": inc, "included_share": inc / n, "included_bound": cp_upper(inc, n)}


def reference_words(k=None):
    """The reference in one sentence; with k, what it means for k exclusions that were not read."""
    r = reference()
    t = (f"at the first pool's review {r['not_confirmed']} of {r['read']} judge exclusions read blind were not confirmed ({r['not_confirmed_share']:.1%}, one-sided 95% bound {r['not_confirmed_bound']:.1%}) "
         f"and {r['included']} were included once read in full ({r['included_share']:.1%}, bound {r['included_bound']:.1%})")
    if k is not None:
        t += f"; at that rate about {k * r['included_share']:.0f} of these {k:,} exclusions would be included by a reader (at the bound, {k * r['included_bound']:.0f})"
    return t


def unread():
    """The judge's exclusions that no one read: (pool record ids, the widened search's count)."""
    surv = survivors()
    sc = {r["record_id"]: min(float(r[c + "_judge"]) for c in CRITS) for r in csv.DictReader(SCORES.open()) if r["status"] == "done" and r["record_id"] in surv}
    gold = {r["record_id"] for r in csv.DictReader(GOLD.open())}
    read = {r["record_id"] for r in csv.DictReader(REFERENCE.open())}
    pool = sorted(rid for rid, v in sc.items() if v < CUT and rid not in gold and rid not in read)
    f = ROOT / "screening" / "scopes" / "no_design" / "fulltext" / "fulltext_decisions.csv"
    wide = sum(1 for r in csv.DictReader(f.open(encoding="utf-8")) if r["decision"].startswith("excluded: t1_")) if f.exists() else 0
    return pool, wide


def rate(a):
    pool, wide = unread()
    print("The reference: " + reference_words() + ".")
    print(f"Judge exclusions since, not read: {len(pool)} in the pool ({', '.join(pool) or 'none'}); {wide:,} in the widened search.")
    if wide:
        print("The widened search: " + reference_words(wide).split("; ", 1)[1] + ".")
    return 0


def score(a):
    key = {r["record_id"]: r for r in csv.DictReader(KEY.open())}
    coders = {}
    for f in a.score:
        d = json.load(open(f)); coders[d.get("coder") or Path(f).stem] = d["labels"]
    print(f"{len(coders)} coder(s): {', '.join(coders)}")
    passed = []
    for grp in ("judge_excluded", "decoy"):
        ids = [rid for rid, r in key.items() if r["group"] == grp]
        per = {}
        for rid in ids:
            ds = [decision(lab[rid]) for lab in coders.values() if rid in lab and any(lab[rid].get(c) for c in ("c1", "c2", "c4"))]
            per[rid] = "unlabelled" if not ds else "confirmed" if all(x == "exclude" for x in ds) else "passed"
        c = Counter(per.values()); n = c["confirmed"] + c["passed"]
        line = f"{grp}: {len(ids)} papers, {n} labelled: {c['confirmed']} confirmed exclusions, {c['passed']} passed on"
        if grp == "judge_excluded" and n:
            line += f"; share not confirmable {c['passed'] / n:.3f}, one-sided 95% bound {cp_upper(c['passed'], n):.3f}"
            passed += [rid for rid, v in per.items() if v == "passed"]
        if grp == "decoy" and n:
            line += "  (decoys are papers the judge keeps: an exclusion here is a coder stricter than the judge, or a judge miss)"
        print(line)
        for rid, v in per.items():
            any_excl = any(decision(lab[rid]) == "exclude" for lab in coders.values() if rid in lab)
            if v == "passed" and grp == "judge_excluded" or any_excl and grp == "decoy":
                notes = "; ".join(f"{cd}: {lab[rid].get('c1', '')}/{lab[rid].get('c2', '')}/{lab[rid].get('c4', '')} {lab[rid].get('note', '')}".strip()
                                  for cd, lab in coders.items() if rid in lab)
                print(f"  {rid} {v:9s} {notes} | {key[rid]['title'][:60]}")
    if len(coders) >= 2:
        (ca, la), (cb, lb) = list(coders.items())[:2]
        both = [rid for rid in key if rid in la and rid in lb]
        pairs = [(decision(la[rid]) == "exclude", decision(lb[rid]) == "exclude") for rid in both]
        agree = sum(x == y for x, y in pairs)
        print(f"coders {ca} and {cb} both labelled {len(both)}: agree on exclude-or-not for {agree} ({agree / len(both):.2f})" if both else "no paper labelled by both coders")
    # one row per paper drawn; the full-text columns are typed in by hand after the reads and kept on a rerun
    old = {r["record_id"]: r for r in csv.DictReader(REFERENCE.open())} if REFERENCE.exists() else {}
    lab = next(iter(coders.values())) if len(coders) == 1 else {}      # the cells of a single reader (one reader read the audit)
    rows = []
    for rid, k in key.items():
        l, o = lab.get(rid, {}), old.get(rid, {})
        rows.append({"record_id": rid, "group": k["group"], "title": k["title"], "c1": l.get("c1", ""), "c2": l.get("c2", ""), "c4": l.get("c4", ""),
                     "reader_note": l.get("note", ""), "reader_decision": decision(l) if any(l.get(c) for c in ("c1", "c2", "c4")) else "unlabelled",
                     "passed_on": "yes" if rid in passed else "",
                     **{c: o.get(c, "") for c in ("full_text_decision", "failing_criterion", "full_text_note")}})
    with REFERENCE.open("w", newline="") as fh:
        w = csv.DictWriter(fh, fieldnames=list(rows[0])); w.writeheader(); w.writerows(rows)
    print(f"{len(passed)} judge exclusions pass on; {len(rows)} papers -> {REFERENCE}")
    return 0


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--draw", action="store_true", help="list the judge's exclusions among the survivors and draw the decoys -> key.csv")
    ap.add_argument("--page", action="store_true", help="write the audit page")
    ap.add_argument("--bundle", metavar="DIR", help="with --page: the page and its PDFs in DIR, zipped to DIR.zip")
    ap.add_argument("--hosted", metavar="DIR", help="with --page: body-only index.html for the hosted (claude.ai) page, linking the PDFs in the bucket; pdfs/ holds the set to upload")
    ap.add_argument("--score", nargs="+", metavar="EXPORT", help="the coders' JSON exports")
    ap.add_argument("--rate", action="store_true", help="the reference rate of the first review and the unread exclusions it stands for")
    a = ap.parse_args()
    if a.rate:
        return rate(a)
    if a.draw:
        return draw(a)
    if a.page:
        return page(a)
    if a.score:
        return score(a)
    ap.print_help(); return 0


if __name__ == "__main__":
    sys.exit(main())
