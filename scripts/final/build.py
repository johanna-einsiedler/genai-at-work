#!/usr/bin/env python3
"""Assemble final/: the Work experiments (T1) pipeline as a self-contained folder, built from the live files.

    python3 -m scripts.final.build            # (re)writes final/ in full; PDFs are copied only when missing or changed
    python3 -m scripts.final.build --no-pdfs  # everything but the PDF copies

Layout (every file keyed by record_id; records as JSON lines, tables as CSV with a header, flags as 0/1, dates ISO):
    final/src/literature_search/      the search scripts, the term blocks, the source adapters, the pool builder
    final/src/abstract_screening/     the prompt as run (t1v0), the screener and its evaluation, the human labels, the decisions
    final/src/full_text_screening/    retrieval/ (PDFs and texts of the kept records), sample_size/ (the gate: prompt, scripts, results, human labels)
                                      criteria_screening/ (criteria 1, 2 and 4: prompt, judge, gold, audit)
    final/data/abstracts/             the T1 records: abstracts found, abstracts missing, records removed after backfill, decisions
    final/data/pdfs/                  the PDFs of the kept T1 records and pdfs.csv (every kept record: tried, found, file, text)
    final/data/search/                the T1 search results, one file per source (the run the pool was built from), the manual exports
The scripts are copies for reading; they run from the repository root as `python3 -m scripts.<package>.<name>` (see src/README.md).
"""
import argparse
import csv
import json
import re
import shutil
import sys
from collections import Counter
from pathlib import Path

if __package__ in (None, ""):
    sys.path.insert(0, str(Path(__file__).resolve().parents[2]))
    __package__ = "scripts.final"

from ..paths import PDF_DIR, ROOT, TXT_DIR  # noqa: E402

FINAL = ROOT / "final"
SCRIPTS = ROOT / "scripts"
ABS = ROOT / "data" / "abstracts"
SEARCH = ROOT / "data" / "search"
SCREEN = ROOT / "screening"
T1 = SCREEN / "fulltext" / "T1"
notes = []                                   # what was skipped, printed at the end


def copy(src, dst, label=None):
    """Copy a file or a directory tree; a missing source is noted, not fatal."""
    src, dst = Path(src), Path(dst)
    if not src.exists():
        notes.append(f"missing: {label or src.relative_to(ROOT)}"); return False
    dst.parent.mkdir(parents=True, exist_ok=True)
    if src.is_dir():
        shutil.copytree(src, dst, dirs_exist_ok=True, ignore=shutil.ignore_patterns("__pycache__", ".DS_Store", "*.pyc"))
    else:
        shutil.copy2(src, dst)
    return True


def write_csv(path, rows, cols):
    path.parent.mkdir(parents=True, exist_ok=True)
    with path.open("w", newline="") as fh:
        w = csv.DictWriter(fh, fieldnames=cols, extrasaction="ignore"); w.writeheader(); w.writerows(rows)


def write_jsonl(path, rows):
    path.parent.mkdir(parents=True, exist_ok=True)
    with path.open("w") as fh:
        for r in rows:
            fh.write(json.dumps(r, ensure_ascii=False) + "\n")


def readme(path, title, intro, files):
    """A README per folder: what the folder holds, file by file, with the columns or fields."""
    lines = [f"# {title}", "", intro, "", "| file | what it is | key fields |", "|---|---|---|"]
    lines += [f"| `{f}` | {what} | {fields} |" for f, what, fields in files]
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text("\n".join(lines) + "\n", encoding="utf-8")


def t1_records():
    """Every unique T1 record with a status: screened, no_abstract, removed_after_backfill, duplicate."""
    rd = lambda name: [json.loads(l) for l in (ABS / name).open()] if (ABS / name).exists() else []
    out = []
    for r in rd("T1_pool.jsonl"):
        out.append(dict(r, status="screened"))
    for r in rd("T1_pool_no_abstract.jsonl"):
        out.append(dict(r, status="no_abstract"))
    for r in rd("T1_pool_dropped.jsonl"):
        why = (r.get("dropped_tiers") or {}).get("T1", "") if isinstance(r.get("dropped_tiers"), dict) else ""
        out.append(dict(r, status="duplicate" if why.startswith("duplicate") else "removed_after_backfill", drop_reason=why))
    return out


def decisions_t1():
    """The abstract screener's decision per T1 record: verdict, the criterion it failed, unanimity."""
    f = SCREEN / "abstract" / "T1" / "tables" / "llm_decisions.csv"
    rows = [r for r in csv.DictReader(f.open()) if r.get("in_pool") == "1"] if f.exists() else []
    return rows


def kept_t1():
    """The T1 records the abstract stage kept (met every criterion, or undecided on one), from decisions.jsonl."""
    out = []
    for line in (SCREEN / "abstract" / "decisions.jsonl").open():
        d = json.loads(line)
        if d.get("status") != "kept":
            continue
        inc, ft = d.get("included_tiers") or "", d.get("fulltext_tiers") or ""
        if "T1" in inc or "T1" in ft:
            out.append({"record_id": d["record_id"], "title": d.get("title", ""), "doi": d.get("doi", ""), "url": d.get("url", ""),
                        "abstract_verdict": "include" if "T1" in inc else "full_text"})
    return out


def adjudication_final():
    """The final adjudicated judgment per T1 record: the meeting's category, theme and rationale (post-hoc corrections of the
    rationale applied) with the final criterion cells as the reference labels carry them (the corrections applied there too)."""
    A = SCREEN / "abstract"
    adj = [r for r in csv.DictReader((A / "adjudication.csv").open()) if "T1" in (r.get("tiers") or "")]
    ref = {r["record_id"]: r for r in csv.DictReader((A / "labels_reference.csv").open())}
    fix = {}
    if (A / "adjudication_corrections.csv").exists():
        for c in csv.DictReader((A / "adjudication_corrections.csv").open()):
            if c["field"] == "rationale":
                fix[c["record_id"]] = c["new"]
    cells = ["t1_ai_treatment", "t1_work_outcome", "t1_per_person_team", "t1_design", "t1_n"]
    rows = []
    for r in adj:
        rid = r["record_id"]; v = next((x.split(":", 1)[1] for x in re.split(r"[;,\s]+", r.get("final_verdicts", "")) if x.startswith("T1:")), "")
        row = {"record_id": rid, "split": r.get("split", ""), "category": r.get("category", ""), "theme": r.get("theme", ""),
               "disputed_cells": r.get("cells", ""), "final_verdict": v.strip()}
        row.update({c: ref.get(rid, {}).get(c, "") for c in cells})
        row.update({"rationale": fix.get(rid, r.get("rationale", "")), "adjudicated_at": r.get("adjudicated_at", ""), "adjudicators": r.get("adjudicators", "")})
        rows.append(row)
    return rows, ["record_id", "split", "category", "theme", "disputed_cells", "final_verdict"] + cells + ["rationale", "adjudicated_at", "adjudicators"]


# ------------------------------------------------------------------ src

def build_src():
    S = FINAL / "src"
    # (a) literature search
    if S.exists():
        shutil.rmtree(S)                                  # src/ is generated in full; stale copies must not survive a rename
    L = S / "literature_search"
    for name in ("render.py", "manual_kit.py", "localfilter.py", "__init__.py"):
        copy(SCRIPTS / "search" / name, L / name)
    copy(SCRIPTS / "search" / "blocks.json", L / "search_terms.json", "blocks.json")
    for name in ("arxiv_search.py", "s2_search.py", "institutional_search.py", "import_manual.py"):
        copy(SCRIPTS / "search" / name, L / "run_search" / name)
    copy(SCRIPTS / "search" / "sources", L / "sources")
    for name in ("build_pool.py", "identity.py", "abstract_worklist.py"):
        copy(SCRIPTS / "screening" / name, L / name)
    readme(L / "README.md", "Literature search",
           "One design decision runs through the folder: every engine stems and tokenises differently, so no engine is trusted to enforce the search terms. Each source "
           "downloads a superset of candidates (stemming only adds matches) and one local filter, `localfilter.py`, decides exactly, the same way for every source. "
           "`search_terms.json` (named `blocks.json` in the repository, which is how the scripts refer to it) holds the frozen terms: blocks (technology, population, outcome, "
           "design), variants (`T1.primary` is the main string; `sens_*` and `generic_only` are sensitivity variants that drop a block), the date window, and the terms kept out of "
           "engine queries because engines stem them into noise.",
           [("search_terms.json", "the frozen search terms: blocks, variants, window", ""),
            ("render.py", "turns a variant into each engine's query syntax: one nested Boolean for OpenAlex, Semantic Scholar and arXiv; separate unioned queries for Crossref and NBER, which have no Boolean. No network", ""),
            ("manual_kit.py", "the hand-search kit: ready-to-paste strings for Scopus and Web of Science (data/search/manual/README.md), export folders, a log sheet, a CSV template", ""),
            ("sources/", "one adapter per API (arXiv, Semantic Scholar, OpenAlex, Crossref, NBER) on a common base: a uniform record, HTTP with backoff, count and harvest; each notes the quirk it works around", ""),
            ("run_search/arxiv_search.py", "arXiv: one query per technology term (a big OR-query times out), split by date where needed, cached, then the local filter", "record_id, title, abstract, doi, url, date"),
            ("run_search/s2_search.py", "Semantic Scholar: downloads technology AND population once, serves every variant from it; records whose abstract the publisher withholds are kept as unverified", "as above"),
            ("run_search/institutional_search.py", "NBER, IMF, Brookings and BPEA, ILO, CEPR: every paper since 2022 downloaded whole through the route that works for each, then the local filter", "as above"),
            ("run_search/import_manual.py", "reads the Scopus and Web of Science exports (.ris, .bib, .csv) and gives them the same window and filter as a scripted source", "as above"),
            ("localfilter.py", "the exact Boolean filter and the result files: case-insensitive, no embedding in a longer word, hyphen and space interchangeable, only a plural on the last word, * for O*NET spellings", ""),
            ("build_pool.py", "merges the latest result file of every source into the pool: de-duplication on DOI, arXiv id and normalised title, abstract backfill (cache, Crossref, landing page, a hand-filled sheet), the filter re-applied once the abstract is known, the predatory flag; writes the T1_pool*.jsonl files", "record_id"),
            ("identity.py", "the second de-duplication after the abstracts are in: versions of one paper under a changed title or DOI, by title similarity and abstract overlap; borderline pairs kept apart and listed", "record_id_a, record_id_b"),
            ("abstract_worklist.py", "the browser worklist for the abstracts no script could fetch (SSRN and some publishers answer scripts with 403): the Zotero Connector fetches them from the browser's own session", "record_id")])
    # (b) abstract screening
    A = S / "abstract_screening"
    copy(SCREEN / "abstract" / "prompts" / "t1v0.md", A / "prompt_t1v0.md", "abstract prompt t1v0")
    for name in ("llm_screen.py", "evaluate.py", "prompts.py", "common.py", "sample_labels.py", "assign_coders.py", "label_ui.py",
                 "collect_labels.py", "adjudicate.py", "adjudicate_ui.py", "export_t1_abstract_results.py"):
        copy(SCRIPTS / "screening" / name, A / name)
    H = A / "human_labels"
    for name in ("labels_sample.csv", "labels_long.csv", "labels_long_raw.csv", "labels_reference.csv", "labels_disagreements.csv"):
        src = SCREEN / "abstract" / name
        if not src.exists():
            notes.append(f"missing: screening/abstract/{name}"); continue
        rows = list(csv.DictReader(src.open()))
        if rows and "tiers" in rows[0]:
            rows = [r for r in rows if "T1" in (r.get("tiers") or "")]
        write_csv(H / name, rows, list(rows[0].keys()) if rows else [])
    copy(SCREEN / "abstract" / "T1" / "labels.csv", H / "labelled_sample_t1.csv", "T1 labelled sample")
    write_csv(H / "adjudication.csv", *adjudication_final())
    R = A / "results"
    copy(SCREEN / "abstract" / "T1" / "llm_labels.csv", R / "llm_labels_per_run.csv", "T1 llm_labels")
    dec = decisions_t1()
    if dec:
        write_csv(R / "llm_decisions.csv", dec, list(dec[0].keys()))
    write_csv(R / "kept_for_full_text.csv", kept_t1(), ["record_id", "title", "doi", "url", "abstract_verdict"])
    copy(SCREEN / "abstract" / "T1" / "tables", R / "tables"); (R / "tables" / "llm_decisions.csv").unlink(missing_ok=True)   # the same file as results/llm_decisions.csv
    readme(A / "README.md", "Abstract screening (Work experiments)",
           "Three coders labelled a stratified random sample of 200 records (two coders each, rotating pairs); their disagreements were adjudicated into reference labels. "
           "The screener is Gemini 3.1 Pro under prompt t1v0 (`prompt_t1v0.md`), five runs per record, answering every criterion as true / false / unclear; "
           "the verdict follows from the runs by one fixed rule in `common.py`: a record is excluded when every run finds a criterion false, kept when every criterion is true, "
           "and sent to full text when a cell is undecided. `evaluate.py` scores the screener against the reference labels and writes the pool decisions.",
           [("prompt_t1v0.md", "the system instruction as run (version t1v0, approved by JE on 17 Oct 2026)", ""),
            ("common.py", "the criteria, the three-valued answers and the decision rule, defined once for coders and model alike", ""),
            ("prompts.py", "the versioned prompt files: the criteria block verbatim, a guidance block, the output rules; approval by a human recorded", ""),
            ("llm_screen.py", "the screener: sends each record to the model `--runs` times under the prompt, stores every answer", "record_id, run, t1_* cells, rationale"),
            ("evaluate.py", "turns the runs into decisions, scores them against the reference labels (agreement, recall, precision, by criterion), writes the pool's decisions and the audit lists, computes the elusion of the exclusions", ""),
            ("sample_labels.py", "draws the stratified labelling sample with its weights and the tuning / test split", "record_id, stratum, weight, split"),
            ("assign_coders.py", "deals every sampled record to two of the three coders in rotating pairs with equal workload", "record_id, coder_a, coder_b"),
            ("label_ui.py", "writes one self-contained labelling page per coder (title, link, abstract, one true / false / unclear toggle per criterion; coders stop at the first false)", ""),
            ("collect_labels.py", "collects the coders' exports into labels_long_raw.csv (as exported) and labels_long.csv (after the stop-at-first-false rule)", "record_id, labeler, t1_* cells"),
            ("adjudicate.py", "compares the two coders' sheets, queues the disagreements, reports agreement, and produces the reference labels once every disagreement is resolved", ""),
            ("adjudicate_ui.py", "the adjudication page (both coders' cells side by side, finals prefilled where they agree) and the collector that turns its export into the reference", ""),
            ("export_t1_abstract_results.py", "exports the final T1 abstract-screening data (abstracts, labels, the model's labels, decisions) and the appendix tables", ""),
            ("human_labels/labels_sample.csv", "the 200-record sample: stratum, weight, split", "record_id, stratum, weight, split"),
            ("human_labels/labels_long_raw.csv, labels_long.csv", "every coder's labels, one row per coder and record, raw and after the stop-at-first-false rule", "record_id, labeler, t1_* cells"),
            ("human_labels/labels_disagreements.csv", "the cells the two coders disagreed on, the input to adjudication", "record_id"),
            ("human_labels/adjudication.csv", "the final adjudicated judgment per record: the disagreement's category and theme, the disputed cells, the final verdict and criterion cells, the rationale", "record_id, final_verdict, t1_* cells, rationale"),
            ("human_labels/labels_reference.csv", "the reference labels after adjudication", "record_id, t1_* cells"),
            ("human_labels/labelled_sample_t1.csv", "the labelled sample with both coders' cells, the reference, and the full-text follow-up of the kept records", "record_id, a_t1_*, b_t1_*, ref_*, fulltext_meets_criteria"),
            ("results/llm_labels_per_run.csv", "the five runs' cells and rationales for every screened record", "record_id, run, t1_* cells, rationale"),
            ("results/llm_decisions.csv", "the screener's decision per record", "record_id, verdict (include / full_text / exclude), exclusion_criterion, unanimous_cells"),
            ("results/kept_for_full_text.csv", "the 675 records that go on to full text", "record_id, abstract_verdict (include / full_text)"),
            ("results/tables/", "the statistics of the paper's appendix (t1_initial, t1_followup, t1_recall, t1_summary) as LaTeX, and summary.md", "")])
    # (c) full-text retrieval: the PDFs and texts of the kept records
    R = S / "full_text_screening" / "retrieval"
    R.mkdir(parents=True, exist_ok=True)
    for name in ("fetch_pdfs.py", "zotero_import.py", "ocr_scanned.py"):
        copy(SCRIPTS / "screening" / name, R / name)
    kept = kept_t1(); miss = {r["record_id"] for r in csv.DictReader((T1 / "pdf_missing.csv").open())} if (T1 / "pdf_missing.csv").exists() else set()
    for r in kept:
        r["pdf_file"] = f"{r['record_id']}.pdf" if (PDF_DIR / f"{r['record_id']}.pdf").exists() else ""
        r["has_text"] = int((TXT_DIR / f"{r['record_id']}.txt").exists()); r["marked_missing"] = int(r["record_id"] in miss)
    write_csv(R / "kept_records.csv", kept, ["record_id", "title", "doi", "url", "abstract_verdict", "pdf_file", "has_text", "marked_missing"])
    readme(R / "README.md", "Full-text retrieval",
           "The records the abstract stage kept and how their full text was obtained: open-access PDFs fetched by DOI and URL (`fetch_pdfs.py`), the rest through Zotero "
           "(`zotero_import.py`), scanned PDFs OCRed (`ocr_scanned.py`); every PDF is turned into page-marked text. A record without a PDF after these steps is marked missing.",
           [("kept_records.csv", "the records the abstract stage kept, with the PDF and text status", "record_id, abstract_verdict, pdf_file, has_text, marked_missing"),
            ("fetch_pdfs.py", "open-access PDFs by DOI and URL", ""), ("zotero_import.py", "the PDFs Zotero retrieved, with page-marked text", ""),
            ("ocr_scanned.py", "OCR for PDFs without a text layer", "")])
    # (d) full-text screening: the sample-size gate
    G = S / "full_text_screening" / "sample_size"
    try:
        from ..screening import n_first
        (G / "prompt.md").parent.mkdir(parents=True, exist_ok=True)
        (G / "prompt.md").write_text(f"<!-- the sample-size gate's system instruction, as run twice per paper; prompt hash {n_first.PHASH} -->\n\n" + n_first.SYSTEM
                                     + "\n\n## Answer schema\n\n```json\n" + json.dumps(n_first.SCHEMA, indent=1) + "\n```\n", encoding="utf-8")
    except Exception as e:                                                      # noqa: BLE001
        notes.append(f"gate prompt not written: {e}")
    for name in ("n_first.py", "n_sample.py"):
        copy(SCRIPTS / "screening" / name, G / name)
    SS = T1 / "sample_size"
    copy(SS / "n_first.csv", G / "results" / "n_first.csv")
    copy(SS / "n_first_routing_v2.csv", G / "results" / "n_first_routing_v2.csv")
    copy(SS / "n_first_routing.csv", G / "results" / "n_first_routing_v1.csv")
    H = G / "human_labels"
    copy(SS / "n_sample_key.csv", H / "set1_pilot_key.csv"); copy(SS / "n_sample" / "labels_pilot.json", H / "set1_pilot_labels.json"); copy(SS / "n_sample" / "index.html", H / "set1_pilot_page.html")
    copy(SS / "n_sample_excluded_key.csv", H / "set2_excluded_key.csv"); copy(SS / "n_sample" / "labels_set2.json", H / "set2_excluded_labels.json"); copy(SS / "n_sample" / "excluded.html", H / "set2_excluded_page.html")
    copy(SS / "n_sample_set3_key.csv", H / "set3_key.csv"); copy(SS / "n_sample_set3_anon.json", H / "set3_labels.json"); copy(SS / "n_sample" / "set3_decisions.csv", H / "set3_decisions.csv")
    copy(SS / "n_sample" / "set3.html", H / "set3_page.html")
    copy(SS / "n_sample" / "gate_human_labels.csv", H / "gate_human_labels.csv")
    readme(G / "README.md", "Full-text screening, pass 1: the sample-size gate",
           "Two runs of one prompt per paper (`prompt.md`, `n_first.py`) list every study with an AI-versus-no-AI comparison and its analysed people, counted at the work unit. "
           "The decision rule (`n_first.routing_v2`, results/n_first_routing_v2.csv): a paper both runs put over 200 people passes (group D when a run was unsure or the sample is teams or firms), "
           "one both runs put at 200 or under, or whose statistics both find reported per recipient or document only, is excluded (certain_exclude under the strict form; A-C under the extension), "
           "and the rest (E: no count, runs disagreeing, mixed units) go to the coder. The first form of the rule (results/n_first_routing_v1.csv) routed more and excluded the same 304. "
           "The texts come from `../retrieval/`. Three blind reading sets (`n_sample.py`; pages that show the sentences carrying a number, nothing of the model) validate the gate: "
           "set 1, a pilot of 30 scored papers; set 2, a random 60 of the strict exclusions with passes mixed in (0 of 58 settled were over 200); set 3, a random 30 of the extension's "
           "exclusions with 15 group-D passes mixed in (0 of 30 over 200, 17 unclear and excluded; all 15 passes over 200) and the 38 routed papers that pass the other criteria, "
           "which the coder decided (5 kept, 21 under, 12 unclear and excluded). `human_labels/gate_human_labels.csv` holds every read in one table; the two audits form one stratified random audit of 90 of the 388 automatic exclusions (0 wrong, 19 unclear and excluded; one-sided 95% bound 0.059). The first-pass judge's sample-size follow-ups (n_unit, n_check, apply_n_rule) were superseded by the gate and are not copied here.",
           [("prompt.md", "the gate's system instruction and answer schema, with its hash", ""),
            ("n_first.py", "the two runs, the quote check and the decision rule", ""), ("n_sample.py", "the reading sets, their pages, scoring and the consolidated file", ""),
            ("human_labels/gate_human_labels.csv", "every human read of the gate in one table (188 reads of 176 papers): set, role (pilot / audit_strict / audit_extension / pass_check / decision), the rule's group and verdict, the reader's answers, the outcome", "record_id, set, role, rule_group, rule_verdict, human_over_200, human_sizes, outcome"),
            ("results/n_first.csv", "one row per paper and run", "record_id, run, n_studies, n_max, over, certainty, units, basis, quote, page"),
            ("results/n_first_routing_v2.csv", "one row per paper under the rule: group (certain_pass / certain_exclude / A-E), verdict_v2 (pass / exclude / route), the route reason", "record_id, group, verdict_v2, route_reason"),
            ("results/n_first_routing_v1.csv", "the rule's first form, for the record", "record_id, over_r1, over_r2, disagree, uncertain, not_individual, unknown, route, verdict"),
            ("human_labels/set1_pilot_*", "set 1, the pilot (30 papers): key, the coder's labels, the page", "record_id, over_200, sizes, unit, certainty, from_snippets"),
            ("human_labels/set2_excluded_*", "set 2 (60 strict exclusions, passes mixed in): key, labels, page", "record_id, gate, band"),
            ("human_labels/set3_*", "set 3 (30 extension exclusions, 15 passes, 38 routed): key, labels, decisions (pass / exclude / exclude (unclear)), page", "record_id, stratum, group, decision")])
    # (c) full-text screening: criteria 1, 2 and 4
    C = S / "full_text_screening" / "criteria_screening"
    copy(T1 / "other_criteria" / "prompts" / "fulltext_t1v3_pass2.md", C / "prompt_t1v3_pass2.md", "pass-2 prompt")
    copy(T1 / "prompts" / "fulltext_t1v0.md", C / "prompt_fulltext_t1v0_superseded.md", "pass-1 prompt")
    copy(SCREEN / "criteria.md", C / "criteria.md")
    for name in ("fulltext_judge.py", "pass2_eval.py", "gold_v2.py", "excl_audit.py", "calibration_sample.py", "calibration_fetch.py", "calibration_collect.py",
                 "calibration_review.py", "calibration_adjudication.py", "calibration_gold.py", "calibration_flags.py", "calibration_thresholds.py", "prompts.py"):
        copy(SCRIPTS / "screening" / name, C / name)
    copy(T1 / "other_criteria" / "fulltext_scores.csv", C / "results" / "fulltext_scores_pass2.csv", "pass-2 scores")
    copy(T1 / "other_criteria" / "survivor_ids.txt", C / "results" / "gate_survivor_ids.txt")
    copy(T1 / "fulltext_scores.csv", C / "results" / "fulltext_scores_pass1_superseded.csv", "pass-1 scores")
    copy(T1 / "other_criteria" / "README.md", C / "results" / "README_pass2.md")
    HL = C / "human_labels"
    copy(T1 / "calibration_gold.csv", HL / "gold_v1.csv", "gold v1")
    for name in ("calibration_labels.csv", "calibration_adjudication.csv", "calibration_decisions.csv", "calibration_disagreements.csv"):
        copy(T1 / name, HL / f"v1_{name}")
    G2 = T1 / "other_criteria" / "gold_v2"
    for name in ("calibration_gold_v2.csv", "calibration_gold_v2_1.csv", "calibration_gold_v2_2.csv", "review_key.csv", "review_round2_key.csv", "review_round3_key.csv",
                 "labels_coder3.json", "labels_coder2_compare.json", "labels_round2.json", "labels_round3_authors.json", "gold_ids.txt", "round2_ids.txt", "review.html", "review_round2.html"):
        copy(G2 / name, HL / "gold_v2" / name)
    for name in ("key.csv", "audit.html"):
        copy(T1 / "other_criteria" / "excl_audit" / name, HL / "exclusion_audit" / name)
    readme(C / "README.md", "Full-text screening, pass 2: criteria 1, 2 and 4",
           "The judge (`fulltext_judge.py` with FULLTEXT_PASS=2) reads the gate's survivors under the criteria of `prompt_t1v3_pass2.md`: a first call extracts quoted evidence per criterion, "
           "the quotes are verified against the PDF text, and a judge call scores each criterion five times; the score is the smallest criterion probability. The cut of 0.05, fixed on the "
           "calibration set (gold v2.2) before the pool was scored, excludes automatically; every automatic exclusion outside the calibration set is read in the audit (`excl_audit.py`). "
           "`pass2_eval.py` scores the judge against the gold. gold v1 is the earlier single-coder labelling of the same 150 papers under the previous wording.",
           [("prompt_t1v3_pass2.md", "the second pass's prompt (criteria 1, 2 and 4 verbatim from criteria.md); criteria.md the criteria", ""),
            ("results/fulltext_scores_pass2.csv", "one row per paper scored in pass 2 (the 295 gate survivors and the rest of the 150 calibration papers): per-criterion probabilities, the judge's flag", "record_id, t1_ai_treatment_judge, t1_work_outcome_judge, t1_design_judge, human_review"),
            ("results/gate_survivor_ids.txt", "the 295 papers scored", "record_id"),
            ("human_labels/gold_v1.csv", "gold v1: one author's cells on the 150 calibration papers, earlier wording", "record_id, t1_* cells, verdict"),
            ("human_labels/gold_v2/calibration_gold_v2_2.csv", "gold v2.2: the calibration cells under t1v3 after rounds 1-3 (the current gold)", "record_id, t1_* cells, verdict_v2 (current), verdict (v1)"),
            ("human_labels/gold_v2/labels_*.json, review*_key.csv", "the coders' exports per round and the pages' keys", "record_id, c1, c2, c4, note"),
            ("human_labels/exclusion_audit/key.csv", "the audit set: 56 automatic exclusions and 10 unmarked papers the judge keeps (labels pending)", "record_id, group, score"),
            ("human_labels/exclusion_audit/audit.html", "the blind audit page (criteria, abstract, PDF link)", "")])
    readme(S / "README.md", "Source",
           "Copies of the pipeline's scripts by stage. They are copies for reading: each runs from the repository root as `python3 -m scripts.search.<name>` or "
           "`python3 -m scripts.screening.<name>` (the module docstrings give the exact calls), with the Gemini key in `.env`. Shared modules: `scripts/paths.py` (where every file lives), "
           "`scripts/textnorm.py` (text normalisation for quote checks), `scripts/extraction/llm.py` (the cached model client); copies are under `common/`.",
           [("literature_search/", "the searches and the pool", ""), ("abstract_screening/", "prompt, screener, human labels, decisions", ""),
            ("full_text_screening/retrieval/", "the PDFs and texts", ""), ("full_text_screening/sample_size/", "the gate", ""), ("full_text_screening/criteria_screening/", "criteria 1, 2 and 4", ""), ("common/", "shared modules", "")])
    for src, dst in ((SCRIPTS / "paths.py", "paths.py"), (SCRIPTS / "textnorm.py", "textnorm.py"), (SCRIPTS / "extraction" / "llm.py", "llm.py")):
        copy(src, S / "common" / dst)


# ------------------------------------------------------------------ data

def build_data(with_pdfs=True):
    D = FINAL / "data"
    # (a) abstracts
    recs = t1_records()
    by = {s: [r for r in recs if r["status"] == s] for s in ("screened", "no_abstract", "removed_after_backfill", "duplicate")}
    write_jsonl(D / "abstracts" / "abstracts.jsonl", by["screened"])
    write_jsonl(D / "abstracts" / "missing_abstracts.jsonl", by["no_abstract"])
    write_jsonl(D / "abstracts" / "removed_after_backfill.jsonl", by["removed_after_backfill"] + by["duplicate"])
    dec = decisions_t1()
    if dec:
        write_csv(D / "abstracts" / "screening_decisions.csv", dec, list(dec[0].keys()))
    fields = "record_id, title, abstract, abstract_source (search / backfilled source), date, doi, dois, arxiv_id, url, venue, authors, doc_types, sources, retrieved_by, predatory_list, status"
    readme(D / "abstracts" / "README.md", "Abstracts (Work experiments)",
           f"Every unique record the T1 search returned, after de-duplication: {len(by['screened']):,} with an abstract (screened), {len(by['no_abstract']):,} without a retrievable abstract "
           f"(set aside), {len(by['removed_after_backfill']):,} that failed the search terms once their abstract was filled in and {len(by['duplicate']):,} duplicates (removed). "
           "One JSON object per line, the same fields in every file; `status` says which file a record came from. `screening_decisions.csv` is the abstract screener's decision per screened record.",
           [("abstracts.jsonl", "the records screened, with their abstracts", fields), ("missing_abstracts.jsonl", "records without a retrievable abstract", fields),
            ("removed_after_backfill.jsonl", "records removed once the abstract was known, with `drop_reason`", fields + ", drop_reason"),
            ("screening_decisions.csv", "the screener's decision per record", "record_id, verdict (include / full_text / exclude), exclusion_criterion, unanimous_cells, runs")])
    # (b) pdfs
    kept = kept_t1(); miss = {}
    if (T1 / "pdf_missing.csv").exists():
        miss = {r["record_id"]: r for r in csv.DictReader((T1 / "pdf_missing.csv").open())}
    status = {r["rid"]: r for r in csv.DictReader((ROOT / "data" / "pdfs" / "status.csv").open())} if (ROOT / "data" / "pdfs" / "status.csv").exists() else {}
    last = {}
    for r in csv.DictReader((ROOT / "data" / "pdfs" / "fetch_log.csv").open()) if (ROOT / "data" / "pdfs" / "fetch_log.csv").exists() else []:
        last[r["record_id"]] = f"{r['route']}: {r['result']}"
    rows, copied = [], 0
    (D / "pdfs").mkdir(parents=True, exist_ok=True)
    for r in kept:
        rid = r["record_id"]; src = PDF_DIR / f"{rid}.pdf"; found = src.exists(); st = status.get(rid, {})
        rows.append({"record_id": rid, "title": r["title"][:200], "doi": r["doi"], "url": r["url"], "abstract_verdict": r["abstract_verdict"],
                     "found": int(found), "file_name": f"{rid}.pdf" if found else "", "pages": st.get("pages", ""), "text_ok": st.get("text_ok", ""),
                     "how_found": st.get("match", ""), "last_fetch_result": "" if found else (miss.get(rid, {}).get("last_fetch_result") or last.get(rid, "")),
                     "marked_missing": int(rid in miss)})
        if found and with_pdfs:
            dst = D / "pdfs" / f"{rid}.pdf"
            if not dst.exists() or dst.stat().st_size != src.stat().st_size:
                shutil.copy2(src, dst); copied += 1
    write_csv(D / "pdfs" / "pdfs.csv", rows, ["record_id", "title", "doi", "url", "abstract_verdict", "found", "file_name", "pages", "text_ok", "how_found", "last_fetch_result", "marked_missing"])
    readme(D / "pdfs" / "README.md", "PDFs (Work experiments)",
           f"Every record the abstract stage kept ({len(rows):,}): whether its PDF was found ({sum(r['found'] for r in rows):,}), the file (`<record_id>.pdf`), its pages and whether the text "
           f"layer was usable, how it was found (an open-access route, Zotero, by hand), and for the {sum(1 for r in rows if not r['found']):,} not found the last fetch result; "
           "`marked_missing` = 1 for the records given up on 16 Nov 2026. The PDFs are not redistributable; they stay out of version control.",
           [("pdfs.csv", "one row per kept record", "record_id, found, file_name, pages, text_ok, how_found, last_fetch_result, marked_missing"), ("<record_id>.pdf", "the PDF", "")])
    # (c) search
    SR = D / "search"
    files = sorted((SEARCH / "results").glob("*_T1.primary_*.json"))
    latest = {}
    for f in files:                                         # the latest run per source, the one the pool was built from
        source = f.name.split("_T1.primary_")[0]
        if source not in latest or f.stat().st_mtime > latest[source].stat().st_mtime:
            latest[source] = f
    counts = []
    for source, f in sorted(latest.items()):
        copy(f, SR / "results" / f.name)
        try:
            d = json.load(f.open()); counts.append((source, f.name, len(d.get("records", [])), len(d.get("unverified", []))))
        except Exception:                                    # noqa: BLE001
            counts.append((source, f.name, "", ""))
    for sub in ("scopus", "wos"):
        copy(SEARCH / "manual" / "exports" / "T1" / sub, SR / "manual" / sub, f"manual exports {sub}")
    copy(SEARCH / "manual" / "README_T1.md", SR / "manual" / "README.md")
    for stale in ("blocks.json", "search_terms.json"):
        (SR / stale).unlink(missing_ok=True)              # the terms live in src/literature_search only
    readme(SR / "README.md", "Search results (Work experiments)",
           "One result file per source for the primary T1 search (the run the pool was built from; window 1 January 2022 to 4 October 2026, searched 16 to 19 October 2026): "
           "`records` are the records that matched the search terms, `unverified` the ones the source returned without an abstract (verified once the abstract is filled in). "
           "The Scopus and Web of Science exports under `manual/` were searched by hand with the strings rendered from `src/literature_search/search_terms.json`.",
           [(name, f"{source}: {n} records, {u} unverified", "record_id, title, abstract, doi, url, venue, date") for source, name, n, u in counts]
           + [("manual/scopus/, manual/wos/", "the manual exports as downloaded", "")])
    (D / "README.md").unlink(missing_ok=True)
    return copied, len(rows)


def main() -> int:
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--no-pdfs", action="store_true", help="skip the PDF copies")
    a = ap.parse_args()
    FINAL.mkdir(exist_ok=True)
    build_src()
    copied, n_kept = build_data(with_pdfs=not a.no_pdfs)
    readme(FINAL / "README.md", "Generative AI at work: the Work experiments pipeline",
           "A self-contained copy of the screening pipeline for the Work experiments tier, built by `python3 -m scripts.final.build` from the live files of the repository. "
           "`src/` holds the scripts and prompts by stage with the human labels and the model's decisions; `data/` the records at every stage. "
           "Every file is keyed by `record_id`; records are JSON lines, tables CSV with a header, flags 0/1, dates ISO. Each folder has a README listing its files and fields.",
           [("src/literature_search/", "the searches and the pool", ""), ("src/abstract_screening/", "prompt t1v0, screener, human labels, decisions", ""),
            ("src/full_text_screening/retrieval/", "the PDFs and texts of the kept records", ""),
            ("src/full_text_screening/sample_size/", "the gate: prompt, results, human labels", ""),
            ("src/full_text_screening/criteria_screening/", "criteria 1, 2 and 4: prompt, judge, gold, audit", ""),
            ("data/search/", "search results per source", ""), ("data/abstracts/", "records and abstracts", ""), ("data/pdfs/", f"the PDFs of the {n_kept:,} kept records and pdfs.csv", "")])
    print(f"final/ written; {copied} PDFs copied this run")
    for n in notes:
        print("  note:", n)
    return 0


if __name__ == "__main__":
    sys.exit(main())
