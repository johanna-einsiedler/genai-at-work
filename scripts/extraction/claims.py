#!/usr/bin/env python3
"""The abstract's claims mapped to the record, for the papers of the four-pass extractor.

    python3 -m scripts.extraction.claims --rid RID [--rid RID …] | --all [--model M] [--yes]
    python3 -m scripts.extraction.claims --show RID        # the abstract and the introduction as cut, no call
    python3 -m scripts.extraction.claims --summary         # one line per paper from the written claims.json

Runs after split.py, on a paper with labeling/split/<rid>/ (the passes and the record). The
extraction never sees the abstract; this step reads it afterwards, and nothing of it flows back
into the record. Two calls per paper:

1. `abstract`: the abstract's sentences (split in code: A1, A2 …), each classified as result
   (a finding), method, background, implication or other, with the numbers the sentence
   states as printed (number words included); and for every result sentence the sentences of
   the introduction (split in code: I1, I2 …, each with its page) that state the same
   finding — where the abstract makes a claim without a number, the introduction usually
   gives it one.
2. `map`: every result claim, with its introduction sentences, against the record's
   estimates (pass c's estimates under pass a's estimands, the numbers as printed): the
   estimates that support the claim and how far — `exact` (a number the claim states is
   printed in a supporting estimate), `consistent` (the estimates give the claim's direction
   and size, no stated number to match), `partial` (part of the claim is in the record),
   `none` (nothing in the record backs it, with why). The model sees the record, not the
   paper: a claim it cannot place is one the record lacks, or one that rests on a quantity
   the paper never reports as an estimate.

Then in code: every number a claim states (in the abstract or its introduction sentences) is
looked up among the printed numbers of the mapped estimates (equal, or equal once the printed
value is rounded to the claim's precision). Written to labeling/split/<rid>/claims.json and
claims.md; the calls are cached under labeling/llm/claims_<hash>_<model>/.

The abstract is the PDF's own (located by the pool abstract's first and last words, else from
an "Abstract" line), the pool's when the PDF prints none; the introduction runs from the
abstract's end to the first section heading set as one (methods, results, literature,
discussion or appendix), at most MAX_INTRO characters.
"""

import argparse
import hashlib
import json
import re
import sys
import time
from pathlib import Path

if __package__ in (None, ""):
    sys.path.insert(0, str(Path(__file__).resolve().parents[2]))
    __package__ = "scripts.extraction"

from ..screening.common import load_papers as load_pool  # noqa: E402   (the pool and the widened search's papers of a release)
from ..screening.fulltext_judge import raw_pages  # noqa: E402
from ..textnorm import norm  # noqa: E402
from .extract import titles  # noqa: E402
from .llm import MODEL, Cache, cached_call, client as make_client, cost  # noqa: E402
from .sections import ABSTRACT, HEADING, classify, scan  # noqa: E402
from .sentences import MIN_LEN, page_text, split_sentences, without_running_lines  # noqa: E402
from .split import OUT as SPLIT, STORE, _source, tasks_arms_text  # noqa: E402

STOP = {"methods", "results", "appendix", "literature", "discussion"}
MIN_INTRO = 1500           # characters: a stop heading closer than this to the abstract's end is not the end of the introduction
MAX_INTRO = 30000
MAX_ABSTRACT = 3000
PAGE = re.compile(r"=== PAGE (\d+)")
EMAIL = re.compile(r"\S+@\S+\.\w+")
FOOTNOTE = re.compile(r"^\s*[*†‡§¶]")                                   # an author footnote at the foot of the title page
BOILERPLATE = re.compile(r"^(Open Access|Funding:|Supplemental Material|Copyright|History:|Keywords?\b|JEL\b|©|Received\b|Accepted\b|Description\b|Editor.s summary)", re.I)
SHORT = 45                 # characters: two such lines in a row without a full stop end the abstract (an address block, a narrow column)
MAX_I = 900                # characters: the longest introduction sentence kept (citations make them long)
KINDS = ("result", "method", "background", "implication", "other")
COVERAGE = ("exact", "consistent", "partial", "none")
NUMFIELDS = ("effect_reported", "effect_value", "effect_type", "effect_units", "se", "ci_low", "ci_high", "p_value", "p_reported",
             "statistic", "n_ref", "mean_ref", "sd_ref", "n_treat", "mean_treat", "sd_treat", "n_obs")
NUMTOK = re.compile(r"(?<![A-Za-z\d.])[-−–]?\d[\d,]*(?:\.\d+)?%?")
WORDS = {"one": 1, "two": 2, "three": 3, "four": 4, "five": 5, "six": 6, "seven": 7, "eight": 8, "nine": 9, "ten": 10, "eleven": 11,
         "twelve": 12, "half": 0.5, "twice": 2, "double": 2, "doubled": 2, "doubles": 2, "triple": 3, "tripled": 3, "thrice": 3, "quarter": 0.25}


# ------------------------------------------------------------------ the text

def pages_of(lines):
    out, page = [], 0
    for l in lines:
        m = PAGE.match(l)
        if m:
            page = int(m.group(1))
        out.append(page)
    return out


def _find(lines, needle, lo, hi):
    """The first line index in [lo, hi) whose normalised text (or its join with the next line) holds `needle`; (index, spans_two)."""
    if not needle:
        return None, False
    for k in range(lo, min(hi, len(lines))):
        if needle in norm(lines[k]):
            return k, False
    for k in range(lo, min(hi, len(lines) - 1)):
        if needle in norm(lines[k] + lines[k + 1]):
            return k, True
    return None, False


def abstract_end(lines, start, limit=MAX_ABSTRACT):
    """The last line of an abstract that starts at `start`: before a keywords or JEL line, a
    recognised heading, an author footnote, an e-mail address, a blank line or two short lines
    without a full stop (an address block, a narrow column) once 200 characters are in, or at
    `limit` characters."""
    chars = 0
    for j in range(start + 1, min(len(lines), start + 400)):
        if PAGE.match(lines[j]):
            continue
        s = lines[j].strip()
        chars += len(s) + 1
        m = HEADING.match(s) if s and len(s) <= 70 and s[0].isalnum() else None
        nxt = lines[j + 1].strip() if j + 1 < len(lines) else ""
        short = lambda x: 0 < len(x) <= SHORT and not re.search(r"[.?!”\")]$", x)
        if (m and classify(m.group("name")) and chars > 200) or re.match(r"^(keywords?|jel\b)", s, re.I) or FOOTNOTE.match(s) \
                or (chars > 200 and (EMAIL.search(s) or not s or (short(s) and short(nxt)))) or chars > limit:
            return j - 1
    return min(len(lines) - 1, start + 60)


def abstract_block(lines, pool_abstract):
    """(i, j, how): the lines that print the abstract, located by the pool abstract's first and
    last words ("anchored"), from its first words to an end marker when the last words are
    not there ("head"), or from an 'Abstract' line ("label"); None when none of these is found."""
    if pool_abstract:
        words = pool_abstract.split()
        head, tail = norm(" ".join(words[:6])), norm(" ".join(words[-6:]))
        i, _ = _find(lines, head, 0, 600)
        if i is not None:
            label = next((k for k in range(i, max(-1, i - 12), -1) if ABSTRACT.match(lines[k].strip())), None)
            j, two = _find(lines, tail, i, i + 80)
            if j is not None:
                return (label if label is not None else i), j + (1 if two else 0), "anchored"
            i = label if label is not None else i
            return i, abstract_end(lines, i, min(MAX_ABSTRACT, int(1.6 * len(pool_abstract)) + 300)), "head"
    start = next((k for k, l in enumerate(lines[:400]) if ABSTRACT.match(l.strip())), None)
    if start is None:
        return None
    return start, abstract_end(lines, start), "label"


def strong(s):
    """A heading set as one: the numbering stripped, every word of four letters or more capitalised."""
    name = re.sub(r"^\s*(?:(?:[1-9]\d?|[IVX]{1,4}|[A-H])(?:\.\d+)*\.?\s+)?", "", s).strip()
    words = [w for w in re.findall(r"[A-Za-z]+", name) if len(w) >= 4]
    return bool(words) and all(w[0].isupper() for w in words)


def intro_block(lines, heads, j):
    """(start, end, how): from the line after the abstract to the line before the first strong
    methods / results / literature / discussion / appendix heading at least MIN_INTRO
    characters on ("heading"), else MAX_INTRO characters ("cap")."""
    marks = {i: (k, s) for i, k, s in heads}
    start, chars = j + 1, 0
    for k in range(start, len(lines)):
        chars += len(lines[k]) + 1
        if k in marks and marks[k][0] in STOP and strong(marks[k][1]) and chars >= MIN_INTRO:
            return start, k - 1, f"heading: {marks[k][1][:40]}"
        if chars > MAX_INTRO:
            return start, k, "cap"
    return start, len(lines) - 1, "end of text"


def cut(rid, pool_abstract):
    """The abstract's sentences and the introduction's, each with its page, and where they came from."""
    raw, _ = raw_pages(rid)
    if raw is None:
        return None
    lines = raw.splitlines()
    pages = pages_of(lines)
    _, heads = scan(raw)
    blk = abstract_block(lines, pool_abstract)
    if blk:
        i, j, how = blk
        keep, foot_page = [], None
        for k in range(i, j + 1):
            if PAGE.match(lines[k]):
                continue
            if FOOTNOTE.match(lines[k]):
                foot_page = pages[k]                       # an author footnote: the rest of its page is not the abstract
            if pages[k] != foot_page:
                keep.append(ABSTRACT.sub("", lines[k].strip(), count=1) if k == i else lines[k])
        text = page_text(keep)
        abstract = {"source": "pdf", "how": how, "page": pages[i], "lines": [i, j], "text": text}
        if pool_abstract and not re.search(r"[.?!”\")]\s*$", text):    # the PDF's abstract runs on past a footnote or a page break: the pool's is whole
            abstract = {"source": "pool", "how": f"pdf abstract cut short at line {j} ({len(text)} of {len(pool_abstract)} characters)",
                        "page": pages[i], "lines": [i, j], "text": " ".join(pool_abstract.split())}
    elif pool_abstract:
        abstract = {"source": "pool", "how": "pdf abstract not found", "page": None, "lines": None, "text": " ".join(pool_abstract.split())}
        j = next((k for k in range(len(lines)) if pages[k] >= 2), 0) - 1      # the introduction from page 2 on
    else:
        return {"abstract": None, "sentences": [], "intro": None, "intro_sentences": []}
    a_sents = []
    for s in split_sentences(abstract["text"]):
        if BOILERPLATE.match(s):
            break                                          # the publisher's statements after the abstract
        if len(s) >= 15:
            a_sents.append({"id": f"A{len(a_sents) + 1}", "page": abstract["page"], "text": s})
    start, end, how = intro_block(lines, heads, j)
    whole = {}
    for k, l in enumerate(lines):
        if not PAGE.match(l):
            whole.setdefault(pages[k], []).append(l)
    kept = {p: set(ls) for p, ls in without_running_lines(whole).items()}
    by_page = {}
    for k in range(start, end + 1):
        if not PAGE.match(lines[k]) and lines[k] in kept.get(pages[k], ()):
            by_page.setdefault(pages[k], []).append(lines[k])
    i_sents, seen = [], set()
    in_abstract = norm(abstract["text"])
    for p in sorted(by_page):
        for s in split_sentences(page_text(by_page[p])):
            if not MIN_LEN <= len(s) <= MAX_I:
                continue
            key = re.sub(r"\W+", "", s.lower())[:120]
            if key in seen or norm(s) in in_abstract:                 # the abstract's own sentences printed again (a page break inside it)
                continue
            seen.add(key)
            i_sents.append({"id": f"I{len(i_sents) + 1}", "page": p, "text": s})
    intro = {"lines": [start, end], "pages": [pages[start], pages[end]], "how": how, "chars": sum(len(lines[k]) + 1 for k in range(start, end + 1))}
    return {"abstract": abstract, "sentences": a_sents, "intro": intro, "intro_sentences": i_sents}


# ------------------------------------------------------------------ the calls

ABSTRACT_SCHEMA = {"type": "object", "properties": {"sentences": {"type": "array", "items": {"type": "object", "properties": {
    "id": {"type": "string"}, "kind": {"type": "string"}, "numbers": {"type": "array", "items": {"type": "string"}},
    "intro_ids": {"type": "array", "items": {"type": "string"}}, "note": {"type": ["string", "null"]}},
    "required": ["id", "kind", "numbers", "intro_ids", "note"]}}}, "required": ["sentences"]}

ABSTRACT_PROMPT = """# The abstract's claims — step 1

You are given the abstract of one paper (a study of generative AI at work), split into
numbered sentences (A1, A2 …), and the sentences of its introduction (I1, I2 …, each with its
page). For every sentence of the abstract say what it is, and for every result sentence point
to the sentences of the introduction that state the same finding.

- `kind`: `result` — a finding of this paper: what was found, an effect, a difference, a
  pattern in the data (a sentence that mixes a finding with its interpretation is a result);
  `method` — what was done: the design, the sample, the treatment, the measures;
  `background` — the motivation, the question, the state of the literature; `implication` —
  what the finding means for policy, practice or theory, a prediction beyond the data;
  `other` — anything else (a sentence about the paper itself: "we contribute …", "this paper
  is the first …").
- `numbers`: the quantities the sentence states, each as printed — digits ("40%", "453",
  "2 times", "26.08%") and number words ("two fewer hours", "twice", "half") alike. For a
  result sentence, the quantities of the finding itself: an effect, a difference, a level, a
  share, a multiple — not the duration of a horizon ("2 weeks after"), the size of a sample
  or a year. Empty when the sentence states none.
- `intro_ids`: for a result sentence, the ids of the introduction sentences that state the
  same finding — what the authors wrote when they restate this result in the introduction,
  with its numbers where they give them; several when the finding is spread over several
  sentences; empty when the introduction does not restate it. For the other kinds, empty.
- `note`: a few words when something is unclear (a sentence stating two findings; a
  restatement that differs from the abstract), else null.

Every sentence of the abstract appears once in your answer, in its order, by its id.
"""

MAP_SCHEMA = {"type": "object", "properties": {"claims": {"type": "array", "items": {"type": "object", "properties": {
    "id": {"type": "string"}, "estimate_ids": {"type": "array", "items": {"type": "string"}}, "coverage": {"type": "string"},
    "why": {"type": ["string", "null"]}}, "required": ["id", "estimate_ids", "coverage", "why"]}}}, "required": ["claims"]}

MAP_PROMPT = """# The abstract's claims against the record — step 2

You are given the result claims of one paper's abstract, each with the sentences of the
introduction that restate it, and the record another pass extracted from the paper's methods,
results and appendix: its tasks, arms and outcomes, its estimands (one task, one arm against
a reference arm, one outcome, one subgroup, one horizon) and under each estimand the
estimates the paper reports of it, with their numbers as printed. You see the record, not the
paper.

For every claim, name the estimates in the record that support it and say how far:
- `estimate_ids`: the ids of the estimates the claim rests on, copied from the record's
  lines "estimate `<id>`" (an estimand's id, E12, is not an estimate's id) — the estimate
  whose number the claim states, or the estimates whose direction and size the claim
  summarises; several when the claim covers several outcomes, subgroups or horizons; empty
  when none does.
- `coverage`: `exact` — a number the claim states (in the abstract or in its introduction
  sentences) is printed in one of the supporting estimates, as the same quantity (an effect,
  a mean, a percentage), not merely the same digits; `consistent` — the claim states no
  number to match and the supporting estimates give its direction and size; `partial` —
  part of the claim is in the record (one of two outcomes; the direction but not the stated
  size; the size, but for another subgroup or horizon); `none` — nothing in the record backs
  the claim.
- `why`: for `partial` and `none`, what the record lacks, or what the claim rests on instead
  (a computed quantity, a comparison the paper does not estimate as such, a qualitative
  statement); for `exact`, the number matched and the estimate it sits in, in a few words;
  else null.

Every claim appears once in your answer, by its id. Never guess a number: a stated number that
no estimate prints makes the claim `partial` or `none`, not `exact`.
"""


def claims_hash():
    return hashlib.sha256(json.dumps([ABSTRACT_PROMPT, ABSTRACT_SCHEMA, MAP_PROMPT, MAP_SCHEMA, MODEL], sort_keys=True).encode()).hexdigest()[:10]


def step_hash(prompt, schema):
    return hashlib.sha256(json.dumps([prompt, schema], sort_keys=True).encode()).hexdigest()[:8]


def h8(s):
    return hashlib.sha256(s.encode()).hexdigest()[:8]


def abstract_text(c, title):
    out = [f"Title: {title}", "", "# The abstract"] + [f"{s['id']}: {s['text']}" for s in c["sentences"]]
    out += ["", "# The introduction"] + [f"{s['id']} (p. {s['page']}): {s['text']}" for s in c["intro_sentences"]]
    return "\n".join(out)


def record_text(es, em):
    by = {}
    for x in em.get("estimates") or []:
        by.setdefault(x.get("estimand_id"), []).append(x)
    out = ["## Tasks and arms", tasks_arms_text(es), "## Outcomes"]
    for o in es.get("outcomes") or []:
        out.append(f"- {o['outcome_id']}: {o['measure']} [{o.get('unit')}], better = {o.get('direction')}" + (f"; kind {o['measure_kind']}" if o.get("measure_kind") else ""))
    out.append("## Estimands and their estimates (numbers as printed)")
    for e in es.get("estimands") or []:
        out.append(f"### {e['estimand_id']}: {e['statement']} (subgroup: {e.get('subgroup')}; horizon: {e.get('horizon')})")
        for x in by.get(e["estimand_id"]) or []:
            nums = ", ".join(f"{k} = {x[k]}" for k in NUMFIELDS if x.get(k) is not None)
            out.append(f"- estimate `{x['estimate_id']}`: role {x.get('role')}; source {_source(x.get('source'))}; specification: {x.get('specification')}; {nums}")
        if not by.get(e["estimand_id"]):
            out.append("- (no estimate in the record)")
    if em.get("unmatched_estimands"):
        out.append("## Estimands without a number: " + "; ".join(f"{u['estimand_id']} ({u['why']})" for u in em["unmatched_estimands"]))
    return "\n".join(out)


def claims_text(sentences):
    out = []
    for s in sentences:
        if s["kind"] != "result":
            continue
        out.append(f"### {s['id']}: “{s['text']}”" + (f" — numbers stated: {', '.join(s['numbers'])}" if s["numbers"] else " — no number stated"))
        out += [f"- {it['id']} (p. {it['page']}): “{it['text']}”" for it in s["intro"]] or ["- (not restated in the introduction)"]
    return "\n".join(out)


# ------------------------------------------------------------------ the checks in code

def numbers_in(text, years=False):
    """The quantities a run of text states, as (token, absolute value, decimals): digits with
    commas and a percent sign dropped, and the number words; years left out unless asked."""
    out = []
    for m in NUMTOK.finditer(text):
        tok = m.group(0).replace(",", "").rstrip("%").lstrip("-−–")
        try:
            v = float(tok)
        except ValueError:
            continue
        if not years and v.is_integer() and 1950 <= v <= 2049:
            continue
        out.append((m.group(0), v, len(tok.split(".")[1]) if "." in tok else 0))
    for w in re.findall(r"[A-Za-z]+", text.lower()):
        if w in WORDS:
            out.append((w, float(WORDS[w]), 2 if WORDS[w] != int(WORDS[w]) else 0))
    return out


def printed_numbers(est):
    """{value: where} over the estimate's printed fields and the quotes it was read from."""
    vals = {}
    for k in NUMFIELDS:
        v = est.get(k)
        if isinstance(v, bool):
            continue
        if isinstance(v, (int, float)):
            vals.setdefault(abs(float(v)), k)
        elif isinstance(v, str):
            for _, x, _ in numbers_in(v, years=True):
                vals.setdefault(x, k)
    for k in ("quote", "text_quote"):
        for _, x, _ in numbers_in(est.get(k) or "", years=True):
            vals.setdefault(x, k)
    return vals


def number_checks(claim, ests):
    """For every number the claim states (abstract and introduction sentences): the estimate
    among the mapped ones that prints it, exactly or once rounded to the claim's precision."""
    stated = [(tok, v, d, "abstract") for n in claim["numbers"] for tok, v, d in numbers_in(n)]
    for it in claim["intro"]:
        stated += [(tok, v, d, it["id"]) for tok, v, d in numbers_in(it["text"])]
    out, seen = [], set()
    for tok, v, d, src in stated:
        if (v, src) in seen:
            continue
        seen.add((v, src))
        hit = {"number": tok, "value": v, "from": src, "found": None, "in": None, "field": None}
        for e in ests:
            vals = printed_numbers(e)
            exact = next((k for x, k in vals.items() if abs(x - v) < 1e-9), None)
            rounded = exact or next((k for x, k in vals.items() if abs(round(x, d) - v) < 1e-9), None)
            if exact or rounded:
                hit.update({"found": "exact" if exact else "rounded", "in": e["estimate_id"], "field": exact or rounded})
                break
        out.append(hit)
    return out


# ------------------------------------------------------------------ the run

def resolve_ids(given, ests):
    """(estimate ids, unknown ids, estimand ids resolved): an id as the record has it, else the
    same id in another case, else an estimand's id, which stands for its main estimates (all
    its estimates when none is main)."""
    lower = {e.lower(): e for e in ests}
    by_estimand = {}
    for e, x in ests.items():
        by_estimand.setdefault(str(x.get("estimand_id")).lower(), []).append(e)
    out, unknown, resolved = [], [], []
    for g in given:
        g = str(g).strip().strip("`")
        if g in ests:
            hit = [g]
        elif g.lower() in lower:
            hit = [lower[g.lower()]]
        elif g.lower() in by_estimand:
            es_ = by_estimand[g.lower()]
            hit = [e for e in es_ if ests[e].get("role") == "main"] or es_
            resolved.append(g)
        else:
            unknown.append(g); continue
        out += [e for e in hit if e not in out]
    return out, unknown, resolved

def run(rid, title, client, model=MODEL):
    folder = SPLIT / rid
    if not (folder / "record.json").exists():
        return {"record_id": rid, "status": "no_split_record"}
    es = json.loads((folder / "estimands.json").read_text(encoding="utf-8"))
    em = json.loads((folder / "estimates.json").read_text(encoding="utf-8"))
    ests = {x["estimate_id"]: x for x in em.get("estimates") or []}
    c = cut(rid, (load_pool().get(rid) or {}).get("abstract") or "")
    if c is None or not c["sentences"]:
        return {"record_id": rid, "status": "no_abstract"}
    sdir = STORE / f"claims_{model}"
    sdir.mkdir(parents=True, exist_ok=True)
    cache = Cache(sdir / f"{rid}.jsonl")
    t0 = time.time()
    # 1: the abstract's sentences and their restatements in the introduction
    u1 = abstract_text(c, title)
    k1 = f"abstract:{step_hash(ABSTRACT_PROMPT, ABSTRACT_SCHEMA)}:{h8(u1)}"
    a1 = cached_call(cache, client, k1, ABSTRACT_PROMPT, u1, ABSTRACT_SCHEMA, model=model, max_tokens=16000)
    isent = {s["id"]: s for s in c["intro_sentences"]}
    answered = {r["id"]: r for r in a1.get("sentences") or []}
    sentences = []
    for s in c["sentences"]:
        r = answered.get(s["id"]) or {}
        kind = r.get("kind") if r.get("kind") in KINDS else ("other" if r else "unanswered")
        intro = [isent[i] for i in r.get("intro_ids") or [] if i in isent]
        sentences.append({**s, "kind": kind, "numbers": [n for n in r.get("numbers") or [] if n], "has_number": bool(r.get("numbers")),
                          "intro": intro, "intro_has_number": any(numbers_in(it["text"]) for it in intro), "note": r.get("note"),
                          "estimate_ids": [], "coverage": None, "why": None, "number_checks": []})
    results = [s for s in sentences if s["kind"] == "result"]
    print(f"  1 abstract: {len(sentences)} sentences, {len(results)} results ({sum(1 for s in results if not s['has_number'])} without a number, "
          f"{sum(1 for s in results if not s['has_number'] and s['intro_has_number'])} of them given one by the introduction), "
          f"{sum(1 for s in results if s['intro'])} restated in the introduction {time.time() - t0:.0f}s", flush=True)
    # 2: the claims against the record's estimates
    if results:
        u2 = f"Title: {title}\n\n# The claims\n\n{claims_text(sentences)}\n\n# The record\n\n{record_text(es, em)}"
        k2 = f"map:{step_hash(MAP_PROMPT, MAP_SCHEMA)}:{h8(u2)}"
        a2 = cached_call(cache, client, k2, MAP_PROMPT, u2, MAP_SCHEMA, model=model, max_tokens=16000)
        mapped = {r["id"]: r for r in a2.get("claims") or []}
        for s in results:
            r = mapped.get(s["id"]) or {}
            s["estimate_ids"], s["unknown_estimate_ids"], s["from_estimands"] = resolve_ids(r.get("estimate_ids") or [], ests)
            s["coverage"] = r.get("coverage") if r.get("coverage") in COVERAGE else ("none" if not s["estimate_ids"] else "consistent")
            s["why"] = r.get("why")
            s["number_checks"] = number_checks(s, [ests[e] for e in s["estimate_ids"]])
            found = [h for h in s["number_checks"] if h["found"]]
            s["numbers_found"] = f"{len(found)}/{len(s['number_checks'])}" if s["number_checks"] else None
            s["flag"] = ("exact, but no stated number is printed in the mapped estimates" if s["coverage"] == "exact" and s["number_checks"] and not found
                         else "every stated number printed, but not called exact" if s["coverage"] != "exact" and s["number_checks"] and len(found) == len(s["number_checks"])
                         else None)
    else:
        k2 = None
    claimed = {}
    for s in results:
        for e in s["estimate_ids"]:
            claimed.setdefault(e, []).append(s["id"])
    cov = {k: sum(1 for s in results if s["coverage"] == k) for k in COVERAGE}
    print(f"  2 map: " + ", ".join(f"{v} {k}" for k, v in cov.items()) + f"; {len(claimed)} estimates claimed "
          f"({sum(1 for e in claimed if ests[e].get('role') == 'main')} main of {sum(1 for x in ests.values() if x.get('role') == 'main')}) {time.time() - t0:.0f}s", flush=True)
    usage = {}
    for k in (k1, k2):
        u = (cache.get(k) or {}).get("usage") or {} if k else {}
        for kk in ("input_tokens", "output_tokens", "thinking_tokens"):
            usage[kk] = usage.get(kk, 0) + (u.get(kk) or 0)
    meta = {"at": time.strftime("%Y-%m-%d %H:%M"), "model": model, "hash": claims_hash(), "usage": usage,
            "cost": cost(usage.get("input_tokens", 0), usage.get("output_tokens", 0) + usage.get("thinking_tokens", 0), model)}
    out = {"record_id": rid, "title": title, "status": "done", **meta, "abstract": c["abstract"], "intro": c["intro"],
           "sentences": sentences, "intro_sentences": c["intro_sentences"], "estimates_claimed": claimed,
           "main_unclaimed": [e for e, x in ests.items() if x.get("role") == "main" and e not in claimed],
           "counts": {"sentences": len(sentences), "results": len(results), "with_number": sum(1 for s in results if s["has_number"]),
                      "without_number": sum(1 for s in results if not s["has_number"]),
                      "intro_gives_number": sum(1 for s in results if not s["has_number"] and s["intro_has_number"]),
                      "restated": sum(1 for s in results if s["intro"]), **cov,
                      "numbers_stated": sum(len(s["number_checks"]) for s in results),
                      "numbers_found": sum(1 for s in results for h in s["number_checks"] if h["found"])}}
    (folder / "claims.json").write_text(json.dumps(out, indent=1, ensure_ascii=False), encoding="utf-8")
    (folder / "claims.md").write_text(claims_md(out, ests, es), encoding="utf-8")
    print(f"  ${meta['cost']:.2f} -> {folder}/claims.md", flush=True)
    return out


# ------------------------------------------------------------------ the review document

def _md(x):
    return str(x if x is not None else "").replace("|", "\\|").replace("\n", " ")


def _table(head, rows):
    return "\n".join(["| " + " | ".join(head) + " |", "|" + "---|" * len(head)] + ["| " + " | ".join(_md(c) for c in r) + " |" for r in rows])


def claims_md(o, ests, es):
    a, it, n = o["abstract"], o["intro"], o["counts"]
    stmt = {e["estimand_id"]: e["statement"] for e in es.get("estimands") or []}
    out = [f"# The abstract's claims — {o['title']} ({o['record_id']})\n",
           f"Two calls run {o['at']} with {o['model']}, prompt version {o['hash']}; {o['usage'].get('input_tokens', 0):,} input and "
           f"{o['usage'].get('output_tokens', 0) + o['usage'].get('thinking_tokens', 0):,} output tokens, about ${o['cost']:.2f}. "
           f"The abstract {'as printed in the PDF (p. ' + str(a['page']) + ', ' + a['how'] + ')' if a['source'] == 'pdf' else 'from the pool (not found in the PDF)'}; "
           f"the introduction pp. {it['pages'][0]}–{it['pages'][1]} ({it['chars']:,} characters, ending at {it['how']}), {len(o['intro_sentences'])} sentences.\n",
           f"{n['sentences']} sentences, {n['results']} results: {n['with_number']} with a number, {n['without_number']} without "
           f"({n['intro_gives_number']} given one by the introduction); {n['restated']} restated in the introduction. "
           f"Against the record: {n['exact']} exact, {n['consistent']} consistent, {n['partial']} partial, {n['none']} none; "
           f"{n['numbers_found']}/{n['numbers_stated']} stated numbers printed in the mapped estimates.\n",
           "## The abstract, sentence by sentence\n"]
    rows = []
    for s in o["sentences"]:
        intro = " ".join(f"{x['id']} (p. {x['page']}): “{x['text']}”" for x in s["intro"])
        checks = "; ".join(f"{h['number']} ({h['from']}): " + (f"{h['found']} in {h['in']}.{h['field']}" if h["found"] else "not printed") for h in s["number_checks"])
        rows.append([s["id"], s["kind"], s["text"], ", ".join(s["numbers"]), intro,
                     ", ".join(s["estimate_ids"]) + (" (via estimand " + ", ".join(s["from_estimands"]) + ")" if s.get("from_estimands") else "")
                     + (" + unknown " + ", ".join(s["unknown_estimate_ids"]) if s.get("unknown_estimate_ids") else ""),
                     s["coverage"] or "", checks, (s["why"] or "") + (f" ⚑ {s['flag']}" if s.get("flag") else "") + (f" (note: {s['note']})" if s.get("note") else "")])
    out.append(_table(["id", "kind", "sentence", "numbers stated", "restated in the introduction", "estimates", "coverage", "numbers printed?", "why / flags"], rows) + "\n")
    gaps = [s for s in o["sentences"] if s["kind"] == "result" and s["coverage"] in ("partial", "none")]
    if gaps:
        out.append("## Claims the record does not back in full\n")
        out += [f"- **{s['id']}** ({s['coverage']}): “{s['text']}” — {s['why'] or ''}" for s in gaps]
        out.append("")
    if o["main_unclaimed"]:
        out.append("## Main estimates no claim rests on\n")
        out += [f"- {e}: {stmt.get(ests[e].get('estimand_id'), ests[e].get('estimand_id'))} — {ests[e].get('effect_reported') or ests[e].get('effect_value')} ({_source(ests[e].get('source'))})"
                for e in o["main_unclaimed"]]
        out.append("")
    if o["estimates_claimed"]:
        out.append("## Estimates by the claims that rest on them\n")
        out.append(_table(["estimate", "role", "estimand", "effect as printed", "claims"],
                          [[e, ests[e].get("role"), stmt.get(ests[e].get("estimand_id"), "")[:120], ests[e].get("effect_reported") or ests[e].get("effect_value"), ", ".join(ids)]
                           for e, ids in o["estimates_claimed"].items()]) + "\n")
    return "\n".join(out)


def summary():
    rows = []
    for f in sorted(SPLIT.glob("*/claims.json")):
        o = json.loads(f.read_text(encoding="utf-8"))
        n = o["counts"]
        rows.append([o["record_id"], o["title"][:50], n["sentences"], n["results"], n["with_number"], n["without_number"], n["intro_gives_number"],
                     n["restated"], n["exact"], n["consistent"], n["partial"], n["none"], f"{n['numbers_found']}/{n['numbers_stated']}",
                     f"{len(o['estimates_claimed'])}", len(o["main_unclaimed"]), f"{o['cost']:.2f}"])
    if not rows:
        print("no claims.json yet")
        return
    print(_table(["paper", "title", "sent.", "results", "w/ number", "w/o", "intro gives", "restated", "exact", "consistent", "partial", "none", "numbers printed", "estimates claimed", "main unclaimed", "$"], rows))
    for f in sorted(SPLIT.glob("*/claims.json")):
        o = json.loads(f.read_text(encoding="utf-8"))
        for s in o["sentences"]:
            if s["kind"] == "result" and s["coverage"] in ("partial", "none"):
                print(f"- {o['record_id']} {s['id']} ({s['coverage']}): {s['text'][:140]} — {(s['why'] or '')[:160]}")
            elif s.get("flag"):
                print(f"- {o['record_id']} {s['id']} ⚑ {s['flag']}: {s['text'][:120]}")


def show(rid):
    c = cut(rid, (load_pool().get(rid) or {}).get("abstract") or "")
    if c is None:
        print("no text"); return
    a, it = c["abstract"], c["intro"]
    print(f"abstract: {a and a['source']} ({a and a['how']}), p. {a and a['page']}, lines {a and a['lines']}, {len(c['sentences'])} sentences")
    for s in c["sentences"]:
        print(f"  {s['id']}: {s['text']}")
    print(f"introduction: lines {it and it['lines']}, pp. {it and it['pages']}, {it and it['chars']:,} chars, ending at {it and it['how']}; {len(c['intro_sentences'])} sentences")
    for s in c["intro_sentences"][:4] + [{"id": "…", "page": "", "text": ""}] + c["intro_sentences"][-3:]:
        print(f"  {s['id']} (p. {s['page']}): {s['text'][:160]}")


def main() -> int:
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--rid", action="append", help="a pool record id with a split record (repeatable)")
    ap.add_argument("--all", action="store_true", help="every paper under labeling/split/")
    ap.add_argument("--show", help="print the abstract and the introduction as cut for one paper; no call")
    ap.add_argument("--summary", action="store_true")
    ap.add_argument("--model", default=MODEL)
    ap.add_argument("--yes", action="store_true")
    a = ap.parse_args()
    if a.show:
        show(a.show); return 0
    if a.summary:
        summary(); return 0
    ids = a.rid or ([p.name for p in sorted(SPLIT.iterdir()) if (p / "record.json").exists()] if a.all else [])
    if not ids:
        ap.error("--rid, --all, --show or --summary")
    print(f"claims prompt {claims_hash()} ({len(ABSTRACT_PROMPT) // 4:,} + {len(MAP_PROMPT) // 4:,} tokens of instructions); {len(ids)} paper(s), two calls each")
    if not a.yes and sys.stdin.isatty() and input("proceed? [y/N] ").strip().lower() != "y":
        return 1
    tt = titles()
    client = make_client()
    failed = []
    for rid in ids:
        print(f"{rid} {tt.get(rid, '')[:80]}", flush=True)
        try:
            r = run(rid, tt.get(rid, ""), client, a.model)
            if r.get("status") != "done":
                print(f"  skipped: {r['status']}", flush=True)
        except Exception as e:
            print(f"  error: {str(e)[:300]}", flush=True)
            failed.append(rid)
    if failed:
        print(f"{len(failed)} paper(s) failed: {' '.join(failed)}")
    return 1 if failed else 0


if __name__ == "__main__":
    sys.exit(main())
