#!/usr/bin/env python3
"""Compare the two labellers' sheets, queue the disagreements, produce the reference labels.

    python3 -m scripts.screening.adjudicate              # queue + agreement report; the reference
                                                         # once every disagreement is resolved
    python3 -m scripts.screening.adjudicate --mock-fill  # tests only: fabricate A, B and 'agreed'
    python3 -m scripts.screening.adjudicate --dir screening/fulltext/T1 --a validation_A.csv --b validation_B.csv
                                                         # the full-text reviewers' sheets

A sheet row carries a `tiers` column (the tiers whose search retrieved the record,
or, at full text, the tiers that reached it); only those tiers' criteria are
compared. Coders stop at the first unmet criterion of a tier (common.apply_stop_rule),
so a tier is labelled when all its criteria are filled or one is false, and a
criterion is compared only where both coders assessed it.

Writes:
  labels_disagreements.csv   every cell both assessed and answered differently, with
                             an 'agreed' column (kept across re-runs). The adjudication
                             page (adjudicate_ui.py) is the easier way to fill it.
  adjudication_queue.csv     one row per record labelled by both: its category —
                             verdict (the tier verdicts differ), reason (same verdicts,
                             different criteria), recorded (only t1_n differs),
                             flagged (a coder flagged it), agreed.
  labels_reference.csv       once every 'agreed' cell is filled (or via adjudicate_ui.py
                             --collect): the common value where the two agreed, the
                             agreed value otherwise.
  reports/human_agreement.md agreement before discussion: per criterion (n, raw
                             agreement, Cohen's kappa, PABAK), per tier (verdict
                             agreement, kappa for excluded vs not, base rates), per
                             coder pair. This is the ceiling the model is compared with.
"""

import argparse
import os
import random
import sys
from collections import Counter
from pathlib import Path

if __package__ in (None, ""):
    sys.path.insert(0, str(Path(__file__).resolve().parents[2]))
    __package__ = "scripts.screening"

from .common import (ALL_CRITERIA, CRITERIA, LABEL_COLS, SCREEN, TIERS,  # noqa: E402
                     TRI, decide, kappa, load_sample, pabak, parse_n, read_csv,
                     record_labelled, reference_agg, row_tiers, tier_labelled, tri, write_csv)

DIR = SCREEN
A, B = DIR / "labels_A.csv", DIR / "labels_B.csv"
DIS = DIR / "labels_disagreements.csv"
QUEUE = DIR / "adjudication_queue.csv"
REF = DIR / "labels_reference.csv"
REPORT = DIR / "reports" / "human_agreement.md"
RECORDED_COLS = ["t1_n"]
DIS_COLS = ["record_id", "criterion", "A", "B", "agreed", "title", "link", "notes_A", "notes_B"]
REF_COLS = ["record_id", "stratum", "weight", "split", "tiers", "title", "link"] + LABEL_COLS + ["notes"]


def criteria_for(row):
    return [c for t in row_tiers(row) for c in CRITERIA[t]]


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
    return errors


def norm_cell(col, value):
    if col in ALL_CRITERIA:
        return tri(value) or ""
    if col == "t1_n":
        return str(parse_n(value))
    return (value or "").strip()


def labelled(r):
    return record_labelled(reference_agg(r), row_tiers(r))


def compare(ra, rb):
    """Per record labelled by both: category, differing cells, both coders' verdicts."""
    tiers = row_tiers(ra)
    aa, ab = reference_agg(ra), reference_agg(rb)
    da, db = decide(aa, tiers), decide(ab, tiers)
    cells = [c for c in criteria_for(ra) if aa.get(c) and ab.get(c) and aa[c] != ab[c]]
    n_diff = parse_n(ra.get("t1_n")) != parse_n(rb.get("t1_n")) if "T1" in tiers else False
    flagged = any(str(r.get("flag") or "").strip() in ("1", "true", "True") for r in (ra, rb))
    if any(da["verdicts"][t] != db["verdicts"][t] for t in tiers):
        cat = "verdict"
    elif cells:
        cat = "reason"
    elif n_diff:
        cat = "recorded"
    elif flagged:
        cat = "flagged"
    else:
        cat = "agreed"
    return {"category": cat, "cells": cells, "n_diff": n_diff, "flagged": flagged,
            "verdicts_A": da["verdicts"], "verdicts_B": db["verdicts"], "tiers": tiers}


def mock_fill(seed=7):
    """Fabricated labels, for exercising the pipeline. Refuses outside SCREENING_DIR."""
    if not (os.environ.get("SCREENING_DIR") or os.environ.get("FULLTEXT_DIR")):
        raise SystemExit("--mock-fill only runs with SCREENING_DIR/FULLTEXT_DIR set to a scratch directory")
    rng = random.Random(seed)
    rows_a, rows_b = read_csv(A), read_csv(B)
    for ra, rb in zip(rows_a, rows_b):
        for t in row_tiers(ra):
            stopped_a = stopped_b = False
            for c in CRITERIA[t]:
                v = rng.choices(TRI, weights=[0.35, 0.45, 0.2])[0]
                w = v if rng.random() < 0.85 else rng.choice(TRI)
                ra[c] = "" if stopped_a else v
                rb[c] = "" if stopped_b else w
                stopped_a = stopped_a or v == "false"
                stopped_b = stopped_b or w == "false"
        n = rng.choice([-1, -1, 48, 120, 300, 1200])
        ra["t1_n"], rb["t1_n"] = str(n), str(n if rng.random() < 0.9 else n + 1)
        if rng.random() < 0.05:
            ra["flag"] = "1"
    write_csv(A, rows_a, list(rows_a[0].keys()))
    write_csv(B, rows_b, list(rows_b[0].keys()))
    print(f"mock-filled {len(rows_a)} records in {A.name} and {B.name}")


def write_reference(done, ra, rb, agreed):
    """labels_reference.csv from the two sheets and the agreed values of the differing cells."""
    sample = load_sample() if DIR == SCREEN else \
        {r["record_id"]: dict(r, weight="1") for r in read_csv(DIR / "validation_sample.csv")} \
        if (DIR / "validation_sample.csv").exists() else {}
    ref = []
    for rid in done:
        row = {"record_id": rid}
        row.update({k: sample.get(rid, {}).get(k, "") for k in ("stratum", "weight", "split", "tiers")})
        if not row["tiers"]:
            row["tiers"] = ra[rid].get("tiers", "")
        row["title"], row["link"] = ra[rid].get("title"), ra[rid].get("link")
        for c in LABEL_COLS:
            v = agreed.get((rid, c))
            if v is not None:
                row[c] = norm_cell(c, v)
            else:                                   # the common value, or the one coder's who assessed it
                row[c] = norm_cell(c, ra[rid].get(c)) or norm_cell(c, rb[rid].get(c))
        row["notes"] = " | ".join(x for x in (f"A: {ra[rid].get('notes', '')}".strip(),
                                              f"B: {rb[rid].get('notes', '')}".strip()) if len(x) > 3)
        ref.append(row)
    write_csv(REF, ref, REF_COLS)
    return ref


def agreement_report(done, ra, rb, cmp, open_cells):
    lines = ["# Agreement between the two labellers, before discussion", "",
             f"{len(done)} records labelled by both (stop-at-first-false applied; a criterion is "
             "compared only where both coders assessed it).", "",
             "| criterion | n | raw agreement | kappa | PABAK |", "|---|---|---|---|---|"]
    for c in ALL_CRITERIA:
        pairs = [(tri(ra[rid][c]), tri(rb[rid][c])) for rid in done
                 if c in criteria_for(ra[rid]) and tri(ra[rid][c]) and tri(rb[rid][c])]
        if not pairs:
            continue
        xa, xb = [p[0] for p in pairs], [p[1] for p in pairs]
        po = sum(x == y for x, y in pairs) / len(pairs)
        lines.append(f"| {c} | {len(pairs)} | {po:.2f} | {kappa(xa, xb):.2f} | {pabak(po):.2f} |")
    raw = DIR / "labels_long_raw.csv"
    if raw.exists():                           # before the stop rule: every cell both coders filled
        lab = {}
        for r in read_csv(raw):
            lab[(r["labeler"], r["record_id"])] = r
        lines += ["", "Raw labels, before the stop rule (every cell both coders filled, including "
                  "criteria after a false):", "",
                  "| criterion | n | raw agreement | kappa | PABAK |", "|---|---|---|---|---|"]
        for c in ALL_CRITERIA:
            pairs = []
            for rid in done:
                xa, xb = lab.get((ra[rid].get("labeler"), rid)), lab.get((rb[rid].get("labeler"), rid))
                if xa and xb and c in criteria_for(ra[rid]) and tri(xa.get(c)) and tri(xb.get(c)):
                    pairs.append((tri(xa[c]), tri(xb[c])))
            if pairs:
                po = sum(x == y for x, y in pairs) / len(pairs)
                lines.append(f"| {c} | {len(pairs)} | {po:.2f} | "
                             f"{kappa([p[0] for p in pairs], [p[1] for p in pairs]):.2f} | {pabak(po):.2f} |")
    t1 = [rid for rid in done if "T1" in row_tiers(ra[rid])]
    if t1:
        n_same = sum(parse_n(ra[rid].get("t1_n")) == parse_n(rb[rid].get("t1_n")) for rid in t1)
        lines.append(f"| t1_n (exact match) | {len(t1)} | {n_same / len(t1):.2f} | - | - |")
    lines += ["", "## Per tier (each labeller's own sheet through the decision rule)", "",
              "| tier | n | verdict agreement (include / exclude / full text) | kappa excluded vs not "
              "| A: include / full text / exclude | B: include / full text / exclude |",
              "|---|---|---|---|---|---|"]
    for t in TIERS:
        ids_t = [rid for rid in done if t in cmp[rid]["tiers"]]
        if not ids_t:
            continue
        va = [cmp[rid]["verdicts_A"][t] for rid in ids_t]
        vb = [cmp[rid]["verdicts_B"][t] for rid in ids_t]
        same = sum(x == y for x, y in zip(va, vb)) / len(ids_t)
        k = kappa([v == "exclude" for v in va], [v == "exclude" for v in vb], classes=(True, False))
        ca, cb = Counter(va), Counter(vb)
        lines.append(f"| {t} | {len(ids_t)} | {same:.2f} | {k:.2f} | "
                     f"{ca['include']} / {ca['full_text']} / {ca['exclude']} | "
                     f"{cb['include']} / {cb['full_text']} / {cb['exclude']} |")
    ea = [all(v == "exclude" for v in cmp[rid]["verdicts_A"].values()) for rid in done]
    eb = [all(v == "exclude" for v in cmp[rid]["verdicts_B"].values()) for rid in done]
    lines += ["", f"Record excluded from the review: agreement {sum(x == y for x, y in zip(ea, eb)) / len(done):.2f}, "
              f"kappa {kappa(ea, eb, classes=(True, False)):.2f}.", "",
              "## Queue", "", "| category | records |", "|---|---|"]
    for cat, n in Counter(cmp[rid]["category"] for rid in done).most_common():
        lines.append(f"| {cat} | {n} |")
    asg_file = DIR / "labels_assignment.csv"
    if asg_file.exists():                      # three coders in rotating pairs: per coder, per pair
        coder_of = {}
        for r in read_csv(asg_file):
            coder_of[("A", r["record_id"])], coder_of[("B", r["record_id"])] = r["coder_a"], r["coder_b"]
        lines += ["", "## Per coder (own labels through the decision rule; A/B above are assignment "
                  "sides and mix the coders)", "",
                  "| coder | tier | records | include / full text / exclude |", "|---|---|---|---|"]
        per = {}
        for rid in done:
            for side, v in (("A", cmp[rid]["verdicts_A"]), ("B", cmp[rid]["verdicts_B"])):
                for t, verdict in v.items():
                    per.setdefault((coder_of.get((side, rid), side), t), Counter())[verdict] += 1
        for (coder, t), c in sorted(per.items()):
            lines.append(f"| {coder} | {t} | {sum(c.values())} | {c['include']} / {c['full_text']} / {c['exclude']} |")
        pair_of = {r["record_id"]: tuple(sorted((r["coder_a"], r["coder_b"]))) for r in read_csv(asg_file)}
        lines += ["", "## Per coder pair", "",
                  "| pair | records | cell agreement | verdict agreement (all tiers) | records in queue |",
                  "|---|---|---|---|---|"]
        for pair in sorted({pair_of[rid] for rid in done if rid in pair_of}):
            ids_p = [rid for rid in done if pair_of.get(rid) == pair]
            cells = [(tri(ra[rid][c]), tri(rb[rid][c])) for rid in ids_p for c in criteria_for(ra[rid])
                     if tri(ra[rid][c]) and tri(rb[rid][c])]
            po = sum(x == y for x, y in cells) / len(cells) if cells else float("nan")
            vs = [(cmp[rid]["verdicts_A"][t], cmp[rid]["verdicts_B"][t]) for rid in ids_p
                  for t in cmp[rid]["tiers"]]
            pv = sum(x == y for x, y in vs) / len(vs) if vs else float("nan")
            q = sum(cmp[rid]["category"] in ("verdict", "reason") for rid in ids_p)
            lines.append(f"| {' + '.join(pair)} | {len(ids_p)} | {po:.2f} | {pv:.2f} | {q} |")
    lines += ["", f"Open disagreements: {len(open_cells)} cells."]
    return lines


def main() -> int:
    ap = argparse.ArgumentParser(description=__doc__,
                                 formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--mock-fill", action="store_true")
    ap.add_argument("--dir", help="directory holding the sheets (default: the screening dir)")
    ap.add_argument("--a", default="labels_A.csv")
    ap.add_argument("--b", default="labels_B.csv")
    a = ap.parse_args()
    global DIR, A, B, DIS, QUEUE, REF, REPORT
    if a.dir:
        DIR = Path(a.dir)
    A, B = DIR / a.a, DIR / a.b
    DIS, QUEUE, REF = DIR / "labels_disagreements.csv", DIR / "adjudication_queue.csv", DIR / "labels_reference.csv"
    REPORT = DIR / "reports" / "human_agreement.md"
    if a.mock_fill:
        mock_fill()

    rows_a, rows_b = read_csv(A), read_csv(B)
    errors = validate(rows_a, A.name) + validate(rows_b, B.name)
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
    cmp = {rid: compare(ra[rid], rb[rid]) for rid in done}

    # disagreeing cells, keeping anything already agreed
    prior = {(r["record_id"], r["criterion"]): r.get("agreed", "") for r in read_csv(DIS)} \
        if DIS.exists() else {}
    dis = []
    for rid in done:
        cells = cmp[rid]["cells"] + (["t1_n"] if cmp[rid]["n_diff"] else [])
        for c in cells:
            dis.append({"record_id": rid, "criterion": c, "A": norm_cell(c, ra[rid].get(c)),
                        "B": norm_cell(c, rb[rid].get(c)), "agreed": prior.get((rid, c), ""),
                        "title": ra[rid].get("title"), "link": ra[rid].get("link"),
                        "notes_A": ra[rid].get("notes", ""), "notes_B": rb[rid].get("notes", "")})
    write_csv(DIS, dis, DIS_COLS)
    queue = [{"record_id": rid, "category": cmp[rid]["category"], "tiers": "|".join(cmp[rid]["tiers"]),
              "cells": "|".join(cmp[rid]["cells"]), "t1_n_differs": int(cmp[rid]["n_diff"]),
              "flagged": int(cmp[rid]["flagged"]),
              "verdicts_A": " ".join(f"{t}:{v}" for t, v in cmp[rid]["verdicts_A"].items()),
              "verdicts_B": " ".join(f"{t}:{v}" for t, v in cmp[rid]["verdicts_B"].items()),
              "title": ra[rid].get("title")} for rid in done]
    order = {"verdict": 0, "reason": 1, "recorded": 2, "flagged": 3, "agreed": 4}
    queue.sort(key=lambda q: (order[q["category"]], q["tiers"], q["record_id"]))
    write_csv(QUEUE, queue, ["record_id", "category", "tiers", "cells", "t1_n_differs", "flagged",
                             "verdicts_A", "verdicts_B", "title"])
    open_cells = [d for d in dis if not (d["agreed"] or "").strip()]
    cats = Counter(q["category"] for q in queue)
    print(f"{len(dis)} disagreeing cells over {len({d['record_id'] for d in dis})} records; "
          f"{len(open_cells)} still to agree -> {DIS.name}; queue {dict(cats)} -> {QUEUE.name}")

    # reference labels
    if open_cells and a.mock_fill:
        for d in dis:
            d["agreed"] = d["A"]
        write_csv(DIS, dis, DIS_COLS)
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
        ref = write_reference(done, ra, rb, agreed)
        print(f"reference labels for {len(ref)} records -> {REF.name}")
    elif REF.exists():
        print(f"{REF.name} exists from an earlier collect; not rewritten (adjudicate_ui.py --collect "
              "rewrites it from the adjudication export)")

    lines = agreement_report(done, ra, rb, cmp, open_cells)
    REPORT.parent.mkdir(parents=True, exist_ok=True)
    REPORT.write_text("\n".join(lines) + "\n")
    print(f"agreement report -> {REPORT}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
