#!/usr/bin/env python3
"""The reference arm's mean where a contrast has none (the user, 29 Nov 2026). A regression coefficient, a difference-in-differences
or a mean difference in the outcome's units becomes a ratio (and so enters the pooled model, scripts/analysis/meta.py) only with the
reference arm's mean on that outcome, which papers print in a table note ("control mean"), a descriptive table or the text rather
than next to the coefficient. For every main full-sample performance contrast of a record with no reference row carrying a mean,
the model reads the full text for the reference arm's mean, SD and n on that outcome, with page and verbatim quote; quotes are
checked against the page. Writes labeling/ref_means/<rid>.json; meta.py reads the folder.

    python3 -m scripts.extraction.ref_means --ids FILE|all [--model gemini-4-neon] [--yes]
"""
import argparse
import hashlib
import json
import sys
from concurrent.futures import ThreadPoolExecutor, as_completed
from pathlib import Path

if __package__ in (None, ""):
    sys.path.insert(0, str(Path(__file__).resolve().parents[2]))
    __package__ = "scripts.extraction"

from .checks import value_of as V  # noqa: E402
from .llm import Cache, cached_call, client as make_client  # noqa: E402
from .merge import norm_s  # noqa: E402
from ..paths import ROOT  # noqa: E402
from ..screening.fulltext_judge import load_text, norm  # noqa: E402

STORE = ROOT / "labeling" / "llm"
OUT = ROOT / "labeling" / "ref_means"
PERFORMANCE = ("productivity_time", "productivity_quality")
CONVERTIBLE = ("regression_coefficient", "difference_in_differences", "mean_difference", "interaction", None, "")
num = lambda x: (float(V(x)) if isinstance(V(x), (int, float)) and not isinstance(V(x), bool) else None)
FULL = lambda s: not s or norm_s(str(s)) in ("", "full sample", "all", "overall", "pooled", "total")

PROMPT = """# The reference arm's mean on each outcome

You are given the full text of a study in which people worked with or without a generative AI, and a list of outcomes for
which an earlier extraction has the contrast (a coefficient, a difference) but not the reference arm's own level. For each
listed outcome, find the mean of the reference arm (the people working without the AI, named in the list) on that outcome,
as the paper prints it anywhere: a table note ("control mean", "mean of the dependent variable in the control group"), a
descriptive or balance table, the text, a figure's printed values. Give also its standard deviation and the number of people or
observations when printed. Numbers exactly as printed, in the outcome's own units; no unit conversion, no computation. When
the paper prints only the full sample's mean (both arms together), give it under `sample_mean` instead and leave `mean` null.
Leave `mean` null when the reference arm's mean is not printed. Every number carries `page` (from the `=== PAGE n ===`
markers) and `quote`, a verbatim passage of at most 200 characters from that page containing it.

Answer as JSON: {"outcomes": [{"need_id", "mean", "sd", "n", "sample_mean", "page", "quote", "note"}], "notes": one or two
sentences on where the paper reports arm-level descriptives, or that it does not}.
"""
SCHEMA = {"type": "object", "properties": {
    "outcomes": {"type": "array", "items": {"type": "object", "properties": {
        "need_id": {"type": "string"}, "mean": {"type": "number", "nullable": True}, "sd": {"type": "number", "nullable": True},
        "n": {"type": "number", "nullable": True}, "sample_mean": {"type": "number", "nullable": True}, "page": {"type": "integer", "nullable": True},
        "quote": {"type": "string"}, "note": {"type": "string"}}, "required": ["need_id", "mean", "sd", "n", "sample_mean", "page", "quote", "note"]}},
    "notes": {"type": "string"}}, "required": ["outcomes", "notes"]}


def phash():
    return hashlib.sha256((PROMPT + json.dumps(SCHEMA, sort_keys=True)).encode()).hexdigest()[:10]


def stored_needs(rid):
    """The needs a paper's stored answer was asked for (labeling/ref_means/<rid>.json)."""
    f = OUT / f"{rid}.json"
    return json.loads(f.read_text(encoding="utf-8")).get("needs") if f.exists() else None


def needs_of(rec):
    """The outcomes of a record whose main full-sample performance contrasts have no reference row with a mean."""
    needs = []
    for t in rec["tasks"]:
        # arm ids and measure names are a task's own: a second task with an arm "C" and a "completion time" is asked for too
        arms = {V(a.get("arm_id")): a for a in t.get("arms") or []}
        seen = set()
        rows = t.get("results") or []
        base = {}
        for r in rows:
            if V(r.get("vs_arm")) is None and num(r.get("mean")) is not None:
                base[(V(r.get("arm")), norm_s(str(V(r.get("measure")) or "")), norm_s(str(V(r.get("subgroup")) or "")), norm_s(str(V(r.get("horizon")) or "")))] = r
        for r in rows:
            if V(r.get("vs_arm")) is None or V(r.get("role")) != "main" or not FULL(V(r.get("subgroup"))):
                continue
            if V(r.get("finding_type")) not in PERFORMANCE or V(r.get("effect_type")) not in CONVERTIBLE:
                continue
            if V(r.get("effect_type")) in (None, "") and num(r.get("mean")) is None:
                continue
            k = (V(r.get("vs_arm")), norm_s(str(V(r.get("measure")) or "")), norm_s(str(V(r.get("subgroup")) or "")), norm_s(str(V(r.get("horizon")) or "")))
            if k in base or k in seen:
                continue
            seen.add(k)
            ref = arms.get(k[0], {})
            needs.append({"need_id": f"N{len(needs) + 1}", "task_id": t["task_id"], "task": V(t.get("task_name")), "measure": V(r.get("measure")), "unit": V(r.get("measure_unit")),
                          "subgroup": V(r.get("subgroup")) or "full sample", "horizon": V(r.get("horizon")) or "", "ref_arm": k[0], "ref_label": V(ref.get("arm_label")),
                          "ref_description": str(V(ref.get("arm_description")) or "")[:160], "effect_type": V(r.get("effect_type")), "effect": V(r.get("effect_reported")),
                          "estimate_id": V(r.get("estimate_id"))})
    return needs


def scaffold(needs):
    lines = ["## The outcomes (the reference arm named for each)"]
    for n in needs:
        lines.append(f"- {n['need_id']}: task {n['task_id']} ({n['task']}); outcome: {n['measure']}" + (f" [{n['unit']}]" if n["unit"] else "")
                     + (f"; subgroup {n['subgroup']}" if n["subgroup"] != "full sample" else "") + (f"; horizon {n['horizon']}" if n["horizon"] else "")
                     + f"; reference arm {n['ref_arm']}: {n['ref_label']} — {n['ref_description']}; the contrast extracted: {n['effect_type']} {n['effect']}")
    return "\n".join(lines)


def check_quotes(ans, pages):
    found = total = 0
    for x in ans.get("outcomes") or []:
        if x.get("mean") is None and x.get("sample_mean") is None:
            x["found"] = None; continue
        total += 1
        q = norm(x.get("quote") or ""); pg = pages.get(x.get("page")) or ""
        x["found"] = bool(q) and (q in pg or any(q in p for p in pages.values()))
        found += x["found"]
    return found, total


def run(rid, client, model, cache, max_tokens):
    rec = json.loads((ROOT / "labeling/split" / rid / "record.json").read_text(encoding="utf-8")); rec = rec.get("record", rec)
    needs = needs_of(rec)
    if not needs:
        return {"record": rid, "needs": [], "outcomes": [], "skipped": "nothing needed"}
    raw, pages = load_text(rid)
    if raw is None:
        return {"record": rid, "needs": needs, "error": "no text"}
    # the key holds what was asked: an answer's N1, N2 … belong to this list of needs and to no other. An answer stored before
    # the key held it is used only where the paper's list is the one it was asked for
    asked = hashlib.sha256(scaffold(needs).encode()).hexdigest()[:10]
    key = f"ref_means:{rid}" if (cache.get(f"ref_means:{rid}") and stored_needs(rid) == needs) else f"ref_means:{rid}:{asked}"
    ans = cached_call(cache, client, key, PROMPT, raw + "\n\n" + scaffold(needs), SCHEMA, model=model, max_tokens=max_tokens)
    found, total = check_quotes(ans, pages)
    by = {n["need_id"]: n for n in needs}
    for x in ans.get("outcomes") or []:
        x.update({k: by.get(x.get("need_id"), {}).get(k) for k in ("task_id", "measure", "subgroup", "horizon", "ref_arm", "estimate_id")})
    out = {"record": rid, "model": model, "prompt": phash(), "needs": needs, **ans, "quotes_found": found, "quotes_total": total}
    OUT.mkdir(parents=True, exist_ok=True)
    (OUT / f"{rid}.json").write_text(json.dumps(out, indent=1, ensure_ascii=False), encoding="utf-8")
    return out


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--ids", required=True, help="a file of record ids, or 'all' for the analysis set"); ap.add_argument("--model", default="gemini-4-neon")
    ap.add_argument("--max-tokens", type=int, default=60000); ap.add_argument("--yes", action="store_true")
    a = ap.parse_args()
    if a.ids == "all":
        ids = [l.split("#")[0].strip() for l in (ROOT / "labeling/complexity/pairwise/full_neon/ids.txt").read_text().splitlines() if l.split("#")[0].strip()]
        cfg = json.loads((ROOT / "dashboard/data/config.json").read_text())
        dropped = set(json.load(open(ROOT / "dashboard/data" / cfg["release"] / "exclusions.json"))["dropped"]); ids = [r for r in ids if r not in dropped]
    else:
        ids = [l.split("#")[0].strip() for l in Path(a.ids).read_text().splitlines() if l.split("#")[0].strip()]
    need = {}
    for rid in ids:
        f = ROOT / "labeling/split" / rid / "record.json"
        if f.exists():
            rec = json.loads(f.read_text(encoding="utf-8")); rec = rec.get("record", rec); n = needs_of(rec)
            if n: need[rid] = n
    chars = sum(len((ROOT / "data/pdfs/txt" / f"{rid}.txt").read_text(errors="ignore")) if (ROOT / "data/pdfs/txt" / f"{rid}.txt").exists() else 0 for rid in need)
    print(f"{len(ids)} papers; {len(need)} with contrasts lacking a reference mean ({sum(len(v) for v in need.values())} outcomes); about {chars // 4:,} input tokens")
    store = STORE / f"ref_means_{phash()}_{a.model}"; store.mkdir(parents=True, exist_ok=True); cache = Cache(store / "calls.jsonl")
    if not a.yes:
        print("pass --yes to run"); return 0
    client = make_client(); tot = {"needs": 0, "mean": 0, "sample": 0, "found": 0, "total": 0}
    with ThreadPoolExecutor(max_workers=4) as ex:
        futs = {ex.submit(run, rid, client, a.model, cache, a.max_tokens): rid for rid in need}
        for f in as_completed(futs):
            o = f.result()
            if "error" in o: print(f"  {o['record']}: {o['error']}"); continue
            got = sum(1 for x in o["outcomes"] if x.get("mean") is not None); smp = sum(1 for x in o["outcomes"] if x.get("mean") is None and x.get("sample_mean") is not None)
            tot["needs"] += len(o["needs"]); tot["mean"] += got; tot["sample"] += smp; tot["found"] += o["quotes_found"]; tot["total"] += o["quotes_total"]
            print(f"  {o['record']}: {len(o['needs'])} outcomes, reference mean found {got}, full-sample mean only {smp}, quotes {o['quotes_found']}/{o['quotes_total']}")
    print(f"outcomes {tot['needs']}: reference mean {tot['mean']}, sample mean only {tot['sample']}, quotes found {tot['found']}/{tot['total']}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
