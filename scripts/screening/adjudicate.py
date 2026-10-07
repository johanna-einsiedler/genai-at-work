#!/usr/bin/env python3
"""Compare the two labellers' sheets, collect disagreements, produce the reference labels.

    python3 -m scripts.screening.adjudicate              # (re)write the disagreement sheet;
                                                         # write the reference once it is filled
    python3 -m scripts.screening.adjudicate --mock-fill  # tests only: fabricate A, B and 'agreed'
    python3 -m scripts.screening.adjudicate --dir search/fulltext --a validation_A.csv --b validation_B.csv
                                                         # the full-text reviewers' sheets

A sheet row may carry a `tiers` column (full text: only the tiers that reached
it); then only those tiers' criteria need to be filled and are compared.

Steps:
  1. Validate every filled cell of labels_A.csv and labels_B.csv (T/F/U, an
     integer for t1_n, a known category for participants). Any bad cell stops
     the run with its location.
  2. A record counts as labelled when all criteria are filled in both sheets.
  3. labels_disagreements.csv lists every cell where A and B differ, with an
     'agreed' column for the two labellers to fill after discussion. Values
     already typed there are kept across re-runs.
  4. When every 'agreed' cell is filled, labels_reference.csv is written: the
     common value where the two agreed, the agreed value otherwise. This is the
     reference the screener is tuned on and tested against.
  5. reports/human_agreement.md: agreement before discussion, per criterion
     (raw agreement, Cohen's kappa, PABAK), and at the decision level after
     applying the decision rule to each labeller's own sheet. This is the
     ceiling the model is compared with.
"""

import argparse
import os
import random
import sys
from pathlib import Path

if __package__ in (None, ""):
    sys.path.insert(0, str(Path(__file__).resolve().parents[2]))
    __package__ = "scripts.screening"

from .common import (ALL_CRITERIA, CRITERIA, LABEL_COLS, PARTICIPANTS, SCREEN, TIERS,  # noqa: E402
                     TRI, decide, kappa, load_sample, pabak, parse_n, read_csv,
                     reference_agg, tri, write_csv)

DIR = SCREEN
A, B = DIR / "labels_A.csv", DIR / "labels_B.csv"
DIS = DIR / "labels_disagreements.csv"
REF = DIR / "labels_reference.csv"
REPORT = DIR / "reports" / "human_agreement.md"


RECORDED_COLS = ["t1_n", "participants"]


def criteria_for(row):
    """The criteria a row must answer: those of its `tiers` column, else all."""
    tiers = [t for t in (row.get("tiers") or "").split("|") if t]
    return [c for t in tiers for c in CRITERIA[t]] if tiers else ALL_CRITERIA


def validate(rows, name):
    errors = []
    for i, r in enumerate(rows, 2):
        for c in ALL_CRITERIA:
            try:
                tri(r.get(c))
            except ValueError as e:
                errors.append(f"{name}:{i}:{c}: {e}")
        try:
            parse_n(r.get("t1_n"))
        except ValueError:
            errors.append(f"{name}:{i}:t1_n: not an integer: {r.get('t1_n')!r}")
        p = (r.get("participants") or "").strip()
        if p and p not in PARTICIPANTS:
            errors.append(f"{name}:{i}:participants: {p!r} not in {PARTICIPANTS}")
    return errors


def norm_cell(col, value):
    if col in ALL_CRITERIA:
        return tri(value) or ""
    if col == "t1_n":
        return str(parse_n(value))
    return (value or "").strip()


def labelled(r):
    return all((r.get(c) or "").strip() for c in criteria_for(r))


def mock_fill(seed=7):
    """Fabricated labels, for exercising the pipeline. Refuses outside SCREENING_DIR."""
    if not (os.environ.get("SCREENING_DIR") or os.environ.get("FULLTEXT_DIR")):
        raise SystemExit("--mock-fill only runs with SCREENING_DIR/FULLTEXT_DIR set to a scratch directory")
    rng = random.Random(seed)
    rows_a, rows_b = read_csv(A), read_csv(B)
    for ra, rb in zip(rows_a, rows_b):
        for c in criteria_for(ra):
            v = rng.choices(TRI, weights=[0.25, 0.55, 0.2])[0]
            ra[c] = v
            rb[c] = v if rng.random() < 0.85 else rng.choice(TRI)
        n = rng.choice([-1, -1, 48, 120, 300, 1200])
        ra["t1_n"], rb["t1_n"] = str(n), str(n if rng.random() < 0.9 else n + 1)
        ra["participants"] = rb["participants"] = rng.choice(PARTICIPANTS)
    write_csv(A, rows_a, list(rows_a[0].keys()))
    write_csv(B, rows_b, list(rows_b[0].keys()))
    print(f"mock-filled {len(rows_a)} records in labels_A.csv and labels_B.csv")


def main() -> int:
    ap = argparse.ArgumentParser(description=__doc__,
                                 formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--mock-fill", action="store_true")
    ap.add_argument("--dir", help="directory holding the sheets (default: the screening dir)")
    ap.add_argument("--a", default="labels_A.csv")
    ap.add_argument("--b", default="labels_B.csv")
    a = ap.parse_args()
    global DIR, A, B, DIS, REF, REPORT
    if a.dir:
        DIR = Path(a.dir)
    A, B = DIR / a.a, DIR / a.b
    DIS, REF = DIR / "labels_disagreements.csv", DIR / "labels_reference.csv"
    REPORT = DIR / "reports" / "human_agreement.md"
    if a.mock_fill:
        mock_fill()

    rows_a, rows_b = read_csv(A), read_csv(B)
    errors = validate(rows_a, "labels_A.csv") + validate(rows_b, "labels_B.csv")
    if errors:
        print("\n".join(errors), file=sys.stderr)
        return 2
    ra = {r["record_id"]: r for r in rows_a}
    rb = {r["record_id"]: r for r in rows_b}
    if set(ra) != set(rb):
        print("the two sheets do not hold the same records", file=sys.stderr)
        return 2
    done = [rid for rid in ra if labelled(ra[rid]) and labelled(rb[rid])]
    print(f"{len(done)} of {len(ra)} records labelled by both; "
          f"A alone {sum(labelled(r) for r in rows_a)}, B alone {sum(labelled(r) for r in rows_b)}")
    if not done:
        return 0

    # 3. disagreements, keeping anything already agreed
    prior = {(r["record_id"], r["criterion"]): r.get("agreed", "") for r in read_csv(DIS)} \
        if DIS.exists() else {}
    dis = []
    for rid in done:
        for c in criteria_for(ra[rid]) + RECORDED_COLS:
            va, vb = norm_cell(c, ra[rid].get(c)), norm_cell(c, rb[rid].get(c))
            if va != vb:
                dis.append({"record_id": rid, "criterion": c, "A": va, "B": vb,
                            "agreed": prior.get((rid, c), ""), "title": ra[rid].get("title"),
                            "link": ra[rid].get("link"),
                            "notes_A": ra[rid].get("notes", ""), "notes_B": rb[rid].get("notes", "")})
    write_csv(DIS, dis, ["record_id", "criterion", "A", "B", "agreed", "title", "link",
                         "notes_A", "notes_B"])
    open_cells = [d for d in dis if not (d["agreed"] or "").strip()]
    print(f"{len(dis)} disagreeing cells over {len({d['record_id'] for d in dis})} records; "
          f"{len(open_cells)} still to agree -> {DIS.name}")

    # 4. reference labels
    if open_cells:
        if a.mock_fill:
            for d in dis:
                d["agreed"] = d["A"]
            write_csv(DIS, dis, ["record_id", "criterion", "A", "B", "agreed", "title", "link",
                                 "notes_A", "notes_B"])
            open_cells = []
            print("mock: agreed = A's answer")
    if not open_cells:
        agreed = {(d["record_id"], d["criterion"]): d["agreed"] for d in dis}
        bad = [f"{rid}:{c}: {v!r}" for (rid, c), v in agreed.items()
               if (c in ALL_CRITERIA and v.strip().lower() not in
                   ("t", "f", "u", "true", "false", "unclear"))]
        if bad:
            print("agreed values that are not T/F/U:\n" + "\n".join(bad), file=sys.stderr)
            return 2
        sample = load_sample() if DIR == SCREEN else \
            {r["record_id"]: dict(r, weight="1") for r in read_csv(DIR / "validation_sample.csv")} \
            if (DIR / "validation_sample.csv").exists() else {}
        ref = []
        for rid in done:
            row = {"record_id": rid}
            row.update({k: sample.get(rid, {}).get(k, "") for k in
                        ("stratum", "weight", "split", "tiers")})
            if not row["tiers"]:
                row["tiers"] = ra[rid].get("tiers", "")
            row["title"], row["link"] = ra[rid].get("title"), ra[rid].get("link")
            for c in LABEL_COLS:
                v = agreed.get((rid, c))
                row[c] = norm_cell(c, v) if v is not None else norm_cell(c, ra[rid].get(c))
            row["notes"] = " | ".join(x for x in (f"A: {ra[rid].get('notes', '')}".strip(),
                                                  f"B: {rb[rid].get('notes', '')}".strip())
                                      if len(x) > 3)
            ref.append(row)
        write_csv(REF, ref, ["record_id", "stratum", "weight", "split", "tiers", "title", "link"]
                  + LABEL_COLS + ["notes"])
        print(f"reference labels for {len(ref)} records -> {REF.name}")

    # 5. agreement before discussion
    lines = ["# Agreement between the two labellers, before discussion", "",
             f"{len(done)} records labelled by both.", "",
             "| criterion | n | raw agreement | kappa | PABAK |", "|---|---|---|---|---|"]
    for c in ALL_CRITERIA:
        ids_c = [rid for rid in done if c in criteria_for(ra[rid])]
        if not ids_c:
            continue
        xa = [tri(ra[rid][c]) for rid in ids_c]
        xb = [tri(rb[rid][c]) for rid in ids_c]
        po = sum(x == y for x, y in zip(xa, xb)) / len(ids_c)
        lines.append(f"| {c} | {len(ids_c)} | {po:.2f} | {kappa(xa, xb):.2f} | {pabak(po):.2f} |")
    pa = [ra[rid].get("participants", "").strip() for rid in done]
    pb = [rb[rid].get("participants", "").strip() for rid in done]
    lines.append(f"| participants (7 classes) | {len(done)} | "
                 f"{sum(x == y for x, y in zip(pa, pb)) / len(done):.2f} | "
                 f"{kappa(pa, pb, PARTICIPANTS):.2f} | - |")
    n_same = sum(parse_n(ra[rid].get("t1_n")) == parse_n(rb[rid].get("t1_n")) for rid in done)
    lines.append(f"| t1_n (exact match) | {len(done)} | {n_same / len(done):.2f} | - | - |")
    lines += ["", "## Decision level (each labeller's own sheet through the decision rule)", "",
              "| quantity | agreement |", "|---|---|"]
    da = {rid: decide(reference_agg(ra[rid])) for rid in done}
    db = {rid: decide(reference_agg(rb[rid])) for rid in done}
    for t in TIERS:
        same = sum(da[rid]["verdicts"][t] == db[rid]["verdicts"][t] for rid in done)
        lines.append(f"| {t} verdict (include / exclude / full text) | {same / len(done):.2f} |")
    same = sum(da[rid]["excluded"] == db[rid]["excluded"] for rid in done)
    lines.append(f"| record excluded from the review | {same / len(done):.2f} |")
    asg_file = DIR / "labels_assignment.csv"
    if asg_file.exists():                      # three coders in rotating pairs: agreement per pair
        pair_of = {r["record_id"]: tuple(sorted((r["coder_a"], r["coder_b"]))) for r in read_csv(asg_file)}
        lines += ["", "## Per coder pair (raw agreement over the criteria cells)", "",
                  "| pair | records | agreement |", "|---|---|---|"]
        for pair in sorted({pair_of[rid] for rid in done if rid in pair_of}):
            ids_p = [rid for rid in done if pair_of.get(rid) == pair]
            cells = [(tri(ra[rid][c]), tri(rb[rid][c])) for rid in ids_p for c in criteria_for(ra[rid])]
            po = sum(x == y for x, y in cells) / len(cells) if cells else float("nan")
            lines.append(f"| {' + '.join(pair)} | {len(ids_p)} | {po:.2f} |")
    lines += ["", f"Open disagreements: {len(open_cells)} cells."]
    REPORT.parent.mkdir(parents=True, exist_ok=True)
    REPORT.write_text("\n".join(lines) + "\n")
    print(f"agreement report -> {REPORT.relative_to(SCREEN)}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
