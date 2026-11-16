<!-- full-text prompt, criteria verbatim from t1v3; hash bfeb69ba1e; delta 0.2, at most 3 readings, 5 judge runs -->

<!-- extractor:begin -->
# Full-text screening — T1

You read the full text of one paper and judge it against the T1 criteria of a
systematic review. The criteria are reproduced below; you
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

1. **AI as the treatment.** A generative AI tool (LLM, chatbot, coding assistant, AI agent,
   image generator, AI scribe, machine translation) is used while the measured work is
   produced, compared with the same work done without it. **Not** met when the AI is used
   only before the measurement, as a tutor, feedback tool or practice aid whose effect is
   measured afterwards on unaided performance, whoever the participants are and whatever the
   task (a lesson plan written without ChatGPT at the posttest, a teacher's next classroom
   session, a coder's later problems). **Not** met either when both arms use AI (two tools or
   models, the same tool with and without a feature, different roles of the AI, the same AI
   with and without training in its use), or when AI is only the researchers' method
   (screening studies, annotating data, simulating participants, extracting information) or
   is evaluated on its own with no humans using it — benchmarks, "LLM vs physicians"
   accuracy comparisons, model-performance papers. At least one outcome measured with the AI
   in use is enough: it is met when the activity done with the AI is itself the work task and
   that activity's output or time is measured (a doctor researching a disease with the AI,
   students writing a business email with ChatGPT, a coder solving the problem with the AI's
   hints), whatever the paper calls the setting.
   A multimodal LLM or chatbot (a vision-language copilot, for instance) counts; image-analysis
   or diagnostic prediction software on its own does not, nor do recommender, scoring or
   feedback algorithms, computer-vision assessment and other non-generative tools, whatever
   the paper calls them.
2. **A work outcome.** The output of a work task, or of a task built to emulate one, judged
   on time, quantity, quality or accuracy (productivity, throughput, errors, creativity or
   novelty of the work produced). Students or online participants meet this when the task
   emulates job output, such as law students drafting a legal memo: what matters is the task,
   not who performs it. **Not** met: grades, exam or knowledge-test scores; puzzles and
   reasoning items that stand for no job, such as cognitive reflection items, anagrams or
   trivia; how people worked rather than what they produced, such as reliance, discourse or
   metacognition. Nor is it met by a patient's health or a consumer's experience, or by
   well-being, attitudes, trust, adoption intentions or perceptions alone.
   Writing and translation count as work tasks; foreign-language learning (EFL, ESL or L2
   writing, grammar, speaking, reading) does not. A test scored as the outcome counts when it
   measures the quality of the work done with the AI, not when it tests what participants
   know or learned.
   A worker's output measured only per recipient (sales per customer, consultation time per
   patient) is a work outcome; the per-recipient reporting fails criterion 3, not this one.
   Workload and strain (daily screen time, fatigue or stress scales, cognitive load) are not
   performance.
   A task that laypeople do for themselves (patients deciding on their own care, bystanders
   giving first aid, athletes training) is not a work task. Whether people take up, adopt
   or act on the AI's output (revising a manuscript, delegating a decision) is behaviour,
   not performance, and does not meet this.
4. **An experimental or quasi-experimental design** with a comparison: RCT, lab or field
   experiment, randomized assignment, or a natural or quasi-experiment (see T1 above).
   Surveys, qualitative studies, case studies, reviews, meta-analyses, theory,
   commentary and descriptive studies do **not** meet this.
   A single group measured before and after using the AI counts as a comparison; a
   description or evaluation with no before/after or between-group contrast does not.
   A protocol or pre-registration with no results yet does not meet this. A paper with
   several studies meets it when at least one study does.
A paper is a T1 study when criteria 1, 2 and 4 are all met. Only these three are judged here: criteria 3 (measured per person, team or firm) and 5 (sample size) are decided separately, by a sample-size pass, not by you.

## How to answer

For each of the three criteria give:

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

1. **AI as the treatment.** A generative AI tool (LLM, chatbot, coding assistant, AI agent,
   image generator, AI scribe, machine translation) is used while the measured work is
   produced, compared with the same work done without it. **Not** met when the AI is used
   only before the measurement, as a tutor, feedback tool or practice aid whose effect is
   measured afterwards on unaided performance, whoever the participants are and whatever the
   task (a lesson plan written without ChatGPT at the posttest, a teacher's next classroom
   session, a coder's later problems). **Not** met either when both arms use AI (two tools or
   models, the same tool with and without a feature, different roles of the AI, the same AI
   with and without training in its use), or when AI is only the researchers' method
   (screening studies, annotating data, simulating participants, extracting information) or
   is evaluated on its own with no humans using it — benchmarks, "LLM vs physicians"
   accuracy comparisons, model-performance papers. At least one outcome measured with the AI
   in use is enough: it is met when the activity done with the AI is itself the work task and
   that activity's output or time is measured (a doctor researching a disease with the AI,
   students writing a business email with ChatGPT, a coder solving the problem with the AI's
   hints), whatever the paper calls the setting.
   A multimodal LLM or chatbot (a vision-language copilot, for instance) counts; image-analysis
   or diagnostic prediction software on its own does not, nor do recommender, scoring or
   feedback algorithms, computer-vision assessment and other non-generative tools, whatever
   the paper calls them.
2. **A work outcome.** The output of a work task, or of a task built to emulate one, judged
   on time, quantity, quality or accuracy (productivity, throughput, errors, creativity or
   novelty of the work produced). Students or online participants meet this when the task
   emulates job output, such as law students drafting a legal memo: what matters is the task,
   not who performs it. **Not** met: grades, exam or knowledge-test scores; puzzles and
   reasoning items that stand for no job, such as cognitive reflection items, anagrams or
   trivia; how people worked rather than what they produced, such as reliance, discourse or
   metacognition. Nor is it met by a patient's health or a consumer's experience, or by
   well-being, attitudes, trust, adoption intentions or perceptions alone.
   Writing and translation count as work tasks; foreign-language learning (EFL, ESL or L2
   writing, grammar, speaking, reading) does not. A test scored as the outcome counts when it
   measures the quality of the work done with the AI, not when it tests what participants
   know or learned.
   A worker's output measured only per recipient (sales per customer, consultation time per
   patient) is a work outcome; the per-recipient reporting fails criterion 3, not this one.
   Workload and strain (daily screen time, fatigue or stress scales, cognitive load) are not
   performance.
   A task that laypeople do for themselves (patients deciding on their own care, bystanders
   giving first aid, athletes training) is not a work task. Whether people take up, adopt
   or act on the AI's output (revising a manuscript, delegating a decision) is behaviour,
   not performance, and does not meet this.
4. **An experimental or quasi-experimental design** with a comparison: RCT, lab or field
   experiment, randomized assignment, or a natural or quasi-experiment (see T1 above).
   Surveys, qualitative studies, case studies, reviews, meta-analyses, theory,
   commentary and descriptive studies do **not** meet this.
   A single group measured before and after using the AI counts as a comparison; a
   description or evaluation with no before/after or between-group contrast does not.
   A protocol or pre-registration with no results yet does not meet this. A paper with
   several studies meets it when at least one study does.
A paper is a T1 study when criteria 1, 2 and 4 are all met. Only these three are judged here: criteria 3 (measured per person, team or firm) and 5 (sample size) are decided separately, by a sample-size pass, not by you.
<!-- judge:end -->
