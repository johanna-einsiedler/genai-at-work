# Scope variants of the abstract screening (kept apart from the main pipeline)

Two extensions the review is considering (24 Nov 2026): **(S2) AI alone against humans** on the same work task, and
**(S3) learning outcomes** of working or studying with generative AI. Each is a variant of the T1 criteria: S2 rewrites
criterion 1 (the AI does the work, compared with people doing it) and the unit of criterion 3; S3 rewrites criterion 1
(the AI is used as tutor, aid or assistant; the effect may be measured afterwards) and criterion 2 (knowledge or skill
measured without the AI). Criteria 4 and 5 are unchanged. The candidates are the abstract-stage exclusions under
`E1_not_ai` and `E3_no_work_outcome` (`ids_E1_E3.txt`, 2,526 records from `screening/abstract/queues/excluded.csv`):
those are the two reasons under which an AI-alone or a learning paper leaves the main pipeline.

Everything here is separate from `screening/abstract/`: the scope's criteria file is its own, the prompt versions,
their log and the model's runs live under the scope's folder, and nothing writes to `decisions.jsonl` or the queues.
The judge's answer fields keep their names (`t1_ai_treatment`, `t1_work_outcome`, `t1_per_person_team`, `t1_design`,
`t1_n`); under a scope they answer that scope's criterion 1 to 4 as written in its `criteria.md`.

    S=/abs/path/screening/scopes/ai_alone            # or .../learning
    export SCREENING_DIR=$S SCREENING_CRITERIA=$S/criteria.md FULLTEXT_DIR=$S/fulltext
    python3 -m scripts.screening.prompts --init s2v0 --tiers T1          # the prompt: this criteria.md + empty Guidance
    python3 -m scripts.screening.llm_screen --prompt s2v0 --ids $S/../ids_E1_E3.txt --runs 5 --effort default --estimate
    python3 -m scripts.screening.llm_screen --prompt s2v0 --ids $S/../ids_E1_E3.txt --runs 1 --effort default --limit 25 --yes   # pilot
    python3 -m scripts.screening.evaluate --prompt s2v0 --effort default --pool    # decisions under $S only (SCREENING_DIR and FULLTEXT_DIR set)

`SCREENING_CRITERIA` (scripts/paths.py) points the fixed block of the prompt at the scope's criteria file; without it the
main `screening/criteria.md` is used and the prompt check would refuse a scope prompt. Cost at the main run's rate
(about $0.012 a call with gemini-3.1-pro-preview): one run over the 2,526 records ≈ $30 a scope, five runs ≈ $150 a scope.

| scope | folder | criterion changed | candidates |
|---|---|---|---|
| S2 AI alone vs humans | `ai_alone/` | 1 (the AI does the work), 3 (per person, team, firm or AI system) | E1 and E3 exclusions |
| S3 learning outcomes | `learning/` | 1 (AI as tutor, aid or assistant; effect measured afterwards), 2 (knowledge or skill measured without the AI) | E1 and E3 exclusions |

## The full runs (25 Nov 2026)

Both scopes over the 2,526 candidates, five runs on every record, decided by the main screening's rule: each criterion is
"true" or "false" only when all five runs agree, and a record is excluded when a criterion is "false" in all five. The
abstract-stage sample-size gate applies (every run states 200 people or fewer; runs from 25 Nov 2026). S3 ran with prompt
s3v1: criterion 1 no longer admits material the AI produced for learners who never used it.

| scope | prompt | excluded | of which by the sample-size gate | kept | all four criteria met | to full text | spend |
|---|---|---:|---:|---:|---:|---:|---:|
| S2 AI alone vs humans | s2v0 | 2,350 | 35 | 176 | 109 | 67 | $160.44 |
| S3 learning outcomes | s3v1 | 2,350 | 481 | 176 | 50 | 126 | $165.17 |

The equal totals are a coincidence: the two scopes keep different records (5 in both).

The runs went in two steps. First a triage: one run on every record, then four further runs on the records it kept
(`survivors_run1.txt`); that excluded 2,383 (S2) and 2,373 (S3) on a single "false" and cost $40.81 and $41.95. Then the
four further runs on the records the triage had excluded ($119.63 and $123.59). Five runs keep 33 (S2) and 23 (S3) of
the triage's exclusions, 1.4% and 1.0%: 2 and 1 meet all four criteria, the rest go to full text. Most of them are close
calls: of S2's 33, 14 had a "false" in four of the five runs and 4 in all five (on different criteria); of S3's 23, 9 and
1. Two in each scope had been excluded by the gate on the first run's size alone. One run in each scope failed (one record
with four runs).

The decisions are in each scope's `decisions.jsonl` and `queues/`. As for the main screening, an exclusion audit of a
random sample of each scope's exclusions is the check before either scope enters the review.
