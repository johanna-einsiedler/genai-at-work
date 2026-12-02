#!/usr/bin/env python3
"""A blind labelling set for the sample-size rule: a stratified random draw of scored papers, and one page that
shows, per paper, every sentence of the text that carries an integer (cue-bearing sentences first: participants,
N =, recruited, analysed …), nothing of the model's number, reasoning or verdict. The coder writes the analysed
number of people, the unit, the study, whether the snippets sufficed; the labels export as JSON/CSV and are
scored against the judge and the unit pass afterwards.

    python3 -m scripts.screening.n_sample --draw [--seed 20261103]   # -> pages/index.html, set 1 of labels_sample.csv
    python3 -m scripts.screening.n_sample --score labels.json         # the page's export against the key
    python3 -m scripts.screening.n_sample --set3                      # the third set: audit of the rule A-C exclusions (30), rule-D passes (10), routed papers to settle
    python3 -m scripts.screening.n_sample --score-set3 labels.json    # the reader's export of the third set: the audit bound (joint with set 2), the decisions
"""
import argparse
import csv
import math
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
OUT = SS / "pages"                                                # the labelling pages (written locally, not kept in the repository)
SAMPLE = SS / "labels_sample.csv"                                 # the three drawn sets, column set: 1 pilot, 2 automatic exclusions, 3 rules A-C, rule-D passes, routed
CODERS = SS / "coder_labels"                                      # the reader's exports as made
REFERENCE = SS / "labels_reference.csv"                           # every human read of the gate with its outcome (--consolidate)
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



def load_sample(no):
    """One drawn set of labels_sample.csv ("1", "2" or "3"), keyed by record_id."""
    return {r["record_id"]: r for r in csv.DictReader(SAMPLE.open()) if r["set"] == no} if SAMPLE.exists() else {}


def save_sample(no, keyrows):
    """Replace one set's rows in labels_sample.csv."""
    old = [r for r in csv.DictReader(SAMPLE.open()) if r["set"] != no] if SAMPLE.exists() else []
    rows = old + [{"record_id": r["record_id"], "set": no, **r} for r in keyrows]
    cols = []
    for r in rows:
        cols += [k for k in r if k not in cols]
    with SAMPLE.open("w", newline="") as f:
        w = csv.DictWriter(f, fieldnames=cols, restval=""); w.writeheader(); w.writerows(rows)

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
    save_sample("1", keyrows)
    print(f"{len(items)} papers -> {OUT / 'index.html'}; key -> {SAMPLE} (set 1)")
    print("strata:", Counter(s for _, s in picked), "| pool sizes:", {s: len(g) for s, g in groups.items()})
    print("snippets per paper (cue / other): median", sorted(k['n_snippets_cue'] for k in keyrows)[len(keyrows) // 2], "/", sorted(k['n_snippets_other'] for k in keyrows)[len(keyrows) // 2])


BANDS = ("100-200", "50-99", "<50")


def strict_bands():
    """The first rule's automatic exclusions by the band of the largest size the two runs read, as draw_excluded drew them:
    {band: [record ids]}, the pilot's papers left out (they were read in the pilot)."""
    rt = {r["record_id"]: r for r in csv.DictReader((SS / "n_first_routing.csv").open())}
    runs = {}
    for r in csv.DictReader((SS / "n_first.csv").open()):
        runs.setdefault(r["record_id"], {})[r["run"]] = r
    pilot = set(load_sample("1"))
    auto_ex = [rid for rid, r in rt.items() if r["route"] == "0" and r["verdict"] == "false" and rid not in pilot and (TXT_DIR / f"{rid}.txt").exists()]
    nmax = lambda rid: max((num(runs[rid][k]["n_max"]) or -1) for k in runs.get(rid, {}))
    return {"100-200": [x for x in auto_ex if 100 <= nmax(x) <= 200], "50-99": [x for x in auto_ex if 50 <= nmax(x) < 100], "<50": [x for x in auto_ex if 0 <= nmax(x) < 50]}


def joint_bound(strata, alpha=0.05):
    """The one-sided (1 - alpha) upper bound on the number of wrong decisions in a population read in strata, each with a
    simple random sample of its own. strata: [(N, n, k)], N papers of which n were read and k found wrong. The bound is the
    largest sum of N_h p_h over the error rates p under which finding no more than the k found in all would still have
    probability alpha or more: the inversion of the test on the total found, valid whatever the sampling rates. (A bound that
    pools the samples as one simple random sample is not, when the strata were sampled at different rates: the audit's 60 of
    the first rule were 30 of 78, 15 of 94 and 15 of 122, and were bounded as 60 of 304 until 30 Nov 2026.) A stratum read
    in full counts its k; one not read at all counts whole. Returns the bound in papers."""
    import numpy as np
    from scipy import optimize, stats
    S = [(N, n, k) for N, n, k in strata if N > 0]
    fixed = sum(k for N, n, k in S if n >= N) + sum(N for N, n, k in S if n == 0)
    part = [(N, n, k) for N, n, k in S if 0 < n < N]
    if not part:
        return float(fixed)
    s_obs = sum(k for _, _, k in part)
    Ns = np.array([N for N, _, _ in part], float)
    if s_obs == 0:
        # nothing found: maximise sum N_h (1 - exp(-x_h)) subject to sum n_h x_h = -ln(alpha), x_h >= 0, with x_h = -ln(1 - p_h);
        # at the optimum x_h = max(0, ln(N_h / (lam n_h))), lam set by the constraint
        L = -math.log(alpha)
        ratio = [N / n for N, n, _ in part]
        need = lambda lam: sum(n * max(0.0, math.log(r / lam)) for (N, n, _), r in zip(part, ratio)) - L
        lo, hi = 1e-12, max(ratio)
        for _ in range(200):
            mid = (lo + hi) / 2
            lo, hi = (mid, hi) if need(mid) > 0 else (lo, mid)
        x = [max(0.0, math.log(r / hi)) for r in ratio]
        return fixed + float(sum(N * (1 - math.exp(-xi)) for (N, _, _), xi in zip(part, x)))

    def tail(p):                                                     # P(the samples together find s_obs or fewer)
        dist = np.array([1.0])
        for (N, n, k), ph in zip(part, p):
            dist = np.convolve(dist, stats.binom.pmf(np.arange(0, s_obs + 1), n, min(max(ph, 0.0), 1.0)))[: s_obs + 1]
        return float(dist.sum())
    best = 0.0
    starts = [np.full(len(part), 0.05)]
    for h, (N, n, k) in enumerate(part):                              # all the error in one stratum, as a start
        p0 = np.zeros(len(part)); p0[h] = float(stats.beta.ppf(1 - alpha, s_obs + 1, max(n - s_obs, 1))); starts.append(p0)
    for p0 in starts:
        r = optimize.minimize(lambda p: -float(Ns @ p), p0, method="SLSQP", bounds=[(0.0, 1.0)] * len(part),
                              constraints=[{"type": "ineq", "fun": lambda p: tail(p) - alpha}])
        if r.success and tail(r.x) >= alpha - 1e-6:
            best = max(best, float(Ns @ r.x))
        if tail(p0) >= alpha - 1e-9:
            best = max(best, float(Ns @ p0))
    return fixed + best


def audit_strata(v2, read):
    """The strata of the audit of the gate's automatic exclusions with what was read in each: [(name, N, n, k)]. read:
    {record_id: "over" | "not over" | "cannot tell"} over every set (a "cannot tell" is an exclusion as unclear, not a wrong
    one). The first rule's exclusions by the band they were drawn from; the pilot's papers among them as a stratum read by
    choice (the read ones known, an unread one counted as possibly wrong); the extension (rules A-C) as one stratum."""
    bands = strict_bands()
    pilot = set(load_sample("1"))
    out = []
    for b in BANDS:
        ids = bands[b]; got = [read[r] for r in ids if read.get(r)]
        out.append((f"first rule, largest size {b}", len(ids), len(got), sum(h == "over" for h in got)))
    pil = [r for r, g in v2.items() if g["group"] == "certain_exclude" and r in pilot]
    got = [read[r] for r in pil if read.get(r)]
    if pil:                                                        # chosen, not drawn: no sample speaks for an unread one, which counts as wrong
        unread = len(pil) - len(got)
        out.append((f"first rule, the pilot's papers ({len(got)} read" + (f", {unread} not read and counted as wrong)" if unread else ")"), len(pil), len(pil), sum(h == "over" for h in got) + unread))
    ac = [r for r, g in v2.items() if g["group"] in ("A", "B", "C")]
    got = [read[r] for r in ac if read.get(r)]
    out.append(("extension, rules A-C", len(ac), len(got), sum(h == "over" for h in got)))
    return out


def draw_excluded(a):
    """The validation draw: papers the gate pass excludes on its own (both runs false and certain, an individual unit,
    not routed), stratified toward the band under the cutoff where a misread flips the gate; the pilot's papers left
    out. Mixed in unmarked, --decoys papers the gate passes on its own (two thirds in 201-499, a third at 500 or more),
    so that the reader is not primed toward exclusion; the 60 exclusions are the same draw with or without them.
    Writes pages/excluded.html (a neutral heading) and set 2 of labels_sample.csv (column gate: excluded / passed)."""
    pool = {}
    for l in (ROOT / "data" / "abstracts" / "pool.jsonl").open():
        d = json.loads(l); pool[d["record_id"]] = d
    rt = {r["record_id"]: r for r in csv.DictReader((SS / "n_first_routing.csv").open())}
    runs = {}
    for r in csv.DictReader((SS / "n_first.csv").open()):
        runs.setdefault(r["record_id"], {})[r["run"]] = r
    pilot = set(load_sample("1"))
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
    save_sample("2", keyrows)
    print(f"{len(items)} papers -> {OUT / 'excluded.html'}; key -> {SAMPLE} (set 2)")
    print("auto-excluded pool:", len(auto_ex), "| bands available:", {b: len(v) for b, v in bands.items()}, "| auto-passed pool:", len(auto_in), {b: len(v) for b, v in dbands.items()},
          "| drawn:", Counter((g, b) for _, b, g in picked))



# ------------------------------------------------------------------ the routed papers: the stricter rules, read blind

def draw_set3(a):
    """The third set, one sitting, unmarked and shuffled: (i) the audit of the gate's new automatic exclusions (rules A-C of
    n_first.routing_v2): a random --n-audit of them with --decoys papers rule D passes mixed in; (ii) the routed papers (E) the
    second pass keeps, whose size the reader settles. Writes pages/set3.html and set 3 of labels_sample.csv (stratum, group)."""
    from .n_first import load_v2
    pool = {}
    for l in (ROOT / "data" / "abstracts" / "pool.jsonl").open():
        d = json.loads(l); pool[d["record_id"]] = d
    v2 = load_v2()
    if not v2:
        print("run n_first --routing-v2 first"); return 1
    runs = {}
    for r in csv.DictReader((SS / "n_first.csv").open()):
        runs.setdefault(r["record_id"], {})[r["run"]] = r
    f = T1 / "other_criteria" / "fulltext_scores.csv"
    sc = {r["record_id"]: min(float(r[c + "_judge"]) for c in ("t1_ai_treatment", "t1_work_outcome", "t1_design"))
          for r in csv.DictReader(f.open()) if r["status"] == "done"} if f.exists() else {}
    have = lambda rid: (TXT_DIR / f"{rid}.txt").exists()
    ac = sorted(rid for rid, r in v2.items() if r["group"] in ("A", "B", "C") and have(rid))
    dd = sorted(rid for rid, r in v2.items() if r["group"] == "D" and have(rid))
    ee = sorted(rid for rid, r in v2.items() if r["group"] == "E" and have(rid) and sc.get(rid, 1.0) >= 0.05)
    picked = [(rid, "audit_rule") for rid in random.Random(a.seed + 4).sample(ac, min(a.n_audit, len(ac)))]
    picked += [(rid, "decoy_pass") for rid in random.Random(a.seed + 5).sample(dd, min(a.decoys, len(dd)))]
    picked += [(rid, "settle") for rid in ee]
    random.Random(a.seed + 6).shuffle(picked)
    items, keyrows = [], []
    for rid, stratum in picked:
        p = pool.get(rid, {}); sn = snippets(rid); r1 = runs[rid].get("r1", {}); r2 = runs[rid].get("r2", {}); v = v2[rid]
        items.append({"rid": rid, "title": p.get("title") or rid, "n_pages": len(pages_of(rid)), "snips": sn})
        keyrows.append({"record_id": rid, "stratum": stratum, "group": v["group"], "verdict_v2": v["verdict_v2"], "route_reason": v["route_reason"],
                        "gate_n_max_r1": r1.get("n_max"), "gate_n_max_r2": r2.get("n_max"), "gate_units_r1": r1.get("units"), "gate_units_r2": r2.get("units"),
                        "gate_quote": (r1.get("quote") or "")[:300], "gate_page": r1.get("page"), "title": (p.get("title") or "")[:140],
                        "n_snippets_cue": sum(1 for x in sn if x["score"] > 0), "n_snippets_other": sum(1 for x in sn if x["score"] == 0)})
    OUT.mkdir(parents=True, exist_ok=True)
    html_ = page(items).replace("Sample size: the analysed number of people, from the text's own numbers", "Sample size: the analysed number of people, third set")
    html_ = html_.replace("a stratified random draw of the full-text pool (seed in n_sample.py)", "papers of the full-text pool")
    html_ = html_.replace("n_sample:", "n_sample_set3:").replace("'n_sample_'+", "'n_sample_set3_'+")
    (OUT / "set3.html").write_text(html_, encoding="utf-8")
    save_sample("3", keyrows)
    c = Counter(k["stratum"] for k in keyrows)
    print(f"{len(items)} papers -> {OUT / 'set3.html'}; key -> {SAMPLE} (set 3): audit of rules A-C {c['audit_rule']} of {len(ac)}, "
          f"rule-D passes mixed in {c['decoy_pass']} of {len(dd)}, routed papers to settle {c['settle']}")
    return 0


SET3_LABELS = CODERS / "labels_set3.json"               # the reader's set-3 export (anonymised)
ROLE_OF = {("1", None): "pilot", ("2", "excluded"): "audit_strict", ("2", "passed"): "pass_check",
           ("3", "audit_rule"): "audit_extension", ("3", "decoy_pass"): "pass_check", ("3", "settle"): "decision"}


def consolidate(a):
    """Every paper a human read for the gate, one row per read across the three sets -> labels_reference.csv
    (set, role, the rule's group and verdict, the reader's answers, the outcome), and the summary: the stratified audit of the
    automatic exclusions (a "cannot tell" after the full text is an exclusion as unclear, in every set), the pass check, the
    coder's decisions on the routed papers, the pilot's agreement with the rule, and the papers read twice."""
    from scipy.stats import beta
    from .n_first import load_v2
    up = lambda k, n: 1.0 if k >= n else float(beta.ppf(0.95, k + 1, n - k))
    v2 = load_v2()
    def human(s):
        h = (s.get("over_200") or "").strip().lower()
        return "" if not h else "cannot tell" if h.startswith("cannot") else "over" if h.startswith("yes") else "not over"
    sets = [("1", load_sample("1"), json.load(open(CODERS / "labels_pilot.json")).get("labels", {})),
            ("2", load_sample("2"), json.load(open(CODERS / "labels_set2.json")).get("labels", {})),
            ("3", load_sample("3"), json.load(open(SET3_LABELS)).get("labels", {}) if SET3_LABELS.exists() else {})]
    d3 = SS / "set3_decisions.csv"         # written by --score-set3 and folded in here (removable afterwards); else the decisions already in labels_reference.csv
    dec3 = ({r["record_id"]: r["decision"] for r in csv.DictReader(d3.open())} if d3.exists() else
            {r["record_id"]: r["outcome"] for r in csv.DictReader(REFERENCE.open()) if r["role"] == "decision"} if REFERENCE.exists() else {})
    rows = []
    for no, key, lab in sets:
        for rid, k in key.items():
            s = lab.get(rid) or {}; h = human(s)
            role = ROLE_OF[(no, None if no == "1" else (k.get("gate") if no == "2" else k.get("stratum")))]
            g = v2.get(rid, {}); verdict = g.get("verdict_v2", "")
            if role == "pilot":
                outcome = ("not labelled" if not h else "routed by the rule" if verdict == "route" else "unclear" if h == "cannot tell"
                           else "agrees with the rule" if (h == "over") == (verdict == "pass") else "differs from the rule")
            elif role.startswith("audit"):
                outcome = {"over": "wrong exclusion", "not over": "exclusion confirmed", "cannot tell": "exclusion stands (unclear)", "": "not labelled"}[h]
            elif role == "pass_check":
                outcome = {"over": "pass confirmed", "not over": "wrong pass", "cannot tell": "unclear", "": "not labelled"}[h]
            else:
                outcome = dec3.get(rid) or {"over": "pass", "not over": "exclude", "cannot tell": "exclude (unclear)", "": "not decided"}[h]
            rows.append({"record_id": rid, "set": no, "role": role, "rule_group": g.get("group", ""), "rule_verdict": verdict,
                         "human_over_200": h, "human_sizes": s.get("sizes", ""), "human_unit": s.get("unit", ""), "human_certainty": s.get("certainty", ""),
                         "from_snippets": s.get("from_snippets", ""), "outcome": outcome, "read_at": (s.get("ts") or "")[:10], "title": k.get("title", "")})
    out = REFERENCE
    with out.open("w", newline="") as fh:
        w = csv.DictWriter(fh, fieldnames=list(rows[0].keys())); w.writeheader(); w.writerows(rows)
    by_role = Counter(r["role"] for r in rows); labelled = {r["record_id"] for r in rows if r["human_over_200"]}
    print(f"{len(rows)} reads of {len({r['record_id'] for r in rows})} papers ({len(labelled)} labelled) -> {out}; reads by role {dict(by_role)}")
    N = Counter(g["group"] for g in v2.values()); N1 = N["certain_exclude"]; N2 = N["A"] + N["B"] + N["C"]
    aud = {}
    for role, Nk in (("audit_strict", N1), ("audit_extension", N2)):
        rr = [r for r in rows if r["role"] == role and r["human_over_200"]]
        n, k = len(rr), sum(1 for r in rr if r["outcome"] == "wrong exclusion"); u = sum(1 for r in rr if r["human_over_200"] == "cannot tell")
        ns = n - u; aud[role] = (Nk, n, k, u)
        print(f"{role}: {Nk} exclusions, {n} read, {k} wrong, {u} unclear (excluded as unclear)" + (f"; bound {up(k, n):.3f} (unclear dropped instead: {ns} settled, bound {up(k, ns) if ns else float('nan'):.3f})"
                                                                                                       if role == "audit_extension" else "; drawn by size band, bounded with the strata below"))
    (n1, k1, u1), (n2, k2, u2) = aud["audit_strict"][1:], aud["audit_extension"][1:]
    # the bound over every automatic exclusion: the strata as they were drawn (the first rule's by size band), jointly
    read = {r["record_id"]: r["human_over_200"] for r in rows if r["human_over_200"] and r["role"] in ("audit_strict", "audit_extension", "pilot")}
    strata = audit_strata(v2, read)
    for name, Nh, nh, kh in strata:
        print(f"   {name}: {Nh} exclusions" + ("" if "pilot" in name else f", {nh} read, {kh} wrong"))
    worst = joint_bound([(Nh, nh, kh) for _, Nh, nh, kh in strata]); total = sum(Nh for _, Nh, _, _ in strata)
    print(f"stratified audit of the {total} automatic exclusions: {n1 + n2} read in the two audits, {k1 + k2} wrong; one-sided 95% bound over the strata jointly: "
          f"at most {math.floor(worst + 1e-9)} wrong ({worst:.2f}), share {worst / total:.3f}")
    pc = [r for r in rows if r["role"] == "pass_check"]
    print(f"pass check: {len(pc)} passes shown, {sum(1 for r in pc if r['human_over_200'])} labelled, outcomes {dict(Counter(r['outcome'] for r in pc))}")
    print(f"decisions on the routed papers: {dict(Counter(r['outcome'] for r in rows if r['role'] == 'decision'))}")
    print(f"pilot: {dict(Counter(r['outcome'] for r in rows if r['role'] == 'pilot'))}")
    seen = {}
    for r in rows:
        if r["human_over_200"]:
            seen.setdefault(r["record_id"], []).append((r["set"], r["human_over_200"]))
    twice = {rid: v for rid, v in seen.items() if len(v) > 1}
    print(f"read twice: {len(twice)}; same verdict {sum(1 for v in twice.values() if len({h for _, h in v}) == 1)}; changed: " +
          "; ".join(f"{rid} {' -> '.join(h for _, h in v)}" for rid, v in twice.items() if len({h for _, h in v}) > 1))
    return 0


def score_set3(a):
    """The reader's export of the third set: the audit stratum (rules A-C) with its bound, pooled with the second set's audit of the
    first rule's exclusions into one bound over every automatic exclusion of the gate; the rule-D passes the reader puts at 200
    or under; and the routed papers' decisions -> set3_decisions.csv (folded into labels_reference.csv by --consolidate). A reader's "cannot tell" is an exclusion as unclear:
    the PDF establishes no count of people at the work unit."""
    from scipy.stats import beta
    from .n_first import load_v2
    up = lambda k, n: 1.0 if k >= n else float(beta.ppf(0.95, k + 1, n - k))
    v2 = load_v2(); N1 = sum(1 for r in v2.values() if r["group"] == "certain_exclude"); N2 = sum(1 for r in v2.values() if r["group"] in ("A", "B", "C"))
    key = load_sample("3")
    lab = json.load(open(a.score_set3)).get("labels", {})
    def human(s):
        h = (s.get("over_200") or "").strip().lower(); u = (s.get("unit") or "").strip()
        if not h: return ""
        if u == "not_applicable": return "not per unit"
        return "cannot tell" if h.startswith("cannot") else "over" if h.startswith("yes") else "not over"
    strata = {"audit_rule": Counter(), "decoy_pass": Counter(), "settle": Counter()}; wrong = []; rows = []
    for rid, k in key.items():
        h = human(lab.get(rid) or {})
        if not h:
            strata[k["stratum"]]["unlabelled"] += 1; continue
        strata[k["stratum"]][h] += 1
        # "cannot tell" after the PDF: no count of people at the work unit could be established, so the paper does not meet the
        # criterion and is excluded as unclear (the reader's decision, 17 Nov 2026)
        decision = {"over": "pass", "not over": "exclude", "not per unit": "exclude", "cannot tell": "exclude (unclear)"}[h]
        if k["stratum"] == "audit_rule" and h == "over":
            wrong.append((rid, k["group"], (lab[rid].get("sizes") or "")[:40], k["gate_n_max_r1"], k["gate_n_max_r2"], k["title"][:50]))
        rows.append({"record_id": rid, "stratum": k["stratum"], "group": k["group"], "human_over_200": h, "human_unit": (lab[rid].get("unit") or ""),
                     "human_sizes": lab[rid].get("sizes", ""), "decision": decision})
    # the second set: the first rule's automatic exclusions the reader put over 200
    k1 = n1 = 0
    f2 = CODERS / "labels_set2.json"
    if f2.exists() and SAMPLE.exists():
        lab2 = json.load(open(f2)).get("labels", {}); gate2 = {rid: r["gate"] for rid, r in load_sample("2").items()}
        for rid, s in lab2.items():
            if gate2.get(rid) == "excluded" and human(s):                    # a "cannot tell" is an exclusion as unclear here too
                n1 += 1; k1 += human(s) == "over"
    n2 = sum(v for h, v in strata["audit_rule"].items() if h != "unlabelled"); k2 = len(wrong)
    print(f"audit of rules A-C: {n2} read, {dict(strata['audit_rule'])}; wrong exclusions {k2} -> share {k2 / n2 if n2 else float('nan'):.3f}, one-sided 95% bound {up(k2, n2) if n2 else float('nan'):.3f}")
    for w in wrong:
        print("   wrong:", w)
    if n1 and n2:
        read = {}
        for no, f in (("1", CODERS / "labels_pilot.json"), ("2", f2)):
            if f.exists():
                read.update({rid: human(x) for rid, x in json.load(open(f)).get("labels", {}).items() if human(x)})
        read.update({rid: human(lab[rid]) for rid, k in key.items() if k["stratum"] == "audit_rule" and rid in lab and human(lab[rid])})
        strata_ = audit_strata(v2, read)
        worst = joint_bound([(Nh, nh, kh) for _, Nh, nh, kh in strata_]); total = sum(Nh for _, Nh, _, _ in strata_)
        print(f"joint bound over the gate's {total} automatic exclusions ({N1} by the first rule, {k1} of {n1} read found over 200; {N2} by rules A-C, {k2} of {n2}), the strata as drawn: "
              f"wrong exclusions at most {math.floor(worst + 1e-9)} ({worst:.2f}), share {worst / total:.3f}")
    print(f"rule-D passes: {dict(strata['decoy_pass'])} (a paper put at 200 or under is a wrong pass; caught at extraction)")
    print(f"routed papers settled: {dict(strata['settle'])}")
    with (SS / "set3_decisions.csv").open("w", newline="") as fh:
        w = csv.DictWriter(fh, fieldnames=list(rows[0].keys())); w.writeheader(); w.writerows(rows)
    print(f"{len(rows)} decisions -> {SS / 'set3_decisions.csv'}")
    return 0


def score(a):
    key = load_sample("1")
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
    ap.add_argument("--consolidate", action="store_true", help="every human read of the gate in one file (labels_reference.csv) with the stratified audit, the pass check, the decisions")
    ap.add_argument("--set3", action="store_true", help="the third set: a random audit of the gate's rule A-C exclusions, rule-D passes mixed in, and the routed papers to settle")
    ap.add_argument("--n-audit", type=int, default=30); ap.add_argument("--score-set3", metavar="LABELS_JSON", help="the reader's export of the third set")
    a = ap.parse_args()
    if a.consolidate:
        return consolidate(a)
    if a.set3:
        return draw_set3(a)
    if a.score_set3:
        return score_set3(a)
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
