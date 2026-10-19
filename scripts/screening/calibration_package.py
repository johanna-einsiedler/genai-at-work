#!/usr/bin/env python3
"""Package the full-text calibration round for Metalens: one folder and one zip per coder.

    python3 -m scripts.screening.calibration_package

Each coder gets, under search/fulltext/metalens/calibration/<coder>/: papers/ (the import
file and the PDF of every calibration paper the coder labels, primary or second), the preset
genai-work-fulltext-t1.json, checklist.csv (their papers in labelling order) and README.md
(set-up, what to do per paper, how to save). Run after fulltext_metalens.py; it refuses if
a calibration paper has no import file yet.
"""
import csv
import shutil
import sys
import zipfile
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
IMPORT = ROOT / "search" / "fulltext" / "metalens" / "import"
BASE = ROOT / "search" / "fulltext" / "metalens" / "calibration"
PRESET = ROOT / "search" / "screening" / "metalens_preset" / "genai-work-fulltext-t1.json"
CODERS = ("coder1", "coder2", "coder3")

GUIDE = """# Full-text calibration: {coder}

You review {n} papers: {n_primary} as primary coder and {n_second} as second coder. A second coder labels
on their own; nobody sees another coder's labels. Everything for Metalens is in this folder.

## Set up (once)

1. Start Metalens locally with a data folder of your own, for example
   `maseminer --brand metalens --data-dir ~/metalens-calibration`.
2. Copy `genai-work-fulltext-t1.json` (in this folder) into `<data folder>/presets/`
   (the folder exists after the first start) and reload the page.
3. Open the Import page and drop in every `.json` and `.pdf` file from `papers/`. They pair
   by file name. Create a new dataset named **calibration {coder}**, choose
   **"GenAI at work — Work experiments full-text review"** under *Review as*, tick the access
   box, and import.

## For each paper

Work in the order of `checklist.csv` (the `order` column). Each paper opens with the
model's reading prefilled:

- the four criteria (AI as the treatment; a work outcome; measured per person, team or firm;
  an experimental or quasi-experimental design), each set to the model's call;
- for each criterion, the passages the model quoted for and against it, highlighted in the
  PDF (*supporting* / *questioning*); the confidence note shows the model's probabilities and
  its reason, and lists any quote that could not be found in the PDF;
- the sample size with its quote, and, for some papers, why the paper was flagged.

Then:

1. **Set every criterion to your own judgement from the paper**: true, false, or unclear
   only if the paper really does not settle it. A paper is included when all four are true.
2. **Look for missing evidence.** When the model says a criterion is not met, check the
   methods and design sections yourself: the passage it quotes for "not met" shows what the
   paper does instead, but the model may have missed the deciding passage.
3. **When you change a call**, set *why changed* for that criterion:
   `evidence_missing` (the paper has the deciding passage but the model did not quote it) or
   `quote_unsupported` (a quoted passage does not support the model's call).
4. Correct the sample size if it is wrong; add anything worth recording under *Reviewer notes*.
5. **Press ✓ verify** (or `v`) when the paper is done. Only verified papers count as reviewed.

## Saving your work

At the end of every session, open the dataset page and press **Export JSON**. Send the file,
or put it in `search/fulltext/metalens/exports/`. Keep *{coder}* in the dataset title so the
labels are attributed to you; a later export replaces an earlier one.
"""


def main() -> int:
    rows = [r for r in csv.DictReader((ROOT / "search" / "fulltext" / "calibration_T1.csv").open())
            if r["role"] == "sample"]
    missing = [r["record_id"] for r in rows if not (IMPORT / f"{r['record_id']}.json").exists()]
    if missing:
        print(f"no import file yet for {len(missing)} calibration papers (run fulltext_judge and fulltext_metalens): "
              f"{missing[:5]}", file=sys.stderr)
        return 1
    for c in CODERS:
        d = BASE / c
        if d.exists():
            shutil.rmtree(d)
        (d / "papers").mkdir(parents=True)
        mine = sorted([r for r in rows if c in (r["primary"], r["second"])], key=lambda r: int(r["order"]))
        with (d / "checklist.csv").open("w", newline="") as fh:
            w = csv.writer(fh)
            w.writerow(["order", "record_id", "role", "title", "link"])
            for r in mine:
                for ext in ("json", "pdf"):
                    shutil.copyfile(IMPORT / f"{r['record_id']}.{ext}", d / "papers" / f"{r['record_id']}.{ext}")
                w.writerow([r["order"], r["record_id"], "primary" if r["primary"] == c else "second",
                            r["title"], r["link"]])
        shutil.copyfile(PRESET, d / PRESET.name)
        n_p = sum(r["primary"] == c for r in mine)
        (d / "README.md").write_text(GUIDE.format(coder=c, n=len(mine), n_primary=n_p, n_second=len(mine) - n_p))
        z = BASE / f"calibration_{c}.zip"
        with zipfile.ZipFile(z, "w", zipfile.ZIP_DEFLATED) as zf:
            for f in sorted(d.rglob("*")):
                if f.is_file():
                    zf.write(f, f.relative_to(BASE))
        print(f"{c}: {len(mine)} papers ({n_p} primary, {len(mine) - n_p} second) -> {z.relative_to(ROOT)} "
              f"({z.stat().st_size // 1_000_000} MB)")
    (ROOT / "search" / "fulltext" / "metalens" / "exports").mkdir(parents=True, exist_ok=True)
    return 0


if __name__ == "__main__":
    sys.exit(main())
