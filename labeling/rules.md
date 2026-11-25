# Decision rules

These rules settle what the variable definitions leave open. They are read verbatim by the
model, shown to the coders, and are the only place a rule lives: a disagreement is resolved
by editing this file, never by a private convention. The order in which the record is built,
and the instruction for each stage, is the Stages section of the codebook (generated from
`taxonomy.STAGES`); these rules are the detail behind it.

## Units

A paper is extracted at four levels. The **study** is the paper (one record). A **task** is a
distinct piece of work the participants performed, done by a distinct sample: the same work
given to two samples in two studies of one paper is two tasks (`S1.T1`, `S2.T1`); two pieces of
work given to one sample are two tasks (`T1`, `T2`); one piece of work scored on three
measures is one task with three result rows per arm. An **arm** is a condition of a task:
what a group of participants was given to do the work with, and who those participants are
(its sample). A **result row** is one number the paper reports for one arm, one outcome
measure, one subgroup and one horizon.

A paper with several studies that differ only in the sample (a replication) gets one task per
study. A labour-market paper (no participants doing a task) is extracted with one entry per
population an estimate is reported for, no arms, and the result rows carry the estimates; its
fields and rules are added when that tier is extracted.

**Entries that are not tasks.** The tasks table holds every entry the paper reports a contrast
for, so that its outcomes have a home, and `entry_type` says what each is: `assigned_task`,
`everyday_work` (the participants' regular work observed over a period) and `bundle` (several
kinds of work set and scored together) are work the participants did and enter the figures by
task; `pooled` (an analysis over other entries of the paper, described as "pooled over T1, T2
…"), `survey_or_test`, `ai_use_or_adoption`, `ai_only_output`, `programme_or_market_result` and
`step_or_check_of_another_entry` keep their outcomes and stay out of those figures. An entry
that is no task is still labelled by what it would be as work, so the label never carries that
judgment. (The task-label review of 24 Nov 2026 found 27 such entries among 211.)

## Which papers

Every paper that reaches extraction passed the full-text screening; the extractor does not
decide inclusion again. A paper in which no task yields a result row (the AI was only the
researchers' method, every arm used AI with no comparison, the outcomes are all outside the
review's scope) is extracted with its study fields and empty tasks, the reason in
`study_notes`; the missing rows send it to a coder.

After extraction a paper goes to a coder when its record shows any of: no task with a no-AI
reference arm (`control_type` no_ai_concurrent, no_ai_prior, no_ai_after or placebo_tool); no
`performance` outcome in any task; a `research_design` of descriptive or other, or no
identification strategy; neither `sample_size` nor any `n_arm` above 200; or the screening
judge's own flag. The coder decides the criterion in question and excludes only for a clear
reason. Every other paper is included as extracted; a random sample of them is read in full
for validation. These rules were fixed before any draw (7 Nov 2026).

## Study design

- **`research_design`** is the setting and the identification design of the paper's main
  with-versus-without-AI comparison in one field (lab, online or field RCT; pre/post with one
  group; staggered rollout; natural experiment; regression discontinuity; instrumental
  variable; observational comparison; descriptive), and **`experimental_design`** says whether
  the same people (`within_person`) or different people (`across_person`) did the work with
  and without AI. Both are coded once per paper. A paper whose tasks differ in design
  takes the design of its main comparison; the other designs are noted in the tasks'
  `task_notes`, and their result rows carry their own `contrast_type` and `estimand_type`.
- **`unit_of_analysis`** is the unit the main estimates are computed on, usually the
  individual in an experiment.
- **`sample_size`** is the analysed number of human participants in the comparison that
  establishes the AI effect, the with-versus-without-AI design `research_design` describes,
  across its tasks: not a survey, descriptive dataset or pilot reported in the same paper;
  with several qualifying studies, the largest. People, never observations, tasks or firms
  (those go in `study_notes`). `n_arm` and `n` give the arm- and row-level counts.
- **`period_start_year`**, **`period_start_month`**, **`period_end_year`** and
  **`period_end_month`** are when the data begin and end, as precisely as the paper states
  it: the year always, the month (1-12) when the paper gives it; the time of the experiment
  for a lab study.
- **`data_source`**: experimental_data = outcomes measured in the study's own experiment;
  job_postings = vacancy or posting data; worker_household_survey = a survey of workers or
  households; firm_survey = a survey of firms; public_admin_data = registers and statistics
  of a public body; private_admin_data = a firm's internal records (payroll, tickets, logs);
  ai_usage_data = logs of AI use from a provider; online_cvs = résumé or profile data;
  online_platform_data = activity on a platform (GitHub, Stack Overflow); online_freelancing_data
  = freelancing marketplaces; any other source is typed as the paper's own term.
- **`preregistered`** and **`incentivized`** are read from what the paper states (a
  registration; the payment scheme); `not_stated` when it does not say. Performance
  incentives means pay, a grade or an advancement that depended on how well the task was
  done, not a flat fee for taking part; for employees, a bonus or evaluation tied to the
  measured performance. **`vendor_affiliated`** is read by the coder from the title page
  and the funding note, which the model does not see: an author employed by, or the study
  funded or run by, the firm that makes or sells the AI tool studied.
- **`focus_topic`** and **`focus_dimension`** are what the paper's findings speak to, not
  what it mentions; the quote is the passage where the paper states its question or reads
  its findings in those terms (in the methods or results, since the introduction is withheld).

## Tasks

- **One task per distinct work × distinct sample.** Variants of the material (different
  essay prompts, different tickets) are one task. Different kinds of work (writing a memo,
  then negotiating) are separate tasks even when done by the same people in one session.
- **`task_name`** is a short, unique, descriptive name from the paper's own account
  ("drafting a legal memo", "resolving customer-support chats"), never the paper's label
  ("Task 1") alone; what participants did, when the name does not say it, goes in
  `task_notes`. The task's **`outcomes`** table lists every measure the paper reports for it with a
  contrast between arms, and its `how_measured` column says who or what evaluated the output and against what
  standard.
- **`task_label`** classifies the core activity, what the output is judged on, not the
  domain: writing a medical note is writing; diagnosing from an X-ray is classification;
  solving a coding problem is programming; answering exam questions is problem solving. The
  label follows the activity the participants performed, not the setting and not the outcome
  the study measures: freelance writing jobs whose outcomes are bids and earnings are still
  writing. Edge cases, settled by the task-label review of 24 Nov 2026: a short creative text
  (a title, a metaphor, a tagline, a pitch) is ideation when judged for the novelty or number of
  ideas, writing when judged as a text, persuasion when meant to move a reader; documentation
  with an AI scribe is writing, the scribe being the arm's `ai_role`; a vignette or business
  case scored against a correct answer is problem solving, a recommendation for a patient or
  client judged on its quality is advising; reading-comprehension questions are problem
  solving; a forum post or answer takes the label of its content (code help is programming,
  prose is writing, a recommendation is advising), whatever the outcome counts; in a reversed
  design the label is that of the work the AI replaced. Everyday work and bundles are
  `mixed_work`, with the kinds of work they contain in **`task_label_components`** (the largest
  first, at most three); where the paper reports results per kind, those kinds are tasks of
  their own instead.
- **`soc_major_group`** is the occupation the work belongs to, not the participants'
  occupation: students drafting a legal memo give Legal (23); crowdworkers writing marketing
  copy give Arts, Design, Entertainment, Sports, and Media (27); a laboratory task with no
  occupation (abstract puzzles, word games) gives `not_applicable`.
- **The four complexity fields** (model only; not shown to coders) describe; they never
  score. Write what a person had to know, how a solver would find the route, how the parts
  of the work hang together and what feedback came during the work, and what had to be
  found or brought beyond the instructions. The model's scores are given later, blind, from
  these descriptions; a coder scores the four dimensions from the paper with the rubric and
  marks the sentences each score rests on.

## Arms

- **Every task has exactly one reference arm** (`is_baseline = true`, `arm_id = C`), the arm
  the others are compared with, unless `control_type = none` (a single arm, nothing to
  compare with); a task with several reference arms (two control groups, say) names on each
  treatment arm, in **`compared_with`**, the reference arm it is compared with, empty when
  there is one. **`control_type`** says what the reference arm is, and is set on the
  reference arm only:
  - `no_ai_concurrent`: a concurrent group or condition doing the task without the AI,
    drawn from the same pool, randomized or assigned (`research_design` says which). In a
    within-person design it is the no-AI condition of the same people.
  - `no_ai_prior`: the same people or units before access: a pre-period, an own baseline,
    the not-yet-treated state of a staggered rollout.
  - `no_ai_after`: the same people or units after the AI was taken away (a ban, an outage,
    the end of access): the time or group with the AI is the treatment arm and the one
    without it the reference arm, whatever the paper calls the treatment.
  - `placebo_tool`: the comparison condition got a non-AI aid instead: a search engine,
    documentation, templates, a checklist, non-generative software.
  - `other_ai`: a different AI system or configuration is the comparison (an older model,
    no retrieval, a different prompt or interface, a non-agentic version); every arm uses AI.
  - `expert_benchmark`: unassisted experts or incumbents whose performance is the reference
    for AI-assisted others; a different population, not an assigned condition.
  - `ai_alone`: the AI's own output with no human, recorded as an arm only when the paper's
    contrast is against it; its `n_arm` is null.
  - `external_norm`: a published norm, a historical rate or a market benchmark; no
    participants.
  - Anything else is typed as the paper's own term.
- A no-AI reference arm (`no_ai_concurrent`, `no_ai_prior`, `no_ai_after`, `placebo_tool`) has `ai_role =
  none`, `ai_model = null`, `is_agentic = null`, `ai_measure = null`. A reference arm that is
  another AI or the AI alone is coded like a treatment arm in the AI stage.
- **One treatment arm per AI condition**, `T1`, `T2`, … in the paper's order: a second tool,
  a second model, a variant with a feature or prompt changed, a higher dose, each is its own
  arm. The paper's own name goes in `arm_label`.
- **Each arm has its sample**: `sample_population` in the paper's words, its
  `sample_population_type`, `sample_expertise`, `sample_representativeness`, `countries`
  and `n_arm`. In a randomized split the sample fields are the same for every arm: code
  them on the reference arm and copy them to the others. In a comparison across populations
  (unassisted experts against assisted novices, adopters against non-adopters, two firms)
  each arm describes its own people. When the paper's tasks share their arms, the arms are
  coded once and copied to the other tasks.
- **Novices and experts.** Heterogeneity of the AI effect by experience within one condition
  is a `subgroup` of the result rows, not an arm. Novices with the AI compared with experts
  without it is a reference arm of type `expert_benchmark`.
- **Subgroups are not arms.** Juniors and seniors in the same condition are one arm; their
  separate estimates are result rows with a `subgroup`. Measurement occasions are not arms;
  they are `horizon`s.
- **`n_arm`** counts the people who did this task in this arm, as stated for the analysis
  sample; null when the paper gives only a total. In a staggered rollout the reference arm's
  `n_arm` is the never-treated people when stated, else null, and the treatment arm's the
  people ever treated; the total goes in `sample_size`.
- **AI-vs-AI designs.** When every arm uses AI, the comparison arm the paper measures
  against is the reference arm with `control_type = other_ai`; the rows are `ai_vs_ai` or
  `ai_variant` contrasts, and `meets_criteria` depends on whether another task of the paper
  has a no-AI comparison.
- **Removal designs.** When the AI is taken away (a ban, an outage, the end of a trial or of
  access), the time or group with the AI is the treatment arm and the one without it the
  reference arm (`control_type = no_ai_after`), whatever the paper calls the treatment. An
  effect the paper reports as the effect of removal enters with its sign reversed, and
  `result_notes` says so.
- **Reversed designs.** When the AI does the task in place of the worker and nobody prompts
  or supervises it while the work is delivered (a chatbot counselling patients before a
  scan, an AI answering support tickets on its own), the treatment arm is `ai_role =
  ai_only`, the reference arm is the worker doing the same task without the tool, and
  `task_notes` names the worker the AI replaces. The outcomes are then usually measured on the people
  the work is for: the arms' sample fields describe them (`sample_population_type =
  recipients`, `n_arm` their number), the task's `soc_major_group` is still the
  occupation the work belongs to, and every result row says on whom it is measured
  (`measured_on`, below). The worker's own time or throughput in such a design is measured
  on the worker.

## AI as treatment

- **`ai_model`** is the exact system with its version and access route, as the paper
  states it; **`ai_role`** how it took part in the work; **`is_agentic`** whether it acted
  on its own across files and software; **`ai_measure`** how AI enters the study for this
  arm: `experimental_access` when the study gives or withholds the tool, `exposure`,
  `adoption` and `observed_usage` for designs that measure AI in the field. All four are
  coded per treatment arm; a no-AI reference arm takes `none` for the role and null for the
  rest.

## Result rows

- **One row per arm × measure × subgroup × horizon**, for every arm including the reference
  arm. A reference-arm row carries `n`, `mean`, `sd` and null effect fields. In a pre/post,
  rollout or difference-in-differences design the level the paper reports (a "DV mean", the
  pre-treatment or control-period mean) is the reference-arm row's `mean`; the treatment
  row carries the estimated effect and its own `mean` only when the paper prints a
  treated-arm level. A treatment row carries the arm's `n`, `mean`, `sd` when printed and
  the effect against `vs_arm` with its uncertainty. A sentence reporting two measures gives
  two rows; a table column per measure gives one row per arm; a figure gives a row only for
  a number the text or the figure states.
- **A performance outcome's finding type follows from its measure kind.** Code what the
  measure counts (`measure_kind`): a duration per task or work item, an output count per
  period, a throughput rate or a completion share are time taken (`productivity_time`); a
  rating on a scale, a pass, acceptance or resolution rate, or an error and revision count
  are quality (`productivity_quality`); a statistic of the spread across people (a slope by
  baseline, a variance, a correlation of grades across tasks) is dispersion
  (`performance_dispersion`). Time on an activity that is not a defined piece of work
  (hours in email, in meetings) is a work pattern, not time taken. Outcomes of the other
  classes take no measure kind.
- **Every outcome the paper measures while the treatment arm has the AI in use, with a
  with-versus-without-AI contrast, is a row**, whatever its kind: the work's performance,
  what people did (use of the tool, reliance on its suggestions, take-up of the assigned
  condition, time allocation), what they reported (satisfaction, perceived agency, trust,
  self-assessed performance) and labour-market outcomes (attrition, earnings, hours). An
  outcome measured afterwards without the AI (a post-test, a retention test, later unaided
  work) is not a row: it fails the review's treatment condition; name it in `task_notes`.
  `outcome_class` says which kind, by what was measured and not by its name: a scale
  participants filled in about their own performance is `subjective`, whatever the paper
  calls it; a grader's score, a timer, a count of correct answers or of units produced is
  `performance`. The evidence base rests on the `performance` rows against a no-AI
  reference; `behaviour` and `subjective` rows are secondary and stay in the record. The
  row's `measure` keeps the paper's name, `measure_unit` its unit or scale as printed
  ("minutes", "1-7 scale", "percent correct"); `finding_type` gives the finer kind.
- **On whom the measure is taken** (`measured_on`): the worker (time, throughput, errors,
  tool use, self-reports), the output (graded by others or against a key) or the recipient
  of the work (a patient's rating of a consultation, a customer's sentiment). A recipient's
  judgement of the work — clarity, comprehension of what was explained, satisfaction with
  the service, whether concerns were addressed — is `performance` measured on the
  recipient; the recipient's own state (anxiety, trust, mood) is `subjective`; the
  recipient's health is not a row (the review excludes it).
- **`statistic`** says what `mean` holds: a mean, a median, a proportion, a count or a
  rate, as the paper prints it. A median's interquartile range goes in `result_notes` and
  `sd` stays null; a proportion is copied as printed, never converted.
- **Not a row:** balance checks, manipulation checks, covariate coefficients, the AI's own
  score with no human using it (unless the paper's contrast is against it, see `ai_alone`),
  descriptive statistics of the sample, and intermediate statistics of an estimator (first
  stages, fixed effects).
- **`subgroup`** is `full sample` unless the row is for a subset; the split variable and the
  level go in the text ("bottom half of baseline ability"). An interaction coefficient
  comparing two subgroups' effects is a row of its own with `contrast_type = interaction`,
  and its `subgroup` names the two groups in the order the coefficient takes them: "low skill
  vs high skill" is the AI effect for the low-skill group minus the effect for the high-skill
  group. A split reported by level gets a row per level the paper reports, every level (the
  bottom and the top quintile, novices and experts), never one side alone; the analysis turns
  these into one sign convention (positive = the less skilled gain more) from the order given
  here, so the order is never changed in the record.
- **`horizon`** is the time of measurement relative to access ("same session", "8 weeks
  after rollout"); null for a single cross-section.
- **`contrast_type`** follows what the row is compared with: against a no-AI reference arm
  `ai_vs_no_ai` (or `pre_vs_post` for the same units before and after); against another AI
  arm `ai_vs_ai`, `ai_variant` or `dose`; against an expert benchmark or an external norm
  `vs_benchmark`; against the AI alone `human_ai_vs_ai`; `interaction` and `association`
  are the row's own kind whatever the reference arm.
- **`estimand_type`** says which effect a treatment row estimates: `itt` by assigned
  condition whether or not the tool was used (the default in a randomized design when the
  paper does not say otherwise); `tot` for the effect on those who used it, instrumented by
  assignment (LATE, TOT); `per_protocol` for users or compliers only by actual use;
  `not_applicable` when nothing was assigned (an observational association, a descriptive
  comparison).
- **Different contrasts are different rows:** intent-to-treat and treatment-on-the-treated,
  a second specification with controls, a different estimator. They share `measure`,
  `subgroup` and `horizon`, and `is_main` picks one of them.
- **`is_main`** is true for the paper's main specification of a measure: the row the
  results section leads with, usually the main table's full-sample estimate. Robustness
  checks, alternative estimators and secondary specifications are rows with `is_main`
  false. At most one main row per (task, arm, vs_arm, measure, subgroup, horizon). The
  abstract plays no part: the record is built from the methods, results and appendix only.
- **Numbers are copied as printed.** Nothing is rescaled, rounded or converted. A
  percentage stays a percentage; log points stay log points. An SD may be derived from a
  standard error or a confidence interval, and a mean difference from two means, only with
  `estimated = true` and the arithmetic in `result_notes`. A value read from a figure has
  `estimated = true`.
- **`n` counts people** (or firms, teams: the unit of analysis), never observations, tasks
  or rounds. **`n_obs`** is the number of observations behind the estimate when it differs
  from `n` (tasks × participants, person-weeks, tickets), as the table prints it; null when
  equal to `n` or not stated. **`cluster_level`** is what the standard errors are
  clustered on, as stated; null if not clustered or not said.
- **`p_value`** is the number as printed; when the paper prints only an inequality or stars,
  `p_value` is null and **`p_reported`** holds what is printed ("<0.01", "***") with the
  star convention in `result_notes` when the table states it.
- **`direction`** says which side of the measure is better: `up` for quality, output,
  accuracy; `down` for time, errors, cost; `neutral` for a quantity without a better side.
- **`source`** names the table and column, the figure, or the page of the text the row
  comes from.

## Open categories

Every category field marked open may take `other` with the paper's own term in `proposed`
and a few words on what it means. Use it when no category fits, not when one fits
imperfectly. The terms are collected after each batch and unified against the taxonomy;
nothing is lost by proposing one.

## Quoting

Every value that has a quote is backed by a verbatim passage: copy the text exactly as it
appears, one contiguous span of 10 to 60 words from a single page, with that page's number
(the pages are marked `=== PAGE n ===` in the text given). Do not paraphrase, correct,
translate or join passages with ellipses. A table cell is quoted as the row of the table it
sits in, as the text layer prints it. The number in a numeric field must appear in its quote.
A result row has two quotes: one for its arm statistics (`n`, `mean`, `sd`) and one for its
effect (`effect_reported`, `effect_value`, `se`, `ci_low`, `ci_high`, `p_value`, `p_reported`,
`n_obs`); when a value has no printed source, the field is null, never guessed.

## Confidence

Each confidence group is rated high, medium or low with a short note: high when the paper
states the value plainly and the quote shows it; medium when it is inferred from several
passages or the paper is ambiguous; low when the value is a guess, the paper does not
report it, or the quote only partly supports it. A low rating sends the paper to a human.
