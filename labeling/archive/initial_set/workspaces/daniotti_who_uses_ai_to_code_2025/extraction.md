# Daniotti et al. (2025), Who is using AI to code? Global diffusion and impact of generative AI

- **Authors:** Simone Daniotti, Johannes Wachs, Xiangnan Feng, Frank Neffke
- **Year:** 2025
- **Venue / series:** arXiv preprint arXiv:2506.08945v2 [cs.CY], 20 Nov 2025
- **Study type:** observational (large-scale telemetry / panel analysis of GitHub commit records)
- **Population observed:** ~170,000 GitHub developers; ~100k of them US-based, plus 2,000 randomly sampled programmers per year for each of five other countries (70,000 user-year observations)
- **Slug:** `daniotti_who_uses_ai_to_code_2025`

## Tasks extracted: 0

**No task was assigned to participants.** This paper is observational work on naturally
occurring activity, so the `tasks` array is empty and `na_reason` is filled. The material
below documents why, so that the determination can be checked without re-reading the paper.

### What the study actually did

The authors never contacted, recruited, instructed, or compensated a single developer.
They harvested commits that developers had already made to public open-source Python
projects, in the ordinary course of their own work, and inferred from the code itself
whether generative AI had been involved.

> "To collect a large dataset of coding activity, we gather all commits by about 100k US GitHub users to Python-based open-source projects, recursively cloning all GitHub directories related to each project."
> — PDF page 3

> "Next, we add commits from a random sample of 2,000 programmers per year for each of five other major countries in software development: China, France, Germany, India and Russia."
> — PDF page 3

> "Our data collection proceeds as follows. First, we collect all users who have made a commit to public repositories on GitHub using the GHArchive dataset hosted on Google BigQuery, focusing on the period 2019-2024."
> — PDF page 14

> "Then, we geolocate GitHub users using self-reported locations in GitHub profiles obtained through the GraphQL API [47]."
> — PDF page 14

The unit of analysis is a Python function inside a commit, classified by a machine, not a
work product submitted by a person to the researchers:

> "We limit this analysis to blocks of code that represent functions to focus on a fine-grained, self-contained, yet substantial unit of code."
> — PDF page 4

> "We apply this classifier to 5 million functions extracted from 31 million contributions to Python projects from the beginning of 2019 to the end of 2024 for the full population of US-based users and the sampled users in the five other countries (Fig. 1D)."
> — PDF page 5

The authors themselves position the design in explicit contrast to task-assigning studies:

> "In contrast, our approach allows us to quantify the intensity with which the technology is used in real-world work activities."
> — PDF page 10

> "Another aspect that sets our study apart is that existing literature typically focuses on access to genAI — yielding reduced-form estimates of the causal effect of the so-called intention-to-treat, not of genAI itself — or usage in controlled experimental settings."
> — PDF pages 9-10

### Absence of the standard task apparatus

Searching the full text finds no participants, no recruitment channel, no consent or ethics
statement, no randomisation, no treatment assignment, no time allotment, no deliverable, and
no grading procedure. "Treatment" here is a continuous, machine-estimated AI-usage rate
recovered from the code, and identification comes from within-developer variation over time:

> "To assess how genAI impacts the quantity and nature of code that programmers produce, we rely on regression models with user and quarter-of-year fixed effects."
> — PDF page 7

> "This compares the output — in terms of quarterly number of commits — of the same programmer at different points of AI adoption, controlling for economy-wide trends."
> — PDF page 7

### The two sets of literal instructions in the paper are prompts to LLMs, not to people

1. **Synthetic training-data generation (Table S1, PDF page 17).** Two chained LLM prompts
   manufacture AI-written clones of human-written Python functions, purely to build the
   classifier's training set: system prompt "You are a python expert programmer."; then
   "This is a python script in markdown. Describe the task or tasks this script is solving,
   explaining the input and the output specifications for each function."; then "This is the
   description of a python script. Based on the description, write a full code that fulfills
   that task/tasks. The python script should be organized in a single markdown block. Please
   return only the code, do not return any clarifications before or after the code." The
   respondents are GPT-3.5-turbo, GPT-4o-mini and GPT-4, not humans.

2. **Occupational wage-sum estimation (PDF pages 48-52).** Three prompts to a Llama 3.3
   model ask it to score O*NET job-task descriptions for how much of the task is computer
   programming (1-5, 0-5, and 0-100 scales), feeding a back-of-the-envelope estimate that US
   coding labour costs 637B-1,063B USD per year. Again the model, not a person, does the
   rating; the O*NET "tasks" scored are occupational descriptors, not work assigned by this
   study.

Neither of these is a task performed by a study participant, and neither is scored,
timed, or delivered by a human. Treating either as the study's "task" would invent a
participant that the paper does not have.

### Findings reported (context only — not task-level results)

Recorded here for completeness; they attach to observed commit activity, not to any assigned
task, and therefore have no home in the JSON schema.

| Finding | Value | Quote | Page |
|---|---|---|---|
| US AI-generated share of Python functions, end-2024 | 29% | "Today, AI writes an estimated 29% of Python functions in the US" | 1 |
| Adoption by tenure (US, 2024) | 27% most experienced vs 37% newest | "Fig. 3B shows that whereas the most experienced developers use genAI in 27% of their code, programmers who have just joined the GitHub platform use these tools for 37% of code." | 5 |
| Adoption by gender (US, 2024) | no difference | "using (self-reported) first-name-based gender inference algorithms, we find no difference between men and women (Fig. 3A)" | 5 |
| Commit rate, 0 → 29% AI usage | +3.6% | "Moving from 0 to 29% genAI usage—the estimated US adoption rate by the end of 2024—is associated with a 3.6% increase in commit rates across all these commit types." | 7 |
| Commit rate, experienced users | +6.2% | "However, these associations with user productivity are fully driven by experienced users, for whom a 29% adoption rate would imply a 6.2% increase in commit rates (Fig. 3D)." | 7 |
| Commit rate, inexperienced users | null | "In contrast, we observe no statistically significant effects among inexperienced users." | 7 |
| New library combinations | +2.7% | "At average end-of-2024 AI use rates for US developers, our models predict that developers will implement 2.7% more new combinations of libraries." | 7 |
| Classifier performance | ROC AUC 0.96 | "The classifier performs remarkably well, achieving an out-of-sample ROC AUC Score of 0.96 (Fig. S2D) and Average Rate of True positives of 0.95." | 5 |

### Extraction confidence

High. The absence of an assigned task is stated affirmatively by the design description on
PDF pages 3-5 and PDF pages 14-15, and reinforced by the authors' own contrast with
experimental work on PDF pages 9-10. No appendix instrument for human participants exists in
the 52-page PDF.
