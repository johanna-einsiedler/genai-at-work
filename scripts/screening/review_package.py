#!/usr/bin/env python3
"""The manual full-text review of the papers left after the sample-size cutoff: blind import files for Metalens.

    python3 -m scripts.screening.review_package [--cutoff 200] [--parts 3] [--out screening/fulltext/T1/metalens/review]

Takes every scored T1 paper whose judge-recorded sample size is at or above the cutoff or unknown, minus the
calibration papers with a settled gold verdict, and writes one import file per paper in the screening preset's
shape with the four criteria EMPTY (the coder calls first; the preset's review layout is blind and lists the
model's quotes without sides), the model's quotes as evidence, the sample-size quote, and why the judge flagged
the paper, if it did. Also checklist.csv (the ids with the judge's score for the record, not for the coder) and
seed_manifest.skeleton.json (accounts without passwords, the ids split into parts; the user fills and seeds
with Metalens's seed_accounts.py). The folder is gitignored: it holds PDFs and, once filled, passwords.
"""
import argparse
import csv
import json
import shutil
import sys
from pathlib import Path

if __package__ in (None, ""):
    sys.path.insert(0, str(Path(__file__).resolve().parents[2]))
    __package__ = "scripts.screening"

from ..paths import PDF_DIR, ROOT  # noqa: E402

T1 = ROOT / "screening" / "fulltext" / "T1"
CRITS = ["t1_ai_treatment", "t1_work_outcome", "t1_per_person_team", "t1_design"]


def main() -> int:
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--cutoff", type=int, default=200)
    ap.add_argument("--parts", type=int, default=3)
    ap.add_argument("--out", default=str(T1 / "metalens" / "review"))
    a = ap.parse_args()
    out = Path(a.out); (out / "papers").mkdir(parents=True, exist_ok=True)
    pool = {}
    for l in (ROOT / "data" / "abstracts" / "pool.jsonl").open():
        d = json.loads(l); pool[d["record_id"]] = d
    gold = {r["record_id"]: r for r in csv.DictReader((T1 / "calibration_gold.csv").open())}
    rows = [json.loads(l) for l in (T1 / "fulltext_scores.jsonl").open() if l.strip()]
    # the unit pass (scripts/screening/n_unit.py): where the judge's number counts roles, teams or observations,
    # the people count it found replaces it, or unknown when it found none
    units = {}
    if (T1 / "n_unit.csv").exists():
        units = {r["record_id"]: r for r in csv.DictReader((T1 / "n_unit.csv").open())}
    chosen, skipped_gold, replaced = [], 0, 0
    for r in rows:
        if r.get("status") != "done":
            continue
        n = r.get("t1_n")
        u = units.get(r["record_id"])
        if u and u.get("is_people") == "0":
            try:
                n = int(float(u.get("people_n") or -1))
            except ValueError:
                n = -1
            replaced += 1
        sizeable = not isinstance(n, (int, float)) or n < 0 or n >= a.cutoff
        if not sizeable:
            continue
        if gold.get(r["record_id"], {}).get("verdict") in ("include", "exclude"):
            skipped_gold += 1
            continue
        chosen.append(r)
    chosen.sort(key=lambda r: r["record_id"])
    for r in chosen:
        rid = r["record_id"]; p = pool.get(rid, {})
        ev = []
        for q in r.get("quotes") or []:
            ev.append({"snippet": q["quote"], "page": q.get("page") or 1, "source": q["side"], "field": f"screening[0].{q['criterion']}"})
        if r.get("t1_n_quote"):
            ev.append({"snippet": r["t1_n_quote"], "page": r.get("t1_n_page") or 1, "source": "sample size", "field": "screening[0].t1_n"})
        doc = {"paper_metadata": {"title": p.get("title") or r.get("title", ""), "doi": p.get("doi"), "year": p.get("year") or (p.get("date") or "")[:4] or None,
                                  "authors": p.get("authors") if isinstance(p.get("authors"), list) else [], "journal": p.get("venue")},
               "screening": [{**{c: None for c in CRITS}, **{f"{c}_overturn": "none" for c in CRITS}, "t1_n": None, "ft_score": "",
                              "flagged_because": r.get("human_review_why") or "", "review_notes": None, "confidence": {}}],
               "evidence": ev, "source_pdf": f"{rid}.pdf"}
        (out / "papers" / f"{rid}.json").write_text(json.dumps(doc, indent=1, ensure_ascii=False), encoding="utf-8")
        src = PDF_DIR / f"{rid}.pdf"
        if src.exists() and not (out / "papers" / f"{rid}.pdf").exists():
            shutil.copyfile(src, out / "papers" / f"{rid}.pdf")
    with (out / "checklist.csv").open("w", newline="") as f:
        w = csv.writer(f); w.writerow(["record_id", "title", "judge_score", "judge_n", "flagged", "part"])
        for i, r in enumerate(chosen):
            w.writerow([r["record_id"], (pool.get(r["record_id"], {}).get("title") or "")[:120], r.get("score"), r.get("t1_n"), r.get("human_review_why") or "", i % a.parts + 1])
    parts = [[r["record_id"] for i, r in enumerate(chosen) if i % a.parts == k] for k in range(a.parts)]
    manifest = {"base": "https://metalens.tech", "preset": "../../metalens_preset/genai-work-fulltext-t1.json", "papers": "papers",
                "produced_by": "gemini-3.1-pro-preview · full-text screening t1v2 (quotes only; the calls are the coder's)",
                "accounts": [{"email": f"coder{k + 1}@FILL.IN", "password": "FILL IN", "dataset": f"T1 full-text review, part {k + 1} of {a.parts}", "papers": ids} for k, ids in enumerate(parts)]}
    (out / "seed_manifest.skeleton.json").write_text(json.dumps(manifest, indent=1), encoding="utf-8")
    (out / "README.md").write_text(f"""# T1 full-text review (manual), cutoff {a.cutoff}

{len(chosen)} papers: every scored paper with a judge-recorded sample size at or above {a.cutoff} or unknown, minus the
{skipped_gold} calibration papers with a settled gold verdict. The import files leave the four criteria empty (blind: the
coder calls first); the model's quotes are shown without sides; the sample size is empty, with the judge's quote as evidence.

Seed: fill the accounts in seed_manifest.skeleton.json (passwords never in git), then from the Metalens checkout
    .venv/bin/python scripts/seed_accounts.py <this folder>/seed_manifest.skeleton.json --dry-run
Parts are round-robin over the ids; move ids between accounts as needed.
""", encoding="utf-8")
    print(f"{len(chosen)} papers -> {out.relative_to(ROOT)}/papers (skipped {skipped_gold} with a settled gold; {replaced} sizes replaced by the unit pass); {a.parts} parts of {[len(x) for x in parts]}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
