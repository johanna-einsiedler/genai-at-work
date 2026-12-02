#!/usr/bin/env python3
"""Batch runs of the cached model calls (the Gemini Batch API: half the standard price, answers within a day).

A script that makes cached calls (task_label.py, pairwise.py) collects them instead of calling: with --batch NAME it
runs its flow against a Collector in place of the client; cached_call records every call the cache does not hold and
answers {} (the flow runs through, nothing is written), and the script submits the requests as one batch job under
NAME. --collect NAME later writes the job's answers into the same cache files, so the script's ordinary run finds them
and makes no call. A flow whose second step depends on the first (task_label's third run on a disagreement) is
submitted twice: the second job holds only the calls the first one's answers made necessary.

    python3 -m scripts.extraction.batch --list
    python3 -m scripts.extraction.batch --status NAME
    python3 -m scripts.extraction.batch --collect NAME        # answers into the caches; errors listed, cost at batch rates

Manifests under labeling/llm/batches/NAME.json: the job's name, the model, the thinking budget, one line per request
(cache file and key); the cache records carry "batch": NAME.
"""
import argparse
import json
import sys
import threading
import time
from pathlib import Path

if __package__ in (None, ""):
    sys.path.insert(0, str(Path(__file__).resolve().parents[2]))
    __package__ = "scripts.extraction"

from .llm import PRICE, Cache, client as make_client  # noqa: E402
from ..paths import ROOT  # noqa: E402

MANIFESTS = ROOT / "labeling" / "llm" / "batches"


class Collector:
    """Stands in for the client: cached_call hands it every call the cache does not hold and answers {}."""

    def __init__(self, strict=False):
        self.strict = strict                        # cached_call raises Pending instead of answering {}: for flows in rounds
        self.requests = []
        self._seen = set()
        self._lock = threading.Lock()

    def collect_request(self, cache, key, system, user, schema, max_tokens):
        with self._lock:
            k = (str(cache.path), key)
            if k in self._seen:
                return
            self._seen.add(k)
            from .llm import input_hash
            self.requests.append({"cache": str(cache.path), "key": key, "system": system, "user": user, "schema": schema, "max_tokens": max_tokens,
                                  "input": input_hash(system, user, schema)})


def now():
    return time.strftime("%Y-%m-%dT%H:%M:%S")


def typed_schema(js):
    """The JSON schema as the API's typed Schema. In batch jobs gemini-4-neon ignored a nested `response_json_schema` (an array of
    objects came back as an empty list, every time; live calls with the same request were fine), while the typed
    `response_schema` holds (diagnostic batches of 27 Nov 2026), so batch requests carry the typed form."""
    from google.genai import types
    t = js.get("type")
    kw = {}
    if isinstance(t, (list, tuple)):                 # ["number", "null"]: the other type, nullable (a list was passed on as an invalid type)
        rest = [x for x in t if x != "null"]
        if len(rest) != 1:
            raise ValueError(f"a schema type list the batch form cannot carry: {t}")
        if "null" in t:
            kw["nullable"] = True
        t = rest[0]
    if t:
        kw["type"] = str(t).upper()
    if js.get("nullable"):
        kw["nullable"] = True
    if js.get("properties"):
        kw["properties"] = {k: typed_schema(v) for k, v in js["properties"].items()}
        kw["property_ordering"] = list(js["properties"])
    if js.get("items"):
        kw["items"] = typed_schema(js["items"])
    for k in ("required", "enum", "description"):
        if js.get(k):
            kw[k] = js[k]
    return types.Schema(**kw)


def conforms(v, js):
    """Does an answer have the schema's shape (objects with their required keys, lists of the item type, the scalar types)?
    A flow in rounds builds its next call on the answer, so an answer of another shape is refused, not stored."""
    t = js.get("type")
    if isinstance(t, (list, tuple)):
        if v is None:
            return "null" in t
        t = next((x for x in t if x != "null"), None)
    if v is None:
        return bool(js.get("nullable"))
    if t == "object":
        return isinstance(v, dict) and all(k in v for k in js.get("required") or []) and all(conforms(v[k], sub) for k, sub in (js.get("properties") or {}).items() if k in v)
    if t == "array":
        return isinstance(v, list) and all(conforms(x, js.get("items") or {}) for x in v)
    if t == "string":
        return isinstance(v, str)
    if t == "integer":
        return (isinstance(v, int) and not isinstance(v, bool)) or (isinstance(v, float) and v.is_integer())
    if t == "number":
        return isinstance(v, (int, float)) and not isinstance(v, bool)
    if t == "boolean":
        return isinstance(v, bool)
    return True


def submit(collector, model, name, thinking_budget=None, keep_schema=False):
    """One batch job for the collected requests; the manifest written under labeling/llm/batches/."""
    if not collector.requests:
        print("nothing to submit: every call is cached")
        return None
    MANIFESTS.mkdir(parents=True, exist_ok=True)
    mf = MANIFESTS / f"{name}.json"
    if mf.exists():
        raise SystemExit(f"batch {name} exists ({mf}); pick another name")
    reqs = []
    for r in collector.requests:
        cfg = {"system_instruction": r["system"], "response_mime_type": "application/json", "response_schema": typed_schema(r["schema"]),
               "max_output_tokens": r["max_tokens"]}
        if thinking_budget is not None:
            cfg["thinking_config"] = {"thinking_budget": thinking_budget}
        reqs.append({"contents": [{"role": "user", "parts": [{"text": r["user"]}]}], "config": cfg})
    size = sum(len(r["system"]) + len(r["user"]) for r in collector.requests)
    client = make_client()                          # kept in scope: a temporary client is closed before the request returns
    job = client.batches.create(model=model, src=reqs, config={"display_name": name})
    manifest = {"name": name, "job": job.name, "model": model, "thinking_budget": thinking_budget, "submitted_at": now(),
                "state": str(job.state), "requests": [{"cache": r["cache"], "key": r["key"], "input": r.get("input"), **({"schema": r["schema"]} if keep_schema else {}),
                                                       "items_are_objects": {k: True for k, v in (r["schema"].get("properties") or {}).items()
                                                                             if v.get("type") == "array" and (v.get("items") or {}).get("type") == "object"}}
                                                      for r in collector.requests]}
    mf.write_text(json.dumps(manifest, indent=1), encoding="utf-8")
    print(f"batch {name}: {len(reqs)} requests ({size / 1e6:.1f} MB of text) on {model} -> {job.name} ({job.state}); manifest {mf.relative_to(ROOT)}")
    return manifest


def load(name):
    return json.loads((MANIFESTS / f"{name}.json").read_text(encoding="utf-8"))


def status(name):
    m = load(name)
    client = make_client(); job = client.batches.get(name=m["job"])
    print(f"{name}: {job.state} ({len(m['requests'])} requests, submitted {m['submitted_at']}, collected {m.get('collected_at') or 'no'})")
    return str(job.state)


def usage_of(resp):
    u = getattr(resp, "usage_metadata", None)
    return {"input_tokens": getattr(u, "prompt_token_count", 0) or 0, "output_tokens": getattr(u, "candidates_token_count", 0) or 0,
            "thinking_tokens": getattr(u, "thoughts_token_count", 0) or 0, "model_version": getattr(resp, "model_version", None)}


def collect(name, empty_lists_ok=False):
    """The job's answers into the caches the requests came from. `empty_lists_ok`: an empty list of objects is an answer
    (the sample-size gate's `studies` for a paper with no study of the kind), not the sign of an ignored schema."""
    m = load(name)
    client = make_client(); job = client.batches.get(name=m["job"])
    state = str(job.state)
    if not state.endswith("SUCCEEDED"):
        print(f"{name}: {state}; nothing collected" + (f" ({job.error})" if getattr(job, "error", None) else ""))
        return 1
    responses = (job.dest.inlined_responses if job.dest else None) or []
    if len(responses) != len(m["requests"]):
        raise SystemExit(f"{name}: {len(responses)} responses for {len(m['requests'])} requests")
    caches, ok, had, errors, usage = {}, 0, 0, [], {"input_tokens": 0, "output_tokens": 0, "thinking_tokens": 0}
    for r, resp in zip(m["requests"], responses):
        cache = caches.get(r["cache"]) or caches.setdefault(r["cache"], Cache(Path(r["cache"])))
        if cache.get(r["key"]):
            had += 1
            continue
        if resp.error or resp.response is None:
            errors.append((r["key"], str(resp.error)[:160])); continue
        text = resp.response.text or ""
        try:
            ans = json.loads(text)
        except json.JSONDecodeError as e:
            errors.append((r["key"], f"bad_json: {e}")); continue
        u = usage_of(resp.response)
        for k in usage:
            usage[k] += u[k]
        if r.get("schema") and not conforms(ans, r["schema"]):
            errors.append((r["key"], "not the schema's shape")); continue
        bad = [k for k, v in ans.items() if isinstance(v, list) and v and r.get("items_are_objects", {}).get(k) and not all(isinstance(x, dict) for x in v)] if isinstance(ans, dict) else ["not an object"]
        if bad or (not empty_lists_ok and isinstance(ans, dict) and any(isinstance(v, list) and not v for k, v in ans.items() if r.get("items_are_objects", {}).get(k))):
            errors.append((r["key"], f"malformed: {bad or 'empty list'}")); continue
        cache.put(r["key"], {"key": r["key"], "answer": ans, "usage": u, "model": m["model"], "short": False, "at": now(), "batch": name,
                             **({"input": r["input"]} if r.get("input") else {})})
        ok += 1
    m["collected_at"] = now(); m["state"] = state; m["errors"] = errors; m["usage"] = usage
    (MANIFESTS / f"{name}.json").write_text(json.dumps(m, indent=1), encoding="utf-8")
    pin, pout = PRICE.get(m["model"], (0.0, 0.0))
    dollars = (usage["input_tokens"] * pin + (usage["output_tokens"] + usage["thinking_tokens"]) * pout) / 2e6     # batch: half the standard rate
    print(f"{name}: {ok} answers written" + (f", {had} already cached" if had else "") + (f", {len(errors)} errors" if errors else "") +
          f"; {usage['input_tokens']:,} in, {usage['output_tokens']:,} out, {usage['thinking_tokens']:,} thinking; ${dollars:.2f} at batch rates")
    for k, e in errors[:10]:
        print(f"  {k}: {e}")
    return 0 if not errors else 2


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--list", action="store_true"); ap.add_argument("--status"); ap.add_argument("--collect")
    a = ap.parse_args()
    if a.list:
        for f in sorted(MANIFESTS.glob("*.json")) if MANIFESTS.exists() else []:
            m = json.loads(f.read_text()); print(f"{m['name']}: {m['model']}, {len(m['requests'])} requests, submitted {m['submitted_at']}, collected {m.get('collected_at') or 'no'}")
        return 0
    if a.status:
        status(a.status); return 0
    if a.collect:
        return collect(a.collect)
    ap.print_help(); return 0


if __name__ == "__main__":
    sys.exit(main())
