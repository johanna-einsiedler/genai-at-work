#!/usr/bin/env python3
"""Map the subgroup strings of the result rows to a small set of higher-level subgroup categories.

    python3 -m scripts.extraction.subgroups [--release DIR] [--yes]

Reads the distinct `subgroup` values of the release's results table (default: the release named in
dashboard/data/config.json), asks the model once for each distinct string (cached under
labeling/llm/subgroups_<model>/, keyed by the string), and writes labeling/taxonomy/subgroups.json:
{string: {"category": code, "kind": "level" | "contrast" | "full_sample", "note": why}}. The
categories are the fixed list SUBGROUP_CATEGORIES below; a string that contrasts two levels
("Female vs Male") is kind "contrast" with the same category. Nothing in the record changes: the
mapping is a layer the taxonomy page and later analyses read.
"""
import argparse
import json
import sys
from pathlib import Path

if __package__ in (None, ""):
    sys.path.insert(0, str(Path(__file__).resolve().parents[2]))
    __package__ = "scripts.extraction"

from .llm import MODEL, Cache, cached_call, client as make_client, cost  # noqa: E402
from ..paths import ROOT  # noqa: E402

OUT = ROOT / "labeling" / "taxonomy" / "subgroups.json"
STORE = ROOT / "labeling" / "llm"
SUBGROUP_CATEGORIES = [
    ("skill_prior_performance", "prior skill or performance: baseline ability, test score, productivity rank, quality tier before the treatment"),
    ("experience_tenure", "experience or tenure: years on the job, seniority, junior versus senior, newcomers"),
    ("education", "education level or degree"),
    ("ai_familiarity_use", "prior familiarity with or use of AI tools, frequent versus infrequent users"),
    ("gender", "gender"),
    ("age", "age bands"),
    ("occupation_role", "occupation, role or job type, specialty"),
    ("language_region", "native language, country or region"),
    ("expertise_domain", "domain expertise versus laypeople, professionals versus students"),
    ("firm_team", "firm, team or site characteristics: size, sector, location of the unit"),
    ("task_variant", "a variant of the task: difficulty, task type within the study, question type"),
    ("treatment_dose", "intensity or timing of the treatment: adopters, compliers, heavy users, early versus late"),
    ("time_period", "a period or wave of the study, before versus after, week of the study"),
    ("other", "none of the above"),
]
SYSTEM = """# Higher-level subgroup categories

You are given subgroup strings as the extraction wrote them, one per line, from papers on people
working with generative AI. For each string give the category it belongs to from the list below,
whether the string names one level of the split ("Female"), a contrast between levels ("Female vs
Male"), or the full sample, and one short note on why. Use the codes exactly as written.

Categories:
""" + "\n".join(f"- `{c}`: {d}" for c, d in SUBGROUP_CATEGORIES) + """

Answer as JSON: {"items": [{"string": ..., "category": code, "kind": "level" | "contrast" | "full_sample", "note": ...}]},
one item per input string, the string copied exactly.
"""
SCHEMA = {"type": "object", "properties": {"items": {"type": "array", "items": {"type": "object", "properties": {
    "string": {"type": "string"}, "category": {"type": "string"}, "kind": {"type": "string"}, "note": {"type": "string"}},
    "required": ["string", "category", "kind", "note"]}}}, "required": ["items"]}
FULL = {"", "full sample", "all", "overall", "pooled", "whole sample", "entire sample", "all participants", "total"}


def strings_of(release_dir):
    t = json.loads((release_dir / "tables" / "results.json").read_text(encoding="utf-8"))
    cols = [c["name"] for c in t["columns"]]
    si = cols.index("subgroup")
    out = {}
    for r in t["rows"]:
        v = r["v"][si]
        if v in (None, ""):
            continue
        s = str(v).strip()
        out[s] = out.get(s, 0) + 1
    return out


def main() -> int:
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--release", help="release folder (default: dashboard/data/<config.release>)")
    ap.add_argument("--model", default=MODEL)
    ap.add_argument("--yes", action="store_true")
    a = ap.parse_args()
    rel = Path(a.release) if a.release else ROOT / "dashboard" / "data" / json.loads((ROOT / "dashboard" / "data" / "config.json").read_text())["release"]
    counts = strings_of(rel)
    done = json.loads(OUT.read_text(encoding="utf-8")) if OUT.exists() else {}
    todo = [s for s in counts if s not in done and s.lower() not in FULL]
    for s in counts:
        if s.lower() in FULL:
            done[s] = {"category": "full_sample", "kind": "full_sample", "note": "the whole sample", "rows": counts[s]}
    print(f"{len(counts)} distinct subgroup strings, {len(todo)} to map")
    if todo:
        if not a.yes:
            print("one call; pass --yes to run")
            return 0
        codes = {c for c, _ in SUBGROUP_CATEGORIES}
        cache = Cache(STORE / f"subgroups_{a.model}" / "strings.jsonl")
        cache.path.parent.mkdir(parents=True, exist_ok=True)
        client = make_client()
        for i in range(0, len(todo), 60):
            chunk = todo[i:i + 60]
            user = "\n".join(chunk)
            import hashlib
            key = "map:" + hashlib.sha256((SYSTEM + user).encode()).hexdigest()[:12]
            ans = cached_call(cache, client, key, SYSTEM, user, SCHEMA, model=a.model, max_tokens=16000)
            for it in ans["items"]:
                if it["string"] in counts:
                    cat = it["category"] if it["category"] in codes else "other"
                    if it["kind"] == "full_sample" and cat == "other":      # the whole sample or a variant of it ("Full Panel", "matched sample"): no split, so no split category (filed under other until 30 Nov 2026)
                        cat = "full_sample"
                    done[it["string"]] = {"category": cat, "kind": it["kind"], "note": it["note"]}
        u = {}
        for c in cache.calls.values() if hasattr(cache, "calls") else []:
            for k in ("input_tokens", "output_tokens"):
                u[k] = u.get(k, 0) + ((c.get("usage") or {}).get(k) or 0)
        if u:
            print(f"${cost(u.get('input_tokens', 0), u.get('output_tokens', 0), a.model):.2f}")
    for s, n in counts.items():
        if s in done:
            done[s]["rows"] = n
    missing = [s for s in counts if s not in done]
    OUT.parent.mkdir(parents=True, exist_ok=True)
    OUT.write_text(json.dumps(done, indent=1, ensure_ascii=False, sort_keys=True), encoding="utf-8")
    from collections import Counter
    print("by category:", dict(Counter(v["category"] for s, v in done.items() if s in counts)))
    print(f"-> {OUT.relative_to(ROOT)}" + (f"; unmapped: {missing[:5]}" if missing else ""))
    return 0


if __name__ == "__main__":
    sys.exit(main())
