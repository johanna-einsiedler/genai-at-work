#!/usr/bin/env python3
"""Gold standard v2: the 150 calibration papers re-derived under t1v3 (criteria 1 and 2 reworded, 5 Nov 2026).

t1v3 only narrows criteria 1 and 2 (AI in use while the measured work is produced, against the same work without
it; the output of a work task or its emulation), so a gold cell can change only where criterion 1 is true today.
For those papers a fact pass (one Gemini call over the whole text, no verdicts) lists the arms and the outcomes,
and three fixed rules flag the cells t1v3 may change:

    F1  no comparison of work with the AI against the same work without it        -> criterion 1
    F2  no outcome measured while the AI is in use                                 -> criterion 1
    F3  no outcome that is a work output measured while the AI is in use          -> criterion 2

The authors decide the flagged papers and, mixed in unmarked, a seeded random draw of the unflagged includes (the
audit of the flags), from the PDF, on a page like the sample-size one. --build writes gold v2: gold v1 with the
authors' cells for the papers they decided.

    python3 -m scripts.screening.gold_v2 --facts --yes            # the fact pass on the candidates
    python3 -m scripts.screening.gold_v2 --page [--audit 15]      # -> calibration/review.html, round 1 of calibration/labels_sample.csv
    python3 -m scripts.screening.gold_v2 --page --bundle DIR      # the same page with its PDFs in DIR/pdfs/, zipped to DIR.zip (no key)
    python3 -m scripts.screening.gold_v2 --build LABELS_JSON --base calibration/labels_reference.csv   # -> calibration/labels_reference.csv

Cached under screening/fulltext/T1/other_criteria/calibration/llm/facts_<model>/<rid>.jsonl (key facts:<prompt hash>).
The rounds so far: review (round 1, 36 papers, two coders), review_round2 (9), review_round3 (3, the authors); the calibration
gold they produced is calibration/labels_reference.csv (gold v2.2). The first round's gold v1 (calibration_gold.csv) is in the history.
"""
import argparse
import csv
import hashlib
import html
import json
import random
import re
import shutil
import sys
from collections import Counter
from concurrent.futures import ThreadPoolExecutor, as_completed
from pathlib import Path

if __package__ in (None, ""):
    sys.path.insert(0, str(Path(__file__).resolve().parents[2]))
    __package__ = "scripts.screening"

from ..extraction.llm import MODEL, Cache, cached_call, client as make_client, cost  # noqa: E402
from ..paths import PDF_DIR, ROOT, TXT_DIR  # noqa: E402
from ..textnorm import norm  # noqa: E402
from .n_sample import CSS  # noqa: E402

T1 = ROOT / "screening" / "fulltext" / "T1"
GOLD = T1 / "calibration_gold.csv"
OUT = ROOT / "screening" / "fulltext" / "T1" / "other_criteria" / "calibration"
SAMPLE = OUT / "labels_sample.csv"                                     # the papers shown in each round, column round
ROUND = {"review": "1", "review_round2": "2", "review_round3": "3"}
CRITS = ["t1_ai_treatment", "t1_work_outcome", "t1_per_person_team", "t1_design"]
MAX_CHARS = 400_000
E = html.escape

SYSTEM = """# Comparisons and outcomes of one paper: facts only

You read the full text of one paper (each page starts with a line `=== PAGE n ===`; n is the page you cite). List
what the paper compares and what it measures. Do not judge whether the paper fits a review or meets any criterion.

- **arms**: every condition, group or period the paper compares, study by study (Study 1, Study 2 … or "main" when
  there is one): a short label, and **ai_use** during the task whose result is measured: "yes" (the people in this arm
  use a generative AI tool, such as an LLM, chatbot, coding assistant, AI agent, image generator, AI scribe or
  machine translation, while doing it), "no" (no generative AI), "before_only" (they used it earlier, for training,
  practice, tutoring or feedback, but not while doing the measured task); with a verbatim quote and its page.
- **ai_vs_none**: "yes" when some study compares work done with the generative AI against the same work done without
  it (an arm without the AI, or the same people before they had it); "no" when in every study all arms use generative
  AI during the measured task, or the AI is used only before it; "unclear".
- **outcomes**: the outcomes the paper estimates the AI's effect on, the main ones first, at most 8: a short name;
  **in_use**: "yes" (in the AI arm, measured on what people produced while they had the AI), "no" (measured
  afterwards, without the AI), "unclear"; **kind**, one of
  work_output (time, quantity, quality, accuracy, errors or creativity of something produced in a task that is paid
  work or is built to emulate it), test_score (grades, exam, knowledge or skill tests), puzzle (reasoning items,
  games or puzzles that stand for no job: cognitive reflection, anagrams, trivia), process (how people worked:
  reliance on the AI, discourse, metacognition, strategies, uptake of the AI's output), perception (attitudes, trust,
  satisfaction, workload, well-being and other self-reports), recipient (health or experience of the people the work
  is for), other; with a verbatim quote (one page, no paraphrase) and its page.
- **note**: one or two sentences on anything unusual (several studies that differ, a design that is hard to place).

Answer as JSON. Nothing from the abstract alone: read the methods, the results and the tables."""
SCHEMA = {"type": "object", "properties": {
    "arms": {"type": "array", "items": {"type": "object", "properties": {
        "study": {"type": "string"}, "label": {"type": "string"}, "ai_use": {"type": "string", "enum": ["yes", "no", "before_only"]},
        "quote": {"type": "string"}, "page": {"type": "integer"}}, "required": ["study", "label", "ai_use", "quote", "page"]}},
    "ai_vs_none": {"type": "string", "enum": ["yes", "no", "unclear"]},
    "outcomes": {"type": "array", "items": {"type": "object", "properties": {
        "study": {"type": "string"}, "name": {"type": "string"}, "in_use": {"type": "string", "enum": ["yes", "no", "unclear"]},
        "kind": {"type": "string", "enum": ["work_output", "test_score", "puzzle", "process", "perception", "recipient", "other"]},
        "quote": {"type": "string"}, "page": {"type": "integer"}}, "required": ["study", "name", "in_use", "kind", "quote", "page"]}},
    "note": {"type": "string"}},
    "required": ["arms", "ai_vs_none", "outcomes", "note"]}
PHASH = hashlib.sha256((SYSTEM + json.dumps(SCHEMA, sort_keys=True)).encode()).hexdigest()[:10]


def gold():
    return {r["record_id"]: r for r in csv.DictReader(GOLD.open())}


def candidates(g):
    """Papers whose gold cells t1v3 can change: criterion 1 true today."""
    return sorted(rid for rid, r in g.items() if r["t1_ai_treatment"] == "true")


def store(model):
    return OUT / "llm" / f"facts_{model}"


def facts(rid, title, client, model):
    p = TXT_DIR / f"{rid}.txt"
    if not p.exists():
        return None
    cache = Cache(store(model) / f"{rid}.jsonl")
    key = f"facts:{PHASH}"
    ans = cached_call(cache, client, key, SYSTEM, f"Title: {title}\n\n{p.read_text(encoding='utf-8', errors='ignore')[:MAX_CHARS]}", SCHEMA, model=model, max_tokens=16000)
    return ans, (cache.get(key) or {}).get("usage") or {}


def cached_facts(rid, model):
    c = Cache(store(model) / f"{rid}.jsonl").get(f"facts:{PHASH}")
    return c["answer"] if c else None


def flags(f):
    out = []
    if f.get("ai_vs_none") != "yes":
        out.append("F1")
    in_use = [o for o in f.get("outcomes") or [] if o.get("in_use") == "yes"]
    if not in_use:
        out.append("F2")
    if not any(o.get("kind") == "work_output" for o in in_use):
        out.append("F3")
    return out


def at_stake(fl, g):
    """The flags that can change a gold cell: F1/F2 on criterion 1 (true today), F3 on criterion 2 when true today."""
    return [x for x in fl if x in ("F1", "F2") or (x == "F3" and g["t1_work_outcome"] == "true")]


def page_norm(rid):
    out = {}
    for blk in (TXT_DIR / f"{rid}.txt").read_text(encoding="utf-8", errors="ignore").split("=== PAGE ")[1:]:
        n, _, body = blk.partition("===")
        try:
            out[int(n.strip())] = norm(body)
        except ValueError:
            pass
    return out


def check(q, page, pages):
    k = norm(q or "")[:80]
    if not k:
        return ""
    return "✓" if k in pages.get(page or 0, "") else "elsewhere" if any(k in t for t in pages.values()) else "not found"


def run_facts(a):
    g = gold(); rids = candidates(g)
    pool = {}
    for l in (ROOT / "data" / "abstracts" / "pool.jsonl").open():
        d = json.loads(l); pool[d["record_id"]] = d
    todo = [r for r in rids if cached_facts(r, a.model) is None]
    print(f"{len(rids)} candidates (criterion 1 true in gold v1), {len(todo)} without facts (prompt {PHASH})")
    if not a.yes:
        print("pass --yes to run"); return 0
    store(a.model).mkdir(parents=True, exist_ok=True)
    client = make_client(); usage = Counter(); missing = []
    with ThreadPoolExecutor(max_workers=a.workers) as ex:
        futs = {ex.submit(facts, rid, (pool.get(rid) or {}).get("title") or g[rid]["title"], client, a.model): rid for rid in todo}
        for i, f in enumerate(as_completed(futs), 1):
            rid = futs[f]
            try:
                r = f.result()
                if r is None:
                    missing.append(rid)
                else:
                    for k in ("input_tokens", "output_tokens"):
                        usage[k] += r[1].get(k) or 0
            except Exception as e:  # noqa: BLE001
                print(f"   {rid}: {str(e)[:120]}", file=sys.stderr)
            print(f"   {i}/{len(todo)} {rid}", flush=True)
    print(f"${cost(usage['input_tokens'], usage['output_tokens'], a.model):.2f}; no text: {missing}")
    summary(a)
    return 0


def summary(a):
    g = gold(); c = Counter(); stake = Counter()
    for rid in candidates(g):
        f = cached_facts(rid, a.model)
        if f is None:
            c["no facts"] += 1; continue
        fl = flags(f); s = at_stake(fl, g[rid])
        c["flagged" if s else "unflagged"] += 1
        for x in s:
            stake[x] += 1
    print("candidates:", dict(c), "| flags at stake:", dict(stake))


def criteria_text(with_c4=False):
    t = (ROOT / "screening" / "criteria.md").read_text(encoding="utf-8")
    s = t.index("1. **AI as the treatment.**"); e = t.index("3. **Measured per person, team or firm.**")
    items = re.split(r"\n(?=2\. \*\*)", t[s:e].strip())
    if with_c4:
        items.append(t[t.index("4. **An experimental or quasi-experimental design**"):t.index("5. **Sample size.**")].strip())
    out = []
    for item in items:
        body = re.sub(r"\s*\n\s*", " ", item)
        body = E(body)
        body = re.sub(r"\*\*(.+?)\*\*", r"<b>\1</b>", body)
        out.append(f"<p>{body}</p>")
    return "".join(out)


JS = """
function key(){return 'gold_v2:NAME:'+(document.querySelector('#coder').value||'anon')}
let st={};
function load(){try{st=JSON.parse(localStorage.getItem(key())||'{}')}catch(e){st={}} document.querySelectorAll('.paper').forEach(p=>{const s=st[p.dataset.rid]||{};p.querySelectorAll('[name]').forEach(el=>{el.value=s[el.name]||''});p.classList.toggle('done',!!(s.c1&&s.c2))});prog()}
function save(p){const s={};p.querySelectorAll('[name]').forEach(el=>{s[el.name]=el.value});s.ts=new Date().toISOString();st[p.dataset.rid]=s;try{localStorage.setItem(key(),JSON.stringify(st))}catch(e){}p.classList.toggle('done',!!(s.c1&&s.c2));prog()}
function prog(){const n=document.querySelectorAll('.paper').length,d=document.querySelectorAll('.paper.done').length;document.querySelector('#prog').textContent=d+' of '+n+' decided'}
function dl(name,text,type){const a=document.createElement('a');a.href=URL.createObjectURL(new Blob([text],{type}));a.download=name;a.click()}
function exportJson(){dl('gold_v2_NAME_'+(document.querySelector('#coder').value||'anon')+'.json',JSON.stringify({coder:document.querySelector('#coder').value,labels:st},null,1),'application/json')}
document.querySelectorAll('.paper').forEach(p=>p.querySelectorAll('[name]').forEach(el=>el.addEventListener('input',()=>save(p))));
document.querySelector('#coder').addEventListener('change',load); load();
"""


def page(a):
    g = gold(); rng = random.Random(a.seed)
    flagged, clean, audit = [], [], []
    if a.ids:                                                # a later round: the papers listed, criteria 1, 2 and 4
        items = [(rid, [], "round") for rid in Path(a.ids).read_text().split() if rid in g]
    else:
        for rid in candidates(g):
            f = cached_facts(rid, a.model)
            if f is None:
                continue
            s = at_stake(flags(f), g[rid])
            if s:
                flagged.append((rid, s))
            elif g[rid]["t1_work_outcome"] == "true":
                clean.append((rid, []))
        audit = rng.sample(clean, min(a.audit, len(clean)))
        items = [(rid, s, "flagged") for rid, s in flagged] + [(rid, s, "audit") for rid, s in audit]
    rng.shuffle(items)
    with_c4 = bool(a.ids)
    out = [f"<!doctype html><meta charset='utf-8'><title>Gold v2 review</title><style>{CSS}"
           "table{border-collapse:collapse;width:100%;font-size:13.5px;margin:6px 0}td,th{border-bottom:1px solid #eee;padding:4px 6px;text-align:left;vertical-align:top}th{color:#777;font-weight:500}.q{color:#444}.chk{color:#999;font-size:12px}</style>",
           f"<h1>Gold v2: criteria 1{', 2 and 4' if with_c4 else ' and 2'} under t1v3</h1>",
           f"<p class='muted'>{len(items)} calibration papers. For each, decide criteria 1{', 2 and 4' if with_c4 else ' and 2'} as t1v3 words them, from the PDF. "
           "Where a table is shown it is a model's listing of the paper's arms and outcomes (no verdicts), each with its quote and page, "
           "checked against the text (✓ on the cited page); use it to find your way in the paper, not as the answer.</p>",
           f"<div class='rule'>{criteria_text(with_c4)}</div>",
           "<div class='top'><label>Coder <input id='coder' placeholder='name' style='font:inherit;padding:3px 6px'></label><span id='prog' class='muted'></span>"
           "<button onclick='exportJson()'>Export JSON</button><span class='muted'>Saved in this browser as you go; export when done.</span></div>"]
    keyrows = []
    href = (lambda rid: f"pdfs/{rid}.pdf") if a.bundle else (lambda rid: f"file://{PDF_DIR / (rid + '.pdf')}")
    for i, (rid, s, grp) in enumerate(items, 1):
        f = cached_facts(rid, a.model) or {}; pages = page_norm(rid)
        out.append(f"<div class='paper' data-rid='{E(rid)}'><h2>{i}. {E(g[rid]['title'])}</h2>"
                   f"<div class='muted'>{E(rid)} · <a href='{E(href(rid))}'>open the PDF</a></div>")
        if not f:
            out.append("<div class='muted'>No listing for this paper; decide from the PDF.</div>")
        out.append("<table><tr><th>study</th><th>arm</th><th>AI during the measured task</th><th>quote</th></tr>")
        for r in f.get("arms") or []:
            out.append(f"<tr><td>{E(r.get('study', ''))}</td><td>{E(r.get('label', ''))}</td><td>{E(r.get('ai_use', ''))}</td>"
                       f"<td class='q'>{E(r.get('quote', ''))} <span class='chk'>p.{r.get('page')} {check(r.get('quote'), r.get('page'), pages)}</span></td></tr>")
        out.append("</table><table><tr><th>study</th><th>outcome</th><th>with the AI in use</th><th>kind</th><th>quote</th></tr>")
        for o in f.get("outcomes") or []:
            out.append(f"<tr><td>{E(o.get('study', ''))}</td><td>{E(o.get('name', ''))}</td><td>{E(o.get('in_use', ''))}</td><td>{E(o.get('kind', ''))}</td>"
                       f"<td class='q'>{E(o.get('quote', ''))} <span class='chk'>p.{o.get('page')} {check(o.get('quote'), o.get('page'), pages)}</span></td></tr>")
        out.append("</table>")
        if f.get("note"):
            out.append(f"<div class='muted'>{E(f['note'])}</div>")
        out.append("<form onsubmit='return false'>"
                   "<label>1. AI as the treatment (t1v3)<select name='c1'><option value=''></option><option>true</option><option>false</option><option>unclear</option></select></label>"
                   "<label>2. A work outcome (t1v3)<select name='c2'><option value=''></option><option>true</option><option>false</option><option>unclear</option></select></label>"
                   + ("<label>4. An experimental or quasi-experimental design<select name='c4'><option value=''></option><option>true</option><option>false</option><option>unclear</option></select></label>" if with_c4 else "")
                   + "<label class='wide'>note<input name='note' placeholder='why, when it is not obvious'></label></form></div>")
        keyrows.append({"record_id": rid, "group": grp, "flags": "|".join(s), "v1_c1": g[rid]["t1_ai_treatment"], "v1_c2": g[rid]["t1_work_outcome"], "v1_verdict": g[rid]["verdict"],
                        "v1_c4": g[rid]["t1_design"], "ai_vs_none": f.get("ai_vs_none"), "n_outcomes": len(f.get("outcomes") or []), "title": g[rid]["title"][:140]})
    out.append(f"<script>{JS.replace('NAME', a.name)}</script>")
    if a.bundle:                                           # for a second coder: the page and its PDFs, never the key
        dest = Path(a.bundle); (dest / "pdfs").mkdir(parents=True, exist_ok=True)
        (dest / "review.html").write_text("\n".join(out), encoding="utf-8")
        for rid, _, _ in items:
            shutil.copy2(PDF_DIR / f"{rid}.pdf", dest / "pdfs" / f"{rid}.pdf")
        z = shutil.make_archive(str(dest), "zip", dest.parent, dest.name)
        print(f"{len(items)} papers -> {dest / 'review.html'} with {len(items)} PDFs; zipped -> {z}")
        return 0
    OUT.mkdir(parents=True, exist_ok=True)
    (OUT / f"{a.name}.html").write_text("\n".join(out), encoding="utf-8")
    no = ROUND.setdefault(a.name, str(len(ROUND) + 1))
    old = [r for r in csv.DictReader(SAMPLE.open()) if r["round"] != no] if SAMPLE.exists() else []
    rows = old + [{"record_id": r["record_id"], "round": no, **r} for r in keyrows]
    cols = []
    for r in rows:
        cols += [k for k in r if k not in cols]
    with SAMPLE.open("w", newline="") as fh:
        w = csv.DictWriter(fh, fieldnames=cols, restval=""); w.writeheader(); w.writerows(rows)
    print(f"{len(items)} papers ({len(flagged)} flagged, {len(audit)} audit of {len(clean)} unflagged includes) -> {OUT / (a.name + '.html')}; key -> {SAMPLE} (round {no})")
    print("flags at stake:", Counter(x for _, s in flagged for x in s))
    return 0


def verdict(cells, crits=CRITS):
    v = [cells[c] for c in crits]
    return "exclude" if "false" in v else "include" if all(x == "true" for x in v) else "open"


def build(a):
    g = {r["record_id"]: r for r in csv.DictReader(Path(a.base).open())} if a.base else gold()   # --base: build on an earlier round's gold
    lab = json.load(open(a.build)).get("labels", {})
    key = {r["record_id"]: r for r in csv.DictReader(SAMPLE.open()) if r["round"] == ROUND.get(a.name)}
    rows, changed = [], Counter()
    for rid, r in g.items():
        r = dict(r); s = lab.get(rid) or {}
        r.setdefault("v2_source", "v1")
        if rid in key and any(s.get(k) for k in ("c1", "c2", "c4")):      # a coder who finds criterion 1 false may leave the rest blank
            for c, k in (("t1_ai_treatment", "c1"), ("t1_work_outcome", "c2"), ("t1_design", "c4")):
                if not s.get(k):
                    continue
                new = "" if s[k] == "unclear" else s[k]
                if new != r[c]:
                    changed[c] += 1
                r[c] = new
            r["v2_source"] = f"authors:{a.name}"; r["v2_note"] = s.get("note", "")
        r["verdict_v2"] = verdict(r); r["verdict_v2_124"] = verdict(r, ["t1_ai_treatment", "t1_work_outcome", "t1_design"])
        rows.append(r)
    with (OUT / a.out).open("w", newline="") as fh:
        cols = list(rows[0]) + [c for c in ("v2_note",) if c not in rows[0]]
        w = csv.DictWriter(fh, fieldnames=cols); w.writeheader(); w.writerows(rows)
    print(f"decided: {sum(r['v2_source'] == f'authors:{a.name}' or (a.name == 'review' and r['v2_source'] == 'authors') for r in rows)} of {len(key)} on the page; cells changed: {dict(changed)}")
    print("verdict v1 -> v2:", Counter((r["verdict"], r["verdict_v2"]) for r in rows if r["verdict"] != r["verdict_v2"]))
    print(f"-> {OUT / a.out}")
    return 0


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--facts", action="store_true"); ap.add_argument("--page", action="store_true"); ap.add_argument("--build", metavar="LABELS_JSON")
    ap.add_argument("--summary", action="store_true"); ap.add_argument("--yes", action="store_true")
    ap.add_argument("--audit", type=int, default=15); ap.add_argument("--seed", type=int, default=20261105)
    ap.add_argument("--bundle", metavar="DIR", help="with --page: write the page with relative PDF links and its PDFs to DIR, and DIR.zip")
    ap.add_argument("--ids", metavar="FILE", help="with --page: these papers instead of the flagged + audit draw (a later round; criteria 1, 2 and 4)")
    ap.add_argument("--name", default="review", help="the round: file stem of its page, and its rows in labels_sample.csv (review, review_round2, ...)")
    ap.add_argument("--base", metavar="CSV", help="with --build: the gold to build on (default calibration_gold.csv, v1)")
    ap.add_argument("--out", default="labels_reference.csv", help="with --build: the file written under calibration/")
    ap.add_argument("--workers", type=int, default=4); ap.add_argument("--model", default=MODEL)
    a = ap.parse_args()
    if a.facts:
        return run_facts(a)
    if a.summary:
        return summary(a)
    if a.page:
        return page(a)
    if a.build:
        return build(a)
    ap.print_help()


if __name__ == "__main__":
    sys.exit(main())
