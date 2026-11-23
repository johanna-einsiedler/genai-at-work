#!/usr/bin/env python3
"""One paragraph per study for its page: what the study did and what it found, written by the model from the extracted
record alone, never from the abstract or the paper's text, so the paragraph states what the dashboard shows.

    python3 -m scripts.extraction.study_summary --rid RID [--rid RID …] | --ids FILE | --all [--workers 4] [--yes]
    python3 -m scripts.extraction.study_summary --report          # one line per paper from the written summary.json

The model sees the record as one text (record_brief): the design values (no quotes), the tasks and arms of pass a, the
outcomes with their better direction, and for every unit of headlines.json (a kind of outcome on a task, an AI arm
against its reference arm) the headline estimate with its numbers as printed and the passage it was read from (body
text: the abstract is withheld from the extraction), then up to MAX_SUB main estimates for parts of the sample. It
writes three to six sentences, each citing the estimates it rests on.

Then in code (the claims step's number lookup): every number a sentence states (a count in words, "three countries",
and the digits of a model's name, GPT-4, aside) must be printed in the record text the model saw (equal, or equal once rounded to the sentence's precision), and a sentence that cites estimates must find its
numbers among those estimates' printed numbers or the study's sample sizes. A summary whose numbers all pass is `ok`
and goes on the study page (paper_pages.py); one with a number that does not is `check` and stays off the page until a
person has read it. Written to labeling/split/<rid>/summary.json; calls cached under
labeling/llm/study_summary_<hash>_<model>/ (one call per paper, about $0.05).
"""

import argparse
import hashlib
import json
import re
import sys
import time
from concurrent.futures import ThreadPoolExecutor, as_completed
from pathlib import Path

if __package__ in (None, ""):
    sys.path.insert(0, str(Path(__file__).resolve().parents[2]))
    __package__ = "scripts.extraction"

from . import taxonomy as T  # noqa: E402
from .claims import NUMFIELDS, numbers_in, printed_numbers  # noqa: E402
from .llm import MODEL, Cache, cached_call, client as make_client, cost  # noqa: E402
from .split import OUT as SPLIT, STORE, tasks_arms_text  # noqa: E402

MAX_SUB = 24                # main estimates for parts of the sample shown to the model, at most
DESIGN = ("research_design", "identification_strategy", "experimental_design", "scale", "unit_of_analysis", "data_source",
          "sample_size", "preregistered", "incentivized", "period_start_year", "period_end_year")
ORDER = ("productivity_time", "productivity_quality", "performance_dispersion", "output_diversity", "task_shift", "wages_earnings",
         "employment_hiring", "adoption_usage", "secondary_outcome", "other")          # the units in this order: performance first
OPT = {v["field"]: {o["code"]: o["label"] for o in (v["options"] or [])} for v in T.variables()}
LABEL = {v["field"]: v["label"] for v in T.VARIABLES}
KIND = {"productivity_time": "time taken", "productivity_quality": "output quality", "performance_dispersion": "dispersion of performance",
        "adoption_usage": "adoption or usage of the AI", "task_shift": "task shift", "output_diversity": "output diversity",
        "secondary_outcome": "secondary outcome", "employment_hiring": "employment", "wages_earnings": "earnings", "other": "other"}

PROMPT = """# A study's summary, from its extracted record

You are given the record extracted from one paper in a systematic review of experiments on
generative AI at work: the study's design, its tasks and arms, its outcomes, and for every unit
(a kind of outcome on a task, an AI arm against its reference arm) the headline estimate with its
numbers as printed and the passage it was read from; where the record has them, the paper's main
estimates for parts of the sample follow. You do not see the paper.

Write `sentences`: three to six sentences, in plain language and the past tense, that together say
what the study did and what it found, for a reader who has not seen the paper.

- The first sentence says what was done: the design (a randomized experiment, a field
  experiment, a difference-in-differences comparison …), who did the work and how many, the
  task, and what the AI arm had that the reference arm did not.
- The next sentences give the main findings: for the most important units, the measure, the
  direction against the reference arm and the size as printed. Where the record gives a p-value,
  a confidence interval or stars, say whether the difference is statistically significant; say
  so when it is not, or when there is no test. Group units that agree instead of listing each.
- Read the direction with care: each outcome says whether higher or lower is better, and an
  effect is printed as the paper prints it (a negative number of minutes on time taken is time
  saved). Say in words which way it went.
- If the record has estimates for parts of the sample, one sentence may say which part gained
  more.
- Every number must be copied from the record exactly as printed, with its unit. Do not compute,
  convert, round or combine numbers: no percentages derived from means, no differences, no ratios.
  Leave a number out rather than derive it.
- Write nothing that is not in the record: no motivation, interpretation, evaluation, policy
  implication or literature.
- Keep each sentence under about 40 words. Describe the task and the arms in your own plain
  words instead of copying the record's labels and statements.
- `estimate_ids`: for each sentence, the ids of the estimates (`est_…`) whose numbers or direction
  it states; an empty list for the sentence on what was done.
"""

SCHEMA = {"type": "object", "properties": {"sentences": {"type": "array", "items": {"type": "object", "properties": {
    "text": {"type": "string"}, "estimate_ids": {"type": "array", "items": {"type": "string"}}},
    "required": ["text", "estimate_ids"]}}}, "required": ["sentences"]}


def prompt_hash():
    return hashlib.sha256(json.dumps([PROMPT, SCHEMA, MODEL], sort_keys=True).encode()).hexdigest()[:10]


def store(model=MODEL):
    return STORE / f"study_summary_{prompt_hash()}_{model}"


def val(x):
    return x.get("value") if isinstance(x, dict) else x


def lab(field, v):
    if v in (None, "", [], "None"):
        return None
    if isinstance(v, list):
        return ", ".join(OPT.get(field, {}).get(str(x), str(x)) for x in v)
    return OPT.get(field, {}).get(str(v), str(v))


def est_line(x, outs, by_estimand):
    e = by_estimand.get(x["estimand_id"], {})
    o = outs.get(e.get("outcome_id"), {})
    nums = "; ".join(f"{k} = {x[k]}" for k in NUMFIELDS if x.get(k) not in (None, ""))
    q = " ".join((x.get("quote") or "").split())[:320]
    return (f"- `{x['estimate_id']}`: {e.get('statement', '')} [outcome {o.get('measure', '?')} in {o.get('unit') or 'no unit'}, "
            f"better = {o.get('direction') or 'not stated'}; subgroup {e.get('subgroup')}; horizon {e.get('horizon')}; "
            f"specification {x.get('specification')}] {nums}" + (f"\n  passage: “{q}”" if q else ""))


def record_brief(rid):
    """(the text the model sees, the estimates by id, the study's sample sizes) for one paper."""
    folder = SPLIT / rid
    es = json.loads((folder / "estimands.json").read_text(encoding="utf-8"))
    em = json.loads((folder / "estimates.json").read_text(encoding="utf-8"))
    rec = json.loads((folder / "record.json").read_text(encoding="utf-8"))
    hl = json.loads((folder / "headlines.json").read_text(encoding="utf-8"))
    study = (rec.get("record") or {}).get("study") or {}
    ests = {x["estimate_id"]: x for x in em.get("estimates") or []}
    outs = {o["outcome_id"]: o for o in es.get("outcomes") or []}
    by_estimand = {e["estimand_id"]: e for e in es.get("estimands") or []}
    out = [f"Title: {rec.get('title', '')}", "", "## Design"]
    for f in DESIGN:
        v = lab(f, val(study.get(f)))
        if v:
            out.append(f"- {LABEL.get(f, f)}: {v}")
    out += ["", "## Tasks and arms", tasks_arms_text(es), "", "## Outcomes"]
    for o in es.get("outcomes") or []:
        out.append(f"- {o['outcome_id']}: {o['measure']} [{o.get('unit')}], better = {o.get('direction')}; kind {KIND.get(o.get('finding_type'), o.get('finding_type'))}")
    out += ["", "## The headline estimate of each unit (numbers as printed)"]
    shown = set()
    for u in sorted(hl.get("units") or [], key=lambda u: ORDER.index(u["kind"]) if u["kind"] in ORDER else len(ORDER)):
        x = ests.get(u.get("headline"))
        if not x:
            continue
        shown.add(x["estimate_id"])
        out.append(f"### {KIND.get(u['kind'], u['kind'])} · task {u['task']} · arm {u['arm']} vs {u['vs_arm']}" + (f" · {u['horizon']}" if u.get("horizon") else ""))
        out.append(est_line(x, outs, by_estimand))
    sub = [x for x in ests.values() if x.get("role") == "main" and x["estimate_id"] not in shown
           and (by_estimand.get(x["estimand_id"], {}).get("subgroup") or "full sample") != "full sample"]
    if sub:
        out += ["", f"## Main estimates for parts of the sample ({min(len(sub), MAX_SUB)} of {len(sub)})"]
        out += [est_line(x, outs, by_estimand) for x in sub[:MAX_SUB]]
    context = {i: est_line(x, outs, by_estimand) for i, x in ests.items()}       # an estimate's statement, unit, subgroup, horizon
    sizes = {float(v) for v in [val(study.get("sample_size"))] + [a.get("n") for a in es.get("arms") or []] if isinstance(v, (int, float)) and v > 0}
    return "\n".join(out), ests, sizes, context


COUNTS = {"one", "two", "three", "four", "five", "six", "seven", "eight", "nine", "ten", "eleven", "twelve"}
MODEL_NAME = re.compile(r"\b[A-Za-z]+[-‑]\d[\w.]*")      # GPT-4, GPT-4o, Claude-3.5: a name, not a quantity


def found_in(v, d, pool):
    return any(abs(x - v) < 1e-9 or abs(round(x, d) - v) < 1e-9 for x in pool)


def check(sentences, text, ests, sizes, context):
    """Every number of every sentence: in the record text the model saw; for a sentence citing estimates, among their
    printed numbers, their own context (outcome unit, subgroup, horizon: "a 1-to-7 scale", "2-month follow-up") or the
    sample sizes. Returns (sentences with their checks, unknown ids, numbers that fail)."""
    seen = {v for _, v, _ in numbers_in(text, years=True)}
    out, unknown, fails = [], [], []
    for k, s in enumerate(sentences):
        ids = [i.strip().strip("`") for i in s.get("estimate_ids") or []]
        unknown += [i for i in ids if i not in ests]
        cited = set(sizes)
        for i in ids:
            if i in ests:
                cited |= set(printed_numbers(ests[i])) | {v for _, v, _ in numbers_in(context[i], years=True)}
        nums = []
        for tok, v, d in numbers_in(MODEL_NAME.sub("", s.get("text") or "")):
            if tok.lower() in COUNTS:                     # a count of what the sentence lists ("all three countries"), kept, not checked
                nums.append({"number": tok, "in_record": None, "in_cited": None, "ok": True}); continue
            in_record = found_in(v, d, seen)
            in_cited = found_in(v, d, cited) if ids else None
            ok = in_record and in_cited is not False
            nums.append({"number": tok, "in_record": in_record, "in_cited": in_cited, "ok": ok})
            if not ok:
                fails.append({"sentence": k + 1, "number": tok, "in_record": in_record, "in_cited": in_cited})
        out.append({"text": s.get("text") or "", "estimate_ids": ids, "numbers": nums})
    return out, unknown, fails


def run(rid, client, model=MODEL):
    folder = SPLIT / rid
    if not all((folder / f).exists() for f in ("record.json", "estimands.json", "estimates.json", "headlines.json")):
        return {"record_id": rid, "status": "no_record"}
    text, ests, sizes, context = record_brief(rid)
    sdir = store(model); sdir.mkdir(parents=True, exist_ok=True)
    cache = Cache(sdir / f"{rid}.jsonl")
    key = f"summary:{prompt_hash()}:{hashlib.sha256(text.encode()).hexdigest()[:8]}"
    ans = cached_call(cache, client, key, PROMPT, text, SCHEMA, model=model, max_tokens=16000)
    usage = (cache.get(key) or {}).get("usage") or {}
    sentences, unknown, fails = check(ans.get("sentences") or [], text, ests, sizes, context)
    o = {"record_id": rid, "status": "check" if fails or unknown else "ok", "model": model, "prompt_hash": prompt_hash(),
         "written_at": time.strftime("%Y-%m-%dT%H:%M:%S"), "summary": " ".join(s["text"].strip() for s in sentences),
         "sentences": sentences, "unknown_ids": unknown, "number_fails": fails, "usage": usage,
         "cost": cost(usage.get("input_tokens", 0), usage.get("output_tokens", 0) + usage.get("thinking_tokens", 0), model)}
    (folder / "summary.json").write_text(json.dumps(o, indent=1, ensure_ascii=False), encoding="utf-8")
    return o


def report():
    rows = []
    for f in sorted(SPLIT.glob("*/summary.json")):
        o = json.loads(f.read_text(encoding="utf-8"))
        rows.append(o)
        print(f"{o['record_id']}  {o['status']:5}  {len(o['sentences'])} sentences  ${o['cost']:.3f}"
              + (f"  fails: {', '.join(x['number'] for x in o['number_fails'])}" if o["number_fails"] else "")
              + (f"  unknown ids: {', '.join(o['unknown_ids'])}" if o["unknown_ids"] else ""))
    print(f"{len(rows)} summaries, {sum(o['status'] == 'ok' for o in rows)} ok, ${sum(o['cost'] for o in rows):.2f}")
    return 0


def main() -> int:
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--rid", action="append", default=[])
    ap.add_argument("--ids", help="a file of record ids")
    ap.add_argument("--all", action="store_true", help="every paper with a study page (dashboard/papers/pages.json)")
    ap.add_argument("--workers", type=int, default=4)
    ap.add_argument("--yes", action="store_true")
    ap.add_argument("--report", action="store_true")
    ap.add_argument("--show", help="print the record text the model would see for one paper, no call")
    a = ap.parse_args()
    if a.report:
        return report()
    if a.show:
        print(record_brief(a.show)[0]); return 0
    ids = list(a.rid)
    if a.ids:
        ids += [x for x in Path(a.ids).read_text().split() if x]
    if a.all:
        ids += list(json.loads((T.ROOT / "dashboard" / "papers" / "pages.json").read_text()))
    ids = list(dict.fromkeys(ids))
    if not ids:
        ap.error("--rid, --ids or --all")
    print(f"study summary prompt {prompt_hash()}; {len(ids)} paper(s), one call each (about $0.05 a paper)")
    if not a.yes and sys.stdin.isatty() and input("proceed? [y/N] ").strip().lower() != "y":
        return 1
    client = make_client()

    def work(rid):
        try:
            return run(rid, client)
        except Exception as e:                                   # noqa: BLE001
            return {"record_id": rid, "status": f"error: {str(e)[:200]}"}

    with ThreadPoolExecutor(max_workers=a.workers) as ex:
        for k, f in enumerate(as_completed([ex.submit(work, rid) for rid in ids]), 1):
            o = f.result()
            extra = f" {len(o['sentences'])} sentences, ${o['cost']:.3f}" + (f", fails {[x['number'] for x in o['number_fails']]}" if o.get("number_fails") else "") if "sentences" in o else ""
            print(f"[{k}/{len(ids)}] {o['record_id']} {o['status']}{extra}", flush=True)
    return 0


if __name__ == "__main__":
    sys.exit(main())
