#!/usr/bin/env python3
"""Read the coders' Metalens exports back into calibration labels.

    python3 -m scripts.screening.calibration_collect [--exports screening/fulltext/T1/metalens/exports]

Each coder reviews their papers in their own Metalens dataset and downloads it with the
dataset page's "Export JSON" button. Put the files in the exports folder; the coder is read
from the dataset title ("calibration coder1") or, failing that, from the file name. A
paper's record id is its PDF's file name (<record_id>.pdf). A paper counts as reviewed once
the coder pressed "verify" (or "flag") on it; the newest export of a coder wins.

Two layers sit on top of the exports, applied in read_exports so that collect, review and
flags all see them: the authors' decisions (calibration_decisions.csv) replace coder1's cells on
the decided papers, and the coders' answers on their review pages (the exports folder's
calibration_review_<coder>_<date>.json, exported from the page calibration_review writes) flip
the cells they agreed to change; a disagree or discuss leaves the cell.

Writes screening/fulltext/T1/calibration_labels.csv, one row per (paper, coder): the coder's value
for each criterion next to the model's call, the overturn reasons, the sample size, notes,
the paper-level label (include when all four criteria are true, exclude otherwise;
the coders answer true or false only) and the coder's review-page answers. Prints progress per
coder, how often the coders changed the model's call and why, and agreement on the double-coded papers.
"""

import argparse
import csv
import json
import re
import sys
from collections import Counter, defaultdict
from pathlib import Path

if __package__ in (None, ""):
    sys.path.insert(0, str(Path(__file__).resolve().parents[2]))
    __package__ = "scripts.screening"

ROOT = Path(__file__).resolve().parents[2]
from ..paths import FULLTEXT_T1 as FULL, PDFS, PDF_DIR, TXT_DIR  # noqa: E402
EXPORTS = FULL / "metalens" / "exports"
OUT = FULL / "calibration_labels.csv"
DECISIONS = FULL / "calibration_decisions.csv"    # the authors' decisions on contested cells (record_id, criterion, value)
DECIDED_AS = "coder1"                            # the coder whose cells the decisions replace (the authors code as coder1)
RESPONSES = "calibration_review_*.json"          # the coders' answers from their review pages, dropped into the exports folder
OTHER = {"true": "false", "false": "true"}
CRITS = ["t1_ai_treatment", "t1_work_outcome", "t1_per_person_team", "t1_design"]


def model_calls():
    out = {}
    if (FULL / "fulltext_scores.jsonl").exists():
        for line in (FULL / "fulltext_scores.jsonl").open():
            r = json.loads(line)
            if r.get("status") == "done":
                out[r["record_id"]] = {c: ("true" if r["judge"][c] >= 0.5 else "false")
                                       for c in CRITS} | {"score": r["score"], "flagged": int(r["human_review"])}
    return out


def paper_label(v):
    vals = [v.get(c) for c in CRITS]
    return "include" if all(x == "true" for x in vals) else "exclude" if any(x == "false" for x in vals) else "unclear"


def coder_by_overlap(d):
    """The coder whose assigned papers (calibration_T1.csv) the dataset's papers are: at least
    90% of them must be in that coder's list, else None."""
    if not (FULL / "calibration_T1.csv").exists():
        return None
    asg = {r["record_id"]: r for r in csv.DictReader((FULL / "calibration_T1.csv").open()) if r["role"] == "sample"}
    ids = [Path(p.get("filename") or "").stem for p in d.get("papers") or []]
    ids = [i for i in ids if re.fullmatch(r"[0-9a-f]{12}", i)]
    if not ids:
        return None
    best = max(("coder1", "coder2", "coder3"), key=lambda c: sum(1 for i in ids if i in asg and c in (asg[i]["primary"], asg[i]["second"])))
    share = sum(1 for i in ids if i in asg and best in (asg[i]["primary"], asg[i]["second"])) / len(ids)
    return best if share >= 0.9 else None


RANK = {"verified": 3, "flagged": 2}


def _rank(rec):
    """How far a record is along: verified, flagged, else the number of criteria answered."""
    vals = rec.get("values") or {}
    answered = sum(1 for k, v in vals.items() if not k.endswith("_reason") and v not in (None, "", [], {}))
    return (RANK.get(rec.get("verification_status"), 0), answered)


def read_exports(folder):
    """{(coder, record_id): row} over every export in the folder: a coder may have several
    datasets (the calibration and its second part), and the same paper may sit in two of them,
    so per (coder, paper) the record furthest along wins, the newer export on a tie."""
    rows, ranks = {}, {}
    for f in sorted(Path(folder).glob("*.json"), key=lambda p: p.stat().st_mtime):
        try:
            d = json.loads(f.read_text())
        except json.JSONDecodeError:
            continue
        if "papers" not in d:
            continue
        if re.search(r"adjudication", f"{d.get('title') or ''} {f.name}", re.I):
            print(f"   {f.name}: an adjudication dataset, not a coder's labels; skipped", file=sys.stderr)
            continue
        m = re.search(r"coder\s*([123])", f"{d.get('title') or ''} {f.name}", re.I)
        if m:
            coder = f"coder{m.group(1)}"
        else:                                               # a dataset named otherwise: whose papers are these?
            coder = coder_by_overlap(d)
            if not coder:
                print(f"   {f.name}: no coder in the dataset title or file name, and the papers match no coder's list; skipped", file=sys.stderr)
                continue
            print(f"   {f.name}: dataset {d.get('title')!r} taken as {coder}'s (its papers are {coder}'s list)", file=sys.stderr)
        for p in d["papers"]:
            rid = Path(p.get("filename") or "").stem
            if not re.fullmatch(r"[0-9a-f]{12}", rid):
                continue
            for rec in p.get("records") or []:
                key, rk = (coder, rid), _rank(rec)
                if key in rows and rk < ranks[key]:
                    continue
                ranks[key] = rk
                rows[key] = {"values": rec.get("values") or {}, "status": rec.get("verification_status"),
                             "export": f.name}
    return apply_responses(apply_decisions(rows), folder)


def apply_decisions(rows):
    """The authors' decisions replace DECIDED_AS's cells on the decided papers (a value `open`
    leaves the cell); the changed cells are listed under `decided`."""
    if not DECIDED_AS or not DECISIONS.exists():
        return rows
    n = 0
    for d in csv.DictReader(DECISIONS.open(encoding="utf-8")):
        key, crit, val = (DECIDED_AS, d["record_id"]), d["criterion"], d["value"]
        if key not in rows or val == "open":
            continue
        if crit == "t1_n" and val.isdigit():
            val = int(val)
        v = rows[key]["values"]
        if v.get(crit) != val:
            n += 1
            rows[key].setdefault("decided", []).append(crit)
        v[crit] = val
    print(f"   {DECIDED_AS}: the authors' decisions ({DECISIONS.name}) replace the coder's cells on decided papers; {n} cells changed",
          file=sys.stderr)
    return rows


def read_responses(folder):
    """{(coder, record_id, criterion, section): answer} over the coders' review-page exports
    (calibration_review_<coder>_<date>.json: coder, exported_at, responses[{record_id, criterion,
    section, flag, my_label, answer, note, at}]); answered boxes only, the latest answer winning."""
    out = {}
    for f in sorted(Path(folder).glob(RESPONSES)):
        try:
            d = json.loads(f.read_text())
        except json.JSONDecodeError:
            continue
        for r in d.get("responses") or []:
            if not r.get("answer"):
                continue
            key = (r.get("coder") or d.get("coder"), r["record_id"], r["criterion"], r.get("section") or "")
            if key not in out or (r.get("at") or "") >= (out[key].get("at") or ""):
                out[key] = {**r, "coder": key[0], "export": f.name}
    return out


def apply_responses(rows, folder):
    """The coders' answers on their review pages. `agree` on a flagged criterion flips the cell
    (true <-> false, what the page offered) when the export still holds the label the page showed;
    `disagree` and `discuss` leave it; an agree and a disagree on the same cell cancel out. Answers
    on the sample size or on a note change nothing. The flipped cells are listed under `agreed`,
    every answer under `answers`."""
    resp = read_responses(folder)
    if not resp:
        return rows
    by_cell = defaultdict(list)
    for (coder, rid, crit, _sec), r in sorted(resp.items()):
        by_cell[(coder, rid, crit)].append(r)
    n, skipped = 0, []
    for (coder, rid, crit), rs in by_cell.items():
        row = rows.get((coder, rid))
        if row is None:
            skipped.append(f"{coder} {rid}: answered, but the paper is in none of the coder's exports")
            continue
        row.setdefault("answers", []).extend(rs)
        answers = {r["answer"] for r in rs}
        if crit not in CRITS or "agree" not in answers:
            continue
        if "disagree" in answers:
            skipped.append(f"{coder} {rid} {crit}: agree and disagree on the same cell; left as is")
            continue
        shown = {r.get("my_label") or "" for r in rs if r["answer"] == "agree"}
        cur = row["values"].get(crit) or ""
        if shown != {cur} or cur not in OTHER:
            skipped.append(f"{coder} {rid} {crit}: the page showed {'/'.join(sorted(shown)) or 'nothing'}, the export has {cur or 'nothing'}; left as is")
            continue
        row["values"][crit] = OTHER[cur]
        row.setdefault("agreed", []).append(crit)
        n += 1
    print(f"   the coders' review-page answers ({len(resp)} answered boxes in {len({r['export'] for r in resp.values()})} files): {n} cells flipped on agreement",
          file=sys.stderr)
    for s in skipped:
        print(f"      {s}", file=sys.stderr)
    return rows


def answers_text(g):
    """One cell for labels.csv: the coder's answers, `criterion: answer -> new value (note)`."""
    out = []
    for r in g.get("answers") or []:
        s = f"{r['criterion']}: {r['answer']}"
        if r["answer"] == "agree" and r["criterion"] in (g.get("agreed") or []):
            s += f" -> {OTHER.get(r.get('my_label') or '', '')}"
        if r.get("section", "").startswith("split:"):
            s += f" [{r['section'][6:]}]"
        if r.get("note"):
            s += " (" + r["note"].replace("\n", " ").strip() + ")"
        out.append(s)
    return " | ".join(out)


def kappa(a, b):
    n = len(a)
    if not n:
        return float("nan")
    po = sum(x == y for x, y in zip(a, b)) / n
    cats = set(a) | set(b)
    pe = sum((a.count(c) / n) * (b.count(c) / n) for c in cats)
    return (po - pe) / (1 - pe) if pe < 1 else 1.0


def main() -> int:
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--exports", default=str(EXPORTS))
    a = ap.parse_args()
    Path(a.exports).mkdir(parents=True, exist_ok=True)
    sample = {r["record_id"]: r for r in csv.DictReader((FULL / "calibration_T1.csv").open()) if r["role"] == "sample"}
    model = model_calls()
    got = read_exports(a.exports)
    rows = []
    for (coder, rid), g in sorted(got.items()):
        if rid not in sample:
            continue
        s, v, m = sample[rid], g["values"], model.get(rid, {})
        role = "primary" if s["primary"] == coder else "second" if s["second"] == coder else "unassigned"
        row = {"record_id": rid, "coder": coder, "role": role, "status": g["status"] or "",
               "reviewed": int(g["status"] in ("verified", "flagged")), "label": paper_label(v),
               "model_label": paper_label(m) if m else "", "model_score": m.get("score", ""),
               "model_flagged": m.get("flagged", ""), "t1_n": v.get("t1_n") if v.get("t1_n") is not None else -1,
               "notes": (v.get("review_notes") or "").replace("\n", " "), "review_answers": answers_text(g), "export": g["export"]}
        for c in CRITS:
            row[c] = v.get(c) or ""
            row[f"{c}_model"] = m.get(c, "")
            row[f"{c}_overturn"] = v.get(f"{c}_overturn") or "none"
        rows.append(row)
    cols = (["record_id", "coder", "role", "status", "reviewed", "label", "model_label", "model_score", "model_flagged"]
            + [x for c in CRITS for x in (c, f"{c}_model", f"{c}_overturn")] + ["t1_n", "notes", "review_answers", "export"])
    with OUT.open("w", newline="") as f:
        w = csv.DictWriter(f, fieldnames=cols)
        w.writeheader()
        w.writerows(rows)

    done = [r for r in rows if r["reviewed"]]
    print(f"{len(rows)} labels read, {len(done)} reviewed -> {OUT.relative_to(ROOT)}")
    for c in ("coder1", "coder2", "coder3"):
        mine = [r for r in sample.values() if c in (r["primary"], r["second"])]
        print(f"   {c}: reviewed {sum(1 for r in done if r['coder'] == c)} of {len(mine)}")
    changed = Counter((r[f"{c}_overturn"]) for r in done for c in CRITS if r[c] and r[f"{c}_model"] and r[c] != r[f"{c}_model"])
    n_cells = sum(1 for r in done for c in CRITS if r[c] and r[f"{c}_model"])
    n_changed = sum(1 for r in done for c in CRITS if r[c] and r[f"{c}_model"] and r[c] != r[f"{c}_model"])
    if n_cells:
        print(f"model calls changed by the coders: {n_changed} of {n_cells} cells; recorded reasons {dict(changed)}")
    by_paper = {}
    for r in done:
        by_paper.setdefault(r["record_id"], {})[r["role"]] = r
    pairs = [(d["primary"], d["second"]) for d in by_paper.values() if "primary" in d and "second" in d]
    if pairs:
        print(f"double-coded papers reviewed by both: {len(pairs)}")
        for c in CRITS:
            a_, b_ = [p[c] for p, _ in pairs], [s[c] for _, s in pairs]
            print(f"   {c:<20} agreement {sum(x == y for x, y in zip(a_, b_)) / len(pairs):.2f}  kappa {kappa(a_, b_):.2f}")
        a_, b_ = [p["label"] for p, _ in pairs], [s["label"] for _, s in pairs]
        print(f"   paper label          agreement {sum(x == y for x, y in zip(a_, b_)) / len(pairs):.2f}  kappa {kappa(a_, b_):.2f}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
