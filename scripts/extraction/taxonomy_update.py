#!/usr/bin/env python3
"""The living taxonomy: collect the terms proposed for `other` in a batch, unify them against
the current taxonomy with one model call, and let the user accept the result.

    python3 -m scripts.extraction.taxonomy_update --batch NAME [--ids FILE] [--min-papers 3]
    python3 -m scripts.extraction.taxonomy_update --accept search/extraction/taxonomy/proposals/NAME.json [--by NAME]

Proposals come from the model records (an open field with value `other` and a proposed term)
and from the coders' corrections (a term typed in Metalens). The call sees, per open field,
the current categories with their definitions and paper counts, and every proposal with the
descriptive text it was derived from; it maps each proposal to an existing code (a synonym,
with the reason) or groups proposals into a candidate category with a definition. Existing
codes are never renamed, split or redefined; a candidate needs at least --min-papers papers;
everything else stays `other`. The result is written to taxonomy/proposals/NAME.json and a
readable review.md next to it. Nothing changes until --accept: edit or delete lines in the
proposals file first, then --accept appends the adds to amendments.jsonl and every mapping
(synonyms and the terms of accepted candidates) to mapping.csv; merge.py applies the mapping,
relabel.py brings earlier papers in line.
"""

import argparse
import csv
import json
import sys
import time
from collections import Counter, defaultdict
from pathlib import Path

if __package__ in (None, ""):
    sys.path.insert(0, str(Path(__file__).resolve().parents[2]))
    __package__ = "scripts.extraction"

from . import taxonomy as T  # noqa: E402
from .checks import value_of  # noqa: E402
from .extract import MODEL_DIR, load_model  # noqa: E402
from .llm import MODEL, call, client as make_client  # noqa: E402
from .pull import CORRECTIONS, norm_s  # noqa: E402

PROPOSALS = T.TAX / "proposals"
MAPPING = T.TAX / "mapping.csv"
SCHEMA = {"type": "object", "properties": {
    "mappings": {"type": "array", "items": {"type": "object", "properties": {
        "field": {"type": "string"}, "term": {"type": "string"}, "code": {"type": "string"}, "reason": {"type": "string"}},
        "required": ["field", "term", "code", "reason"]}},
    "candidates": {"type": "array", "items": {"type": "object", "properties": {
        "field": {"type": "string"}, "code": {"type": "string"}, "label": {"type": "string"}, "definition": {"type": "string"},
        "terms": {"type": "array", "items": {"type": "string"}}, "record_ids": {"type": "array", "items": {"type": "string"}},
        "reason": {"type": "string"}}, "required": ["field", "code", "label", "definition", "terms", "record_ids", "reason"]}},
    "left_as_other": {"type": "array", "items": {"type": "object", "properties": {
        "field": {"type": "string"}, "term": {"type": "string"}, "reason": {"type": "string"}}, "required": ["field", "term", "reason"]}}},
    "required": ["mappings", "candidates", "left_as_other"]}

PROMPT = """# Unifying proposed categories with the taxonomy

A systematic review extracts categorical variables with a fixed taxonomy. When no category
fits, the extractor (a model or a human coder) answers `other` and proposes the paper's own
term. You are given, for each such field, the current categories with their definitions and
how many papers use each, and the proposals of one batch of papers, each with the text the
category was derived from. Decide, for every proposal, one of three things:

1. **mapping**: the proposal is a synonym or a special case of an existing category: map it
   to that code and say why in one sentence.
2. **candidate**: the proposal, together with other proposals of the same field, names a
   kind of thing no existing category covers. Group them into one candidate category with a
   short code (lower_snake_case, in the style of the existing codes), a label and a one- or
   two-sentence definition in the style of the existing definitions. A candidate needs at
   least {min_papers} distinct papers; list their record ids and the terms it unifies.
3. **left as other**: a proposal that fits no category and has too few papers for a new one.

Change as little as possible: an existing category is never renamed, split or redefined; a
mapping to an existing code is preferred to a candidate whenever the definition can carry the
proposal; two candidates for the same field must not overlap. Every proposal appears in
exactly one of the three lists, with its field and term exactly as given.
"""


def collect(ids=None):
    """{field: [{record_id, term, text, source}]} from model records and corrections."""
    out = defaultdict(list)
    want = set(ids) if ids else None
    for p in sorted(MODEL_DIR.glob("*.json")):
        rid = p.stem
        if want and rid not in want:
            continue
        m = load_model(rid)
        if not m:
            continue
        rec = m["record"]
        nodes = [("study", rec.get("study") or {})]
        for t in rec.get("tasks") or []:
            nodes.append(("task", t))
            nodes += [("arm", a) for a in t.get("arms") or []]
            nodes += [("result", r) for r in t.get("results") or []]
        for level, d in nodes:
            for v in T.by_level(level):
                if not v["open"]:
                    continue
                cell = d.get(v["field"])
                val = value_of(cell)
                is_other = val == "other" or (isinstance(val, list) and "other" in val)
                term = (cell.get("proposed") if isinstance(cell, dict) else None) or ""
                if is_other and term.strip():
                    text = " | ".join(str(value_of(d.get(f)) or "") for f in (v["derive_from"] or []))[:400]
                    out[v["field"]].append({"record_id": rid, "term": term.strip(), "text": text, "source": "model"})
    for p in sorted(CORRECTIONS.glob("*.json")):
        c = json.loads(p.read_text(encoding="utf-8"))
        rid = c["record_id"]
        if want and rid not in want:
            continue
        for d in c.get("diffs") or []:
            if d.get("proposed"):
                out[d["field"]].append({"record_id": rid, "term": d["proposed"].strip(), "text": "", "source": c.get("coder", "coder")})
    return out


def counts():
    """{field: Counter(code)} over the model records."""
    out = defaultdict(Counter)
    for p in MODEL_DIR.glob("*.json"):
        m = load_model(p.stem)
        if not m:
            continue
        rec = m["record"]
        nodes = [("study", rec.get("study") or {})]
        for t in rec.get("tasks") or []:
            nodes.append(("task", t))
            nodes += [("arm", a) for a in t.get("arms") or []]
            nodes += [("result", r) for r in t.get("results") or []]
        for level, d in nodes:
            for v in T.by_level(level):
                if v["open"]:
                    val = value_of(d.get(v["field"]))
                    for x in (val if isinstance(val, list) else [val]):
                        if x:
                            out[v["field"]][x] += 1
    return out


def user_text(props, cnt, min_papers):
    lines = []
    for field, items in props.items():
        v = T.field(field)
        lines.append(f"\n## Field `{field}` ({v['label']}): {v['help']}\n\nCurrent categories:")
        for o in v["options"]:
            if o["code"] == "other":
                continue
            lines.append(f"- `{o['code']}` ({cnt[field].get(o['code'], 0)} papers): {o.get('definition') or o['label']}")
        lines.append(f"\nProposals ({len(items)}):")
        for it in items:
            lines.append(f"- record {it['record_id']} ({it['source']}): \"{it['term']}\"" + (f" — derived from: {it['text']}" if it["text"] else ""))
    return PROMPT.format(min_papers=min_papers) + "\n".join(lines)


def review_md(res, batch):
    out = [f"# Taxonomy proposals — batch {batch}\n",
           "Edit this file's JSON twin (same name, .json) before accepting: delete a mapping or a candidate you "
           "reject, change a code, label or definition; then run `taxonomy_update --accept <file>`.\n"]
    out.append("## Mappings to existing categories\n")
    for m in res.get("mappings") or []:
        out.append(f"- `{m['field']}`: \"{m['term']}\" → `{m['code']}` — {m['reason']}")
    out.append("\n## Candidate categories\n")
    for c in res.get("candidates") or []:
        out.append(f"- `{c['field']}`: **`{c['code']}`** ({c['label']}) — {c['definition']}  \n  terms: "
                   + "; ".join(f"\"{t}\"" for t in c["terms"]) + f"  \n  papers: {', '.join(c['record_ids'])} — {c['reason']}")
    out.append("\n## Left as other\n")
    for x in res.get("left_as_other") or []:
        out.append(f"- `{x['field']}`: \"{x['term']}\" — {x['reason']}")
    return "\n".join(out) + "\n"


def propose(batch, ids=None, min_papers=3, model=MODEL):
    PROPOSALS.mkdir(parents=True, exist_ok=True)
    props = collect(ids)
    mapped = read_mapping()
    for field in list(props):
        props[field] = [p for p in props[field] if (field, norm_s(p["term"])) not in mapped]
        if not props[field]:
            del props[field]
    if not props:
        print("no new proposals in this batch")
        return None
    n = sum(len(v) for v in props.values())
    print(f"{n} proposals over {len(props)} fields: " + ", ".join(f"{k} ({len(v)})" for k, v in props.items()))
    ans, err, usage = call(make_client(), "You unify category proposals with a taxonomy. Answer as JSON.",
                           user_text(props, counts(), min_papers), SCHEMA, model=model, max_tokens=16000)
    if ans is None:
        raise SystemExit(f"call failed: {err}")
    # drop candidates below the threshold and anything naming a field we do not have
    fields = set(props)
    ans["candidates"] = [c for c in ans.get("candidates") or [] if c["field"] in fields and len(set(c["record_ids"])) >= min_papers]
    ans["mappings"] = [m for m in ans.get("mappings") or [] if m["field"] in fields and m["code"] in T.options(m["field"])]
    out = {"batch": batch, "created_at": time.strftime("%Y-%m-%dT%H:%M:%S"), "model": model, "schema_hash": T.schema_hash(),
           "min_papers": min_papers, "record_ids": sorted({p["record_id"] for v in props.values() for p in v}),
           "proposals": props, "usage": usage, **ans}
    (PROPOSALS / f"{batch}.json").write_text(json.dumps(out, indent=1, ensure_ascii=False), encoding="utf-8")
    (PROPOSALS / f"{batch}.review.md").write_text(review_md(out, batch), encoding="utf-8")
    print(f"{len(out['mappings'])} mappings, {len(out['candidates'])} candidates, {len(out['left_as_other'])} left as other "
          f"-> {PROPOSALS.relative_to(T.ROOT)}/{batch}.json and .review.md")
    return out


def read_mapping():
    out = {}
    if MAPPING.exists():
        with MAPPING.open(encoding="utf-8") as f:
            for r in csv.DictReader(f):
                out[(r["field"], norm_s(r["term"]))] = r["code"]
    return out


def accept(path, by):
    d = json.loads(Path(path).read_text(encoding="utf-8"))
    batch = d["batch"]
    date = time.strftime("%Y-%m-%d")
    existing = read_mapping()
    amendments, mappings = [], []
    for c in d.get("candidates") or []:
        if c["code"] in T.options(c["field"]):
            print(f"   candidate {c['code']} already exists in {c['field']}; its terms are mapped to it")
        else:
            amendments.append({"field": c["field"], "action": "add", "code": c["code"], "label": c["label"],
                               "definition": c["definition"], "merged_from": c["terms"], "batch": batch, "date": date, "by": by})
        for t in c["terms"]:
            mappings.append({"field": c["field"], "term": t, "code": c["code"], "batch": batch, "kind": "candidate"})
    for m in d.get("mappings") or []:
        amendments.append({"field": m["field"], "action": "merge", "term": m["term"], "code": m["code"], "batch": batch,
                           "date": date, "by": by, "reason": m.get("reason", "")})
        mappings.append({"field": m["field"], "term": m["term"], "code": m["code"], "batch": batch, "kind": "synonym"})
    with T.AMENDMENTS.open("a", encoding="utf-8") as f:
        for a in amendments:
            f.write(json.dumps(a, ensure_ascii=False) + "\n")
    new = [m for m in mappings if (m["field"], norm_s(m["term"])) not in existing]
    write_header = not MAPPING.exists()
    with MAPPING.open("a", newline="", encoding="utf-8") as f:
        w = csv.DictWriter(f, fieldnames=["field", "term", "code", "batch", "kind"])
        if write_header:
            w.writeheader()
        w.writerows(new)
    d["accepted_at"], d["accepted_by"] = time.strftime("%Y-%m-%dT%H:%M:%S"), by
    Path(path).write_text(json.dumps(d, indent=1, ensure_ascii=False), encoding="utf-8")
    T._CACHE.clear()
    print(f"accepted batch {batch}: {sum(a['action'] == 'add' for a in amendments)} categories added, {len(new)} terms mapped; "
          f"schema hash now {T.schema_hash()}. Next: codebook, relabel --field for each amended field, metalens --preset, merge")


def main() -> int:
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--batch")
    ap.add_argument("--ids")
    ap.add_argument("--min-papers", type=int, default=3)
    ap.add_argument("--accept")
    ap.add_argument("--by", default="JE")
    ap.add_argument("--model", default=MODEL)
    a = ap.parse_args()
    if a.accept:
        accept(a.accept, a.by)
        return 0
    if not a.batch:
        ap.error("--batch NAME or --accept FILE")
    ids = [x for x in Path(a.ids).read_text().split() if x] if a.ids else None
    propose(a.batch, ids, a.min_papers, a.model)
    return 0


if __name__ == "__main__":
    sys.exit(main())
