#!/usr/bin/env python3
"""The full-text passes through the Gemini Batch API, in rounds (the user, 2 Dec 2026): half the standard price.

A full-text pass is a chain of calls per paper, each depending on the answer before it (the judge: a reading, the quote
check, a blind judgement, a second and third reading where the two differ, then five judgements). A batch job can only
hold calls whose input is known, so the pass runs in rounds: `build(collector)` runs the pass's own flow against a
Collector (scripts/extraction/batch.py) in place of the client, every paper stops at the first call the caches do not
hold, the calls are submitted as batch jobs, their answers are written into the same caches, and the flow is run
again; a round later the papers stand one step further. It ends when a round asks for nothing. The calls, their keys,
the prompts and the caches are those of a live run: a live run afterwards finds every answer and makes no call, and a
paper read in a batch cannot be told from one read live, except that its cache records name the job (`batch`).

    rounds(build, prefix, model)        # submit, wait, collect, again; returns the number of calls left to a live run

Jobs are named <prefix>-r<round>-<part> and logged as manifests under labeling/llm/batches/ (batch.py's). A job holds
at most MAX_MB of text (inline requests have a size limit). A call a batch did not answer (an error, an answer that is
not JSON) is asked again in the next round, at most TRIES times in all; what is still open then is left to the live
run that follows. A process that was stopped loses nothing: started again, it first waits for the jobs that are out.

    python3 -m scripts.screening.fulltext_batch --list PREFIX       # the jobs of a run, their state and cost
"""
import argparse
import json
import sys
import time
from pathlib import Path

if __package__ in (None, ""):
    sys.path.insert(0, str(Path(__file__).resolve().parents[2]))
    __package__ = "scripts.screening"

from ..extraction import batch as B  # noqa: E402
from ..extraction.llm import PRICE  # noqa: E402

MAX_MB = 8          # text per job
TRIES = 2           # times a call is put into a batch before it is left to the live run
POLL = 60           # seconds between looks at the jobs that are out
DONE = ("SUCCEEDED", "FAILED", "CANCELLED", "EXPIRED")


def say(*a):
    print(time.strftime("%H:%M:%S"), *a, flush=True)


def manifests(prefix):
    out = []
    for f in sorted(B.MANIFESTS.glob(f"{prefix}-r*.json")) if B.MANIFESTS.exists() else []:
        out.append(json.loads(f.read_text(encoding="utf-8")))
    return out


def job_state(m, client):
    for attempt in range(5):
        try:
            return str(client.batches.get(name=m["job"]).state)
        except Exception as e:  # noqa: BLE001  (the network, a busy service: look again)
            say(f"   could not ask for {m['name']}: {str(e)[:100]}")
            time.sleep(30)
    return "UNKNOWN"


def wait_and_collect(prefix, empty_lists_ok):
    """Every job of the run that is out: wait until it ends, write its answers into the caches."""
    client = None
    while True:
        out = [m for m in manifests(prefix) if not m.get("collected_at")]
        if not out:
            return
        client = client or B.make_client()
        waiting = 0
        for m in out:
            st = job_state(m, client)
            if st.endswith("SUCCEEDED"):
                try:
                    B.collect(m["name"], empty_lists_ok=empty_lists_ok)
                except SystemExit as e:                            # fewer responses than requests: nothing is written, the calls are asked again
                    say(f"   {m['name']}: {e}")
                    m.update(collected_at=B.now(), state=st, errors=[["job", str(e)[:200]]])
                    (B.MANIFESTS / f"{m['name']}.json").write_text(json.dumps(m, indent=1), encoding="utf-8")
            elif st.endswith(DONE):
                say(f"   {m['name']}: {st}; its {len(m['requests'])} calls are asked again")
                m.update(collected_at=B.now(), state=st, errors=[["job", st]])
                (B.MANIFESTS / f"{m['name']}.json").write_text(json.dumps(m, indent=1), encoding="utf-8")
            else:
                waiting += 1
        if waiting:
            say(f"   {waiting} job(s) of {prefix} running")
            time.sleep(POLL)


def asked(prefix):
    """{(cache, key, input): times put into a job of this run}"""
    n = {}
    for m in manifests(prefix):
        for r in m["requests"]:
            k = (r["cache"], r["key"], r.get("input"))
            n[k] = n.get(k, 0) + 1
    return n


class _Part:
    def __init__(self, requests):
        self.requests = requests


MIN_FREE_MB = 150   # under this much free space where the caches lie, a run stops before it asks for anything


def room():
    """Megabytes free on the volume of the caches. On 2 Dec 2026 the disk filled during a round: two jobs were created and
    paid for whose manifests could not be written, and the answers of a third could not be stored."""
    import shutil
    return shutil.disk_usage(B.MANIFESTS.parent if B.MANIFESTS.parent.exists() else Path.home()).free / 1e6


def rounds(build, prefix, model, *, empty_lists_ok=False, max_rounds=12, strict=False):
    """Run `build(collector)` in rounds until it asks for nothing a batch can still answer. Returns the calls left over.
    `strict`: the collector makes extraction/llm.cached_call raise Pending (the extraction's passes, each built on the one before)."""
    for _ in range(max_rounds):
        if room() < MIN_FREE_MB:
            raise SystemExit(f"{prefix}: stopped, {room():.0f} MB free on the disk (under {MIN_FREE_MB}); nothing was asked for. Jobs that are out are collected by the next run.")
        wait_and_collect(prefix, empty_lists_ok)
        if room() < MIN_FREE_MB:
            raise SystemExit(f"{prefix}: stopped, {room():.0f} MB free on the disk (under {MIN_FREE_MB}); nothing more was asked for.")
        col = B.Collector(strict=strict)
        build(col)
        seen = asked(prefix)
        todo = [r for r in col.requests if seen.get((r["cache"], r["key"], r.get("input")), 0) < TRIES]
        left = len(col.requests) - len(todo)
        if not todo:
            say(f"{prefix}: nothing more for a batch" + (f"; {left} call(s) left to the live run" if left else ""))
            return left
        rnd = 1 + max([int(m["name"].rsplit("-r", 1)[1].split("-")[0]) for m in manifests(prefix)] or [0])
        parts, cur, size = [], [], 0
        for r in todo:
            b = len(r["system"].encode()) + len(r["user"].encode()) + 4000
            if cur and size + b > MAX_MB * 1e6:
                parts.append(cur); cur, size = [], 0
            cur.append(r); size += b
        parts.append(cur)
        say(f"{prefix} round {rnd}: {len(todo)} calls in {len(parts)} job(s)" + (f" ({left} left to the live run)" if left else ""))
        for i, part in enumerate(parts, 1):
            for attempt in range(6):
                try:
                    B.submit(_Part(part), model, f"{prefix}-r{rnd:02d}-{i:02d}", keep_schema=True)
                    break
                except SystemExit:
                    raise
                except Exception as e:  # noqa: BLE001  (a quota of waiting tokens, the network: wait and try again)
                    say(f"   job {i} not accepted ({str(e)[:140]}); waiting")
                    wait_and_collect(prefix, empty_lists_ok) if attempt else time.sleep(120)
            else:
                say(f"   job {i} given up for this round; its calls come again in the next")
    say(f"{prefix}: stopped after {max_rounds} rounds")
    return -1


def report(prefix):
    tot = {"input_tokens": 0, "output_tokens": 0, "thinking_tokens": 0}; dollars = 0.0
    for m in manifests(prefix):
        u = m.get("usage") or {}
        pin, pout = PRICE.get(m["model"], (0.0, 0.0))
        d = ((u.get("input_tokens", 0)) * pin + (u.get("output_tokens", 0) + u.get("thinking_tokens", 0)) * pout) / 2e6
        dollars += d
        for k in tot:
            tot[k] += u.get(k, 0)
        print(f"{m['name']}: {len(m['requests'])} calls, submitted {m['submitted_at']}, {m.get('state', '')}, collected {m.get('collected_at') or 'no'}, {len(m.get('errors') or [])} errors, ${d:.2f}")
    print(f"{prefix}: {tot['input_tokens']:,} in, {tot['output_tokens']:,} out, {tot['thinking_tokens']:,} thinking; ${dollars:.2f} at batch rates")
    return dollars


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--list", metavar="PREFIX")
    a = ap.parse_args()
    if a.list:
        report(a.list); return 0
    ap.print_help(); return 0


if __name__ == "__main__":
    sys.exit(main())
