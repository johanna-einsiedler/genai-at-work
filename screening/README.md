# Screening

How the review decides which papers enter. Only the Work experiments tier (T1) is kept for now. The criteria are in
`criteria.md`, the protocol every prompt quotes verbatim. Screening runs in three stages: the abstract, then two passes
over the full text (the sample-size gate first, then the other criteria). At each stage a model decides automatically
and humans read a sample to measure its error. For the first pool every exclusion of the criteria pass was read as
well, and what the reader could not confirm went back in. Since 2 December 2026 those exclusions are automatic, and
the rate found in that first review is reported with them (section 3).

Since 24 November 2026 the abstract stage also applies a sample-size gate in code (`common.abstract_n_gate`): a record
whose five runs all read a sample of 200 people or fewer is excluded with the code `E17_small_sample`; a run that reads
no number blocks the gate. The pool below was screened in October 2026 and keeps its record. Checked against it
(`scripts/screening/n_gate_check.py`), the gate would have removed 299 of the 675 kept records; 279 of them were read
in full, 278 failed the full-text gate or were routed, and one is an included paper whose abstract names the 124
students of its two main arms while the full text analyses 246. Where both stages state a number, abstract and full
text fall on the same side of 200 in 96% of 400 records.

## The flow

| Stage | In | Out | Kept |
|---|---:|---:|---:|
| Records found by the searches (8,920) and by the citation search of 24 Nov 2026 (32) | 8,952 | | |
| Unique records; removed once the abstract was filled in (failed the search terms, or a late duplicate), or no abstract retrievable | 4,020 | 588 | 3,432 |
| **1. Abstract** (model, criteria 1–4) | 3,432 | 2,750 | 682 |
| No PDF found | 682 | 81 | 601 |
| **2. Full text: sample-size gate** (more than 200 people in one study, counted at the work unit) | 601 | 388 | 213 (149 passed, 64 routed to a reader) |
| **3. Full text: other criteria** (AI as the treatment, a work outcome, the design) | 213 | 97: the judge's 62 less the 3 the audit passed on; 33 routed papers the reader excluded; 5 after reading in full | 116 reports |
| Other versions of an included study set aside | 116 | 7 | **109 studies** |

The citation search (update 1, 24 Nov 2026) is in these counts since 30 Nov 2026: of its 32 records that match the search
terms, 27 were new to the pool; 20 were excluded at the abstract and 7 kept; 2 of the 7 had an open PDF, and both pass
the sample-size gate (564 developers; 673 apprentices) and the judge (0.998 on every criterion), so they are included
reports, extracted on 30 Nov 2026 under the current prompt (`2fc52b42c59c`, `d1205a48b31d`); the other 5 are on `pdf_missing.csv`.

Not yet in these counts (2 Dec 2026): 13 kept records whose PDF was found by hand on 1 and 2 Dec went through both
full-text passes. 8 are excluded at the sample-size gate, 1 by the judge (the design), and 4 are included reports that
are not extracted yet (`152b48e9f627`, `1fd911f05b37`, `beb1302beb6c`, `df9c612f13d8`); 68 kept records remain without
a PDF (`missing_pdfs_20261202.csv`). The files below hold these results, so the next rebuild of the tables moves the
counts. The records the widened search kept (`scopes/no_design/`, 1,264 at the abstract) are not in the pool or in this
flow; their full-text passes are `scripts/screening/no_design_fulltext.py`.

Also not in these counts (2 Dec 2026, evening): 5 more kept records whose PDF was placed by hand went through both
passes. 3 are excluded at the sample-size gate, 1 is an included report that is not extracted yet (`90402e2ce8c7`: 215
people, 0.98 at the judge, no flag), and 1 is for a reader (`1b07a0106f99`: no count in either run, 0.79 at the judge,
not converged; the file has two pages). 63 kept records remain without a PDF; `missing_pdfs_20261202_evening.csv` lists
them together with the 423 of the widened search.

These counts come from the files below. `python3 -m scripts.search.paper_tables --tex overleaf/02_methodology.tex`
rebuilds Figure 1 and the screening tables from them.

### The document check (3 Dec 2026)

A stage before the sample-size gate, added at the user's request after both passes had run, and applied to every paper
with a text (`scripts/screening/doc_check.py`; files under `fulltext/T1/document/`, the widened search's under
`scopes/no_design/fulltext/document/`). Gemini 3.8 Flash sees the record's title, the page count and the start and end
of the text, twice, and says the document's language, whether it reports results, and what kind of document it is. A
paper leaves the flow when both runs agree that it is not in English, reports no results (a registration, a protocol
or a proposal), is an abstract, a poster or slides, is a thesis, or is no paper at all; a whole volume or another
document is a wrong file. A paper whose runs differ, or whose title differs from the record's, goes on and is listed.
Pool, 622 papers ($5.00 as batch jobs): 67 leave (23 theses, 22 abstracts or posters, 10 not in English, 7 wrong
files, 4 without results, 1 news section), of which 44 had been excluded on sample size, 18 on the other criteria and
5 had been included (`19c9c16cc882` in Chinese, the theses `7642112c2ede` and `edd6c12fc0b7`, the abstract
`1b07a0106f99`, the news section `c73ea9ccc547`; four of them are extracted and in the release of 1 Dec). Not
validated against a human reading yet.

Why a kept record has no full text is in `fulltext/T1/pdf_access_20261203.csv` (from the download round of 1 and 2
Dec): inaccessible, not retrievable, or no paper exists behind the record (a registration, a data deposit, an
abstract). `scripts/search/paper_tables.flow_counts()` places the check before the gate and counts these reasons;
the flow table above is the one of 1 Dec. The current counts, with the reasons at every step, are the Methods page's
funnel (`python3 -m scripts.dashboard.screening_flow` → `dashboard/data/screening.json`) and the manuscript's
Table `tab:t1_reasons` (`paper_tables --tex`): 682 kept, 622 full texts, 555 after the document check, 198 after the
gate, 118 included reports, 112 studies. The pool also gained Otis et al. (`1144881a8194`, read from the 2023
working paper in `data/pdfs/initial_set/`: 640 people, included, not extracted).

**Its audit.** `scripts/screening/doc_audit.py` (`--draw`, `--page`, `--score EXPORT.json`; files under
`fulltext/T1/document/audit/`) draws one blind reading over the pool and the widened search together: every paper the
check took out that the later stages had kept (48, a census), the 11 it let go on with a note, and 15 it passed, mixed
unmarked: 74 papers. The 138 papers it took out that a later stage had excluded anyway are not read (the user, 3 Dec
2026): a wrong answer on them changes nothing in the review. The page
shows the title, the page count, the start and end of the text and the PDF, nothing of the model; the reader answers
the check's own questions. Not read yet.

### Batch runs (2 Dec 2026)

Either full-text pass can go through the Gemini Batch API at half the standard price (`--batch` on
`no_design_fulltext.py --gate` / `--judge` and on `t3_fulltext.py --judge`). The calls, keys, prompts and caches are
those of a live run; only the transport differs. Since the judge's calls depend on one another (a reading, the blind
judgement, a second reading where the two differ, the five judgements), a batch run goes in rounds
(`scripts/screening/fulltext_batch.py`): every paper stops at the first call the cache lacks, those calls are one
round's jobs, their answers go into the caches, and the pass is run again. An answer that is not in the schema's shape
is refused and asked again, twice at most; what is still open then is called live. Jobs are logged under
`labeling/llm/batches/` (not in the repository); a cache record made by a job names it (`batch`).

The dollars the gate printed until 2 Dec 2026 left out the thinking tokens, which are billed as output, and came out
about 40% low; the judge printed none. Both now print what the stored answers cost, thinking included, with batch
answers at half price (`extraction/llm.spent`).

### The labour-market tier at full text (`fulltext/T3/`, 2 Dec 2026)

`scripts/screening/t3_fulltext.py` reads the T3 records kept at the abstract whose PDF is in hand (the PDFs lie on an
external drive, not in the repository; `--text` writes their text to `data/pdfs/txt/T3/`) with the judge under the
four T3 criteria (`FULLTEXT_TIER=T3`, criteria verbatim from t3v1; T3 has no sample-size rule, so no gate).
`text_status.csv` says which file each record was read from; `fulltext_scores.*` are the judge's scores and flags;
`fulltext_decisions.csv` holds the decision per record. The rule is the T1 pool's, adopted for T3 by the user on 2
December 2026: excluded when the lowest criterion's mean over the five judgements is under 0.05, included otherwise.
The exclusions are automatic. The cut and its error rate were established on T1; for T3 neither is checked against a
human reading yet.

First run, 2 Dec 2026: of the 1,688 kept records 873 have a PDF, 869 with a text layer. Their lowest criterion's mean is
0.5 or more for 496 (390 without a flag), between 0.05 and 0.5 for 141, and under 0.05 for 232 (130 on quantitative
evidence from data, 76 on the labour-market outcome, 26 on AI as the treatment or exposure). 227 are flagged (188 did
not converge, 41 a quote not found, 20 the title not on the first pages). $85.22 as batch jobs. 4 PDFs are scans and
815 kept records have no PDF (`abstract/T3/pdfs/missing_pdf_20261202.csv`).
At the cut: 637 included (484 without a flag), 232 excluded. None is extracted: the extraction's schema is the Work
experiments tier's (tasks, arms with and without the AI, estimates of the AI's effect), and T3 has none of its own.

## One layout for every stage

Each stage folder holds the same kinds of file:

| File | What it holds |
|---|---|
| `prompts/` | the prompt as the model saw it |
| `llm/` | the model's raw answers, cached per paper and run (a rerun with the same prompt costs nothing) |
| the decisions file | the model's decision per paper (named per stage, below) |
| `labels_sample.csv` | the papers drawn for human reading, with what the page showed or kept back |
| `coder_labels/` | each reader's export, as made |
| `labels_reference.csv` | the final human verdict per paper read |

The labelling pages (HTML) are written locally by the scripts and are not kept in the repository. Every removed working
file is in the git history (see the end).

## 1. Abstract (`abstract/`)

Gemini 3.1 Pro reads title and abstract against criteria 1–4, five runs per record (prompt `prompts/t1v0.md`, the
criteria as written). A record is excluded when a criterion is false, kept for the full text otherwise.

| File | What it holds |
|---|---|
| `prompts/` | `t1v0.md`, the abstract prompt used; `t1v2.md` and `t1v3.md`, the full-text criteria texts the full-text judge loads (t1v3 is the second pass's); `versions.jsonl`, the approval record |
| `llm/` | the five runs per record under t1v0 |
| `decisions.jsonl` | the decision per record (kept / excluded, with the failing criterion); the full-text stage reads it |
| `queues/` | `fulltext_queue.csv` (675 kept) and `excluded.csv` (2,730): a readable copy of `decisions.jsonl`. Nothing reads them |
| `labels_sample.csv`, `labels_assignment.csv` | the labelled sample (strata, weights, tuning and test splits) and which two of the three coders labelled each record |
| `coder_labels/` | the three coders' exports, the versions used (coder1 and coder2 of 15 Oct 2026, coder3 of 14 Oct) |
| `labels_reference.csv` | the agreed verdict per record after the joint adjudication session, with the 77 corrections folded in: 354 records (200 of them T1). Coders stop at the first false criterion, so later cells are blank |

**Validation.** Two coders labelled each of a random 200 T1 records and settled their disagreements together. Of the
35 records they admitted to full text, the screener excluded 4 (recall 0.89). One author then read a random 150 of the
screener's exclusions, mixed unmarked with 30 records it kept; none of the 150 was relevant. Pooled, the stage's
recall is 0.90 (95% interval 0.73 to 0.97).

**`abstract/T1/`, the prepared results.** Everything the manuscript reports about this stage, in one folder, with the
script that compares the screener with the human labels (`compare.py`, which needs nothing outside the folder):

- `abstracts.csv`: every record assessed, with the abstract as screened.
- `labels.csv`: every human label. For the labelled sample: coder A, coder B and the agreed verdict per record. For the
  audit: the reader's labels after a consistency review blind to the screener. The hand-typed full-text verdicts are in
  `fulltext_meets_criteria` and `fulltext_criterion_failed`.
- `llm_labels.csv`: the screener's five runs per record.
- `prompt_t1v0.md`: the prompt with its request hash.
- `tables/`: the tables `compare.py` writes. `appendix_t1_screening.tex` is the one the manuscript carries.

Recall counts a record as relevant when it meets the criteria read in full. The audit's share of relevant records
among the 150 exclusions is applied to all exclusions. Intervals are 95% Wilson; one-sided bounds are Clopper–Pearson.
`scripts/screening/export_t1_abstract_results.py` wrote the folder from the working files. It needs files now only in
the history (the coders' long-format labels).

Scripts: `build_pool.py`, `llm_screen.py`, `evaluate.py` (decisions and queues), `label_ui.py` and `adjudicate.py`
(labelling and adjudication).

## The full-text set (`fulltext/T1/`)

| File | What it holds |
|---|---|
| `fulltext_set.csv` | the records the abstract stage sent on (written by `evaluate.py`) |
| `pdf_missing.csv` | the kept records with no PDF (81) |
| `fulltext_scores.*`, `prompts/fulltext_t1v0.md` | the first, single-pass full-text judge (criteria t1v2) over the 599 papers. The two passes below replaced it. The first sample-size draw used its numbers, and the extraction scripts still list papers from it |

## 2. Full text: the sample-size gate (`fulltext/T1/sample_size/`)

One question to the model, run twice per paper (`scripts/screening/n_first.py`; the prompt is in the script): does at
least one study analyse more than 200 people in an AI-versus-no-AI comparison, counted at the work unit (the people who
do the work, never the people it is for)? The rule: both runs over 200 pass; both at 200 or under, or statistics per
recipient only, exclude; no count, runs that disagree or mixed units go to a reader.

| File | What it holds |
|---|---|
| `llm/n_first_<model>/` | the two runs per paper |
| `n_first.csv` | the model's answer per paper and run: studies, sizes, unit, quote and page, certainty |
| `n_first_routing_v2.csv` | the decision per paper under the rule above (pass 149, exclude 388, route 64). `n_first_routing.csv` is the first rule's routing, which the gate table still reads for the two runs' answers |
| `labels_sample.csv` | the three drawn sets (column `set`). 1: the pilot, 30 papers stratified by size. 2: 60 automatic exclusions, with 15 passes the reader never saw. 3: 30 exclusions of the second rule, 15 passes mixed in unmarked, and the 38 routed papers the second pass keeps |
| `coder_labels/` | the reader's three exports (`labels_pilot.json`, `labels_set2.json`, `labels_set3.json`) |
| `labels_reference.csv` | every human read with its outcome (188 reads of 176 papers): agreement with the rule, exclusion confirmed or wrong, pass confirmed or wrong, the decision on a routed paper |

The reader sees every sentence of the paper with an integer in it and nothing of the model's numbers. **Validation:**
a stratified sample of 90 of the 388 automatic exclusions holds no paper with more than 200 people: 60 under the strict
form of the rule, drawn by the largest size the gate read (30 of the 78 papers at 100 to 200, 15 of the 94 at 50 to 99,
15 of the 122 under 50), and 30 of the 84 under its extension. Ten more exclusions of the strict form were read in the
pilot and are outside that frame: nine confirmed, one not read. The one-sided 95% bound on wrong exclusions, taken over
the strata jointly (`n_sample.joint_bound`: the largest number wrong under which finding none in the samples still has
probability 0.05; the unread pilot paper counted as wrong), is at most 23 papers, 5.9% of the 388. Until 30 Nov 2026 the
60 were bounded as one simple random sample of the 304, which they are not; the joint bound happens to give the same 23. A "cannot tell" after reading the PDF counts as an exclusion as unclear. Of the 64 routed papers, 26 fail the
next pass anyway; the reader settled the other 38: 5 kept, 33 excluded.

**Routed papers since 2 December 2026 (the user).** A routed paper the judge keeps is no longer read by a person before
the extraction. It is extracted like every included paper, and its record answers the question
(`scripts/extraction/route.py`): the size is settled, and the paper stays in, when the record states a study sample
size over 200, no other reading of the record puts it at 200 or under, no gate run counted 200 or fewer, and the record
has an arm of people doing the work. Otherwise the paper goes to a coder with the reason (`C5_size_not_settled` in
`labeling/split/routed.csv`); a settled paper is listed there as information (`C5_size_settled_by_record`). The 38
papers the reader settled keep that verdict. This is the order planned on 6 November 2026; the reading before the
extraction had replaced it to save the extraction of papers a reader would exclude (33 of the 38 were). How often a
record's size agrees with a reader is not measured yet: of the papers both have seen, the record settles 4 of 6 as
over 200, in line with the reader, and sends 2 to a coder. Waiting on 2 December: 1 pool paper (`1b07a0106f99`) and
the 186 of the widened search, none extracted.

Scripts: `n_first.py` (the runs, the rule, `--score`), `n_sample.py` (the drawn sets, the pages, `--score-set3`,
`--consolidate` → `labels_reference.csv`).

## 3. Full text: the other criteria (`fulltext/T1/other_criteria/`)

The full-text judge decides criteria 1 (AI as the treatment, against no AI), 2 (a work outcome) and 4 (an experimental
or quasi-experimental design) on the 213 gate survivors. Run it with `FULLTEXT_PASS=2 python3 -m
scripts.screening.fulltext_judge --ids survivor_ids.txt`. It is Gemini 3.1 Pro with prompt
`prompts/fulltext_t1v3_pass2.md` (hash bfeb69ba1e), five judge runs. A paper's score is the lowest, over the three
criteria, of the mean probability that the criterion is met. Below 0.05 the paper is excluded.

| File | What it holds |
|---|---|
| `prompts/`, `llm/bfeb69ba1e_<model>/` | the prompt and the judge's answers |
| `fulltext_scores.csv`, `.jsonl` | the decision file: per paper the judge's probability per criterion, its quotes, and its own flag for a human |
| `survivor_ids.txt` | the papers the gate passed or routed (the first run of this pass covered 295 under the first gate rule; 211 survive the second) |
| `calibration/` | the calibration gold that fixed the cut |
| `audit/` | the exclusion audit |
| `incl_audit/` | the inclusion audit (open): the included papers the judge flagged for a person that no one has read |

**`calibration/`.** The 150 papers of the first calibration round are re-read under the criteria t1v3 in three rounds:

1. A fact pass (`llm/facts_<model>/`) flags the cells at stake; two coders decide the 36 flagged or audited papers.
2. One coder decides 9 papers whose old cells the judge disputes.
3. The authors exclude 3 papers where the AI is a feedback or tutoring tool.

| File | What it holds |
|---|---|
| `labels_sample.csv` | the papers shown in each round (column `round`), with the old cells and the flags |
| `coder_labels/` | `labels_coder3.json` and `labels_coder2_compare.json` (round 1; on the six disagreements coder 2's cell stands), `labels_round2.json`, `labels_round3_authors.json` |
| `labels_reference.csv` | the gold (v2.2): per paper and criterion the final cell and its source; 87 include, 46 exclude, 17 open |

Against the gold the judge agrees on 96% of criterion-1 cells, 92% of criterion-2 cells and 99% of design cells. The
cut 0.05 is the highest that loses no gold include among the gate survivors. Scripts: `gold_v2.py`, `pass2_eval.py`.

**`audit/`.** The judge excludes 62 survivors. Of these, 17 are gold excludes and 1 is left open by the gold, so it
passes on. The other 44 are read blind by one reader (criteria 1, 2 and 4 as t1v3 words them, nothing of the judge),
with 10 papers the judge keeps mixed in unmarked.

| File | What it holds |
|---|---|
| `labels_sample.csv` | the 54 papers drawn, with the judge's scores (never shown to the reader) |
| `coder_labels/` | the reader's export: the blind labels with the changes agreed after the review of 20 Nov 2026. Each changed label records its old value |
| `labels_reference.csv` | one row per paper: the reader's cells and decision, `passed_on` (an exclusion the reader did not confirm, which rejoins), and the verdict after reading in full (typed in by hand) |

**Validation:** 3 of the 44 exclusions are not confirmed and are read in full. Two meet every criterion and are
included; one reports visit time per patient only and stays excluded. The reader excludes 2 of the 10 papers the judge
keeps: one fails criterion 2 and is removed, the other was already out at the gate. Script: `excl_audit.py` (`--draw`, `--page`, `--score` → `labels_reference.csv`).

**The reference for later exclusions (the user, 2 December 2026).** The reading is not repeated. A paper the judge
puts below the cut after this review (a pool record whose PDF arrives later, the records of the widened search) is
excluded automatically and read by no one; what is reported with these exclusions is the rate of the first review: 3
of the 44 exclusions read blind were not confirmed (6.8%, one-sided 95% bound 16.7%), and 2 were included once read in
full (4.5%, bound 13.6%). `python3 -m scripts.screening.excl_audit --rate` prints the rate and the exclusions it
stands for (on 2 December: 1 in the pool, `0b5b45cbaccf`, and 251 in the widened search, of which about 11 would be
included by a reader at that rate, 34 at the bound). The rate was measured on the first pool; the widened search's
records are further from the review's question, so it is a reference there, not an estimate. The flow table counts
such papers apart ("excluded since the audit without a reading").

**`incl_audit/` (open, 22 Nov 2026).** 21 of the 117 included reports carry the judge's `human_review` flag; 18 of them
were read by no person on criteria 1, 2 and 4 (neither in the calibration gold nor in the exclusion audit). One reader
decides them blind on the exclusion audit's page, nothing of the judge shown. A paper the reader finds failing a
criterion leaves the review; an unclear one gets a second reading. Script: `incl_audit.py` (`--draw` → `labels_sample.csv`,
`--page --hosted`, `--score` → `labels_reference.csv`).

## What is not here

The removed working files are in the git history:

- the T3 tier and the archive: `git show 14e9687a:<path>`;
- the first full-text calibration round and the superseded unit-counting step: `git show ea0eb2d1~1:<path>`;
- the abstract stage's adjudication files and earlier exports: `git show c63f0eba~1:<path>`;
- the per-round keys, the labelling pages and the intermediate gold files: `git log --diff-filter=D --stat -- screening/`.

`final/` holds an older replication copy that still includes some of them.

## Flagged papers, and the widened search in a release (3 December 2026)

`python3 -m scripts.extraction.review_flagged --page` gathers every included Work experiments paper that is flagged
for a person, from the first pool and the widened search, into `labeling/review_flagged/flagged.csv` and a local page
`labeling/review_flagged/review.html` (not committed: it links to the PDFs on this computer). A paper is listed when
its record contradicts a criterion (no reference arm without AI, no performance outcome, a design that is not
identified, every size at 200 or under, a sample size neither the gate nor the record settles), when a headline
estimate scores high on the triage, when the full-text judge flagged it, or when its text cannot be read. The page
shows the flags, what the record says on them with the quoted passages, and takes one decision per paper; the answers
stay in the browser and are exported as JSON. On 3 December: 60 papers, 22 of the pool and 38 of the widened search.

The widened search's papers that are in so far went into the dashboard's release the same day, flagged ones included
(the user's choice): `screening/scopes/no_design/fulltext/to_release_20261203.txt` (92 papers: 59 without a flag, 33
flagged). `second_reports.csv` beside it lists the records left out as another report of a paper already held, or as
a wrong file: two other versions of pool papers, three preprints whose article is also in the widened set (found
through the DOI lookup), and one record whose PDF is a pool paper. Of the 266 widened papers extracted, 135 are
excluded on sample size by their record and 37 by the document check.

Later on 3 December the last 17 of these went into the release (9 whose PDF lies on the external drive, 8 whose task labels
were outstanding). One of them, `nda42173426e` (Hamza, Siemon & Awan 2026), turned out to be the paper whose PDF sat under
the first pool's record `0e925a5517f8` (Ragkhitwetsagul et al., "AIDev"): the two files are the same byte for byte, so the
pool record had been read, judged and extracted from another paper's file. On the user's decision the widened record
stands for the paper and the pool record leaves the release (`WRONG_FILE` in `scripts/extraction/same_study.py`, a row in
`second_reports.csv`). Open: how the first pool's funnel counts the AIDev record, whose own paper has not been read. The
review page then lists 59 papers (21 of the pool, 38 of the widened search), and gives the same list whether or not the
drive is connected: an unreadable scan stays on it also where the record found no sample size.

## Where the PDFs are (4 December 2026)

Every PDF of the project lies on the external drive, under `/Volumes/J/genai_at_work_project_pdfs/` at the same
relative path it had in the repository; in the repository a link stands in its place (2,800 files, 5.8 GB, moved on the
user's decision to make room on the internal disk; each copy was checked against its original before the link was
made). The seven PDFs kept in git stay as files. So every step that reads a PDF needs the drive connected: the document
check, the text reading, the engine imports, the PDF links of the review pages. Without the drive the links point
nowhere and the files look missing. `data/pdfs/moved_to_drive_20261204.csv` lists what was moved (path, bytes, SHA-1);
copying a file back over its link undoes the move for that file. PDFs fetched from now on land on the internal disk as
before.

## Excluded after extraction: the review of the flagged papers (4 December 2026)

The user read 23 of the 59 flagged papers on the review page (`labeling/review_flagged/decisions_20261204.json`, the
page's export) and excluded 21. The other two were marked include with a question each and are excluded by the written
rules: one experiment has exactly 200 people (the rule is more than 200), one counts 358 students where the people
doing the work are 10 authors. On that result the user decided the rule: a paper whose record flags a criterion (no arm
without AI, no performance outcome, a design that is not identified, a sample size not settled or not over 200) is
excluded without a reader; 8 flagged papers not yet read fall under it. Papers flagged for other reasons (the full-text
judge asked for a reader, a headline estimate may be mis-extracted, the text is unreadable) are not covered: 28 remain
on the review page. `labeling/review_flagged/excluded_after_extraction.csv` lists the 31 papers with the basis (reader,
or rule), the criterion and the note; 6 are of the first pool. **A step of the funnel since 4 Dec 2026 (the user):**
`flow_counts()` in `scripts/search/paper_tables.py` keeps `included_ids` (the 118 reports the screening included, which
were extracted) and adds `after_extraction` (the 6, by criterion), `wrong_file` (the record whose file was another
paper's, `same_study.WRONG_FILE`: found at this step, its paper is in under the second search's record) and `final_ids`
(111 reports, 105 studies once the 6 other reports of a study are set aside). The Methods page shows the step as "Check
after extraction" (`scripts/dashboard/screening_flow.py`, with its description in `dashboard/methods.html`), and Figure 1
and the reasons table of the manuscript are regenerated from the same counts; all three end at 105 studies, the first
search's papers on the site.
