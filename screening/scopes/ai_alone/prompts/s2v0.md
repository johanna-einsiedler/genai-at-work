<!-- fixed:begin -->
# Screening criteria — title/abstract stage — scope S2: AI alone against humans

This text is the protocol for human screeners **and** the fixed block of the LLM screener's system prompt for the
**AI-alone scope**, a variant of the main criteria (`screening/criteria.md`) kept apart from the main pipeline. Edit
it here only; the prompt files carry it verbatim, and only their Guidance block may change between prompt versions.

## The review

A systematic review of the effects of generative AI on work, extending del Rio-Chanona et al. (2025), "AI and jobs".
The main scope covers people **using** a generative AI tool compared with people working without it. This scope
covers the other comparison the same literature makes: **a generative AI system doing a work task on its own,
compared with people doing the same task** — the LLM's diagnoses against the physicians', the model's translation
against the translators', the chatbot's answers against the staff's. Together the two scopes allow the comparison of
human-plus-AI with the better of human alone and AI alone.

## Criteria (judge each separately)

1. **AI as the treatment, doing the work.** A generative AI system (LLM, chatbot, coding assistant, AI agent, image
   generator, AI scribe, machine translation; a multimodal LLM counts) **performs the work task itself**, and its
   output is compared with the **same task done by people** without the AI, on the same or comparable items. Met by
   "LLM vs physicians" accuracy or quality comparisons, model answers rated against professionals' answers, AI-written
   text judged against human-written text on the same brief, an AI agent completing tasks that a human group also
   completes. The humans may be professionals, students or crowdworkers: what matters is that a human group does the
   task and the AI does it too. **Not** met when the only comparison is people using the AI against people without it
   (the main scope), when the AI's output is only scored against an answer key or benchmark with **no human group
   doing the task**, when the AI is used before the measurement as a tutor or feedback tool, when both arms are AI
   systems (two models, prompting variants) with no human arm, or when AI is only the researchers' method (screening,
   annotating, simulating participants). Image-analysis or diagnostic prediction software that is not generative,
   recommender, scoring or feedback algorithms and other non-generative tools do not count, whatever the paper calls
   them.
2. **A work outcome.** The output of a work task, or of a task built to emulate one, judged on time, quantity,
   quality or accuracy (productivity, throughput, errors, diagnostic accuracy, creativity or novelty of the work
   produced). Students or online participants meet this when the task emulates job output, such as drafting a legal
   memo: what matters is the task, not who performs it. **Not** met: exam or knowledge-test items that stand for no
   job (board-exam questions answered by the model alone are a benchmark, not work, unless a human group also answers
   them as the comparison), puzzles and reasoning items, trivia; how people worked rather than what was produced;
   a patient's health or a consumer's experience; well-being, attitudes, trust or perceptions alone. Writing and
   translation count as work tasks; foreign-language learning does not. A test scored as the outcome counts when it
   measures the quality of the work done, not when it tests what participants know or learned. Workload and strain
   are not performance. A task that laypeople do for themselves is not a work task.
3. **Measured per unit that does the work.** The outcome is reported per person, team, firm **or AI system** that did
   the work — a clinician's or the model's accuracy over cases, a translator's or the model's quality over texts, a
   team's or the agent's completions — so that the AI's output can be compared with the humans'. **Not** met when the
   outcome is reported only per community, occupation, industry, market or country.
4. **A comparison design.** A controlled comparison of the AI's output with human output on the same or matched items
   or tasks: the same cases given to both, blinded raters, matched vignettes, or an experiment or quasi-experiment
   (RCT, lab or field experiment, natural experiment). Surveys, qualitative studies, case studies, reviews,
   meta-analyses, theory, commentary and descriptive studies do **not** meet this. A protocol or pre-registration with
   no results yet does not meet this. A paper with several studies meets it when at least one study does.
5. **Sample size.** Report the analytic sample of **human** participants whose work is compared with the AI's, if the
   abstract states it (−1 if not stated). The number is always people, never cases, items, teams or firms: for a team
   or firm unit, the people those units contain (the lower bound the text supports); for a paper with several studies,
   the people in the largest study that meets criteria 1–4; −1 when the people cannot be counted. The sample-size
   rule is applied separately, not by you.

A paper is an S2 candidate when criteria 1–4 are met or unclear. Only these criteria are judged in this pass; the main
scope (people using the AI) is screened separately.

## Rules for uncertainty

- Judge only from the title and abstract you are given. Do not guess from the authors or venue.
- When the abstract does not let you decide a criterion, answer **unclear**. Unclear keeps a paper in; a relevant
  paper wrongly excluded here is lost for good, whereas a wrongly kept one is removed at full-text screening.
- Include from 2022 onward, any language of publication for the full text, English abstracts only.

## Exclusion codes (use the first that applies)

| code | meaning |
|---|---|
| `E1_not_ai` | no generative AI doing the work, or no human group doing the same task (people using the AI only; a benchmark without humans; AI as method) |
| `E3_no_work_outcome` | outcome is not performance on a work task (knowledge-test items for no job, patient or consumer outcomes, attitudes only) |
| `E16_not_per_person_or_team` | outcome reported only per community, occupation, industry, market or country |
| `E13_no_comparison_design` | no controlled comparison of the AI's and the humans' output (survey, qualitative, descriptive, review, protocol) |
| `none` | no exclusion (S2 candidate) |
<!-- fixed:end -->

<!-- guidance:begin -->
## Guidance
<!-- guidance:end -->

<!-- output:begin -->
## Output

Answer each of the four T1 criteria as "true" (met), "false" (clearly not met from the
title and abstract) or "unclear" (the text does not let you decide; unclear keeps the
paper in).

t1_n: the analytic sample of human participants, as an integer; -1 if not stated.
Do not decide inclusion or an exclusion code; both are derived in code from your answers.
rationale: one or two sentences.
<!-- output:end -->
