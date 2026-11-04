# Full-text screening on the other criteria

The second screening pass: after the sample-size gate (`../sample_size/`, criterion 5 and the per-unit criterion 3),
the full-text judge reads the papers that passed or were routed and decides criteria 1, 2 and 4 — AI as the treatment
(an AI-versus-no-AI contrast; two forms of AI use against each other do not count, as at the abstract stage), a work
outcome, an experimental or quasi-experimental design.

Planned here (4 Nov 2026): the criteria text of this pass (t1v3, criterion 1 narrowed to AI versus no AI), the
gold standard v2 (the 150 calibration papers re-derived under t1v3, with the full-text verdicts), a new blind
calibration set drawn from the gate's survivors and labelled by two coders, and the judge's evaluation on it.

Until the redo, the judge's current scores and the first calibration live in `../T1/` (fulltext_scores.csv, the
calibration files, the llm stores) and the abstract-stage results in `screening/abstract/T1/`.
