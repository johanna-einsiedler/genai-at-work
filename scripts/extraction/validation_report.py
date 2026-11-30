#!/usr/bin/env python3
"""Plain rates from the validation workflows' corrections (pull.py: labeling/corrections/<rid>.<coder>.<mode>.json), with
Wilson 95% intervals; no prediction-powered inference (the user's decision, 18 Nov 2026).

  judgment   design-field agreement coder–model (the record) and coder–coder: a field counts when either side gives a
             value (an empty field of a finished paper says "not stated", so empty against a value is a disagreement;
             both empty says nothing and is left out), and a field the model is not asked for (vendor_affiliated, read
             by the coder from the title page) is not compared with it. Category agreement per column (tasks: category
             vs the record's task_label; arms: a control type on the reference arm, an AI role on a treatment arm, vs
             the record's arms, the side taken from the arm and not from the answer, a term of the coder's own a
             disagreement unless the model also has none of the codes; outcomes: the kind of finding, and the class it
             implies, vs pass 2). A row is tied to its unit by its place among the model's rows, not by its first
             line (two arms of two tasks may share a label). Unit precision: model rows the coder kept as they are ÷
             model rows. Unit recall: model rows the coder confirmed ÷ (those + the rows the coder added); a row
             the coder rejected is not a unit found (until 30 Nov 2026 it counted as one). Headline unit_right share.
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
HUMAN_ONLY = {v["field"] for v in T.VARIABLES if v.get("filled") == "human"}     # the model gives no value: nothing to agree with
OK = {None, "", "ok", "unit_right"}
NO_CODE = {None, "", "other", "none"}                                           # the model's arm category when no code of the coder's menu fits


def wilson(k, n, z=1.959964):
    if not n:
        return (None, None, None)
    p = k / n; d = 1 + z * z / n; c = p + z * z / (2 * n); h = z * math.sqrt(p * (1 - p) / n + z * z / (4 * n * n))
    return (p, (c - h) / d, (c + h) / d)


def norm(v):
    v = value_of(v)
    if isinstance(v, (list, tuple)):
        return tuple(sorted(str(x) for x in v)) or None           # an empty list is an empty field
    return str(v).strip().lower() if v not in (None, "") else None


def unit_index(human_rows, model_rows, col):
    """For each of the coder's rows, the index of the model's row it is (the same text; among rows of the same text, in
    order), None for a row the coder added. The import writes the model's rows in the order of the pass-2 units, so the
    index names the unit."""
    free = defaultdict(list)
    for k, r in enumerate(model_rows or []):
        free[str(r.get(col) or "").strip()].append(k)
    out = []
    for r in human_rows or []:
        ks = free.get(str(r.get(col) or "").strip())
        out.append(ks.pop(0) if ks else None)
    return out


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
            if f in HUMAN_ONLY:
                continue
            hv, mv = norm((h.get("study") or {}).get(f)), norm((rec.get("study") or {}).get(f))
            if hv is not None or mv is not None:
                t.add(("design agreement coder–model", f), hv == mv)
        # categories: a row's place among the model's rows names the pass-2 unit (unit_index)
        es = estimands_of(rid)
        es_tasks, es_arms, es_outs = es.get("tasks") or [], es.get("arms") or [], es.get("outcomes") or []
        labels = {value_of(tk.get("task_id")): norm(tk.get("task_label")) for tk in rec.get("tasks") or []}
        types = {value_of(tk.get("task_id")): norm(tk.get("entry_type")) for tk in rec.get("tasks") or []}
        arms = defaultdict(list)                                    # an arm id may recur across tasks: every record arm of that id
        for tk in rec.get("tasks") or []:
            for a in tk.get("arms") or []:
                arms[value_of(a.get("arm_id"))].append(a)
        rows = h["tables"].get("j_tasks") or []
        for r, k in zip(rows, unit_index(rows, m.get("j_tasks"), "task")):
            tid = value_of(es_tasks[k].get("task_id")) if k is not None and k < len(es_tasks) else None
            if norm(r.get("task_type")) is not None and types.get(tid) is not None:
                t.add(("category agreement coder–model", "task type"), norm(r.get("task_type")) == types[tid])
            if norm(r.get("category")) is not None and tid in labels:
                t.add(("category agreement coder–model", "task category"), norm(r.get("category")) == labels[tid])
        rows = h["tables"].get("j_arms") or []
        for r, k in zip(rows, unit_index(rows, m.get("j_arms"), "arm")):
            x = es_arms[k] if k is not None and k < len(es_arms) else None
            cands = arms.get((x or {}).get("arm_id")) or []
            if not cands or norm(r.get("category")) is None:
                continue
            side, code = VP.arm_side(r.get("category"))
            ref = bool(x.get("is_reference"))                       # the side is the arm's, whatever the answer says
            field, metric = ("control_type", "arm control_type (reference arm)") if ref else ("ai_role", "arm ai_role (treatment arm)")
            theirs = {norm(a.get(field)) for a in cands}
            if side is None:                                        # a term of the coder's own: no code fits
                hit = bool(theirs & NO_CODE)
            else:
                hit = side == ("ref" if ref else "ai") and code in theirs
            t.add(("category agreement coder–model", metric), hit)
        rows = h["tables"].get("j_outcomes") or []
        for r, k in zip(rows, unit_index(rows, m.get("j_outcomes"), "outcome")):
            o = es_outs[k] if k is not None and k < len(es_outs) else None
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
            confirmed = sum(1 for r in kept if r.get("verdict") in OK)
            t.add(("unit recall (confirmed ÷ confirmed + added)", name), True, confirmed); t.add(("unit recall (confirmed ÷ confirmed + added)", name), False, len(added))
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
            if av is not None or bv is not None:
                t.add(("design agreement coder–coder", f), av == bv)
        mrows = cs[0].get("model") or {}
        for name, idc, col in (("j_tasks", "task", "category"), ("j_arms", "arm", "category"), ("j_outcomes", "outcome", "category")):
            ra = {k: norm(r.get(col)) for r, k in zip(a["tables"].get(name) or [], unit_index(a["tables"].get(name), mrows.get(name), idc)) if k is not None}
            rb = {k: norm(r.get(col)) for r, k in zip(b["tables"].get(name) or [], unit_index(b["tables"].get(name), mrows.get(name), idc)) if k is not None}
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
