#!/usr/bin/env python3
"""The task label from the task card: one short call per task over what the participants did, who did it and the
paper's own sentence (the card the complexity comparison uses), with the taxonomy's purpose rule. Two runs; a third
when they disagree; the majority is adopted with an uncertainty marker, no majority routes the task to a coder.

    python3 -m scripts.extraction.task_label --all --yes            # every split paper; writes task_labels.json per paper
    python3 -m scripts.extraction.task_label --rid <rid> --yes
    python3 -m scripts.extraction.task_label --annotate               # record.json: task_label <- adopted, pass d's kept as task_label_d
    python3 -m scripts.extraction.task_label --summary                # labeling/split/task_labels.csv and the agreement figures

Cached under labeling/llm/task_label_<prompt hash>_<model>/<rid>.jsonl (key task:<task_id>:run=<r>).
"""
import argparse
import csv
import hashlib
import json
import sys
from collections import Counter
from pathlib import Path

if __package__ in (None, ""):
    sys.path.insert(0, str(Path(__file__).resolve().parents[2]))
    __package__ = "scripts.extraction"

from . import taxonomy as T  # noqa: E402
from .llm import MODEL, Cache, cached_call, client as make_client, cost  # noqa: E402
from .records import SPLIT  # noqa: E402

ROOT = Path(__file__).resolve().parents[2]
STORE = ROOT / "labeling" / "llm"
COMPLEXITY = ("knowledge_education", "goal_path_specification", "interdependence", "resources_context")


def prompt():
    return ("# The task's label\n\nYou see one task card from a study of generative AI at work: what the participants did, who did it, the "
            "paper's own sentence, and notes on what the task demanded. Assign the category the core activity of the task falls in.\n\n"
            + T.help_text("task_label", "task") +
            "\n\nAnswer as JSON: `task_label` (one code), `task_label_also` (the other codes that also fit, best first, empty when none), "
            "`confidence` (1 when one category clearly fits; 0.5 when two fit about equally; lower when none fits well), `reason` (one sentence).")


SCHEMA = {"type": "object", "properties": {"task_label": {"type": "string"}, "task_label_also": {"type": "array", "items": {"type": "string"}},
                                           "confidence": {"type": "number"}, "reason": {"type": "string"}},
          "required": ["task_label", "task_label_also", "confidence", "reason"]}


def phash():
    return hashlib.sha256((prompt() + json.dumps(SCHEMA, sort_keys=True)).encode()).hexdigest()[:10]


def val(x):
    return x.get("value") if isinstance(x, dict) else x


def cards(rid):
    """One card per task of the primary run: pass a's task plus pass d's complexity notes when the design file reads."""
    es = json.loads((SPLIT / rid / "estimands.json").read_text(encoding="utf-8"))
    title = (json.loads((SPLIT / rid / "record.json").read_text(encoding="utf-8")).get("title") or "")
    design = {}
    try:
        design = {t.get("task_id"): t for t in json.loads((SPLIT / rid / "design.json").read_text(encoding="utf-8")).get("tasks") or []}
    except Exception:  # noqa: BLE001  (the design file may be mid-write)
        pass
    out = []
    for t in es.get("tasks") or []:
        d = design.get(t["task_id"], {})
        lines = [f"Paper: {title}", f"Task: {t.get('name', '')}", f"What people did: {t.get('description', '')}", f"Who did it: {t.get('sample', '')}"]
        if t.get("quote"):
            lines.append(f"The paper's sentence (p. {t.get('page')}): “{t['quote']}”")
        for f in COMPLEXITY:
            v = val(d.get(f))
            if v:
                lines.append(f"{f.replace('_', ' ').capitalize()}: {v}")
        if val(d.get("task_notes")):
            lines.append(f"Notes: {val(d.get('task_notes'))}")
        out.append((t["task_id"], "\n".join(lines), val(d.get("task_label"))))
    return out


def label_paper(rid, client, model, store, usage):
    cache = Cache(store / f"{rid}.jsonl")
    result = {}
    for tid, card, d_label in cards(rid):
        runs = {}
        for r in ("r1", "r2"):
            key = f"task:{tid}:run={r}"
            runs[r] = cached_call(cache, client, key, prompt(), card, SCHEMA, model=model, max_tokens=1500)
            u = (cache.get(key) or {}).get("usage") or {}
            for k in ("input_tokens", "output_tokens"):
                usage[k] += u.get(k) or 0
        if runs["r1"].get("task_label") != runs["r2"].get("task_label"):
            key = f"task:{tid}:run=r3"
            runs["r3"] = cached_call(cache, client, key, prompt(), card, SCHEMA, model=model, max_tokens=1500)
            u = (cache.get(key) or {}).get("usage") or {}
            for k in ("input_tokens", "output_tokens"):
                usage[k] += u.get(k) or 0
        votes = Counter(a.get("task_label") for a in runs.values())
        top, n = votes.most_common(1)[0]
        if n >= 2:
            adopted, settled = top, ("two runs" if len(runs) == 2 else "third run")
        else:
            adopted, settled = None, "unsettled"
        result[tid] = {"runs": {r: {k: a.get(k) for k in ("task_label", "task_label_also", "confidence", "reason")} for r, a in runs.items()},
                       "adopted": adopted, "settled_by": settled, "confidence": round(sum(float(a.get("confidence") or 0) for a in runs.values()) / len(runs), 2),
                       "also": sorted({x for a in runs.values() for x in (a.get("task_label_also") or [])}), "task_label_d": d_label}
    (SPLIT / rid / "task_labels.json").write_text(json.dumps({"prompt": phash(), "model": model, "tasks": result}, indent=1, ensure_ascii=False), encoding="utf-8")
    return result


def annotate(rid):
    """record.json: task_label takes the adopted label (pass d's value kept in task_label_d); _runs and the issues."""
    f = SPLIT / rid / "task_labels.json"
    if not f.exists():
        return 0
    tl = json.loads(f.read_text(encoding="utf-8"))["tasks"]
    rp = SPLIT / rid / "record.json"
    rec = json.loads(rp.read_text(encoding="utf-8"))
    issues = [i for i in rec.get("issues", []) if i["code"] not in ("task_label_unsettled", "task_label_by_third_run")
              and not (i["code"] in ("runs_settled", "runs_unsettled", "runs_disagree") and i["path"].endswith(".task_label"))]   # the card decides the label
    n = 0
    for ti, t in enumerate(rec["record"].get("tasks") or []):
        tid = val(t.get("task_id"))
        r = tl.get(tid)
        if not r:
            continue
        cur = t.get("task_label")
        d_val = val(cur) if "task_label_d" not in t else t["task_label_d"]
        t["task_label_d"] = d_val
        runs = r["runs"]; adopted = r["adopted"]
        alt = {"task_label": [[a["task_label"], 1] for a in runs.values() if a["task_label"] != adopted]} if adopted else {}
        if adopted:
            if isinstance(cur, dict):
                cur["value"] = adopted; cur["source"] = "task card"
            else:
                t["task_label"] = {"value": adopted, "source": "task card"}
            t["task_label_runs"] = {"found": sum(1 for a in runs.values() if a["task_label"] == adopted), "of": len(runs), "alt": alt, "settled_by": r["settled_by"], "confidence": r["confidence"]}
            if r["settled_by"] == "third run":
                issues.append({"severity": "info", "path": f"tasks[{ti}].task_label", "code": "task_label_by_third_run", "message": f"{adopted} by 2 of 3 runs ({', '.join(a['task_label'] for a in runs.values())})"})
        else:
            t["task_label_runs"] = {"found": 1, "of": len(runs), "alt": {"task_label": [[a["task_label"], 1] for a in runs.values()]}, "settled_by": "unsettled", "confidence": r["confidence"]}
            issues.append({"severity": "warn", "path": f"tasks[{ti}].task_label", "code": "task_label_unsettled", "message": "three runs, three labels: " + ", ".join(a["task_label"] for a in runs.values())})
        n += 1
    rec["issues"] = issues
    rec["issues_warn"] = sum(i["severity"] == "warn" for i in issues); rec["issues_fail"] = sum(i["severity"] == "fail" for i in issues)
    rp.write_text(json.dumps(rec, indent=1, ensure_ascii=False), encoding="utf-8")
    return n


def summary():
    rows = []
    for f in sorted(SPLIT.glob("*/task_labels.json")):
        rid = f.parent.name
        tl = json.loads(f.read_text(encoding="utf-8"))["tasks"]
        names = {t["task_id"]: t.get("name", "") for t in json.loads((SPLIT / rid / "estimands.json").read_text(encoding="utf-8")).get("tasks") or []}
        d2 = {}
        p2 = SPLIT / rid / "runs" / "r2" / "design.json"
        if p2.exists():
            try:
                d2 = {t.get("task_id"): val(t.get("task_label")) for t in json.loads(p2.read_text(encoding="utf-8")).get("tasks") or []}
            except Exception:  # noqa: BLE001
                pass
        for tid, r in tl.items():
            runs = r["runs"]
            rows.append({"record_id": rid, "task_id": tid, "name": names.get(tid, "")[:60], "pass_d": r.get("task_label_d"), "pass_d_r2": d2.get(tid),
                         "r1": runs.get("r1", {}).get("task_label"), "r2": runs.get("r2", {}).get("task_label"), "r3": runs.get("r3", {}).get("task_label"),
                         "adopted": r["adopted"], "settled_by": r["settled_by"], "confidence": r["confidence"], "also": "|".join(r["also"])})
    with (SPLIT / "task_labels.csv").open("w", newline="") as f:
        w = csv.DictWriter(f, fieldnames=list(rows[0].keys())); w.writeheader(); w.writerows(rows)
    n = len(rows)
    print(f"{n} tasks | r1 = r2: {sum(1 for r in rows if r['r1'] == r['r2'])} | settled by a third run: {sum(1 for r in rows if r['settled_by'] == 'third run')} | unsettled: {sum(1 for r in rows if r['settled_by'] == 'unsettled')}")
    print(f"adopted = pass d (primary): {sum(1 for r in rows if r['adopted'] and r['adopted'] == r['pass_d'])} of {sum(1 for r in rows if r['adopted'])} | pass d primary = pass d r2: {sum(1 for r in rows if r['pass_d'] and r['pass_d'] == r['pass_d_r2'])} of {sum(1 for r in rows if r['pass_d'] and r['pass_d_r2'])}")
    print("labels:", Counter(r["adopted"] for r in rows).most_common(8))
    print(f"-> {SPLIT / 'task_labels.csv'}")


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--rid", action="append"); ap.add_argument("--all", action="store_true"); ap.add_argument("--model", default=MODEL)
    ap.add_argument("--annotate", action="store_true"); ap.add_argument("--summary", action="store_true"); ap.add_argument("--yes", action="store_true")
    a = ap.parse_args()
    rids = a.rid or (sorted(d.name for d in SPLIT.iterdir() if (d / "estimands.json").exists()) if (a.all or a.annotate or a.summary) else [])
    if a.annotate:
        print("annotated tasks:", sum(annotate(r) for r in rids)); return 0
    if a.summary:
        summary(); return 0
    if not rids:
        ap.error("--rid or --all")
    print(f"{len(rids)} papers, prompt {phash()}")
    if not a.yes:
        print("pass --yes to run"); return 0
    store = STORE / f"task_label_{phash()}_{a.model}"; store.mkdir(parents=True, exist_ok=True)
    client = make_client(); usage = Counter()
    for i, rid in enumerate(rids, 1):
        res = label_paper(rid, client, a.model, store, usage)
        print(f"  {i}/{len(rids)} {rid}: {len(res)} tasks, " + ", ".join(f"{t}={r['adopted'] or '?'}" + ("*" if r['settled_by'] != 'two runs' else "") for t, r in res.items()), flush=True)
    print(f"${cost(usage['input_tokens'], usage['output_tokens'], a.model):.2f}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
