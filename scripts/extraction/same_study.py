#!/usr/bin/env python3
"""Papers with a record that the analysis leaves out: other reports of an included study, and papers excluded on review after
their extraction.

One study, several reports. The screening identity step (scripts/screening/identity.py) merges copies of a paper that share a
DOI, or whose titles and abstracts agree; it keeps apart versions whose DOI changed and whose abstract was rewritten (a working
paper and its journal article), and its own rule is that such a duplicate is caught at full text. These are the ones caught: the
analysis counts each study once, under the report kept — the journal article where there is one, else the latest version. The
other reports stay in the screening record and in labeling/split/, and are left out of the dashboard, the validation draws and
the routing.
"""

SAME_STUDY = {
    "cdac0b88059a": "19c6bc80b34f",   # Brynjolfsson, Li & Raymond, Generative AI at Work: the NBER working paper w31161 (2023) ...
    "0c76071b5bb3": "19c6bc80b34f",   # ... and its SSRN copy (2023); kept: the article in the Quarterly Journal of Economics (2025,
}                                     # 10.1093/qje/qjae044), the user's catch, 20 Nov 2026

DUPLICATES = frozenset(SAME_STUDY)

# Excluded on review after the extraction: a human verdict that a paper the judge kept fails a criterion (the exclusion audit's
# decoys, screening/fulltext/T1/other_criteria/excl_audit/exports/excl_audit_2026-11-20_revised.json).
EXCLUDED_ON_REVIEW = {
    "a07451bfa01b": "criterion 2: ideas for creative pictures, a task that stands for no job (the user's audit label, blind and revised, 20 Nov 2026)",
}

OUT_OF_ANALYSIS = DUPLICATES | frozenset(EXCLUDED_ON_REVIEW)
