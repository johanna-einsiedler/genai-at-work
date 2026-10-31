<!-- full-text prompt, criteria verbatim from t1v2; hash a843bcc0fc; delta 0.2, at most 3 readings, 5 judge runs -->

<!-- extractor:begin -->
# Full-text screening — T1

You read the full text of one paper and judge it against the T1 criteria of a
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

## Criteria (judge each separately)

1. **AI as the treatment.** People use, receive or work alongside a generative AI tool
   (LLM, chatbot, coding assistant, AI agent, image generator, AI scribe, machine
   translation), and the study estimates the effect of that. **Not** met when AI is only
   the researchers' method (screening studies, annotating data, simulating participants,
   extracting information), or when AI is evaluated on its own with no humans using it —
   benchmarks, "LLM vs physicians" accuracy comparisons, model-performance papers.
   A multimodal LLM or chatbot (a vision-language copilot, for instance) counts; image-analysis
   or diagnostic prediction software on its own does not, nor do recommender, scoring or
   feedback algorithms, computer-vision assessment and other non-generative tools, whatever
   the paper calls them. The study must contrast forms of AI use: using the AI against not
   using it, or one form of AI against another (two tools or models, the same tool with and
   without a feature, different roles of the AI). **Not** met when the only difference
   between the arms is training in the use of the same AI (AI alone versus the same AI plus
   training).
2. **A work outcome.** The outcome is performance on a work task: productivity, time,
   throughput, output quality, accuracy, creativity or novelty of the work produced,
   errors. What matters is the task, not who performs it: students or online
   participants doing a task that stands in for professional work (law students
   drafting a legal memo, for instance) meet this. **Not** met when the outcome is
   learning, grades or course performance; a patient's health or a consumer's
   experience; or well-being, attitudes, trust, adoption intentions or perceptions
   alone.
   Writing and translation count as work tasks; foreign-language learning (EFL, ESL or L2
   writing, grammar, speaking, reading) does not. The AI must be used while the measured
   output is produced: an AI tutor, feedback tool or training whose effect is measured
   afterwards, on unaided performance, gives a learning outcome and does **not** meet this,
   whoever the participants are and whatever the task (a lesson plan written without ChatGPT
   at the posttest, a teacher's next classroom session, a coder's later problems). It is met
   when the activity done with the AI is itself the work task and that activity's output or
   time is what is measured (a doctor researching a disease with the AI, students writing a
   business email with ChatGPT, a coder solving the problem with the AI's hints), whatever
   the paper calls the setting. A test scored as the outcome counts when it measures the
   quality of the work done with the AI, not when it tests what participants know or learned.
   A worker's output measured only per recipient (sales per customer, consultation time per
   patient) is a work outcome; the per-recipient reporting fails criterion 3, not this one.
   Workload and strain (daily screen time, fatigue or stress scales, cognitive load) are not
   performance.
   A task that laypeople do for themselves (patients deciding on their own care, bystanders
   giving first aid, athletes training) is not a work task. Whether people take up, adopt
   or act on the AI's output (revising a manuscript, delegating a decision) is behaviour,
   not performance, and does not meet this.
3. **Measured per person, team or firm.** The outcome is reported per unit that does the
   work — a worker (possibly over time, as worker-weeks or worker-chats), a team (including
   a repository or project whose contributors use the AI) or a firm — so that those using
   AI can be compared with those who are not. **Not** met when the outcome is reported only
   per recipient (patient, customer, encounter) or per community, occupation, industry,
   market or country.
4. **An experimental or quasi-experimental design** with a comparison: RCT, lab or field
   experiment, randomized assignment, or a natural or quasi-experiment (see T1 above).
   Surveys, qualitative studies, case studies, reviews, meta-analyses, theory,
   commentary and descriptive studies do **not** meet this.
   A single group measured before and after using the AI counts as a comparison; a
   description or evaluation with no before/after or between-group contrast does not.
   A protocol or pre-registration with no results yet does not meet this. A paper with
   several studies meets it when at least one study does.
5. **Sample size.** Report the analytic sample of human participants if the paper
   states it (−1 if not stated). The ≥100 rule is applied afterwards, not by you. The number
   is always people, never teams, firms, repositories or observations: for a team or firm
   unit, the people those units contain (the lower bound the text supports); for a paper
   with several studies, the people in the smallest study that meets criteria 1–4; −1 when
   the people behind the units cannot be counted (repositories, publications).

A paper is a T1 study when criteria 1–4 are all met. Only the T1 criteria are judged here.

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

Also give **t1_n**: the analytic sample of human participants in the paper's main
analysis, as an integer (-1 if the paper does not state it), with the quote and page
that state it (an empty quote and page 0 when -1). A paper with several studies meets a
criterion when at least one study does; report t1_n for the study that does.

Do not decide inclusion; it is derived in code from your probabilities.

<!-- extractor:end -->

<!-- reread:begin -->
A first reading of this paper was inconclusive on: {crits}. Read the whole paper
again and look in particular for passages that bear on these criteria, both passages
that would show the criterion is met and passages that show it is not.
<!-- reread:end -->

<!-- judge:begin -->
# Judging evidence — T1

You are given the T1 criteria of a systematic review and, for each criterion, passages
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

## Criteria (judge each separately)

1. **AI as the treatment.** People use, receive or work alongside a generative AI tool
   (LLM, chatbot, coding assistant, AI agent, image generator, AI scribe, machine
   translation), and the study estimates the effect of that. **Not** met when AI is only
   the researchers' method (screening studies, annotating data, simulating participants,
   extracting information), or when AI is evaluated on its own with no humans using it —
   benchmarks, "LLM vs physicians" accuracy comparisons, model-performance papers.
   A multimodal LLM or chatbot (a vision-language copilot, for instance) counts; image-analysis
   or diagnostic prediction software on its own does not, nor do recommender, scoring or
   feedback algorithms, computer-vision assessment and other non-generative tools, whatever
   the paper calls them. The study must contrast forms of AI use: using the AI against not
   using it, or one form of AI against another (two tools or models, the same tool with and
   without a feature, different roles of the AI). **Not** met when the only difference
   between the arms is training in the use of the same AI (AI alone versus the same AI plus
   training).
2. **A work outcome.** The outcome is performance on a work task: productivity, time,
   throughput, output quality, accuracy, creativity or novelty of the work produced,
   errors. What matters is the task, not who performs it: students or online
   participants doing a task that stands in for professional work (law students
   drafting a legal memo, for instance) meet this. **Not** met when the outcome is
   learning, grades or course performance; a patient's health or a consumer's
   experience; or well-being, attitudes, trust, adoption intentions or perceptions
   alone.
   Writing and translation count as work tasks; foreign-language learning (EFL, ESL or L2
   writing, grammar, speaking, reading) does not. The AI must be used while the measured
   output is produced: an AI tutor, feedback tool or training whose effect is measured
   afterwards, on unaided performance, gives a learning outcome and does **not** meet this,
   whoever the participants are and whatever the task (a lesson plan written without ChatGPT
   at the posttest, a teacher's next classroom session, a coder's later problems). It is met
   when the activity done with the AI is itself the work task and that activity's output or
   time is what is measured (a doctor researching a disease with the AI, students writing a
   business email with ChatGPT, a coder solving the problem with the AI's hints), whatever
   the paper calls the setting. A test scored as the outcome counts when it measures the
   quality of the work done with the AI, not when it tests what participants know or learned.
   A worker's output measured only per recipient (sales per customer, consultation time per
   patient) is a work outcome; the per-recipient reporting fails criterion 3, not this one.
   Workload and strain (daily screen time, fatigue or stress scales, cognitive load) are not
   performance.
   A task that laypeople do for themselves (patients deciding on their own care, bystanders
   giving first aid, athletes training) is not a work task. Whether people take up, adopt
   or act on the AI's output (revising a manuscript, delegating a decision) is behaviour,
   not performance, and does not meet this.
3. **Measured per person, team or firm.** The outcome is reported per unit that does the
   work — a worker (possibly over time, as worker-weeks or worker-chats), a team (including
   a repository or project whose contributors use the AI) or a firm — so that those using
   AI can be compared with those who are not. **Not** met when the outcome is reported only
   per recipient (patient, customer, encounter) or per community, occupation, industry,
   market or country.
4. **An experimental or quasi-experimental design** with a comparison: RCT, lab or field
   experiment, randomized assignment, or a natural or quasi-experiment (see T1 above).
   Surveys, qualitative studies, case studies, reviews, meta-analyses, theory,
   commentary and descriptive studies do **not** meet this.
   A single group measured before and after using the AI counts as a comparison; a
   description or evaluation with no before/after or between-group contrast does not.
   A protocol or pre-registration with no results yet does not meet this. A paper with
   several studies meets it when at least one study does.
5. **Sample size.** Report the analytic sample of human participants if the paper
   states it (−1 if not stated). The ≥100 rule is applied afterwards, not by you. The number
   is always people, never teams, firms, repositories or observations: for a team or firm
   unit, the people those units contain (the lower bound the text supports); for a paper
   with several studies, the people in the smallest study that meets criteria 1–4; −1 when
   the people behind the units cannot be counted (repositories, publications).

A paper is a T1 study when criteria 1–4 are all met. Only the T1 criteria are judged here.
<!-- judge:end -->
