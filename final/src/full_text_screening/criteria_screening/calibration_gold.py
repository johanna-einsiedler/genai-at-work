"""The gold standard of the T1 full-text calibration, and the coders and the model scored against it.

    python3 -m scripts.screening.calibration_gold              # the newest adjudication export under screening/fulltext/T1/
    python3 -m scripts.screening.calibration_gold --export FILE

The gold label of a cell is, in this order: the authors' decision (calibration_decisions.csv, now
including the cells the authors set on the adjudication dataset), else the coders' consensus (the
prefill of calibration_adjudication.csv: two coders agreeing, or one coder where only one coded).
A paper's gold verdict is exclude when any criterion is false, include when all four are true, open
otherwise; the size threshold (100 people, R3/R5) is applied to the gold n afterwards.

Reads screening/fulltext/T1/{calibration-adjudication-v*-coder1-*.json, calibration_adjudication.csv,
calibration_decisions.csv, calibration_labels.csv, calibration_T1.csv, fulltext_scores.jsonl}.
Writes calibration_gold.csv (one row per paper: the gold cells with their source, n, verdict, the
authors' note), calibration_gold.md (agreement and kappa of every coder and of the model against the
gold, then the cells that differ, with the authors' note) and appends the cells the authors filled
or changed on verified adjudication records to calibration_decisions.csv (by JE, dated from the export;
a cell left as the form showed it is the consensus confirmed and not written; a cell already decided
the same way is skipped; one decided the other way earlier is appended too, so the later decision
wins at read time, and reported as a reversal).
"""
import argparse
import csv
import json
import sys
from collections import Counter
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(ROOT))
from scripts.screening.calibration_collect import CRITS, DECISIONS, FULL, kappa, model_calls, paper_label   # noqa: E402

PAPERS = FULL / "metalens" / "adjudication" / "papers"
OUT_CSV = FULL / "calibration_gold.csv"
OUT_MD = FULL / "calibration_gold.md"
SHORT = {"t1_ai_treatment": "AI treatment", "t1_work_outcome": "work outcome", "t1_per_person_team": "per person", "t1_design": "design", "t1_n": "n"}
THRESHOLD = 100
BY = "JE"


def newest_export():
    files = sorted(FULL.glob("calibration-adjudication-v*-coder1-*.json"), key=lambda p: p.stat().st_mtime)
    return files[-1] if files else None


def read_export(path):
    """{record_id: {values, status, notes}} and the export's last-change date."""
    d = json.loads(path.read_text(encoding="utf-8"))
    out = {}
    for p in d.get("papers") or []:
        rid = Path(p.get("filename") or "").stem
        rec = (p.get("records") or [{}])[0]
        v = rec.get("values") or {}
        out[rid] = {"status": rec.get("verification_status") or "", "notes": (v.get("review_notes") or "").strip(),
                    "values": {c: (v.get(c) or "") for c in CRITS} | {"t1_n": v.get("t1_n")}}
    day = ((d.get("stats") or {}).get("last_change") or d.get("updated_at") or "")[:10]
    return out, day, d.get("title") or path.name


def load_decisions():
    rows = list(csv.DictReader(DECISIONS.open(encoding="utf-8"))) if DECISIONS.exists() else []
    return rows, {(r["record_id"], r["criterion"]): r for r in rows}        # the last row per cell wins, as in calibration_review


def prefill(rid):
    """The cells the adjudication form showed (metalens/adjudication/papers/<rid>.json): the decisions and the coders' consensus."""
    f = PAPERS / f"{rid}.json"
    if not f.exists():
        return {}
    v = (json.loads(f.read_text(encoding="utf-8")).get("screening") or [{}])[0]
    return {c: (v.get(c) or "") for c in CRITS} | {"t1_n": v.get("t1_n")}


def fold_export(export, day, title, rows, decided):
    """A cell the authors filled or changed on a verified adjudication record becomes a decision; a cell
    left as the form showed it is the consensus confirmed, not a new decision. Returns the new rows and the reversals."""
    new, reversals = [], []
    for rid, e in sorted(export.items()):
        if e["status"] != "verified":
            continue
        shown = prefill(rid)
        for crit, val in e["values"].items():
            if val in (None, ""):
                continue
            val = str(val)
            old = decided.get((rid, crit))
            if old and (str(old["value"]) == val or old["decided_at"] >= day):     # decided since the export: the ledger wins
                continue
            if shown and str(shown.get(crit) if shown.get(crit) not in (None, "") else "") == val:
                continue
            note = e["notes"] or f"set on the adjudication dataset ({title})"
            if old:
                reversals.append((rid, crit, old["value"], val, old["decided_at"], old["note"]))
                note += f"; reverses the decision of {old['decided_at']} ({old['value']})"
            row = {"record_id": rid, "criterion": crit, "value": val, "by": BY, "decided_at": day, "note": note}
            new.append(row)
            decided[(rid, crit)] = row
    return new, reversals


def gold_rows(base, decided, export, day):
    out = {}
    for rid, b in base.items():
        g = {"record_id": rid, "title": b["title"], "coders": b["coders"], "adjudicated": int(rid in export),
             "note": (export.get(rid) or {}).get("notes", "")}
        e = export.get(rid) or {}
        verified = e.get("status") == "verified"
        for crit in CRITS:
            d = decided.get((rid, crit))
            e_val = e["values"].get(crit) if verified else ""
            if d and d["value"] in ("true", "false") and (not e_val or d["decided_at"] >= day):   # a decision since the export wins
                g[crit], g[f"{crit}_source"] = d["value"], "decided"
                if d.get("note"):
                    g["note"] = d["note"]
            elif e_val:
                g[crit], g[f"{crit}_source"] = e_val, "adjudicated"
            elif d and d["value"] == "open":
                g[crit], g[f"{crit}_source"] = "", "open"
            elif b[crit]:
                g[crit] = b[crit]
                g[f"{crit}_source"] = "consensus" if b[f"{crit}_level"] == "high" else "one coder"
            else:
                g[crit], g[f"{crit}_source"] = "", ""
        dn = decided.get((rid, "t1_n"))
        n = dn["value"] if dn and (not verified or e["values"].get("t1_n") is None or dn["decided_at"] >= day) else e["values"]["t1_n"] if verified and e["values"].get("t1_n") is not None else b["t1_n"]
        g["t1_n"] = int(n) if str(n).lstrip("-").isdigit() else ""
        g["verdict"] = paper_label({c: g[c] for c in CRITS}).replace("unclear", "open")
        g["t1"] = ("yes" if g["t1_n"] != "" and g["t1_n"] >= THRESHOLD else "n unknown" if g["t1_n"] == "" else "no: n under the threshold") if g["verdict"] == "include" else g["verdict"]
        out[rid] = g
    return out


def score(name, labels, gold, notes):
    """Agreement and kappa per criterion and on the verdict; the differing cells."""
    lines, diffs = [], []
    per = {}
    for crit in CRITS + ["verdict"]:
        a, b = [], []
        for rid, lab in labels.items():
            g = gold.get(rid)
            if not g:
                continue
            x, y = lab.get(crit) or "", g.get(crit) or ""
            if crit == "verdict":
                x, y = (x if x in ("include", "exclude") else ""), (y if y in ("include", "exclude") else "")
            if x and y:
                a.append(x)
                b.append(y)
                if x != y:
                    diffs.append((rid, crit, x, y))
        per[crit] = (len(a), sum(p == q for p, q in zip(a, b)) / len(a) if a else float("nan"), kappa(a, b))
    return per, diffs


def main() -> int:
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--export", help="the adjudication export (default: the newest under screening/fulltext/T1/)")
    ap.add_argument("--no-write-decisions", action="store_true", help="do not append the adjudicated cells to calibration_decisions.csv")
    a = ap.parse_args()
    path = Path(a.export) if a.export else newest_export()
    if not path or not path.exists():
        print("no adjudication export found", file=sys.stderr)
        return 1
    export, day, title = read_export(path)
    base = {r["record_id"]: r for r in csv.DictReader((FULL / "calibration_adjudication.csv").open(encoding="utf-8"))}
    rows, decided = load_decisions()
    new, reversals = fold_export(export, day, title, rows, decided)
    if new and not a.no_write_decisions:
        with DECISIONS.open("a", newline="", encoding="utf-8") as f:
            w = csv.DictWriter(f, fieldnames=["record_id", "criterion", "value", "by", "decided_at", "note"])
            w.writerows(new)
    gold = gold_rows(base, decided, export, day)
    cols = ["record_id", "title", "coders", "adjudicated", "verdict", "t1", "t1_n"] + [x for c in CRITS for x in (c, f"{c}_source")] + ["note"]
    with OUT_CSV.open("w", newline="", encoding="utf-8") as f:
        w = csv.DictWriter(f, fieldnames=cols)
        w.writeheader()
        w.writerows(gold[r] for r in sorted(gold))

    # the coders (every paper they labelled to a verdict) and the model (the judge's calls) against the gold
    labels = {}
    for r in csv.DictReader((FULL / "calibration_labels.csv").open(encoding="utf-8")):
        if r["label"] in ("include", "exclude") and r["record_id"] in gold:
            labels.setdefault(r["coder"], {})[r["record_id"]] = {c: r[c] for c in CRITS} | {"verdict": r["label"]}
    model = {rid: m | {"verdict": paper_label(m)} for rid, m in model_calls().items() if rid in gold}
    notes = {rid: g["note"] for rid, g in gold.items()}
    verdicts = Counter(g["verdict"] for g in gold.values())
    t1 = Counter(g["t1"] for g in gold.values())
    md = [f"# The calibration gold standard ({day})", "",
          f"{len(gold)} papers: verdicts {dict(verdicts)}; T1 after the size threshold {dict(t1)}. "
          f"Sources of the cells: {dict(Counter(g[f'{c}_source'] for g in gold.values() for c in CRITS if g[f'{c}_source']))}. "
          f"Adjudicated by the authors: {len(export)} ({sum(1 for e in export.values() if e['status'] == 'verified')} verified).", ""]
    if new:
        md.append(f"Decisions appended from the adjudication export: {len(new)} cells on {len({r['record_id'] for r in new})} papers.")
    if reversals:
        md.append("")
        md.append("**Reversed decisions** (the adjudication differs from an earlier decision; the later one wins):")
        for rid, crit, old, val, when, note in reversals:
            md.append(f"- {rid} {base[rid]['title'][:70]} — {SHORT[crit]}: {old} ({when}: {note}) -> {val}")
    open_ = [g for g in gold.values() if g["verdict"] == "open"]
    if open_:
        md.append("")
        md.append(f"**Open** ({len(open_)}): no verdict yet, a criterion neither decided nor labelled by a coder (still to be labelled, or left open):")
        for g in sorted(open_, key=lambda g: g["record_id"]):
            md.append(f"- {g['record_id']} {g['title'][:70]} ({g['coders']}): " + ", ".join(f"{SHORT[c]} {g[c] or '–'}" for c in CRITS))
    unverified = [rid for rid, e in export.items() if e["status"] != "verified"]
    if unverified:
        md.append("")
        md.append("Adjudication records not verified (their cells are not taken as decisions): " + ", ".join(f"{rid} {base[rid]['title'][:60]}" for rid in unverified))
    md += ["", "## Agreement with the gold", "", "Per criterion only the cells both sides set; the verdict include/exclude only where both are settled. "
           "coder1's cells on decided papers were replaced by the decisions at read time (calibration_collect), so coder1's numbers are the authors' own. "
           "The model's calls are the judge's probabilities at 0.5, made under the criteria text of the pool run.", "",
           "| who | papers | " + " | ".join(SHORT[c] for c in CRITS) + " | verdict |", "|---|---|" + "---|" * (len(CRITS) + 1)]
    all_diffs = {}
    for name, labs in list(sorted(labels.items())) + [("model", model)]:
        per, diffs = score(name, labs, gold, notes)
        all_diffs[name] = diffs
        md.append(f"| {name} | {len(labs)} | " + " | ".join(f"{per[c][1]:.2f} (κ {per[c][2]:.2f}, n {per[c][0]})" for c in CRITS + ["verdict"]) + " |")
        print(f"{name:<7} papers {len(labs):>3}  " + "  ".join(f"{SHORT.get(c, c)} {per[c][1]:.2f}/κ{per[c][2]:.2f}" for c in CRITS + ["verdict"]))
    for name, diffs in all_diffs.items():
        md += ["", f"## {name}: cells that differ from the gold ({len(diffs)})", ""]
        for rid, crit, x, y in sorted(diffs, key=lambda d: (d[1], d[0])):
            src = gold[rid].get(f"{crit}_source", "")
            note = notes.get(rid) or ""
            md.append(f"- {rid} {base[rid]['title'][:70]} — {SHORT.get(crit, crit)}: {name} {x}, gold {y}" + (f" ({src})" if src else "") + (f" — {note}" if note else ""))
    OUT_MD.write_text("\n".join(md) + "\n", encoding="utf-8")
    print(f"{len(gold)} papers -> {OUT_CSV.relative_to(ROOT)}; verdicts {dict(verdicts)}; T1 {dict(t1)}; "
          f"{len(new)} decisions appended{' (not written)' if a.no_write_decisions else ''}, {len(reversals)} reversals; {OUT_MD.relative_to(ROOT)}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
