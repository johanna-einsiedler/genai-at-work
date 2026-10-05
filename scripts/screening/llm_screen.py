#!/usr/bin/env python3
"""LLM title/abstract screening, after Henninger et al. (2026), with repeated runs.

The system prompt is a versioned prompt file (search/screening/prompts/<v>.md):
the criteria verbatim, a Guidance block the tuning loop may rewrite, and the
output rules. The model answers every criterion of every tier separately
(true / false / unclear) through a JSON schema; verdicts are derived afterwards
in code by one fixed rule (common.decide), so the rule is transparent and
reportable.

Each record is screened `--runs` times (default 5). Disagreement across runs
makes a criterion "unclear", which keeps the paper in (evaluate.py).

    python3 -m scripts.screening.llm_screen --prompt v0 --ids labels            # labelled set
    python3 -m scripts.screening.llm_screen --prompt v0 --ids labels --mock     # no API: fabricated answers
    python3 -m scripts.screening.llm_screen --prompt v3 --ids pool --estimate   # cost only
    python3 -m scripts.screening.llm_screen --prompt v3 --ids pool --batch --yes   # whole pool, Batches API
    python3 -m scripts.screening.llm_screen --prompt v3 --ids pool --batch --submit-only  # submit, collect later

Results are cached per (prompt hash, model, effort) under search/screening/llm/,
one JSONL line per run, so re-runs only fill what is missing and a prompt edit
starts a fresh, separately recorded run. Submitted batches are logged in
batches.jsonl and collected on the next invocation if the process is killed.
"""

import argparse
import json
import random
import sys
import time
from concurrent.futures import ThreadPoolExecutor, as_completed
from datetime import datetime, timezone
from pathlib import Path

if __package__ in (None, ""):
    sys.path.insert(0, str(Path(__file__).resolve().parents[2]))
    __package__ = "scripts.screening"

from .common import (ALL_CRITERIA, PARTICIPANTS, SCREEN, TRI, load_pool,  # noqa: E402
                     load_reference, load_sample, read_csv)
from .prompts import approvals, load_prompt, prompt_hash  # noqa: E402

ROOT = Path(__file__).resolve().parents[2]
MODEL = "claude-opus-5-5"
# $ per 1M input / output tokens, for the estimate only. Check against the
# current price list before a large run; the estimate is printed before any spend.
PRICE = {"claude-opus-5-5": (5.0, 25.0), "claude-opus-5": (5.0, 25.0),
         "claude-sonnet-5-5": (3.0, 15.0), "claude-sonnet-5": (2.0, 10.0),
         "claude-haiku-4-5": (1.0, 5.0)}

SCHEMA = {
    "type": "object",
    "properties": {**{c: {"type": "string", "enum": list(TRI)} for c in ALL_CRITERIA},
                   "t1_n": {"type": "integer"},
                   "participants": {"type": "string", "enum": PARTICIPANTS},
                   "rationale": {"type": "string"}},
    "required": ALL_CRITERIA + ["t1_n", "participants", "rationale"],
    "additionalProperties": False,
}
INSTRUCTION = (
    "Screen the record below against the criteria. Judge each criterion separately "
    "from the title and abstract only. Keep the rationale to one or two sentences.")


def request_hash(prompt_text):
    """Everything that shapes a request: prompt text, instruction, schema."""
    return prompt_hash(prompt_text, INSTRUCTION + json.dumps(SCHEMA, sort_keys=True))


def system_blocks(text):
    return [{"type": "text", "text": text, "cache_control": {"type": "ephemeral"}}]


def user_message(rec):
    ab = rec.get("abstract")
    body = f"Title: {rec.get('title') or ''}\n\n"
    body += f"Abstract: {ab}" if ab else \
        "Abstract: (not available — judge from the title; use 'unclear' where it cannot tell)"
    return f"{INSTRUCTION}\n\n{body}"


def params(rec, prompt_text, model, effort, max_tokens):
    return {
        "model": model,
        "max_tokens": max_tokens,
        "system": system_blocks(prompt_text),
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


def usage_dict(u):
    return {k: getattr(u, k, 0) or 0 for k in
            ("input_tokens", "output_tokens", "cache_read_input_tokens",
             "cache_creation_input_tokens")}


# ------------------------------------------------------------------ records

def select(which, splits=None):
    """'labels' (the labelled sample, optionally some splits), 'pool', or a file of ids."""
    pool = load_pool()
    if which == "pool":
        return list(pool.values())
    if which == "labels":
        sample = load_sample()
        ids = [rid for rid, r in sample.items() if not splits or r["split"] in splits]
        return [pool[i] for i in ids if i in pool]
    p = Path(which)
    if p.suffix.lower() == ".csv":
        ids = [r["record_id"] for r in read_csv(p)]
    else:
        ids = [x.strip() for x in p.read_text().split() if x.strip()]
    return [pool[i] for i in ids if i in pool]


class Store:
    """Append-only run cache: one directory per (prompt, model, effort)."""

    def __init__(self, prompt, model, effort, root=None):
        self.phash = request_hash(prompt["text"])
        self.dir = (root or SCREEN / "llm") / f"{self.phash}_{model}_{effort}"
        self.dir.mkdir(parents=True, exist_ok=True)
        (self.dir / "prompt.md").write_text(prompt["text"], encoding="utf-8")
        (self.dir / "meta.json").write_text(json.dumps(
            {"prompt_version": prompt["version"], "hash": self.phash, "model": model,
             "effort": effort, "schema": SCHEMA, "instruction": INSTRUCTION}, indent=1))

    def path(self, rid):
        return self.dir / f"{rid}.jsonl"

    def runs(self, rid):
        p = self.path(rid)
        if not p.exists():
            return []
        return [json.loads(l) for l in p.open(encoding="utf-8")]

    def done(self, rid, retry_errors=False):
        """Run numbers already settled: answered, or failed in a way a retry will not fix."""
        return {r["run"] for r in self.runs(rid)
                if r.get("answer") or (r.get("error") and not retry_errors)}

    def add(self, rid, run, answer, error, usage):
        with self.path(rid).open("a", encoding="utf-8") as f:
            f.write(json.dumps({"run": run, "answer": answer, "error": error,
                                "usage": usage,
                                "at": datetime.now(timezone.utc).isoformat(timespec="seconds")},
                               ensure_ascii=False) + "\n")

    def record_ids(self):
        return [p.stem for p in self.dir.glob("*.jsonl") if p.name != "batches.jsonl"]


# -------------------------------------------------------------------- mock

def mock_answer(rec, run, phash, reference=None):
    """Fabricated answer: follows the reference label with p=0.9 where one exists."""
    rng = random.Random(f"{rec['record_id']}|{run}|{phash}")
    ref = (reference or {}).get(rec["record_id"])
    ans = {}
    for c in ALL_CRITERIA:
        if ref and (ref.get(c) or "").strip():
            v = {"t": "true", "f": "false", "u": "unclear"}[ref[c].strip().lower()[0]]
            ans[c] = v if rng.random() < 0.9 else rng.choice(TRI)
        else:
            ans[c] = rng.choices(TRI, weights=[0.2, 0.6, 0.2])[0]
    ans["t1_n"] = int(ref["t1_n"]) if ref and (ref.get("t1_n") or "").strip() else \
        rng.choice([-1, -1, -1, 60, 150, 400])
    ans["participants"] = (ref.get("participants") or "unclear") if ref else rng.choice(PARTICIPANTS)
    ans["rationale"] = "mock"
    return ans


def run_mock(store, todo):
    reference = load_reference()
    for rec, k in todo:
        store.add(rec["record_id"], k, mock_answer(rec, k, store.phash, reference), None,
                  {"input_tokens": 0, "output_tokens": 0, "cache_read_input_tokens": 0,
                   "cache_creation_input_tokens": 0, "mock": True})
    return len(todo)


# -------------------------------------------------------------------- runs

def run_sync(client, store, todo, prompt_text, model, effort, max_tokens, workers):
    """Synchronous calls with a small thread pool. Transient API errors are not
    stored, so the next invocation retries them; refusals and malformed output
    are stored with their error."""
    import anthropic

    def one(rec, k):
        msg = client.messages.create(**params(rec, prompt_text, model, effort, max_tokens))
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


def _batches(store):
    p = store.dir / "batches.jsonl"
    return [json.loads(l) for l in p.open()] if p.exists() else []


def _save_batches(store, entries):
    with (store.dir / "batches.jsonl").open("w") as f:
        for e in entries:
            f.write(json.dumps(e) + "\n")


def _collect(client, store, entry):
    n = 0
    for res in client.messages.batches.results(entry["id"]):
        rid, k = res.custom_id.rsplit("__r", 1)
        if res.result.type == "succeeded":
            msg = res.result.message
            ans, err = parse(msg)
            store.add(rid, int(k), ans, err, usage_dict(msg.usage))
        else:
            store.add(rid, int(k), None, f"batch:{res.result.type}", {})
        n += 1
    entry["status"] = "collected"
    return n


def run_batch(client, store, todo, prompt_text, model, effort, max_tokens,
              submit_only=False, no_wait=False):
    """Batches API: half price, asynchronous. custom_id = <record_id>__r<run>.

    Submitted batches are logged in batches.jsonl; a later invocation collects
    what has finished, so a killed process loses nothing."""
    from anthropic.types.message_create_params import MessageCreateParamsNonStreaming
    from anthropic.types.messages.batch_create_params import Request

    entries, n = _batches(store), 0
    pending_ids = set()
    for e in entries:                       # earlier submissions
        if e["status"] != "submitted":
            continue
        b = client.messages.batches.retrieve(e["id"])
        if b.processing_status == "ended":
            n += _collect(client, store, e)
            print(f"   collected batch {e['id']} ({e['n']} requests)")
        else:
            pending_ids.update(e["custom_ids"])
            print(f"   batch {e['id']} still processing ({e['n']} requests)")
    _save_batches(store, entries)
    todo = [(rec, k) for rec, k in todo if f"{rec['record_id']}__r{k}" not in pending_ids]

    reqs = [Request(custom_id=f"{rec['record_id']}__r{k}",
                    params=MessageCreateParamsNonStreaming(
                        **params(rec, prompt_text, model, effort, max_tokens)))
            for rec, k in todo]
    for i in range(0, len(reqs), 10000):
        chunk = reqs[i:i + 10000]
        batch = client.messages.batches.create(requests=chunk)
        entries.append({"id": batch.id, "n": len(chunk), "status": "submitted",
                        "custom_ids": [r["custom_id"] for r in chunk],
                        "at": datetime.now(timezone.utc).isoformat(timespec="seconds")})
        _save_batches(store, entries)
        print(f"   batch {batch.id}: {len(chunk)} requests submitted")
    if submit_only or no_wait:
        print("   not waiting; rerun the same command to collect the results")
        return n
    while any(e["status"] == "submitted" for e in entries):
        time.sleep(60)
        for e in entries:
            if e["status"] != "submitted":
                continue
            b = client.messages.batches.retrieve(e["id"])
            if b.processing_status == "ended":
                n += _collect(client, store, e)
                _save_batches(store, entries)
                print(f"   collected batch {e['id']}")
            else:
                c = b.request_counts
                print(f"   {e['id']}: processing={c.processing} succeeded={c.succeeded} "
                      f"errored={c.errored}")
    return n


# ------------------------------------------------------------------ costing

def estimate(client, recs, runs, prompt_text, model, effort, max_tokens, batch, offline=False):
    """Token-count a sample of real requests; price the job before any spend."""
    sample = recs[:: max(1, len(recs) // 25)][:25]
    if offline or client is None:
        sys_toks = len(prompt_text) // 4
        per_user = sum(len(user_message(r)) for r in sample) / max(len(sample), 1) / 4
        note = " (offline estimate: chars/4)"
    else:
        sys_toks = client.messages.count_tokens(
            model=model, system=system_blocks(prompt_text),
            messages=[{"role": "user", "content": "x"}]).input_tokens
        msg_toks = [client.messages.count_tokens(
            model=model, messages=[{"role": "user", "content": user_message(r)}]).input_tokens
            for r in sample]
        per_user = sum(msg_toks) / len(msg_toks)
        note = ""
    calls = len(recs) * runs
    out_guess = 600                     # JSON (~200) + low-effort thinking; check after a smoke test
    pin, pout = PRICE.get(model, (5.0, 25.0))
    # System prompt cached after the first call: reads bill at ~0.1x input.
    cost = calls * (sys_toks * 0.1 * pin + per_user * pin + out_guess * pout) / 1e6
    if batch:
        cost *= 0.5
    print(f"   system prompt {sys_toks:,} tok (cached) + ~{per_user:,.0f} tok per record; "
          f"~{out_guess} output tok per call (assumed){note}")
    print(f"   {len(recs):,} records x {runs} runs = {calls:,} calls  ->  "
          f"~${cost:,.0f} with {model}{' via Batches API (-50%)' if batch else ''}")
    return cost


# ------------------------------------------------------------------- driver

def screen(records, prompt, runs=5, model=MODEL, effort="low", max_tokens=4000, batch=False,
           mock=False, workers=6, retry_errors=False, submit_only=False, no_wait=False,
           yes=True, estimate_only=False, log=print):
    """Run what is missing for `records` under `prompt`; returns the Store."""
    store = Store(prompt, "mock" if mock else model, effort)
    todo = [(r, k) for r in records for k in range(1, runs + 1)
            if k not in store.done(r["record_id"], retry_errors)]
    log(f"{len(records):,} records, {len(todo):,} runs still to do "
        f"(prompt {prompt['version']} {store.phash}, {'mock' if mock else model}, effort {effort})")
    if not todo:
        return store
    if mock:
        n = run_mock(store, todo)
        log(f"done: {n:,} mock runs written to {store.dir}")
        return store

    import anthropic
    client = anthropic.Anthropic(max_retries=5)
    cost = estimate(client, [r for r, _ in todo][:: runs] or records, runs, prompt["text"],
                    model, effort, max_tokens, batch)
    if estimate_only:
        return store
    if cost > 5 and not yes:
        raise SystemExit("estimated cost exceeds $5 — re-run with --yes to proceed")
    if batch:
        n = run_batch(client, store, todo, prompt["text"], model, effort, max_tokens,
                      submit_only=submit_only, no_wait=no_wait)
    else:
        n = run_sync(client, store, todo, prompt["text"], model, effort, max_tokens, workers)
    log(f"done: {n:,} runs written to {store.dir}")
    return store


def main() -> int:
    ap = argparse.ArgumentParser(description=__doc__,
                                 formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--prompt", required=True, help="prompt version, e.g. v0")
    ap.add_argument("--ids", default="labels",
                    help="'labels' (the labelled sample), 'pool' (everything), or a file of ids")
    ap.add_argument("--split", help="with --ids labels: comma-separated splits, e.g. tune_seen,tune_dev")
    ap.add_argument("--runs", type=int, default=5)
    ap.add_argument("--model", default=MODEL)
    ap.add_argument("--effort", default="low", choices=["low", "medium", "high", "xhigh", "max"])
    ap.add_argument("--max-tokens", type=int, default=4000)
    ap.add_argument("--batch", action="store_true", help="use the Batches API (half price, async)")
    ap.add_argument("--submit-only", action="store_true", help="with --batch: submit and exit")
    ap.add_argument("--no-wait", action="store_true", help="with --batch: collect what is done, do not poll")
    ap.add_argument("--workers", type=int, default=6)
    ap.add_argument("--limit", type=int, help="only the first N records (smoke tests)")
    ap.add_argument("--retry-errors", action="store_true", help="redo runs stored with an error")
    ap.add_argument("--estimate", action="store_true", help="print the cost estimate and stop")
    ap.add_argument("--offline", action="store_true", help="with --estimate: no API call (chars/4)")
    ap.add_argument("--mock", action="store_true", help="no API: fabricated answers, for tests")
    ap.add_argument("--yes", action="store_true", help="required to spend more than $5")
    a = ap.parse_args()

    prompt = load_prompt(a.prompt)
    if a.ids == "pool" and not approvals(a.prompt) and not a.mock:
        print(f"WARNING: prompt {a.prompt} has no recorded human approval "
              f"(python3 -m scripts.screening.prompts --approve {a.prompt} --by <initials>)",
              file=sys.stderr)
    recs = select(a.ids, a.split.split(",") if a.split else None)
    if a.limit:
        recs = recs[:a.limit]
    if a.estimate and a.offline:
        estimate(None, recs, a.runs, prompt["text"], a.model, a.effort, a.max_tokens, a.batch,
                 offline=True)
        return 0
    screen(recs, prompt, runs=a.runs, model=a.model, effort=a.effort, max_tokens=a.max_tokens,
           batch=a.batch, mock=a.mock, workers=a.workers, retry_errors=a.retry_errors,
           submit_only=a.submit_only, no_wait=a.no_wait, yes=a.yes, estimate_only=a.estimate)
    return 0


if __name__ == "__main__":
    sys.exit(main())
