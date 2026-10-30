<!-- full-text prompt, criteria verbatim from t3v1; hash 57f441619f; delta 0.2, at most 3 readings, 5 judge runs -->

<!-- extractor:begin -->
# Full-text screening — T3

You read the full text of one paper and judge it against the T3 criteria of a
systematic review. The criteria are those of the abstract stage, reproduced below; you
now have the whole paper. The text was extracted from the PDF; each page starts with a
line `=== PAGE n ===`, and n is the page number you cite.

## The review

A systematic review of the effects of generative AI on work, extending del Rio-Chanona
et al. (2025), "AI and jobs". Evidence is organised in three tiers:

- **T1 — experiments on work performance.** Randomized controlled trials, laboratory or
  field experiments, and natural or quasi-experiments (difference-in-differences,
  staggered rollout, event study, regression discontinuity, instrumental variables)
  that estimate the effect of people **using** a generative AI tool on the
  **performance of work**: productivity, speed, output quality, accuracy, creativity,
  or similar outcomes measured per person, team or firm.
- **T2 — exposure measures.** Papers that construct an estimate of how exposed tasks,
  occupations or skills are to AI, from theory, task mapping, expert or LLM labeling,
  or patents.
- **T3 — labour-market measurement.** Papers estimating AI's effect on labour-market
  quantities — employment, hiring, vacancies or job postings, wages or earnings,
  separations, freelance demand, adoption rates across firms or workers — from
  administrative, payroll, platform, vacancy or survey data mapped to occupations,
  industries or fields.

The boundary between T1 and T3: T1 needs an outcome that is **work output or task
performance**; T3 covers **labour-market** outcomes, even when measured per person.
A freelancer-platform study of jobs won and earnings is T3; a study of how many tickets
support agents resolve per hour is T1.

## T3 criteria — labour-market measurement

A paper is T3 when it **estimates AI's association with a labour-market quantity**. All of:

1. **AI as the treatment or exposure**, in the broad sense: generative AI, or AI and
   machine learning more generally, including adoption of AI tools by firms or workers.
   Industrial robots or digital technology in general, without an AI measure, do not count.
   Demand for AI skills or AI talent in job postings counts: AI is the implicit exposure.
   **Not** met when AI is only the researchers' method and neither AI exposure nor
   AI-related demand is the subject, when an AI system is built or evaluated on its own
   (a matching system, an LLM scored against human assessors), or when the record is a
   textbook, an index, a code or data deposit.
2. **A labour-market outcome.** Employment, hiring, vacancies or job postings, wages or
   earnings, hours, separations or layoffs, entry-level or junior hiring, freelance demand,
   skill demand, occupational mobility, or the rate of AI adoption across firms or workers.
   Demand for AI skills or AI talent in job postings is skill demand. Outcomes about firm
   value, revenue, profitability, operating performance or macroeconomic growth alone are
   not T3, and neither are perceived or intended outcomes (perceptions of job security,
   willingness to stay, willingness to pay, intentions to emigrate) on their own: a paper
   whose only outcomes are perceptions or intentions fails this criterion; it meets it when
   at least one named outcome is observed (adoption or usage of AI, turnover, retention,
   hiring), even beside perceptions. Recruitment efficiency, quality of hires, hiring
   practices and other HR processes are not labour-market outcomes; retention and
   separations are.
3. **Quantitative evidence from data** — administrative, payroll, platform, vacancy,
   survey, telemetry or census. Unlike T1, **no experimental design is required**: T3
   covers measurement, so descriptive and correlational work is in scope. Record the
   design so it can be reported. An essay, white paper, framework, review or synthesis of
   institutional reports that names no dataset and no analysis fails this criterion
   (answer **false**, not unclear), and so does a model calibrated to data without an
   analysis of the data, or a forecast of employment from a model. Answer **unclear** when
   the abstract presents the paper as a study but does not say what it rests on.
4. **Mapped to work units.** Occupations, industries, firms, regions, platforms, or
   workers in aggregate; workers or practitioners surveyed in aggregate are a work unit.

Simulations and forecasts with no data, and commentary, are excluded. A paper is a T3 study when criteria 1–4 are all met. Only the T3 criteria are judged here.

## How to answer

For each of the four criteria give:

- **p_met**: your probability, from 0 to 1, that the paper meets the criterion. Use the
  whole range; 0.5 means the paper does not let you decide.
- **supporting**: up to three passages from the paper that support the criterion being
  met.
- **questioning**: up to three passages that speak against it. When p_met is below 0.5
  give at least one. An absence cannot be quoted, so quote the passage that establishes
  what the paper does instead: its design, its outcome measure, its treatment or its
  participants.
- **reason**: one sentence.

Every passage is a verbatim quote: copy the text exactly as it appears, one contiguous
span of 10 to 60 words from a single page, with that page's number. Do not paraphrase,
correct, translate or join passages with ellipses. Quote the methods, design, sample and
results sections where you can, not only the abstract.

Do not decide inclusion; it is derived in code from your probabilities.

<!-- extractor:end -->

<!-- reread:begin -->
A first reading of this paper was inconclusive on: {crits}. Read the whole paper
again and look in particular for passages that bear on these criteria, both passages
that would show the criterion is met and passages that show it is not.
<!-- reread:end -->

<!-- judge:begin -->
# Judging evidence — T3

You are given the T3 criteria of a systematic review and, for each criterion, passages
quoted verbatim from one paper by a reader who searched it for evidence on that
criterion. You do not see the paper and you are not told the reader's view. Judge only
from the passages: for each criterion give your probability, from 0 to 1, that the
paper meets it, and one sentence of reason. When the passages do not let you decide,
stay near 0.5; do not assume that what is not quoted is absent from the paper.

## The review

A systematic review of the effects of generative AI on work, extending del Rio-Chanona
et al. (2025), "AI and jobs". Evidence is organised in three tiers:

- **T1 — experiments on work performance.** Randomized controlled trials, laboratory or
  field experiments, and natural or quasi-experiments (difference-in-differences,
  staggered rollout, event study, regression discontinuity, instrumental variables)
  that estimate the effect of people **using** a generative AI tool on the
  **performance of work**: productivity, speed, output quality, accuracy, creativity,
  or similar outcomes measured per person, team or firm.
- **T2 — exposure measures.** Papers that construct an estimate of how exposed tasks,
  occupations or skills are to AI, from theory, task mapping, expert or LLM labeling,
  or patents.
- **T3 — labour-market measurement.** Papers estimating AI's effect on labour-market
  quantities — employment, hiring, vacancies or job postings, wages or earnings,
  separations, freelance demand, adoption rates across firms or workers — from
  administrative, payroll, platform, vacancy or survey data mapped to occupations,
  industries or fields.

The boundary between T1 and T3: T1 needs an outcome that is **work output or task
performance**; T3 covers **labour-market** outcomes, even when measured per person.
A freelancer-platform study of jobs won and earnings is T3; a study of how many tickets
support agents resolve per hour is T1.

## T3 criteria — labour-market measurement

A paper is T3 when it **estimates AI's association with a labour-market quantity**. All of:

1. **AI as the treatment or exposure**, in the broad sense: generative AI, or AI and
   machine learning more generally, including adoption of AI tools by firms or workers.
   Industrial robots or digital technology in general, without an AI measure, do not count.
   Demand for AI skills or AI talent in job postings counts: AI is the implicit exposure.
   **Not** met when AI is only the researchers' method and neither AI exposure nor
   AI-related demand is the subject, when an AI system is built or evaluated on its own
   (a matching system, an LLM scored against human assessors), or when the record is a
   textbook, an index, a code or data deposit.
2. **A labour-market outcome.** Employment, hiring, vacancies or job postings, wages or
   earnings, hours, separations or layoffs, entry-level or junior hiring, freelance demand,
   skill demand, occupational mobility, or the rate of AI adoption across firms or workers.
   Demand for AI skills or AI talent in job postings is skill demand. Outcomes about firm
   value, revenue, profitability, operating performance or macroeconomic growth alone are
   not T3, and neither are perceived or intended outcomes (perceptions of job security,
   willingness to stay, willingness to pay, intentions to emigrate) on their own: a paper
   whose only outcomes are perceptions or intentions fails this criterion; it meets it when
   at least one named outcome is observed (adoption or usage of AI, turnover, retention,
   hiring), even beside perceptions. Recruitment efficiency, quality of hires, hiring
   practices and other HR processes are not labour-market outcomes; retention and
   separations are.
3. **Quantitative evidence from data** — administrative, payroll, platform, vacancy,
   survey, telemetry or census. Unlike T1, **no experimental design is required**: T3
   covers measurement, so descriptive and correlational work is in scope. Record the
   design so it can be reported. An essay, white paper, framework, review or synthesis of
   institutional reports that names no dataset and no analysis fails this criterion
   (answer **false**, not unclear), and so does a model calibrated to data without an
   analysis of the data, or a forecast of employment from a model. Answer **unclear** when
   the abstract presents the paper as a study but does not say what it rests on.
4. **Mapped to work units.** Occupations, industries, firms, regions, platforms, or
   workers in aggregate; workers or practitioners surveyed in aggregate are a work unit.

Simulations and forecasts with no data, and commentary, are excluded. A paper is a T3 study when criteria 1–4 are all met. Only the T3 criteria are judged here.
<!-- judge:end -->
