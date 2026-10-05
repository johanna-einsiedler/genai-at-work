#!/usr/bin/env python3
"""LLM title/abstract screening, after Henninger et al. (2026), with repeated runs.

The criteria text (search/screening/criteria.md) is the system prompt, verbatim.
The model answers each criterion separately through a JSON schema; whether a
record is a T1 candidate is decided afterwards, in code, by a fixed rule
(evaluate.py) — so the decision rule is transparent and reportable.

Each record is screened `--runs` times (default 10). A record answered
inconsistently across runs is flagged for a human; that inconsistency is the
uncertainty measure.

    python3 -m scripts.screening.llm_screen --ids labels --runs 10          # labelled set, synchronous
    python3 -m scripts.screening.llm_screen --ids pool --runs 10 --batch --yes   # whole pool, Batches API
    python3 -m scripts.screening.llm_screen --ids pool --estimate           # cost only, no calls

Results are cached per (prompt hash, model, effort) under search/screening/llm/,
one JSONL line per run, so re-runs only fill what is missing and a prompt edit
starts a fresh, separately-recorded run.
"""

import argparse
import csv
import hashlib
import json
import sys
import time
from concurrent.futures import ThreadPoolExecutor, as_completed
from datetime import datetime, timezone
from pathlib import Path

import anthropic
from anthropic.types.message_create_params import MessageCreateParamsNonStreaming
from anthropic.types.messages.batch_create_params import Request

ROOT = Path(__file__).resolve().parents[2]
SCREEN = ROOT / "search" / "screening"
CRITERIA = SCREEN / "criteria.md"
MODEL = "claude-opus-5"
PRICE = {"claude-opus-5": (5.0, 25.0), "claude-sonnet-5": (2.0, 10.0),
         "claude-haiku-4-5": (1.0, 5.0)}           # $ per 1M input / output tokens

YN = ["yes", "no", "unclear"]
SCHEMA = {
    "type": "object",
    "properties": {
        "ai_as_treatment": {"type": "string", "enum": YN},
        "work_outcome": {"type": "string", "enum": YN},
        "per_person_or_team": {"type": "string", "enum": YN},
        "design": {"type": "string", "enum": [
            "rct_or_randomized", "lab_experiment", "field_experiment",
            "natural_or_quasi_experiment", "observational", "survey", "qualitative",
            "review_or_meta", "benchmark_or_model_evaluation", "theory_or_commentary",
            "other", "unclear"]},
        "n_participants": {"type": "integer"},
        # recorded, not a criterion: who did the task
        "participants": {"type": "string", "enum": [
            "workers_professionals", "students", "online_or_crowd_participants",
            "patients_or_consumers", "no_humans", "other", "unclear"]},
        "tier": {"type": "string", "enum": ["T1", "T2", "T3", "none", "unclear"]},
        "exclusion_code": {"type": "string", "enum": [
            "none", "E1_not_ai", "E2_no_human_work", "E10_ai_as_method",
            "E3_no_work_outcome", "E16_not_per_person_or_team", "E4_no_empirics",
            "E13_no_comparison_design",
            "E14_no_measure", "E15_not_labour_outcome"]},
        "rationale": {"type": "string"},
    },
    "required": ["ai_as_treatment", "work_outcome", "per_person_or_team", "design",
                 "n_participants", "participants", "tier", "exclusion_code", "rationale"],
    "additionalProperties": False,
}
INSTRUCTION = (
    "Screen the record below against the criteria. Judge each criterion separately "
    "from the title and abstract only. Keep the rationale to one or two sentences.")


def system_blocks(text):
    return [{"type": "text", "text": text, "cache_control": {"type": "ephemeral"}}]


def user_message(rec):
    ab = rec.get("abstract")
    body = f"Title: {rec.get('title') or ''}\n\n"
    body += f"Abstract: {ab}" if ab else \
        "Abstract: (not available — judge from the title; use 'unclear' where it cannot tell)"
    return f"{INSTRUCTION}\n\n{body}"


def params(rec, criteria_text, model, effort, max_tokens):
    return {
        "model": model,
        "max_tokens": max_tokens,
        "system": system_blocks(criteria_text),
        "messages": [{"role": "user", "content": user_message(rec)}],
        "output_config": {"effort": effort,
                          "format": {"type": "json_schema", "schema": SCHEMA}},
    }


def parse(msg):
    """Return (answer dict | None, error | None) from a Message."""
    if msg.stop_reason == "refusal":
        cat = getattr(getattr(msg, "stop_details", None), "category", None)
        return None, f"refusal:{cat}"
    if msg.stop_reason == "max_tokens":
        return None, "max_tokens"
    text = next((b.text for b in msg.content if b.type == "text"), None)
    if not text:
        return None, "no_text"
    try:
        return json.loads(text), None
    except json.JSONDecodeError as e:
        return None, f"bad_json:{e}"


# ------------------------------------------------------------------ records

def load_pool(tier):
    return {json.loads(l)["record_id"]: json.loads(l)
            for l in (SCREEN / f"{tier}_pool.jsonl").open()}


def select(tier, which):
    pool = load_pool(tier)
    if which == "pool":
        return list(pool.values())
    if which == "labels":
        ids = [r["record_id"] for r in csv.DictReader((SCREEN / f"{tier}_labels.csv").open())]
        return [pool[i] for i in ids if i in pool]
    ids = [x.strip() for x in Path(which).read_text().split() if x.strip()]
    return [pool[i] for i in ids if i in pool]


class Store:
    """Append-only run cache: one directory per (prompt, model, effort)."""

    def __init__(self, tier, prompt_hash, model, effort):
        self.dir = SCREEN / "llm" / tier / f"{prompt_hash}_{model}_{effort}"
        self.dir.mkdir(parents=True, exist_ok=True)
        (self.dir / "criteria.md").write_text(CRITERIA.read_text())

    def path(self, rid):
        return self.dir / f"{rid}.jsonl"

    def runs(self, rid):
        p = self.path(rid)
        if not p.exists():
            return []
        return [json.loads(l) for l in p.open()]

    def done(self, rid):
        return {r["run"] for r in self.runs(rid) if r.get("answer")}

    def add(self, rid, run, answer, error, usage):
        with self.path(rid).open("a") as f:
            f.write(json.dumps({"run": run, "answer": answer, "error": error,
                                "usage": usage,
                                "at": datetime.now(timezone.utc).isoformat(timespec="seconds")})
                    + "\n")


def usage_dict(u):
    return {k: getattr(u, k, 0) or 0 for k in
            ("input_tokens", "output_tokens", "cache_read_input_tokens",
             "cache_creation_input_tokens")}


# -------------------------------------------------------------------- runs

def run_sync(client, store, todo, criteria_text, model, effort, max_tokens, workers):
    """Synchronous calls with a small thread pool. Server-side refusal fallback on."""
    def one(rec, k):
        p = params(rec, criteria_text, model, effort, max_tokens)
        # Refusals are unlikely on abstracts, but a declined request should be
        # re-run on another model rather than silently lost.
        msg = client.beta.messages.create(
            betas=["server-side-fallback-2026-07-01"], fallbacks="default", **p)
        ans, err = parse(msg)
        return rec["record_id"], k, ans, err, usage_dict(msg.usage)

    n = 0
    with ThreadPoolExecutor(max_workers=workers) as ex:
        futs = [ex.submit(one, rec, k) for rec, k in todo]
        for fut in as_completed(futs):
            try:
                rid, k, ans, err, u = fut.result()
            except anthropic.APIStatusError as e:
                print(f"   API error {e.status_code}: {e.message}", file=sys.stderr)
                continue
            except anthropic.APIConnectionError as e:
                print(f"   connection error: {e}", file=sys.stderr)
                continue
            store.add(rid, k, ans, err, u)
            n += 1
            if n % 50 == 0:
                print(f"   {n}/{len(todo)} runs done")
    return n


def run_batch(client, store, todo, criteria_text, model, effort, max_tokens):
    """Batches API: half price, asynchronous. custom_id = <record_id>__r<run>."""
    reqs = [Request(custom_id=f"{rec['record_id']}__r{k}",
                    params=MessageCreateParamsNonStreaming(
                        **params(rec, criteria_text, model, effort, max_tokens)))
            for rec, k in todo]
    n = 0
    for i in range(0, len(reqs), 10000):
        batch = client.messages.batches.create(requests=reqs[i:i + 10000])
        (store.dir / "batches.txt").open("a").write(batch.id + "\n")
        print(f"   batch {batch.id}: {len(reqs[i:i + 10000])} requests submitted")
        while True:
            b = client.messages.batches.retrieve(batch.id)
            if b.processing_status == "ended":
                break
            c = b.request_counts
            print(f"   ... processing={c.processing} succeeded={c.succeeded} errored={c.errored}")
            time.sleep(60)
        for res in client.messages.batches.results(batch.id):
            rid, k = res.custom_id.rsplit("__r", 1)
            if res.result.type == "succeeded":
                msg = res.result.message
                ans, err = parse(msg)
                store.add(rid, int(k), ans, err, usage_dict(msg.usage))
                n += 1
            else:
                store.add(rid, int(k), None, f"batch:{res.result.type}", {})
    return n


# ------------------------------------------------------------------ costing

def estimate(client, recs, runs, criteria_text, model, effort, max_tokens, batch):
    """Token-count a sample of real requests; price the job before any spend."""
    sample = recs[:: max(1, len(recs) // 25)][:25]
    sys_toks = client.messages.count_tokens(
        model=model, system=system_blocks(criteria_text),
        messages=[{"role": "user", "content": "x"}]).input_tokens
    msg_toks = [client.messages.count_tokens(
        model=model, messages=[{"role": "user", "content": user_message(r)}]).input_tokens
        for r in sample]
    per_user = sum(msg_toks) / len(msg_toks)
    calls = len(recs) * runs
    out_guess = 600                     # JSON (~150) + low-effort thinking; checked after the smoke test
    pin, pout = PRICE.get(model, (5.0, 25.0))
    # System prompt cached after the first call: reads bill at ~0.1x input.
    cost = calls * (sys_toks * 0.1 * pin + per_user * pin + out_guess * pout) / 1e6
    if batch:
        cost *= 0.5
    print(f"   system prompt {sys_toks:,} tok (cached) + ~{per_user:,.0f} tok per record; "
          f"~{out_guess} output tok per call (assumed)")
    print(f"   {len(recs):,} records x {runs} runs = {calls:,} calls  ->  "
          f"~${cost:,.0f} with {model}{' via Batches API (-50%)' if batch else ''}")
    return cost


def main() -> int:
    ap = argparse.ArgumentParser(description=__doc__,
                                 formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--tier", default="T1")
    ap.add_argument("--ids", default="labels",
                    help="'labels' (the labelled set), 'pool' (everything), or a file of record_ids")
    ap.add_argument("--runs", type=int, default=10)
    ap.add_argument("--model", default=MODEL)
    ap.add_argument("--effort", default="low", choices=["low", "medium", "high", "xhigh", "max"])
    ap.add_argument("--max-tokens", type=int, default=4000)
    ap.add_argument("--batch", action="store_true", help="use the Batches API (half price, async)")
    ap.add_argument("--workers", type=int, default=6)
    ap.add_argument("--limit", type=int, help="only the first N records (smoke tests)")
    ap.add_argument("--estimate", action="store_true", help="print the cost estimate and stop")
    ap.add_argument("--yes", action="store_true", help="required to spend more than $5")
    a = ap.parse_args()

    criteria_text = CRITERIA.read_text()
    phash = hashlib.sha1((criteria_text + INSTRUCTION + json.dumps(SCHEMA, sort_keys=True))
                         .encode()).hexdigest()[:10]
    recs = select(a.tier, a.ids)
    if a.limit:
        recs = recs[:a.limit]
    store = Store(a.tier, phash, a.model, a.effort)
    todo = [(r, k) for r in recs for k in range(1, a.runs + 1)
            if k not in store.done(r["record_id"])]
    print(f"{a.tier} / {a.ids}: {len(recs):,} records, {len(todo):,} runs still to do "
          f"(prompt {phash}, {a.model}, effort {a.effort})")
    if not todo:
        return 0

    client = anthropic.Anthropic()
    cost = estimate(client, [r for r, _ in todo][:: a.runs] or recs, a.runs, criteria_text,
                    a.model, a.effort, a.max_tokens, a.batch)
    if a.estimate:
        return 0
    if cost > 5 and not a.yes:
        print("   estimated cost exceeds $5 — re-run with --yes to proceed", file=sys.stderr)
        return 3

    n = (run_batch if a.batch else run_sync)(
        client, store, todo, criteria_text, a.model, a.effort, a.max_tokens,
        *([] if a.batch else [a.workers]))
    print(f"done: {n:,} runs written to {store.dir.relative_to(ROOT)}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
