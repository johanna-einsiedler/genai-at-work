# Extraction — Noy & Zhang (2023), Experimental Evidence on the Productivity Effects of Generative AI

| Field | Value |
|---|---|
| Slug | `noy_writing_productivity_2023` |
| Authors | Shakked Noy and Whitney Zhang (Department of Economics, MIT) |
| Year | 2023 |
| Venue | *Science*, vol. 381, issue 6654, pp. 187–192 (14 July 2023); doi 10.1126/science.adh2586 |
| Study type | RCT (preregistered online experiment; AEA RCT registry trial 10882) |
| N participants | 453 |
| Field period | 27 January – 21 February 2023; the model version was GPT-3.5 |
| Tasks extracted | 1 |

**Source limitation, stated up front.** The workspace contains only the 6-page *Science* research article (`paper.pdf` is 6 pages; `paper.txt` matches it). The supplementary materials — which the article repeatedly cites and which hold "[a] complete description of our experimental design, copies of relevant survey questionnaires" (p. 1) — are **not** present. Consequently no participant-facing task wording exists verbatim in the available source, and the verbatim-instructions slot below is `null`. Everything else in this record is drawn from the article body, its figures, its table, and its endnotes.

All page numbers are PDF-sequential (page 1 = first page of the file).

---

## Task 1 — Occupation-specific mid-level professional writing assignment

`task_id: noy_writing_productivity_2023__occupation_specific_writing`

### Verbatim instructions given to participants

**None available.** `quote: null`, `page: null`.

The literal task prompts live in the supplementary materials, which are not part of the provided source. The only participant-facing wording that appears verbatim anywhere in the article is three post-task belief questions, reported in the Fig. 3 caption (p. 5) — these are survey items, **not** task instructions, and are recorded here only so the reader knows what was and was not available:

> "How worried are you about workers in your occupation being replaced by AI?" — p. 5
>
> "How optimistic are you that AI may make workers in your occupation more productive?" — p. 5
>
> "How do you feel about the impacts of future advances in AI (where 1 = very pessimistic and 10 = very optimistic)." — p. 5

### Closest verbatim text describing the task (authors' description, not the instrument)

> "In a preregistered online experiment, we recruited 453 experienced, college-educated professionals on the survey platform Prolific and assigned each to complete two occupation-specific, incentivized writing tasks" — p. 1

> "The occupations that we drew from were marketers, grant writers, consultants, data analysts, human resource professionals, and managers. The tasks, which included writing press releases, short reports, analysis plans, and delicate emails, comprised 20- to 30-min assignments designed to resemble real tasks performed in these occupations. Indeed, most of our participants reported completing similar tasks before and rated the assigned tasks as realistic representations of their everyday work" — p. 1

> "Participants faced high-powered incentives in the form of large bonus payments to produce high-quality work. They received a base payment of $10 plus up to $14 in bonus payments for output quality, with the average overall rate of $17/hour substantially exceeding the Prolific standard of $12/hour." — p. 1

> "Output quality was assessed by blinded experienced professionals working in the same occupations. Evaluators were asked to treat the output as if encountered in a work setting and were incentivized to grade outputs carefully on a scale of 1 to 7. Each piece of output was seen by three evaluators, with an average within-essay cross-evaluator correlation of 0.44" — p. 1

> "The treatment group was instructed to register for ChatGPT between the first and second task, received guidance on using it, and were told they were permitted to use it on the second task if they found it useful. The control group was instead instructed to register for the LaTeX editor Overleaf in an attempt to hold the time and hassle costs of signup constant between the two groups. The control group was not told they could use Overleaf on the second task and <5% of participants subsequently reported using it." — p. 1

> "The tasks demanded clear, persuasive, relatively generic writing… They did not require context-specific knowledge or precise factual accuracy." — p. 4

> "The tasks could also be described through short, self-contained prompts… whereas many real-world tasks involve vaguer objectives and instructions, requiring workers to exercise initiative in determining what to do." — p. 5

> "We required short tasks that could be explicitly described for and performed by a range of anonymous workers online, and we needed to incentivize serious effort. Our judgment was that building factual accuracy requirements into the tasks would either result in tasks that felt artificial and unnatural (e.g., requiring participants to Google and report one or two specific facts) or overwhelm our budget for evaluators (e.g., giving participants an open-ended research task and exhaustively fact checking their assertions)." — p. 5

*(Quotes above are reproduced with PDF letter-spacing artifacts corrected — the text extractor intermittently renders words as `d r o p p e db y1 1m i n` — and curly apostrophes normalised. No wording has been changed.)*

### Description block

**What a participant did, start to finish.** Each participant completed two short occupation-specific incentivized writing assignments inside an online survey. The prompt was matched to the participant's own occupation, drawn from six: marketer, grant writer, business consultant, data analyst, human resource professional, manager. The document types named are press releases, short reports, analysis plans, and delicate emails. A participant read the assignment prompt, composed the document in the survey, and submitted it. Each assignment was designed as a 20–30 minute piece of work meant to resemble real work in that occupation.

The first assignment was completed before any treatment. Between the first and second assignment, participants randomised to treatment were told to register for ChatGPT, given guidance on using it, and told they were permitted to use it on the second assignment if they found it useful; the control group was instead told to register for the LaTeX editor Overleaf as a time-and-hassle control and was not told they could use it on the task. The second assignment followed. Task order was randomised (regressions carry occupation × task-order fixed effects). Participants worked alone; the platform took a snapshot of each participant's output every minute to build objective activity measures and to detect tool usage. Three cross-randomised incentive arms governed pay. After the second assignment, 30% of the treatment group were shown their first-task output and offered the chance to edit or replace it. Participants were resurveyed at 2 weeks and 2 months.

**Who performed it.** 453 experienced, college-educated professionals recruited on Prolific. Mean tenure in occupation ≈ 10 years (10.49 control, 10.07 treatment). Mean annual salary in main job $67,764 (control) / $71,938 (treatment). 91% (control) / 96% (treatment) employed. Occupation shares: managers 41–43%, grant writers 16–17%, business consultants 11–13%, data analysts 11%, marketers 9–11%, HR professionals 6–11%. (Table 1, p. 2.)

**n.** 453 assigned. Per-variable analysis samples in Table 1 run 226–235 (control) and 210–218 (treatment). Attrition 6% control, 11% treatment.

**Time allotted.** Designed as "20- to 30-min assignments" (p. 1). No enforced time limit is reported for the linear and convex incentive arms — the control-group mean on the second task was 27 minutes, treatment 17 minutes. In the third incentive arm (20% of participants) participants were **required to spend exactly 15 minutes** on each task, holding effort fixed.

**Deliverable.** One written document per assignment, submitted through the online survey: a press release, short report, analysis plan, or delicate email, matched to the participant's occupation.

**Graded how.** Blinded experienced professionals working in the same occupations. "Evaluators were asked to treat the output as if encountered in a work setting and were incentivized to grade outputs carefully on a scale of 1 to 7" (p. 1). Three evaluators saw each piece of output; average within-essay cross-evaluator correlation 0.44. Separate grades were given for writing quality, content quality, and originality in addition to the overall grade. Evaluators received $16 base plus up to $8 in bonuses depending on the correlation of their grades with other evaluators seeing the same responses; each session covered up to 14 responses (endnote 22, p. 6).

**Setting.** Online panel (Prolific), participants remote and anonymous.

**Incentive structure.** Base $10 plus up to $14 in quality bonuses, averaging ≈ $17/hour. Cross-randomised arms: a "linear" arm paying $1 per grade point per submission on the 1–7 scale; a "convex" arm additionally paying $3 for a grade of 6 or 7; and a third arm (20% of participants) fixing time at exactly 15 minutes per task. The linear and convex arms together covered 80% of respondents and are the basis for Fig. 1.

### Results

| # | Outcome | Metric | Comparison | Effect | SE / CI | p | Headline | Page |
|---|---|---|---|---|---|---|---|---|
| 1 | Time taken and output quality (abstract summary) | % change | treatment vs. control, 2nd task | time −40%; quality +18% | — | — | yes | 1 |
| 2 | Time taken, post-treatment task | minutes; pre-treatment SDs | treatment vs. control | −11 min (−0.75 SDs) vs. control mean 27 min | — | P < 0.001 | yes | 2 |
| 3 | Time taken (Fig. 1A; linear + convex arms only) | pre-treatment SDs | treatment vs. control, within-participant change | −0.75 SDs | 95% CI [−0.55, −0.95] | — | yes | 3 |
| 4 | Mean time, 2nd task (raw) | minutes | treatment vs. control | control 27, treatment 17 | — | — | no | 3 |
| 5 | Evaluator grades | pre-treatment SDs | treatment vs. control, 2nd task | +0.45 SDs, with similar increases for writing quality, content quality, originality | — | P < 0.001 | yes | 2 |
| 6 | Evaluator grades (Fig. 1B; linear + convex arms only) | pre-treatment SDs | treatment vs. control, within-participant change | +0.41 SDs | 95% CI [0.23, 0.59] | — | yes | 3 |
| 7 | Mean 2nd-task grade (raw) | 1–7 scale | treatment vs. control | control 3.802, treatment 4.53 | — | — | no | 3 |
| 8 | Grades in the fixed-effort arm (exactly 15 min per task) | pre-treatment SDs | treatment vs. control within 3rd arm (20% of participants) | +0.33 SDs | CI includes zero (small sample) | not significant | no | 2 |
| 9 | **Heterogeneity by first-task grade** | grade points; minutes | treated low-scorers vs. treated high-scorers | low first-task grade: +1 to 2 grade points and ≈ −10 min; high first-task grade: grade level maintained, ≈ −10 min | — | — | yes | 2 |
| 10 | Persistence of productivity inequality in control | correlation | within control: task-1 grade vs. task-2 grade, evaluator held constant | 0.41 | — | P < 0.001 | yes | 2 |
| 11 | **Reduction in inequality** | correlation | treatment vs. control | treatment 0.14 vs. control 0.41 | — | P < 0.001 for the difference in slopes | yes | 2 |
| 12 | Slope of task-2 grade on task-1 grade (Fig. 2A) | regression slope, grader FE, SEs clustered on participant | control slope vs. treatment−control difference in slopes | control slope 0.414; change in slope −0.272 | 95% CI on change [−0.14, −0.405] | — | yes | 4 |
| 13 | Take-up | % of treated | within treatment | 92% registered; 80% used it on the 2nd task | — | — | no | 2 |
| 14 | Self-assessed usefulness during the experiment | score /5 | users in treatment | 4.4 / 5 | — | — | no | 2 |
| 15 | Editing behaviour | % of treated; minutes active after paste | within treatment | 33% submitted unedited output; 53% reported editing; editors active only 3.3 min on average after a large paste, most 0–2 min | — | — | no | 3 |
| 16 | Revisiting first-task output when offered the tool | % of the 30% sub-arm offered it | within sub-arm | 19% replaced their response; a further 17% edited it with the tool | — | — | no | 2 |
| 17 | Task enjoyment | SDs | treatment vs. control | +0.47 SDs | — | P < 0.001 | no | 4 |
| 18 | Job satisfaction (Fig. 3A) | SDs (1–10 scale normalised) | treatment vs. control, within-participant change | +0.47 SDs | 95% CI [0.29, 0.65] | — | no | 5 |
| 19 | Self-efficacy (Fig. 3B) | SDs (1–10 scale normalised) | treatment vs. control, within-participant change | +0.19 SDs (marginal) | 95% CI [−0.01, 0.39] | — | no | 5 |
| 20 | Beliefs about automation (Fig. 3C) | SDs, 1–10 scales | treatment vs. control, cross-sectional | worried about replacement +0.266; excited about enhancement +0.379; overall optimism +0.206 | — | 0.005; 0.000; 0.029 | no | 5 |
| 21 | Real-job usage, 2-week follow-up | % using it in their job in the past week | former treatment vs. control | 34% vs. 18% | — | P < 0.001 | yes | 4 |
| 22 | Real-job usage, 2-month follow-up | % using it in their job in the past week | former treatment vs. control | 42% vs. 27% | — | P < 0.01 | yes | 4 |
| 23 | Usefulness on real-world work, 2-week follow-up | score /5 | follow-up users (vs. 4.4 in-experiment) | 3.66 / 5.00 | — | — | no | 4 |
| 24 | Attrition | % of assigned | control vs. treatment | 6% vs. 11% | — | — | no | 2 |
| 25 | Baseline equivalence on the task itself (Table 1) | minutes; 1–7 grade | control vs. treatment, task 1 | time 26.10 vs. 26.58 (diff 0.47); grade 3.63 vs. 3.77 (diff 0.15); neither starred as significant | — | — | no | 2 |

Supporting verbatim text for the key rows:

> "Our results show that ChatGPT substantially raised productivity: The average time taken decreased by 40% and output quality rose by 18%." — p. 1 (row 1)

> "In the treatment group, time taken on the posttreatment task dropped by 11 min (0.75 SDs) relative to the control group, who took an average of 27 min (P < 0.001)." — p. 2 (row 2)

> "Treatment Effect:     -0.75 SDs / 95% CI:  [-0.55, -0.95]" — Fig. 1A, p. 3 (row 3)

> "Average evaluator grades in the treatment group increased by 0.45 SDs ( P < 0.001), with similar increases for overall grades and specific grades for writing quality, content quality, and originality." — p. 2 (row 5)

> "Treatment Effect:     0.41 SDs / 95% CI:  [0.23, 0.59]" — Fig. 1B, p. 3 (row 6)

> "In this arm, the treatment increased grades by a similar albeit not statistically significant 0.33 SDs" — p. 2 (row 8)

> "treated workers who received a low grade on the first task experienced both 1- to 2-point increases in grades and 10-min decreases in time spent, whereas workers who received a high grade maintained their grade level while also reducing their time spent by ~10 min." — p. 2 (row 9)

> "there was a correlation of 0.41 ( P < 0.001) between a control participant's grade on the first task and their grade on the second task, holding the evaluator constant." — p. 2 (row 10)

> "In the treatment group, initial inequalities were more than half-erased by the treatment: The correlation between first-task and second-task grades was only 0.14 ( P < 0.001 for the difference in slopes)." — p. 2 (row 11)

> "Control Slope:   0.414 / Change in Slope:   -0.272 / 95% CI on Change: [-0.14, -0.405]" — Fig. 2A, p. 4 (row 12)

> "In the treatment group, 33% of participants reported submitting ChatGPT's initial output without editing it, and 53% reported editing before submitting. However, those who reported editing were active on the task for only 3.3 min on average after we first observed them pasting in a large quantity of text (presumably from ChatGPT), with most active for 0 to 2 min" — p. 3 (row 15)

> "Of these participants, 19% chose to replace their response with ChatGPT's output and another 17% used ChatGPT to edit their original response, suggesting that participants viewed ChatGPT as a means to improve output quality as well as save time." — p. 2 (row 16)

> "In the 2-week follow-up, 34% of former treatment group participants reported using ChatGPT in their job in the past week, compared with 18% of control group participants (P < 0.001)." — p. 4 (row 21)

> "This large gap in usage fully persisted into the 2-month follow-up, when 42% of the treatment group and 27% of control respondents reported using ChatGPT in their jobs in the past week (P < 0.01)." — p. 4 (row 22)

---

### Evidence fields

#### Knowledge and education

Participants were college-educated professionals with roughly a decade of tenure (mean 10.5 years control, 10.1 treatment) in one of six white-collar occupations: marketer, grant writer, business consultant, data analyst, human resource professional, or manager. The writing prompt each person received was matched to their own occupation, so the required knowledge was the genre knowledge of that occupation's routine documents: what belongs in a press release, how a short report or an analysis plan is laid out and what it should cover, and how to strike an appropriate tone in a sensitive workplace email. A participant had to bring fluent professional written English and the conventions of that specific document type.

The study explicitly did not require domain facts to be retrieved or verified: the tasks "did not require context-specific knowledge or precise factual accuracy" (p. 4–5), and the authors state they deliberately avoided building factual-accuracy requirements into the tasks, judging that doing so would either feel artificial or exceed their evaluator budget (p. 5).

No worked examples, templates, cheat-sheets, model answers, or reference materials are reported as provided. The scaffolding was the assignment prompt itself, which the authors describe as short and self-contained. The one additional piece of onboarding given to the treatment arm was registration guidance for the tool under study, which is the treatment rather than task scaffolding. Most participants reported having completed similar tasks before and rated the assignments realistic representations of their everyday work, so the knowledge required sat inside their existing occupational repertoire.

#### Goal and path specification

The objective was stated up front in the prompt: produce one specified document — a press release, a short report, an analysis plan, or a delicate email — for a described scenario, as a 20–30 minute assignment. The authors report that these tasks "could also be described through short, self-contained prompts," contrasting them with real-world tasks that "involve vaguer objectives and instructions, requiring workers to exercise initiative in determining what to do" (p. 5). The route from prompt to deliverable was therefore not something a participant had to discover: it was to compose the document.

There was no single correct answer and no verifiable solution. Quality was continuous, judged by three human evaluators on a 1-to-7 scale for overall quality plus separate writing quality, content quality, and originality, so many different documents could score well and the outcome was a graded score rather than pass/fail. There was correspondingly no branch point at which a participant could commit to a wrong method and fail outright; a poor choice of framing, structure, or tone showed up as a lower grade, not as a failure to produce output.

The done-state was submission of the finished document through the survey. What was at stake was made explicit through the pay structure: a linear arm paying $1 per grade point per submission, a convex arm additionally paying $3 for earning a 6 or a 7, and a third arm (20% of participants) that fixed effort by requiring exactly 15 minutes per task; base pay was $10 with up to $14 in quality bonuses, averaging about $17/hour.

#### Interdependence

The work was a single homogeneous unit of production: one person, working alone, composing one continuous piece of prose from opening to submission. The paper describes the design as "treating isolated individual workers" (p. 6). There were no parts of different kinds to coordinate, no sub-deliverables, no handoffs, and no counterpart of any sort: no client to query, no colleague, no supervisor, no evaluator available during the work, and no automated check, test, compiler, or dataset that could be re-run to see whether the current state of the work was correct. The only feedback available while working was the participant's own reading of the draft in front of them.

Grading happened after submission by three blinded professional evaluators, and participants received no grade or comment on the first assignment before performing the second, so a misjudgment about tone, coverage, or structure would surface only at grading, never during the work itself.

Each participant did two assignments of the same kind, order randomised, separated by the registration step. A 30% subsample of the treatment group was afterwards shown their own first-task output and offered a chance to revise or replace it — the only revision loop in the design, and it occurred after both tasks were done. The platform silently recorded a snapshot of each participant's output every minute for measurement; this was not shown back to the participant as feedback.

#### Resources and context

Everything needed to produce the deliverable was contained in the assignment prompt. No background documents, source materials, client briefs, datasets, codebase, firm records, or specialist software were supplied, and none were required: the authors state that the tasks "did not require context-specific knowledge or precise factual accuracy" (p. 4–5), and that they judged building factual-accuracy requirements into the tasks would either feel artificial or overwhelm their evaluation budget (p. 5). No search, retrieval, fact-checking, or citation step was part of the work. The paper notes that follow-up non-users who said the tool was not useful in their real jobs cited exactly the context-specific knowledge the experimental tasks lacked — writing "very specifically tailored to [their] customers and involves real time information" or "unique [and] specific to [their] company products" (p. 4).

What participants had to supply themselves was their own occupational experience and writing ability, plus a computer and an internet connection to reach the Prolific survey, since they worked remotely in their own environment. Access to the open internet was neither restricted nor reported as necessary.

Setting aside the AI tool under study, which is the treatment, the only other software named in the design is the LaTeX editor Overleaf, which the control group was asked to register for solely to match the time and hassle cost of signing up; the control group was not told they could use it on the task and fewer than 5% reported doing so.

---

### Extraction confidence and notes

**Confidence: medium.** High for the results and the design as reported; limited by the absence of the instrument.

- **Missing supplement.** The provided source is the 6-page *Science* research article only. The supplementary materials, which contain the full experimental design description and copies of the survey questionnaires and task prompts, are not in the workspace. There is therefore no verbatim participant-facing task instruction anywhere in the available text, and `verbatim_instructions` is `null` for both `quote` and `page`, as the brief requires. Everything in the description block is the authors' own summary of the tasks, page-cited above.
- **One task record, not several.** The study assigned a single kind of work — a short professional writing assignment — whose prompt varied by the participant's occupation. The brief instructs not to split one task into records per occupation or per treatment arm, so the six occupational variants are one record. The two assignments each participant completed (pre- and post-treatment, order randomised) are the same task performed twice in a within-person design, not two distinct tasks.
- **Internal discrepancy, grade effect.** The body text on p. 2 reports a grade effect of 0.45 SDs; Fig. 1B on p. 3 reports 0.41 SDs, 95% CI [0.23, 0.59]. The figure caption states it is restricted to the linear and convex incentive arms; the body sentence states no restriction. Both are recorded rather than reconciled.
- **Confidence intervals printed in descending order.** Fig. 1A prints "[-0.55, -0.95]" and Fig. 2 prints "[-0.14, -0.405]". Both are quoted exactly as printed.
- **Text-extraction artifacts.** `paper.txt` intermittently letter-spaces words (e.g. `d r o p p e db y1 1m i n`, `c a r e f u l l yo nas c a l eo f1t o7`). Quotes above restore the spacing and normalise curly apostrophes to straight; no word has been altered, added, or dropped, and page attribution is unchanged.
- **n.** Task-level `n` is reported as the 453 assigned participants. Per-outcome analysis samples differ (Table 1 shows 226–235 control and 210–218 treatment per variable), and the article's main text gives no single analysis n for the productivity regressions.
- **Control-group contamination.** Self-reported and objective measures indicate ~10–20% of the control group used ChatGPT on the tasks, so the estimates reflect at least a 60-percentage-point induced usage gap and are described by the authors as lower bounds (p. 2).
