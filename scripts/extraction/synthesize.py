#!/usr/bin/env python3
"""Draft the cross-paper narrative from the evidence statements, one paragraph per group,
every sentence citing the statement ids it rests on.

    python3 -m scripts.extraction.synthesize [--groups task_label,finding_type,ai_role,complexity,sample_expertise] [--min 3]

Statements (dataset/statements.csv, from the summary call) are attached to the dataset's
categories through the result row they back (the task's label and complexity, the row's
finding type, the arm's AI role, the study's expertise). For each group with at least --min
statements the model writes one paragraph (4 to 10 sentences) from the statements alone, each
sentence ending with the ids it rests on, as [rid:k]; the script rejects a paragraph with an
uncited sentence or an id outside the group, asks once more, then marks the group failed.
Drafts go to results/extraction/synthesis/<group>.md with the statements listed under them;
a group whose statements have not changed (hash) is not redrafted. The manuscript's prose is
the authors'; these are its raw material, traceable to a quoted passage each.
"""

import argparse
import csv
import hashlib
import json
import re
import sys
from collections import defaultdict
from pathlib import Path

if __package__ in (None, ""):
    sys.path.insert(0, str(Path(__file__).resolve().parents[2]))
    __package__ = "scripts.extraction"

from . import taxonomy as T  # noqa: E402
from .llm import MODEL, call, client as make_client  # noqa: E402

DATASET = T.EXTRACTION / "dataset"
OUT = T.ROOT / "results" / "extraction" / "synthesis"
CACHE = OUT / ".cache.jsonl"
SCHEMA = {"type": "object", "properties": {"paragraph": {"type": "string"}}, "required": ["paragraph"]}
CITE = re.compile(r"\[([0-9a-f]{12}:\d+)(?:,\s*[0-9a-f]{12}:\d+)*\]")
PROMPT = """# Synthesis of one group of findings

You are given evidence statements from papers of a systematic review of generative AI at
work, all belonging to one group (a task category, a kind of outcome, a role of the AI, a
level of task complexity or of worker expertise). Each statement has an id, one finding with
its number, the paper's short reference and, where known, the effect size in Hedges' g.

Write one paragraph of 4 to 10 sentences that states what these findings show, taken
together: the direction and size of the effects, where they agree and where they differ, and
what the differences line up with (design, sample, measure). Use only what the statements say;
no outside knowledge, no evaluation of the papers, no numbers that are not in a statement.
Every sentence ends with the ids of the statements it rests on, in square brackets, like
[0c76071b5bb3:2] or [0c76071b5bb3:2, 7c28763e769d:1]. A sentence that rests on nothing is not
written.
"""


def rows(path):
    with path.open(encoding="utf-8") as f:
        return list(csv.DictReader(f))


def attach(statements, results, tasks, study):
    """Each statement gets the categories of the row it backs."""
    res = {}
    for r in results:
        res[(r["record_id"], r["task_id"], r["arm"], (r["measure"] or "").strip().lower())] = r
    tk = {(t["record_id"], t["task_id"]): t for t in tasks}
    st = {s["record_id"]: s for s in study}
    out = []
    for s in statements:
        ref = (s.get("result_ref") or "").split("/")
        row = None
        if len(ref) == 3:
            row = res.get((s["record_id"], ref[0], ref[1], ref[2].strip().lower()))
        t = tk.get((s["record_id"], ref[0])) if row else None
        cats = {"sample_expertise": (st.get(s["record_id"]) or {}).get("sample_expertise"),
                "task_label": (t or {}).get("task_label"), "finding_type": (row or {}).get("finding_type"),
                "ai_role": (row or {}).get("ai_role"), "design_type": (t or {}).get("design_type"),
                "outcome_class": (row or {}).get("outcome_class"),
                "complexity": {"1": "complex", "0": "simple", "True": "complex", "False": "simple"}.get(str((t or {}).get("complex_model")), None) if t else None}
        out.append({**s, "cats": cats, "g": (row or {}).get("g"), "year": (st.get(s["record_id"]) or {}).get("year", ""),
                    "title": (st.get(s["record_id"]) or {}).get("title", "")})
    return out


def short_ref(s):
    t = (s.get("title") or "")[:50]
    return f"{t}… ({s.get('year') or 'n.d.'})"


def group_text(items):
    lines = []
    for s in items:
        g = s.get("g")
        lines.append(f"- [{s['id']}] {s['statement']} — {short_ref(s)}" + (f"; g = {float(g):.2f}" if g not in ("", None) else ""))
    return "\n".join(lines)


def check(paragraph, ids):
    sents = [x.strip() for x in re.split(r"(?<=[.!?])\s+(?=[A-Z\[])", paragraph.strip()) if x.strip()]
    problems = []
    for s in sents:
        cites = re.findall(r"[0-9a-f]{12}:\d+", s)
        if not cites:
            problems.append(f"uncited sentence: {s[:80]}")
        for c in cites:
            if c not in ids:
                problems.append(f"id outside the group: {c}")
    return problems


def draft(client, items, model, note=""):
    ids = {s["id"] for s in items}
    user = ("Statements:\n\n" + group_text(items) + (f"\n\nYour previous answer was rejected: {note}. Answer again." if note else ""))
    ans, err, usage = call(client, PROMPT, user, SCHEMA, model=model, max_tokens=16000)
    if ans is None:
        return None, [f"call failed: {err}"]
    return ans["paragraph"], check(ans["paragraph"], ids)


def main() -> int:
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--groups", default="outcome_class,task_label,finding_type,ai_role,complexity,sample_expertise,design_type")
    ap.add_argument("--min", type=int, default=3)
    ap.add_argument("--model", default=MODEL)
    ap.add_argument("--selftest", action="store_true")
    a = ap.parse_args()
    if a.selftest:
        ids = {"0c76071b5bb3:1", "0c76071b5bb3:2"}
        assert check("Time fell [0c76071b5bb3:1]. Quality rose [0c76071b5bb3:2].", ids) == []
        assert check("Time fell. Quality rose [0c76071b5bb3:2].", ids)[0].startswith("uncited")
        assert check("Time fell [0c76071b5bb3:1]. Quality rose [deadbeefcafe:9].", ids)[0].startswith("id outside")
        print("selftest ok")
        return 0
    OUT.mkdir(parents=True, exist_ok=True)
    stm = attach(rows(DATASET / "statements.csv"), rows(DATASET / "results.csv"), rows(DATASET / "tasks.csv"), rows(DATASET / "study.csv"))
    stm = [s for s in stm if s.get("check") in ("page", "near_page", "other_page", "elsewhere", "fragments", "snapped", "table_cells")]
    cache = {}
    if CACHE.exists():
        for line in CACHE.read_text().splitlines():
            if line.strip():
                r = json.loads(line)
                cache[r["key"]] = r
    groups = defaultdict(list)
    for s in stm:
        for dim in a.groups.split(","):
            val = s["cats"].get(dim)
            if val:
                groups[(dim, val)].append(s)
    client = None
    index = ["# Synthesis drafts\n", "One paragraph per group, every sentence citing statement ids ([record:k], see "
             "search/extraction/dataset/statements.csv). Drafts, not prose for the manuscript.\n"]
    n_new = n_fail = 0
    written = set()
    for (dim, val), items in sorted(groups.items()):
        if len(items) < a.min:
            continue
        key = hashlib.sha256(json.dumps(sorted((s["id"], s["statement"]) for s in items)).encode()).hexdigest()[:12]
        name = f"{dim}__{re.sub(r'[^a-z0-9]+', '_', str(val).lower()).strip('_')}"
        hit = cache.get(key)
        if hit and hit.get("ok"):
            para = hit["paragraph"]
        else:
            client = client or make_client()
            para, problems = draft(client, items, a.model)
            if problems and para is not None:
                para, problems = draft(client, items, a.model, "; ".join(problems[:3]))
            ok = para is not None and not problems
            with CACHE.open("a") as f:
                f.write(json.dumps({"key": key, "group": name, "ok": ok, "paragraph": para, "problems": problems}) + "\n")
            n_new += 1
            if not ok:
                n_fail += 1
                para = f"(draft rejected: {'; '.join(problems[:3])})"
        body = [f"# {dim} = {val}\n", f"{len(items)} statements from {len({s['record_id'] for s in items})} papers.\n", para, "\n## Statements\n", group_text(items), ""]
        (OUT / f"{name}.md").write_text("\n".join(body), encoding="utf-8")
        written.add(f"{name}.md")
        index.append(f"- [{dim} = {val}]({name}.md): {len(items)} statements, {len({s['record_id'] for s in items})} papers")
    for p in OUT.glob("*.md"):                      # drafts of groups that no longer exist
        if p.name != "index.md" and p.name not in written:
            p.unlink()
    (OUT / "index.md").write_text("\n".join(index) + "\n", encoding="utf-8")
    print(f"{len([1 for k, v in groups.items() if len(v) >= a.min])} groups, {n_new} drafted now, {n_fail} rejected -> {OUT.relative_to(T.ROOT)}/")
    return 0


if __name__ == "__main__":
    sys.exit(main())
