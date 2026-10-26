#!/usr/bin/env python3
"""Export full-text screening results for review in Metalens.

    python3 -m scripts.screening.metalens_export [--ids screening/fulltext/T1/validation_sample.csv] [--schema metalens.json]

Metalens (the authors' review interface) shows a paper's PDF next to the model's
answers with the quoted evidence highlighted. Its input schema has not been
supplied yet, so `to_metalens()` emits our native shape and marks the export
"schema": "pending". Once the schema arrives, map the native fields in that one
function and pass --schema to validate every file against it.

Native shape, per paper (screening/fulltext/T1/metalens/<rid>.json):
  record_id, title, pdf_path, tiers, verdicts, evidence[] (tier, criterion, answer,
  uncertainty, quote, page, quote_found), t1_n {value, quote, page}, participants,
  rationale.
"""

import argparse
import json
import sys
from pathlib import Path

if __package__ in (None, ""):
    sys.path.insert(0, str(Path(__file__).resolve().parents[2]))
    __package__ = "scripts.screening"

from .common import read_csv, read_jsonl  # noqa: E402
from .fulltext_screen import FULL  # noqa: E402

ROOT = Path(__file__).resolve().parents[2]
OUT = FULL / "metalens"


def to_metalens(decision, quote_checks):
    """Map one paper's decision (fulltext_decisions.jsonl line) to Metalens's input.

    Placeholder until the schema is known: returns the native shape.
    """
    checks = {(c["criterion"]): c for c in quote_checks}
    evidence = []
    for crit, ev in sorted((decision.get("agg") or {}).items()):
        q = checks.get(crit, {})
        evidence.append({"tier": crit.split("_")[0].upper(), "criterion": crit, "answer": ev,
                         "uncertainty": q.get("uncertainty"), "quote": q.get("quote"),
                         "page": q.get("page"), "quote_found": bool(int(q.get("ok", 0) or 0))})
    return {"schema": "pending",
            "record_id": decision["record_id"], "title": decision.get("title"),
            "pdf_path": str(FULL / "pdf" / f"{decision['record_id']}.pdf"),
            "tiers": decision.get("tiers"), "verdicts": decision.get("verdicts"),
            "evidence": evidence, "t1_n": {"value": decision.get("t1_n")},
            "participants": decision.get("participants"), "rationale": decision.get("rationale")}


def main() -> int:
    ap = argparse.ArgumentParser(description=__doc__,
                                 formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--ids", default=str(FULL / "validation_sample.csv"),
                    help="CSV with a record_id column (default: the validation sample)")
    ap.add_argument("--schema", help="JSON schema from Metalens, to validate the export")
    a = ap.parse_args()
    decisions = {d["record_id"]: d for d in read_jsonl(FULL / "fulltext_decisions.jsonl")}
    want = [r["record_id"] for r in read_csv(a.ids)] if Path(a.ids).exists() else list(decisions)
    checks = {}
    for c in read_csv(FULL / "quote_checks.csv"):
        checks.setdefault(c["rid"], []).append(c)
    OUT.mkdir(parents=True, exist_ok=True)
    rows = []
    for rid in want:
        if rid not in decisions:
            continue
        doc = to_metalens(decisions[rid], checks.get(rid, []))
        (OUT / f"{rid}.json").write_text(json.dumps(doc, indent=1, ensure_ascii=False))
        rows.append(doc)
    with (OUT / "metalens_export.jsonl").open("w") as f:
        for d in rows:
            f.write(json.dumps(d, ensure_ascii=False) + "\n")
    if a.schema:
        try:
            import jsonschema
            schema = json.loads(Path(a.schema).read_text())
            for d in rows:
                jsonschema.validate(d, schema)
            print("all exports validate against the schema")
        except ImportError:
            print("jsonschema not installed; export not validated", file=sys.stderr)
    else:
        print("WARNING: Metalens schema pending; exported the native shape", file=sys.stderr)
    print(f"{len(rows)} papers -> {OUT}/")
    return 0


if __name__ == "__main__":
    sys.exit(main())
