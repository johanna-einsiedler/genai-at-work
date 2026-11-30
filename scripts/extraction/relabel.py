#!/usr/bin/env python3
"""Re-derive one open-vocabulary field for every paper from the stored descriptive text under
the current taxonomy, so papers extracted before a category existed are classified like the
later ones — without reading a PDF.

    python3 -m scripts.extraction.relabel --field task_label [--ids FILE] [--workers 4] [--yes]

The call sees the field's definition and categories (the current ones) and the descriptive
fields the category is derived from (taxonomy.py: derive_from), nothing else; it is cached by
a hash of the field, the taxonomy schema and the texts, so an unchanged paper under an
unchanged taxonomy costs nothing. Results go to labeling/relabel/<rid>.json; merge.py
uses a relabelled value for a paper whose final record is the model's, and lists the cases
where it differs from a coder's value instead of overwriting the coder.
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

from . import taxonomy as T  # noqa: E402
from .checks import value_of  # noqa: E402
from .extract import MODEL_DIR, load_model, store_dir  # noqa: E402
from .llm import MODEL, Cache, cached_call, client as make_client  # noqa: E402

RELABEL = T.EXTRACTION / "relabel"
SPLIT = T.EXTRACTION / "split"                 # the four-pass records (split.py), the ones the releases are built from


def load_record(rid):
    """The paper's record: the split record (labeling/split/<rid>/record.json) when it exists, else the legacy single-call one."""
    p = SPLIT / rid / "record.json"
    if p.exists():
        d = json.loads(p.read_text(encoding="utf-8"))
        return {"status": d.get("status") or "done", "record": d.get("record") or d, "_split": True}
    return load_model(rid)


def apply_to_split(rid, fields):
    """Write the relabelled values of `fields` into the split record (the extraction's value kept in <field>_model when it
    differs); returns the number of cells changed. The release is built from these records (the user, 25 Nov 2026)."""
    p = SPLIT / rid / "record.json"
    rl = load_relabel(rid)
    if not p.exists() or not rl:
        return 0
    d = json.loads(p.read_text(encoding="utf-8")); rec = d.get("record") or d
    # a suggestion that was looked at and not taken stays on the record as the issue relabel_suggests (84 of the 132 AI-role
    # suggestions of 25 Nov 2026 were reverted that way): such a cell is never written again from the stored relabel
    turned_down = {i.get("path") for i in d.get("issues") or [] if i.get("code") == "relabel_suggests"}
    n = 0
    for field in fields:
        cells = ((rl.get("fields") or {}).get(field) or {}).get("cells") or []
        for c in cells:
            if f"{c['path']}.{field}" in turned_down:
                continue
            node = rec
            try:
                for seg in c["path"].replace("]", "").replace("[", ".").split("."):
                    node = node[int(seg)] if seg.isdigit() else node[seg]
            except (KeyError, IndexError, TypeError):
                continue
            cur = node.get(field); old = value_of(cur)
            wrapped = isinstance(cur, dict) and "value" in cur
            term = (c.get("proposed") or None) if c["value"] == "other" else None      # a term of the paper's own goes with "other" only
            beside = field in (node.get("_proposed") or {})
            if old == c["value"] and not beside and (not wrapped or cur.get("source") != "relabel" or (cur.get("proposed") or None) == term):
                continue
            if wrapped:                                               # the term in the cell, where every reader looks (it was written to node["_proposed"] until 30 Nov 2026)
                node[field] = {**cur, "value": c["value"], "proposed": term, "source": "relabel"} if old != c["value"] or cur.get("source") == "relabel" else cur
            else:
                node[field] = c["value"]
            if old is not None and old != c["value"] and f"{field}_model" not in node:
                node[f"{field}_model"] = old
            if beside:
                node["_proposed"].pop(field, None)
                if not node["_proposed"]:
                    node.pop("_proposed")
            n += 1
    if n:
        p.write_text(json.dumps(d, indent=1, ensure_ascii=False), encoding="utf-8")
    return n
SCHEMA = {"type": "object", "properties": {"value": {"type": "string"}, "proposed": {"type": ["string", "null"]},
                                           "reason": {"type": "string"}}, "required": ["value", "proposed", "reason"]}


def system_text(v):
    return (f"# Classifying `{v['field']}`\n\nYou are given descriptive text extracted from a paper of a systematic review "
            f"of generative AI at work, and you assign one category of the variable **{v['label']}**: {v['help']}.\n\n"
            "Categories:\n" + "\n".join(f"- `{o['code']}`: {o.get('definition') or o['label']}" for o in v["options"]) +
            "\n\nAnswer with the code exactly as written. Choose `other` only when no category fits, and then give the "
            "text's own term in `proposed`. One sentence of reason.")


def nodes_of(rec, level):
    if level == "study":
        return [("study", rec.get("study") or {})]
    out = []
    for i, t in enumerate(rec.get("tasks") or []):
        if level == "task":
            out.append((f"tasks[{i}]", t))
        elif level == "arm":
            out += [(f"tasks[{i}].arms[{j}]", a) for j, a in enumerate(t.get("arms") or [])]
        elif level == "result":
            out += [(f"tasks[{i}].results[{j}]", r) for j, r in enumerate(t.get("results") or [])]
    return out


def relabel_paper(rid, v, client, model=MODEL):
    m = load_record(rid)
    if not m or m.get("status") != "done":
        return {"record_id": rid, "status": "no_record"}
    store_dir(model).mkdir(parents=True, exist_ok=True)
    cache = Cache(store_dir(model) / f"{rid}.jsonl")
    p = RELABEL / f"{rid}.json"
    out = json.loads(p.read_text(encoding="utf-8")) if p.exists() else {"record_id": rid, "fields": {}}
    results = []
    for path, d in nodes_of(m["record"], v["level"]):
        texts = {f: str(value_of(d.get(f)) or "") for f in (v["derive_from"] or [])}
        if not any(texts.values()):
            continue
        key = hashlib.sha256(json.dumps([v["field"], T.schema_hash(), texts], sort_keys=True).encode()).hexdigest()[:12]
        user = "\n\n".join(f"## {f}\n\n{t}" for f, t in texts.items())
        if v["level"] == "arm" and value_of(d.get("is_baseline")) is True and v["field"] in ("ai_role", "ai_use_required"):
            continue                                              # a no-AI reference arm keeps none / null; nothing to classify
        try:
            ans = cached_call(cache, client, f"relabel:{v['field']}:{key}", system_text(v), user, SCHEMA, model=model, max_tokens=2000)
        except Exception:                                         # noqa: BLE001 — a truncated or malformed answer: one retry with room, then the cell keeps its value
            try:
                ans = cached_call(cache, client, f"relabel:{v['field']}:{key}:retry", system_text(v), user, SCHEMA, model=model, max_tokens=8000)
            except Exception:                                     # noqa: BLE001
                continue
        val = ans.get("value")
        if val not in {o["code"] for o in v["options"]}:
            val = "other" if v["open"] else None                 # a closed field takes no term of its own: null when no code fits
        results.append({"path": path, "value": val, "proposed": ans.get("proposed") if val == "other" else None,
                        "reason": ans.get("reason", ""), "model_value": value_of(d.get(v["field"]))})
    out["fields"][v["field"]] = {"schema_hash": T.schema_hash(), "at": time.strftime("%Y-%m-%dT%H:%M:%S"), "cells": results}
    RELABEL.mkdir(parents=True, exist_ok=True)
    p.write_text(json.dumps(out, indent=1, ensure_ascii=False), encoding="utf-8")
    return {"record_id": rid, "status": "done", "n": len(results),
            "changed": sum(1 for r in results if r["value"] != r["model_value"])}


def load_relabel(rid):
    p = RELABEL / f"{rid}.json"
    return json.loads(p.read_text(encoding="utf-8")) if p.exists() else None


def main() -> int:
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--field", required=True)
    ap.add_argument("--ids")
    ap.add_argument("--workers", type=int, default=4)
    ap.add_argument("--model", default=MODEL)
    ap.add_argument("--yes", action="store_true")
    ap.add_argument("--apply", action="store_true", help="after the calls, write the values into the split records (labeling/split/<rid>/record.json)")
    ap.add_argument("--apply-only", action="store_true", help="no calls: write the stored relabel values into the split records")
    a = ap.parse_args()
    v = T.field(a.field)
    if not v["derive_from"]:
        raise SystemExit(f"{a.field} has no derive_from text (open or closed, the field needs the descriptive fields it is derived from)")
    ids = [x for x in Path(a.ids).read_text().split() if x] if a.ids else sorted({p.name for p in SPLIT.glob("*") if (p / "record.json").exists()} | {p.stem for p in MODEL_DIR.glob("*.json")})
    if a.apply_only:
        n = sum(apply_to_split(rid, [a.field]) for rid in ids)
        print(f"{n} cells of {a.field} written into the split records"); return 0
    print(f"{len(ids)} records, field {a.field} under taxonomy {T.schema_hash()} (a few hundred tokens per cell; cached when unchanged)")
    if not a.yes and sys.stdin.isatty() and input("proceed? [y/N] ").strip().lower() != "y":
        return 1
    client = make_client()
    n_cells = n_changed = 0
    with ThreadPoolExecutor(max_workers=a.workers) as ex:
        for f in as_completed({ex.submit(relabel_paper, rid, v, client, a.model) for rid in ids}):
            r = f.result()
            if r.get("status") == "done":
                n_cells += r["n"]
                n_changed += r["changed"]
    print(f"{n_cells} cells relabelled, {n_changed} differ from the extraction -> {RELABEL.relative_to(T.ROOT)}/")
    if a.apply:
        n = sum(apply_to_split(rid, [a.field]) for rid in ids)
        print(f"{n} cells of {a.field} written into the split records")
    return 0


if __name__ == "__main__":
    sys.exit(main())
