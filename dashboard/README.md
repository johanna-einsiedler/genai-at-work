# The evidence dashboard

A static page over a **Metalens release** of the extraction dataset: `index.html`, `css/`, `js/`
(D3 v7 and the Metalens dev kit `lib/metalens-dash.js`), and the release it reads in
`data/<release>/` (`release.json`, `tables/<unit>.json`, `evidence.json`), named in
`data/config.json`. Every mark is a row of the release; hovering shows the paper, the
verification status and the quoted passage with the number highlighted; clicking pins it under
the figure. The page fetches, so it needs an http server:

    python3 -m http.server 8080 -d dashboard      # then http://127.0.0.1:8080

## What it shows

`index.html`: a short introduction, an overview (studies, years, tasks and estimates, counted from
the release; a description of the studies; links to About and Methods), then the papers by task,
research design, AI role or participants. "All papers" shows one bar per category; "Papers over
time" shows all papers per publication year, then one small panel per category with at least
`MIN` (5) papers, the smaller categories named in a note. A short interpretation follows either view.

`analysis.html`
1. The corpus: tasks × AI role, who did the tasks, their expertise, research design.
2. Effects on performance, people with the AI against people without it: the number of studies (or estimates) by
   direction and task type, the pooled estimates, and the headline estimates in percent as a forest strip.
3. Who benefits: the estimates reported for a part of the sample. Skill and experience: one comparison per study and kind
   of outcome (the headline measure where there is one); pairs of group levels in one unit as dumbbells, each row on its
   own scale, interactions and differences in a closed table (23 Nov 2026). The Gini of gains across a paper's subgroups
   is removed (23 Nov 2026).
   "Effects over time" (charts/over-time.js, 23 Nov 2026): the strip's time-saved and output-quality estimates at the date
   their paper appeared (`studies.json` date; a year alone sits mid-year, hollow) or the month the study started
   (`period_start_year/month`), each year's median as a line; the paragraph compares the earlier and later half.
   The pooled card folds its table and ends with a method fold that follows the estimator switch.
   Every figure opens with one paragraph of findings (`findings()` in charts/shared.js), computed from the rows it draws,
   so it follows the filters, the view switches and each new release; no model writes it.
   Each of the three sections opens with a **model-written overview** (`js/synthesis.js` over `data/<release>/synthesis.json`,
   24 Nov 2026): four to eight sentences, each with its citations as chips (a study opens its page, an estimate shows
   its row's tooltip, a figure scrolls to it), a status line, and a fold with the changes since the previous release
   sentence by sentence (unchanged / strengthened / weakened / reversed / new, with the two numbers), what changed in
   the inputs, and the previous text. `scripts/analysis/section_summary.py` writes it: `--dump` opens the page headless
   and reads `window.__sections` (every `findings()` call registers its paragraph and the numbers it drew, so the model's
   input is the figures' own text and data in the default view), `--write` makes one call per section over those plus
   the study summaries (`labeling/split/<rid>/summary.json`) and the previous version, checks every number and citation
   in code (one retry, then the figures' paragraphs stand in), and stores `labeling/synthesis/<section>/<release>.json`;
   `--bundle` copies the current records with the previous text into the release folder. `analysis.html?release=<folder>`
   shows another release folder under `data/`; the five earlier pilot releases were removed on 30 Nov 2026 (the overviews'
   earlier versions stay in `labeling/synthesis/`, which is what the change fold reads).
   Since 3 Dec 2026 every numbered section opens with **three points** instead of a paragraph (exactly three statements,
   each checked like a sentence of the paragraph was), for all six sections; they are written again for each release.
   A section whose first figure counts studies by the direction of the effect says those counts first, for the outcome
   the figure opens on (the dump records it as `opens_on`; prompt b368cb4ee7, under which "Effects on performance" was
   rewritten; the other five sections stand as written under b21d98b360 until the next release). The page puts the main
   numbers of each point on a shade (`mainNumbers()` in js/synthesis.js reads the sentence: a percent, a signed value,
   "12 of 23" or a count is shaded; a count of studies given as support, a year or a p-value is not).
   In "The corpus", the chart of tasks by AI role shows a cell's studies on hover and, pinned, lists them as links to
   their pages with the passages folded below; its timeline has a handle at each end (first and last year shown) and
   opens on every year. The comparison of two groups in "Effects on performance" is a row of pairs, each group under
   a small drawing (`ICON` in js/main.js), a trial of 3 Dec 2026.
   Later on 3 Dec 2026 (the user): "Effects over time" is the page's second section, before "Effects on performance". The
   page opens with one paragraph on the whole of it (`overview()` in js/main.js, `#overview`), computed from the release:
   studies, papers, years, tasks, the studies by direction for time saved and output quality, the pooled time saved. The
   direction figure has one setting, "Estimates": one per study and outcome kind, or the headline estimates; the choice
   of all main-specification estimates is gone. Counting studies, its totals are studies, each once over all its types of
   task (as the over-time figure counts: 40 of 60 for time saved), while the chart, drawn by type of task, shows a study
   in every row it covers (69 entries).
   **Release `dashboard-pilot-fac17111-v6` (3 Dec 2026, the user: "push the updated data to the dashboard", flagged
   papers too):** 175 papers, 112 of the first pool (its six newly extracted ones in, the three the document check took
   out gone) and 63 of the widened search (ids `nd…`), which enter a release for the first time. The widened papers'
   records were copied into `labeling/split/`; their authors, venue and kind of document come from OpenAlex
   (`scripts/screening/widened_meta.py` -> `screening/scopes/no_design/release_meta.jsonl`, read with the pool by
   `common.load_papers()`). Not in yet: 9 widened papers whose PDF lies on the external drive (the engine needs the
   file), 8 whose task labels were still in a batch job, 8 with every arm on AI (the automatic filter), and four
   records that are another report or the wrong file (`same_study.py`). A release that adds papers: move stale
   files out of `labeling/metalens/import_pilot/`, import the new papers (`build.py --ids`, or several importers on
   separate lists; about a minute a paper), `build.py --no-import` to cut, then the sidecars in the order of the
   1 Dec note, `paper_pages --ids`, `screening_flow`, `section_summary --dump --write --previous <last> --bundle`.
   Two records with one DOI share one paper in the engine, which keeps the first one's title: correct it with
   `PATCH /api/documents/<id>/paper` before cutting, or the page finds no id for the paper. v4 and v5 were cut
   and replaced the same day (a wrong-file record, then those two titles) and are not on the site.
   **Release `dashboard-pilot-fac17111-v7` (3 Dec 2026, evening, the user: "can we add these?"):** 191 papers, 111 of
   the first pool and 80 of the widened search: the 17 that v6 lacked (9 with the PDF on the external drive, 8 whose task
   labels were outstanding; the labels came from live calls, the batch job was cancelled). One of the 17, Hamza, Siemon &
   Awan (2026), was in the releases up to v6 under a wrong name: the first pool's record `0e925a5517f8` (Ragkhitwetsagul et
   al., "AIDev") had that paper's PDF under it. On the user's decision the widened record `nda42173426e` replaces it
   (`WRONG_FILE` in `scripts/extraction/same_study.py`); the old record's study page is gone. The engine holds one
   document per PDF in a dataset: a second import of the same file reports "imported" and stays outside the dataset, so
   count the documents after an import. The funnel on the Methods page counts this record out at its step "Check
   after extraction" (since 4 Dec 2026; before, a closing note said so).
   **Release `dashboard-pilot-fac17111-v8` (4 Dec 2026, the user's review of the flagged papers):** 168 papers, 105 of
   the first pool and 63 of the widened search. 23 papers of v7 left: the user read 23 of the 59 flagged papers and
   excluded every one (two after checking the written rule: a study with exactly 200 people, and one whose workers are
   10 authors), and decided that a paper its record flags on a criterion is excluded without a reader (8 more). The
   list is `labeling/review_flagged/excluded_after_extraction.csv` (31 papers, 23 of them in v7), read by
   `same_study.EXCLUDED_AFTER_EXTRACTION`. Papers flagged only by the judge or for a possibly mis-extracted headline
   number stay in (28, still on the review page). To take papers out of a release: delete their documents in the
   engine's dataset, move their import files out of `labeling/metalens/import_pilot/`, then cut and rebuild as above.
4. Methods and status, the citation from `release.json`.

`papers.html` (the Database tab, "Database of studies"): first the experimental studies (`js/papers-page.js`): a search,
filters by task type, research design, data source, level (the unit of analysis) and peer review, and the studies grouped either by
task type (the default) or A–Z by the first author. Each group is a tile; a tile opens a panel of study cards
(`studyCard` in `js/study.js`: title linking to the study's page, task types, the coded design facts, journal, peer
review, DOI). A study with several task types is in each of their panels; `papers.html#p-<rid>` opens a panel holding
that study. Then the adoption telemetry providers and the exposure indices (`js/sources.js`, which also fills the
`[data-count]` spans of the Methods page).

`papers/<rid>.html`: one page per study. Its top (3 Dec 2026): a row of section buttons with a link back to the Database
(`papers.html#p-<rid>`) and the four numbered sections; "Overview", the Database card of the study (`#overview`, filled by
`js/study-results.js` with `studyCard` without its title) with the record's other design facts (`dl.db-more`, written by the
generator) under the card's; then "Summary" and "Abstract from the authors" under headings of their own. Built by `scripts/dashboard/paper_pages.py` from the
headline-estimate trial (`labeling/headline_plan/trial_<rid>.json`), the split record and the
O*NET pass (`labeling/split/<rid>/onet.json`): the study's design facts; its tasks with their
label, occupation and O*NET work activities; the tripartite graph of tasks, outcome-category
units and arms; the decision per unit (rule (i)–(iv)); each unit's level of analysis, estimand
and arms; the abstract's claims with every number traced to a printed cell or a formula over
printed cells checked in code; the discussion's claims for units the abstract leaves out; the
passages a reader needs to judge each task; the appendix pointers; the decision tree
(`img/main_estimate_tree.png`), and the study's tasks, arms and main estimates as reported from the
release, one table per treatment arm with the quote tooltips (`js/study-results.js`, the renderer
shared with the index in `js/study.js`). `papers/pages.json` lists the pages; the index links to
them. Rebuild with

    python3 -m scripts.dashboard.paper_pages

## Where each number is computed (30 Nov 2026)

Two levels, each in one place.

**One estimate.** `scripts/dashboard/estimates.py` derives everything that follows from a single reported estimate and writes
`data/<release>/estimates.json`: the row's role, whether it compares people with the AI against people without it, the
reference arm's mean and where it is from, the percent change against the reference arm (the ladder in the script's
docstring), the standardised difference, the paper's test and the direction, and the log response ratio with its variance.
It also lists the arms in which no person did the work. The page (`js/derive.js`, which only joins tables) and the pooled
model both read it; no other file derives a number from an estimate. Run it after every change to the release or to a
sidecar it reads (`ref_means.json`, `headlines.json`, `task_types.json`, `exclusions.json`), then rerun `meta.py`. One
input lies outside the release: the t or z statistic a paper prints, read from `labeling/split/<rid>/estimates.json` (the
release rows do not carry it; without that folder the 14 estimates whose variance rests on it have none). The file names
its release and the number of result rows it was built for, and the page refuses one that is not of its tables.

Rules added on 30 Nov 2026, after a review of the script (each stated in its docstrings and on the Methods page): a
comparison counts as AI against no AI only if its own arm had the AI; where the record holds both arms' means the effect
is held against them (the sign of a difference printed as a magnitude, a factor of a hundred between a proportion and a
percent, an adjusted coefficient or a ratio that contradicts the means set aside); an effect size without a sign takes
its side from the means or has none; an outcome with no better direction (`neutral`) keeps its numbers as printed and is
left out of the figures of better and worse; an interaction term has no direction; the two arms' means give a percent
change whatever the paper's own effect size; a count model's coefficient and an effect on the inverse hyperbolic sine go
down the log rung, a logit's or probit's gets no percent from the coefficient; a rating, a time of day and a score are no
ratio scale, a share in percentage points is.

Added on 1 Dec 2026, with the records extracted under the current prompt: a coefficient or a difference whose scale pass 3
coded as `percent` (in percent of the reference level; 208 estimates of 9 papers) is read as a percent change and never
divided by a mean; the code is read from `labeling/split/<rid>/estimates.json` beside the printed test, because the
release row carries the scale only as its units and "percent" there is also an outcome that is itself a percentage. A
reference mean that is the outcome before the treatment is the denominator of a coefficient, and the other arm's level
only in a before-and-after comparison. `scripts/dashboard/descriptions.py` writes `descriptions.json` (the tooltips' task
and outcome descriptions, from pass 2); `build.py` runs it.

Two rules of 1 Dec 2026 (the user). A comparison whose own arm had no AI and whose reference arm had it (a ban, a
withdrawal, a no-AI group set against the AI group) counts as AI against no AI, read the other way round
(`estimates.reversed_contrast`; the row carries `reversed`, the page lets the two arms change places): turned round where
pass 3 says the printed number is the effect of removal, as printed where it says the effect of the AI, by the two arms'
levels where the row has no effect of its own; a row with an effect and no word on its sign is not counted. A hand
correction can supply the word or an arm's AI role (`labeling/split/fixes.jsonl`, kinds `row` and `arm`). A pooled entry
counts, as a bundle of the paper's tasks, for the kinds of outcome no task entry of the paper has an estimate of
(`task_types.json` `counts_for`, written by `task_types.py`, read by `estimates.py` and `js/load.js`).

A study's peer-review status is a study field of `studies.json` (`fields.peer_reviewed`, written by
`scripts/dashboard/peer_reviewed.py` from the pool record's venues and document types; `build.py` runs it after the
sidecar): it feeds the comparison "peer reviewed vs not peer reviewed" and the sample chart of that name.

The section "Expertise" (a static pilot picture on 30 Nov 2026, a figure of the page since 1 Dec 2026) asks one question two
ways: within a study, the effect of the AI for the lower- and the higher-skilled group of the same sample, each as a share of
the study's larger effect; across studies, the percent change in studies with expert samples against studies with
non-expert samples, for time saved and output quality. One mark per comparison or unit, a large marker at each row's median;
hovering a mark of the first strip joins it to the same study's other group.

**One figure.** What a figure counts or summarises over the estimates is in one calculation module, apart from its drawing:

| figure on `analysis.html` | calculation | drawing |
|---|---|---|
| Tasks and the role the AI played; studies by sample and design | `js/calc/corpus.js` | `js/charts/corpus.js` |
| Number of studies finding a positive or negative effect | `js/calc/direction.js` | `js/charts/direction.js` |
| Pooled estimates | `scripts/analysis/meta.py` → `meta.json` | `js/charts/pooled.js` |
| Change against the reference arm, in percent | `js/calc/percent.js` | `js/charts/percent.js`, `forest.js` |
| Studies by direction of the effect, as they appeared | `js/calc/over-time.js` | `js/charts/over-time.js` |
| Who benefits (skill and experience, occupation, other splits) | `js/calc/who-benefits.js` | `js/charts/who-benefits.js` |
| Expertise and the AI: within a study and across studies | `js/calc/expertise.js` (over `who-benefits.js` and `direction.js`) | `js/charts/expertise.js` |
| Task complexity and the effect of the AI | `js/calc/complexity.js`; positions from `scripts/dashboard/complexity_data.py` → `complexity.json` | `js/charts/complexity.js` |

`js/calc/common.js` holds the rules several figures share: which estimates are the headline ones, the direction of a
study's estimates counted once, the median. `js/charts/shared.js` holds what the drawings share (legends, tooltips, the
findings paragraph). Parked figures, not on the page but kept running: `js/charts/other-comparisons.js` (comparisons that
are not AI against no AI) and `js/charts/belief.js` (a visitor's prior against the pooled evidence).

The corpus's two occupation figures (`js/charts/occupations.js`: the bars of studies against jobs, and the scatterplot of
4 Dec 2026) read two small files under `data/reference/`, neither of which `build.py` writes. `oews_may2025_major.json`
(US jobs by SOC major group) was read from the BLS table by hand. `occupation_measures_major.json` (exposure and each
provider's share of US use, by the same 22 groups) is cut from the Adoption page's panels: **run
`python3 -m scripts.dashboard.occupation_measures` again whenever `data/adoption/exposure_panel.json` or
`data/adoption/adoption.json` is rewritten** (`scripts/exposure/build.py`; `scripts/dashboard/update_adoption_data.py`,
`align_window.py`, `adoption_fixes.py`), and commit the result. `--check` writes nothing and exits 1 if the committed file is
not what the panels give; the script stops if a panel lacks one of the 22 groups, a value, or a provider's release or
period. The scatterplot draws its line and Pearson's r only when the dots rest on at least 10 studies (`MIN_STUDIES`), and
its text gives no slope for an r below 0.2 in size (`R_FLAT`); both are set at the top of `occupations.js`.

Three aids of 1 Dec 2026 (the user), none of which computes a number. `js/rail.js`: an index of the numbered sections at the
left edge of a window of 1300 px or more (hidden on a phone; the pinned passage has the right edge, and where it pushes the
content over, the rail follows the content's left border), built from the page's own headings, the section being read marked and the track filling in with the scroll. `js/charts/motion.js`:
when the percent strip is regrouped (kinds of outcome, task types, another kind), every dot travels from where it stood to its
new line, new dots fade in and those that left fade out; nothing moves under `prefers-reduced-motion`. `js/trace.js`: one line
above the figures saying that a mark is traceable (hover and click, or tap on a touch screen, where the floating tooltip is off
and a tap pins the passage under the figure), and a tap inside a figure that misses every mark goes to the nearest dot within
24 px.

`python3 -m scripts.dashboard.snapshot --out DIR` stores what every page state shows (text, marks, the numbers each
figure registers) and `--compare A B` lists what differs: run it before and after a change to the code to see exactly
which numbers moved. `scripts/analysis/meta.py` also writes `labeling/pooled_rows/pooled_rows.csv`, the estimates the
pooled models rest on with what a reader should confirm for each.

## Pages (1 Nov 2026)

`index.html` is the landing page: an introduction, the status line, the overview figures and paper
counts in total or over time, with links on. `analysis.html` holds everything else over the release: what the evidence covers (free terms folded into "other"),
the effects in percent (the standardised panel is switched off: too few estimates carry one) and the
subgroups. `papers.html` lists the studies, `papers/<rid>.html` is one study, `about.html` is static prose.
`methods.html` (21 Nov 2026) has the search, the screening funnel (`js/methods.js` over `data/screening.json`, which
`python3 -m scripts.dashboard.screening_flow` writes from the same files as Figure 1: rerun it after any screening
change) with a description of each step, and the extraction workflow, whose release counts come from `data/config.json`.
`screening.json` also carries the search as it ran (the terms of `T1.primary` from `scripts/search/blocks.json`, the records
per source, the de-duplication counts) for the Search fold. Every funnel step and extraction step with a paragraph in the
paper has a "More details" fold holding that paragraph (funnel: `<details>` in the step's template; extraction: one panel
under the cards, `template[data-more]`); each checked step's validation numbers sit in its review's column (`dl.funnel-checks`).
These texts and numbers are copied from the paper's Methods by hand: update them when the paper changes.
**Marks that count studies** (the user, 5 Dec 2026): `studyTips(tips, model)` in `js/charts/shared.js` wraps the dev kit's
tips on the Experimental Evidence page. A description that carries `studies` (`describeCount` builds it from the study
names and the rows' `study`) is pinned as one bullet a study: the name (author and year) as a link to the study's page and,
under it, that study's own passage (at most two, drawn by the dev kit a study at a time). On hover such a mark lists the
studies and shows no passage. So a row handed to `describeCount` must name its study (`{ unit, row, study }`), and all of
a mark's rows are passed, not the first three. Marks of one estimate are untouched. Also since that day: the Home tile, the
Database count and the "Find studies" count say studies and count them (165 where the release's 166 papers with a work task
hold two reports of one study); the scatter of the occupation groups (`drawOccupationScatter`) is off the page, its code kept;
the tiles at the top of the labour-market page are gone.
Since 5 Dec 2026 the page has two parts, each opened by a `.part-head`: the two literature reviews (the experiments and
the labour-market studies) and adoption and exposure. The reviews share **one overview** (the user, 5 Dec 2026: the method is
more or less the same): `js/methods.js` reads `data/screening.json` and `data/screening_t3.json` (the same script and shape; a
step whose records are set aside and not excluded carries `out_word`) and draws, under each step, a bar a review, each step on
its own scale (the full width is the larger number of records entering the step; the user, 5 Dec 2026), experiments in blue (`.t1`) and labour-market studies in ochre (`.t3`), then a row a review (`.funnel-col`: at the left the reasons, at the right
the review's text and its check tiles; the user, 5 Dec 2026). The steps and their order are the page's: `<template data-step data-name>` holds what the reviews share, and
`<template data-review="t1|t3" data-for="<step>">` a review's own text, its fold and its validation numbers (still typed by
hand). A step is matched to the files by its id (search, abstract, retrieval, document, gate, criteria, record,
studies); where a review's file has no such step (no document check or sample-size step for the labour-market studies) the
page shows no bar and the template's sentence on why (with `data-inline`, in the line itself in place of "no such step").
Since 5 Dec 2026 (the user) the labour-market studies' generative-AI label of the record counts in the step "Criteria at
full text" (its reasons read "not about generative AI: …"), as generative AI is one of the criteria in the experiments. The labour-market file
comes from the T3 pool, the abstract and full-text decisions, the v3 record and the labour-market page's data file: rerun
`screening_flow` after `build_labor_market_data.py` as well. Slides for a talk come from the same two files (and `scripts/search/blocks.json`):
`python3 -m scripts.dashboard.slide_figures` draws the flow of each review, the experiments' search (sources and
example terms), their screening step by step and their extraction on one example (Noy and Zhang 2023) (16:9, HTML, PNG and PDF in `team_notes/slides/`). The numbers the page's text quotes are not typed by hand: both
files carry `counts` and `search`, and `js/methods.js` fills every `<span data-n="t1.…">` or `<span data-n="t3.…">` from them
(the number typed in the page is the fallback).
The navigation since 3 Dec 2026: Home, Experimental Evidence, Adoption & Exposure, Database (`papers.html`, back as a tab of its
own after a day folded into the Methods page), About, Explore with AI, Methods, and as its last item "Feedback"
(`a.nav-cta`, a filled button since 5 Dec 2026; "Sign up for updates" before), which opens the Google Form "Feedback, Requests
& Mailing List" in a new tab; `paper_pages.py` writes the same navigation
into the study pages. Two tabs left it that day. **Taxonomies** is the last section of the Methods page (`methods.html#taxonomies`):
the tree is `js/taxonomy.js`, the three tables are the fragment `taxonomy_tables.html` that `taxonomy_page.py` writes and the
section fetches when its fold is opened; `taxonomy.html` only sends old links there. **Feedback** (`suggest.html`, the Google
Form for suggesting a paper, "Suggest a paper" until 23 Nov 2026) is no longer linked: the navigation's Feedback button
opens the joint form for feedback and updates; the page stays at its address.
Every page shares the navigation and the password curtain.

## Pooled estimates

`python3 -m scripts.analysis.meta` writes `data/<release>/meta.json`. Only one kind of measure is pooled at a time
(time taken, output count, pass rate, ... within the time and quality outcomes; neutral-direction rows and other
outcome kinds are not pooled; the user, 22 Nov 2026). The rows are the main full-sample estimates on the ratio scale
with a variance: from the SE, the CI or the arms' SDs and n, and failing those from the printed t or z statistic or
p-value (a bound or stars give the largest SE the print allows). The working model is the correlated-and-hierarchical
effects model (REML) with cluster-robust CR2 standard errors and Satterthwaite df on the study; random effects, fixed
effect and the unweighted mean on the same rows change only the weights. Checks: the reported variances only, the
record's own reference means only, one estimate per study (every study kept), PET-PEESE on the reported variances,
rho 0.3/0.9, and each study left out (Cook's distance); a Bayesian check on one estimate per study. The analysis page renders it
(`js/charts/pooled.js`): an estimator switch, a figure of the pooled changes with their checks, the table, a forest plot of every pooled estimate and the leave-one-out
table per kind of measure, not filtered by the bars. `--selftest` checks the interval coverage on simulated data.

## Rebuilding the data

While the coders' dataset is not yet released on metalens.tech, the release is cut from the
model's records on the local engine (every row unverified, tier "AI only"):

    python3 -m scripts.dashboard.build            # needs the local Metalens engine on :8775

It writes the assisted import files (`labeling/metalens/import_pilot/`), imports them into the
local dataset "dashboard pilot", creates a release, downloads it into `data/`, writes
`data/config.json`, `metalens.json` (the manifest Metalens reads to list an external dashboard)
and the sidecar `data/<release>/studies.json` (the paper-level fields a release does not carry).
Then, for the new release: the sidecars (`python3 -m scripts.dashboard.task_types`, `exclusions`, `complexity_data`,
`ref_means`), `python3 -m scripts.dashboard.estimates`, `python3 -m scripts.analysis.meta`, `python3 -m scripts.extraction.subgroups`,
`python3 -m scripts.dashboard.taxonomy_page` and `python3 -m scripts.dashboard.paper_pages`; then the section
overviews, `python3 -m scripts.analysis.section_summary --dump --write --bundle` (the previous release's overview is
picked up as the version to diff against). Copy `pairwise.json`
from the previous release rather than running `pairwise --fit`: the fit rebuilds the task cards from the current
records, while the coders' pairs and the model's judgments belong to the cards as they were judged.

A new dataset imports every paper afresh, and the engine keeps the first copy of a paper it sees: `SAME_PAPER` in
`build.py` leaves out the SSRN copy of Generative AI at Work so that the NBER record stays.

When the verified dataset is released: download the release from its dataset page ("⬇ files"),
unzip it into `data/`, point `data/config.json` at the folder. No code changes.

## Publishing

`.github/workflows/pages.yml` deploys `dashboard/` to GitHub Pages on every push to `main` that
touches it. A deploy has failed twice with deploy-pages not finding the uploaded artifact (23 Nov 2026) and once
more silently (24 Nov 2026, the first push of the section overviews): when a change is not live after ten minutes,
push again (any change under `dashboard/`), or run the workflow by hand from the Actions tab (`workflow_dispatch`). To be listed on metalens.tech/dashboards, register the page's URL on the dataset
page once the dataset is public.

## The password gate

`js/gate.js` hides both pages behind a password while the pilot is not public. It is a
curtain, not a lock: GitHub Pages serves every file (the release JSON included) whatever
the viewer typed, so it keeps out casual visitors and search engines (both pages also carry
`noindex`), nothing more. The password is checked against a SHA-256 hash in the file and
remembered for the browser session.

    python3 scripts/dashboard/gate.py 'the password'   # set or change it
    python3 scripts/dashboard/gate.py --off            # open the page to everyone
