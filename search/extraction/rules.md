# Decision rules

These rules settle what the variable definitions leave open. They are read verbatim by the
model, shown to the coders, and are the only place a rule lives: a disagreement is resolved
by editing this file, never by a private convention.

## Units

A paper is extracted at four levels. The **study** is the paper (one record). A **task** is a
distinct piece of work the participants performed, done by a distinct sample: the same work
given to two samples in two studies of one paper is two tasks (`S1.T1`, `S2.T1`); two pieces of
work given to one sample are two tasks (`T1`, `T2`); one piece of work scored on three
measures is one task with three result rows per arm. An **arm** is a condition of a task:
what a participant was given to do the work with. A **result row** is one number the paper
reports for one arm, one outcome measure, one subgroup and one horizon.

A paper with several studies that differ only in the sample (a replication) gets one task per
study. A labour-market paper (no participants doing a task) is extracted with `unit_kind =
analysis_population`: one entry per population an estimate is reported for, no arms, and the
result rows carry the estimates; its rules are added when that tier is extracted.

## Which papers

`meets_criteria` is true when, in at least one task, people used a generative AI tool, a
work outcome was measured for the people, teams or firms doing the work, and that outcome is
compared with doing the work without the tool or before having it (randomized, staggered,
pre/post, natural experiment, instrument, discontinuity, or an observational comparison the
authors treat as the estimate of interest). It is false when the AI is only the researchers'
method, when the AI is evaluated alone, when every arm uses AI and there is no no-AI
comparison anywhere in the paper, when the only outcomes are learning, grades, health,
consumer experience, attitudes or adoption, or when the paper is a protocol, a survey, a
review or theory. A false value excludes the paper from the dataset; still extract the
study fields that can be read, leave the tasks empty, and give the reason.

## Tasks

- **One task per distinct work × distinct sample.** Variants of the material (different
  essay prompts, different tickets) are one task. Different kinds of work (writing a memo,
  then negotiating) are separate tasks even when done by the same people in one session.
- **`task_name`** is a short, unique, descriptive name from the paper's own account
  ("drafting a legal memo", "resolving customer-support chats"), never the paper's label
  ("Task 1") alone.
- **`task_label`** classifies the core activity, what the output is judged on, not the
  domain: writing a medical note is writing; diagnosing from an X-ray is classification;
  solving a coding problem is programming; answering exam questions is problem solving.
- **`soc_major_group`** is the occupation the work belongs to, not the participants'
  occupation: students drafting a legal memo give Legal (23); crowdworkers writing marketing
  copy give Arts, Design, Entertainment, Sports, and Media (27); a laboratory task with no
  occupation (abstract puzzles, word games) gives `not_applicable`.
- **`iwa`** lists up to three O*NET intermediate work activities, most central first, chosen
  from the list given; an id outside the list is rejected in code. Choose from the activity
  the output demands, as for the task label.
- **`design_type`** is the identification design of this task's with-versus-without-AI
  comparison; `experimental_design` says whether the same people (`within_person`) or
  different people (`across_person`) did the work with and without AI. A paper with several
  designs gets one task per design when the samples differ, otherwise one task whose
  result rows carry different `contrast_type`s.
- **The four complexity fields** describe; they never score. Write what a person had to
  know, how a solver would find the route, how the parts of the work hang together and what
  feedback came during the work, and what had to be found or brought beyond the
  instructions. The scores are given later, blind, from these descriptions.

## Arms

- **Every task with a no-AI condition has exactly one baseline arm**, `arm_id = C`,
  `is_baseline = true`, `ai_role = none`, `ai_model = null`. In a within-person design the
  baseline is the no-AI condition of the same people; in a pre/post design it is the period
  before access; in a staggered rollout it is the not-yet-treated state.
- **One treatment arm per AI condition**, `T1`, `T2`, … in the paper's order: a second tool,
  a second model, a variant with a feature or prompt changed, a higher dose, each is its own
  arm. The paper's own name goes in `arm_label`.
- **Subgroups are not arms.** Juniors and seniors in the same condition are one arm; their
  separate estimates are result rows with a `subgroup`. Measurement occasions are not arms;
  they are `horizon`s.
- **AI-vs-AI contrasts** keep both arms and set `vs_arm` on the result row to the arm
  compared against; `contrast_type` says which kind of contrast it is.
- **`n_arm`** counts the people who did this task in this arm, as stated for the analysis
  sample; null when the paper gives only a total. In a staggered rollout the baseline arm's
  `n_arm` is the never-treated people when stated, else null, and the treatment arm's the
  people ever treated; the total goes in `sample_size`.
- A task with no no-AI condition anywhere (every arm uses AI) has no baseline arm; its
  rows are `ai_vs_ai` or `ai_variant` contrasts, and `meets_criteria` depends on whether
  another task of the paper has one.
- **Reversed designs.** When the AI does the task in place of the worker and nobody prompts
  or supervises it while the work is delivered (a chatbot counselling patients before a
  scan, an AI answering support tickets on its own), the treatment arm is `ai_role =
  ai_only`, the baseline arm is the worker doing the same task without the tool, and `who`
  names the worker the AI replaces. The outcomes are then usually measured on the people
  the work is for: the sample fields describe them (`sample_population_type =
  recipients`, `sample_size` their number), the task's `soc_major_group` is still the
  occupation the work belongs to, and every result row says on whom it is measured
  (`measured_on`, below). The worker's own time or throughput in such a design is measured
  on the worker.

## Result rows

- **One row per arm × measure × subgroup × horizon**, for every arm including the baseline.
  A baseline row carries `n`, `mean`, `sd` and null effect fields. In a pre/post, rollout or
  difference-in-differences design the level the paper reports (a "DV mean", the
  pre-treatment or control-period mean) is the baseline row's `mean`; the treatment row
  carries the estimated effect and its own `mean` only when the paper prints a treated-arm
  level. A treatment row carries
  the arm's `n`, `mean`, `sd` when printed and the effect against `vs_arm` with its
  uncertainty. A sentence reporting two measures gives two rows; a table column per measure
  gives one row per arm; a figure gives a row only for a number the text or the figure states.
- **Every outcome the paper measures with a with-versus-without-AI contrast is a row**,
  whatever its kind: the work's performance, what people did (use of the tool, reliance on
  its suggestions, take-up of the assigned condition, time allocation), what they reported
  (satisfaction, perceived agency, trust, self-assessed performance), what they learned
  (measured afterwards without the tool) and labour-market outcomes (attrition, earnings,
  hours). `outcome_class` says which, by what was measured and not by its name: a scale
  participants filled in about their own performance is `subjective`, whatever the paper
  calls it; a grader's score, a timer, a count of correct answers or of units produced is
  `performance`; a post-test taken without the AI is `learning`. The row's `measure` keeps
  the paper's name and adds the unit; `finding_type` gives the finer kind.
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
  score with no human using it, descriptive statistics of the sample, and intermediate
  statistics of an estimator (first stages, fixed effects).
- **`subgroup`** is `full sample` unless the row is for a subset; the split variable and the
  level go in the text ("bottom half of baseline ability"). An interaction coefficient
  comparing two subgroups' effects is a row of its own with `contrast_type = interaction`.
- **`horizon`** is the time of measurement relative to access ("same session", "8 weeks
  after rollout"); null for a single cross-section.
- **Different contrasts are different rows:** intent-to-treat and treatment-on-the-treated,
  a second specification with controls, a different estimator. They share `measure`,
  `subgroup` and `horizon`, and `is_main` picks one of them.
- **`is_main`** is true for the row whose number the abstract states or derives from; when
  the abstract gives no number for a measure, for the exhibit the abstract or introduction
  names; failing both, for the main table's full-sample specification. At most one main row
  per (task, arm, vs_arm, measure, subgroup, horizon). `abstract_number` holds the number
  as the abstract prints it, with the abstract sentence as its quote, and is null on every
  other row.
- **Numbers are copied as printed.** Nothing is rescaled, rounded or converted. A
  percentage stays a percentage; log points stay log points. An SD may be derived from a
  standard error or a confidence interval, and a mean difference from two means, only with
  `estimated = true` and the arithmetic in `result_notes`. A value read from a figure has
  `estimated = true`.
- **`n` counts people** (or firms, teams: the unit of analysis), never observations, tasks
  or rounds; the observation count goes in `result_notes` when it differs.
- **`direction`** says which side of the measure is better: `up` for quality, output,
  accuracy; `down` for time, errors, cost; `neutral` for a quantity without a better side.
- **`source`** names the table and column, the figure, or the page of the text the row
  comes from.

## Study variables

- **`data_source`**: experimental_data = outcomes measured in the study's own experiment;
  job_postings = vacancy or posting data; worker_household_survey = a survey of workers or
  households; firm_survey = a survey of firms; public_admin_data = registers and statistics
  of a public body; private_admin_data = a firm's internal records (payroll, tickets, logs);
  ai_usage_data = logs of AI use from a provider; online_cvs = résumé or profile data;
  online_platform_data = activity on a platform (GitHub, Stack Overflow); online_freelancing_data
  = freelancing marketplaces; other with the term.
- **`ai_measure`**: experimental_access when the study gives or withholds the tool;
  exposure, adoption and observed_usage for labour-market designs.
- **`unit_of_analysis`** is the unit the main estimates are computed on, usually the
  individual in an experiment.
- **`sample_size`** is the number of human subjects in the analytic sample across the
  paper's tasks; `n_arm` and `n` give the task- and row-level counts.
- **`countries`** are where the subjects or the data are from; `period_start` and
  `period_end` the years the data cover (the year of the experiment for a lab study).
- **`focus_topic`** and **`focus_dimension`** are what the paper's findings speak to, not
  what it mentions.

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
effect (`effect_reported`, `effect_value`, `se`, `ci_low`, `ci_high`, `p_value`); when a
value has no printed source, the field is null, never guessed.

## Confidence

Each confidence group is rated high, medium or low with a short note: high when the paper
states the value plainly and the quote shows it; medium when it is inferred from several
passages or the paper is ambiguous; low when the value is a guess, the paper does not
report it, or the quote only partly supports it. A low rating sends the paper to a human.
