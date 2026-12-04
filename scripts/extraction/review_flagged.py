#!/usr/bin/env python3
"""One page for a reader: every included T1 paper that is flagged for a person, from the pool and from the widened search.

    python3 -m scripts.extraction.review_flagged --list      # the union -> labeling/review_flagged/flagged.csv, with counts
    python3 -m scripts.extraction.review_flagged --page      # labeling/review_flagged/review.html (local: it links to the PDFs)

A paper is on the page when it is included so far (it passed the document check and was not excluded on sample size by
its record) and at least one of these holds:

  the record contradicts an inclusion criterion (scripts/extraction/route.py: no reference arm without AI, no performance
      outcome, a design that is not identified, every size at 200 or under, a sample size neither the gate nor the record
      settles), a headline estimate scores high on the triage, or a coder flagged the record;
  the full-text judge kept it and flagged it for a reader (the widened set's "included, flagged for a reader"; the first
      pool's included papers of the open inclusion audit, screening/fulltext/T1/other_criteria/incl_audit/);
  its text could not be read (a scan: neither screened nor extracted).

Sources: the pool's routing labeling/split/routed.csv (route.py --write) and records labeling/split/<id>/; the widened
set's routing and records on the external drive (/Volumes/J/genai_at_work_extraction/split_wide, written by
batch_extract.py --status over every extracted paper), its full-text decisions and its document check. The page shows,
per paper, why it is flagged and what the record says on that point (design, sample size and its other readings, arms,
outcomes, with the quoted passages), links the PDF and the record's review.md, and takes one decision. The answers stay
in the browser (localStorage) and are exported as JSON; nothing is sent anywhere. The page is not committed (file links,
quotes); flagged.csv is.
"""
import argparse
import csv
import html
import json
import sys
from collections import Counter
from pathlib import Path

if __package__ in (None, ""):
    sys.path.insert(0, str(Path(__file__).resolve().parents[2]))
    __package__ = "scripts.extraction"

ROOT = Path(__file__).resolve().parents[2]
DRIVE = Path("/Volumes/J")
WIDE = DRIVE / "genai_at_work_extraction" / "split_wide"
POOL = ROOT / "labeling" / "split"
ND = ROOT / "screening" / "scopes" / "no_design"
OUT = ROOT / "labeling" / "review_flagged"
E = html.escape

WHY = {
    "C5_size_not_settled": "Sample size not settled: the gate left it open and the record does not settle it",
    "C5_all_sizes_below_200": "Every sample size in the record is 200 or under",
    "C1_no_noai_reference": "No reference arm without AI in the record (criterion 1: AI against no AI)",
    "C2_no_performance_outcome": "No performance outcome in the record (criterion 2)",
    "C4_not_identified": "Design not identified: descriptive, or no identification strategy (criterion 4)",
    "triage_headline": "A headline estimate scores high on the triage (a possible extraction error)",
    "coder_flag": "A coder flagged the record for a full review",
    "judge_flag": "The full-text judge kept it and flagged it for a reader",
    "no_text": "No usable text (a scan): not screened and not extracted",
}
ORDER = list(WHY)


def read(p):
    p = Path(p)
    return list(csv.DictReader(p.open(encoding="utf-8"))) if p.exists() else []


def val(x):
    return x.get("value") if isinstance(x, dict) else x


def union():
    """[{record_id, set, title, doi, flags: [(code, detail)], ...}] of the papers a person should look at."""
    from ..search.paper_tables import flow_counts
    papers = {}

    def add(rid, which, code, detail, **more):
        p = papers.setdefault(rid, {"record_id": rid, "set": which, "title": "", "doi": "", "flags": []})
        if (code, detail) not in p["flags"]:
            p["flags"].append((code, detail))
        p.update({k: v for k, v in more.items() if v not in (None, "")})

    # ---- the first pool
    from .same_study import EXCLUDED_AFTER_EXTRACTION, WRONG_FILE
    included = set(flow_counts()["included_ids"]) - set(WRONG_FILE) - set(EXCLUDED_AFTER_EXTRACTION)        # a record whose file is another paper's: that paper is read under its own record
    try:
        from ..screening.common import load_pool
        pool = {r["record_id"]: r for r in load_pool()}
    except Exception:  # noqa: BLE001
        pool = {}
    meta = lambda rid: {"title": (pool.get(rid) or {}).get("title", ""), "doi": (pool.get(rid) or {}).get("doi", "")}
    for r in read(POOL / "routed.csv"):
        if r["source"] != "info" and r["record_id"] in included:
            add(r["record_id"], "pool", r["code"], r["detail"], **meta(r["record_id"]))
    done = {r["record_id"] for r in read(ROOT / "screening" / "fulltext" / "T1" / "other_criteria" / "incl_audit" / "labels_reference.csv")}
    for r in read(ROOT / "screening" / "fulltext" / "T1" / "other_criteria" / "incl_audit" / "labels_sample.csv"):
        if r["record_id"] in included and r["record_id"] not in done:
            add(r["record_id"], "pool", "judge_flag", f"the judge's scores: AI as the treatment {r.get('c1_judge')}, a work outcome {r.get('c2_judge')}, the design {r.get('c4_judge')}",
                title=r.get("title"), doi=r.get("doi"))

    # ---- the widened search: what the document check took out is gone; what the record excluded on sample size is gone
    doc = {r["record_id"]: r.get("decision", "") for r in read(ND / "fulltext" / "document" / "document_check.csv")}
    from .same_study import OUT_OF_ANALYSIS
    gone = {rid for rid, d in doc.items() if d.startswith(("excluded", "wrong file"))} | set(OUT_OF_ANALYSIS)   # and another report of a paper already held
    full = {r["record_id"]: r for r in read(ND / "fulltext" / "fulltext_decisions.csv")}
    # the routing of the widened records: the drive's file (every extracted paper), and, for the papers copied into the records in use
    # for a release, the pool's file, which also carries the triage of their headline estimates
    routing = read(WIDE / "routed.csv") + [r for r in read(POOL / "routed.csv") if r["record_id"].startswith("nd")]
    out_by_size = {r["record_id"] for r in routing if r["code"].startswith("C5_excluded")}
    if not (WIDE / "routed.csv").exists():
        # without the drive: the widened papers that are in so far are the ones copied into the records in use for a release
        # (screening/scopes/no_design/fulltext/to_release_*.txt); every other extracted paper counts as out
        release = {x for f in sorted((ND / "fulltext").glob("to_release_*.txt")) for x in f.read_text().split()}
        gone |= {rid for rid in full if rid not in release and full[rid]["decision"].startswith("included")}
    wmeta = lambda rid: {"title": (full.get(rid) or {}).get("title", ""), "doi": (full.get(rid) or {}).get("doi", ""), "pages": (full.get(rid) or {}).get("pages", ""),
                         "gate": "; ".join(f"run {i}: {(full.get(rid) or {}).get(k) or 'no count'}" for i, k in ((1, "n_max_r1"), (2, "n_max_r2"))),
                         "doc_note": doc.get(rid, "") if doc.get(rid, "").startswith("passes:") else ""}
    for r in routing:
        rid = r["record_id"]
        if r["source"] != "info" and rid not in gone and rid not in out_by_size:
            add(rid, "widened", r["code"], r["detail"], **wmeta(rid))
    for rid, r in full.items():
        if rid in gone:
            continue
        if r["decision"].startswith("no usable text"):            # stays for a reader also where the record found no sample size: a reading of a scan settles little
            add(rid, "widened", "no_text", "the PDF's text layer cannot be read; it needs OCR or a reader", **wmeta(rid))
        elif rid not in out_by_size and r["decision"] == "included, flagged for a reader":
            add(rid, "widened", "judge_flag", r.get("human_review_why") or "", **wmeta(rid))
    rows = list(papers.values())
    first = lambda p: min(ORDER.index(c) if c in ORDER else len(ORDER) for c, _ in p["flags"])
    rows.sort(key=lambda p: (first(p), p["set"], p["title"].lower()))
    return rows


def pdf_of(rid, which):
    from ..screening.doc_audit import pdf_of as where
    return where(rid, "pool" if which == "pool" else "wide")


def record_of(rid, which):
    p = (POOL if which == "pool" or (POOL / rid / "record.json").exists() else WIDE) / rid / "record.json"
    try:
        return json.loads(p.read_text(encoding="utf-8")), p.parent
    except (OSError, ValueError):
        return None, p.parent


def facts(o):
    """What the record says where the flags look: the design, the sample size and its other readings, the arms, the outcomes."""
    if not o:
        return "<p class='muted'>No record: the paper was not extracted.</p>"
    rec = o["record"]; st = rec.get("study") or {}
    cell = lambda k: (lambda x: f"<tr><th>{E(k.replace('_', ' '))}</th><td><b>{E('none stated' if val(x) in (-1, '-1', None) else str(val(x)))}</b>"
                      + (f"<div class='q'>“{E(str(x.get('quote'))[:260])}” <span class='muted'>p. {E(str(x.get('page')))}</span></div>" if isinstance(x, dict) and x.get("quote") else "") + "</td></tr>")(st.get(k))
    out = ["<table class='facts'>" + "".join(cell(k) for k in ("research_design", "identification_strategy", "experimental_design", "sample_size", "unit_of_analysis") if st.get(k) is not None) + "</table>"]
    alt = ((st.get("_runs") or {}).get("alt") or {})
    others = {k: v for k, v in alt.items() if k in ("research_design", "identification_strategy", "sample_size")}
    if others:
        out.append("<p class='muted'>Other readings of the same paper: " + "; ".join(f"{E(k.replace('_', ' '))} " + ", ".join(f"{E(str(v))} ({n}×)" for v, n in vs) for k, vs in others.items()) + "</p>")
    arms, outs = [], []
    for t in rec.get("tasks") or []:
        for a in t.get("arms") or []:
            arms.append((val(a.get("arm_label")) or val(a.get("arm_id")) or "", "reference" if val(a.get("is_baseline")) in (True, "yes", "true") else "", val(a.get("control_type")) or "", val(a.get("ai_role")) or "",
                         val(a.get("sample_population_type")) or "", val(a.get("n_arm"))))
        for x in t.get("outcomes") or []:
            outs.append((val(x.get("outcome_name")) or "", val(x.get("outcome_type")) or "", val(x.get("outcome_finding")) or ""))
    arms = list(dict.fromkeys(arms))                                 # an arm stands under every task it took part in: once here
    if arms:
        out.append("<table class='arms'><tr><th>arm</th><th></th><th>control type</th><th>AI role</th><th>who</th><th>n</th></tr>"
                   + "".join("<tr>" + "".join(f"<td>{E(str(c if c is not None else ''))}</td>" for c in a) + "</tr>" for a in arms[:14])
                   + "</table>" + (f"<p class='muted'>… and {len(arms) - 14} more arms</p>" if len(arms) > 14 else ""))
    else:
        out.append("<p class='muted'>The record holds no arm.</p>")
    if outs:
        seen = list(dict.fromkeys(outs))
        out.append("<p class='outs'><span class='muted'>Outcomes (" + str(len(seen)) + "):</span> " + "; ".join(f"{E(str(n))} <span class='muted'>[{E(str(k))}{', ' + E(str(f)) if f else ''}]</span>" for n, k, f in seen[:12])
                   + (f" <span class='muted'>… and {len(seen) - 12} more</span>" if len(seen) > 12 else "") + "</p>")
    note = val(st.get("study_notes"))
    if note:
        out.append(f"<p class='muted'>The record's note: {E(str(note)[:420])}</p>")
    return "".join(out)


CSS = """body{font:15px/1.5 -apple-system,Segoe UI,sans-serif;max-width:980px;margin:0 auto;padding:16px;color:#1c1c1c;background:#fafaf7}
h1{font-size:21px;margin:0 0 6px}h2{font-size:16px;margin:0 0 4px}h3{font-size:14px;margin:18px 0 0;color:#555;text-transform:uppercase;letter-spacing:.04em}.muted{color:#666;font-size:13px}
.top{position:sticky;top:0;background:#fafaf7;border-bottom:1px solid #ddd;padding:8px 0;display:flex;gap:12px;align-items:center;flex-wrap:wrap;z-index:5}
.paper{scroll-margin-top:60px;background:#fff;border:1px solid #ddd;border-radius:6px;padding:12px 14px;margin:12px 0}.paper.done{border-color:#7a9a7a;background:#f6faf6}
.flags{margin:8px 0;padding:0;list-style:none}.flags li{background:#fdf3d8;border-left:3px solid #d9a521;padding:4px 8px;margin:4px 0;font-size:14px}.flags li span{color:#555}
table{border-collapse:collapse;font-size:13px;margin:6px 0;width:100%}th,td{text-align:left;vertical-align:top;padding:3px 8px 3px 0;border-bottom:1px solid #eee}
table.facts th{width:170px;font-weight:400;color:#555}.q{color:#444;font-size:12.5px}table.arms th{font-weight:600;color:#555}.outs{font-size:13px;margin:6px 0}
.tablewrap{overflow-x:auto}form{display:grid;grid-template-columns:1fr 1fr 1fr;gap:8px 14px;margin-top:10px}label{display:flex;flex-direction:column;font-size:13px;color:#444;gap:3px}
label.wide{grid-column:1/-1}select,input{font:inherit;padding:4px 6px;border:1px solid #bbb;border-radius:4px;background:#fff;color:inherit}
button{font:inherit;padding:4px 12px;border:1px solid #888;border-radius:4px;background:#fff;cursor:pointer}.rule{background:#fff;border:1px solid #ddd;border-radius:6px;padding:8px 14px;margin:10px 0;font-size:14px}
.tag{display:inline-block;font-size:12px;padding:0 7px;border-radius:999px;border:1px solid #bbb;margin-right:4px}
@media(max-width:700px){form{grid-template-columns:1fr}}
@media(prefers-color-scheme:dark){body,.top{background:#1b1b1a;color:#e6e6e3}.paper,.rule,select,input,button{background:#262624;border-color:#444;color:#e6e6e3}.paper.done{background:#22302a;border-color:#4f7a5f}
.flags li{background:#3a321c;border-color:#b98d1f}.flags li span,.muted,label,table.facts th,table.arms th,.q,h3{color:#aaa}th,td{border-color:#3a3a37}a{color:#8ec3ff}}"""

JS = """
const K='review_flagged_v1';let st={};
function load(){try{st=JSON.parse(localStorage.getItem(K)||'{}')}catch(e){st={}}
 document.querySelectorAll('.paper').forEach(p=>{const s=st[p.dataset.rid]||{};p.querySelectorAll('[name]').forEach(el=>{el.value=s[el.name]||''});p.classList.toggle('done',done(s))});
 const c=document.querySelector('#coder');c.value=st.__coder||'';prog()}
function done(s){return !!(s.decision&&(s.decision!=='exclude'||s.reason))}
function save(p){const s={};p.querySelectorAll('[name]').forEach(el=>{s[el.name]=el.value});s.set=p.dataset.set;s.ts=new Date().toISOString();st[p.dataset.rid]=s;persist();p.classList.toggle('done',done(s));prog()}
function persist(){st.__coder=document.querySelector('#coder').value;try{localStorage.setItem(K,JSON.stringify(st))}catch(e){}}
function prog(){const n=document.querySelectorAll('.paper').length,d=document.querySelectorAll('.paper.done').length;document.querySelector('#prog').textContent=d+' of '+n+' decided'}
function payload(){const labels={};Object.keys(st).forEach(k=>{if(k!=='__coder')labels[k]=st[k]});return JSON.stringify({coder:document.querySelector('#coder').value,labels:labels},null,1)}
function exportJson(){const a=document.createElement('a');a.href=URL.createObjectURL(new Blob([payload()],{type:'application/json'}));a.download='review_flagged_'+(document.querySelector('#coder').value||'reader')+'.json';a.click()}
function copyJson(){const ta=document.querySelector('#out');ta.hidden=false;ta.value=payload();ta.select();try{document.execCommand('copy');document.querySelector('#copied').textContent='copied'}catch(e){document.querySelector('#copied').textContent='select and copy the text below'}}
function only(v){document.querySelectorAll('.paper').forEach(p=>{p.hidden=v==='open'?p.classList.contains('done'):false})}
document.addEventListener('change',e=>{const p=e.target.closest('.paper');if(p)save(p);else if(e.target.id==='coder')persist();else if(e.target.id==='show')only(e.target.value)});
load();
"""


def write_list(rows):
    OUT.mkdir(parents=True, exist_ok=True)
    with (OUT / "flagged.csv").open("w", newline="", encoding="utf-8") as f:
        w = csv.writer(f); w.writerow(["record_id", "set", "flags", "details", "doi", "title"])
        for p in rows:
            w.writerow([p["record_id"], p["set"], "; ".join(c for c, _ in p["flags"]), " | ".join(d for _, d in p["flags"] if d), p.get("doi", ""), p.get("title", "")])
    by = Counter(c for p in rows for c, _ in p["flags"])
    print(f"{len(rows)} flagged papers ({sum(p['set'] == 'pool' for p in rows)} of the pool, {sum(p['set'] == 'widened' for p in rows)} of the widened search) -> {OUT / 'flagged.csv'}")
    for c in ORDER:
        if by.get(c):
            print(f"  {by[c]:3}  {WHY[c]}")
    for c, n in by.items():
        if c not in WHY:
            print(f"  {n:3}  {c}")


def page(rows):
    opt = lambda vals: "<option value=''></option>" + "".join(f"<option value='{E(v)}'>{E(l)}</option>" for v, l in vals)
    out = [f"<!doctype html><meta charset='utf-8'><meta name='viewport' content='width=device-width,initial-scale=1'><title>Flagged papers</title><style>{CSS}</style>",
           "<h1>Included papers flagged for a reader</h1>",
           f"<p class='muted'>{len(rows)} papers: {sum(p['set'] == 'pool' for p in rows)} of the first pool, {sum(p['set'] == 'widened' for p in rows)} of the widened search. Each is included so far and carries at least one flag. "
           "Your answers are kept in this browser as you go; export them at the end.</p>",
           "<div class='rule'><b>The criteria.</b> (1) Generative AI is the treatment, set against people working without it. (2) An outcome of work performance. "
           "(4) A design that identifies the effect: an experiment or a natural experiment, not a description. (5) More than 200 participants (people doing the work). "
           "Decide <b>include</b> when the paper meets all four, <b>exclude</b> with the criterion it fails, or <b>unsure</b> with a note. Where you look the sample size up, enter it.</div>",
           "<div class='top'><label style='flex-direction:row;align-items:center;gap:6px'>Reader <input id='coder' placeholder='name'></label><span id='prog' class='muted'></span>"
           "<label style='flex-direction:row;align-items:center;gap:6px'>Show <select id='show'><option value='all'>all</option><option value='open'>not decided yet</option></select></label>"
           "<button onclick='exportJson()'>Export JSON</button><button onclick='copyJson()'>Copy JSON</button><span id='copied' class='muted'></span></div><textarea id='out' hidden style='width:100%;height:120px'></textarea>"]
    missing, last = 0, None
    for i, p in enumerate(rows, 1):
        rid, which = p["record_id"], p["set"]
        head = next((c for c in ORDER if any(c == x for x, _ in p["flags"])), p["flags"][0][0])
        if head != last:
            out.append(f"<h3>{E(WHY.get(head, head))}</h3>"); last = head
        pdf = pdf_of(rid, which); missing += not pdf.exists()
        o, folder = record_of(rid, which)
        review = folder / "review.md"
        links = [f"<a href='file://{E(str(pdf))}' target='_blank' rel='noopener'>open the PDF</a>"]
        if review.exists():
            links.append(f"<a href='file://{E(str(review))}' target='_blank' rel='noopener'>the record in full (review.md)</a>")
        if p.get("doi"):
            links.append(f"<a href='https://doi.org/{E(p['doi'])}' target='_blank' rel='noopener'>doi</a>")
        extra = "".join(f"<p class='muted'>{E(t)}</p>" for t in ((f"The sample-size gate's counts: {p['gate']}" if p.get("gate") and any(c.startswith("C5") for c, _ in p["flags"]) else ""),
                                                             (f"Document check: {p['doc_note']}" if p.get("doc_note") else "")) if t)
        out.append(f"<div class='paper' data-rid='{E(rid)}' data-set='{E(which)}'><h2>{i}. {E(p.get('title') or (o or {}).get('title') or rid)}</h2>"
                   f"<div class='muted'><span class='tag'>{'first pool' if which == 'pool' else 'widened search'}</span>{E(rid)}{' · ' + E(str(p['pages'])) + ' pages' if p.get('pages') else ''} · " + " · ".join(links) + "</div>"
                   "<ul class='flags'>" + "".join(f"<li><b>{E(WHY.get(c, c))}</b>{' <span>— ' + E(d) + '</span>' if d else ''}</li>" for c, d in p["flags"]) + "</ul>"
                   + extra + f"<div class='tablewrap'>{facts(o)}</div>"
                   "<form onsubmit='return false'>"
                   f"<label>Decision<select name='decision'>{opt([('include', 'include'), ('exclude', 'exclude'), ('unsure', 'unsure')])}</select></label>"
                   f"<label>If excluded, the criterion<select name='reason'>{opt([('c1_ai_treatment', '1: AI is not the treatment against no AI'), ('c2_work_outcome', '2: no outcome of work performance'), ('c4_design', '4: the design does not identify the effect'), ('c5_sample_size', '5: 200 participants or fewer, or no count'), ('not_a_paper', 'not a paper, or the wrong document'), ('other', 'another reason (note)')])}</select></label>"
                   "<label>Sample size you find<input name='n' inputmode='numeric' placeholder='people doing the work'></label>"
                   "<label class='wide'>note<input name='note' placeholder='why, when it is not obvious; what the record got wrong'></label></form></div>")
    out.append(f"<script>{JS}</script>")
    OUT.mkdir(parents=True, exist_ok=True)
    (OUT / "review.html").write_text("\n".join(out), encoding="utf-8")
    print(f"{len(rows)} papers -> {OUT / 'review.html'}" + (f"; {missing} PDFs are not reachable right now (is the drive connected?)" if missing else ""))


def main() -> int:
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--list", action="store_true"); ap.add_argument("--page", action="store_true")
    a = ap.parse_args()
    if not (a.list or a.page):
        ap.error("--list or --page")
    if not WIDE.exists():
        print(f"the external drive is not connected ({WIDE}): the widened papers are read from the records in use (labeling/split), and the links to PDFs that lie on the drive will not open")
    rows = union()
    write_list(rows)
    if a.page:
        page(rows)
    return 0


if __name__ == "__main__":
    sys.exit(main())
