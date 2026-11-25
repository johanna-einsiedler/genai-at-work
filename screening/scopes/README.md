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

Both scopes over the 2,526 candidates, as a triage: one run each, then four further runs on the records the first run did not
exclude, so that every record that goes forward has five runs. The abstract-stage sample-size gate applies (runs from
25 Nov 2026). S3 ran with prompt s3v1: criterion 1 no longer admits material the AI produced for learners who never used it.

| scope | prompt | excluded by the one run | of which by the sample-size gate | kept after five runs | all four criteria met | to full text | spend |
|---|---|---:|---:|---:|---:|---:|---:|
| S2 AI alone vs humans | s2v0 | 2,383 | 34 | 143 | 107 | 36 | $40.81 |
| S3 learning outcomes | s3v1 | 2,373 | 458 | 153 | 49 | 104 | $41.95 |

The decisions are in each scope's `decisions.jsonl` and `queues/`; `survivors_run1.txt` lists the records the first run kept.
A single run excludes on one "false", where the main pipeline needs five, so the triage is stricter than the main screening:
an exclusion audit of a random sample of each scope's exclusions is the check before either scope enters the review.
