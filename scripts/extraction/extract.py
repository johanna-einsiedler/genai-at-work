#!/usr/bin/env python3
"""Extract the record of every included Work experiments paper from its full text.

    python3 -m scripts.extraction.extract --ids FILE | --min-score 0.9 [--workers 4] [--limit N]
    python3 -m scripts.extraction.extract --estimate ...        # the token and cost estimate only
    python3 -m scripts.extraction.extract --summary             # rewrite extractions.csv/.jsonl only
    python3 -m scripts.extraction.extract --write-prompt [--note TEXT]

One call per paper (Gemini, the system prompt of schema.py: the codebook, the answer format,
the O*NET list), cached under labeling/llm/<prompt hash>_<model>/<rid>.jsonl, so an
interrupted run resumes and a rerun with the same prompt costs nothing; a paper whose text
changed since the cached call is read again. Every quote is checked against the PDF text
(scripts/screening/fulltext_judge.check_quote, snap_quote), the checks of checks.py are run,
and the record is written to labeling/model/<rid>.json with its quotes, issues and
the human-review flag. extractions.csv/.jsonl summarise the run.

The prompt must be logged before a run: the hash of the current prompt (codebook + rules +
taxonomy + schemas + model) has to be the last entry of prompts/versions.jsonl, which
--write-prompt records after a change. A record extracted under an older prompt is not
re-extracted by this script; see the update procedure in the README.
"""

import argparse
import csv
import hashlib
import json
import re
import sys
import threading
import time
from concurrent.futures import ThreadPoolExecutor, as_completed
from pathlib import Path

if __package__ in (None, ""):
    sys.path.insert(0, str(Path(__file__).resolve().parents[2]))
    __package__ = "scripts.extraction"

from ..screening.common import SCREEN, read_csv  # noqa: E402
from ..screening.fulltext_judge import FULLTEXT, TXT, load_text, raw_pages, title_match, TITLE_MATCH  # noqa: E402
from . import checks as C  # noqa: E402
from .checks import FOUND_ALL as FOUND  # noqa: E402
from . import schema as S  # noqa: E402
from . import taxonomy as T  # noqa: E402
from .llm import MODEL, Cache, cached_call, client as make_client, cost  # noqa: E402

ROOT = T.ROOT
EXTRACTION = T.EXTRACTION
STORE = EXTRACTION / "llm"
MODEL_DIR = EXTRACTION / "model"
SUMMARY_CSV = EXTRACTION / "extractions.csv"
SUMMARY_JSONL = EXTRACTION / "extractions.jsonl"
MAX_OUT = 48000


def store_dir(model=MODEL):
    return STORE / f"{S.prompt_hash()}_{model}"


def titles():
    out = {}
    for line in (SCREEN / "decisions.jsonl").open():
        r = json.loads(line)
        out[r["record_id"]] = r.get("title") or ""
    meta = SCREEN.parent / "scopes" / "no_design" / "release_meta.jsonl"       # the widened search's papers that go on to a release
    if meta.exists():
        for line in meta.open(encoding="utf-8"):
            if line.strip():
                r = json.loads(line); out.setdefault(r["record_id"], r.get("title") or "")
    return out


def select(ids=None, min_score=None):
    """[(rid, title)]: the papers to extract — the ids given, or every full-text-scored paper at
    or above the score, with a text file."""
    tt = titles()
    if ids:
        want = [x for x in ids if (TXT / f"{x}.txt").exists()]
        missing = [x for x in ids if x not in want]
        if missing:
            print(f"no text for {len(missing)} ids: {' '.join(missing[:10])}", file=sys.stderr)
        return [(x, tt.get(x, "")) for x in want]
    out = []
    if (FULLTEXT / "fulltext_scores.csv").exists():
        for r in read_csv(FULLTEXT / "fulltext_scores.csv"):
            if r.get("status") != "done" or not r.get("score"):
                continue
            if min_score is not None and float(r["score"]) < min_score:
                continue
            if (TXT / f"{r['record_id']}.txt").exists():
                out.append((r["record_id"], tt.get(r["record_id"], "")))
    return out


def text_guard(rid, raw, sdir):
    """The cache belongs to one text: if the PDF was replaced, set the old calls aside."""
    text_id = hashlib.sha256(raw.encode()).hexdigest()[:16]
    side = sdir / f"{rid}.text"
    if side.exists() and side.read_text().strip() != text_id and (sdir / f"{rid}.jsonl").exists():
        (sdir / f"{rid}.jsonl").rename(sdir / f"{rid}.jsonl.stale-{side.read_text().strip()[:8]}")
    side.write_text(text_id)
    return text_id


def extract_paper(rid, title, client, sdir, model=MODEL):
    raw, pages = load_text(rid)
    _, rpages = raw_pages(rid)
    if raw is None:
        return {"record_id": rid, "status": "no_text"}
    text_id = text_guard(rid, raw, sdir)
    cache = Cache(sdir / f"{rid}.jsonl")
    user = f"Title: {title}\n\nFull text:\n\n{raw}"
    ans = cached_call(cache, client, "extract:1", S.system_prompt(), user, S.EXTRACT_SCHEMA, model=model,
                      max_tokens=MAX_OUT, on_truncated=lambda u: u + S.SHORT)
    quotes = C.verify_quotes(ans, pages, rpages)
    issues = C.run_all(ans, quotes, pages)
    tm = title_match(title, raw)
    if tm < TITLE_MATCH:
        issues.append({"path": "paper", "code": "title_mismatch", "severity": "fail",
                       "message": "title not found on the first pages: check the PDF is this paper"})
    usage = (cache.get("extract:1") or {}).get("usage") or {}
    study = ans.get("study") or {}
    tasks = ans.get("tasks") or []
    out = {"record_id": rid, "title": title, "status": "done", "model": model, "prompt_hash": S.prompt_hash(),
           "schema_hash": T.schema_hash(), "text_id": text_id, "extracted_at": time.strftime("%Y-%m-%dT%H:%M:%S"),
           "n_tasks": len(tasks), "n_arms": sum(len(t.get("arms") or []) for t in tasks),
           "n_results": sum(len(t.get("results") or []) for t in tasks),
           "quotes_total": len(quotes), "quotes_failed": sum(q["check"] not in FOUND for q in quotes),
           "quotes_snapped": sum(q["check"] == "snapped" for q in quotes),
           "issues_fail": sum(i["severity"] == "fail" for i in issues),
           "issues_warn": sum(i["severity"] == "warn" for i in issues),
           "low_confidence": sum(i["code"] == "low_confidence" for i in issues),
           "human_review": any(i["severity"] == "fail" for i in issues),
           "human_review_why": C.review_reasons(issues), "title_match": round(tm, 2), "usage": usage,
           "record": ans, "quotes": quotes, "issues": issues}
    MODEL_DIR.mkdir(parents=True, exist_ok=True)
    (MODEL_DIR / f"{rid}.json").write_text(json.dumps(out, indent=1, ensure_ascii=False), encoding="utf-8")
    return out


# ------------------------------------------------------------------ pass 2: from the items

def _plain_cells(rec):
    """{path: value} of every coded or numeric cell, rows keyed by task_id / arm_id / estimand."""
    out = {}
    study = rec.get("study") or {}
    for v in S.model_fields("study"):
        if v["type"] in ("enum", "multi", "boolean", "integer", "number"):
            out[f"study.{v['field']}"] = C.value_of(study.get(v["field"]))
    for t in rec.get("tasks") or []:
        tid = C.value_of(t.get("task_id"))
        for v in S.model_fields("task"):
            if v["type"] in ("enum", "multi", "boolean", "integer", "number", "list"):
                out[f"task[{tid}].{v['field']}"] = C.value_of(t.get(v["field"]))
        for a in t.get("arms") or []:
            aid = C.value_of(a.get("arm_id"))
            for v in S.model_fields("arm"):
                if v["type"] in ("enum", "multi", "boolean", "integer", "number"):
                    out[f"task[{tid}].arm[{aid}].{v['field']}"] = C.value_of(a.get(v["field"]))
        for r in t.get("results") or []:
            key = "|".join(str(x) for x in C.estimand_key(tid, r))
            for v in S.model_fields("result"):
                if v["type"] in ("enum", "multi", "boolean", "integer", "number"):
                    out[f"task[{tid}].row[{key}].{v['field']}"] = C.value_of(r.get(v["field"]))
    return out


def _row_renames(cells_a, cells_b):
    """{row key of b: row key of a} where the measure wording differs but the arm, comparison
    arm, subgroup and horizon agree (difflib on the measure >= 0.6)."""
    from difflib import SequenceMatcher
    rows_a = {re.match(r"(.*\.row\[)(.*)(\]\..*)", k).group(2) for k in cells_a if ".row[" in k}
    rows_b = {re.match(r"(.*\.row\[)(.*)(\]\..*)", k).group(2) for k in cells_b if ".row[" in k}
    rename = {}
    for kb in rows_b - rows_a:
        pb = kb.split("|")
        best, score = None, 0.0
        for ka in rows_a - set(rename.values()):
            pa = ka.split("|")
            if len(pa) != len(pb) or len(pa) < 6 or pa[:3] != pb[:3]:
                continue                                              # task, arm and comparison arm must agree
            sm = SequenceMatcher(None, pa[3], pb[3]).ratio()         # measure wording
            sg = SequenceMatcher(None, pa[4], pb[4]).ratio()         # subgroup wording
            sh = 1.0 if pa[5] == pb[5] or not pa[5] or not pb[5] else SequenceMatcher(None, pa[5], pb[5]).ratio()
            if sm < 0.6 or sg < 0.6 or sh < 0.6:
                continue
            sc = sm + sg + sh
            if sc > score:
                best, score = ka, sc
        if best:
            rename[kb] = best
    return rename


def _row_key_map(cells_a, cells_b):
    """Cells of b under the row keys of a (see _row_renames)."""
    rename = _row_renames(cells_a, cells_b)
    out = {}
    for k, v in cells_b.items():
        for kb, ka in rename.items():
            if f".row[{kb}]" in k:
                k = k.replace(f".row[{kb}]", f".row[{ka}]")
                break
        out[k] = v
    return out


def _same(a, b):
    if isinstance(a, (int, float)) and not isinstance(a, bool) and isinstance(b, (int, float)) and not isinstance(b, bool):
        return abs(float(a) - float(b)) < 1e-9
    if isinstance(a, list) and isinstance(b, list):
        return sorted(map(str, a)) == sorted(map(str, b))
    return a == b


def run_agreement(runs):
    """(per-run agreement with the others, {path: number of runs sharing the chosen run's value})."""
    cells = [_plain_cells(r) for r in runs]
    cells = [cells[0]] + [_row_key_map(cells[0], c) for c in cells[1:]]
    paths = sorted(set().union(*cells))
    scores = []
    for i in range(len(runs)):
        agree = sum(1 for p in paths for j in range(len(runs)) if j != i and _same(cells[i].get(p), cells[j].get(p)))
        scores.append(agree / max(1, len(paths) * (len(runs) - 1)))
    best = max(range(len(runs)), key=lambda i: scores[i])
    per_cell = {p: 1 + sum(1 for j in range(len(runs)) if j != best and _same(cells[best].get(p), cells[j].get(p))) for p in paths}
    return scores, best, per_cell


def items_to_quotes(rec, items):
    """Give every item-cited cell the quote and page of its first cited item, so the record
    has the shape of a one-pass record for the checks, the import and the merge."""
    by_id = {it["id"]: it for it in items}

    def cells_text(ids):
        parts = []
        for i in ids:
            it = by_id[i]
            if it.get("kind") == "table" and it.get("table"):
                tb = it["table"]
                parts.append(" ".join([tb.get("caption", "")] + [str(c) for c in tb.get("header") or []] + [str(c) for row in tb.get("rows") or [] for c in row]))
            else:
                parts.append(it.get("text") or "")
        return " \n ".join(parts)

    def fill(cell):
        if isinstance(cell, dict) and "items" in cell:
            ids = [i for i in cell.get("items") or [] if i in by_id]
            it = by_id[ids[0]] if ids else None
            cell["quote"] = (it.get("text") or "") if it else ""
            cell["page"] = int(it.get("page") or 0) if it else 0
            cell["items"] = ids
            cell["quote_cells"] = cells_text(ids)          # every cited item's text and table cells, for the number check
        return cell
    for v in S.model_fields("study"):
        fill((rec.get("study") or {}).get(v["field"]))
    for t in rec.get("tasks") or []:
        for v in S.model_fields("task"):
            fill(t.get(v["field"]))
        for a in t.get("arms") or []:
            for v in S.model_fields("arm"):
                fill(a.get(v["field"]))
        for r in t.get("results") or []:
            for v in S.model_fields("result"):
                fill(r.get(v["field"]))
            for grp, (qk, pk) in S.QUOTE_GROUPS.items():
                ids = [i for i in r.get(f"{grp}_items") or [] if i in by_id]
                r[qk] = by_id[ids[0]]["text"] if ids else None
                r[pk] = int(by_id[ids[0]].get("page") or 0) if ids else None
                r[f"{grp}_items"] = ids
                r[f"{qk}_cells"] = cells_text(ids) if ids else None
    return rec


PLAIN = ("enum", "multi", "boolean", "integer", "number", "list")
QG = {v["field"]: v["qg"] for v in S.model_fields("result") if v.get("qg")}     # result field -> its quote group
NUMERIC = ("n", "mean", "sd", "effect_reported", "effect_value", "se", "ci_low", "ci_high", "p_value")
_UNIT_PARENT = re.compile(r"^(task\[[^\]]*\])\.(arm|row)\[")


def _refs(rec, rename=None):
    """The record's units and coded cells under the keys of _plain_cells: {unit path: object}
    for the study, every task, arm and row (rows keyed by estimand, a run's key renamed to the
    pool's through `rename`), and {cell path: (holder, field)}."""
    rename = rename or {}
    units, cells = {}, {}
    study = rec.setdefault("study", {})
    units["study"] = study
    for v in S.model_fields("study"):
        if v["type"] in PLAIN:
            cells[f"study.{v['field']}"] = (study, v["field"])
    for t in rec.get("tasks") or []:
        tid = C.value_of(t.get("task_id"))
        tp = f"task[{tid}]"
        units[tp] = t
        for v in S.model_fields("task"):
            if v["type"] in PLAIN:
                cells[f"{tp}.{v['field']}"] = (t, v["field"])
        for a in t.get("arms") or []:
            ap = f"{tp}.arm[{C.value_of(a.get('arm_id'))}]"
            units[ap] = a
            for v in S.model_fields("arm"):
                if v["type"] in PLAIN:
                    cells[f"{ap}.{v['field']}"] = (a, v["field"])
        for r in t.get("results") or []:
            key = "|".join(str(x) for x in C.estimand_key(tid, r))
            rp = f"{tp}.row[{rename.get(key, key)}]"
            units[rp] = r
            for v in S.model_fields("result"):
                if v["type"] in PLAIN:
                    cells[f"{rp}.{v['field']}"] = (r, v["field"])
    return units, cells


def canon_arm_ids(rec):
    """A run that prefixed its arm ids with the task id ('T1-C', 'T2.T1') is brought to the
    codebook's form ('C', 'T1'), rows' references included, so the runs' arms match when pooled."""
    for t in rec.get("tasks") or []:
        tid = str(C.value_of(t.get("task_id")) or "").strip()
        pat = re.compile(r"^" + re.escape(tid) + r"[-._ ]+(?=\S)", re.I) if tid else None

        def canon(x):
            if not isinstance(x, str):
                return x
            y = pat.sub("", x.strip()) if pat else x.strip()
            return y.upper() if re.fullmatch(r"[A-Za-z]\d*", y) else y
        for a in t.get("arms") or []:
            a["arm_id"] = canon(C.value_of(a.get("arm_id")))
        for r in t.get("results") or []:
            for f in ("arm", "vs_arm"):
                r[f] = canon(C.value_of(r.get(f)))
    return rec


def pool_runs(runs, best):
    """One record from several judge runs, for the coder: every task, arm and row any run
    returned (matched across runs by id, rows by estimand with the fuzzy measure match), each
    coded cell the value most runs gave (ties to the medoid run, which seeds the pool). Each
    unit carries `_runs` = {found, of, alt: {field: [[value, runs], ...]}}. Returns (record,
    {cell: runs sharing the kept value}, {cell: alternatives} where runs differ, {unit: (found,
    of)} for units not every run returned)."""
    n = len(runs)
    order = [best] + [i for i in range(n) if i != best]
    pooled = json.loads(json.dumps(runs[best]))
    units_p, cells_p = _refs(pooled)
    found = {u: [best] for u in units_p}
    votes = {c: [(best, C.value_of(h.get(f)))] for c, (h, f) in cells_p.items()}
    holders = {best: cells_p}
    for i in order[1:]:
        rec = json.loads(json.dumps(runs[i]))
        rename = _row_renames(_plain_cells(pooled), _plain_cells(rec))
        units_i, cells_i = _refs(rec, rename)
        holders[i] = cells_i
        units_p, _ = _refs(pooled)
        for u, obj in units_i.items():
            if u in units_p:
                found[u].append(i)
                continue
            found[u] = [i]
            m = _UNIT_PARENT.match(u)
            if not m:                                                  # a task this run alone returned: whole, arms and rows with it
                pooled.setdefault("tasks", []).append(obj)
            elif m.group(1) in units_p:                                # an arm or row under a shared task
                units_p[m.group(1)].setdefault("arms" if m.group(2) == "arm" else "results", []).append(obj)
        units_p, cells_p = _refs(pooled)
        for c, (h, f) in cells_i.items():
            if c in cells_p:
                votes.setdefault(c, []).append((i, C.value_of(h.get(f))))
    units_p, cells_p = _refs(pooled)
    per_cell, alternatives = {}, {}
    for c, vs in votes.items():
        if c not in cells_p:
            continue
        tally = []                                                     # [value, runs, [run indices]], in the order of `order`
        for i, v in vs:
            for t in tally:
                if _same(t[0], v):
                    t[1] += 1
                    t[2].append(i)
                    break
            else:
                tally.append([v, 1, [i]])
        tally.sort(key=lambda t: -t[1])                                # stable: a tie keeps the medoid's value first
        win = tally[0]
        src_h, src_f = holders[win[2][0]][c]
        h, f = cells_p[c]
        h[f] = json.loads(json.dumps(src_h.get(src_f)))                # the winning run's cell, its cited items with it
        qg = QG.get(f) if ".row[" in c else None
        if qg and src_h is not h:                                      # a row's numbers share the group's items: the winner's join
            h[f"{qg}_items"] = list(dict.fromkeys((h.get(f"{qg}_items") or []) + (src_h.get(f"{qg}_items") or [])))
        per_cell[c] = win[1]
        if len(tally) > 1:
            alternatives[c] = [[t[0], t[1]] for t in tally]
    for t in pooled.get("tasks") or []:                                 # a row with no number and no cited item carries nothing
        t["results"] = [r for r in t.get("results") or []
                        if any(C.value_of(r.get(f)) is not None for f in NUMERIC) or r.get("stats_items") or r.get("effect_items")]
    units_p, cells_p = _refs(pooled)
    minority = {}
    for u, obj in units_p.items():
        k = len(found.get(u, []))
        alt = {c[len(u) + 1:]: alternatives[c] for c in alternatives if c.startswith(u + ".") and "[" not in c[len(u) + 1:]}
        obj["_runs"] = {"found": k, "of": n, "alt": alt}
        if k < n:
            minority[u] = (k, n)
    return pooled, per_cell, alternatives, minority


def extract_from_passages(rid, title, client, sdir, model=MODEL, min_agreement=0.9):
    from .passages import items_text, load_passages
    p = load_passages(rid)
    if not p or p.get("status") != "done":
        return {"record_id": rid, "status": "no_passages"}
    _, pages = load_text(rid)
    _, rpages = raw_pages(rid)
    cache = Cache(sdir / f"{rid}.jsonl")
    user = f"Title: {title}\n\n# Evidence items\n\n{items_text(p)}"
    runs = []
    for k in (1, 2):
        runs.append(canon_arm_ids(cached_call(cache, client, f"judge:{k}:{p['prompt_hash']}", S.passage_system_prompt(), user,
                                              S.PASSAGE_SCHEMA, model=model, max_tokens=MAX_OUT)))
    scores, best, per_cell = run_agreement(runs)
    if min(scores) < min_agreement:
        runs.append(canon_arm_ids(cached_call(cache, client, f"judge:3:{p['prompt_hash']}", S.passage_system_prompt(), user,
                                              S.PASSAGE_SCHEMA, model=model, max_tokens=MAX_OUT)))
        scores, best, per_cell = run_agreement(runs)
    ans, per_cell, alternatives, minority = pool_runs(runs, best)
    items_to_quotes(ans, p["items"])
    quotes = C.verify_quotes(ans, pages, rpages)
    issues = C.run_all(ans, quotes, pages)
    disagree = sorted(alternatives)
    for path in disagree:
        alt = " | ".join(f"{json.dumps(v, ensure_ascii=False)} ({k} run{'s' if k > 1 else ''})" for v, k in alternatives[path])
        issues.append({"path": path, "code": "runs_disagree", "severity": "warn",
                       "message": f"the runs differ on this cell; the majority is kept: {alt}"})
    for path, (k, n) in sorted(minority.items()):
        issues.append({"path": path, "code": "not_in_all_runs", "severity": "warn",
                       "message": f"returned by {k} of {n} runs; pooled for the coder to keep or drop"})
    usage = {}
    for k in range(1, len(runs) + 1):
        u = (cache.get(f"judge:{k}:{p['prompt_hash']}") or {}).get("usage") or {}
        for kk in ("input_tokens", "output_tokens", "thinking_tokens"):
            usage[kk] = usage.get(kk, 0) + (u.get(kk) or 0)
    study, tasks = ans.get("study") or {}, ans.get("tasks") or []
    out = {"record_id": rid, "title": title, "status": "done", "mode": "passages", "model": model,
           "prompt_hash": S.passage_prompt_hash(), "passage_hash": p["prompt_hash"], "schema_hash": T.schema_hash(),
           "text_id": None, "extracted_at": time.strftime("%Y-%m-%dT%H:%M:%S"),
           "n_tasks": len(tasks), "n_arms": sum(len(t.get("arms") or []) for t in tasks),
           "n_results": sum(len(t.get("results") or []) for t in tasks),
           "quotes_total": len(quotes), "quotes_failed": sum(q["check"] not in FOUND for q in quotes),
           "quotes_snapped": sum(q["check"] == "snapped" for q in quotes),
           "issues_fail": sum(i["severity"] == "fail" for i in issues), "issues_warn": sum(i["severity"] == "warn" for i in issues),
           "low_confidence": sum(i["code"] == "low_confidence" for i in issues),
           "human_review": any(i["severity"] == "fail" for i in issues), "human_review_why": C.review_reasons(issues),
           "title_match": 1.0, "usage": usage, "runs": len(runs), "run_scores": [round(x, 3) for x in scores],
           "chosen_run": best + 1, "cells_disagree": len(disagree), "cells_total": len(per_cell),
           "units_not_in_all_runs": len(minority),
           "evidence_items_md": items_text(p), "n_items": p["n_items"],
           "record": ans, "quotes": quotes, "issues": issues}
    MODEL_DIR.mkdir(parents=True, exist_ok=True)
    (MODEL_DIR / f"{rid}.json").write_text(json.dumps(out, indent=1, ensure_ascii=False), encoding="utf-8")
    return out


def load_model(rid):
    p = MODEL_DIR / f"{rid}.json"
    return json.loads(p.read_text(encoding="utf-8")) if p.exists() else None


SUMMARY_COLS = ["record_id", "status", "n_tasks", "n_arms", "n_results", "quotes_total",
                "quotes_failed", "quotes_snapped", "issues_fail", "issues_warn", "low_confidence", "human_review",
                "human_review_why", "title_match", "prompt_hash", "model", "extracted_at", "input_tokens",
                "output_tokens", "thinking_tokens", "title"]


def write_summary():
    rows, full = [], []
    for p in sorted(MODEL_DIR.glob("*.json")):
        r = json.loads(p.read_text(encoding="utf-8"))
        u = r.get("usage") or {}
        rows.append({**{k: r.get(k, "") for k in SUMMARY_COLS if k not in ("input_tokens", "output_tokens", "thinking_tokens")},
                     "human_review": int(bool(r.get("human_review"))),
                     "input_tokens": u.get("input_tokens", ""), "output_tokens": u.get("output_tokens", ""),
                     "thinking_tokens": u.get("thinking_tokens", "")})
        full.append({k: v for k, v in r.items() if k not in ("record", "quotes")} | {"issues": r.get("issues")})
    with SUMMARY_CSV.open("w", newline="", encoding="utf-8") as f:
        w = csv.DictWriter(f, fieldnames=SUMMARY_COLS)
        w.writeheader()
        w.writerows(rows)
    with SUMMARY_JSONL.open("w", encoding="utf-8") as f:
        for r in full:
            f.write(json.dumps(r, ensure_ascii=False) + "\n")
    return rows


def estimate(todo, model=MODEL):
    sys_tokens = len(S.system_prompt()) // 4
    total_in = 0
    for rid, _ in todo:
        raw, _ = load_text(rid)
        total_in += sys_tokens + (len(raw) // 4 if raw else 0)
    out_tokens = 9000 * len(todo)         # answer plus thinking, from the dry run
    return total_in, out_tokens, cost(total_in, out_tokens, model)


def main() -> int:
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--ids", help="a file of record ids")
    ap.add_argument("--min-score", type=float, help="full-text score at or above which a paper is extracted")
    ap.add_argument("--limit", type=int)
    ap.add_argument("--workers", type=int, default=4)
    ap.add_argument("--model", default=MODEL)
    ap.add_argument("--estimate", action="store_true")
    ap.add_argument("--summary", action="store_true")
    ap.add_argument("--write-prompt", action="store_true")
    ap.add_argument("--note", default="")
    ap.add_argument("--yes", action="store_true", help="run without the confirmation prompt")
    ap.add_argument("--from-passages", action="store_true", help="pass 2: answer from the items of passages.py, two runs (a third on disagreement)")
    ap.add_argument("--min-agreement", type=float, default=0.9, help="with --from-passages: below this cell agreement between two runs a third run decides")
    a = ap.parse_args()
    if a.write_prompt:
        print(f"prompt {S.write_prompt(a.note)} written and logged")
        if not (a.ids or a.min_score is not None):
            return 0
    if a.summary:
        rows = write_summary()
        print(f"{len(rows)} records -> {SUMMARY_CSV.relative_to(ROOT)}")
        return 0
    if not (a.ids or a.min_score is not None):
        ap.error("give --ids FILE or --min-score X")
    if not a.from_passages and not S.current_is_logged():
        raise SystemExit(f"the prompt ({S.prompt_hash()}) is not the last logged version: read the codebook and "
                         "run with --write-prompt --note '...' to log it before extracting")
    ids = [x for x in Path(a.ids).read_text().split() if x] if a.ids else None
    todo = select(ids, a.min_score)
    if a.limit:
        todo = todo[:a.limit]
    sdir = (STORE / f"{S.passage_prompt_hash()}_{a.model}") if a.from_passages else store_dir(a.model)
    sdir.mkdir(parents=True, exist_ok=True)
    cached = [rid for rid, _ in todo if (sdir / f"{rid}.jsonl").exists()]
    fresh = [(rid, t) for rid, t in todo if rid not in set(cached)]
    tin, tout, usd = estimate(fresh, a.model)
    print(f"{len(todo)} papers, {len(cached)} cached, {len(fresh)} to call: about {tin:,} input and {tout:,} "
          f"output tokens, ${usd:,.2f} at the listed prices ({a.model}); store {sdir.relative_to(ROOT)}")
    if a.estimate:
        return 0
    if fresh and not a.yes and sys.stdin.isatty():
        if input("proceed? [y/N] ").strip().lower() != "y":
            return 1
    client = make_client()
    results, lock = [], threading.Lock()
    t0 = time.time()

    def work(rid, title):
        try:
            if a.from_passages:
                return extract_from_passages(rid, title, client, sdir, a.model, a.min_agreement)
            return extract_paper(rid, title, client, sdir, a.model)
        except Exception as e:
            return {"record_id": rid, "status": f"error: {str(e)[:200]}"}

    with ThreadPoolExecutor(max_workers=a.workers) as ex:
        futs = {ex.submit(work, rid, t): rid for rid, t in todo}
        for k, f in enumerate(as_completed(futs), 1):
            r = f.result()
            with lock:
                results.append(r)
            if r.get("status") == "done":
                print(f"[{k}/{len(todo)}] {r['record_id']} tasks {r['n_tasks']} arms {r['n_arms']} rows {r['n_results']} "
                      f"quotes {r['quotes_total']} failed {r['quotes_failed']} issues {r['issues_fail']}/{r['issues_warn']}"
                      + (f" runs {r['runs']} agree {min(r['run_scores']):.2f} disagree {r['cells_disagree']}/{r['cells_total']}" if r.get("mode") == "passages" else "")
                      + (f"  -> review: {r['human_review_why']}" if r["human_review"] else ""))
            else:
                print(f"[{k}/{len(todo)}] {r['record_id']} {r['status']}")
    rows = write_summary()
    done = [r for r in results if r.get("status") == "done"]
    u_in = sum((r.get("usage") or {}).get("input_tokens", 0) for r in done)
    u_out = sum((r.get("usage") or {}).get("output_tokens", 0) + (r.get("usage") or {}).get("thinking_tokens", 0) for r in done)
    print(f"{len(done)} extracted in {time.time() - t0:.0f}s; usage of the records touched: {u_in:,} in, {u_out:,} out "
          f"(${cost(u_in, u_out, a.model):,.2f}); {sum(1 for r in done if r['human_review'])} flagged for review; "
          f"summary of {len(rows)} records -> {SUMMARY_CSV.relative_to(ROOT)}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
