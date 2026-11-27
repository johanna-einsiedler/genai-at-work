#!/usr/bin/env python3
"""Plain rates from the validation workflows' corrections (pull.py: labeling/corrections/<rid>.<coder>.<mode>.json), with
Wilson 95% intervals; no prediction-powered inference (the user's decision, 18 Nov 2026).

  judgment   design-field agreement coder–model (the record) and coder–coder; category agreement per column (tasks: category
             vs the record's task_label; arms: the category (a control type on the reference arm, an AI role on a treatment
             arm) vs the record's arms; outcomes: the kind of finding, and the class it implies, vs
             pass 2); unit precision (rows kept) and recall (rows added) per table; headline unit_right share.
  check      value precision, mapping precision (yes ÷ answered), in-exhibit recall (model rows ÷ model + added rows).
  routed     verdict shares by kind, corrections, the papers a coder would exclude.

    python3 -m scripts.extraction.validation_report          # labeling/metalens/validation_report.md and .csv
"""
import csv
import json
import math
import sys
from collections import Counter, defaultdict
from pathlib import Path

if __package__ in (None, ""):
    sys.path.insert(0, str(Path(__file__).resolve().parents[2]))
    __package__ = "scripts.extraction"

from . import taxonomy as T  # noqa: E402
from . import validation_presets as VP  # noqa: E402
from .checks import value_of  # noqa: E402

CORRECTIONS = T.EXTRACTION / "corrections"
SPLIT = T.EXTRACTION / "split"
OUT_MD = T.EXTRACTION / "metalens" / "validation_report.md"
OUT_CSV = T.EXTRACTION / "metalens" / "validation_report.csv"
DESIGN = [f for f in next(st for st in T.STAGES if st["id"] == "design")["fields"] if not f.startswith("screen_")]
OK = {None, "", "ok", "unit_right"}


def wilson(k, n, z=1.959964):
    if not n:
        return (None, None, None)
    p = k / n; d = 1 + z * z / n; c = p + z * z / (2 * n); h = z * math.sqrt(p * (1 - p) / n + z * z / (4 * n * n))
    return (p, (c - h) / d, (c + h) / d)


def norm(v):
    v = value_of(v)
    if isinstance(v, (list, tuple)):
        return tuple(sorted(str(x) for x in v))
    return str(v).strip().lower() if v not in (None, "") else None


def load(mode):
    """The corrections of papers the coder marked done (an open paper's blank verdicts would read as agreement)."""
    out = []
    for f in sorted(CORRECTIONS.glob(f"*.*.{mode}.json")):
        try:
            c = json.loads(f.read_text(encoding="utf-8"))
        except ValueError:
            continue
        if c.get("reviewed"):
            out.append(c)
    return out


def first_line(v):
    """The unit's name: the first line of its text cell, the index marker dropped."""
    line = str(v or "").split("\n")[0].strip()
    return line[len(VP.INDEX_MARK):] if line.startswith(VP.INDEX_MARK) else line


def mask(v):
    from .validation_imports import mask_numbers
    return first_line(mask_numbers(str(v or "")))


def estimands_of(rid):
    f = SPLIT / rid / "estimands.json"
    return json.loads(f.read_text(encoding="utf-8")) if f.exists() else {}


def record_of(rid):
    f = SPLIT / rid / "record.json"
    return json.loads(f.read_text(encoding="utf-8"))["record"] if f.exists() else None


def outcomes_of(rid):
    f = SPLIT / rid / "estimands.json"
    return {o["outcome_id"]: o for o in json.loads(f.read_text(encoding="utf-8")).get("outcomes") or []} if f.exists() else {}


class Tally:
    def __init__(self):
        self.k = Counter(); self.n = Counter()

    def add(self, key, hit, count=1):
        self.n[key] += count; self.k[key] += count if hit else 0

    def rows(self, workflow):
        return [{"workflow": workflow, "metric": key[0], "field": key[1], "k": self.k[key], "n": self.n[key], **dict(zip(("rate", "low", "high"), wilson(self.k[key], self.n[key])))}
                for key in sorted(self.n)]


def judgment():
    t = Tally(); corrs = load("judgment"); by_rid = defaultdict(list)
    for c in corrs:
        by_rid[c["record_id"]].append(c)
    for c in corrs:
        rid, h, m = c["record_id"], c["human"], c.get("model") or {}
        rec = record_of(rid) or {"study": {}, "tasks": []}
        # design fields against the record
        for f in DESIGN:
            hv, mv = norm((h.get("study") or {}).get(f)), norm((rec.get("study") or {}).get(f))
            if hv is not None:
                t.add(("design agreement coder–model", f), hv == mv)
        # categories: the row's first line (masked as the import masks it) names the pass-2 unit
        es = estimands_of(rid)
        by_task = {mask(x.get("name")): value_of(x.get("task_id")) for x in es.get("tasks") or []}
        by_arm = {mask(VP.arm_head(x)): x for x in es.get("arms") or []}
        by_out = {mask(VP.outcome_head(x)): x for x in es.get("outcomes") or []}
        labels = {value_of(tk.get("task_id")): norm(tk.get("task_label")) for tk in rec.get("tasks") or []}
        types = {value_of(tk.get("task_id")): norm(tk.get("entry_type")) for tk in rec.get("tasks") or []}
        arms = {value_of(a.get("arm_id")): a for tk in rec.get("tasks") or [] for a in (tk.get("arms") or [])}
        for r in (h["tables"].get("j_tasks") or []):
            tid = by_task.get(first_line(r.get("task")))
            if norm(r.get("task_type")) is not None and types.get(tid) is not None:
                t.add(("category agreement coder–model", "task type"), norm(r.get("task_type")) == types[tid])
            if norm(r.get("category")) is not None and tid in labels:
                t.add(("category agreement coder–model", "task category"), norm(r.get("category")) == labels[tid])
        for r in (h["tables"].get("j_arms") or []):
            x = by_arm.get(first_line(r.get("arm"))); a = arms.get((x or {}).get("arm_id"))
            if a is None:
                continue
            side, code = VP.arm_side(r.get("category"))
            if side == "ref":
                t.add(("category agreement coder–model", "arm control_type (reference arm)"), code == norm(a.get("control_type")))
            elif side == "ai":
                t.add(("category agreement coder–model", "arm ai_role (treatment arm)"), code == norm(a.get("ai_role")))
        for r in (h["tables"].get("j_outcomes") or []):
            o = by_out.get(first_line(r.get("outcome")))
            if o is None:
                continue
            kind = norm(r.get("category"))
            if kind is not None:
                t.add(("category agreement coder–model", "outcome finding_type"), kind == norm(o.get("finding_type")))
                if VP.FINDING_CLASS.get(kind):                         # the class the kind implies, against the extraction's class
                    t.add(("category agreement coder–model", "outcome class (implied by the kind)"), VP.FINDING_CLASS[kind] == norm(o.get("outcome_class")))
        # unit precision and recall per table: a row is the model's when its text is in the import
        for name, col0 in (("j_tasks", "task"), ("j_arms", "arm"), ("j_outcomes", "outcome"), ("j_subgroups", "subgroup"), ("j_horizons", "horizon")):
            model_texts = {str(r.get(col0) or "").strip() for r in (m.get(name) or [])}
            rows = h["tables"].get(name) or []
            kept = [r for r in rows if str(r.get(col0) or "").strip() in model_texts]
            added = [r for r in rows if str(r.get(col0) or "").strip() not in model_texts]
            for r in kept:
                t.add(("unit precision (row kept)", name), r.get("verdict") in OK)
            t.add(("unit recall (model rows ÷ model + added)", name), True, len(kept)); t.add(("unit recall (model rows ÷ model + added)", name), False, len(added))
        for r in (h["tables"].get("j_headlines") or []):
            if "→ no unit matched" not in str(r.get("sentence") or "") and r.get("verdict") not in (None, ""):
                t.add(("headline unit right", "j_headlines"), r.get("verdict") == "unit_right")
        t.add(("full review requested", "papers"), str((h.get("review") or {}).get("full_review")).lower() == "yes")
    # coder–coder on the papers two coders did
    for rid, cs in by_rid.items():
        if len(cs) < 2:
            continue
        a, b = cs[0]["human"], cs[1]["human"]
        for f in DESIGN:
            av, bv = norm((a.get("study") or {}).get(f)), norm((b.get("study") or {}).get(f))
            if av is not None and bv is not None:
                t.add(("design agreement coder–coder", f), av == bv)
        for name, idc, col in (("j_tasks", "task", "category"), ("j_arms", "arm", "category"), ("j_outcomes", "outcome", "category")):
            ra = {first_line(r.get(idc)): norm(r.get(col)) for r in (a["tables"].get(name) or [])}; rb = {first_line(r.get(idc)): norm(r.get(col)) for r in (b["tables"].get(name) or [])}
            for k in ra.keys() & rb.keys():
                if ra[k] is not None and rb[k] is not None:
                    t.add(("category agreement coder–coder", f"{name[2:]} {col}"), ra[k] == rb[k])
    return t.rows("judgment"), len(corrs), len(by_rid)


def check():
    t = Tally(); corrs = load("check")
    for c in corrs:
        h, m = c["human"], c.get("model") or {}
        model_ids = {r.get("estimate_id") for r in (m.get("x_cells") or [])}
        rows = h["tables"].get("x_cells") or []
        kept = [r for r in rows if r.get("estimate_id") in model_ids]; added = [r for r in rows if not r.get("estimate_id")]
        for r in kept:
            for col, label in (("value_ok", "value as printed"), ("mapping_ok", "mapping to the unit")):
                v = str(r.get(col) or "").lower()
                if v in ("yes", "no"):
                    t.add(("precision (yes ÷ answered)", label), v == "yes")
        t.add(("in-exhibit recall (model ÷ model + added)", "x_cells"), True, len(kept)); t.add(("in-exhibit recall (model ÷ model + added)", "x_cells"), False, len(added))
        t.add(("full review requested", "papers"), str((h.get("review") or {}).get("full_review")).lower() == "yes")
    return t.rows("check"), len(corrs)


def routed():
    t = Tally(); corrs = load("routed"); excl = []
    for c in corrs:
        h = c["human"]
        for r in (h["tables"].get("r_flags") or []):
            v = r.get("verdict")
            if v in (None, ""):
                continue
            t.add(("resolved: model right", r.get("kind") or "?"), v == "model_right"); t.add(("resolved: corrected", r.get("kind") or "?"), v == "corrected")
            if v == "exclude_paper":
                excl.append((c["record_id"], c["coder"], r.get("code")))
    return t.rows("routed"), len(corrs), excl


def md_table(rows):
    if not rows:
        return "_no corrections yet_\n"
    out = ["| metric | field | k / n | rate [95% CI] |", "|---|---|---|---|"]
    for r in rows:
        ci = f"{r['rate']:.2f} [{r['low']:.2f}, {r['high']:.2f}]" if r["rate"] is not None else "—"
        out.append(f"| {r['metric']} | {r['field']} | {r['k']} / {r['n']} | {ci} |")
    return "\n".join(out) + "\n"


def main() -> int:
    j, nj, pj = judgment(); c, nc = check(); r, nr, excl = routed()
    md = ["# Validation report (plain rates, Wilson 95% intervals)", "", f"Judgment: {nj} coder passes over {pj} papers. Extraction check: {nc} papers. Routed: {nr} papers.", "",
          "## Judgment", "", md_table(j), "## Extraction check", "", md_table(c), "## Routed", "", md_table(r)]
    if excl:
        md += ["", "Papers a coder would exclude: " + ", ".join(f"{rid} ({coder}, {code})" for rid, coder, code in excl)]
    OUT_MD.parent.mkdir(parents=True, exist_ok=True)
    OUT_MD.write_text("\n".join(md) + "\n", encoding="utf-8")
    with OUT_CSV.open("w", newline="", encoding="utf-8") as f:
        w = csv.DictWriter(f, fieldnames=["workflow", "metric", "field", "k", "n", "rate", "low", "high"]); w.writeheader(); w.writerows(j + c + r)
    print("\n".join(md))
    print(f"-> {OUT_MD.relative_to(T.ROOT)}, {OUT_CSV.relative_to(T.ROOT)}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
