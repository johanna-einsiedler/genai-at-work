#!/usr/bin/env python3
"""The entry's kind and the task's label from the task card: one short call per entry over what the participants did, who
did it, the paper's own sentence, what was measured and the paper's other entries, with the task types and labels of
team_notes/task_labels.md (26 Nov 2026). The model decides first whether the entry is work the participants did and of
which type (single task, bundle, general work) or something else the paper reports results for; only a single task gets
a label, a bundle or general work lists the labels of its parts. Two runs; a third when they disagree on the kind or the
label; the majority is adopted, no majority leaves the entry unsettled for a coder.

    python3 -m scripts.extraction.task_label --all --yes            # every split paper; writes task_labels.json per paper
    python3 -m scripts.extraction.task_label --rid <rid> --yes
    python3 -m scripts.extraction.task_label --ids FILE --out DIR --yes   # a trial: one file per paper under DIR, the records untouched
    python3 -m scripts.extraction.task_label --annotate               # record.json: entry_type, task_label <- adopted (pass d's kept as task_label_d)
    python3 -m scripts.extraction.task_label --summary [--out DIR]    # labeling/split/task_labels.csv (or DIR/task_labels.csv) and the agreement figures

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

from . import batch as B  # noqa: E402
from . import taxonomy as T  # noqa: E402
from .llm import MODEL, Cache, cached_call, client as make_client, cost  # noqa: E402
from .records import SPLIT  # noqa: E402

ROOT = Path(__file__).resolve().parents[2]
STORE = ROOT / "labeling" / "llm"
COMPLEXITY = ("knowledge_education", "goal_path_specification", "interdependence", "resources_context")


def prompt():
    return ("# The kind of entry and the task's label\n\nYou see one entry of the tasks table of a study of generative AI at work — its card: "
            "what the participants did, who did it, the paper's own sentence, what was measured, notes on what the task demanded, and the "
            "names of the paper's other entries (so that you can tell whether this one pools, checks or is a part of another, and whether "
            "the pieces of a set are entries of their own). Decide in this order.\n\n"
            "1. Is this a piece of work the participants did? If not, say which other kind of entry it is (`entry_type`) and give no label.\n"
            "2. If it is, which task type (`entry_type`): `single_task`, `bundle` or `general_work`. The number of activities decides, not the "
            "setting: regular work observed over months is a single task when it is mainly one activity.\n"
            "3. The label. A single task gets one `task_label`. A bundle or general work gets no `task_label`; the labels of its parts go in "
            "`task_label_components`, the largest first, at most three. Define the task by what the AI helped with, then label that work "
            "as if no AI were involved.\n\n"
            "## entry_type\n\n" + T.help_text("entry_type", "task") +
            "\n\n## task_label\n\n" + T.help_text("task_label", "task") +
            "\n\n## task_label_components\n\n" + T.help_text("task_label_components", "task", with_options=False) +
            "\n\nAnswer as JSON: `entry_type` (one code), `task_label` (one code for a single task; an empty string otherwise), "
            "`task_label_proposed` (the paper's own term when task_label is other; empty otherwise), `task_label_components` (a bundle "
            "or general work: the labels of its parts, the largest first, at most three; empty otherwise), `task_label_also` (a single "
            "task: the other labels that also fit, best first; empty when none), `confidence` (1 when the kind and the label are clear; "
            "0.5 when two readings fit about equally; lower when none fits well), `reason` (one sentence).")


SCHEMA = {"type": "object", "properties": {"entry_type": {"type": "string"}, "task_label": {"type": "string"},
                                           "task_label_proposed": {"type": "string"},
                                           "task_label_components": {"type": "array", "items": {"type": "string"}},
                                           "task_label_also": {"type": "array", "items": {"type": "string"}},
                                           "confidence": {"type": "number"}, "reason": {"type": "string"}},
          "required": ["entry_type", "task_label", "task_label_proposed", "task_label_components", "task_label_also", "confidence", "reason"]}
ANSWER_KEYS = ("entry_type", "task_label", "task_label_proposed", "task_label_components", "task_label_also", "confidence", "reason")


CARD_VERSION = "card v3 (26 Nov 2026): the outcomes measured and the paper's other entries are on the card"     # part of the hash: a card change is a prompt change


def phash():
    return hashlib.sha256((prompt() + json.dumps(SCHEMA, sort_keys=True) + CARD_VERSION).encode()).hexdigest()[:10]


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
    outs = {o["outcome_id"]: o for o in es.get("outcomes") or []}
    out = []
    for t in es.get("tasks") or []:
        d = design.get(t["task_id"], {})
        lines = [f"Paper: {title}", f"Task: {t.get('name', '')}", f"What people did: {t.get('description', '')}", f"Who did it: {t.get('sample', '')}"]
        if t.get("quote"):
            lines.append(f"The paper's sentence (p. {t.get('page')}): “{t['quote']}”")
        # what the output is judged on (the label's definition turns on it; the task-label review of 24 Nov 2026 found the card without it)
        oids = list(dict.fromkeys(e["outcome_id"] for e in es.get("estimands") or [] if e.get("task_id") == t["task_id"] and e.get("outcome_id") in outs))
        if oids:
            lines.append("What was measured: " + "; ".join(f"{outs[o]['measure']} ({outs[o].get('how_measured', '')})" for o in oids[:6]))
        for f in COMPLEXITY:
            v = val(d.get(f))
            if v:
                lines.append(f"{f.replace('_', ' ').capitalize()}: {v}")
        if val(d.get("task_notes")):
            lines.append(f"Notes: {val(d.get('task_notes'))}")
        others = [f"{o['task_id']} {o.get('name', '')} — {' '.join(str(o.get('description', '')).split())[:120]}" for o in es.get("tasks") or [] if o["task_id"] != t["task_id"]]
        lines.append("The paper's other entries: " + ("; ".join(others) if others else "none"))
        out.append((t["task_id"], "\n".join(lines), val(d.get("task_label"))))
    return out


def key_of(a):
    """What two runs must agree on: the kind of entry and, for a single task, the label."""
    return (a.get("entry_type"), ((a.get("task_label") or "").strip() or None) if a.get("entry_type") == "single_task" else None)


def _usage(cache, key, usage):
    u = (cache.get(key) or {}).get("usage") or {}
    usage["input_tokens"] += u.get("input_tokens") or 0
    usage["output_tokens"] += (u.get("output_tokens") or 0) + (u.get("thinking_tokens") or 0)      # thinking is billed as output


def label_paper(rid, client, model, store, usage, out_dir=None, write=True):
    cache = Cache(store / f"{rid}.jsonl")
    result = {}
    for tid, card, d_label in cards(rid):
        runs = {}
        for r in ("r1", "r2"):
            key = f"task:{tid}:run={r}"
            runs[r] = cached_call(cache, client, key, prompt(), card, SCHEMA, model=model, max_tokens=20000)
            _usage(cache, key, usage)
        if key_of(runs["r1"]) != key_of(runs["r2"]):
            key = f"task:{tid}:run=r3"
            runs["r3"] = cached_call(cache, client, key, prompt(), card, SCHEMA, model=model, max_tokens=20000)
            _usage(cache, key, usage)
        top, n = Counter(key_of(a) for a in runs.values()).most_common(1)[0]
        if n >= 2:
            entry, adopted = top
            settled = "two runs" if len(runs) == 2 else "third run"
        else:
            entry = adopted = None
            settled = "unsettled"
        winners = [a for a in runs.values() if key_of(a) == top] if n >= 2 else []
        comps = (Counter(tuple(a.get("task_label_components") or []) for a in winners if a.get("task_label_components")).most_common(1)
                 or Counter(tuple(a.get("task_label_components") or []) for a in winners).most_common(1))
        proposed = next((str(a.get("task_label_proposed") or "").strip() for a in winners if str(a.get("task_label_proposed") or "").strip()), "")
        result[tid] = {"runs": {r: {k: a.get(k) for k in ANSWER_KEYS} for r, a in runs.items()},
                       "entry_type": entry, "adopted": adopted, "settled_by": settled,
                       "components": list(comps[0][0]) if comps and entry in ("bundle", "general_work") else [],
                       "proposed": proposed if adopted == "other" else "",
                       "confidence": round(sum(float(a.get("confidence") or 0) for a in runs.values()) / len(runs), 2),
                       "also": sorted({x for a in runs.values() for x in (a.get("task_label_also") or [])}), "task_label_d": d_label}
    if write:
        out = (out_dir / f"{rid}.json") if out_dir else (SPLIT / rid / "task_labels.json")
        out.write_text(json.dumps({"prompt": phash(), "model": model, "tasks": result}, indent=1, ensure_ascii=False), encoding="utf-8")
    return result


def annotate(rid):
    """record.json: entry_type, task_label (pass d's value kept in task_label_d), task_label_components, _runs and the issues."""
    f = SPLIT / rid / "task_labels.json"
    if not f.exists():
        return 0
    tl = json.loads(f.read_text(encoding="utf-8"))["tasks"]
    rp = SPLIT / rid / "record.json"
    rec = json.loads(rp.read_text(encoding="utf-8"))
    issues = [i for i in rec.get("issues", []) if i["code"] not in ("task_label_unsettled", "task_label_by_third_run", "entry_type_unsettled")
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
        runs = r["runs"]; adopted = r["adopted"]; entry = r.get("entry_type")
        keys = [f"{a.get('entry_type')}:{a.get('task_label') or '-'}" for a in runs.values()]
        alt = {"task_label": [[k, 1] for a, k in zip(runs.values(), keys) if key_of(a) != (entry, adopted)]}
        if r["settled_by"] != "unsettled":
            t["entry_type"] = {"value": entry, "source": "task card", "settled_by": r["settled_by"]}
            t["task_label_components"] = r.get("components") or []
            if isinstance(cur, dict):
                cur["value"] = adopted; cur["source"] = "task card"; cur["proposed"] = r.get("proposed") or None
            else:
                t["task_label"] = {"value": adopted, "source": "task card", "proposed": r.get("proposed") or None}
            t["task_label_runs"] = {"found": sum(1 for a in runs.values() if key_of(a) == (entry, adopted)), "of": len(runs), "alt": alt,
                                    "settled_by": r["settled_by"], "confidence": r["confidence"]}
            if r["settled_by"] == "third run":
                issues.append({"severity": "info", "path": f"tasks[{ti}].task_label", "code": "task_label_by_third_run",
                               "message": f"{entry}:{adopted or '-'} by 2 of 3 runs ({', '.join(keys)})"})
        else:
            t["task_label_runs"] = {"found": 1, "of": len(runs), "alt": {"task_label": [[k, 1] for k in keys]}, "settled_by": "unsettled", "confidence": r["confidence"]}
            issues.append({"severity": "warn", "path": f"tasks[{ti}].task_label", "code": "task_label_unsettled", "message": "three runs, three answers: " + ", ".join(keys)})
        n += 1
    rec["issues"] = issues
    rec["issues_warn"] = sum(i["severity"] == "warn" for i in issues); rec["issues_fail"] = sum(i["severity"] == "fail" for i in issues)
    rp.write_text(json.dumps(rec, indent=1, ensure_ascii=False), encoding="utf-8")
    return n


def summary(out_dir=None):
    rows = []
    files = sorted(out_dir.glob("*.json")) if out_dir else sorted(SPLIT.glob("*/task_labels.json"))
    for f in files:
        rid = f.stem if out_dir else f.parent.name
        tl = json.loads(f.read_text(encoding="utf-8"))["tasks"]
        names = {t["task_id"]: t.get("name", "") for t in json.loads((SPLIT / rid / "estimands.json").read_text(encoding="utf-8")).get("tasks") or []}
        for tid, r in tl.items():
            runs = r["runs"]
            rows.append({"record_id": rid, "task_id": tid, "name": names.get(tid, "")[:60], "pass_d": r.get("task_label_d"),
                         **{f"{x}_{k}": runs.get(x, {}).get(k) for x in ("r1", "r2", "r3") for k in ("entry_type", "task_label")},
                         "entry_type": r.get("entry_type"), "adopted": r["adopted"], "components": "|".join(r.get("components") or []),
                         "proposed": r.get("proposed") or "", "settled_by": r["settled_by"], "confidence": r["confidence"], "also": "|".join(r["also"])})
    dest = (out_dir or SPLIT) / "task_labels.csv"
    with dest.open("w", newline="") as f:
        w = csv.DictWriter(f, fieldnames=list(rows[0].keys())); w.writeheader(); w.writerows(rows)
    n = len(rows)
    print(f"{n} entries in {len(files)} papers | r1 = r2: {sum(1 for r in rows if (r['r1_entry_type'], r['r1_task_label']) == (r['r2_entry_type'], r['r2_task_label']))} | "
          f"settled by a third run: {sum(1 for r in rows if r['settled_by'] == 'third run')} | unsettled: {sum(1 for r in rows if r['settled_by'] == 'unsettled')}")
    print("entry types:", Counter(r["entry_type"] for r in rows).most_common())
    print("labels of single tasks:", Counter(r["adopted"] for r in rows if r["entry_type"] == "single_task").most_common())
    print(f"-> {dest}")


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--rid", action="append"); ap.add_argument("--ids", help="a file of record ids, one per line"); ap.add_argument("--all", action="store_true")
    ap.add_argument("--model", default=MODEL); ap.add_argument("--out", help="write DIR/<rid>.json instead of labeling/split/<rid>/task_labels.json (a trial)")
    ap.add_argument("--annotate", action="store_true"); ap.add_argument("--summary", action="store_true"); ap.add_argument("--yes", action="store_true")
    ap.add_argument("--batch", help="collect the calls the cache lacks and submit them as one batch job of this name (batch.py --collect NAME later); nothing written")
    ap.add_argument("--thinking", type=int, help="thinking budget for a batch job (-1 = the model decides); the model's default otherwise")
    a = ap.parse_args()
    out_dir = Path(a.out) if a.out else None
    rids = list(a.rid or [])
    if a.ids:
        rids += [l.strip() for l in Path(a.ids).read_text().splitlines() if l.strip() and not l.startswith("#")]
    if not rids and (a.all or a.annotate or a.summary):
        rids = sorted(d.name for d in SPLIT.iterdir() if (d / "estimands.json").exists())
    if a.annotate:
        print("annotated tasks:", sum(annotate(r) for r in rids)); return 0
    if a.summary:
        summary(out_dir); return 0
    if not rids:
        ap.error("--rid, --ids or --all")
    print(f"{len(rids)} papers, prompt {phash()}" + (f", output under {out_dir}" if out_dir else ""))
    if not a.yes:
        print("pass --yes to run"); return 0
    if out_dir:
        out_dir.mkdir(parents=True, exist_ok=True)
    store = STORE / f"task_label_{phash()}_{a.model}"; store.mkdir(parents=True, exist_ok=True)
    if a.batch:                                     # the flow runs against a Collector; the calls it needs go out as one job
        client = B.Collector()
        for rid in rids:
            label_paper(rid, client, a.model, store, Counter(), out_dir, write=False)
        B.submit(client, a.model, a.batch, thinking_budget=a.thinking)
        return 0
    client = make_client(); usage = Counter()
    for i, rid in enumerate(rids, 1):
        res = label_paper(rid, client, a.model, store, usage, out_dir)
        print(f"  {i}/{len(rids)} {rid}: {len(res)} entries, " + ", ".join(f"{t}={r['entry_type'] or '?'}" + (f":{r['adopted']}" if r['adopted'] else (":" + "+".join(r['components']) if r['components'] else "")) + ("*" if r['settled_by'] != 'two runs' else "") for t, r in res.items()), flush=True)
    print(f"${cost(usage['input_tokens'], usage['output_tokens'], a.model):.2f}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
