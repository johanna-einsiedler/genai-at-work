# Labour-market page on the T3 record v3: what was done and what to look at

4 December 2026. The labour-market page (`dashboard/labor_market.html`) and the Database page's labour-market list are
built from the v3 record (`labeling/t3/v3/`) instead of the v2 first-pass enrichment. Nothing in v3 has been checked by a
person. The numbers below are those of the build after the review of the pull request (the same day); earlier passes of
this note gave other counts.

## What changed

- **Build:** `scripts/dashboard/build_labor_market_data.py` reads `v3/papers.csv`, `v3/estimands.csv` and `v3/results.csv`.
  Bibliographic fields (doi, authors, date, link) and the named exposure measure come from the v2 tables; what they leave
  empty comes from `labeling/t3/v3_paper_meta.csv`, the screening pool's fields for the 207 generative-AI records of v3
  (`scripts/dashboard/t3_paper_meta.py --v3`, run where the pool file is). Every study on the page now has authors, a date
  and a link.
- **Scope**, in this order: generative-AI papers (`ai_scope`), primary empirical, the hand review (`genai_review.csv`), the
  record's own fit (`fits == yes`), `ai_role == production_technology`, no thesis, at least one result, and the sample-size
  rule (200 individuals or fewer). 207 GenAI records → 22 not primary empirical, 63 left out → **122 studies** (112
  before). Of the 63: 26 by the hand review (2 of them earlier versions of a study on the page: the published
  peer-reviewed version is kept, else the newest; the user, 4 Dec 2026), 31 by the model's fit label (29 `no`, 2 `partly`), 2 by the model's `ai_role`
  label, 4 by a rule (2 without a result, 1 thesis, 1 small sample). The data file says who left each study out
  (`meta.excluded_by_source`), and the page's scope note says that the 33 left out by the model's labels have not been
  reviewed by a person.
- **Findings** are the results v3 marks as main (`is_main`): 496 in the 122 studies, of which 475 are on the page, each
  with its estimand's polarity, job scope, effect scope and channel. Seven studies have no main finding on the page (six
  have no main result in v3, one lost its only one to the evidence rule); the page and the Database list say so.
- **Evidence rule** (Johanna's of 3 Dec, kept as it is for v3 by her decision of 4 Dec): a finding is left out when its
  quote is not found in the paper's text (13); a number is held back when the quote does not contain it (202), or when its
  printed sign differs from the text (5). 246 findings show a number, 207 have it held, 22 have none. That the number
  stands on the cited page does not release it; the review list says so per row (`number_on_cited_page`: 169 of the 207).
  No table location is shown as a quotation. Both lists are in `labeling/t3/genai_evidence_review.csv`, which the build
  rewrites (the v2 list had no decisions filled in).
- **Not an effect of AI:** 8 main results in 3 papers are the coefficient of another variable (remote work, routine tasks)
  and are off the page; "non-routine" and an exposure that names AI itself are not caught.
- **Countries:** one country a study, or "Multi-country" when a study names more than one country or a region (also beside
  one country: "United States" with "global" is a global platform). A region is no country ("Europe", "European Union",
  "America"). 57 studies are of the United States alone, 35 are multi-country, 3 name no place. The tile counts the
  distinct countries with a single-country study (19). The full lists are in the data file (`countries_named`,
  `regions_named`); the tables of the AI chat use them.
- **Labels** added for v3 codes: government surveys and census, "not stated in the paper", platform tenure, pre-trends
  "no" and "result not reported".
- **Controls and robustness:** "How the studies deal with confounders" in Section 04, with six bars from the v3 full-text
  reading (confounders controlled for, remote work, fixed effects, pre-trends test, robustness checks, whether the results
  hold) and the detail behind a fold. A click lists the studies in Section 05. The same fields are on the Database cards
  and filters. An empty list in v3 is shown as "none stated / none / none reported", or "not applicable" in a study
  without a regression; remote work follows the same rule (23 studies not applicable, 85 not controlled, 16 controlled or
  tested).
- **Sections of the page:** 01 what has been studied; 02 what the studies find (core outcomes, automation against
  augmentation, wages by channel, career stage, scale or data type); 03 reorganisation of work; 04 entry-level against
  senior work (the bars, the slice with **"Only studies that…"** checks, the timeline, the confounders); 05 the study list.
  Section 02 leaves out the 23 cross-sectional studies by default ("Design"); the home page's chart counts all designs.
- **Reorganisation of work (Section 03):** 17 studies as dots in five groups (new tasks 0, rebalancing 5, exposed tasks
  shrinking 4, shift toward AI or higher-value work 3, other 5). The 17 studies v3 tags as task shift have a kind and a
  one-line summary written from the v3 findings by a model (`labeling/t3/v3_task_shift_kinds.csv`); the group of the chart
  (`group` in the same file) was assigned by hand, and one study coded under labor demand (*Winners and losers*) was added
  by hand. The page says so.
- **By hand:** ten rows in `labeling/t3/v3_corrections.csv` set the direction (and for one paper the career stage) of 8
  results; 6 of them are on the page (the other two have no quote in the record and are left out). The page's scope note
  gives the count.
- **An agent's reading of the entry-level debate, checked against this data.** Holds: juniors lose and seniors gain (entry
  16 loss / 4 gain of 34 studies, senior 10 gain / 1 loss of 19); the pattern does not vanish in the 7 studies that address
  remote work (4 loss, 2 no clear change, 1 mixed); most entry-level studies have data into 2025–26 (25 of 34); register
  data (public admin) are more mixed (2 loss, 2 gain, 2 no change, 2 mixed of 8). Does not hold: its proposed fix for
  *The Broken Ladder* would have counted the remote-work coefficients (−0.94 to −1.57 pp) as an AI effect on juniors; the
  paper's AI coefficients are small and not significant, and its point is that remote work, not AI, explains the decline.

## To look at in more detail

1. **Who is in and out.** 105 of the 112 studies stay, 19 are new, 7 leave:
   - Leave: *Who Adopts Matters* (fit: no), *Longitudinal Trend Analysis of Data Science … Skills* (v3: not generative
     AI), *From ITES to IBS in India* (not primary empirical), *The impact of artificial intelligence on labor demand*
     (a thesis), *Augmentation or overwhelm?* (no result), *Organizational Technology Ladders* (adoption or use only),
     *Focused and panoramic perspectives on the future of work* (fit: partly).
   - New (19): mostly papers v2 coded as AI in general that v3 codes as generative AI, plus papers screened on 4 Dec.
2. **`fits = no` decides 29 exclusions** (and `partly` 2). Kept for now by the owner's decision of 4 Dec; the page says
   these are the model's labels. A person should read those 31, and the 2 left out by the `ai_role` label.
3. **The grey "mixed or descriptive" share is large** in Section 02 (26 of 50 employment studies by default, 29 of 55
   with all designs; 53 of 98 studies with a core finding). A study counts as mixed when its main findings point different
   ways, and v3 lists more main results per study (4.2 against 3.9 under v2). Worth deciding whether a study should be
   placed by its headline result instead, or the bar split by finding again.
4. **"Reallocation or descriptive" is frequent** among core findings (76 of 342), and 5 findings have no direction for
   workers (4 with an unknown polarity, 1 not determined). Check a sample: some may be levels or shares that v3 reads as
   descriptive where v2 gave a direction.
5. **Quotes on the cited page: 84.2%** (400 of 475; 90.5% under v2).
6. **Held numbers.** 207 of the 453 findings with a number are shown without it, most of them table results whose quote is
   a sentence that does not repeat the cell. 169 of those numbers are found on the cited page. A rule for table results
   (for instance: the number stands in the printed cell and on the cited page) would release them; that is a decision for
   a person, and the list is `labeling/t3/genai_evidence_review.csv`.
7. **Entry-level section.** 34 studies now have a core entry-level finding (18 before); check that the gain is v3 reading
   more groups rather than reading `all_workers` results as junior.
8. **"Other" is the largest control and fixed-effect category** (36 and 54 studies). v3 keeps the paper's own terms in
   `v3/specifications.csv` (`controls_other`, `fixed_effects_other`); harmonising them would split "other" into named groups.
   Likewise "other sample or data" (65) is the most common robustness check and covers many kinds of check.
9. **Polarity of shares and ratios.** v3 often codes a junior share or a senior-to-junior ratio as "descriptive". Eight such
   results are corrected by hand; a rule (a fall in the junior share of hires or postings is a junior loss) would catch the
   rest, but must not catch a coefficient on another variable (see *The Broken Ladder*).
10. **Probable duplicates, counted as two studies each** (not merged; for the owner): `91d34aa18ba3` and `d4c871c0b545`
    (the same authors and data, a 2024 and a 2026 version; both in "Rebalancing" of the task chart), and `204655ba5d96`
    and `d3667fda83a6` (the same two authors, the same data period).
11. **Findings without an estimand.** 8 findings in 6 studies are linked to no estimand in v3, so they have no channel, job
    scope or seniority definition. The page names them ("Not linked to an estimand") where a slice would show an empty row
    and says how many are in neither channel bar.
12. **Spot checks of scope.** Some kept studies read like methods or other-topic papers, e.g. *Partial Identification with
    Multiple Nonlinear Measurements of a Latent Regressor*, *AI Exposure and Housing Markets*; worth a look at whether each
    is a labour-market study of AI.
13. **Unsettled labels.** 132 label cells across the 804 records have no majority (`v3/labels_runs.csv`, status
    `unsettled`), 20 of them in 19 of the page's studies; the page uses the first reading for them.
14. **The task chart's groups** are a hand reading of model-written summaries. The spec
    (`team_notes/t3_v3_extraction_spec.md`, section 6) names studies in it that are not a change in the tasks of a job.

## What v3 has that the page could add

- **Controls and fixed effects per specification** (`v3/specifications.csv`), with the preferred specification marked.
- **Numbers with their kind, unit and uncertainty** (`kind`, `value_num`, `se`, `ci_low`, `ci_high`, `p_value`): enough to
  bring back the range of estimates in the hover texts, by kind and sign convention, and to compute significance from the
  numbers rather than read it.
- **Paired junior/senior results** (`paired_result_id`): a direct junior-versus-senior comparison in Section 04.
- **Shock date and months of data after it** (`shock_date`, `post_shock_months`): separate early readings from long panels.
- **The contrast of each estimand** ("top against bottom quartile of exposure", "per standard deviation"), for the hover texts.
- **Every country and region a study covers**, for a map or a region filter.
- **Not yet in v3: `methods_summary`**, the paragraph for an informed lay reader. It was planned as a fourth call per paper
  (`team_notes/t3_v3_passes.md`) and has not been run.
