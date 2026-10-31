#!/usr/bin/env python3
"""O*NET work activities for every task of a split record, in two steps: the generalized work
activity (GWA, 41 of them) the task's core activity falls under, then the intermediate work
activities (IWA, 332) under the chosen GWAs that the task consists of.

    python3 -m scripts.extraction.onet --rid RID [--rid ...] | --all  [--yes] [--model MODEL]

Per task two small calls, cached under labeling/llm/onet_<model>/<rid>.jsonl and keyed by the
text they saw (a changed task re-runs):
1. gwa: from the task's name, description, sample and the four complexity-evidence fields of the
   record, one or two GWAs (ids checked against labeling/onet_iwa.csv), each with the reason.
2. iwa: among the IWAs of those GWAs, up to three the task consists of, each with the reason.
Writes labeling/split/<rid>/onet.json: per task the GWAs and IWAs with ids, titles and reasons,
plus the model and the cost. The record itself is not changed (the taxonomy carries no IWA field
for now); the headline trial pages and the dashboard read onet.json.
"""
import argparse
import csv
import hashlib
import json
import sys
import time
from collections import defaultdict
from pathlib import Path

if __package__ in (None, ""):
    sys.path.insert(0, str(Path(__file__).resolve().parents[2]))
from scripts.extraction import taxonomy as T                                                   # noqa: E402
from scripts.extraction.llm import MODEL, Cache, cached_call, client as make_client, cost     # noqa: E402
from scripts.extraction.split import OUT as SPLIT, STORE                                       # noqa: E402

MAX_GWA, MAX_IWA = 2, 3
EVIDENCE = ("knowledge_education", "goal_path_specification", "interdependence", "resources_context")
LABEL = {v["field"]: v["label"] for v in T.VARIABLES}

GWA_PROMPT = """You classify one task from a research paper by O*NET generalized work activities (GWAs).
You are given the task as the paper describes it (name, description, who did it, and the evidence
collected on the knowledge it needs, its goal and path, its interdependence and its resources) and
the list of the 41 GWAs with their definitions.

Choose the GWA the task's CORE activity falls under: what the person mainly does to complete it,
not the setting or the tool. Add a second GWA only when the task genuinely spans two activities of
equal weight. Give the reason in one sentence that names what in the task text fits the GWA's
definition. Use the ids exactly as listed."""

GWA_SCHEMA = {"type": "object", "properties": {"gwas": {"type": "array", "items": {"type": "object", "properties": {
    "gwa_id": {"type": "string"}, "why": {"type": "string"}}, "required": ["gwa_id", "why"]}}}, "required": ["gwas"]}

IWA_PROMPT = """You classify one task from a research paper by O*NET intermediate work activities (IWAs).
You are given the task as the paper describes it and the IWAs under the generalized work activities
already chosen for it. Choose up to three IWAs the task consists of, the main one first: an IWA
counts when the people in the study actually did that activity as part of the task, not when it
merely relates to the occupation. Fewer is better than a loose fit; one IWA is a fine answer.
Give the reason in one sentence naming what in the task text fits the IWA. Use the ids exactly as
listed."""

IWA_SCHEMA = {"type": "object", "properties": {"iwas": {"type": "array", "items": {"type": "object", "properties": {
    "iwa_id": {"type": "string"}, "why": {"type": "string"}}, "required": ["iwa_id", "why"]}}}, "required": ["iwas"]}


def h8(s):
    return hashlib.sha256(s.encode()).hexdigest()[:8]


def val(x):
    return x.get("value") if isinstance(x, dict) else x


def task_text(t, rt):
    lines = [f"Task {t['task_id']}: {t.get('name') or val(rt.get('task_name')) or ''}",
             f"Description: {t.get('description') or ''}", f"Who did it: {t.get('sample') or ''}"]
    for f in EVIDENCE:
        v = val(rt.get(f)) if rt else None
        if v:
            lines.append(f"{LABEL.get(f, f)}: {v}")
    return "\n".join(lines)


def run(rid, client, model):
    folder = SPLIT / rid
    es = json.loads((folder / "estimands.json").read_text(encoding="utf-8"))
    rec = json.loads((folder / "record.json").read_text(encoding="utf-8"))
    rec = rec.get("record", rec)
    rtasks = {t["task_id"]: t for t in rec.get("tasks") or []}
    iwas = T.iwa_list()
    gwas = {}
    for r in iwas:
        gwas.setdefault(r["gwa_id"], {"gwa_id": r["gwa_id"], "gwa_title": r["gwa_title"], "gwa_description": r["gwa_description"], "iwas": []})
        gwas[r["gwa_id"]]["iwas"].append(r)
    gwa_list = "\n".join(f"{g['gwa_id']} — {g['gwa_title']}: {g['gwa_description']}" for g in gwas.values())
    cache = Cache(STORE / f"onet_{model}" / f"{rid}.jsonl")
    cache.path.parent.mkdir(parents=True, exist_ok=True)
    usage = defaultdict(int)
    out = []
    for t in es["tasks"]:
        text = task_text(t, rtasks.get(t["task_id"]))
        user = f"# The task\n\n{text}\n\n# The 41 generalized work activities\n\n{gwa_list}"
        key = f"gwa:{h8(GWA_PROMPT + user)}"
        ans = cached_call(cache, client, key, GWA_PROMPT, user, GWA_SCHEMA, model=model, max_tokens=4000)
        chosen = [g for g in ans.get("gwas") or [] if g.get("gwa_id") in gwas][:MAX_GWA]
        picks = []
        if chosen:
            iwa_list = "\n".join(f"{r['iwa_id']} — {r['iwa_title']}  (under {gwas[gid]['gwa_title']})"
                                 for gid in [c["gwa_id"] for c in chosen] for r in gwas[gid]["iwas"])
            user2 = f"# The task\n\n{text}\n\n# The intermediate work activities under the chosen GWAs\n\n{iwa_list}"
            key2 = f"iwa:{h8(IWA_PROMPT + user2)}"
            ans2 = cached_call(cache, client, key2, IWA_PROMPT, user2, IWA_SCHEMA, model=model, max_tokens=4000)
            by_id = {r["iwa_id"]: r for gid in [c["gwa_id"] for c in chosen] for r in gwas[gid]["iwas"]}
            picks = [{"iwa_id": p["iwa_id"], "iwa_title": by_id[p["iwa_id"]]["iwa_title"], "gwa_id": by_id[p["iwa_id"]]["gwa_id"], "why": p.get("why", "")}
                     for p in ans2.get("iwas") or [] if p.get("iwa_id") in by_id][:MAX_IWA]
        out.append({"task_id": t["task_id"], "name": t.get("name") or val((rtasks.get(t["task_id"]) or {}).get("task_name")) or "",
                    "gwas": [{"gwa_id": c["gwa_id"], "gwa_title": gwas[c["gwa_id"]]["gwa_title"], "why": c.get("why", "")} for c in chosen],
                    "iwas": picks})
        print(f"  {rid} {t['task_id']}: " + "; ".join(f"{c['gwa_title']}" for c in out[-1]["gwas"]) + " -> " + "; ".join(p["iwa_title"].rstrip(".") for p in picks), flush=True)
    for c in cache.calls.values():
        u = c.get("usage") or {}
        for k, v in u.items():
            if isinstance(v, (int, float)):
                usage[k] += v
    res = {"record_id": rid, "model": model, "at": time.strftime("%Y-%m-%dT%H:%M:%S"), "usage": dict(usage),
           "cost": cost(usage.get("input_tokens", 0), usage.get("output_tokens", 0) + usage.get("thinking_tokens", 0), model), "tasks": out}
    (folder / "onet.json").write_text(json.dumps(res, indent=1, ensure_ascii=False), encoding="utf-8")
    return res


def main() -> int:
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--rid", action="append", help="a pool record id with a split record (repeatable)")
    ap.add_argument("--all", action="store_true", help="every paper under labeling/split/")
    ap.add_argument("--model", default=MODEL)
    ap.add_argument("--yes", action="store_true")
    a = ap.parse_args()
    rids = sorted(p.name for p in SPLIT.iterdir() if (p / "estimands.json").exists()) if a.all else (a.rid or [])
    if not rids:
        ap.error("--rid or --all")
    if not a.yes:
        print(f"{len(rids)} papers, two small calls per task; add --yes to run")
        return 0
    client = make_client()
    total = 0.0
    for rid in rids:
        res = run(rid, client, a.model)
        total += res["cost"]
        print(f"${res['cost']:.2f} -> labeling/split/{rid}/onet.json", flush=True)
    print(f"${total:.2f} in all")
    return 0


if __name__ == "__main__":
    sys.exit(main())
