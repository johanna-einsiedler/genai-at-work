#!/usr/bin/env python3
"""Metalens files for the human review of the T1 full-text screening.

    python3 -m scripts.screening.fulltext_metalens [--ids FILE]

Writes two things:

1. The preset `genai-work-fulltext-t1` (screening/abstract/metalens_preset/, format 2, version 5):
   one card per paper, drawn as one row per T1 criterion (Metalens's "criteria" review layout):
   the call (true / false) to make, and under it the verified quotes the model found for that
   criterion — unlabelled, in a fixed random order, each opening the passage in the PDF. Then
   the sample size and a notes field; the reason the paper was flagged folds under "More".
   The coding is BLIND: nothing of the model's reading reaches the reviewer — no prefilled
   call, no probability, no reasoning, no side on a quote. The model's calls, probabilities,
   reasons and quote sides stay in screening/fulltext/T1/fulltext_scores.jsonl, joined to the
   reviewed records by record id for the analysis. Install it as the other
   presets: copy the two files into Metalens's preset directory.

2. One import file per scored paper, paired with its PDF by file name, under
   screening/fulltext/T1/metalens/import/ (<record_id>.json + <record_id>.pdf). Drop the
   files on Metalens's Import page and choose the preset under "Review as". No
   criterion is prefilled (see above); each one's confidence
   is the judge's certainty (high when the probability is at least 0.9 or at most 0.1,
   medium at 0.7 / 0.3, low otherwise), with the probabilities, the extractor's reason
   and any quote that failed the check in the notes; every verified quote is an
   evidence item on its criterion, without its side.

The reviewer sets each criterion to their own judgement; Metalens keeps the model's
value in the edit history, so the dataset export plus the activity feed give the
human labels and which cells were overturned.
"""

import argparse
import json
import shutil
import sys
from pathlib import Path

if __package__ in (None, ""):
    sys.path.insert(0, str(Path(__file__).resolve().parents[2]))
    __package__ = "scripts.screening"

from ..textnorm import norm  # noqa: E402
from .common import SCREEN, load_pool  # noqa: E402
from .fulltext_judge import CRITS, FOUND, FULLTEXT, HAS_N, NAME, PROMPT_FILE, TIER, load_text, write_prompt_file  # noqa: E402
from .metalens_preset import HELP  # noqa: E402

ROOT = Path(__file__).resolve().parents[2]
PRESET_ID = f"genai-work-fulltext-{TIER.lower()}"      # the tier follows FULLTEXT_TIER (fulltext_judge)
from ..paths import PDF_DIR as PDF  # noqa: E402
PRESET_DIR = FULLTEXT / "metalens_preset"
IMPORT = FULLTEXT / "metalens" / "import"
TRI = ["true", "false"]          # no "unclear": a paper that does not report it does not meet it


def build_spec():
    fields = []
    for c in CRITS:
        label, help_ = HELP[c]
        fields.append({"name": c, "type": "enum", "required": False, "label": label,
                       "help": help_ + ". Not prefilled: decide from the paper and the quotes; the model's probability and reasoning appear once you have chosen. "
                               "When the paper does not report what the criterion needs, choose false and say so in "
                               "the notes.",
                       "options": TRI, "evidence": "value", "confidence": c})
    fields += ([
        {"name": "t1_n", "type": "integer", "label": "Analytic sample (n)",
         "help": "human participants in the main analysis; -1 when the paper does not state it",
         "evidence": "value", "confidence": "n"}] if HAS_N else []) + [
        {"name": "flagged_because", "type": "string", "label": "Flagged for review because",
         "help": "a quote the script could not find in the PDF text, or no convergence between reader and "
                 "judge; empty otherwise", "evidence": "none"},
        {"name": "review_notes", "type": "text", "label": "Reviewer notes", "help": "anything worth recording",
         "evidence": "none"},
    ]
    groups = [{"id": c, "label": HELP[c][0], "scope": "entry", "help": HELP[c][1]} for c in CRITS]
    if HAS_N:
        groups.append({"id": "n", "label": "Sample size", "scope": "entry",
                       "help": "the analytic number of human participants"})
    shown = (["t1_n"] if HAS_N else []) + ["review_notes"]
    return {
        "format": 2, "id": PRESET_ID, "version": 5,
        "meta": {
            "title": f"GenAI at work — {NAME} full-text review",
            "tagline": f"Check the model's reading of each paper against the four {NAME} criteria; every call "
                       "comes with the quoted passages for and against.",
            "description": f"Human review of the full-text screening ({NAME}) of the systematic review of generative "
                           "AI at work. The model's calls are prefilled; the reviewer sets each criterion to "
                           "their own judgement and records, when they change a call, whether the model "
                           "missed the deciding passage or quoted one that does not support its call. "
                           "Inclusion is derived in code: all four criteria true.",
            "mode": "extraction", "hidden": False, "brands": ["metalens"]},
        # inline: Metalens reads prompt.file only from its built-in presets folder, so a preset
        # installed in a data folder must carry its prompt text (the .prompt.md is kept for reading)
        "prompt": {"text": PROMPT_FILE.read_text(encoding="utf-8"), "params": {}},
        "paper": {"fields": []},
        "entries": {"key": "screening", "label": "Screening",
                    "help": f"exactly one per paper: the four {NAME} criteria judged from the full text",
                    "cardinality": "one", "title": f"{NAME} full-text screening", "evidence": "none",
                    "fields": fields, "children": []},
        "confidence": {"levels": ["high", "medium", "low"], "notes": True, "groups": groups},
        # the review draws one row per criterion (display.review, layout "criteria"): the call with the
        # judge's probability as a chip, then the reader's reasoning and the quotes for and against;
        # the tabs below are the fallback order and what the grid/CSV follow
        "display": {"review": {"layout": "criteria", "blind": True,   # no call is prefilled: the coder's calls are the review
                               "criteria": [{"call": c} for c in CRITS],
                               "quotes": "mixed",                  # the quotes alone, unlabelled, in a fixed random order
                               "fields": shown},
                    "tabs": [
            {"id": "criteria", "label": "Criteria",
             "fields": list(CRITS) + shown},
            {"id": "model", "label": "Model", "fields": ["flagged_because"]}],
            "entries": "cards", "grid_rows": "entries", "triage": "low_confidence_first", "paper_panel": "open"},
    }


def call(p):
    return "true" if p >= 0.5 else "false"


def level(p):
    c = max(p, 1 - p)
    return "high" if c >= 0.9 else "medium" if c >= 0.7 else "low"


def actual_page(quote, cited, pages):
    q = norm(quote)
    if q and q in pages.get(cited, ""):
        return cited
    for p, body in pages.items():
        if q and q in body:
            return p
    return cited


def import_file(r, e):
    _, pages = load_text(r["record_id"])
    evidence, seen = [], set()
    for q in r["quotes"]:
        if q["check"] not in FOUND:
            continue
        k = (q["criterion"], norm(q["quote"]))
        if k in seen:
            continue
        seen.add(k)
        evidence.append({"snippet": q["quote"].strip(), "page": actual_page(q["quote"], int(q["page"] or 0), pages),
                         "source": "quote", "field": f"screening[0].{q['criterion']}"})   # no side: the reviewer must not learn the model's reading
    conf = {}
    for c in CRITS:
        p, x = r["judge"][c], r["extractor"][c]
        failed = [q for q in r["quotes"] if q["criterion"] == c and q["check"] == "not_found"]
        note = ""                                   # no probability reaches a reviewer; the level alone orders the queue
        if failed:
            note = "Quote not found in the PDF text: " + " | ".join(
                f"\"{q['quote'][:200]}\" (p. {q['page']})" for q in failed)
        conf[c] = {"level": level(p), "notes": note}
    if HAS_N:
        n_ok = r["t1_n"] >= 0 and r["t1_n_check"] in FOUND
        conf["n"] = {"level": "high" if n_ok else "low",
                     "notes": "" if n_ok else ("not stated" if r["t1_n"] < 0 else "the quote for n was not found in the PDF text")}
        if r["t1_n"] >= 0 and r.get("t1_n_quote"):
            evidence.append({"snippet": r["t1_n_quote"].strip(),
                             "page": actual_page(r["t1_n_quote"], int(r.get("t1_n_page") or 0), pages),
                             "source": "sample size", "field": "screening[0].t1_n"})
    # blind coding: no call is prefilled — the coder decides from the paper and the quotes; the model's
    # call is recoverable from the judge's probability (met when p >= 0.5) and the confidence notes
    entry = {**{c: None for c in CRITS},
             **({"t1_n": r["t1_n"] if r["t1_n"] >= 0 else None} if HAS_N else {}),   # not stated: empty for the reviewer
             "flagged_because": r["human_review_why"],
             "review_notes": None, "confidence": conf}
    year = (e.get("date") or "")[:4]
    meta = {"title": e.get("title"), "doi": e.get("doi"), "year": int(year) if year.isdigit() else None,
            "authors": e.get("authors") or [], "journal": e.get("venue")}
    return {"paper_metadata": meta, "screening": [entry], "evidence": evidence,
            "source_pdf": f"{r['record_id']}.pdf"}


def main() -> int:
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--ids", help="only these record ids (a file)")
    a = ap.parse_args()
    PRESET_DIR.mkdir(parents=True, exist_ok=True)
    write_prompt_file()
    (PRESET_DIR / f"{PRESET_ID}.json").write_text(json.dumps(build_spec(), indent=2, ensure_ascii=False) + "\n")
    shutil.copyfile(PROMPT_FILE, PRESET_DIR / f"{PRESET_ID}.prompt.md")
    print(f"preset: {(PRESET_DIR / (PRESET_ID + '.json')).relative_to(ROOT)} and .prompt.md")
    want = {x.strip() for x in Path(a.ids).read_text().split()} if a.ids else None
    pool = load_pool()
    # only papers still kept by the abstract stage of the final pool
    kept = {json.loads(l)["record_id"] for l in (SCREEN / "decisions.jsonl").open()
            if json.loads(l).get("status") == "kept"}
    want = (want if want else kept) & set(pool)      # ids asked for explicitly are packaged whatever the abstract decision was
    IMPORT.mkdir(parents=True, exist_ok=True)
    n = 0
    for line in (FULLTEXT / "fulltext_scores.jsonl").open():
        r = json.loads(line)
        if r.get("status") != "done" or r["record_id"] not in want:
            continue
        e = pool.get(r["record_id"]) or {}
        (IMPORT / f"{r['record_id']}.json").write_text(json.dumps(import_file(r, e), indent=1, ensure_ascii=False))
        src = PDF / f"{r['record_id']}.pdf"
        if src.exists():
            shutil.copyfile(src, IMPORT / f"{r['record_id']}.pdf")
        n += 1
    print(f"import files: {n} papers -> {IMPORT.relative_to(ROOT)}/ (<record_id>.json + .pdf)")
    return 0


if __name__ == "__main__":
    sys.exit(main())
