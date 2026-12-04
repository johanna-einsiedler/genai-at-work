# Labour-market page on the T3 record v3: quick pass and what to look at

4 December 2026. The labour-market page (`dashboard/labor_market.html`) and the Database page's labour-market list are now
built from the v3 record (`labeling/t3/v3/`) instead of the v2 first-pass enrichment. This was a quick pass: the page keeps
its sections and charts, and v3 fills the fields they already read. Nothing in v3 has been checked by a person.

## What changed

- **Build:** `scripts/dashboard/build_labor_market_data.py` reads `v3/papers.csv`, `v3/estimands.csv` and `v3/results.csv`.
  Bibliographic fields (doi, authors, date, link) and the named exposure measure still come from the v2 tables, since v3
  does not carry them.
- **Scope**, in this order: generative-AI papers (`ai_scope`), primary empirical, the hand review (`genai_review.csv`), the
  record's own fit (`fits == yes`), `ai_role == production_technology`, and the sample-size rule (200 individuals or fewer).
  207 GenAI records → 22 not primary empirical, 58 left out on scope → **127 studies** (112 before).
- **Findings** are the results v3 marks as main (`is_main`), 511, each with its estimand's polarity, job scope, effect
  scope and channel.
- **Evidence rule** (Johanna's of 3 Dec, carried to v3): a result is left out when neither its quote nor its number is found
  in the paper (6); a number is held back when it is neither on the cited page nor in its quote (56). Both are listed in
  `labeling/t3/genai_evidence_review.csv`, which the build rewrites (the v2 list had no decisions filled in).
- **Labels** added for v3 codes: government surveys and census, "not stated in the paper", platform tenure, pre-trends
  "no" and "result not reported", and the two fit reasons in the scope note.

- **Controls and robustness (second pass, 4 Dec):** a card at the end of Section 01, "How the studies deal with confounders",
  with six panels from the v3 full-text reading: confounders controlled for, remote work, fixed effects, pre-trends test,
  robustness checks, and whether the results hold. A click lists the studies in Section 04. The same fields are on the
  Database cards and filters, and "robustness checks" is a slice of Section 03 (the "v3 preview" labels are gone). An empty
  list in v3 is shown as "none stated / none / none reported", or "not applicable" in a study without a regression.

- **Third pass (4 Dec): the entry-level story, channels and task shift.**
  - Section 03 opens with entry-level against senior bars (and the studies that measure the gap directly), has **"Only studies
    that…"** checks (remote work, interest rates, COVID, supported pre-trends, placebo test, excluding tech, another exposure
    measure or estimator, results that hold, data into 2025–26; all ticked must hold), a **"Data until"** slice, and five
    **questions to ask** that set the slice and checks.
  - Section 02 has **"The same study, both channels"**: the 11 studies that estimate automation and augmentation side by side.
    Augmentation comes out better in 10, the same in 1, automation better in none.
  - Section 02 has **"How work is being reorganised"**: the 17 task-shift studies in four kinds (skills and tasks in job ads 6,
    freelancers repositioning 5, the mix of jobs 4, tasks within jobs 2). Kinds and one-line summaries are in
    `labeling/t3/v3_task_shift_kinds.csv`, written from the v3 findings by a model.
  - Build: theses (as T1's document check) and papers with no result are left out (124 studies); results whose treatment is
    not AI (remote work, routine tasks: 8 results in 3 papers) are off the charts; numbers whose printed sign differs from the
    text are held back (5); ten results are corrected by hand in `labeling/t3/v3_corrections.csv`.
- **An agent's reading of the entry-level debate, checked against this data.** Holds: juniors lose and seniors gain (entry
  16 loss / 3 gain studies, senior 9 gain / 1 loss); the pattern does not vanish in the 6–7 studies that address remote work;
  most entry-level studies have data into 2025–26 (24 of 33); register data (public admin) are more mixed. Does not hold: its
  proposed fix for *The Broken Ladder* would have counted the remote-work coefficients (−0.94 to −1.57 pp) as an AI effect on
  juniors; the paper's AI coefficients are small and not significant, and its point is that remote work, not AI, explains
  the decline. Its two AI results are now entry-level "no clear change"; the remote-work ones are off the charts.

## To look at in more detail

1. **Who is in and out.** 107 of the 112 studies stay, 20 are new, 5 leave:
   - Leave: *Who Adopts Matters* (wage compression), *Longitudinal Trend Analysis of Data Science … Skills*, *From ITES to
     IBS in India*, *Organizational Technology Ladders*, *Focused and panoramic perspectives on the future of work*. Check
     each against v3's reason (fit, scope or `ai_role`).
   - New (20): mostly papers v2 coded as AI in general that v3 codes as generative AI, plus papers screened on 4 Dec. All
     20 lack authors and date, because `scripts/dashboard/t3_paper_meta.py` needs the screening pool file, which is not in
     the repository.
2. **`fits = no` decides 29 exclusions** (and `partly` 2). The v3 README says whether `fits = no` excludes a paper is not
   decided. The page applies it for now; a person should read those 31.
3. **The grey "mixed or descriptive" share is large** in Section 02 (e.g. 29 of 55 employment studies; 52 of 95 core
   studies under v2, 56 of 99 under v3). A study counts as mixed when its main findings point different ways, and v3 lists
   more main results per study (3.4 against 2.8). Worth deciding whether a study should be placed by its headline result
   instead, or the bar split by finding again.
4. **"Reallocation or descriptive" doubles** among core findings (75 against 31), and 3 findings have an unknown polarity.
   Check a sample: some may be levels or shares that v3 reads as descriptive where v2 gave a direction.
5. **Quotes on the cited page fall to 82%** (90.5% under v2). v3 takes many numbers from tables, where the quote is the
   cell's location and the check is whether the number is on the page. The tile's wording may need to say "quote or number".
6. **Countries.** v3 names every country a study covers (one lists 163) and, where it names none, regions ("global",
   "Asia"). The page still reads one country or "Multi-country", as with v2; the full lists are in the data file
   (`countries_named`, `regions_named`) but not shown.
7. **Entry-level section.** 33 studies now have a core entry-level finding (18 before); check that the gain is v3 reading
   more groups rather than reading `all_workers` results as junior.
8. **"Other" is the largest control and fixed-effect category** (36 and 55 studies). v3 keeps the paper's own terms in
   `v3/specifications.csv` (`controls_other`, `fixed_effects_other`); harmonising them would split "other" into named groups.
   Likewise "other sample or data" (65) is the most common robustness check and covers many kinds of check.
9. **Polarity of shares and ratios.** v3 often codes a junior share or a senior-to-junior ratio as "descriptive". Ten such
   results are corrected by hand; a rule (a fall in the junior share of hires or postings is a junior loss) would catch the
   rest, but must not catch a coefficient on another variable (see *The Broken Ladder*).
10. **Comparison rule for the two channels.** "Mixed" is ranked with "no clear change"; a study with mixed automation and
   gain augmentation counts as augmentation better. Worth a person's look at the 11 rows.
11. **Evidence rule and tables.** Five of *The Broken Ladder*'s table results had been left out because their number was not
   found in the page's text layer; tables often extract badly, so "number on page" undercounts for table results.
12. **Spot checks of scope.** Some kept studies read like methods papers, e.g. *Partial Identification with Multiple Nonlinear
   Measurements of a Latent Regressor*; worth a look at whether it is a labour-market study of AI.
13. **Unsettled labels.** 132 label cells across the 804 records have no majority (`v3/labels_runs.csv`, status
   `unsettled`); the page uses the first reading for them.

## What v3 has that the page could add

- **Controls and fixed effects per specification** (`v3/specifications.csv`), with the preferred specification marked.
- **Numbers with their kind, unit and uncertainty** (`kind`, `value_num`, `se`, `ci_low`, `ci_high`, `p_value`): enough to
  bring back the range of estimates in the hover texts, by kind and sign convention, and to compute significance from the
  numbers rather than read it.
- **Paired junior/senior results** (`paired_result_id`, 93 pairs): a direct junior-versus-senior comparison in Section 03.
- **Shock date and months of data after it** (`shock_date`, `post_shock_months`): separate early readings from long panels.
- **The contrast of each estimand** ("top against bottom quartile of exposure", "per standard deviation"), for the hover texts.
- **Every country and region a study covers**, for a map or a region filter.
- **Not yet in v3: `methods_summary`**, the paragraph for an informed lay reader. It was planned as a fourth call per paper
  (`team_notes/t3_v3_passes.md`) and has not been run.
