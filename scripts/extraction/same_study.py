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

OUT_OF_ANALYSIS = DUPLICATES | frozenset(EXCLUDED_ON_REVIEW)
