#!/usr/bin/env python3
"""The labour-market record v3: the results the matcher in code could not file under an estimand, placed by a model
(the user, 4 Dec 2026: "please link").

    python3 -m scripts.extraction.t3_v3_link --plan          # how many papers and results, no call
    python3 -m scripts.extraction.t3_v3_link --batch --yes   # one call a paper, as batch jobs (waits for them, then collects)
    python3 -m scripts.extraction.t3_v3_export               # the export takes the answers in

The three passes of t3_v3.py do not see each other; t3_v3_export.py links each result of pass B to an estimand of pass C
by the words and codes both carry, and leaves those it cannot place well (`unlinked`), or that two different estimands
fit alike (`ambiguous`). For these, one call a paper gets the paper's estimands and the results to place, with no paper
text, and returns for each result the estimand it reports a number for, or none when the paper reports a number for
something that is not among its estimands. The same idea as the first track's match_runs.py. The export checks every
answer (the result was asked about, the estimand exists) and marks such a link `linked_by_model`; a result the model
places nowhere is `no_estimand_fits`.

Answers are cached per paper under labeling/llm/t3v3_link_<prompt hash>_<model>/.
"""
import argparse
import hashlib
import json
import sys
from pathlib import Path

if __package__ in (None, ""):
    sys.path.insert(0, str(Path(__file__).resolve().parents[2]))
    __package__ = "scripts.extraction"

from . import t3_v3 as V  # noqa: E402

ROOT = Path(__file__).resolve().parents[2]
KEY = "t3v3:link"

PROMPT = """# Which estimand does each number belong to?

A paper on AI and the labour market was read in two separate passes. One listed its estimands: what the paper estimates,
each an outcome under an exposure for a group. The other listed the numbers the paper reports, each with the outcome,
the group and the exposure in the paper's words and the place it is printed. You get the estimands and those numbers
that could not be matched by their wording. You do not see the paper.

For every result, give the estimand it reports a number for.
- Decide by the outcome variable, then the group, then the exposure or comparison. Wording differs between the two
  lists ("log employment" and "employee count (log)" are one variable).
- The same variable for another group is another estimand. A result for a group or an outcome that no estimand names
  belongs to none: answer `none`. Do not pick the nearest estimand to avoid `none`.
- A result that summarises an estimand in other units (a coefficient restated in the text as a percent) belongs to that
  estimand.
- `reason`: one clause that says what decided it.

Answer for every result id you are given, once, and for no other.
"""

SCHEMA = {"type": "object", "properties": {"links": {"type": "array", "items": {"type": "object", "properties": {
    "result_id": {"type": "string"}, "estimand_id": {"type": "string"}, "reason": {"type": "string"}}, "required": ["result_id", "estimand_id", "reason"]}}},
    "required": ["links"]}


def phash():
    return hashlib.sha256((PROMPT + json.dumps(SCHEMA, sort_keys=True)).encode()).hexdigest()[:10]


def store():
    from .llm import MODEL
    d = ROOT / "labeling" / "llm" / f"t3v3_link_{phash()}_{MODEL}"
    d.mkdir(parents=True, exist_ok=True)
    return d


def user_text(rec, todo):
    est = [{"estimand_id": e["estimand_id"], "outcome_concept": e["outcome_concept"], "outcome_variable": e["outcome_variable"], "group": e["group"],
            "career_stage": e["career_stage"], "exposure": " | ".join(x for x in (e["contrast"], e["treatment_intensity_detail"], e["shock_event"]) if x),
            "job_scope": e["job_scope"], "is_main": e["is_main"]} for e in rec["estimands"]]
    res = [{"result_id": r["result_id"], "outcome_concept": r["outcome_concept"], "outcome_variable": r["outcome_variable"], "group": r["group"],
            "career_stage": r["career_stage"], "exposure": r["exposure"], "printed": f"{r['source_label']} {r['source_row']} / {r['source_column']}".strip(" /"),
            "cell": r["cell_as_printed"], "said_in_text": (r.get("text_quote") or "")[:300]} for r in todo]
    return f"Title: {rec['title']}\n\n## Estimands\n{json.dumps(est, ensure_ascii=False, indent=1)}\n\n## Results to place\n{json.dumps(res, ensure_ascii=False, indent=1)}"


def todo_of(rec):
    """The results the matcher in code left open, when the paper has estimands to choose from."""
    if not rec["estimands"]:
        return []
    return [r for r in rec["results"] if r.get("link_status_code", r["link_status"]) in ("unlinked", "ambiguous")]


def papers():
    f = V.OUT / "records.jsonl"
    if not f.exists():
        raise SystemExit("run scripts.extraction.t3_v3_export first: it writes labeling/t3/v3/records.jsonl")
    out = []
    for line in f.open(encoding="utf-8"):
        rec = json.loads(line)
        t = todo_of(rec)
        if t:
            out.append((rec, t))
    return out


def answer(rid):
    """{result id: (estimand id or '', reason)} from the cache, or {}."""
    from .llm import Cache
    hit = Cache(store() / f"{rid}.jsonl").get(KEY)
    if not hit:
        return {}
    return {x["result_id"]: (("" if str(x["estimand_id"]).strip().lower() in ("none", "", "null") else str(x["estimand_id"]).strip()), x.get("reason", ""))
            for x in hit["answer"].get("links") or []}


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--plan", action="store_true"); ap.add_argument("--batch", action="store_true"); ap.add_argument("--yes", action="store_true")
    a = ap.parse_args()
    from .llm import MODEL, Cache, cached_call, client as make_client, spent
    ps = papers()
    n = sum(len(t) for _, t in ps)
    size = sum(len(user_text(rec, t)) for rec, t in ps)
    print(f"{len(ps)} papers with {n} results to place; {size / 1e6:.1f} MB of text without the papers; prompt {phash()} on {MODEL}")
    if a.plan or not a.yes:
        print("pass --batch --yes (or --yes for live calls) to run"); return 0

    def ask(client, rec, t):
        return cached_call(Cache(store() / f"{rec['record_id']}.jsonl"), client, KEY, PROMPT, user_text(rec, t), SCHEMA, model=MODEL, max_tokens=24000)
    if a.batch:
        from ..screening.fulltext_batch import rounds

        def build(col):
            for rec, t in ps:
                ask(col, rec, t)
        rounds(build, "t3link", MODEL)
    from concurrent.futures import ThreadPoolExecutor
    client = make_client()

    def one(x):
        try:
            ask(client, *x)
        except Exception as e:  # noqa: BLE001
            return f"{x[0]['record_id']}: {str(e)[:120]}"
    with ThreadPoolExecutor(max_workers=4) as ex:
        errs = [e for e in ex.map(one, ps) if e]
    for e in errs[:10]:
        print("  ", e)
    print(f"${spent(store(), MODEL):.2f} for the answers in this store (thinking included, batch answers at half price)")
    return 0


if __name__ == "__main__":
    sys.exit(main())
