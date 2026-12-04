# Labour-market tier (T3): what is here

The third tier of the review: papers that relate an AI variable (an exposure index, adoption or use, the release of a
tool, demand for AI skills) to a labour-market quantity (employment, hiring, wages, hours, separations, skill demand,
adoption rates) in data. Unlike the Work experiments tier, no experiment is required. This folder holds one record per
paper, extracted by a model. **Nothing here has been checked by a person yet**; read the caveats at the end before
using the numbers.

State of 3 December 2026.

## How the papers got here

| Step | Papers | Where |
|---|---:|---|
| Records screened at the abstract (prompt t3v1, five runs) | 8,745 | `screening/abstract/T3/` |
| Kept at the abstract | 1,688 | `screening/abstract/T3/queues/fulltext_queue.csv` |
| Full text in hand (603 fetched by script, 488 downloaded by hand; 67 added on 4 December) | 1,091 | `screening/fulltext/T3/text_status.csv` |
| Full text still missing | 597 | `screening/abstract/T3/pdfs/missing_pdf_20261204.csv` |
| Readable and judged at full text | 1,085 | `screening/fulltext/T3/fulltext_decisions.csv` |
| Included at full text | 804 | same file, `decision` |
| Excluded at full text | 281 | same file |
| Records extracted (the 56 included on 4 December are not extracted yet) | 748 | this folder |

**Full-text rule.** A judge model scores each of the four T3 criteria (AI as the treatment or exposure; a
labour-market outcome; quantitative evidence from data; mapped to work units) five times. A paper is excluded when the
lowest criterion averages under 0.05, the cut of the Work experiments tier, taken over for T3 on 2 December 2026. Of the
271 excluded, 150 fail on evidence from data, 89 on the labour-market outcome, 32 on the AI variable. The PDFs are not
in the repository (they are on an external drive); the texts are not either.

## The files

| File | What it holds |
|---|---|
| `papers.csv` | one row per paper: the study-level fields and the record's own verdict on whether the paper fits |
| `findings.csv` | one row per finding: 2,817 findings, 2,234 of them marked as a main finding |
| `records.jsonl` | the model's full answer per paper, with the check of every quote |
| `summary.json` | counts over all records |
| `prompts/t3_record_v2.md` | the prompt the records were made with (hash `f4be635b1c`); v0 and v1 are earlier drafts |
| `trial/`, `trial_v1/`, `trial_v2/` | the same ten papers under the three prompt versions, two readings each, with a readable `review.md` |

### `papers.csv`

- `record_id`, `title`, `doi`: the record. `judge_lowest_mean`: the full-text judge's score (0.05 to 1).
- `fits`, `fit_note`: the record's own answer to "does this paper relate an AI variable to a labour-market quantity in
  data?" (`yes`, `partly`, `no`) and one sentence why. See the caveats.
- From the review's taxonomy, with its codes (`scripts/extraction/taxonomy.py`): `scale` (micro, meso, macro),
  `research_design`, `identification_strategy`, `unit_of_analysis`, `data_source` (several, separated by `|`),
  `sample_representativeness`, `ai_measure`, `focus_topic`, `focus_dimension`.
- `ai_measure` has one category the taxonomy lacks, added for this tier only: `ai_skill_demand` (the AI variable is
  the demand for AI skills in job postings or CVs).
- Added for this tier: `ai_scope` (generative AI, AI and machine learning, automation with an AI measure),
  `exposure_measure` (the AI variable by name), `exposure_basis` (what it is built from: expert judgement, a model's
  annotation, patents, usage data, postings or text, a survey or firm records, an event date), `data_names`,
  `countries`, `period_start_year`, `period_end_year`, `sample_size` (units of the unit of analysis),
  `n_observations`, `document_type`.
- `n_findings`, `n_main_findings`; `evidence_ai_measure`, `evidence_data`, `evidence_design`: whether the quote the
  model gave for each was found in the text.

### `findings.csv`

One statement the paper supports with its data: `finding_type` (the taxonomy's finding types: employment_hiring,
wages_earnings, labor_demand, skill_split, task_shift, adoption_usage, …), `outcome_measure`, `population` (for
whom), `comparison` (what against what), `direction` (increase, decrease, no_clear_change, mixed, not_a_comparison),
`estimate` as printed with `estimate_unit`, `uncertainty`, `horizon`, `is_main`, and the `quote` with its `page`.
`quote_check` says where the quote was found (`page`, `near_page`, `other_page`, `elsewhere`, `fragments`) or
`not_found`.

## What the records say, in counts

- **Fit:** 468 yes, 70 partly, 210 no.
- **AI variable:** 415 adoption or use, 221 exposure, 84 AI skill demand, 25 observed usage, 3 experimental access.
  500 papers are about AI and machine learning in general, 188 about generative AI.
- **Design:** 366 observational, 288 descriptive, 79 natural experiments, 15 other.
- **Data** (a paper can have several): 233 worker or household surveys, 230 public administrative data, 156 job
  postings, 154 firm surveys, 50 private administrative data, 43 online CVs, 22 platform data, 19 AI usage data, 15
  freelancing data; 231 name another source.
- **Unit:** 211 individual, 201 firm, 112 occupation, 104 region or country, 120 other.
- **Main findings by direction:** 1,059 increase, 610 decrease, 165 no clear change, 47 mixed, 353 shares or levels
  with no comparison.
- **Quotes:** 4,879 of 5,061 found in the paper's text (96%).

## Caveats

1. **No human check.** Neither the full-text decisions nor the records have been read by a person. The Work
   experiments tier has audits at every step; this tier has none yet.
2. **The cut is loose for this tier.** By the record's own verdict, 210 of the 748 included papers do not fit: 96 are
   essays, reviews or conceptual papers, 53 report only perceptions or intentions, 14 are models or forecasts, 11 have
   no labour-market outcome, 36 are other cases. Among papers the judge scored 0.5 or more, 16% do not fit; among those
   between 0.05 and 0.5, 73%. Filter on `fits` before analysing; whether `no` becomes an exclusion is not decided.
3. **One reading per paper.** In the trial two readings agreed on design, identification, unit, AI measure, document
   type, period and sample size in all ten papers, and on the list of data sources in seven.
4. **Free text is not harmonised.** Countries appear as written ("US", "USA", "United States"); estimates are as
   printed, in the paper's own unit, and are not on a common scale.
5. **597 kept records have no full text**, and no document check (language, thesis, abstract only) has been run on
   this tier; `document_type` in the record is the only sign.

## Running it again

    python3 -I scripts/screening/t3_fulltext.py --text                 # the PDFs' text (the external drive must be connected)
    python3 -m scripts.screening.t3_fulltext --judge --batch --yes     # the full-text judge, as batch jobs
    python3 -m scripts.extraction.t3_record --all --batch --yes        # one record per included paper
    python3 -m scripts.extraction.t3_record --export                   # these files again from the stored answers, no model call

Cost so far: about $100 for the full-text judge on 1,019 papers and about $43 for the 748 records, both through the
Gemini Batch API.

## What the labour-market page holds back for a check (3 December 2026; on the v3 record since 4 December)

`scripts/dashboard/build_labor_market_data.py` shows a number only when the text supports it directly, and writes what
it holds back to `labeling/t3/genai_evidence_review.csv` (rewritten on every build; the last three columns, `decision`,
`corrected_estimate` and `note`, are the reviewer's). The page is built from the v3 record (`v3/`) since 4 December, under
the same two rules; the counts are those of that build:

| Reason | What the page does | Rows |
|---|---|---|
| `quote_not_found`: the finding's quote is not found in the paper's text (a table result without a quote is among them) | the finding is left out | 13 |
| `number_not_in_quote`: the estimate's number is not in the quote (as printed, or as the same value in percent) | the finding is shown with its direction, without the number | 219 |
| `sign_differs_from_statement`: the printed sign and the authors' words disagree (v3's own flag) | the finding is shown without the number | 5 |
| `not_an_ai_effect`: the result is the coefficient of another variable (remote work, routine tasks) beside the AI one | the result is left out | 8 |

That a number stands on the page the record cites does not release it: v3 reads most numbers from tables, where the quote
is a sentence of the text and seldom repeats the cell. The column `number_on_cited_page` says so for the reviewer (165 of
the 219 held numbers are found on the cited page). Of the 493 findings shown, 247 show a number, 224 have it held and 22
have none; 405 have their quote on the page the record cites (the tile on the page), the other 88 have it elsewhere in the
paper. The page counts studies everywhere: within a row of a direction chart a study is counted once, by
the direction of its main findings there, and as mixed when they point different ways. The ranges of printed estimates in
the hover texts are gone for now: they read "36-67" as 36 and set numbers of different sign conventions and kinds side by
side; they can come back when a finding carries a parsed value, its kind (an effect, a level, a share) and its sign
convention. A region is no country ("Europe", "European Union", "America"), and a study that names a region beside a
country, or more than one country, is "Multi-country"; the page's count of countries (19) is the number of distinct
countries that have a single-country study.

Authors, publication date and link come from the screening pool, which is not in the repository:
`python3 scripts/dashboard/t3_paper_meta.py` fills the empty cells of `genai_enriched_papers.csv` (the 143 records v2 coded
as generative AI) where the pool file is, and `python3 scripts/dashboard/t3_paper_meta.py --v3` writes
`v3_paper_meta.csv` with the same fields for the 207 records v3 codes as generative AI; the build takes from it what the
older tables leave empty.
