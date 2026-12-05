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
                                      # 10.1093/qje/qjae044), the user's catch, 20 Nov 2026
    # the team's list of 24 Nov 2026 (team_notes/papers_to_exclude.md), applied 27 Nov 2026
    "75479789327d": "19c6bc80b34f",   # Chavan et al. (2025), IJRTI: the same 5,172 agents and an abstract almost word for word, under other
                                      # authors; kept: the QJE article
    "c73ea9ccc547": "43d60f4bf29e",   # Britten (2024), Significance "News": a news item on the 758-consultant study; kept: Dell'Acqua et al.
    "a3204a47fc83": "1637600cacb0",   # Rounding et al. (2026) preprint: the same 249 physicians, identical means; kept: npj Digital Medicine
    "3cd43a897d0a": "569ee61eb9f2",   # Cui et al. (2024): the same Microsoft and Accenture experiments; kept: Management Science (2026).
                                      # The 2024 report alone carries lines of code changed and build counts
    "a2b5575a20df": "b63d14fecce9",   # Huang et al. (2026), SSRN "Too Late to Prune": the same 148 teams, task, model and pay; kept: the
                                      # later PsyArXiv version (June 2026); neither is a journal article, the pair is the user's to flip
    # the widened search (ids nd…), found on 3 Dec 2026 when the papers' DOIs were looked up for the release: the search held the
    # preprint and the article as two records
    "nd2cb0fc4738": "nd405aec22a9",   # Hosanagar & Ahn, Designing human and generative AI collaboration: the arXiv record (2024) and the
                                      # article in PNAS Nexus (10.1093/pnasnexus/pgag353); one PDF serves both records; kept: the article's
    "nd6647fdbfdf": "ndf5e088b3ef",   # explainable AI in dermatological diagnosis: the arXiv preprint 2512.12500 and the article in Nature
                                      # Medicine (10.1038/s41591-026-04553-w); kept: the article. The preprint's record holds 62 results, the article's 13
    "nd38888267b3": "nd073631a5b8",   # arXiv 2403.05911 "Towards Optimizing Human-Centric Objectives in AI-Assisted Decision-Making" and its
                                      # article in ACM TOCHI (10.1145/3815418); kept: the article. Every arm uses AI in both records
    "nd55dc7a15a7": "1144881a8194",   # Otis et al., "How AI Helps the Best and Hurts the Rest", MIT Sloan Management Review
                                      # (10.63383/uflh4491): the same 640 Kenyan business owners, May to November 2023, GPT-4 on
                                      # WhatsApp, as the research paper "The Uneven Impact of Generative AI on Entrepreneurial
                                      # Performance" (Academy of Management Proceedings, 10.5465/amproc.2024.380bp) of the first
                                      # search. Kept: the research paper, against the rule (neither is a journal article, the latest
                                      # is the magazine summary), whose record is the fuller one: preregistration, arms of 318 and
                                      # 322 (the user, 5 Dec 2026). Found by comparing the two searches on sample, country and period
    "ndc37dc92102": "43d60f4bf29e",   # a wrong file: the record is a Russian article on the consulting market (10.18334/epp.16.6.124921), the
                                      # PDF placed under it is Dell'Acqua et al., Navigating the Jagged Technological Frontier, which the pool
                                      # holds; the document check had noted the differing title. The record's own paper has no PDF
}

# One trial, two reports with different outcomes (the list of 24 Nov 2026): both reports stay in the analysis with their own
# estimates, but the dashboard counts the trial once, under the report named here (js/derive.js gives the member the primary's
# study label and keeps its own as the report).
SAME_TRIAL = {
    "9b7be4a75ae7": "1637600cacb0",   # Levels et al. (2025), medRxiv: the Rounding et al. trial (249 physicians, groups 40/41, 30/30,
                                      # 58/50), other outcomes (diagnostic and management steps, answers per vignette)
    "499174a73572": "3774fb533286",   # Zhang & Yu (2025), GIQ: the 408-employee 2 x 2 experiment of Zhang et al. (2026), Public
                                      # Management Review, other outcomes (work adaptability)
}

DUPLICATES = frozenset(SAME_STUDY)

# A record of the first search whose file is another paper's. The reference names one paper; the PDF placed under it, which was
# read, judged and extracted, is a different paper, and the widened search holds that paper under its own reference. The analysis
# takes the paper under the record named here; the record below leaves the release (the user, 3 Dec 2026). In the first search's
# funnel it leaves at the check after the extraction, where it was found (4 Dec 2026). Its own paper has not been read.
WRONG_FILE = {
    "0e925a5517f8": "nda42173426e",   # the record is Ragkhitwetsagul et al. (2025), "AIDev: Studying AI Coding Agents on GitHub"
                                      # (10.4230/lipics.esem.2026.67); the PDF under it is Hamza, Siemon & Awan (2026), "Does Working
                                      # with AI Agents Change How Developers Code, Test, and Review?" (10.2139/ssrn.7070979), byte for
                                      # byte the widened record's file. Shown under the wrong name in the releases up to v6
}

# Excluded on review after the extraction: a human verdict that a paper the judge kept fails a criterion (the exclusion audit's
# decoys, screening/fulltext/T1/other_criteria/audit/labels_reference.csv).
EXCLUDED_ON_REVIEW = {
    "a07451bfa01b": "criterion 2: ideas for creative pictures, a task that stands for no job (the user's audit label, blind and revised, 20 Nov 2026)",
    # criterion 1 is not met when both arms use AI (screening/criteria.md); these records have no arm without AI (route.py
    # C1_no_noai_reference, 20 Nov 2026; the team's list of 24 Nov 2026; applied 27 Nov 2026)
    "9a7a19a1d253": "criterion 1: every arm is an AI assistant (biased, neutral, dual); 100 headline estimates compare AI with AI (Lai et al. 2025)",
    "2859377fc5f7": "criterion 1: the baseline is a chatbot without the leadership or emotional features; no arm without AI (Benke et al. 2023)",
    "46a4c264592c": "criterion 1: an agreeing against a disagreeing LLM; no arm without AI (Efendić & Van de Calseyde 2026)",
}



def _after_rows():
    """The rows of labeling/review_flagged/excluded_after_extraction.csv."""
    import csv
    from pathlib import Path
    f = Path(__file__).resolve().parents[2] / "labeling" / "review_flagged" / "excluded_after_extraction.csv"
    if not f.exists():
        return []
    with f.open(encoding="utf-8") as fh:
        return list(csv.DictReader(fh))


# Excluded after the extraction, on the record's own flags (the user, 4 Dec 2026). The extraction flags a paper whose record
# fails a criterion: no arm without AI, no performance outcome, a design that is not identified, a sample size that is not
# settled or not over 200. The user read 23 of the flagged papers (labeling/review_flagged/decisions_20261204.json) and
# excluded every one, two of them after checking the written rule, and decided that the papers flagged on a criterion and
# not read (8) are excluded by that rule. Papers flagged for other reasons (the judge asked for a reader, a headline
# estimate may be mis-extracted) stay in. The list is the CSV; `basis` says reader or rule.
EXCLUDED_AFTER_EXTRACTION = {r["record_id"]: f"{r['criterion']} ({r['basis']}): {r['note']}" for r in _after_rows()}
# The same papers for the screening funnel (scripts/search/paper_tables.py flow_counts, scripts/dashboard/screening_flow.py):
# the criterion in the words the full-text reads use, and whether a person read the paper or the rule decided.
_CRITERION = {"criterion 5: sample size": "sample size", "criterion 1: AI as the treatment": "AI treatment", "criterion 2: a work outcome": "work outcome",
              "criterion 4: the design": "design", "not an experimental study": "design"}
AFTER_EXTRACTION_CRITERION = {r["record_id"]: _CRITERION[r["criterion"]] for r in _after_rows()}
AFTER_EXTRACTION_READ = frozenset(r["record_id"] for r in _after_rows() if r["basis"].startswith("reader"))

OUT_OF_ANALYSIS = DUPLICATES | frozenset(EXCLUDED_ON_REVIEW) | frozenset(WRONG_FILE) | frozenset(EXCLUDED_AFTER_EXTRACTION)
