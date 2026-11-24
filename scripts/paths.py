"""Every directory of the project in one place.

    data/        the records: abstracts (the screening pools), pdfs (PDFs and their text layers), search (the search caches)
    screening/   the abstract stage (abstract/, with T1/ and T3/) and the full-text stage (fulltext/T1, fulltext/T3)
    labeling/    the data extraction: taxonomy, codebook, model records, passages, dataset, evaluation, dashboard
    scripts/     the code (unchanged); overleaf/ the manuscript

SCREENING_DIR and FULLTEXT_DIR, when set, point the abstract and full-text stages elsewhere
(tests and scratch runs); the data folders do not move with them.
"""

import os
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]

DATA = ROOT / "data"
ABSTRACTS = DATA / "abstracts"            # pool.jsonl, T1/T2/T3 pools, backfill, predatory lists, zotero/
PDFS = DATA / "pdfs"                      # status.csv, fetch_log.csv, missing_pdf.csv, rejected/, s2_oa_index.json
PDF_DIR = PDFS / "pdf"
TXT_DIR = PDFS / "txt"
INITIAL_SET = PDFS / "initial_set"        # the 17-paper corpus of the first extraction round
SEARCH = DATA / "search"                  # raw/, results/, queries/, manual/, MANUAL_SEARCH.*
SEARCH_RAW = SEARCH / "raw"
SEARCH_RESULTS = SEARCH / "results"
SEARCH_MANUAL = SEARCH / "manual"

SCREENING = ROOT / "screening"
CRITERIA = Path(os.environ.get("SCREENING_CRITERIA") or SCREENING / "criteria.md")   # a scope variant (screening/scopes/<scope>/criteria.md) with SCREENING_DIR
ABSTRACT = Path(os.environ.get("SCREENING_DIR") or SCREENING / "abstract")   # the batch-1 sample, labels, prompts, runs
ABSTRACT_T1 = ABSTRACT / "T1"             # the prepared Work experiments results (+ archive/)
ABSTRACT_T3 = ABSTRACT / "T3"             # the labour-market batch
ARCHIVE = ROOT / "archive"                # closed working material, under its original path (archive/screening/abstract/T1, …)
FULLTEXT = SCREENING / "fulltext"
FULLTEXT_T1 = Path(os.environ.get("FULLTEXT_DIR") or FULLTEXT / "T1")
FULLTEXT_T3 = FULLTEXT / "T3"

LABELING = ROOT / "labeling"
LABELING_ARCHIVE = LABELING / "archive" / "initial_set"

OVERLEAF = ROOT / "overleaf"

CRITERIA_FILE = CRITERIA                  # the name the screening scripts import
