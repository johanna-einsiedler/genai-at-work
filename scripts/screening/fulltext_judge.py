#!/usr/bin/env python3
"""Full-text screening (T1), the protocol of 19 October 2026: evidence-grounded reading,
quote check, blind judge, score. (fulltext_screen.py is the earlier one-run protocol.)

    python3 -m scripts.screening.fulltext_judge [--ids FILE] [--limit N] [--workers 6]
    python3 -m scripts.screening.fulltext_judge --summary        # rewrite the summary only
    python3 -m scripts.screening.fulltext_judge --write-prompt   # write the prompt file only

The procedure is the one the manuscript describes (Full text screening):

1. Reading. The extractor (Gemini) reads the page-marked text of the paper with the
   T1 criteria of the abstract stage, verbatim from the approved prompt, and returns
   per criterion a probability that it is met, verbatim supporting and questioning
   passages with their pages, and a one-sentence reason; a criterion rated as not met
   must quote what the paper does instead. It also records the sample size with its
   quote.
2. Quote check. Every quote is looked up in the text of its cited page after
   normalisation (scripts/textnorm.py: case, whitespace, hyphenation, ligatures), then
   on the neighbouring pages, then anywhere in the paper; a near match (similarity
   >= 0.9) counts. A quote found nowhere is a failed quote: the paper goes to a human
   whatever its score, and the quote is not shown to the judge.
3. Judge. A second call sees the criteria and, per criterion, the verified passages
   (pooled over readings, without the side they were offered for, in page order) but
   neither the paper nor the extractor's probabilities, and returns a probability per
   criterion.
4. Convergence. If judge and extractor (mean over readings) differ by more than DELTA
   on any criterion, the paper is read again with an instruction to search for
   evidence on the criteria in question, the passages are pooled and the judge runs
   again; at most MAX_READINGS readings. A paper that does not converge goes to a human.
5. Score. The judge then runs JUDGE_RUNS times on the final evidence. The score is the
   mean over those runs of the minimum over criteria of the probability that the
   criterion is met.

No decision is taken here: the thresholds come from the calibration sample (split
conformal, class-conditional), so this writes scores and the human-review flags only.

FULLTEXT_PASS=2 in the environment runs the second full-text pass of T1: criteria 1, 2 and 4
only, verbatim from t1v3 (criteria 3 and 5 are the sample-size gate's), no t1_n, everything
under screening/fulltext/T1/other_criteria/ (its own prompt file, llm store and scores).

Every call is cached per paper under screening/fulltext/T1/llm/<hash>_<model>/<rid>.jsonl,
keyed by the stage and its input, so an interrupted run resumes and a rerun with the
same prompts costs nothing. Summary: screening/fulltext/<tier>/fulltext_scores.csv and .jsonl.
"""

import argparse
import csv
import hashlib
import json
import os
import random
import re
import statistics
import sys
import threading
import unicodedata
import time
from difflib import SequenceMatcher
from pathlib import Path

if __package__ in (None, ""):
    sys.path.insert(0, str(Path(__file__).resolve().parents[2]))
    __package__ = "scripts.screening"

from ..textnorm import norm  # noqa: E402
from .common import CRITERIA, SCREEN, read_csv  # noqa: E402
from .llm_screen import gemini_client  # noqa: E402
from .prompts import load_prompt  # noqa: E402

from ..paths import FULLTEXT as FULLTEXT_ROOT, PDFS, ROOT, TXT_DIR as TXT  # noqa: E402
# The tier whose criteria are judged: T1 (Work experiments, the default) or T3 (Labour market
# effects), chosen with FULLTEXT_TIER=T3 in the environment; everything below follows it — the
# folder (FULLTEXT_DIR still overrides it), the criteria, their source prompt and the labels.
TIER = os.environ.get("FULLTEXT_TIER", "T1")
NAME = {"T1": "Work experiments", "T3": "Labour market effects"}[TIER]
PASS2 = TIER == "T1" and os.environ.get("FULLTEXT_PASS") == "2"   # the second full-text pass: criteria 1, 2, 4 under t1v3
FULLTEXT = Path(os.environ.get("FULLTEXT_DIR") or (FULLTEXT_ROOT / TIER / "other_criteria" if PASS2 else FULLTEXT_ROOT / TIER))
STORE = FULLTEXT / "llm"
MODEL = "gemini-3.1-pro-preview"
SOURCE_PROMPT = {"T1": "t1v3" if PASS2 else "t1v2", "T3": "t3v1"}[TIER]   # the prompt version the criteria come from (t1v0 approved; t1v1 reworded criterion 3; t1v2 folds the agreed rules in; t1v3 narrows 1 and 2)
PROMPT_FILE = FULLTEXT / "prompts" / (f"fulltext_{SOURCE_PROMPT}_pass2.md" if PASS2 else f"fulltext_{TIER.lower()}v0.md")
CRITS = [c for c in CRITERIA[TIER] if not (PASS2 and c == "t1_per_person_team")]   # T1: t1_ai_treatment, t1_work_outcome, (t1_per_person_team,) t1_design
HAS_N = TIER == "T1" and not PASS2   # the sample size is recorded at full text for T1 only (T3 has no n rule; the second pass leaves it to the gate)
DELTA = 0.2
MAX_READINGS = 3
JUDGE_RUNS = 5
MAX_CHARS = 600_000              # longer texts are cut (reported); none of the papers so far comes close
NEAR = 0.9                       # similarity for a near match in the quote check

LABEL = {"T1": {"t1_ai_treatment": "1. AI as the treatment", "t1_work_outcome": "2. A work outcome",
                "t1_per_person_team": "3. Measured per person, team or firm",
                "t1_design": "4. An experimental or quasi-experimental design"},
         "T3": {"t3_ai_treatment_exposure": "1. AI as the treatment or exposure", "t3_labour_outcome": "2. A labour-market outcome",
                "t3_data": "3. Quantitative evidence from data", "t3_mapped_units": "4. Mapped to work units"}}[TIER]


# ------------------------------------------------------------------ prompts

def criteria_text():
    """The review description and the T1 criteria, verbatim from the approved abstract prompt."""
    fixed = load_prompt(SOURCE_PROMPT, check=False)["fixed"]     # as the scores were made; the second pass moves to t1v3
    start = fixed.index("## The review")
    end = fixed.index("## Rules for uncertainty")
    text = fixed[start:end].rstrip()
    # criterion 5 refers to the abstract; at this stage the sample size comes from the paper
    text = text.replace("Report the analytic sample of human participants if the abstract\n   states it",
                        "Report the analytic sample of human participants if the paper\n   states it")
    # the abstract stage keeps "unclear" papers; here each criterion gets a probability instead
    text = text.replace("A paper is a T1 candidate when criteria 1–4 are met or unclear. Only the T1 criteria\n"
                        "are judged in this pass; the T2 and T3 criteria are screened separately.",
                        "A paper is a T1 study when criteria 1–4 are all met. Only the T1 criteria are judged here.")
    text = text.replace("Only the T3\ncriteria are judged in this pass; the T1 criteria are screened separately.",
                        "A paper is a T3 study when criteria 1–4 are all met. Only the T3 criteria are judged here.")
    text = text.replace(" An abstract given in\ntwo languages is judged from its English part.", "")
    if PASS2:
        # criteria 3 and 5 are the gate's: their items go, the numbering of 1, 2 and 4 stays
        i3, i4 = text.index("3. **Measured per person, team or firm.**"), text.index("4. **An experimental or quasi-experimental design**")
        text = text[:i3] + text[i4:]
        i5, iend = text.index("5. **Sample size.**"), text.index("A paper is a T1 study when criteria 1–4 are all met.")
        text = text[:i5] + text[iend:]
        text = text.replace("A paper is a T1 study when criteria 1–4 are all met. Only the T1 criteria are judged here.",
                            "A paper is a T1 study when criteria 1, 2 and 4 are all met. Only these three are judged here: "
                            "criteria 3 (measured per person, team or firm) and 5 (sample size) are decided separately, "
                            "by a sample-size pass, not by you.")
    return text


EXTRACT_HEAD = f"""# Full-text screening — {TIER}

You read the full text of one paper and judge it against the {TIER} criteria of a
systematic review. The criteria are {'reproduced below' if PASS2 else 'those of the abstract stage, reproduced below'}; you
now have the whole paper. The text was extracted from the PDF; each page starts with a
line `=== PAGE n ===`, and n is the page number you cite.

"""

N_RULES = """

Also give **t1_n**: the analytic sample of human participants in the paper's main
analysis, as an integer (-1 if the paper does not state it), with the quote and page
that state it (an empty quote and page 0 when -1). A paper with several studies meets a
criterion when at least one study does; report t1_n for the study that does."""

EXTRACT_RULES = """

## How to answer

For each of the four criteria give:

- **p_met**: your probability, from 0 to 1, that the paper meets the criterion. Use the
  whole range; 0.5 means the paper does not let you decide.
- **supporting**: up to three passages from the paper that support the criterion being
  met.
- **questioning**: up to three passages that speak against it. When p_met is below 0.5
  give at least one. An absence cannot be quoted, so quote the passage that establishes
  what the paper does instead: its design, its outcome measure, its treatment or its
  participants.
- **reason**: one sentence.

Every passage is a verbatim quote: copy the text exactly as it appears, one contiguous
span of 10 to 60 words from a single page, with that page's number. Do not paraphrase,
correct, translate or join passages with ellipses. Quote the methods, design, sample and
results sections where you can, not only the abstract.""" + (N_RULES if HAS_N else "") + """

Do not decide inclusion; it is derived in code from your probabilities.
"""

REREAD = """A first reading of this paper was inconclusive on: {crits}. Read the whole paper
again and look in particular for passages that bear on these criteria, both passages
that would show the criterion is met and passages that show it is not."""

JUDGE_HEAD = f"""# Judging evidence — {TIER}

You are given the {TIER} criteria of a systematic review and, for each criterion, passages
quoted verbatim from one paper by a reader who searched it for evidence on that
criterion. You do not see the paper and you are not told the reader's view. Judge only
from the passages: for each criterion give your probability, from 0 to 1, that the
paper meets it, and one sentence of reason. When the passages do not let you decide,
stay near 0.5; do not assume that what is not quoted is absent from the paper.

"""


if PASS2:
    EXTRACT_RULES = EXTRACT_RULES.replace("For each of the four criteria give:", "For each of the three criteria give:")


def extract_system():
    return EXTRACT_HEAD + criteria_text() + EXTRACT_RULES


def judge_system():
    return JUDGE_HEAD + criteria_text()


def _ev():
    return {"type": "array", "items": {"type": "object", "properties": {
        "quote": {"type": "string"}, "page": {"type": "integer"}}, "required": ["quote", "page"]}}


EXTRACT_SCHEMA = {"type": "object", "properties": {
    **{c: {"type": "object", "properties": {
        "p_met": {"type": "number"}, "supporting": _ev(), "questioning": _ev(),
        "reason": {"type": "string"}}, "required": ["p_met", "supporting", "questioning", "reason"]}
       for c in CRITS},
    **({"t1_n": {"type": "object", "properties": {"value": {"type": "integer"}, "quote": {"type": "string"},
                                                  "page": {"type": "integer"}},
                 "required": ["value", "quote", "page"]}} if HAS_N else {})},
    "required": CRITS + (["t1_n"] if HAS_N else [])}

JUDGE_SCHEMA = {"type": "object", "properties": {
    c: {"type": "object", "properties": {"p_met": {"type": "number"}, "reason": {"type": "string"}},
        "required": ["p_met", "reason"]} for c in CRITS}, "required": CRITS}


def prompt_hash():
    blob = json.dumps([extract_system(), judge_system(), REREAD, EXTRACT_SCHEMA, JUDGE_SCHEMA,
                       DELTA, MAX_READINGS, JUDGE_RUNS], sort_keys=True)
    return hashlib.sha256(blob.encode()).hexdigest()[:10]


def write_prompt_file():
    PROMPT_FILE.parent.mkdir(parents=True, exist_ok=True)
    PROMPT_FILE.write_text(
        f"<!-- full-text prompt, criteria verbatim from {SOURCE_PROMPT}; hash {prompt_hash()}; "
        f"delta {DELTA}, at most {MAX_READINGS} readings, {JUDGE_RUNS} judge runs -->\n\n"
        "<!-- extractor:begin -->\n" + extract_system() + "\n<!-- extractor:end -->\n\n"
        "<!-- reread:begin -->\n" + REREAD + "\n<!-- reread:end -->\n\n"
        "<!-- judge:begin -->\n" + judge_system() + "\n<!-- judge:end -->\n")
    return PROMPT_FILE


# ------------------------------------------------------------------ text and quotes

LINE_NO = re.compile(r"^[ \t]*\d{1,4}[ \t]+", re.M)


def strip_line_numbers(body):
    """Manuscripts with line numbering interleave them with the text; drop them when
    most lines of the page start with one."""
    lines = [l for l in body.splitlines() if l.strip()]
    if lines and sum(bool(LINE_NO.match(l)) for l in lines) / len(lines) > 0.5:
        return LINE_NO.sub("", body)
    return body


def raw_pages(rid):
    p = TXT / f"{rid}.txt"
    if not p.exists():
        return None, {}
    raw = p.read_text(encoding="utf-8", errors="ignore")
    out = {}
    for blk in raw.split("=== PAGE ")[1:]:
        num, _, body = blk.partition("===")
        try:
            out[int(num.strip())] = strip_line_numbers(body)
        except ValueError:
            continue
    return raw, out


def load_text(rid):
    """(text given to the model, {page: normalised text for the quote check})."""
    raw, pages = raw_pages(rid)
    if raw is None:
        return None, {}
    return raw[:MAX_CHARS], {k: norm(v) for k, v in pages.items()}


SNAP = 0.8                       # similarity at which an edited quote is replaced by the paper's passage


def _simple(s):
    """Lower-case alphanumerics with the raw index of each, for mapping a match back."""
    out, idx = [], []
    for i, ch in enumerate(s):
        for c in (unicodedata.normalize("NFKD", ch).lower()):
            if c.isalnum() and c.isascii():
                out.append(c)
                idx.append(i)
    return "".join(out), idx


def snap_quote(quote, page, rpages):
    """The paper's own passage closest to an edited quote, if it is at least SNAP similar.
    Looks on the cited page first, then on every page. Returns (passage, page) or None."""
    nq, _ = _simple(quote or "")
    if len(nq) < 20:
        return None
    order = [page] + [p for p in rpages if p != page]
    for p in order:
        body = rpages.get(p)
        if not body:
            continue
        nb, idx = _simple(body)
        m = SequenceMatcher(None, nq, nb, autojunk=False).find_longest_match(0, len(nq), 0, len(nb))
        if m.size < 12:
            continue
        lo = max(0, m.b - m.a - 5)
        hi = min(len(nb), m.b + (len(nq) - m.a) + 5)
        blocks = [b for b in SequenceMatcher(None, nq, nb[lo:hi], autojunk=False).get_matching_blocks() if b.size]
        if not blocks:
            continue
        s, e = lo + blocks[0].b, lo + blocks[-1].b + blocks[-1].size
        if SequenceMatcher(None, nq, nb[s:e], autojunk=False).ratio() < SNAP:
            continue
        a, b = idx[s], idx[e - 1] + 1
        while 0 < a < b and body[a - 1].isalnum() and body[a].isalnum():     # never start mid-word
            a += 1
        while a < b and (body[a].isspace() or body[a] in ".,;:!?)]"):       # nor on a sentence's tail
            a += 1
        while b < len(body) and body[b - 1].isalnum() and body[b].isalnum():  # nor end mid-word
            b += 1
        passage = re.sub(r"-\s*\n\s*", "", body[a:b])
        return " ".join(passage.split()), p
    return None


def _near(q, page):
    if len(q) < 20 or not page:
        return False
    m = SequenceMatcher(None, q, page, autojunk=False).find_longest_match(0, len(q), 0, len(page))
    if not m.size:
        return False
    lo = max(0, m.b - m.a - 10)
    window = page[lo:lo + int(len(q) * 1.2) + 20]
    # the ratio against the stretch of the page the quote lies on (first to last matching block), not against the padded
    # window: with the padding a quote that stood on the page word for word reached 0.79 at 90 characters and 0.9 only
    # from about 1,350, so the near match all but never fired (2 of 3,544 checks of the second pass; the code audit, 30 Nov 2026)
    blocks = [b for b in SequenceMatcher(None, q, window, autojunk=False).get_matching_blocks() if b.size]
    if not blocks:
        return False
    span = window[blocks[0].b:blocks[-1].b + blocks[-1].size]
    return SequenceMatcher(None, q, span, autojunk=False).ratio() >= NEAR


def check_quote(quote, page, pages):
    """'page' | 'near_page' | 'other_page' | 'elsewhere' | 'fragments' | 'not_found' | 'empty'.

    A quote the model elided ("A ... B") is verbatim in its parts: it passes as
    'fragments' when every part of at least 8 characters is found."""
    parts = [s for s in re.split(r"\.\.\.|…|\[\.\.\.\]", quote or "") if len(norm(s)) >= 8]
    if len(parts) > 1:
        sts = [check_quote(s, page, pages) for s in parts]
        return "fragments" if all(s in FOUND for s in sts) else "not_found"
    q = norm(quote or "")
    if len(q) < 8:
        return "empty"
    body = pages.get(page, "")
    if q in body:
        return "page"
    if _near(q, body):
        return "near_page"
    for p in (page - 1, page + 1):
        if q in pages.get(p, "") or _near(q, pages.get(p, "")):
            return "other_page"
    if any(q in b for b in pages.values()):
        return "elsewhere"
    if len(q) <= 2000 and any(_near(q, b) for b in pages.values()):
        return "elsewhere"
    return "not_found"


FOUND = {"page", "near_page", "other_page", "elsewhere", "fragments", "snapped"}


TITLE_MATCH = 0.35       # below this the PDF may be another document (a registration, an appendix, another paper)


def title_match(title, raw):
    """Share of the record's (normalised) title found as one block on the first pages."""
    t = re.sub(r"[^a-z0-9]", "", (title or "").lower())[:70]
    head = re.sub(r"[^a-z0-9]", "", raw[:6000].lower())
    if not t:
        return 1.0
    if t[:40] in head:
        return 1.0
    m = SequenceMatcher(None, t, head, autojunk=False).find_longest_match(0, len(t), 0, len(head))
    return m.size / len(t)


# ------------------------------------------------------------------ calls and cache

class Cache:
    def __init__(self, path):
        self.path = path
        self.lock = threading.Lock()
        self.calls = {}
        if path.exists():
            for line in path.open():
                r = json.loads(line)
                if r.get("answer") is not None:
                    self.calls[r["key"]] = r

    def get(self, key):
        return self.calls.get(key)

    def put(self, key, rec):
        with self.lock:
            self.calls[key] = rec
            with self.path.open("a") as f:
                f.write(json.dumps(rec, ensure_ascii=False) + "\n")


def call(client, system, user, schema, max_tokens=32768, tries=6):
    from google.genai import types
    cfg = types.GenerateContentConfig(system_instruction=system, response_mime_type="application/json",
                                      response_json_schema=schema, max_output_tokens=max_tokens)
    for attempt in range(tries):
        try:
            r = client.models.generate_content(model=MODEL, contents=user, config=cfg)
            u = r.usage_metadata
            usage = {"input_tokens": getattr(u, "prompt_token_count", 0) or 0,
                     "output_tokens": getattr(u, "candidates_token_count", 0) or 0,
                     "thinking_tokens": getattr(u, "thoughts_token_count", 0) or 0,
                     "model_version": getattr(r, "model_version", None)}
            if not r.text:
                return None, "no_text", usage
            try:
                return json.loads(r.text), None, usage
            except json.JSONDecodeError as e:
                return None, f"bad_json:{e}", usage
        except Exception as e:
            msg = str(e)
            if attempt == tries - 1 or not any(x in msg for x in (
                    "429", "499", "500", "503", "CANCELLED", "RESOURCE_EXHAUSTED", "UNAVAILABLE", "timed out", "Deadline", "nodename", "Connection", "Errno")):
                raise RuntimeError(f"api:{msg[:200]}")
            time.sleep(min(60, 5 * 2 ** attempt))
    raise RuntimeError("api:gave_up")


class Pending(Exception):
    """A paper waits for a batch job: the call it needs next was handed to a batch Collector, not made."""


def cached_call(cache, client, key, system, user, schema, tries_bad=2):
    hit = cache.get(key)
    if hit:
        return hit["answer"]
    if hasattr(client, "collect_request"):          # a batch Collector (extraction/batch.py): the next step depends on this answer, so the paper waits
        client.collect_request(cache, key, system, user, schema, 32768)
        raise Pending(key)
    for _ in range(tries_bad):
        ans, err, usage = call(client, system, user, schema)
        if ans is not None:
            cache.put(key, {"key": key, "answer": ans, "usage": usage,
                            "at": time.strftime("%Y-%m-%dT%H:%M:%S")})
            return ans
    raise RuntimeError(f"bad answer ({err})")


def clamp(p):
    try:
        return min(1.0, max(0.0, float(p)))
    except (TypeError, ValueError):
        return 0.5


# ------------------------------------------------------------------ one paper

def evidence_block(pool):
    """Judge input: per criterion the verified passages, unlabelled, in page order."""
    out = []
    for c in CRITS:
        out.append(f"## {LABEL[c]}\n")
        items = sorted(pool[c].values(), key=lambda e: (e["page"], e["quote"]))
        if not items:
            out.append("(no passage was quoted for this criterion)\n")
        for e in items:
            out.append(f"- (page {e['page']}) \"{e['quote']}\"")
        out.append("")
    return "\n".join(out)


def screen_paper(rid, title, client, store_dir):
    raw, pages = load_text(rid)
    _, rpages = raw_pages(rid)
    if raw is None:
        return {"record_id": rid, "status": "no_text"}
    # the cache belongs to one text: if the PDF was replaced, set the old calls aside
    text_id = hashlib.sha256(raw.encode()).hexdigest()[:16]
    side = store_dir / f"{rid}.text"
    if side.exists() and side.read_text().strip() != text_id and (store_dir / f"{rid}.jsonl").exists():
        (store_dir / f"{rid}.jsonl").rename(store_dir / f"{rid}.jsonl.stale-{side.read_text().strip()[:8]}")
    side.write_text(text_id)
    cache = Cache(store_dir / f"{rid}.jsonl")
    user_base = f"Title: {title}\n\nFull text:\n\n{raw}"
    readings, quotes = [], []
    pool = {c: {} for c in CRITS}                  # criterion -> normalised quote -> evidence
    judge_checks, in_question = [], []
    for k in range(1, MAX_READINGS + 1):
        if k == 1:
            user = user_base
        else:
            user = REREAD.format(crits="; ".join(LABEL[c] for c in in_question)) + "\n\n" + user_base
        key = f"extract:{k}:{','.join(in_question)}"
        ans = cached_call(cache, client, key, extract_system(), user, EXTRACT_SCHEMA)
        readings.append(ans)
        for c in CRITS:
            for side in ("supporting", "questioning"):
                for e in (ans.get(c) or {}).get(side) or []:
                    q, pg = e.get("quote") or "", int(e.get("page") or 0)
                    st = check_quote(q, pg, pages)
                    rec = {"reading": k, "criterion": c, "side": side, "quote": q, "page": pg, "check": st}
                    if st == "not_found":
                        hit = snap_quote(q, pg, rpages)
                        if hit:
                            rec.update(model_quote=q, quote=hit[0], page=hit[1], check="snapped")
                    quotes.append(rec)
                    if rec["check"] in FOUND:
                        pool[c].setdefault(norm(rec["quote"]), {"quote": rec["quote"].strip(), "page": rec["page"]})
        ev = evidence_block(pool)
        jkey = f"judge_check:{k}:{hashlib.sha256(ev.encode()).hexdigest()[:12]}"
        j = cached_call(cache, client, jkey, judge_system(), ev, JUDGE_SCHEMA)
        jp = {c: clamp((j.get(c) or {}).get("p_met")) for c in CRITS}
        xp = {c: statistics.mean(clamp((r.get(c) or {}).get("p_met")) for r in readings) for c in CRITS}
        judge_checks.append(jp)
        in_question = [c for c in CRITS if abs(jp[c] - xp[c]) > DELTA]
        if not in_question:
            break
    converged = not in_question
    ev = evidence_block(pool)
    evh = hashlib.sha256(ev.encode()).hexdigest()[:12]
    runs, waiting = [], None
    for r in range(1, JUDGE_RUNS + 1):
        try:
            j = cached_call(cache, client, f"judge:{r}:{evh}", judge_system(), ev, JUDGE_SCHEMA)
        except Pending as e:                          # in a batch round the five runs are asked for together
            waiting = e
            continue
        runs.append({c: clamp((j.get(c) or {}).get("p_met")) for c in CRITS})
    if waiting:
        raise waiting
    score = statistics.mean(min(run[c] for c in CRITS) for run in runs)
    jmean = {c: round(statistics.mean(run[c] for run in runs), 3) for c in CRITS}
    xmean = {c: round(statistics.mean(clamp((r.get(c) or {}).get("p_met")) for r in readings), 3) for c in CRITS}
    failed = [q for q in quotes if q["check"] == "not_found"]
    n_ans = (readings[-1].get("t1_n") or {}) if HAS_N else {}
    n_check = check_quote(n_ans.get("quote"), int(n_ans.get("page") or 0), pages) if n_ans.get("value", -1) >= 0 else "empty"
    reasons = []
    tm = title_match(title, raw)
    if tm < TITLE_MATCH:
        reasons.append("title not found on the first pages: check the PDF is this paper")
    if failed:
        reasons.append(f"{len(failed)} quote(s) not found")
    if not converged:
        reasons.append("did not converge")
    return {"record_id": rid, "status": "done", "score": round(score, 4), "converged": converged,
            "readings": len(readings), "judge": jmean, "extractor": xmean,
            "judge_check": judge_checks, "quotes": quotes, "evidence": {c: list(pool[c].values()) for c in CRITS},
            "reasons_extractor": {c: (readings[-1].get(c) or {}).get("reason", "") for c in CRITS},
            "t1_n": n_ans.get("value", -1), "t1_n_quote": n_ans.get("quote", ""), "t1_n_page": n_ans.get("page", 0),
            "t1_n_check": n_check, "quotes_total": len(quotes), "quotes_failed": len(failed),
            "title_match": round(tm, 2), "human_review": bool(reasons), "human_review_why": "; ".join(reasons)}


def batch_papers(papers, store_dir, prefix):
    """[(record id, title)] through the Batch API in rounds (fulltext_batch.py): a paper stops at the call it lacks, the
    calls of all papers go into batch jobs, and the papers are run again on the answers. Returns the results of the
    papers that came through; a paper a batch left open is not in the list and is for a live run."""
    from .fulltext_batch import rounds
    done = {}

    def build(col):
        for rid, title in papers:
            if rid in done:
                continue
            try:
                done[rid] = screen_paper(rid, title, col, store_dir)
            except Pending:
                pass
            except Exception as e:  # noqa: BLE001
                done[rid] = {"record_id": rid, "status": f"error: {str(e)[:80]}"}
    rounds(build, prefix, MODEL)
    return list(done.values())


def live_papers(papers, store_dir, workers=6):
    """[(record id, title)] with live calls, several papers at a time."""
    from concurrent.futures import ThreadPoolExecutor, as_completed
    if not papers:
        return []
    client, results = gemini_client(), []
    with ThreadPoolExecutor(max_workers=workers) as ex:
        futs = {ex.submit(screen_paper, rid, title, client, store_dir): rid for rid, title in papers}
        for n, f in enumerate(as_completed(futs), 1):
            try:
                results.append(f.result())
            except Exception as e:  # noqa: BLE001
                results.append({"record_id": futs[f], "status": f"error: {str(e)[:80]}"})
            if n % 10 == 0:
                print(f"   {n}/{len(papers)} papers", flush=True)
    return results


# ------------------------------------------------------------------ selection and run

def kept_with_text(tiers=(TIER,)):
    dec = [json.loads(l) for l in (SCREEN / "decisions.jsonl").open()]
    status = {r["rid"]: r for r in read_csv(PDFS / "status.csv")} if (PDFS / "status.csv").exists() else {}
    out, scanned, no_pdf = [], [], []
    for d in dec:
        if d.get("status") != "kept":
            continue
        if not any(t in (d.get("included_tiers") or "") or t in (d.get("fulltext_tiers") or "") for t in tiers):
            continue
        s = status.get(d["record_id"])
        if not (TXT / f"{d['record_id']}.txt").exists():
            no_pdf.append(d["record_id"])
        elif s and s.get("text_ok") == "0":
            scanned.append(d["record_id"])
        else:
            out.append(d)
    return out, scanned, no_pdf


def write_summary(results, store_dir):
    rows = []
    for r in results:
        if r.get("status") != "done":
            rows.append({"record_id": r["record_id"], "status": r.get("status"), "human_review": 1,
                         "human_review_why": r.get("status")})
            continue
        row = {"record_id": r["record_id"], "status": "done", "score": r["score"],
               "converged": int(r["converged"]), "readings": r["readings"],
               "quotes_total": r["quotes_total"], "quotes_failed": r["quotes_failed"],
               "t1_n": r["t1_n"], "t1_n_check": r["t1_n_check"],
               "human_review": int(r["human_review"]), "human_review_why": r["human_review_why"]}
        for c in CRITS:
            row[f"{c}_judge"] = r["judge"][c]
            row[f"{c}_extractor"] = r["extractor"][c]
        rows.append(row)
    cols = sorted({k for r in rows for k in r}, key=lambda k: (
        ["record_id", "status", "score", "human_review", "human_review_why", "converged", "readings",
         "quotes_total", "quotes_failed", "t1_n", "t1_n_check"] + [f"{c}_{s}" for c in CRITS for s in ("judge", "extractor")]).index(k))
    with (FULLTEXT / "fulltext_scores.csv").open("w", newline="") as f:
        w = csv.DictWriter(f, fieldnames=cols)
        w.writeheader()
        w.writerows(rows)
    with (FULLTEXT / "fulltext_scores.jsonl").open("w") as f:
        for r in results:
            f.write(json.dumps(r, ensure_ascii=False) + "\n")


def main() -> int:
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--ids", help="file of record ids (default: every kept record of the tier with usable text)")
    ap.add_argument("--limit", type=int)
    ap.add_argument("--workers", type=int, default=6)
    ap.add_argument("--write-prompt", action="store_true")
    ap.add_argument("--summary", action="store_true", help="rebuild the summary from the cache only")
    a = ap.parse_args()

    print(f"prompt written: {write_prompt_file().relative_to(ROOT)} (hash {prompt_hash()})")
    if a.write_prompt:
        return 0
    store_dir = STORE / f"{prompt_hash()}_{MODEL}"
    store_dir.mkdir(parents=True, exist_ok=True)
    recs, scanned, no_pdf = kept_with_text()
    if a.ids:
        want = {x.strip() for x in Path(a.ids).read_text().split() if x.strip()}
        recs = [r for r in recs if r["record_id"] in want]
        # ids asked for explicitly are read whatever the abstract decision was (audit reads,
        # judgements of excluded records), as long as their text is on disk
        have = {r["record_id"] for r in recs}
        by_id = {}
        for line in (SCREEN / "decisions.jsonl").open():
            d = json.loads(line)
            by_id[d["record_id"]] = d
        recs += [by_id[rid] for rid in sorted(want - have) if rid in by_id and (TXT / f"{rid}.txt").exists()]
    if a.limit:
        recs = recs[:a.limit]
    print(f"kept {TIER} records with usable text: {len(recs):,}; scanned (no text layer, to a human): "
          f"{len(scanned)}; no PDF yet: {len(no_pdf)}")
    if a.summary:
        client = None
    else:
        client = gemini_client()

    from concurrent.futures import ThreadPoolExecutor, as_completed
    results, errors = [], []

    def one(d):
        if a.summary:
            cache = Cache(store_dir / f"{d['record_id']}.jsonl")
            if not cache.calls:
                return {"record_id": d["record_id"], "status": "not_run"}
        return screen_paper(d["record_id"], d.get("title") or "", client, store_dir)

    done = 0
    with ThreadPoolExecutor(max_workers=1 if a.summary else a.workers) as ex:
        futs = {ex.submit(one, d): d["record_id"] for d in recs}
        for f in as_completed(futs):
            try:
                results.append(f.result())
            except Exception as e:
                errors.append((futs[f], str(e)[:160]))
                results.append({"record_id": futs[f], "status": f"error: {str(e)[:80]}"})
            done += 1
            if done % 10 == 0:
                print(f"   {done}/{len(recs)} papers", flush=True)
    results += [{"record_id": r, "status": "scanned"} for r in scanned]
    if a.ids or a.limit:
        # a partial run: merge into the existing summary instead of replacing it
        old = {}
        if (FULLTEXT / "fulltext_scores.jsonl").exists():
            for line in (FULLTEXT / "fulltext_scores.jsonl").open():
                r = json.loads(line)
                old[r["record_id"]] = r
        old.update({r["record_id"]: r for r in results})
        results = list(old.values())
    write_summary(results, store_dir)
    ok = [r for r in results if r.get("status") == "done"]
    print(f"done: {len(ok)} papers scored; human review flagged {sum(1 for r in ok if r['human_review'])}; "
          f"errors {len(errors)} -> {(FULLTEXT / 'fulltext_scores.csv').relative_to(ROOT)}")
    for rid, e in errors[:10]:
        print(f"   {rid}: {e}", file=sys.stderr)
    return 0


if __name__ == "__main__":
    sys.exit(main())
