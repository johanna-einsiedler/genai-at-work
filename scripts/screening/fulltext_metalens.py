#!/usr/bin/env python3
"""Metalens files for the human review of the T1 full-text screening.

    python3 -m scripts.screening.fulltext_metalens [--ids FILE]

Writes two things:

1. The preset `genai-work-fulltext-t1` (search/screening/metalens_preset/, format 2, version 2):
   one card per paper; for each of the four T1 criteria, in this order, the call (true /
   false), the model's reasoning, the supporting passages, the contradictory passages, and
   a field recording why the reviewer changed the call (evidence_missing /
   quote_unsupported); then the sample size, a notes field, and on a second tab the model's
   score and the reason the paper was flagged. Install it as the other
   presets: copy the two files into Metalens's preset directory.

2. One import file per scored paper, paired with its PDF by file name, under
   search/fulltext/metalens/import/ (<record_id>.json + <record_id>.pdf). Drop the
   files on Metalens's Import page and choose the preset under "Review as". Each
   criterion is prefilled with the model's call (true when the judge's mean
   probability is at least 0.5, false otherwise; there is no "unclear"); its confidence
   is the judge's certainty (high when the probability is at least 0.9 or at most 0.1,
   medium at 0.7 / 0.3, low otherwise), with the probabilities, the extractor's reason
   and any quote that failed the check in the notes; every verified quote is an
   evidence item on its criterion, labelled supporting or questioning.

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
from .common import load_pool  # noqa: E402
from .fulltext_judge import CRITS, FOUND, FULLTEXT, PROMPT_FILE, load_text, write_prompt_file  # noqa: E402
from .metalens_preset import HELP  # noqa: E402

ROOT = Path(__file__).resolve().parents[2]
PRESET_ID = "genai-work-fulltext-t1"
PRESET_DIR = ROOT / "search" / "screening" / "metalens_preset"
IMPORT = FULLTEXT / "metalens" / "import"
PDF = FULLTEXT / "pdf"
TRI = ["true", "false"]          # no "unclear": a paper that does not report it does not meet it
OVERTURN = ["none", "evidence_missing", "quote_unsupported"]
SIDE = {"supporting": "supporting", "questioning": "contradictory", "sample size": "sample size"}


def build_spec():
    fields = []
    for c in CRITS:
        label, help_ = HELP[c]
        fields.append({"name": c, "type": "enum", "required": True, "label": label,
                       "help": help_ + ". Prefilled with the model's call; set your own judgement from the paper. "
                               "When the paper does not report what the criterion needs, choose false and say so in "
                               "the notes.",
                       "options": TRI, "evidence": "value", "confidence": c})
        fields.append({"name": f"{c}_reason", "type": "text", "label": f"{HELP[c][0]}: model's reasoning",
                       "help": "the judge's and the reader's probability that the criterion is met, and the reader's "
                               "reason; for information", "evidence": "none"})
        fields.append({"name": f"{c}_support", "type": "text", "label": f"{HELP[c][0]}: supporting evidence",
                       "help": "passages the model quoted for the criterion being met, verified against the PDF text, "
                               "with their page; click a quote in the evidence list to see it in the paper", "evidence": "none"})
        fields.append({"name": f"{c}_contra", "type": "text", "label": f"{HELP[c][0]}: contradictory evidence",
                       "help": "passages the model quoted against the criterion being met, verified against the PDF "
                               "text, with their page", "evidence": "none"})
        fields.append({"name": f"{c}_overturn", "type": "enum", "label": f"{HELP[c][0]}: why changed",
                       "help": "only when you change the model's call: evidence_missing when the paper has the "
                               "deciding passage but the model did not quote it; quote_unsupported when a quoted "
                               "passage does not support the model's call",
                       "options": OVERTURN, "evidence": "none"})
    fields += [
        {"name": "t1_n", "type": "integer", "label": "Analytic sample (n)",
         "help": "human participants in the main analysis; -1 when the paper does not state it",
         "evidence": "value", "confidence": "n"},
        {"name": "ft_score", "type": "string", "label": "Model score",
         "help": "mean over five judge runs of the minimum over criteria of the probability that the "
                 "criterion is met; for information, do not edit", "evidence": "none"},
        {"name": "flagged_because", "type": "string", "label": "Flagged for review because",
         "help": "a quote the script could not find in the PDF text, or no convergence between reader and "
                 "judge; empty otherwise", "evidence": "none"},
        {"name": "review_notes", "type": "text", "label": "Reviewer notes", "help": "anything worth recording",
         "evidence": "none"},
    ]
    groups = [{"id": c, "label": HELP[c][0], "scope": "entry", "help": HELP[c][1]} for c in CRITS]
    groups.append({"id": "n", "label": "Sample size", "scope": "entry",
                   "help": "the analytic number of human participants"})
    return {
        "format": 2, "id": PRESET_ID, "version": 2,
        "meta": {
            "title": "GenAI at work — Work experiments full-text review",
            "tagline": "Check the model's reading of each paper against the four Work experiments criteria; every call "
                       "comes with the quoted passages for and against.",
            "description": "Human review of the full-text screening (Work experiments) of the systematic review of generative "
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
                    "help": "exactly one per paper: the four Work experiments criteria judged from the full text",
                    "cardinality": "one", "title": "Work experiments full-text screening", "evidence": "none",
                    "fields": fields, "children": []},
        "confidence": {"levels": ["high", "medium", "low"], "notes": True, "groups": groups},
        # per criterion, in this order: the call, the model's reasoning, the supporting passages, the
        # contradictory passages, then "why changed"
        "display": {"tabs": [
            {"id": "criteria", "label": "Criteria",
             "fields": [x for c in CRITS for x in (c, f"{c}_reason", f"{c}_support", f"{c}_contra", f"{c}_overturn")]
                       + ["t1_n", "review_notes"]},
            {"id": "model", "label": "Model", "fields": ["ft_score", "flagged_because"]}],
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
                         "source": SIDE.get(q["side"], q["side"]), "field": f"screening[0].{q['criterion']}"})
    def passages(c, side):
        seen_q, lines = set(), []
        for q in r["quotes"]:
            if q["criterion"] != c or q["side"] != side or q["check"] not in FOUND or norm(q["quote"]) in seen_q:
                continue
            seen_q.add(norm(q["quote"]))
            lines.append(f"p. {actual_page(q['quote'], int(q['page'] or 0), pages)}: \u201c{q['quote'].strip()}\u201d")
        return "\n".join(lines) if lines else "(no passage quoted)"
    conf = {}
    for c in CRITS:
        p, x = r["judge"][c], r["extractor"][c]
        failed = [q for q in r["quotes"] if q["criterion"] == c and q["check"] == "not_found"]
        note = (f"judge p = {p:.2f} (mean of 5 runs); reader p = {x:.2f}. "
                f"Reader: {r['reasons_extractor'].get(c, '')}")
        if failed:
            note += " Quote not found in the PDF text: " + " | ".join(
                f"\"{q['quote'][:200]}\" (p. {q['page']})" for q in failed)
        conf[c] = {"level": level(p), "notes": note}
    n_ok = r["t1_n"] >= 0 and r["t1_n_check"] in FOUND
    conf["n"] = {"level": "high" if n_ok else "low",
                 "notes": "" if n_ok else ("not stated" if r["t1_n"] < 0 else "the quote for n was not found in the PDF text")}
    if r["t1_n"] >= 0 and r.get("t1_n_quote"):
        evidence.append({"snippet": r["t1_n_quote"].strip(),
                         "page": actual_page(r["t1_n_quote"], int(r.get("t1_n_page") or 0), pages),
                         "source": "sample size", "field": "screening[0].t1_n"})
    entry = {**{c: call(r["judge"][c]) for c in CRITS}, **{f"{c}_overturn": "none" for c in CRITS},
             **{f"{c}_reason": f"judge p = {r['judge'][c]:.2f} (mean of 5 runs), reader p = {r['extractor'][c]:.2f}. "
                               f"{r['reasons_extractor'].get(c, '')}" for c in CRITS},
             **{f"{c}_support": passages(c, "supporting") for c in CRITS},
             **{f"{c}_contra": passages(c, "questioning") for c in CRITS},
             "t1_n": r["t1_n"] if r["t1_n"] >= 0 else None,       # not stated: empty for the reviewer
             "ft_score": f"{r['score']:.3f}", "flagged_because": r["human_review_why"],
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
    kept = {json.loads(l)["record_id"] for l in (ROOT / "search/screening/decisions.jsonl").open()
            if json.loads(l).get("status") == "kept"}
    want = (want & kept) if want else kept
    want &= set(pool)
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
