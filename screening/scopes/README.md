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
