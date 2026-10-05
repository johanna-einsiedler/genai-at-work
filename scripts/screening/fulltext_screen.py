#!/usr/bin/env python3
"""Full-text screening: one Claude Opus 5.5 run per paper, evidence per criterion.

    python3 -m scripts.screening.fulltext_screen --init f0          # first full-text prompt
    python3 -m scripts.screening.fulltext_screen --prompt f0 --estimate
    python3 -m scripts.screening.fulltext_screen --prompt f0 --limit 3          # smoke test
    python3 -m scripts.screening.fulltext_screen --prompt f0 --batch --yes      # the whole set
    python3 -m scripts.screening.fulltext_screen --prompt f0 --mock             # no API

Input: search/screening/fulltext_set.csv (record_id, fulltext_tiers — written by
evaluate.py --pool) and the page-marked text files search/fulltext/txt/<rid>.txt
(zotero_import.py). Only the tiers that reached full text are assessed.

For every criterion the model returns an answer (true / false / unclear), an
uncertainty label (low / medium / high), a verbatim quote and the page it is on.
fulltext_review.py checks each quote against the page text, derives the verdicts
with the same rule as the abstract stage (common.decide) and builds the review
queues. Sample size is recorded (t1_n), never judged here.

Runs are cached under search/fulltext/llm/<hash>_<model>_<effort>/<rid>.jsonl,
one per paper, so a rerun only does what is missing.
"""

import argparse
import json
import os
import re
import sys
from pathlib import Path

if __package__ in (None, ""):
    sys.path.insert(0, str(Path(__file__).resolve().parents[2]))
    __package__ = "scripts.screening"

from .common import (ALL_CRITERIA, CRITERIA, PARTICIPANTS, SCREEN, TIERS, TRI,  # noqa: E402
                     load_pool, read_csv)
from .llm_screen import (PRICE, Store, _batches, _collect, _save_batches, parse,  # noqa: E402
                         system_blocks, usage_dict)
from .prompts import load_prompt, prompt_hash, write_prompt  # noqa: E402

ROOT = Path(__file__).resolve().parents[2]
# Mock runs point this at a scratch directory, like SCREENING_DIR for the abstract stage.
FULL = Path(os.environ.get("FULLTEXT_DIR") or ROOT / "search" / "fulltext")
TXT = FULL / "txt"
MODEL = "claude-opus-5-5"

OUTPUT_BLOCK = """## Output

You are reading the full text of the paper, with page markers "=== PAGE n ===". Assess only the
tiers named in the message; for every criterion of those tiers give:
- answer: "true" (met), "false" (clearly not met), "unclear" (the paper does not settle it);
- uncertainty: "low", "medium" or "high" — how likely you are to be wrong;
- quote: a verbatim passage from the paper that supports the answer (copy it exactly; no
  paraphrase, no ellipsis), and page: the number from the page marker it appears on.
For criteria of tiers not named, answer "unclear", uncertainty "high", empty quote, page 0.

t1_n: the analytic sample of human participants as an integer (-1 if not stated), with its own
quote and page. Do not apply any sample-size rule.
participants: who did the task. For T2 papers fill the measure fields; for T3 the design and data
source. language: of the full text. rationale: two or three sentences.
Do not decide a tier or an exclusion; both are derived in code from your answers.
"""

CRITERION = {"type": "object",
             "properties": {"answer": {"type": "string", "enum": list(TRI)},
                            "uncertainty": {"type": "string", "enum": ["low", "medium", "high"]},
                            "quote": {"type": "string"}, "page": {"type": "integer"}},
             "required": ["answer", "uncertainty", "quote", "page"], "additionalProperties": False}
SCHEMA = {
    "type": "object",
    "properties": {
        **{c: CRITERION for c in ALL_CRITERIA},
        "t1_n": {"type": "object",
                 "properties": {"value": {"type": "integer"}, "quote": {"type": "string"},
                                "page": {"type": "integer"}},
                 "required": ["value", "quote", "page"], "additionalProperties": False},
        "participants": {"type": "string", "enum": PARTICIPANTS},
        "t2_measure": {"type": "object",
                       "properties": {k: {"type": "string"} for k in
                                      ("measure_name", "how_built", "unit", "taxonomy",
                                       "coverage", "validated")},
                       "required": ["measure_name", "how_built", "unit", "taxonomy", "coverage",
                                    "validated"], "additionalProperties": False},
        "t3_design": {"type": "string", "enum": ["rct", "quasi_experiment", "panel_fixed_effects",
                                                 "cross_section", "descriptive", "other",
                                                 "not_assessed"]},
        "t3_data_source": {"type": "string"},
        "language": {"type": "string"},
        "rationale": {"type": "string"},
    },
    "required": ALL_CRITERIA + ["t1_n", "participants", "t2_measure", "t3_design",
                                "t3_data_source", "language", "rationale"],
    "additionalProperties": False,
}
INSTRUCTION = ("Screen this paper against the criteria for the tiers named below, from its full "
               "text. Quote the evidence for every answer with its page number.")


def request_hash(prompt_text):
    return prompt_hash(prompt_text, INSTRUCTION + json.dumps(SCHEMA, sort_keys=True))


# ------------------------------------------------------------------ inputs

def load_set(path=None):
    """{record_id: [tiers]} from fulltext_set.csv."""
    p = Path(path) if path else SCREEN / "fulltext_set.csv"
    if not p.exists():
        raise SystemExit(f"no {p}; run evaluate.py --pool first")
    return {r["record_id"]: [t for t in r["fulltext_tiers"].split("|") if t]
            for r in read_csv(p) if r.get("fulltext_tiers")}


def paper_text(rid, max_pages):
    """The page-marked text, truncated after max_pages with a note; None if absent."""
    p = TXT / f"{rid}.txt"
    if not p.exists():
        return None, {"pages_total": 0, "pages_sent": 0, "truncated": False, "chars": 0}
    text = p.read_text(encoding="utf-8", errors="replace").replace("\x00", "")
    parts = re.split(r"(?=\n=== PAGE \d+ ===\n)", text)
    pages = [x for x in parts if x.strip()]
    total = len(pages)
    if total > max_pages:
        pages = pages[:max_pages] + [f"\n[truncated: pages {max_pages + 1}-{total} omitted]\n"]
    out = "".join(pages)
    return out, {"pages_total": total, "pages_sent": min(total, max_pages),
                 "truncated": total > max_pages, "chars": len(out)}


def user_message(rec, tiers, text):
    return (f"{INSTRUCTION}\n\nTiers to assess: {', '.join(tiers)}\n"
            f"Title: {rec.get('title') or ''}\n\n=== FULL TEXT ===\n{text}")


def params(rec, tiers, text, prompt_text, model, effort, max_tokens):
    return {"model": model, "max_tokens": max_tokens, "system": system_blocks(prompt_text),
            "messages": [{"role": "user", "content": user_message(rec, tiers, text)}],
            "output_config": {"effort": effort,
                              "format": {"type": "json_schema", "schema": SCHEMA}}}


# -------------------------------------------------------------------- mock

def mock_answer(rec, tiers, text, k):
    """Fabricated evidence that exercises every review-queue reason."""
    pages = re.split(r"\n=== PAGE \d+ ===\n", text)[1:] or [""]
    first = " ".join(pages[0].split())[:160]
    third = " ".join((pages[2] if len(pages) > 2 else pages[0]).split())[:160]
    ans = {}
    for c in ALL_CRITERIA:
        t = c.split("_")[0].upper()
        if t not in tiers:
            ans[c] = {"answer": "unclear", "uncertainty": "high", "quote": "", "page": 0}
            continue
        ans[c] = {"answer": "true", "uncertainty": "low", "quote": first, "page": 1}
    tier_crit = [c for t in tiers for c in CRITERIA[t]]
    if k % 5 == 0:
        ans[tier_crit[0]]["uncertainty"] = "high"
    if k % 7 == 0:
        ans[tier_crit[1]].update(quote=third, page=1)          # wrong page: fails the check
    if k % 9 == 0:
        ans[tier_crit[2]]["answer"] = "false"                  # excluded
    if k % 11 == 0:
        ans[tier_crit[3]]["answer"] = "unclear"                # stays uncertain
    m = re.search(r"(\d[\d,]{1,6})\s+(participants|workers|employees|subjects)", text)
    n = int(m.group(1).replace(",", "")) if m else -1
    ans["t1_n"] = {"value": n, "quote": m.group(0) if m else "", "page": 1 if m else 0}
    ans["participants"] = "workers_professionals"
    ans["t2_measure"] = {k2: "" for k2 in ("measure_name", "how_built", "unit", "taxonomy",
                                            "coverage", "validated")}
    ans["t3_design"], ans["t3_data_source"] = "not_assessed", ""
    ans["language"], ans["rationale"] = "en", "mock"
    return ans


# ------------------------------------------------------------------ driver

def screen(ids_tiers, prompt, model=MODEL, effort="high", max_tokens=16000, max_pages=60,
           batch=False, mock=False, workers=3, yes=True, estimate_only=False, submit_only=False,
           no_wait=False, log=print):
    """One run per paper for the records in ids_tiers ({rid: [tiers]}); returns the Store."""
    pool = load_pool()
    store = Store(prompt, "mock" if mock else model, effort, root=FULL / "llm")
    store.phash = request_hash(prompt["text"])
    store.dir = (FULL / "llm") / f"{store.phash}_{'mock' if mock else model}_{effort}"
    store.dir.mkdir(parents=True, exist_ok=True)
    todo, no_text = [], []
    for rid, tiers in ids_tiers.items():
        if rid not in pool or 1 in store.done(rid):
            continue
        text, info = paper_text(rid, max_pages)
        if text is None:
            no_text.append(rid)
            continue
        todo.append((pool[rid], tiers, text, info))
    log(f"{len(ids_tiers):,} papers in the set, {len(todo):,} to screen, "
        f"{len(no_text):,} without a text file (prompt {prompt['version']} {store.phash}, "
        f"{'mock' if mock else model}, effort {effort})")
    if not todo:
        return store

    if mock:
        for k, (rec, tiers, text, info) in enumerate(todo, 1):
            store.add(rec["record_id"], 1, {**mock_answer(rec, tiers, text, k), "_input": info,
                                            "_tiers": tiers}, None, {"mock": True})
        log(f"done: {len(todo):,} mock papers written to {store.dir}")
        return store

    import anthropic
    client = anthropic.Anthropic(max_retries=5)
    # cost: a few long inputs priced from real token counts
    sample = todo[:: max(1, len(todo) // 5)][:5]
    toks = [client.messages.count_tokens(
        model=model, system=system_blocks(prompt["text"]),
        messages=[{"role": "user", "content": user_message(rec, tiers, text)}]).input_tokens
        for rec, tiers, text, _ in sample]
    pin, pout = PRICE.get(model, (5.0, 25.0))
    per_in, out_guess = sum(toks) / len(toks), 3000
    cost = len(todo) * (per_in * pin + out_guess * pout) / 1e6 * (0.5 if batch else 1)
    log(f"   ~{per_in:,.0f} input tok per paper (prompt cached), ~{out_guess} output assumed -> "
        f"~${cost:,.0f} for {len(todo):,} papers with {model}"
        f"{' via Batches API (-50%)' if batch else ''}")
    if estimate_only:
        return store
    if cost > 5 and not yes:
        raise SystemExit("estimated cost exceeds $5 — re-run with --yes to proceed")

    def build(rec, tiers, text):
        return params(rec, tiers, text, prompt["text"], model, effort, max_tokens)

    if batch:
        from anthropic.types.message_create_params import MessageCreateParamsNonStreaming
        from anthropic.types.messages.batch_create_params import Request
        entries = _batches(store)
        pending = set()
        for e in entries:
            if e["status"] != "submitted":
                continue
            b = client.messages.batches.retrieve(e["id"])
            if b.processing_status == "ended":
                _collect(client, store, e)
                log(f"   collected batch {e['id']}")
            else:
                pending.update(e["custom_ids"])
        _save_batches(store, entries)
        reqs = [Request(custom_id=f"{rec['record_id']}__r1",
                        params=MessageCreateParamsNonStreaming(**build(rec, tiers, text)))
                for rec, tiers, text, _ in todo if f"{rec['record_id']}__r1" not in pending]
        for i in range(0, len(reqs), 10000):
            chunk = reqs[i:i + 10000]
            b = client.messages.batches.create(requests=chunk)
            entries.append({"id": b.id, "n": len(chunk), "status": "submitted",
                            "custom_ids": [r["custom_id"] for r in chunk]})
            _save_batches(store, entries)
            log(f"   batch {b.id}: {len(chunk)} papers submitted")
        if submit_only or no_wait:
            log("   not waiting; rerun the same command to collect the results")
            return store
        import time
        while any(e["status"] == "submitted" for e in entries):
            time.sleep(120)
            for e in entries:
                if e["status"] == "submitted" and \
                        client.messages.batches.retrieve(e["id"]).processing_status == "ended":
                    _collect(client, store, e)
                    _save_batches(store, entries)
                    log(f"   collected batch {e['id']}")
        return store

    from concurrent.futures import ThreadPoolExecutor, as_completed

    def one(rec, tiers, text, info):
        with client.messages.stream(**build(rec, tiers, text)) as s:
            msg = s.get_final_message()
        ans, err = parse(msg)
        if ans:
            ans["_input"], ans["_tiers"] = info, tiers
        return rec["record_id"], ans, err, usage_dict(msg.usage)

    n = 0
    with ThreadPoolExecutor(max_workers=workers) as ex:
        futs = [ex.submit(one, *x) for x in todo]
        for fut in as_completed(futs):
            try:
                rid, ans, err, u = fut.result()
            except (anthropic.APIStatusError, anthropic.APIConnectionError) as e:
                log(f"   API error: {e}")
                continue
            store.add(rid, 1, ans, err, u)
            n += 1
            if n % 10 == 0:
                log(f"   {n}/{len(todo)} papers done")
    log(f"done: {n:,} papers written to {store.dir}")
    return store


def screen_one(rec, tiers, text, prompt, model=MODEL, effort="high", max_tokens=16000):
    """A single synchronous call; used by the tuning loop and smoke tests."""
    import anthropic
    client = anthropic.Anthropic(max_retries=5)
    with client.messages.stream(**params(rec, tiers, text, prompt["text"], model, effort,
                                         max_tokens)) as s:
        msg = s.get_final_message()
    return parse(msg)


# ------------------------------------------------------- tuning-loop adapter

class TuningStage:
    """What tune_prompt.py needs from the full-text stage.

    Sample and reference labels live under search/fulltext/: validation_sample.csv
    (record_id, split, tiers) from fulltext_review.py and labels_reference.csv from
    adjudicate.py run on the two reviewers' validation sheets.
    """

    def __init__(self, args):
        self.args = args
        self.set = load_set()

    def sample_and_reference(self):
        sample = {r["record_id"]: dict(r, weight=1.0) for r in read_csv(FULL / "validation_sample.csv")}
        ref_path = FULL / "labels_reference.csv"
        reference = {r["record_id"]: r for r in read_csv(ref_path)} if ref_path.exists() else {}
        return sample, reference

    def screen_and_decide(self, prompt, ids):
        from .fulltext_review import decisions_from_store
        store = screen({rid: self.set[rid] for rid in ids if rid in self.set}, prompt,
                       model=self.args.model, effort="high", mock=self.args.mock,
                       batch=self.args.batch, log=lambda s: print("   " + s))
        return decisions_from_store(store.dir)

    def extra_for_agent(self, ids):
        """Uncertainty labels and failed quotes, per record, for the agent's input."""
        from .fulltext_review import quote_report
        return quote_report(ids)


def main() -> int:
    ap = argparse.ArgumentParser(description=__doc__,
                                 formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--init", metavar="VERSION", help="write the first full-text prompt (e.g. f0) "
                                                       "from the best abstract prompt's Guidance")
    ap.add_argument("--from-prompt", default=None, help="with --init: abstract prompt to copy Guidance from")
    ap.add_argument("--prompt", help="full-text prompt version, e.g. f0")
    ap.add_argument("--set", help="CSV of record_id, fulltext_tiers (default: fulltext_set.csv)")
    ap.add_argument("--ids", help="only these ids (file or CSV with record_id)")
    ap.add_argument("--limit", type=int)
    ap.add_argument("--model", default=MODEL)
    ap.add_argument("--effort", default="high", choices=["low", "medium", "high", "xhigh", "max"])
    ap.add_argument("--max-tokens", type=int, default=16000)
    ap.add_argument("--max-pages", type=int, default=60)
    ap.add_argument("--workers", type=int, default=3)
    ap.add_argument("--batch", action="store_true")
    ap.add_argument("--submit-only", action="store_true")
    ap.add_argument("--no-wait", action="store_true")
    ap.add_argument("--estimate", action="store_true")
    ap.add_argument("--mock", action="store_true")
    ap.add_argument("--yes", action="store_true")
    a = ap.parse_args()

    if a.init:
        guidance = ""
        if a.from_prompt:
            guidance = load_prompt(a.from_prompt)["guidance"]
        p = write_prompt(a.init, guidance, parent=a.from_prompt,
                         note="full-text prompt: criteria + abstract Guidance + evidence output rules",
                         output=OUTPUT_BLOCK)
        print(f"wrote {p}")
        return 0
    if not a.prompt:
        ap.error("--prompt is required (or --init)")
    prompt = load_prompt(a.prompt)
    ids_tiers = load_set(a.set)
    if a.ids:
        p = Path(a.ids)
        want = {r["record_id"] for r in read_csv(p)} if p.suffix.lower() == ".csv" else \
            {x.strip() for x in p.read_text().split() if x.strip()}
        ids_tiers = {k: v for k, v in ids_tiers.items() if k in want}
    if a.limit:
        ids_tiers = dict(list(ids_tiers.items())[:a.limit])
    screen(ids_tiers, prompt, model=a.model, effort=a.effort, max_tokens=a.max_tokens,
           max_pages=a.max_pages, batch=a.batch, mock=a.mock, workers=a.workers, yes=a.yes,
           estimate_only=a.estimate, submit_only=a.submit_only, no_wait=a.no_wait)
    return 0


if __name__ == "__main__":
    sys.exit(main())
