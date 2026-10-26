#!/usr/bin/env python3
"""Blind scoring of task complexity from the four descriptive fields of each task.

    python3 -m scripts.extraction.complexity [--ids FILE] [--runs 2] [--yes]

The scorer sees the four descriptions of one task (knowledge_education,
goal_path_specification, interdependence, resources_context) and the rubric
(labeling/complexity_rubric.md), nothing else of the paper; two runs give a
model-vs-model agreement per dimension. The call is keyed by a hash of the four texts, so a
corrected description is re-scored and an unchanged one costs nothing. A task is Complex when
at least three of the four dimensions score yes. Written to
labeling/complexity/<rid>.json; these scores never enter Metalens (the coder scores
blind too).
"""

import argparse
import hashlib
import json
import sys
import time
from concurrent.futures import ThreadPoolExecutor, as_completed
from pathlib import Path

if __package__ in (None, ""):
    sys.path.insert(0, str(Path(__file__).resolve().parents[2]))
    __package__ = "scripts.extraction"

from . import schema as S  # noqa: E402
from . import taxonomy as T  # noqa: E402
from .checks import value_of  # noqa: E402
from .extract import MODEL_DIR, load_model, store_dir  # noqa: E402
from .llm import MODEL, Cache, cached_call, client as make_client  # noqa: E402

COMPLEXITY = T.EXTRACTION / "complexity"
DIMS = [f for f, _, _ in T.COMPLEXITY]


def descriptions(task):
    return {f: (value_of(task.get(f)) or "") for f in DIMS}


def desc_hash(d):
    return hashlib.sha256(json.dumps(d, sort_keys=True).encode()).hexdigest()[:12]


def user_text(d):
    return "\n\n".join(f"## {label}\n\n{d[f] or '(no description)'}" for f, _, label in T.COMPLEXITY)


def score_task(cache, client, d, runs, model):
    h = desc_hash(d)
    out = []
    for r in range(1, runs + 1):
        ans = cached_call(cache, client, f"complexity:{r}:{h}", S.complexity_prompt(), user_text(d),
                          S.COMPLEXITY_SCHEMA, model=model, max_tokens=4000)
        out.append({f: {"score": (ans.get(f) or {}).get("score"), "reason": (ans.get(f) or {}).get("reason", "")}
                    for f, _ in T.SCORE})
    return h, out


def score_paper(rid, client, runs=2, model=MODEL, descs=None):
    """descs: {task_id: four texts} to score instead of the model record's (the human-corrected
    descriptions at merge time)."""
    m = load_model(rid)
    if not m or m.get("status") != "done":
        return {"record_id": rid, "status": "no_record"}
    store_dir(model).mkdir(parents=True, exist_ok=True)      # the store of this prompt version may not exist yet
    cache = Cache(store_dir(model) / f"{rid}.jsonl")
    tasks = []
    for t in m["record"].get("tasks") or []:
        tid = value_of(t.get("task_id"))
        d = (descs or {}).get(tid) or descriptions(t)
        h, runs_out = score_task(cache, client, d, runs, model)
        yes = {f: sum(1 for r in runs_out if r[f]["score"] == "yes") for f, _ in T.SCORE}
        final = {f: ("yes" if yes[f] * 2 >= len(runs_out) + (len(runs_out) % 2) else "no") for f, _ in T.SCORE}
        # with two runs a split dimension is `no` (the conservative side); it shows as disagreement
        if len(runs_out) == 2:
            final = {f: ("yes" if yes[f] == 2 else "no") for f, _ in T.SCORE}
        tasks.append({"task_id": tid, "desc_hash": h, "runs": runs_out, "scores": final,
                      "agree": {f: (yes[f] in (0, len(runs_out))) for f, _ in T.SCORE},
                      "complex": sum(v == "yes" for v in final.values()) >= 3})
    out = {"record_id": rid, "status": "done", "model": model, "scored_at": time.strftime("%Y-%m-%dT%H:%M:%S"),
           "runs": runs, "tasks": tasks}
    COMPLEXITY.mkdir(parents=True, exist_ok=True)
    (COMPLEXITY / f"{rid}.json").write_text(json.dumps(out, indent=1, ensure_ascii=False), encoding="utf-8")
    return out


def load_complexity(rid):
    p = COMPLEXITY / f"{rid}.json"
    return json.loads(p.read_text(encoding="utf-8")) if p.exists() else None


def main() -> int:
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--ids")
    ap.add_argument("--runs", type=int, default=2)
    ap.add_argument("--workers", type=int, default=4)
    ap.add_argument("--model", default=MODEL)
    ap.add_argument("--yes", action="store_true")
    a = ap.parse_args()
    ids = [x for x in Path(a.ids).read_text().split() if x] if a.ids else [p.stem for p in sorted(MODEL_DIR.glob("*.json"))]
    print(f"{len(ids)} records, {a.runs} runs per task (a few hundred tokens each)")
    if not a.yes and sys.stdin.isatty() and input("proceed? [y/N] ").strip().lower() != "y":
        return 1
    client = make_client()

    def work(rid):
        try:
            return score_paper(rid, client, a.runs, a.model)
        except Exception as e:
            return {"record_id": rid, "status": f"error: {str(e)[:200]}"}

    agree = {f: [0, 0] for f, _ in T.SCORE}
    with ThreadPoolExecutor(max_workers=a.workers) as ex:
        for k, f in enumerate(as_completed({ex.submit(work, rid) for rid in ids}), 1):
            r = f.result()
            if r.get("status") != "done":
                print(f"[{k}/{len(ids)}] {r['record_id']} {r['status']}")
                continue
            for t in r["tasks"]:
                for fld, _ in T.SCORE:
                    agree[fld][0] += int(t["agree"][fld])
                    agree[fld][1] += 1
            print(f"[{k}/{len(ids)}] {r['record_id']} " + "  ".join(
                f"{t['task_id']}: {''.join('Y' if t['scores'][fld] == 'yes' else 'n' for fld, _ in T.SCORE)}"
                + (" complex" if t["complex"] else "") for t in r["tasks"]))
    for fld, _ in T.SCORE:
        n, d = agree[fld]
        if d:
            print(f"   {fld:<8} runs agree on {n}/{d} tasks")
    return 0


if __name__ == "__main__":
    sys.exit(main())
