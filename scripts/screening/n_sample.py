#!/usr/bin/env python3
"""A blind labelling set for the sample-size rule: a stratified random draw of scored papers, and one page that
shows, per paper, every sentence of the text that carries an integer (cue-bearing sentences first: participants,
N =, recruited, analysed …), nothing of the model's number, reasoning or verdict. The coder writes the analysed
number of people, the unit, the study, whether the snippets sufficed; the labels export as JSON/CSV and are
scored against the judge and the unit pass afterwards.

    python3 -m scripts.screening.n_sample --draw [--seed 20261103]   # -> n_sample/index.html, n_sample_key.csv
    python3 -m scripts.screening.n_sample --score labels.json         # the page's export against the key
    python3 -m scripts.screening.n_sample --routed                    # the third set: routed papers under the stricter rules -> n_sample/routed.html
    python3 -m scripts.screening.n_sample --score-routed labels.json  # the reader's export of the third set against the rules; routed_decisions.csv
"""
import argparse
import csv
import html
import json
import random
import re
import sys
from collections import Counter
from pathlib import Path

if __package__ in (None, ""):
    sys.path.insert(0, str(Path(__file__).resolve().parents[2]))
    __package__ = "scripts.screening"

from ..paths import PDF_DIR, ROOT, TXT_DIR  # noqa: E402

T1 = ROOT / "screening" / "fulltext" / "T1"                      # the judge's scores (fulltext_scores.jsonl) stay here
SS = ROOT / "screening" / "fulltext" / "T1" / "sample_size"             # everything of the sample-size gate
OUT = SS / "n_sample"
KEY = SS / "n_sample_key.csv"
E = html.escape
STRATA = [("<100", 6), ("100-199", 6), ("200-499", 6), (">=500", 4), ("unknown", 4), ("not_people", 4)]
CUES = ["participant", "subject", "worker", "respondent", "employee", "individual", "student", "developer", "consultant", "physician", "agent",
        "recruit", "enrol", "randomi", "assigned", "completed", "attrition", "dropped", "excluded", "final sample", "analytic", "analysis sample",
        "observation", "team", "firm", "compan", "session", "trial", "sample size", "sample of", "power", "people", "users", "customers", "applicants",
        "treatment group", "control group", "treated", "condition", "arm"]
NUM = re.compile(r"(?<![\w.,])(?:N|n)\s*=\s*(\d{1,3}(?:,\d{3})+|\d+)|(?<![\w.,/\-])(\d{1,3}(?:,\d{3})+|\d+)(?![\d,]*\.\d)(?![\w/\-])")
CITE = re.compile(r"\bet al\b|\bdoi\b|\bpp\.|\bvol\.|\bJournal\b|\bProceedings\b|https?://|\(\d{4}\)\s*\d+\s*:\s*\d+\s*[–-]\s*\d+", re.I)   # citations and journal running heads
BEFORE = re.compile(r"(Table|Figure|Fig\.|Section|Sec\.|Appendix|Chapter|Equation|Eq\.|Column|Panel|Model|Study|Hypothesis|H|p\.|pp\.|No\.|Step|Round|Week|Day|Wave|Version|GPT-?|Llama-?|Claude-?)\s*$", re.I)
AFTER = re.compile(r"^\s*(%|percent|per cent|°|st\b|nd\b|rd\b|th\b|-point|-item|-minute|minutes?\b|min\b|seconds?\b|hours?\b|days?\b|weeks?\b|months?\b|years?\b|ms\b|px\b|words?\b|tokens?\b|USD|\$|€|£)", re.I)


def num(x):
    try:
        v = int(float(x)); return None if v < 0 else v
    except (TypeError, ValueError):
        return None


def stratum(n):
    if n is None:
        return "unknown"
    return "<100" if n < 100 else "100-199" if n < 200 else "200-499" if n < 500 else ">=500"


def pages_of(rid):
    p = TXT_DIR / f"{rid}.txt"
    if not p.exists():
        return []
    raw = p.read_text(encoding="utf-8", errors="ignore")
    out = []
    for blk in raw.split("=== PAGE ")[1:]:
        n, _, body = blk.partition("===")
        try:
            out.append((int(n.strip()), body))
        except ValueError:
            continue
    return out


def sentences(body):
    text = re.sub(r"-\n(?=[a-z])", "", body)                       # hyphenation
    text = re.sub(r"\s*\n\s*", " ", text)
    text = re.sub(r"\s{2,}", " ", text)
    return [s.strip() for s in re.split(r"(?<=[.!?])\s+(?=[A-Z(\[“\"])", text) if s.strip()]


def numbers_in(s):
    """Integer mentions worth a look: value ≥ 10, not a year, not a percentage, not a table/figure/page number."""
    out = []
    for m in NUM.finditer(s):
        raw = m.group(1) or m.group(2); strong = m.group(1) is not None
        v = int(raw.replace(",", ""))
        if v < 10 or v > 50_000_000:
            continue
        if not strong:
            if re.search(r"\d\s*[–\-]\s*$", s[:m.start()]) or re.match(r"\s*[–\-]\s*\d", s[m.end():]):
                continue                                           # two integers joined by a dash: a page range, a span, a citation
            if 1900 <= v <= 2030 and not re.search(r"\b(of|with|from|n\s*=)\s*$", s[:m.start()], re.I):
                continue
            if BEFORE.search(s[max(0, m.start() - 12):m.start()]) or AFTER.match(s[m.end():m.end() + 10]):
                continue
            if s[max(0, m.start() - 1):m.start()] in ("[", "(") and s[m.end():m.end() + 1] in ("]", ")") and v < 400:
                continue                                           # a citation number
        out.append((m.start(), m.end(), v, strong))
    return out


def snippets(rid):
    """Per page the sentences carrying an integer, with the cue score; citation-like sentences dropped."""
    out = []
    for pg, body in pages_of(rid):
        for s in sentences(body):
            if len(s) > 900 or CITE.search(s) or len(re.findall(r"\b(19|20)\d\d\b", s)) >= 2:
                continue
            nums = numbers_in(s)
            if not nums:
                continue
            low = s.lower()
            cues = [c for c in CUES if c in low]
            score = len(cues) + (3 if any(st for *_, st in nums) else 0)
            out.append({"page": pg, "text": s, "nums": [(a, b) for a, b, _, _ in nums], "cues": cues, "score": score})
    return out


def mark(sn):
    s, out, last = sn["text"], [], 0
    for a, b in sn["nums"]:
        out.append(E(s[last:a])); out.append(f"<mark>{E(s[a:b])}</mark>"); last = b
    out.append(E(s[last:]))
    h = "".join(out)
    for c in sorted(set(sn["cues"]), key=len, reverse=True):
        h = re.sub(r"(?i)(?<![\w>])(" + re.escape(c) + r"[a-z]*)", r"<b>\1</b>", h)
    return h


CSS = """
body{font:15px/1.45 -apple-system,Helvetica,Arial,sans-serif;color:#222;max-width:1100px;margin:22px auto;padding:0 18px}
h1{font-size:21px;margin:0 0 6px} h2{font-size:17px;margin:0 0 4px} .muted{color:#777} .rule{background:#f6f6f2;border-left:3px solid #c9c9b8;padding:10px 14px;margin:10px 0 18px;font-size:14px}
.paper{border:1px solid #ddd;border-radius:8px;padding:14px 16px;margin:18px 0;background:#fff} .paper.done{border-color:#7a9cd8;background:#f7faff}
.snips{max-height:460px;overflow:auto;border:1px solid #eee;padding:6px 10px;margin:8px 0;background:#fcfcfa;font-size:13.5px}
.sn{padding:4px 0;border-bottom:1px dotted #e8e8e8} .sn .pg{color:#999;font-size:11.5px;margin-right:8px;font-family:ui-monospace,Menlo,monospace} mark{background:#ffe9a8;padding:0 2px} .sn b{color:#2b5bb0;font-weight:600}
details summary{cursor:pointer;color:#555;font-size:13px;margin:6px 0}
form{display:grid;grid-template-columns:repeat(auto-fit,minmax(170px,1fr));gap:8px 14px;margin-top:8px;font-size:13.5px} form label{display:flex;flex-direction:column;gap:3px} form input,form select,form textarea{font:inherit;padding:4px 6px;border:1px solid #bbb;border-radius:4px}
form .wide{grid-column:1/-1} .top{position:sticky;top:0;background:#fff;padding:8px 0;border-bottom:1px solid #ddd;z-index:2;display:flex;gap:14px;align-items:center;flex-wrap:wrap;font-size:14px}
button{font:inherit;padding:5px 10px;border:1px solid #888;border-radius:5px;background:#f4f4f4;cursor:pointer} a{color:#2b5bb0;text-decoration:none}
"""

JS = """
const KEY='n_sample:'+(document.querySelector('#coder').value||'anon'); let st={}; try{st=JSON.parse(localStorage.getItem(KEY)||'{}')}catch(e){}
function key(){return 'n_sample:'+(document.querySelector('#coder').value||'anon')}
function load(){try{st=JSON.parse(localStorage.getItem(key())||'{}')}catch(e){st={}} document.querySelectorAll('.paper').forEach(p=>{const id=p.dataset.rid,s=st[id]||{};p.querySelectorAll('[name]').forEach(el=>{el.value=s[el.name]||''});p.classList.toggle('done',!!(s.over_200||s.sizes))});prog()}
function save(p){const id=p.dataset.rid,s={};p.querySelectorAll('[name]').forEach(el=>{s[el.name]=el.value});s.ts=new Date().toISOString();st[id]=s;localStorage.setItem(key(),JSON.stringify(st));p.classList.toggle('done',!!(s.over_200||s.sizes));prog()}
function prog(){const n=document.querySelectorAll('.paper').length,d=document.querySelectorAll('.paper.done').length;document.querySelector('#prog').textContent=d+' of '+n+' labelled'}
function dl(name,text,type){const a=document.createElement('a');a.href=URL.createObjectURL(new Blob([text],{type}));a.download=name;a.click()}
function exportJson(){dl('n_sample_'+(document.querySelector('#coder').value||'anon')+'.json',JSON.stringify({coder:document.querySelector('#coder').value,labels:st},null,1),'application/json')}
function exportCsv(){const cols=['record_id','over_200','sizes','unit','certainty','from_snippets','ts'];const rows=[cols.join(',')];for(const [id,s] of Object.entries(st)){rows.push([id,...cols.slice(1).map(c=>'"'+String(s[c]||'').replace(/"/g,'""')+'"')].join(','))}dl('n_sample_'+(document.querySelector('#coder').value||'anon')+'.csv',rows.join('\\n'),'text/csv')}
document.querySelectorAll('.paper').forEach(p=>p.querySelectorAll('[name]').forEach(el=>el.addEventListener('input',()=>save(p))));
document.querySelector('#coder').addEventListener('change',load); load();
"""


def page(items):
    out = [f"<!doctype html><meta charset='utf-8'><title>Sample size — blind labelling set</title><style>{CSS}</style>",
           "<h1>Sample size: the analysed number of people, from the text's own numbers</h1>",
           f"<p class='muted'>{len(items)} papers, a stratified random draw of the full-text pool (seed in n_sample.py). Every sentence that carries an integer is listed, page by page; sentences with a cue word (participants, N =, recruited, analysed, teams …) first, the rest folded. Nothing of the model's reading is shown.</p>",
           "<div class='rule'><b>The question.</b> Does at least one study in this paper analyse <b>more than 200 people</b> in a comparison of people doing work with a generative AI tool against people doing it without (or against another AI condition)? "
           "<b>Whose count.</b> The work unit: the people (or teams, or firms) who did the work with or without the AI, never the people the work was for — 500 patients seen by 30 physicians is a sample of 30. An outcome measured on recipients (patients, customers, students taught) counts only when the paper reports a statistic at the worker level (a per-physician mean, worker fixed effects); when every statistic is per recipient, per document, per record or per region, the unit is <b>not applicable</b> and the paper fails the per-unit criterion. "
           "<b>sample size(s)</b>: the analysed number of work units of each such study, as the text gives it, with the people count when the unit is a team or a firm (e.g. “Study 1: 120; Study 2: 40 teams (200 people)”): analysed, not invited, enrolled or randomised before attrition. A firm-level study passes with 20 firms or more. "
           "<b>unit of observation</b>: what the outcomes are reported on — individual people, teams, firms — or not applicable. <b>uncertainty</b>: sure, or unsure. <b>from snippets</b>: whether the snippets alone settled it, or you had to open the PDF.</div>",
           "<div class='top'><label>Coder <input id='coder' placeholder='name' style='font:inherit;padding:3px 6px'></label><span id='prog' class='muted'></span><button onclick='exportJson()'>Export JSON</button><button onclick='exportCsv()'>Export CSV</button><span class='muted'>Saved in this browser as you type; export when done and send me the file.</span></div>"]
    for i, it in enumerate(items, 1):
        sn = it["snips"]; cue = [s for s in sn if s["score"] > 0]; rest = [s for s in sn if s["score"] == 0]
        out.append(f"<div class='paper' data-rid='{E(it['rid'])}'><h2>{i}. {E(it['title'])}</h2><div class='muted'>{E(it['rid'])} · {it['n_pages']} pages · <a href='file://{E(str(PDF_DIR / (it['rid'] + '.pdf')))}'>open the PDF</a> · {len(cue)} cue-bearing sentences, {len(rest)} other sentences with a number</div>")
        out.append("<div class='snips'>")
        for s in cue:
            out.append(f"<div class='sn'><span class='pg'>p.{s['page']}</span>{mark(s)}</div>")
        if rest:
            out.append(f"<details><summary>{len(rest)} other sentences with a number (years, percentages, table numbers and citations already removed)</summary>")
            for s in rest[:150]:
                out.append(f"<div class='sn'><span class='pg'>p.{s['page']}</span>{mark(s)}</div>")
            if len(rest) > 150:
                out.append(f"<div class='muted'>… {len(rest) - 150} more</div>")
            out.append("</details>")
        out.append("</div>")
        out.append("<form onsubmit='return false'>"
                   "<label>at least one study over 200?<select name='over_200'><option value=''></option><option>yes</option><option>no</option><option>cannot tell from the text</option></select></label>"
                   "<label class='wide'>sample size(s)<input name='sizes' placeholder='e.g. Study 1: 120; Study 2: 340'></label>"
                   "<label>unit of observation<select name='unit'><option value=''></option><option>individual</option><option>team</option><option>firm</option><option value='not_applicable'>not applicable: not measured per person, team or firm</option></select></label>"
                   "<label>uncertainty<select name='certainty'><option value=''></option><option>sure</option><option>unsure</option></select></label>"
                   "<label>from snippets alone?<select name='from_snippets'><option value=''></option><option>yes</option><option>no, opened the PDF</option></select></label>"
                   "</form></div>")
    out.append(f"<script>{JS}</script>")
    return "\n".join(out)


def draw(a):
    pool = {}
    for l in (ROOT / "data" / "abstracts" / "pool.jsonl").open():
        d = json.loads(l); pool[d["record_id"]] = d
    rows = {r["record_id"]: r for r in (json.loads(l) for l in (T1 / "fulltext_scores.jsonl").open() if l.strip()) if r.get("status") == "done"}
    units = {r["record_id"]: r for r in csv.DictReader((SS / "n_unit.csv").open())} if (SS / "n_unit.csv").exists() else {}
    have = lambda rid: (TXT_DIR / f"{rid}.txt").exists()
    rng = random.Random(a.seed)
    groups = {s: [] for s, _ in STRATA}
    for rid, r in sorted(rows.items()):
        if not have(rid):
            continue
        if units.get(rid, {}).get("is_people") == "0":
            groups["not_people"].append(rid)
        else:
            groups[stratum(num(r.get("t1_n")))].append(rid)
    picked = []
    for s, k in STRATA:
        picked += [(rid, s) for rid in rng.sample(groups[s], min(k, len(groups[s])))]
    rng.shuffle(picked)
    items, keyrows = [], []
    for rid, s in picked:
        r, u, p = rows[rid], units.get(rid, {}), pool.get(rid, {})
        sn = snippets(rid)
        items.append({"rid": rid, "title": p.get("title") or r.get("title") or rid, "n_pages": len(pages_of(rid)), "snips": sn})
        keyrows.append({"record_id": rid, "stratum": s, "title": (p.get("title") or "")[:140], "judge_n": r.get("t1_n"), "judge_quote": (r.get("t1_n_quote") or "")[:300], "judge_page": r.get("t1_n_page"),
                        "unit": u.get("unit", ""), "unit_is_people": u.get("is_people", ""), "unit_people_n": u.get("people_n", ""), "n_snippets_cue": sum(1 for x in sn if x["score"] > 0), "n_snippets_other": sum(1 for x in sn if x["score"] == 0)})
    OUT.mkdir(parents=True, exist_ok=True)
    (OUT / "index.html").write_text(page(items), encoding="utf-8")
    with KEY.open("w", newline="") as f:
        w = csv.DictWriter(f, fieldnames=list(keyrows[0].keys())); w.writeheader(); w.writerows(keyrows)
    print(f"{len(items)} papers -> {OUT / 'index.html'}; key -> {KEY}")
    print("strata:", Counter(s for _, s in picked), "| pool sizes:", {s: len(g) for s, g in groups.items()})
    print("snippets per paper (cue / other): median", sorted(k['n_snippets_cue'] for k in keyrows)[len(keyrows) // 2], "/", sorted(k['n_snippets_other'] for k in keyrows)[len(keyrows) // 2])


def draw_excluded(a):
    """The validation draw: papers the gate pass excludes on its own (both runs false and certain, an individual unit,
    not routed), stratified toward the band under the cutoff where a misread flips the gate; the pilot's papers left
    out. Mixed in unmarked, --decoys papers the gate passes on its own (two thirds in 201-499, a third at 500 or more),
    so that the reader is not primed toward exclusion; the 60 exclusions are the same draw with or without them.
    Writes n_sample/excluded.html (a neutral heading) and n_sample_excluded_key.csv (column gate: excluded / passed)."""
    pool = {}
    for l in (ROOT / "data" / "abstracts" / "pool.jsonl").open():
        d = json.loads(l); pool[d["record_id"]] = d
    rt = {r["record_id"]: r for r in csv.DictReader((SS / "n_first_routing.csv").open())}
    runs = {}
    for r in csv.DictReader((SS / "n_first.csv").open()):
        runs.setdefault(r["record_id"], {})[r["run"]] = r
    pilot = {r["record_id"] for r in csv.DictReader(KEY.open())} if KEY.exists() else set()
    auto_ex = [rid for rid, r in rt.items() if r["route"] == "0" and r["verdict"] == "false" and rid not in pilot and (TXT_DIR / f"{rid}.txt").exists()]
    nmax = lambda rid: max((num(runs[rid][k]["n_max"]) or -1) for k in runs.get(rid, {}))
    bands = {"100-200": [x for x in auto_ex if 100 <= nmax(x) <= 200], "50-99": [x for x in auto_ex if 50 <= nmax(x) < 100], "<50": [x for x in auto_ex if 0 <= nmax(x) < 50]}
    want = {"100-200": a.n // 2, "50-99": a.n // 4, "<50": a.n - a.n // 2 - a.n // 4}
    rng = random.Random(a.seed + 1)
    picked = []
    for b, k in want.items():
        picked += [(rid, b) for rid in rng.sample(bands[b], min(k, len(bands[b])))]
    rng.shuffle(picked)
    auto_in = [rid for rid, r in rt.items() if r["route"] == "0" and r["verdict"] == "true" and rid not in pilot and (TXT_DIR / f"{rid}.txt").exists()]
    dbands = {"201-499": [x for x in auto_in if 200 < nmax(x) < 500], "500+": [x for x in auto_in if nmax(x) >= 500]}
    dwant = {"201-499": a.decoys - a.decoys // 3, "500+": a.decoys // 3}
    rng2 = random.Random(a.seed + 2)
    decoys = []
    for b, k in dwant.items():
        decoys += [(rid, b) for rid in rng2.sample(dbands[b], min(k, len(dbands[b])))]
    picked = [(rid, b, "excluded") for rid, b in picked] + [(rid, b, "passed") for rid, b in decoys]
    rng2.shuffle(picked)
    items, keyrows = [], []
    for rid, b, gate in picked:
        p = pool.get(rid, {}); sn = snippets(rid); r1 = runs[rid].get("r1", {}); r2 = runs[rid].get("r2", {})
        items.append({"rid": rid, "title": p.get("title") or rid, "n_pages": len(pages_of(rid)), "snips": sn})
        keyrows.append({"record_id": rid, "gate": gate, "band": b, "title": (p.get("title") or "")[:140], "gate_n_max_r1": r1.get("n_max"), "gate_n_max_r2": r2.get("n_max"), "gate_units": r1.get("units"), "gate_quote": (r1.get("quote") or "")[:300], "gate_page": r1.get("page"),
                        "n_snippets_cue": sum(1 for x in sn if x["score"] > 0), "n_snippets_other": sum(1 for x in sn if x["score"] == 0)})
    OUT.mkdir(parents=True, exist_ok=True)
    html_ = page(items).replace("Sample size: the analysed number of people, from the text's own numbers", "Sample size: the analysed number of people, second set")
    html_ = html_.replace("n_sample:", "n_sample_excluded:").replace("'n_sample_'+", "'n_sample_set2_'+")     # the storage key kept, so labels already typed survive
    (OUT / "excluded.html").write_text(html_, encoding="utf-8")
    with (SS / "n_sample_excluded_key.csv").open("w", newline="") as f:
        w = csv.DictWriter(f, fieldnames=list(keyrows[0].keys())); w.writeheader(); w.writerows(keyrows)
    print(f"{len(items)} papers -> {OUT / 'excluded.html'}; key -> {SS / 'n_sample_excluded_key.csv'}")
    print("auto-excluded pool:", len(auto_ex), "| bands available:", {b: len(v) for b, v in bands.items()}, "| auto-passed pool:", len(auto_in), {b: len(v) for b, v in dbands.items()},
          "| drawn:", Counter((g, b) for _, b, g in picked))



# ------------------------------------------------------------------ the routed papers: the stricter rules, read blind

GROUPS = {"A": "individuals, both runs under 200, a run unsure", "B": "both runs: statistics per recipient or document only (criterion 3)",
          "C": "teams or firms with a people count, both runs under 200", "D": "both runs over 200, a run unsure or a unit other than individuals",
          "E": "unsettled: no count, runs disagree, mixed units"}
RULE = {"A": "exclude", "B": "exclude", "C": "exclude", "D": "pass", "E": "route"}


def routed_groups():
    """Every routed paper with its group under the stricter rules (A-D decide, E stays routed), the rule's decision, and
    whether the second pass keeps it (score at or above the cut), from n_first_routing.csv, n_first.csv and the pass-2 scores."""
    rt = {r["record_id"]: r for r in csv.DictReader((SS / "n_first_routing.csv").open())}
    runs = {}
    for r in csv.DictReader((SS / "n_first.csv").open()):
        runs.setdefault(r["record_id"], {})[r["run"]] = r
    f = T1 / "other_criteria" / "fulltext_scores.csv"
    sc = {r["record_id"]: min(float(r[c + "_judge"]) for c in ("t1_ai_treatment", "t1_work_outcome", "t1_design"))
          for r in csv.DictReader(f.open()) if r["status"] == "done"} if f.exists() else {}
    out = {}
    for rid, g in rt.items():
        if g["route"] != "1":
            continue
        rr = runs.get(rid, {}); us = {v["units"] for v in rr.values()}; ns = [num(v["n_max"]) or -1 for v in rr.values()]
        if g["disagree"] == "0" and g["unknown"] == "0" and g["not_individual"] == "0" and g["verdict"] == "false":
            grp = "A"
        elif us == {"not_applicable"}:
            grp = "B"
        elif us and us <= {"team", "firm"} and g["verdict"] == "false" and all(n > 0 for n in ns):
            grp = "C"
        elif g["verdict"] == "true" and g["disagree"] == "0" and g["unknown"] == "0":
            grp = "D"
        else:
            grp = "E"
        out[rid] = {"group": grp, "rule": RULE[grp], "kept": (sc.get(rid, 1.0) >= 0.05) if sc else None, "r1": rr.get("r1", {}), "r2": rr.get("r2", {})}
    return out


def draw_routed(a):
    """The third set: every routed paper the stricter rules would decide (groups A-D) and every routed paper the second
    pass keeps (so its size gets settled), unmarked and shuffled. Writes n_sample/routed.html and n_sample_routed_key.csv
    (group, rule, kept, the two runs' numbers and units; never shown to the reader)."""
    pool = {}
    for l in (ROOT / "data" / "abstracts" / "pool.jsonl").open():
        d = json.loads(l); pool[d["record_id"]] = d
    grp = routed_groups()
    ids = [rid for rid, v in grp.items() if (v["group"] != "E" or v["kept"]) and (TXT_DIR / f"{rid}.txt").exists()]
    random.Random(a.seed + 3).shuffle(ids)
    items, keyrows = [], []
    for rid in ids:
        v = grp[rid]; p = pool.get(rid, {}); sn = snippets(rid); r1, r2 = v["r1"], v["r2"]
        items.append({"rid": rid, "title": p.get("title") or rid, "n_pages": len(pages_of(rid)), "snips": sn})
        keyrows.append({"record_id": rid, "group": v["group"], "rule": v["rule"], "kept_pass2": "" if v["kept"] is None else int(v["kept"]),
                        "gate_n_max_r1": r1.get("n_max"), "gate_n_max_r2": r2.get("n_max"), "gate_units_r1": r1.get("units"), "gate_units_r2": r2.get("units"),
                        "gate_quote": (r1.get("quote") or "")[:300], "gate_page": r1.get("page"), "title": (p.get("title") or "")[:140],
                        "n_snippets_cue": sum(1 for x in sn if x["score"] > 0), "n_snippets_other": sum(1 for x in sn if x["score"] == 0)})
    OUT.mkdir(parents=True, exist_ok=True)
    html_ = page(items).replace("Sample size: the analysed number of people, from the text's own numbers", "Sample size: the analysed number of people, third set")
    html_ = html_.replace("a stratified random draw of the full-text pool (seed in n_sample.py)", "the papers the gate routed to a reader")
    html_ = html_.replace("n_sample:", "n_sample_routed:").replace("'n_sample_'+", "'n_sample_routed_'+")
    (OUT / "routed.html").write_text(html_, encoding="utf-8")
    with (SS / "n_sample_routed_key.csv").open("w", newline="") as f:
        w = csv.DictWriter(f, fieldnames=list(keyrows[0].keys())); w.writeheader(); w.writerows(keyrows)
    c = Counter((k["group"], k["kept_pass2"]) for k in keyrows)
    print(f"{len(items)} papers -> {OUT / 'routed.html'}; key -> {SS / 'n_sample_routed_key.csv'}")
    for g in "ABCDE":
        print(f"  {g} ({GROUPS[g]}; rule: {RULE[g]}): {sum(v for (gg, _), v in c.items() if gg == g)} on the page, {c[(g, 1)]} kept by the second pass")
    allg = Counter(v["group"] for v in grp.values()); print("  all routed:", dict(sorted(allg.items())), "| left off the page (E, excluded by pass 2):", sum(1 for v in grp.values() if v["group"] == "E" and not v["kept"]))


def score_routed(a):
    """The reader's export against the stricter rules: per group, how the reader decided and how often the rule would
    have been wrong (an exclusion the reader puts over 200; a pass the reader puts at 200 or under), with one-sided 95%
    Clopper-Pearson bounds per excluding rule and pooled; writes n_sample/routed_decisions.csv (the sizes settled)."""
    from scipy.stats import beta
    up = lambda k, n: 1.0 if k >= n else float(beta.ppf(0.95, k + 1, n - k))
    key = {r["record_id"]: r for r in csv.DictReader((SS / "n_sample_routed_key.csv").open())}
    lab = json.load(open(a.score_routed)).get("labels", {})
    per = {g: Counter() for g in "ABCDE"}; wrong = {g: [] for g in "ABCDE"}; rows = []
    for rid, k in key.items():
        s = lab.get(rid) or {}; h = (s.get("over_200") or "").strip().lower(); u = (s.get("unit") or "").strip()
        if not h:
            per[k["group"]]["unlabelled"] += 1; continue
        human = "cannot tell" if h.startswith("cannot") else "over" if h.startswith("yes") else "not over"
        if u == "not_applicable":
            human = "not per unit"
        per[k["group"]][human] += 1
        decision = {"over": "pass", "not over": "exclude", "not per unit": "exclude", "cannot tell": "open"}[human]
        bad = (k["rule"] == "exclude" and human == "over") or (k["rule"] == "pass" and human in ("not over", "not per unit"))
        if bad:
            wrong[k["group"]].append((rid, s.get("sizes"), u, k["gate_n_max_r1"], k["gate_n_max_r2"], k["title"][:50]))
        rows.append({"record_id": rid, "group": k["group"], "rule": k["rule"], "human_over_200": human, "human_unit": u, "human_sizes": s.get("sizes", ""),
                     "decision": decision, "rule_wrong": int(bad), "coder": lab.get("coder", "") if isinstance(lab.get("coder"), str) else ""})
    pooled_n = pooled_k = 0
    for g in "ABCDE":
        n = sum(v for h, v in per[g].items() if h != "unlabelled"); k = len(wrong[g])
        line = f"{g} ({RULE[g]}): {n} read, {dict(per[g])}"
        if RULE[g] == "exclude" and n:
            line += f"; rule wrong on {k} -> share {k / n:.3f}, one-sided 95% bound {up(k, n):.3f}"; pooled_n += n; pooled_k += k
        elif RULE[g] == "pass" and n:
            line += f"; rule wrong on {k} (a pass at 200 or under; caught at extraction)"
        print(line)
        for w in wrong[g]:
            print("    wrong:", w)
    if pooled_n:
        print(f"A-C pooled: {pooled_k} of {pooled_n} exclusions wrong, one-sided 95% bound {up(pooled_k, pooled_n):.3f}")
    with (OUT / "routed_decisions.csv").open("w", newline="") as f:
        w = csv.DictWriter(f, fieldnames=list(rows[0].keys())); w.writeheader(); w.writerows(rows)
    print(f"{len(rows)} decisions -> {OUT / 'routed_decisions.csv'} (decision: pass / exclude / open)")


def score(a):
    key = {r["record_id"]: r for r in csv.DictReader(KEY.open())}
    lab = json.load(open(a.score)).get("labels", {})
    n = agree = cross_up = cross_down = from_snips = 0
    rows = []
    for rid, s in lab.items():
        k = key.get(rid); h = (s.get("over_200") or "").strip().lower()
        if not k or not h or h.startswith("cannot"):
            continue
        n += 1
        j = num(k["judge_n"]); jp = num(k["unit_people_n"]) if k.get("unit_is_people") == "0" else j
        model_over = None if jp is None else jp > a.cutoff
        human_over = h.startswith("yes")
        if model_over is not None:
            agree += model_over == human_over
            cross_up += (not model_over and human_over); cross_down += (model_over and not human_over)
        from_snips += (s.get("from_snippets") or "").startswith("yes")
        rows.append((rid, k["stratum"], "over" if human_over else "not over", s.get("sizes"), jp, s.get("unit"), k.get("unit"), s.get("certainty"), s.get("from_snippets")))
    print(f"{n} labelled: judge's gate agrees on {agree}; crossings of {a.cutoff}: judge under / human over {cross_up}, judge over / human under {cross_down}; settled from the snippets alone: {from_snips}")
    for r in rows:
        print("  ", r)


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--draw", action="store_true"); ap.add_argument("--draw-excluded", action="store_true"); ap.add_argument("--n", type=int, default=60); ap.add_argument("--decoys", type=int, default=15)
    ap.add_argument("--seed", type=int, default=20261103); ap.add_argument("--score", metavar="LABELS_JSON"); ap.add_argument("--cutoff", type=int, default=200)
    ap.add_argument("--routed", action="store_true", help="the third set: the routed papers under the stricter rules A-D, plus the unsettled ones the second pass keeps")
    ap.add_argument("--score-routed", metavar="LABELS_JSON", help="the reader's export of the third set against the rules")
    a = ap.parse_args()
    if a.routed:
        return draw_routed(a)
    if a.score_routed:
        return score_routed(a)
    if a.draw:
        draw(a)
    elif a.draw_excluded:
        draw_excluded(a)
    elif a.score:
        score(a)
    else:
        ap.print_help()


if __name__ == "__main__":
    main()
