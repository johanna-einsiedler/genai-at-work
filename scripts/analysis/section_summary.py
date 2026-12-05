#!/usr/bin/env python3
"""Section overviews: one model-written paragraph per section of the analysis page, versioned by release, every number
and citation checked in code, the change from the previous release recorded sentence by sentence.

    python3 -m scripts.analysis.section_summary --dump [--release R]              # the figures' paragraphs and numbers
    python3 -m scripts.analysis.section_summary --write [--release R] [--previous R0] [--yes]
    python3 -m scripts.analysis.section_summary --bundle [--release R]            # -> dashboard/data/<R>/synthesis.json
    python3 -m scripts.analysis.section_summary --show SECTION [--release R] [--previous R0]   # the input, no call
    python3 -m scripts.analysis.section_summary --report

--dump opens dashboard/analysis.html?release=R headless (Playwright over a local http.server), walks the figure switches
(every outcome of the direction chart, the three subgroup tabs) and reads window.__sections: the paragraph each figure
prints and the numbers it drew, registered by findings() in dashboard/js/charts/shared.js. The text the model later
reads is therefore the figure's own, computed by the same code, in the page's default view (headline estimates, no
filter). Written to labeling/synthesis/_sections/<R>.json.

--write makes one call per section (covered, effects, subgroups). The model sees (1) the figures' paragraphs, (2) their
numbers as JSON, (3) the summary of every study in the section (labeling/split/<rid>/summary.json, written from the
record by study_summary.py), and (4) the previous release's overview with what changed in the inputs since (studies
added or removed, figure paragraphs that changed). It answers with sentences, each citing the ids it rests on (a figure
key, a study id, an estimate id as study:estimate) and listing its numbers, and, given a previous version, a change
block: each new sentence aligned to the old one it replaces and labelled unchanged / strengthened / weakened / reversed
/ new, with the two numbers. In code: every number of every sentence must be in the inputs (equal, or equal once
rounded to the sentence's precision), every sentence cites at least one id, every id is in scope, every change points at
real sentences and quotes their numbers. A failing draft is asked for once more with the failures listed; a second
failure falls back to the figures' own paragraphs. Written to labeling/synthesis/<section>/<R>.json with the input
hash; calls cached under labeling/llm/section_summary_<hash>_<model>/ (about $0.10 to $0.20 a section).

--bundle copies the current records, with the previous version's text, to dashboard/data/<R>/synthesis.json, which
js/synthesis.js renders under each section's lead (24 Nov 2026).
"""

import argparse
import hashlib
import json
import re
import socket
import subprocess
import sys
import time
from pathlib import Path

if __package__ in (None, ""):
    sys.path.insert(0, str(Path(__file__).resolve().parents[2]))
    __package__ = "scripts.analysis"

from ..extraction.claims import numbers_in  # noqa: E402
from ..extraction.llm import MODEL, Cache, cached_call, client as make_client, cost  # noqa: E402
from ..paths import ROOT  # noqa: E402

DASH = ROOT / "dashboard"
SYN = ROOT / "labeling" / "synthesis"
SPLIT = ROOT / "labeling" / "split"
STORE = ROOT / "labeling" / "llm"
# every numbered section of the page has its three points since 3 Dec 2026 (the user); a figure belongs to the section its key
# starts with, except the over-time figure, which is registered under the effects and stands in a section of its own
SECTIONS = {"covered": "The corpus", "effects": "Effects on performance", "overtime": "Effects over time", "subgroups": "Who benefits",      # in the page's order (over time third, after the effects, since 3 Dec 2026)
            "expertise": "Expertise", "complexity": "Task complexity"}                                                     # expertise before task complexity since 3 Dec 2026
SECTION_KEYS = {"overtime": lambda k: k.startswith("effects.over_time"), "effects": lambda k: k.startswith("effects.") and not k.startswith("effects.over_time")}
N_POINTS = 3
LABELS = ("unchanged", "strengthened", "weakened", "reversed", "new")
RID = re.compile(r"^(?:[0-9a-f]{12}|nd[0-9a-f]{10})$")              # a paper of the widened search has an id that starts with nd
EST = re.compile(r"^(?:[0-9a-f]{12}|nd[0-9a-f]{10}):.+$")
COUNTS = {"one", "two", "three", "four", "five", "six", "seven", "eight", "nine", "ten", "eleven", "twelve"}
MODEL_NAME = re.compile(r"\b[A-Za-z]+[-‑]\d[\w.]*")      # GPT-4, Claude-3.5: a name, not a quantity
GATE_KEY = "gate:ack:937b7aab297a"                       # the password curtain's session acknowledgement (js/gate.js)

# The first version of this prompt (24 Nov to 2 Dec 2026) asked for a paragraph of four to eight sentences; its outputs are the
# records under labeling/synthesis/<section>/ that carry another prompt_hash. Since 3 Dec 2026 (the user) a section opens with three
# points instead (prompt b21d98b360). Later that day (the user): a section that opens with a figure of counts by direction says
# those counts first, since the points stand right above that figure; the sections written under b21d98b360 keep their text
# until the next release.
PROMPT = """# Three points on one section of a living review's evidence page

You write the three points that open one section of the analysis page of a living systematic review of experiments on
generative AI at work. You are given (1) the paragraph each figure of the section prints, computed in code from the
released data, with the figure's key in brackets; (2) the numbers each figure draws, as JSON; (3) a summary of every
study in the section, written from its extracted record, with the study's id; and (4) where there is one, the previous
release's text for the section and what changed in the inputs since.

Write `sentences`: exactly three statements, the three things a reader should take from this section, the most
important first. Each is one sentence of at most 40 words that can be read on its own, for a reader who has not seen
the figures: what the evidence shows, with its number and how many studies it rests on; then where it is uneven or what
to read with care. The present tense for what the evidence shows, the past tense for what a study did.

Who reads it (the user, 4 Dec 2026): people who decide or write about policy and work, such as officials, managers and
journalists. They are not statisticians and have not read the methods. Write each point so that such a reader could
repeat it to someone else.
- Say what happened to people and their work: "people working with AI finished faster in 51 of the 79 studies that
  tested it", not "the AI arm shows a positive effect on time saved".
- No statistical term and no term of this project. Not: arm, headline estimate, unit, specification, estimate (as a
  noun for a result), pooled, three-level model, PET-PEESE, interval excludes zero, significant at p < 0.05, Hedges' g,
  percent scale, floor. Say instead: "people working with AI" and "people working without it"; "on average across the
  studies"; "clearly better" or "clearly worse" where the inputs say significantly better or worse, and "no clear
  difference" where they say no clear or mixed effect; "the plausible range" for an interval; "once the tendency of
  small studies to report larger effects is allowed for" for a correction for small-study effects.
- One idea in a sentence and at most four numbers; leave the less important numbers out rather than list them.
- A number of studies stands beside the one result it belongs to. A result given without its number of studies must
  not read as resting on another result's studies: give each result its own number of studies, or give fewer results.
- Leave out a number that needs a method to explain it (a ratio of two effects, a standardised difference, a
  correlation, a standard error); say the same thing with a count of studies or comparisons.
- "Sample" is "the people studied" or "groups of"; "median" is "the typical study (the median)" the first time in a
  section and "typical" after that.
- A caution is said in plain words and gives its reason: "these studies differ in tasks and participants, so the gap
  may not come from expertise".

Rules
- Every number is copied from the inputs as given there, with its unit (a percent stays a percent; "16 studies" is a
  number too). Never compute, convert, combine or re-round a number; leave it out rather than derive it.
- Every statement names what it rests on in `cites`: figure keys (such as effects.percent), study ids (12 characters) or
  estimate ids (study id, a colon, the estimate's id), exactly as they appear in the inputs. A statement that rests on
  nothing is not written. A statement of a figure's number cites that figure; one about a study cites the study.
- `numbers`: the numbers the statement states, as written in it.
- Nothing from outside the inputs: no literature, mechanisms, policy or judgement of the papers' quality.
- Where the section's first figure counts studies or comparisons by the direction of the effect (significantly better,
  significantly worse, no clear effect), the first statement gives those counts for the outcome the figure opens on
  (marked in the inputs), with the number of studies that report a test. Where the section has a pooled or median effect, the next statement gives it (the first, when the section has
  no such counts). Do not list studies; name a study only where its result stands alone.
- With a previous version given, fill `changes`: for every new statement, the number of the previous sentence it replaces
  (0 when none) and a label — unchanged (same claim, same numbers), strengthened (same direction; a larger effect, more
  studies or a narrower interval), weakened (same direction; a smaller effect, fewer studies or a wider interval),
  reversed (the direction or the significance changed) or new — with the numbers compared in `previous_numbers` and
  `current_numbers` (as written in the two sentences) and a `note` of one clause. In `dropped`, every previous sentence
  no new statement replaces, with why. Without a previous version, `changes` and `dropped` are empty.
"""

STR_LIST = {"type": "array", "items": {"type": "string"}}
SCHEMA = {"type": "object", "properties": {
    "sentences": {"type": "array", "items": {"type": "object", "properties": {
        "text": {"type": "string"}, "cites": STR_LIST, "numbers": STR_LIST}, "required": ["text", "cites", "numbers"]}},
    "changes": {"type": "array", "items": {"type": "object", "properties": {
        "sentence": {"type": "integer"}, "previous_sentence": {"type": "integer"}, "label": {"type": "string", "enum": list(LABELS)},
        "previous_numbers": STR_LIST, "current_numbers": STR_LIST, "note": {"type": "string"}},
        "required": ["sentence", "previous_sentence", "label", "previous_numbers", "current_numbers", "note"]}},
    "dropped": {"type": "array", "items": {"type": "object", "properties": {
        "previous_sentence": {"type": "integer"}, "why": {"type": "string"}}, "required": ["previous_sentence", "why"]}}},
    "required": ["sentences", "changes", "dropped"]}


def prompt_hash():
    return hashlib.sha256(json.dumps([PROMPT, SCHEMA, MODEL], sort_keys=True).encode()).hexdigest()[:10]


def current_release():
    return json.loads((DASH / "data" / "config.json").read_text())["release"]


def release_info(rel):
    r = json.loads((DASH / "data" / rel / "release.json").read_text(encoding="utf-8"))
    return {"release": rel, "date": ((r.get("release") or {}).get("created_at") or "")[:10], "n_papers": r.get("n_papers")}


# ------------------------------------------------------------------------------------------------------------ dump

def free_port():
    with socket.socket() as s:
        s.bind(("127.0.0.1", 0))
        return s.getsockname()[1]


def dump(rel):
    """The page's registry for one release: {key: {key, text, anchor, data}}, every figure switch walked."""
    from playwright.sync_api import sync_playwright
    port = free_port()
    srv = subprocess.Popen([sys.executable, "-m", "http.server", str(port), "--bind", "127.0.0.1", "-d", str(DASH)],
                           stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)
    errors = []
    try:
        time.sleep(0.8)
        with sync_playwright() as p:
            b = p.chromium.launch()
            pg = b.new_page(viewport={"width": 1280, "height": 900})
            pg.add_init_script(f"try{{sessionStorage.setItem('{GATE_KEY}','ok')}}catch(e){{}}")
            pg.on("pageerror", lambda e: errors.append(str(e)))
            # console errors other than a missing optional file (synthesis.json before the first bundle, a sidecar an older release lacks)
            pg.on("console", lambda m: errors.append(m.text) if m.type == "error" and "Failed to load resource" not in m.text else None)
            pg.goto(f"http://127.0.0.1:{port}/analysis.html?release={rel}")
            try:
                pg.wait_for_function("window.__sections && window.__sections['effects.pooled'] && window.__sections['subgroups.skill']", timeout=120_000)
            except Exception as e:                                   # noqa: BLE001
                have = pg.evaluate("Object.keys(window.__sections || {})")
                raise SystemExit(f"the page did not register every figure within the time: {e}\n  registered: {have}\n  status: {pg.inner_text('#status')[:200]}"
                                 + ("\n  errors:\n  " + "\n  ".join(errors[:10]) if errors else "")) from None
            pg.evaluate("window.__unfoldAll && window.__unfoldAll()")   # the page folds its later sections (js/fold.js, 5 Dec 2026)
            # the outcome the direction chart opens on: what a reader sees under the section's three points
            opens = pg.evaluate("(document.querySelector('#fx-radial button[data-kind].on') || {dataset: {}}).dataset.kind || null")
            # every outcome of the direction chart (each click redraws the page; the registry keeps every key)
            n = pg.locator("#fx-radial button[data-kind]").count()
            for i in range(n):
                pg.locator("#fx-radial button[data-kind]").nth(i).click()
                pg.wait_for_timeout(400)
            if n:
                pg.locator("#fx-radial button[data-kind]").nth(0).click()
                pg.wait_for_timeout(400)
            for tab in ("occupation", "other", "skill"):
                pg.locator(f"#sub button[data-tab='{tab}']").click()
                pg.wait_for_timeout(400)
            sections = pg.evaluate("window.__sections")
            status = pg.inner_text("#status")
            counts = pg.inner_text("#counts")
            b.close()
    finally:
        srv.terminate()
    if errors:
        raise SystemExit("the page reported errors:\n  " + "\n  ".join(errors[:10]))
    out = {**release_info(rel), "dumped_at": time.strftime("%Y-%m-%dT%H:%M:%S"), "status_line": " ".join(status.split()),
           "counts_line": " ".join(counts.split()), "opens_on": f"effects.direction.{opens}" if opens else None,
           "sections": dict(sorted(sections.items()))}
    path = SYN / "_sections" / f"{rel}.json"
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(json.dumps(out, indent=1, ensure_ascii=False), encoding="utf-8")
    print(f"{len(sections)} figures registered for {rel}: {', '.join(sorted(sections))}\n-> {path.relative_to(ROOT)}")
    return out


def load_dump(rel):
    p = SYN / "_sections" / f"{rel}.json"
    if not p.exists():
        raise SystemExit(f"no dump for {rel}: run --dump --release {rel} first")
    return json.loads(p.read_text(encoding="utf-8"))


# ----------------------------------------------------------------------------------------------------------- input

def keys_of(section, dumped):
    belongs = SECTION_KEYS.get(section, lambda k: k.split(".")[0] == section)
    keys = [k for k in dumped["sections"] if belongs(k)]
    first = dumped.get("opens_on")                                      # the outcome the direction figure opens on leads the list
    return ([first] if first in keys else []) + [k for k in keys if k != first]


def ids_in(data):
    """(study ids, estimate ids, study names by id) found anywhere in a figure's data."""
    rids, ests, names = set(), set(), {}

    def walk(x):
        if isinstance(x, dict):
            rid = x.get("rid")
            if isinstance(rid, str) and RID.match(rid):
                rids.add(rid)
                if isinstance(x.get("study"), str):
                    names[rid] = x["study"]
            for r in x.get("rids") or []:
                if isinstance(r, str) and RID.match(r):
                    rids.add(r)
            i = x.get("id")
            if isinstance(i, str) and EST.match(i):
                ests.add(i)
            for v in x.values():
                walk(v)
        elif isinstance(x, list):
            for v in x:
                walk(v)
    walk(data)
    return rids, ests, names


def study_names(rel, rids, names):
    """A short reference for every study id: from the figures' rows, else from the release's sidecar."""
    sidecar = {}
    p = DASH / "data" / rel / "studies.json"
    if p.exists():
        sidecar = (json.loads(p.read_text(encoding="utf-8")).get("studies") or {})
    out = {}
    for rid in rids:
        if rid in names:
            out[rid] = names[rid]
            continue
        s = sidecar.get(rid) or {}
        au = s.get("authors") or []
        last = lambda a: str(a).split(",")[0].split()[-1] if str(a).strip() else "?"
        name = (f"{last(au[0])} et al." if len(au) > 2 else " and ".join(last(a) for a in au)) if au else (s.get("title") or rid)[:50]
        out[rid] = f"{name} ({s.get('year')})" if s.get("year") else name
    return out


def summaries(rids):
    """{rid: (summary text, status)} for the studies with a written summary.json."""
    out = {}
    for rid in rids:
        p = SPLIT / rid / "summary.json"
        if p.exists():
            o = json.loads(p.read_text(encoding="utf-8"))
            if o.get("summary"):
                out[rid] = (o["summary"], o.get("status"))
    return out


def previous_record(section, rel, prev=None):
    """The previous version of a section's overview: --previous, else the latest written for another release."""
    folder = SYN / section
    if prev:
        p = folder / f"{prev}.json"
        return json.loads(p.read_text(encoding="utf-8")) if p.exists() else None
    cands = [json.loads(p.read_text(encoding="utf-8")) for p in folder.glob("*.json") if p.stem != rel] if folder.exists() else []
    cands = [c for c in cands if c.get("date") and c["date"] <= release_info(rel)["date"]]
    return max(cands, key=lambda c: (c["date"], c.get("written_at") or "")) if cands else None


def input_diff(section, dumped, prev_rec, names):
    """What changed in the inputs since the previous version: studies added or removed, figure paragraphs that changed."""
    if not prev_rec:
        return None
    now_rids = set(); [now_rids.update(ids_in(dumped["sections"][k].get("data"))[0]) for k in keys_of(section, dumped)]
    then_rids = set(prev_rec.get("rids") or [])
    then_figs = prev_rec.get("figures") or {}
    now_figs = {k: dumped["sections"][k]["text"] for k in keys_of(section, dumped)}
    then_names = prev_rec.get("study_names") or {}
    return {"previous_release": prev_rec["release"], "previous_date": prev_rec.get("date"),
            "studies_added": [{"rid": r, "study": names.get(r, r)} for r in sorted(now_rids - then_rids)],
            "studies_removed": [{"rid": r, "study": then_names.get(r, r)} for r in sorted(then_rids - now_rids)],
            "figures_changed": [k for k in now_figs if k in then_figs and then_figs[k].get("text") != now_figs[k]],
            "figures_new": [k for k in now_figs if k not in then_figs], "figures_gone": [k for k in then_figs if k not in now_figs]}


def section_input(section, dumped, prev_rec=None):
    """(the text the model sees, the ids in scope, the study ids with a summary, the study names, the input diff)."""
    keys = keys_of(section, dumped)
    if not keys:
        raise SystemExit(f"no figure registered for section {section!r} in the dump")
    rids, ests, names = set(), set(), {}
    for k in keys:
        r, e, n = ids_in(dumped["sections"][k].get("data"))
        rids |= r; ests |= e; names.update(n)
    names = study_names(dumped["release"], rids, names)
    sums = summaries(rids)
    diff = input_diff(section, dumped, prev_rec, names)
    out = [f"# {SECTIONS[section]} — release {dumped['release']} ({dumped['date']}), {dumped.get('n_papers')} papers", "",
           f"The page's default view: {dumped.get('counts_line', '')}", "",
           "## 1. The figures' paragraphs (the figure's key in brackets)"]
    for k in keys:
        out.append(f"[{k}]{' (the outcome this figure opens on)' if k == dumped.get('opens_on') else ''} {dumped['sections'][k]['text']}")
    out += ["", "## 2. The figures' numbers (JSON; the key in brackets; pct = percent change against the reference arm, positive = the AI arm did better; lo, hi = 95% interval)"]
    for k in keys:
        out.append(f"### [{k}]")
        out.append(json.dumps(dumped["sections"][k].get("data"), ensure_ascii=False, separators=(",", ":")))
    out += ["", f"## 3. The studies in this section ({len(rids)}; [id] reference — summary from the extracted record)"]
    for rid in sorted(rids, key=lambda r: names.get(r, r)):
        s = sums.get(rid)
        line = f"[{rid}] {names.get(rid, rid)}"
        if s:
            line += f" — {s[0]}" + (" (a number in this summary did not match the record; quote it with care)" if s[1] == "check" else "")
        else:
            line += " — (no summary written; the figures' rows above are all that is known of it here)"
        out.append(line)
    if prev_rec and prev_rec.get("sentences"):
        out += ["", f"## 4. The previous version of this overview — release {prev_rec['release']} ({prev_rec.get('date')})"]
        for i, s in enumerate(prev_rec["sentences"], 1):
            out.append(f"({i}) {s['text']} [{', '.join(s.get('cites') or [])}]")
        out += ["", f"### What changed in the inputs since release {prev_rec['release']}"]
        out.append("- Studies added to this section: " + (", ".join(f"{x['study']} [{x['rid']}]" for x in diff["studies_added"]) or "none"))
        out.append("- Studies removed: " + (", ".join(f"{x['study']} [{x['rid']}]" for x in diff["studies_removed"]) or "none"))
        if diff["figures_changed"]:
            out.append("- Figure paragraphs that changed (the previous text follows; the current one is in section 1):")
            for k in diff["figures_changed"]:
                out.append(f"  [{k}] was: {prev_rec['figures'][k]['text']}")
        else:
            out.append("- No figure paragraph changed.")
        if diff["figures_new"]:
            out.append("- Figures new in this release: " + ", ".join(diff["figures_new"]))
    else:
        out += ["", "## 4. No previous version of this overview exists: `changes` and `dropped` stay empty."]
    scope = set(keys) | rids | ests
    return "\n".join(out), scope, set(sums), names, diff


# ---------------------------------------------------------------------------------------------------------- checks

def found_in(v, d, pool):
    return any(abs(x - v) < 1e-9 or abs(round(x, d) - v) < 1e-9 for x in pool)


def nums_of(text):
    return [(tok, v, d) for tok, v, d in numbers_in(MODEL_NAME.sub("", text or "")) if tok.lower() not in COUNTS]


def check(ans, input_text, scope, prev_sentences):
    """Returns (sentences, changes, dropped, fails): every number in the inputs, every sentence cited within scope, every
    change pointing at real sentences and quoting their numbers."""
    seen = {v for _, v, _ in numbers_in(input_text.split("\n## 4. ")[0], years=True)}     # sections 1 to 3: the figures and the study summaries
    fails, sents = [], []
    for k, s in enumerate(ans.get("sentences") or [], 1):
        text = (s.get("text") or "").strip()
        cites = [c.strip().strip("`[]") for c in s.get("cites") or [] if c and c.strip()]
        bad = [c for c in cites if c not in scope]
        if not cites:
            fails.append(f"sentence {k} cites nothing")
        elif bad:
            fails.append(f"sentence {k} cites ids that are not in the inputs: {', '.join(bad)}")
        nums = []
        for tok, v, d in nums_of(text):
            ok = found_in(v, d, seen)
            nums.append({"number": tok, "ok": ok})
            if not ok:
                fails.append(f"sentence {k}: the number {tok} is not in the inputs")
        sents.append({"text": text, "cites": cites, "numbers": nums})
    if not sents:
        fails.append("no sentences")
    elif len(sents) != N_POINTS:
        fails.append(f"{len(sents)} statements: write exactly {N_POINTS}")
    changes, dropped = [], []
    if prev_sentences:
        by_s = {}
        for c in ans.get("changes") or []:
            k, p = c.get("sentence"), c.get("previous_sentence") or 0
            if not isinstance(k, int) or not 1 <= k <= len(sents):
                fails.append(f"a change points at sentence {k}, which does not exist"); continue
            if not isinstance(p, int) or not 0 <= p <= len(prev_sentences):
                fails.append(f"a change points at previous sentence {p}, which does not exist"); continue
            if c.get("label") not in LABELS:
                fails.append(f"change of sentence {k}: label {c.get('label')!r}"); continue
            if p == 0 and c["label"] != "new":
                fails.append(f"change of sentence {k}: no previous sentence, so the label must be new"); continue
            cur_pool = {v for _, v, _ in numbers_in(sents[k - 1]["text"], years=True)}
            prev_pool = {v for _, v, _ in numbers_in(prev_sentences[p - 1], years=True)} if p else set()
            for tok in c.get("current_numbers") or []:
                if not all(found_in(v, d, cur_pool) for _, v, d in numbers_in(tok, years=True)):
                    fails.append(f"change of sentence {k}: {tok} is not in that sentence")
            for tok in c.get("previous_numbers") or []:
                if not all(found_in(v, d, prev_pool) for _, v, d in numbers_in(tok, years=True)):
                    fails.append(f"change of sentence {k}: {tok} is not in previous sentence {p}")
            by_s[k] = {"sentence": k, "previous_sentence": p, "label": c["label"], "previous_numbers": c.get("previous_numbers") or [],
                       "current_numbers": c.get("current_numbers") or [], "note": (c.get("note") or "").strip()}
        for k in range(1, len(sents) + 1):
            changes.append(by_s.get(k) or {"sentence": k, "previous_sentence": 0, "label": "new", "previous_numbers": [], "current_numbers": [], "note": "not aligned by the model"})
        used = {c["previous_sentence"] for c in changes if c["previous_sentence"]}
        for d in ans.get("dropped") or []:
            p = d.get("previous_sentence")
            if isinstance(p, int) and 1 <= p <= len(prev_sentences) and p not in used:
                dropped.append({"previous_sentence": p, "why": (d.get("why") or "").strip()})
        for p in range(1, len(prev_sentences) + 1):
            if p not in used and p not in {d["previous_sentence"] for d in dropped}:
                dropped.append({"previous_sentence": p, "why": "no successor named by the model"})
    return sents, changes, dropped, fails


# ----------------------------------------------------------------------------------------------------------- write

def write_section(section, dumped, prev_rec, client, model=MODEL):
    text, scope, with_summary, names, diff = section_input(section, dumped, prev_rec)
    prev_sentences = [s["text"] for s in (prev_rec or {}).get("sentences") or []]
    ihash = hashlib.sha256(text.encode()).hexdigest()[:12]
    sdir = STORE / f"section_summary_{prompt_hash()}_{model}"; sdir.mkdir(parents=True, exist_ok=True)
    cache = Cache(sdir / f"{section}.jsonl")
    usage = {"input_tokens": 0, "output_tokens": 0, "thinking_tokens": 0}
    attempts, first_fails = [], None
    user = text
    sents = changes = dropped = None
    for attempt in (1, 2):
        key = f"{section}:{dumped['release']}:{ihash}:{attempt}"
        ans = cached_call(cache, client, key, PROMPT, user, SCHEMA, model=model, max_tokens=16000)
        u = (cache.get(key) or {}).get("usage") or {}
        for k in usage:
            usage[k] += u.get(k, 0) or 0
        s, c, d, fails = check(ans, text, scope, prev_sentences)
        attempts.append({"attempt": attempt, "fails": fails})
        if attempt == 1:
            first_fails = fails
        if not fails:
            sents, changes, dropped = s, c, d
            break
        user = text + "\n\n## Your previous draft failed these checks; write the overview again so that none recurs\n" + "\n".join(f"- {f}" for f in fails)
    status = "ok" if sents is not None else "fallback"
    if sents is None:                                                   # the figures' own paragraphs stand in (the first three: the section opens with three points)
        sents = [{"text": dumped["sections"][k]["text"], "cites": [k], "numbers": []} for k in keys_of(section, dumped)][:N_POINTS]
        changes, dropped = [], []
    rids = sorted(r for r in scope if RID.match(r))
    rec = {"section": section, "title": SECTIONS[section], "release": dumped["release"], "date": dumped["date"], "n_papers": dumped.get("n_papers"),
           "previous": (prev_rec or {}).get("release"), "previous_date": (prev_rec or {}).get("date"), "model": model, "prompt_hash": prompt_hash(),
           "input_hash": ihash, "status": status, "attempts": attempts, "written_at": time.strftime("%Y-%m-%dT%H:%M:%S"),
           "sentences": sents, "changes": changes, "dropped": dropped, "input_diff": diff,
           "figures": {k: {"text": dumped["sections"][k]["text"], "anchor": dumped["sections"][k].get("anchor")} for k in keys_of(section, dumped)},
           "rids": rids, "n_studies": len(rids), "n_with_summary": len(with_summary), "study_names": {r: names.get(r, r) for r in rids},
           "usage": usage, "cost": cost(usage["input_tokens"], usage["output_tokens"] + usage["thinking_tokens"], model)}
    folder = SYN / section; folder.mkdir(parents=True, exist_ok=True)
    (folder / f"{dumped['release']}.json").write_text(json.dumps(rec, indent=1, ensure_ascii=False), encoding="utf-8")
    return rec


def bundle(rel):
    out = {**release_info(rel), "built_at": time.strftime("%Y-%m-%dT%H:%M:%S"), "sections": {}}
    for section in SECTIONS:
        p = SYN / section / f"{rel}.json"
        if not p.exists():
            continue
        rec = json.loads(p.read_text(encoding="utf-8"))
        prev = None
        if rec.get("previous"):
            pp = SYN / section / f"{rec['previous']}.json"
            if pp.exists():
                pr = json.loads(pp.read_text(encoding="utf-8"))
                prev = {"release": pr["release"], "date": pr.get("date"), "sentences": [s["text"] for s in pr["sentences"]]}
        keep = ("section", "title", "release", "date", "status", "model", "written_at", "sentences", "changes", "dropped", "input_diff", "figures", "n_studies", "n_with_summary")
        out["sections"][section] = {**{k: rec.get(k) for k in keep}, "release_label": f"{rel} ({rec.get('date')})", "previous": prev}
    path = DASH / "data" / rel / "synthesis.json"
    path.write_text(json.dumps(out, indent=1, ensure_ascii=False), encoding="utf-8")
    print(f"{len(out['sections'])} section overviews -> {path.relative_to(ROOT)}")


def report():
    for section in SECTIONS:
        for p in sorted((SYN / section).glob("*.json")) if (SYN / section).exists() else []:
            o = json.loads(p.read_text(encoding="utf-8"))
            labels = {}
            for c in o.get("changes") or []:
                labels[c["label"]] = labels.get(c["label"], 0) + 1
            print(f"{section:10} {o['release']:34} {o['date']}  {o['status']:8} {len(o['sentences'])} sentences  {o['n_studies']} studies ({o['n_with_summary']} summarised)"
                  f"  ${o['cost']:.2f}  previous {o.get('previous') or '—'}" + (f"  changes {labels}" if labels else "")
                  + (f"  first draft failed: {len(o['attempts'][0]['fails'])}" if o.get("attempts") and o["attempts"][0]["fails"] else ""))


def main() -> int:
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--release", help="the release folder under dashboard/data (default: data/config.json)")
    ap.add_argument("--previous", help="the release whose overview is the previous version (default: the latest written for another release)")
    ap.add_argument("--dump", action="store_true")
    ap.add_argument("--write", action="store_true")
    ap.add_argument("--bundle", action="store_true")
    ap.add_argument("--show", metavar="SECTION", help="print the input text of one section, no call")
    ap.add_argument("--sections", default=",".join(SECTIONS), help="comma-separated subset")
    ap.add_argument("--report", action="store_true")
    ap.add_argument("--yes", action="store_true")
    a = ap.parse_args()
    rel = a.release or current_release()
    if a.report:
        report(); return 0
    if a.dump:
        dump(rel)
    if a.show:
        dumped = load_dump(rel)
        text, scope, with_summary, _, _ = section_input(a.show, dumped, previous_record(a.show, rel, a.previous))
        print(text); print(f"\n[{len(scope)} ids in scope; {len(with_summary)} studies with a summary; {len(text)} characters]", file=sys.stderr)
        return 0
    if a.write:
        dumped = load_dump(rel)
        secs = [s for s in a.sections.split(",") if s in SECTIONS]
        print(f"section overviews, prompt {prompt_hash()}, release {rel}: {', '.join(secs)}; one call each (about $0.10 to $0.20 a section, one retry at most)")
        if not a.yes and sys.stdin.isatty() and input("proceed? [y/N] ").strip().lower() != "y":
            return 1
        client = make_client()
        for s in secs:
            if not keys_of(s, dumped):       # a section whose figures register no paragraph shows no points (data-synthesis="none", as The corpus since 3 Dec 2026)
                print(f"  {s:10} skipped: the page registers no figure for this section")
                continue
            prev = previous_record(s, rel, a.previous)
            rec = write_section(s, dumped, prev, client)
            labels = {}
            for c in rec["changes"]:
                labels[c["label"]] = labels.get(c["label"], 0) + 1
            print(f"  {s:10} {rec['status']:8} {len(rec['sentences'])} sentences, {rec['n_studies']} studies, previous {rec['previous'] or '—'}"
                  f"{', changes ' + str(labels) if labels else ''}, ${rec['cost']:.2f}"
                  + (f"; first draft failed: {'; '.join(rec['attempts'][0]['fails'][:4])}" if rec["attempts"][0]["fails"] else ""))
    if a.bundle:
        bundle(rel)
    if not (a.dump or a.write or a.bundle):
        ap.error("--dump, --write, --bundle, --show or --report")
    return 0


if __name__ == "__main__":
    sys.exit(main())
