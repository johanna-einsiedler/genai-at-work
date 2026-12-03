#!/usr/bin/env python3
"""The audit of the document check (the user, 3 Dec 2026): a blind reading of what the check took out, with papers it
passed mixed in unmarked.

    python3 -m scripts.screening.doc_audit --draw                 # -> fulltext/T1/document/audit/labels_sample.csv (the key, never shown)
    python3 -m scripts.screening.doc_audit --page                 # -> audit/audit.html, with file:// links to the PDFs
    python3 -m scripts.screening.doc_audit --score EXPORT.json    # the reader's export against the key -> audit/labels_reference.csv

Who is read (pool and widened search together; the check is one):

    kept      every paper the check took out that the later stages had kept or included: these are the exclusions that
              change the review (a census)
    excluded  (left out since the user's word of 3 Dec 2026, WITH_EXCLUDED_ANYWAY) a random N_OTHER of the papers it
              took out that a later stage had excluded anyway: a wrong answer on these changes nothing in the review
    listed    every paper the check let go on with a note (the two runs differ, or the file's title is not the
              record's): the reader settles these
    passed    a random N_PASS of the papers it passed, so that the reader cannot tell the check's answer from the page
              and a missed exclusion can show

The page shows the record's title, the page count, the start and the end of the text and a link to the PDF, nothing
of the model. The reader answers what the check answers: the main language, what the file is, whether it reports
results, whether it is the paper the title names. An exclusion is confirmed when the reader's answers lead to an
exclusion too (not English, no results, an abstract, a poster or slides, a thesis, no paper, or a wrong file); it is
wrong when the reader finds an English full paper with results that is the titled paper. --score counts both per
group with the one-sided 95% Clopper-Pearson bound and lists the papers to put back.
"""
import argparse
import csv
import html
import json
import random
import sys
from collections import Counter
from pathlib import Path

if __package__ in (None, ""):
    sys.path.insert(0, str(Path(__file__).resolve().parents[2]))
    __package__ = "scripts.screening"

ROOT = Path(__file__).resolve().parents[2]
TXT = ROOT / "data" / "pdfs" / "txt"
SETS = {"pool": ROOT / "screening" / "fulltext" / "T1" / "document", "wide": ROOT / "screening" / "scopes" / "no_design" / "fulltext" / "document"}
OUT = SETS["pool"] / "audit"
KEY = OUT / "labels_sample.csv"
REFERENCE = OUT / "labels_reference.csv"
SEED, N_OTHER, N_PASS = 20261203, 30, 15
WITH_EXCLUDED_ANYWAY = False
DRIVE = Path("/Volumes/J")
E = html.escape


def taken_out(d):
    return d.startswith(("excluded", "wrong file"))


def draw(a):
    rows = []
    for which, folder in SETS.items():
        for r in csv.DictReader((folder / "document_check.csv").open(encoding="utf-8")):
            if r["later_verdict"] != "no PDF" and r["decision"] != "not checked":
                rows.append({**r, "set": which})
    rnd = random.Random(SEED)
    kept = [r for r in rows if taken_out(r["decision"]) and r["later_verdict"].startswith("included")]
    other = sorted((r for r in rows if taken_out(r["decision"]) and not r["later_verdict"].startswith("included")), key=lambda r: (r["decision"], r["record_id"]))
    by = {}
    for r in other:
        by.setdefault(r["decision"], []).append(r)
    pick = []
    for dec, rs in by.items():                                      # in proportion to the reasons, at least one of each
        pick += rnd.sample(rs, min(len(rs), max(1, round(N_OTHER * len(rs) / len(other)))))
    listed = [r for r in rows if r["decision"].startswith("passes:")]
    passed = rnd.sample(sorted((r for r in rows if r["decision"] == "passes"), key=lambda r: r["record_id"]), N_PASS)
    # the user, 3 Dec 2026: the papers a later stage excluded anyway are left out of the reading. A wrong answer of the check on
    # them changes nothing in the review, and the check's error that matters is the one on papers that would have stayed. The
    # sample is still drawn, so that the papers passed stay the same ones as in the first page.
    groups = (("kept", kept), ("listed", listed), ("passed", passed)) + ((("excluded", pick),) if WITH_EXCLUDED_ANYWAY else ())
    out = [{"record_id": r["record_id"], "set": r["set"], "group": g, "check_decision": r["decision"], "later_verdict": r["later_verdict"], "pages": r["pages"], "title": r["title"]}
           for g, rs in groups for r in rs]
    OUT.mkdir(parents=True, exist_ok=True)
    with KEY.open("w", newline="", encoding="utf-8") as f:
        w = csv.DictWriter(f, fieldnames=list(out[0].keys())); w.writeheader(); w.writerows(out)
    print(f"{len(out)} papers: {dict(Counter(r['group'] for r in out))} (of {len(kept)} kept and taken out, {len(other)} taken out and excluded anyway, {len(listed)} listed, "
          f"{sum(1 for r in rows if r['decision'] == 'passes')} passed) -> {KEY.relative_to(ROOT)}")
    return 0


def pdf_of(rid, which):
    """Where the paper's PDF lies now: in the repository, among the excluded papers' PDFs on the drive, or where the drive's list says."""
    sub = "pool" if which == "pool" else "no_design"
    for p in (ROOT / "data" / "pdfs" / "pdf" / (f"{rid}.pdf" if which == "pool" else f"no_design/{rid}.pdf"), DRIVE / "excluded_T1" / sub / f"{rid}.pdf"):
        if p.exists():
            return p
    for f in sorted((ROOT / "screening" / "scopes" / "no_design" / "pdfs").glob("on_drive_*.csv")):
        for r in csv.DictReader(f.open(encoding="utf-8")):
            if r["record_id"] == rid:
                return DRIVE / "gen_ai_at_work_T1_pdfs" / r["file"]
    return DRIVE / "excluded_T1" / sub / f"{rid}.pdf"


CSS = """body{font:15px/1.5 -apple-system,Segoe UI,sans-serif;max-width:900px;margin:0 auto;padding:16px;color:#1c1c1c;background:#fafaf7}
h1{font-size:21px;margin:0 0 6px}h2{font-size:16px;margin:0 0 4px}.muted{color:#666;font-size:13px}
.top{position:sticky;top:0;background:#fafaf7;border-bottom:1px solid #ddd;padding:8px 0;display:flex;gap:12px;align-items:center;flex-wrap:wrap;z-index:5}
.paper{background:#fff;border:1px solid #ddd;border-radius:6px;padding:12px 14px;margin:14px 0}.paper.done{border-color:#7a9a7a;background:#f6faf6}
pre{white-space:pre-wrap;word-break:break-word;font:12.5px/1.45 ui-monospace,Menlo,monospace;background:#f4f3ee;border-radius:4px;padding:8px;max-height:230px;overflow:auto;margin:8px 0}
form{display:grid;grid-template-columns:1fr 1fr;gap:8px 14px;margin-top:8px}label{display:flex;flex-direction:column;font-size:13px;color:#444;gap:3px}
label.wide{grid-column:1/-1}select,input{font:inherit;padding:4px 6px;border:1px solid #bbb;border-radius:4px;background:#fff;color:inherit}
button{font:inherit;padding:4px 12px;border:1px solid #888;border-radius:4px;background:#fff;cursor:pointer}.rule{background:#fff;border:1px solid #ddd;border-radius:6px;padding:8px 14px;margin:10px 0;font-size:14px}
@media(max-width:640px){form{grid-template-columns:1fr}}
@media(prefers-color-scheme:dark){body,.top{background:#1b1b1a;color:#e6e6e3}.paper,.rule,select,input,button{background:#262624;border-color:#444;color:#e6e6e3}.paper.done{background:#22302a;border-color:#4f7a5f}pre{background:#30302d}.muted,label{color:#aaa}}"""

JS = """
const K='doc_audit_v1';let st={};
function load(){try{st=JSON.parse(localStorage.getItem(K)||'{}')}catch(e){st={}}
 document.querySelectorAll('.paper').forEach(p=>{const s=st[p.dataset.rid]||{};p.querySelectorAll('[name]').forEach(el=>{el.value=s[el.name]||''});p.classList.toggle('done',done(s))});
 const c=document.querySelector('#coder');c.value=st.__coder||'';prog()}
function done(s){return !!(s.language&&s.kind&&(s.kind!=='paper'||s.results))}
function save(p){const s={};p.querySelectorAll('[name]').forEach(el=>{s[el.name]=el.value});s.ts=new Date().toISOString();st[p.dataset.rid]=s;persist();p.classList.toggle('done',done(s));prog()}
function persist(){st.__coder=document.querySelector('#coder').value;try{localStorage.setItem(K,JSON.stringify(st))}catch(e){}}
function prog(){const n=document.querySelectorAll('.paper').length,d=document.querySelectorAll('.paper.done').length;document.querySelector('#prog').textContent=d+' of '+n+' done'}
function payload(){const labels={};Object.keys(st).forEach(k=>{if(k!=='__coder')labels[k]=st[k]});return JSON.stringify({coder:document.querySelector('#coder').value,labels:labels},null,1)}
function exportJson(){const a=document.createElement('a');a.href=URL.createObjectURL(new Blob([payload()],{type:'application/json'}));a.download='doc_audit_'+(document.querySelector('#coder').value||'reader')+'.json';a.click()}
function copyJson(){const ta=document.querySelector('#out');ta.hidden=false;ta.value=payload();ta.select();try{document.execCommand('copy');document.querySelector('#copied').textContent='copied'}catch(e){document.querySelector('#copied').textContent='select and copy the text below'}}
document.addEventListener('change',e=>{const p=e.target.closest('.paper');if(p)save(p);else if(e.target.id==='coder')persist()});
load();
"""


def excerpt(rid, head=2200, tail=700):
    p = TXT / f"{rid}.txt"
    if not p.exists():
        return "(no text on this computer)", ""
    t = p.read_text(encoding="utf-8", errors="ignore")
    return t[:head].strip(), (t[-tail:].strip() if len(t) > head + tail else "")


def page(a):
    if not KEY.exists():
        print("no key yet: run --draw first"); return 1
    rows = list(csv.DictReader(KEY.open(encoding="utf-8")))
    random.Random(SEED + 1).shuffle(rows)
    opt = lambda vals: "<option value=''></option>" + "".join(f"<option value='{E(v)}'>{E(l)}</option>" for v, l in vals)
    out = [f"<!doctype html><meta charset='utf-8'><meta name='viewport' content='width=device-width,initial-scale=1'><title>Document check audit</title><style>{CSS}</style>",
           "<h1>Document check: what is each file?</h1>",
           f"<p class='muted'>{len(rows)} files. For each, say what the file is, from the excerpt and, where that does not settle it, from the PDF. "
           "Your answers are kept in this browser as you go; export them at the end.</p>",
           "<div class='rule'><b>Language</b>: the main language of the body (a paper in another language with an English abstract is in that language). "
           "<b>What the file is</b>: a full paper is a journal article, a conference paper, a working paper or preprint, or a report that presents a study with its methods and findings, "
           "whatever its length; an abstract alone is an abstract, extended abstract or meeting abstract without the study in full; a whole volume is proceedings, an issue or a book of "
           "several contributions. <b>Results</b>: yes when findings from data of a study that was carried out are reported; no when a study is only planned or proposed, "
           "or nothing is found from data. <b>The titled paper</b>: another version of the same work counts as yes.</div>",
           "<div class='top'><label style='flex-direction:row;align-items:center;gap:6px'>Reader <input id='coder' placeholder='name'></label><span id='prog' class='muted'></span>"
           "<button onclick='exportJson()'>Export JSON</button><button onclick='copyJson()'>Copy JSON</button><span id='copied' class='muted'></span></div><textarea id='out' hidden style='width:100%;height:120px'></textarea>"]
    missing = 0
    for i, r in enumerate(rows, 1):
        rid = r["record_id"]; pdf = pdf_of(rid, r["set"]); missing += not pdf.exists()
        head, tail = excerpt(rid)
        out.append(f"<div class='paper' data-rid='{E(rid)}'><h2>{i}. {E(r['title'])}</h2>"
                   f"<div class='muted'>{E(rid)} · {E(str(r['pages']))} pages · <a href='file://{E(str(pdf))}' target='_blank' rel='noopener'>open the PDF</a></div>"
                   f"<pre>{E(head)}</pre>" + (f"<div class='muted'>… the end of the text:</div><pre>{E(tail)}</pre>" if tail else "") +
                   "<form onsubmit='return false'>"
                   f"<label>Main language<select name='language'>{opt([('english', 'English'), ('other', 'another language')])}</select></label>"
                   f"<label>What the file is<select name='kind'>{opt([('paper', 'a full paper'), ('abstract_only', 'an abstract alone'), ('poster_or_slides', 'a poster or slides'), ('thesis', 'a thesis'), ('whole_volume', 'a whole volume (several contributions)'), ('registration_or_protocol', 'a registration, protocol or proposal'), ('other_document', 'another document (news, front matter, …)')])}</select></label>"
                   f"<label>Reports results of a study carried out<select name='results'>{opt([('yes', 'yes'), ('no', 'no'), ('unclear', 'unclear')])}</select></label>"
                   f"<label>Is it the paper the title names?<select name='titled'>{opt([('yes', 'yes (or another version of it)'), ('no', 'no, another work'), ('unclear', 'unclear')])}</select></label>"
                   "<label class='wide'>note<input name='note' placeholder='why, when it is not obvious'></label></form></div>")
    out.append(f"<script>{JS}</script>")
    (OUT / "audit.html").write_text("\n".join(out), encoding="utf-8")
    print(f"{len(rows)} papers -> {OUT / 'audit.html'}" + (f"; {missing} PDFs are not reachable right now (is the drive connected?)" if missing else ""))
    return 0


def reader_decision(s):
    """What the reader's answers lead to, in the check's terms."""
    if not s or not s.get("kind") or not s.get("language"):
        return "not read"
    if s["language"] == "other":
        return "exclude"
    if s["kind"] in ("abstract_only", "poster_or_slides", "thesis", "registration_or_protocol"):
        return "exclude"
    if s["kind"] in ("whole_volume", "other_document"):
        return "exclude"                                           # a wrong file, or no paper
    if s.get("results") == "no":
        return "exclude"
    if s.get("titled") == "no":
        return "another work"
    return "pass" if s.get("results") == "yes" else "unclear"


def cp_upper(k, n, alpha=0.05):
    from scipy.stats import beta
    return 1.0 if k >= n else float(beta.ppf(1 - alpha, k + 1, n - k))


def score(a):
    key = {r["record_id"]: r for r in csv.DictReader(KEY.open(encoding="utf-8"))}
    labels = json.load(open(a.score))["labels"]
    rows = []
    for rid, k in key.items():
        s = labels.get(rid) or {}
        d = reader_decision(s)
        out = taken_out(k["check_decision"])
        verdict = ("not read" if d == "not read" else "confirmed" if out and d == "exclude" else "not confirmed" if out else
                   "the reader would exclude" if d == "exclude" else "the reader passes too" if d == "pass" else d)
        rows.append({**k, "reader_language": s.get("language", ""), "reader_kind": s.get("kind", ""), "reader_results": s.get("results", ""), "reader_titled": s.get("titled", ""),
                     "reader_note": s.get("note", ""), "reader_decision": d, "verdict": verdict, "read_at": s.get("ts", "")})
    with REFERENCE.open("w", newline="", encoding="utf-8") as f:
        w = csv.DictWriter(f, fieldnames=list(rows[0].keys())); w.writeheader(); w.writerows(rows)
    for g in ("kept", "excluded", "listed", "passed"):
        rs = [r for r in rows if r["group"] == g and r["verdict"] != "not read"]
        c = Counter(r["verdict"] for r in rs)
        line = f"{g}: {len(rs)} read: " + ", ".join(f"{v} {k}" for k, v in c.most_common())
        if g in ("kept", "excluded") and rs:
            k = c["not confirmed"]; line += f"; not confirmed {k / len(rs):.1%}, one-sided 95% bound {cp_upper(k, len(rs)):.1%}"
        if g == "passed" and rs:
            k = c["the reader would exclude"]; line += f"; missed {k / len(rs):.1%}, bound {cp_upper(k, len(rs)):.1%}"
        print(line)
    back = [r for r in rows if r["verdict"] == "not confirmed"]
    print(f"to put back ({len(back)}): " + ", ".join(f"{r['record_id']} ({r['check_decision'][10:40]})" for r in back))
    print(f"-> {REFERENCE.relative_to(ROOT)}")
    return 0


def main() -> int:
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--draw", action="store_true"); ap.add_argument("--page", action="store_true"); ap.add_argument("--score", metavar="EXPORT")
    a = ap.parse_args()
    if a.draw:
        return draw(a)
    if a.page:
        return page(a)
    if a.score:
        return score(a)
    ap.print_help(); return 0


if __name__ == "__main__":
    sys.exit(main())
