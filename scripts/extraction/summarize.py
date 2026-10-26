#!/usr/bin/env python3
"""The summary call: per extracted paper, a short summary of the main findings and one evidence
statement per finding, each with a verified quote and the result row it rests on.

    python3 -m scripts.extraction.summarize [--ids FILE] [--workers 4] [--yes]

Reads labeling/model/<rid>.json (extract.py) and the paper's text, calls the model
with schema.SUMMARY_PROMPT (cached in the same store as the extraction, key summary:1), checks
every quote against the PDF text and every result_ref against the record, and writes
labeling/summaries/<rid>.json. A statement whose quote is not found, or whose
result_ref names no row, is an issue of the paper (checks.csv at merge time).
"""

import argparse
import json
import sys
import time
from concurrent.futures import ThreadPoolExecutor, as_completed
from pathlib import Path

if __package__ in (None, ""):
    sys.path.insert(0, str(Path(__file__).resolve().parents[2]))
    __package__ = "scripts.extraction"

from ..screening.fulltext_judge import check_quote, load_text, raw_pages, snap_quote  # noqa: E402
from . import schema as S  # noqa: E402
from .checks import FOUND_ALL as FOUND, table_cells, value_of  # noqa: E402
from .extract import MODEL_DIR, load_model, store_dir  # noqa: E402
from .llm import MODEL, Cache, cached_call, client as make_client  # noqa: E402
from .taxonomy import EXTRACTION, ROOT  # noqa: E402

SUMMARIES = EXTRACTION / "summaries"


def row_refs(rec):
    """{'task_id/arm_id/measure': (task index, row index)} of a record."""
    out = {}
    for i, t in enumerate(rec.get("tasks") or []):
        tid = value_of(t.get("task_id"))
        for j, r in enumerate(t.get("results") or []):
            base = f"{tid}/{value_of(r.get('arm'))}/{value_of(r.get('measure'))}".lower()
            sub, hor = (value_of(r.get("subgroup")) or "full sample").lower(), (value_of(r.get("horizon")) or "").lower()
            keys = [base, f"{base} [{sub}]", f"{base} [{hor}]", f"{base} [{sub}] [{hor}]"]
            for k in keys:
                out.setdefault(" ".join(k.split()), (i, j))
            if sub == "full sample":
                out.setdefault(" ".join(base.split()), (i, j))
    return out


def resolve_ref(refs, ref):
    k = " ".join((ref or "").lower().split())
    if k in refs:
        return refs[k]
    k2 = k.split(" [")[0]
    return refs.get(k2)


def record_text(rec):
    """The extracted record as the summary call sees it: tasks, arms and rows, no quotes."""
    lines = []
    study = rec.get("study") or {}
    lines.append(f"Study: n = {value_of(study.get('sample_size'))}; design {value_of(study.get('research_design'))} "
                 f"({value_of(study.get('design_type'))}, {value_of(study.get('experimental_design'))})")
    for t in rec.get("tasks") or []:
        lines.append(f"\nTask {value_of(t.get('task_id'))}: {value_of(t.get('task_name'))} "
                     f"[{value_of(t.get('task_label'))}]")
        for a in t.get("arms") or []:
            lines.append(f"  arm {value_of(a.get('arm_id'))}: {value_of(a.get('arm_label'))}"
                         + (f" (reference arm: {value_of(a.get('control_type'))})" if value_of(a.get("is_baseline")) else "")
                         + (f", {value_of(a.get('sample_population'))}" if value_of(a.get("sample_population")) else "")
                         + (f", n = {value_of(a.get('n_arm'))}" if value_of(a.get("n_arm")) is not None else ""))
        for r in t.get("results") or []:
            tid, aid = value_of(t.get("task_id")), value_of(r.get("arm"))
            bits = [f"  row {tid}/{aid}/{value_of(r.get('measure'))}"]
            if value_of(r.get("subgroup")) and value_of(r.get("subgroup")) != "full sample":
                bits.append(f"[{value_of(r.get('subgroup'))}]")
            if value_of(r.get("horizon")):
                bits.append(f"[{value_of(r.get('horizon'))}]")
            if value_of(r.get("mean")) is not None:
                bits.append(f"mean {value_of(r.get('mean'))}" + (f" (sd {value_of(r.get('sd'))})" if value_of(r.get("sd")) is not None else ""))
            if value_of(r.get("vs_arm")):
                bits.append(f"vs {value_of(r.get('vs_arm'))}: {value_of(r.get('effect_reported'))}")
            if value_of(r.get("is_main")):
                bits.append("(main)")
            lines.append(" ".join(str(b) for b in bits))
    return "\n".join(lines)


def summary_store(model=MODEL):
    import hashlib
    h = hashlib.sha256(json.dumps([S.SUMMARY_PROMPT, S.SUMMARY_SCHEMA, model], sort_keys=True).encode()).hexdigest()[:10]
    return store_dir(model).parent / f"summary_{h}_{model}"


def summarize_paper(rid, client, model=MODEL):
    m = load_model(rid)
    if not m or m.get("status") != "done":
        return {"record_id": rid, "status": "no_record"}
    raw, pages = load_text(rid)
    _, rpages = raw_pages(rid)
    if raw is None:
        return {"record_id": rid, "status": "no_text"}
    sdir = summary_store(model)                      # its own store: the extraction prompt may change, the summary call need not
    sdir.mkdir(parents=True, exist_ok=True)
    cache = Cache(sdir / f"{rid}.jsonl")
    user = (f"Title: {m.get('title', '')}\n\nExtracted record:\n\n{record_text(m['record'])}\n\n"
            f"Full text:\n\n{raw}")
    import hashlib
    rec_hash = hashlib.sha256(record_text(m["record"]).encode()).hexdigest()[:10]
    ans = cached_call(cache, client, f"summary:1:{rec_hash}", S.SUMMARY_PROMPT, user, S.SUMMARY_SCHEMA, model=model,
                      max_tokens=16000)
    refs = row_refs(m["record"])
    statements, issues = [], []
    for k, s in enumerate(ans.get("evidence_statements") or []):
        q, pg = s.get("quote") or "", int(s.get("page") or 0)
        st = check_quote(q, pg, pages)
        rec = {"id": f"{rid}:{k + 1}", "statement": s.get("statement") or "", "quote": q, "page": pg, "check": st,
               "result_ref": s.get("result_ref")}
        if st == "not_found":
            hit = snap_quote(q, pg, rpages)
            if hit:
                rec.update(model_quote=q, quote=hit[0], page=hit[1], check="snapped")
            else:
                tp = table_cells(q, pg, pages)
                if tp is not None:
                    rec["check"], rec["page"] = "table_cells", tp
        if rec["check"] not in FOUND:
            issues.append({"path": f"evidence_statements[{k}]", "code": "statement_quote_not_found", "severity": "fail",
                           "message": f"quote not found (p. {pg}): \"{q[:100]}\""})
        ref = rec["result_ref"]
        if ref:
            hit = resolve_ref(refs, ref)
            if hit is None:
                issues.append({"path": f"evidence_statements[{k}]", "code": "result_ref_unknown", "severity": "warn",
                               "message": f"result_ref {ref!r} names no row of the record"})
                rec["result_ref_resolved"] = None
            else:
                rec["result_ref_resolved"] = {"task": hit[0], "row": hit[1]}
        else:
            if any(ch.isdigit() for ch in rec["statement"]):
                issues.append({"path": f"evidence_statements[{k}]", "code": "statement_without_row", "severity": "warn",
                               "message": "a finding with a number rests on no result row (a missed row?)"})
        statements.append(rec)
    usage = (cache.get(f"summary:1:{rec_hash}") or {}).get("usage") or {}
    out = {"record_id": rid, "status": "done", "model": model, "prompt_hash": S.prompt_hash(),
           "summarized_at": time.strftime("%Y-%m-%dT%H:%M:%S"), "summary": ans.get("summary") or "",
           "statements": statements, "issues": issues, "usage": usage,
           "statements_total": len(statements), "statements_failed": sum(s["check"] not in FOUND for s in statements)}
    SUMMARIES.mkdir(parents=True, exist_ok=True)
    (SUMMARIES / f"{rid}.json").write_text(json.dumps(out, indent=1, ensure_ascii=False), encoding="utf-8")
    return out


def load_summary(rid):
    p = SUMMARIES / f"{rid}.json"
    return json.loads(p.read_text(encoding="utf-8")) if p.exists() else None


def main() -> int:
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--ids", help="a file of record ids; default: every extracted record")
    ap.add_argument("--workers", type=int, default=4)
    ap.add_argument("--model", default=MODEL)
    ap.add_argument("--yes", action="store_true")
    a = ap.parse_args()
    ids = [x for x in Path(a.ids).read_text().split() if x] if a.ids else [p.stem for p in sorted(MODEL_DIR.glob("*.json"))]
    sdir = summary_store(a.model)
    todo = [rid for rid in ids if (MODEL_DIR / f"{rid}.json").exists()]
    fresh = [rid for rid in todo if not (sdir / f"{rid}.jsonl").exists()] if sdir.exists() else todo
    print(f"{len(todo)} records, {len(fresh)} to call (about 25k input and 2k output tokens each)")
    if fresh and not a.yes and sys.stdin.isatty() and input("proceed? [y/N] ").strip().lower() != "y":
        return 1
    client = make_client()

    def work(rid):
        try:
            return summarize_paper(rid, client, a.model)
        except Exception as e:
            return {"record_id": rid, "status": f"error: {str(e)[:200]}"}

    n_done = 0
    with ThreadPoolExecutor(max_workers=a.workers) as ex:
        for k, f in enumerate(as_completed({ex.submit(work, rid) for rid in todo}), 1):
            r = f.result()
            if r.get("status") == "done":
                n_done += 1
                print(f"[{k}/{len(todo)}] {r['record_id']} statements {r['statements_total']} failed "
                      f"{r['statements_failed']} issues {len(r['issues'])}")
            else:
                print(f"[{k}/{len(todo)}] {r['record_id']} {r['status']}")
    print(f"{n_done} summaries -> {SUMMARIES.relative_to(ROOT)}/")
    return 0


if __name__ == "__main__":
    sys.exit(main())
