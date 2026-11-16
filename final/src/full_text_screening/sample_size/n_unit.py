#!/usr/bin/env python3
"""The unit behind the judge's sample size: people, or roles, teams, firms, sessions, observations.

    python3 -m scripts.screening.n_unit [--workers 6] [--yes]

For every scored T1 paper whose judge recorded a sample size, one short call reads the page the
size was quoted from (plus the quote) and says what the number counts, whether it is the analytic
sample of human participants, and, when it is not, the number of people the text supports, with a
quote. The rule (R5): the sample size is always people, never teams, companies, roles or
observations. Cached under screening/fulltext/T1/sample_size/llm/n_unit_<model>/; written to
screening/fulltext/T1/sample_size/n_unit.csv (record_id, t1_n, unit, is_people, people_n, people_quote,
people_check, note) — a layer beside fulltext_scores.csv, which stays the judge's.
"""
import argparse
import csv
import hashlib
import json
import sys
from concurrent.futures import ThreadPoolExecutor, as_completed
from pathlib import Path

if __package__ in (None, ""):
    sys.path.insert(0, str(Path(__file__).resolve().parents[2]))
    __package__ = "scripts.screening"

from ..extraction.llm import MODEL, Cache, cached_call, client as make_client, cost  # noqa: E402
from ..paths import ROOT, TXT_DIR  # noqa: E402
from ..textnorm import norm  # noqa: E402

T1 = ROOT / "screening" / "fulltext" / "T1"                      # the judge's scores (fulltext_scores.jsonl) stay here
SS = ROOT / "screening" / "fulltext" / "T1" / "sample_size"             # everything of the sample-size gate
SYSTEM = """# What the sample size counts

A reviewer recorded a sample size for this paper from the quoted sentence below. The review's rule:
the sample size is the analytic sample of human participants — people, never teams, firms, roles,
accounts, sessions, tasks, observations or records. For a paper with several studies it is the people
in the study the reviewer quoted.

From the quoted sentence and the page it comes from, answer:
- `unit`: what the recorded number counts — one of people, roles, teams, firms, sessions,
  observations, records, other, unclear.
- `is_people`: true when the number is a count of human participants in the analytic sample.
- `people_n`: when `is_people` is false, the number of people the page supports (the lower bound the
  text gives; −1 when the page does not say); when true, the recorded number.
- `people_quote`: the sentence on the page that gives `people_n`, verbatim (empty when −1).
- `note`: one sentence.
Answer as JSON."""
SCHEMA = {"type": "object", "properties": {"unit": {"type": "string"}, "is_people": {"type": "boolean"}, "people_n": {"type": "integer"},
          "people_quote": {"type": "string"}, "note": {"type": "string"}}, "required": ["unit", "is_people", "people_n", "people_quote", "note"]}


def page_text(rid, page):
    p = TXT_DIR / f"{rid}.txt"
    if not p.exists():
        return ""
    raw = p.read_text(encoding="utf-8", errors="ignore")
    for blk in raw.split("=== PAGE ")[1:]:
        num, _, body = blk.partition("===")
        try:
            if int(num.strip()) == int(page):
                return body[:12000]
        except ValueError:
            continue
    return ""


def main() -> int:
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--workers", type=int, default=6)
    ap.add_argument("--model", default=MODEL)
    ap.add_argument("--yes", action="store_true")
    a = ap.parse_args()
    rows = [json.loads(l) for l in (T1 / "fulltext_scores.jsonl").open() if l.strip()]
    todo = [r for r in rows if r.get("status") == "done" and isinstance(r.get("t1_n"), (int, float)) and r["t1_n"] >= 0]
    print(f"{len(todo)} scored papers with a recorded sample size")
    if not a.yes:
        print("pass --yes to run (one short call per paper)"); return 0
    store = SS / "llm" / f"n_unit_{a.model}"; store.mkdir(parents=True, exist_ok=True)
    client = make_client()
    usage = {"input_tokens": 0, "output_tokens": 0}
    out = []

    def one(r):
        rid = r["record_id"]
        cache = Cache(store / f"{rid}.jsonl")
        page = page_text(rid, r.get("t1_n_page") or 0)
        user = f"Recorded sample size: {r['t1_n']}\nQuoted sentence (p. {r.get('t1_n_page')}): {r.get('t1_n_quote') or ''}\n\n# The page\n\n{page}"
        key = "unit:" + hashlib.sha256((SYSTEM + user).encode()).hexdigest()[:12]
        ans = cached_call(cache, client, key, SYSTEM, user, SCHEMA, model=a.model, max_tokens=2000)
        u = (cache.get(key) or {}).get("usage") or {}
        for k in usage:
            usage[k] += u.get(k) or 0
        check = ""
        if ans.get("people_quote"):
            check = "page" if norm(ans["people_quote"])[:80] in norm(page) else "not_found"
        return {"record_id": rid, "t1_n": r["t1_n"], "unit": ans.get("unit", ""), "is_people": int(bool(ans.get("is_people"))), "people_n": ans.get("people_n", -1),
                "people_quote": ans.get("people_quote", ""), "people_check": check, "note": ans.get("note", "")}

    with ThreadPoolExecutor(max_workers=a.workers) as ex:
        futs = {ex.submit(one, r): r["record_id"] for r in todo}
        for i, f in enumerate(as_completed(futs), 1):
            try:
                out.append(f.result())
            except Exception as e:  # noqa: BLE001
                out.append({"record_id": futs[f], "t1_n": "", "unit": "error", "is_people": "", "people_n": "", "people_quote": "", "people_check": "", "note": str(e)[:120]})
            if i % 50 == 0:
                print(f"   {i}/{len(todo)}", flush=True)
    out.sort(key=lambda x: x["record_id"])
    with (SS / "n_unit.csv").open("w", newline="") as f:
        w = csv.DictWriter(f, fieldnames=["record_id", "t1_n", "unit", "is_people", "people_n", "people_quote", "people_check", "note"]); w.writeheader(); w.writerows(out)
    from collections import Counter
    print("units:", dict(Counter(x["unit"] for x in out)), "| not people:", sum(1 for x in out if x["is_people"] == 0))
    print(f"${cost(usage['input_tokens'], usage['output_tokens'], a.model):.2f} -> {SS / 'n_unit.csv'}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
