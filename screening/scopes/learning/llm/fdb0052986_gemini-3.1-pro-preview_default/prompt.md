<!-- fixed:begin -->
# Screening criteria — title/abstract stage — scope S3: learning outcomes

This text is the protocol for human screeners **and** the fixed block of the LLM screener's system prompt for the
**learning scope**, a variant of the main criteria (`screening/criteria.md`) kept apart from the main pipeline. Edit
it here only; the prompt files carry it verbatim, and only their Guidance block may change between prompt versions.

## The review

A systematic review of the effects of generative AI on work, extending del Rio-Chanona et al. (2025), "AI and jobs".
The main scope covers the performance of work done **with** a generative AI tool against the same work done without
it. This scope covers what the main scope sets aside: **what people know or can do afterwards, without the AI**, when
they have learned, practised or worked with a generative AI tool — the coder's later unaided problems, the student's
post-test, the trainee's retention test, the clinician's skill on the next case. Both scopes ask whether the AI
changes what people produce; this one measures it after the AI is gone.

## Criteria (judge each separately)

1. **AI as the treatment for the people who learn.** A generative AI tool (LLM, chatbot, coding assistant, AI tutor,
   AI agent, image generator, machine translation; a multimodal LLM counts) is **used by the participants** — as a
   tutor, feedback tool, practice aid, assistant or tool during their learning, training or work — compared with the
   same learning, training or work **without it** (no tool, a conventional tutor or resource, a non-AI tool). The
   effect may be measured afterwards on unaided performance; that is the point of this scope. **Not** met when the
   participants never use the tool themselves and only receive material it produced (AI-generated narration or
   voice-over, AI-written texts, questions or feedback handed to them by the researchers): the AI is then the
   researchers' production method, not the learners' tool. **Not** met when both
   arms use AI (two tools or models, the same tool with and without a feature, with and without training in its use),
   when the AI is only the researchers' method (screening, annotating, scoring, simulating participants), or when the
   AI is evaluated on its own with no humans using it (benchmarks, "LLM vs physicians" comparisons). Non-generative
   software — recommender, scoring or feedback algorithms, intelligent tutoring systems without a generative model,
   computer-vision assessment — does not count, whatever the paper calls it.
2. **A learning outcome, measured without the AI.** Knowledge or skill measured **after** the treatment with the AI
   **not in use**: a post-test, exam or knowledge test; a retention or delayed test; a transfer test to new items;
   later unaided performance on the same kind of task (the next problems solved without the assistant, the next
   lesson taught, the next case handled); a graded assignment produced without the AI; skill ratings of unaided
   performance. A foreign-language test counts here (language is a skill learned). **Not** met: outcomes measured
   while the AI is in use (the main scope: the quality or time of the work done with it); grades for AI-assisted work;
   self-reported learning, confidence, motivation, engagement, satisfaction, attitudes, trust or well-being alone;
   how people worked (reliance, discourse, metacognition) rather than what they afterwards know or can do; a
   patient's health or a consumer's experience. At least one unaided measure of knowledge or skill is enough.
3. **Measured per person or team.** The outcome is reported per learner or worker (possibly over time), or per team or
   class that used the AI, so that those who used the AI can be compared with those who did not. **Not** met when the
   outcome is reported only per recipient (patient, customer), or per community, occupation, industry, market or
   country.
4. **An experimental or quasi-experimental design** with a comparison: RCT, lab, field or classroom experiment,
   randomized assignment, or a natural or quasi-experiment (difference-in-differences, staggered rollout, event study,
   regression discontinuity, instrumental variables). Surveys, qualitative studies, case studies, reviews,
   meta-analyses, theory, commentary and descriptive studies do **not** meet this. A single group measured before and
   after using the AI counts as a comparison; a description or evaluation with no before/after or between-group
   contrast does not. A protocol or pre-registration with no results yet does not meet this. A paper with several
   studies meets it when at least one study does.
5. **Sample size.** Report the analytic sample of human participants if the abstract states it (−1 if not stated).
   The number is always people, never classes, teams or observations: for a class or team unit, the people those units
   contain (the lower bound the text supports); for a paper with several studies, the people in the largest study that
   meets criteria 1–4; −1 when the people cannot be counted. The sample-size rule is applied separately, not by you.

A paper is an S3 candidate when criteria 1–4 are met or unclear. Only these criteria are judged in this pass; the main
scope (work performance with the AI in use) is screened separately.

## Rules for uncertainty

- Judge only from the title and abstract you are given. Do not guess from the authors or venue.
- When the abstract does not let you decide a criterion, answer **unclear**. Unclear keeps a paper in; a relevant
  paper wrongly excluded here is lost for good, whereas a wrongly kept one is removed at full-text screening.
- Include from 2022 onward, any language of publication for the full text, English abstracts only.

## Exclusion codes (use the first that applies)

| code | meaning |
|---|---|
| `E1_not_ai` | no generative AI used by the participants (both arms AI; AI as method; AI evaluated on its own; non-generative software) |
| `E3_no_work_outcome` | no unaided measure of knowledge or skill (outcomes only with the AI in use, grades for AI-assisted work, self-reports, attitudes, patient or consumer outcomes) |
| `E16_not_per_person_or_team` | outcome reported only per recipient or per community, occupation, industry, market or country |
| `E13_no_comparison_design` | empirical but not experimental or quasi-experimental (survey, qualitative, descriptive, review, protocol) |
| `none` | no exclusion (S3 candidate) |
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
