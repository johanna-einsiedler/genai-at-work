# The labour-market record, v3

State of 4 December 2026. Every paper included at full text (804) has a v3 record. Nothing here has been checked by a
person, and the labour-market page still shows the earlier extraction.

## What was run

Three passes a paper, each a call of its own on the paper's text (`scripts/extraction/t3_v3.py`; the prompts and schemas
are in `prompts/`; the design is `team_notes/t3_v3_passes.md`, the fields are `team_notes/t3_v3_extraction_spec.md`):

| Pass | What | Readings |
|---|---|---|
| A, labels | what kind of study the paper is | two for every paper, a third for the 631 whose two readings differ |
| C, estimands | what the paper estimates: outcome, shock, intensity, group | one for every paper, two for the 112 studies of the page |
| B, results | the numbers, with their table cell, kind, unit and uncertainty | one for every paper, two for the 112 studies of the page |

The readings follow the first track's protocol. A coded label on which two readings agree stands; where they differ a
third reading decides and the majority is adopted (`settled`); without a majority the first reading is kept and the cell
is `unsettled`, for a person. The numbers are read once; a second reading of a part shows how stable they are.

All calls went as batch jobs (`jobs/` names them, `answers/` holds every answer as it came back): 3,969 answers,
$237.78 at batch rates, plus about $2.50 for the two trials.

## What came out (`scripts/extraction/t3_v3_export.py`, no model call)

| | |
|---|---:|
| Papers | 804 |
| Label cells voted on (20 a paper) | 16,080 |
| agree in the first two readings | 14,696 (91.4%) |
| settled by the third reading | 1,252 (7.8%) |
| unsettled, for a person | 132 (0.8%) |
| Estimands | 4,373 |
| Specifications | 1,915 |
| Results | 5,389 |
| from a table, with its row and column | 3,671 |
| whose number stands in the printed cell | 4,987 |
| whose number is found on the cited page | 4,435 |
| linked to an estimand | 4,825 (89.5%): 4,586 by the matcher in code, 239 by the model pass |
| placed nowhere, listed in `unlinked.csv` | 564: 514 the model says belong to no listed estimand, 50 in papers without an estimand |
| Quotes found in the text / not found | 13,567 / 186 |

The record's own judgement of fit, after the vote: 482 papers fit, 14 partly, 308 do not. `ai_role`: 549 have AI as a
production technology with a labour-market outcome; 113 report no labour-market outcome, 89 are about an employer's
hiring tool, 40 measure adoption or use only, 9 are not about AI in work, 4 are about AI used by applicants.

Two readings of the numbers (the 112 studies of the page): both readings list about the same amount (878 and 877
results), 71% of the numbers one reading takes are also in the other, 82% for the results the paper presents as main,
and where both have the same number they agree on the stated direction in 91%. As on the first track, a second reading
differs in which cells it picks, much less in what it reads from them.

## Files

- `records.jsonl`: one line a paper: the labels with every voted cell's readings and status, the estimands, the
  specifications, the results with their link and the computed fields, the quote checks.
- `papers.csv`, `estimands.csv`, `specifications.csv`, `results.csv`: the same as tables.
- `labels_runs.csv`: every voted label cell with its readings, the adopted value and its status.
- `unlinked.csv`: the results that no estimand fits well enough, or that two different estimands fit alike.
- `third_reading_ids.txt`: the papers that got a third label reading.
- `summary.json`: the counts above.

## Open

1. The 132 unsettled label cells and a sample of the settled ones need a person.
2. Done on 4 December (`scripts/extraction/t3_v3_link.py`, one call a paper without the paper's text, $1.46): of the 753 results the matcher in code
   left open, the model placed 239 under an estimand and 514 under none: numbers for something the estimands pass did not list. In the 437 papers that
   fit and have AI as a production technology, 93% of the results and 97% of the main results are linked.
3. 308 papers do not fit by their own record. Whether `fits = no` excludes a paper is not decided.
4. The labour-market page and its data file are still built from the earlier extraction.
5. Collecting from another machine: the repository at the commit of the submission and the project's Gemini key, then
   `python3 -m scripts.extraction.t3_v3 --collect NAME`. The papers' texts must be at `data/pdfs/txt/T3/` for a new
   submission and for the export; they are not in the repository.
