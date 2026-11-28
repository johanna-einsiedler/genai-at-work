#!/usr/bin/env python3
"""Per-arm statistics for papers with an AI-alone arm (the user, 28 Nov 2026): for every outcome the paper reports for at
least two of the three arm kinds (people without the AI, people with the AI, the AI alone), the model reads the full text and
returns each arm's n, mean and SD (or SE) with the page and a verbatim quote, and any reported contrast between two arms with
its SE or CI. Quotes are checked against the page text; a cell whose quote is not found is flagged. The arms and outcomes of
the extraction record are given as a scaffold so that the ids line up (scripts/analysis/team_vs_solo.py reads the output).

    python3 -m scripts.extraction.arm_stats --ids FILE [--model gemini-4-neon] [--thinking 16384] [--yes]

Writes labeling/ai_alone/stats/<rid>.json; calls cached under labeling/llm/arm_stats_<hash>_<model>/.
"""
import argparse
import hashlib
import json
import re
import sys
from concurrent.futures import ThreadPoolExecutor, as_completed
from pathlib import Path

if __package__ in (None, ""):
    sys.path.insert(0, str(Path(__file__).resolve().parents[2]))
    __package__ = "scripts.extraction"

from .checks import value_of as V  # noqa: E402
from .llm import Cache, cached_call, client as make_client  # noqa: E402
from .route import noai_reference  # noqa: E402
from .taxonomy import ai_alone_arm  # noqa: E402
from ..paths import ROOT  # noqa: E402
from ..screening.fulltext_judge import load_text, norm  # noqa: E402

STORE = ROOT / "labeling" / "llm"
OUT = ROOT / "labeling" / "ai_alone" / "stats"

PROMPT = """# The statistics of every arm, per outcome

You are given the full text of a study in which people worked with or without a generative AI and, in at least one arm, the AI
worked alone. Below the text is a scaffold from an earlier extraction: the arms with their ids and the outcomes with the task
they belong to. Your job is to find, for every outcome the paper reports for at least two kinds of arm (people without the AI,
people with the AI, the AI alone), the statistics of each arm on that outcome:

- `cells`: one per arm with a reported sample size `n`, `mean` and `sd` (standard deviation) on this outcome. Give `se` instead
  when the paper reports a standard error, and leave `sd` null. Use the scaffold's arm ids; when an arm of the paper has no id
  in the scaffold, use `new:<short label>` and describe it in `arm_label`. Numbers exactly as printed; no unit conversion.
- `contrasts`: one per reported difference between two arms on this outcome (a mean difference, a regression coefficient, a
  standardised difference d or g, a ratio), with `effect`, `effect_type` (`mean_difference`, `regression_coefficient`,
  `standardized_difference`, `ratio`, `other`), `se`, `ci_low`, `ci_high`, `p_value`, as printed; null when not given.
- Every cell and contrast carries `page` (the page number from the `=== PAGE n ===` markers) and `quote`: a verbatim passage of
  at most 200 characters from that page containing the numbers (copy the characters exactly, including the numbers).
- `subgroup` and `horizon`: as the paper names them ("full sample" and "" when none). `direction`: `up` when a higher value is
  better, `down` when lower is better, `neutral` when neither.
- Report an outcome even when only one of the three arm kinds has cells but a contrast with another arm kind is reported.
  Leave out outcomes that none of the AI-alone arms is measured on. Do not invent numbers: a quantity the paper does not print
  is null.

Answer as JSON: {"outcomes": [{"task_id", "measure", "measure_unit", "subgroup", "horizon", "direction", "cells": [...],
"contrasts": [...]}], "notes": one or two sentences on what the paper reports for the AI-alone arm and where}.
"""

SCHEMA = {"type": "object", "properties": {
    "outcomes": {"type": "array", "items": {"type": "object", "properties": {
        "task_id": {"type": "string"}, "measure": {"type": "string"}, "measure_unit": {"type": "string"}, "subgroup": {"type": "string"},
        "horizon": {"type": "string"}, "direction": {"type": "string"},
        "cells": {"type": "array", "items": {"type": "object", "properties": {
            "arm_id": {"type": "string"}, "arm_label": {"type": "string"}, "n": {"type": "number", "nullable": True}, "mean": {"type": "number", "nullable": True},
            "sd": {"type": "number", "nullable": True}, "se": {"type": "number", "nullable": True}, "page": {"type": "integer"}, "quote": {"type": "string"}},
            "required": ["arm_id", "n", "mean", "sd", "se", "page", "quote"]}},
        "contrasts": {"type": "array", "items": {"type": "object", "properties": {
            "arm_id": {"type": "string"}, "vs_arm_id": {"type": "string"}, "effect": {"type": "number", "nullable": True}, "effect_type": {"type": "string"},
            "se": {"type": "number", "nullable": True}, "ci_low": {"type": "number", "nullable": True}, "ci_high": {"type": "number", "nullable": True},
            "p_value": {"type": "number", "nullable": True}, "page": {"type": "integer"}, "quote": {"type": "string"}},
            "required": ["arm_id", "vs_arm_id", "effect", "effect_type", "se", "ci_low", "ci_high", "p_value", "page", "quote"]}}},
        "required": ["task_id", "measure", "measure_unit", "subgroup", "horizon", "direction", "cells", "contrasts"]}},
    "notes": {"type": "string"}}, "required": ["outcomes", "notes"]}


def phash():
    return hashlib.sha256((PROMPT + json.dumps(SCHEMA, sort_keys=True)).encode()).hexdigest()[:10]


def scaffold(rec):
    arms = {}
    for t in rec["tasks"]:
        for a in t.get("arms") or []:
            arms.setdefault(V(a.get("arm_id")), a)
    kind = lambda a: "the AI alone" if ai_alone_arm(a) else ("people without the AI (reference)" if noai_reference(a) else "people with the AI")
    lines = ["## Scaffold: the arms", *[f"- {k}: {V(a.get('arm_label'))} — {kind(a)}; {str(V(a.get('arm_description')) or '')[:160]}" for k, a in arms.items()],
             "", "## Scaffold: the tasks and outcomes already extracted"]
    for t in rec["tasks"]:
        lines.append(f"- task {t['task_id']}: {V(t.get('task_name'))}")
        seen = set()
        for r in t.get("results") or []:
            k = (V(r.get("measure")), V(r.get("subgroup")) or "full sample", V(r.get("horizon")) or "")
            if k in seen: continue
            seen.add(k); lines.append(f"    - {k[0]} · {k[1]} · {k[2]}".rstrip(" ·"))
    return "\n".join(lines)


def check_quotes(ans, pages):
    found = total = 0
    for o in ans.get("outcomes") or []:
        for x in (o.get("cells") or []) + (o.get("contrasts") or []):
            total += 1
            q = norm(x.get("quote") or ""); pg = pages.get(x.get("page")) or ""
            x["found"] = bool(q) and (q in pg or any(q in p for p in pages.values()))
            found += x["found"]
    return found, total


def run(rid, client, model, cache, max_tokens):
    rec = json.loads((ROOT / "labeling/split" / rid / "record.json").read_text(encoding="utf-8")); rec = rec.get("record", rec)
    raw, pages = load_text(rid)
    if raw is None:
        return {"record": rid, "error": "no text"}
    user = raw + "\n\n" + scaffold(rec)
    ans = cached_call(cache, client, f"arm_stats:{rid}", PROMPT, user, SCHEMA, model=model, max_tokens=max_tokens)
    found, total = check_quotes(ans, pages)
    out = {"record": rid, "model": model, "prompt": phash(), **ans, "quotes_found": found, "quotes_total": total}
    OUT.mkdir(parents=True, exist_ok=True)
    (OUT / f"{rid}.json").write_text(json.dumps(out, indent=1, ensure_ascii=False), encoding="utf-8")
    return out


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--ids", required=True); ap.add_argument("--model", default="gemini-4-neon"); ap.add_argument("--thinking", type=int, default=16384)
    ap.add_argument("--max-tokens", type=int, default=60000); ap.add_argument("--yes", action="store_true")
    a = ap.parse_args()
    rids = [l.split("#")[0].strip() for l in Path(a.ids).read_text().splitlines() if l.split("#")[0].strip()]
    store = STORE / f"arm_stats_{phash()}_{a.model}"; store.mkdir(parents=True, exist_ok=True)
    cache = Cache(store / "calls.jsonl")
    print(f"{len(rids)} papers, prompt {phash()}, model {a.model}, cache {store.relative_to(ROOT)}")
    if not a.yes:
        print("pass --yes to run"); return 0
    client = make_client()
    with ThreadPoolExecutor(max_workers=4) as ex:
        futs = {ex.submit(run, rid, client, a.model, cache, a.max_tokens): rid for rid in rids}
        for f in as_completed(futs):
            o = f.result()
            if "error" in o: print(f"  {o['record']}: {o['error']}"); continue
            cells = sum(len(x.get("cells") or []) for x in o["outcomes"]); con = sum(len(x.get("contrasts") or []) for x in o["outcomes"])
            print(f"  {o['record']}: {len(o['outcomes'])} outcomes, {cells} cells, {con} contrasts, quotes found {o['quotes_found']}/{o['quotes_total']}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
