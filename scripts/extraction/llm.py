#!/usr/bin/env python3
"""The model calls of the extraction stage: one client, one JSON call with retries and
truncation detection, one per-paper cache (fulltext_judge.Cache), one price table for the
estimate printed before any spend."""

import json
import sys
import time
from pathlib import Path

if __package__ in (None, ""):
    sys.path.insert(0, str(Path(__file__).resolve().parents[2]))
    __package__ = "scripts.extraction"

from ..screening.fulltext_judge import Cache  # noqa: E402,F401  (re-exported)

MODEL = "gemini-3.1-pro-preview"
# $ per 1M input / output tokens, for the estimate only; check against the price list before a
# large run. Thinking tokens are billed as output.
PRICE = {"gemini-3.1-pro-preview": (2.0, 12.0),           # prompts up to 200k tokens
         "gemini-4-neon": (3.0, 15.0), "gemini-4-hydrogen": (1.5, 7.5), "gemini-4-carbon": (4.0, 20.0), "gemini-4-argon": (4.0, 20.0),   # carbon, argon: $2/$10 until 30 Nov 2026
         "gemini-3.8-flash": (0.75, 3.75)}                  # until 31 Dec 2026, then $1.50 / $7.50; batch mode halves every rate (27 Nov 2026)
RETRY_ON = ("429", "499", "500", "503", "504", "CANCELLED", "RESOURCE_EXHAUSTED", "UNAVAILABLE", "DEADLINE",
            "timed out", "Deadline", "nodename", "Connection", "Errno")
TIMEOUT_MS = 900_000             # an extraction with thinking can take several minutes on a long paper


def client():
    """The screening client with a longer request timeout."""
    import os
    from google import genai
    from google.genai import types
    from ..screening.llm_screen import load_dotenv
    load_dotenv()
    key = os.environ.get("GOOGLE_API_KEY") or os.environ.get("GEMINI_API_KEY")
    if not key:
        raise SystemExit("no GOOGLE_API_KEY (put it in .env or the environment)")
    return genai.Client(api_key=key, http_options=types.HttpOptions(timeout=TIMEOUT_MS))


def call(client, system, user, schema, *, model=MODEL, max_tokens=48000, tries=6, temperature=None):
    """One JSON call. Returns (answer | None, error | None, usage). `truncated` is the error
    when the model ran out of output tokens; the caller decides what to ask for instead."""
    from google.genai import types
    kw = {"system_instruction": system, "response_mime_type": "application/json",
          "response_json_schema": schema, "max_output_tokens": max_tokens}
    if temperature is not None:
        kw["temperature"] = temperature
    cfg = types.GenerateContentConfig(**kw)
    for attempt in range(tries):
        try:
            r = client.models.generate_content(model=model, contents=user, config=cfg)
            u = r.usage_metadata
            usage = {"input_tokens": getattr(u, "prompt_token_count", 0) or 0,
                     "output_tokens": getattr(u, "candidates_token_count", 0) or 0,
                     "thinking_tokens": getattr(u, "thoughts_token_count", 0) or 0,
                     "model_version": getattr(r, "model_version", None)}
            finish = ""
            try:
                finish = str(r.candidates[0].finish_reason or "")
            except Exception:
                pass
            if "MAX_TOKENS" in finish:
                return None, "truncated", usage
            if not r.text:
                return None, f"no_text:{finish}", usage
            try:
                return json.loads(r.text), None, usage
            except json.JSONDecodeError as e:
                return None, f"bad_json:{e}", usage
        except Exception as e:
            msg = str(e)
            if attempt == tries - 1 or not any(x in msg for x in RETRY_ON):
                raise RuntimeError(f"api:{msg[:200]}")
            time.sleep(min(60, 5 * 2 ** attempt))
    raise RuntimeError("api:gave_up")


def cached_call(cache, client, key, system, user, schema, *, model=MODEL, max_tokens=48000, tries_bad=2,
                on_truncated=None):
    """The cached answer for `key`, or a new call. A truncated answer is retried once with
    `on_truncated(user)` as the user message when given (a shorter request; the cache record then says
    `short`), else reported at once: the same request would run out of room again."""
    hit = cache.get(key)
    if hit:
        return hit["answer"]
    if hasattr(client, "collect_request"):          # a batch Collector (batch.py): the call is recorded for a batch job, not made
        client.collect_request(cache, key, system, user, schema, max_tokens)
        return {}
    err = None
    for _ in range(tries_bad):
        short = False
        ans, err, usage = call(client, system, user, schema, model=model, max_tokens=max_tokens)
        if ans is None and err == "truncated":
            if not on_truncated:
                break
            user = on_truncated(user)
            ans, err, usage = call(client, system, user, schema, model=model, max_tokens=max_tokens)
            short = True
        if ans is not None:
            cache.put(key, {"key": key, "answer": ans, "usage": usage, "model": model, "short": short,
                            "at": time.strftime("%Y-%m-%dT%H:%M:%S")})
            return ans
    raise RuntimeError(f"bad answer ({err})")


def cost(input_tokens, output_tokens, model=MODEL):
    pin, pout = PRICE.get(model, (0.0, 0.0))
    return (input_tokens * pin + output_tokens * pout) / 1e6
