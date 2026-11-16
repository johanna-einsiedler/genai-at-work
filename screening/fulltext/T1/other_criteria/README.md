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

## Done

- **t1v3** (5 Nov 2026): `screening/criteria.md` criteria 1 and 2 reworded (AI in use while the measured work is
  produced, against the same work without it; the output of a work task or its emulation), prompt
  `screening/abstract/prompts/t1v3.md`. The full-text judge still reads t1v2 as its scores were made.

## Gold v2 (`gold_v2/`, `scripts/screening/gold_v2.py`)

t1v3 only narrows criteria 1 and 2, so a gold cell can change only where criterion 1 is true today (123 of the 150).
A fact pass lists each candidate's arms and outcomes (no verdicts); three rules flag the cells at stake (F1 no
AI-versus-no-AI comparison, F2 no outcome with the AI in use, F3 no work output with the AI in use, the last only
where criterion 2 is true today). The authors decide the flagged papers and a seeded audit of 15 unflagged includes,
mixed in unmarked, on `gold_v2/review.html`; `--build` writes `gold_v2/calibration_gold_v2.csv`.

**Built (6 Nov 2026):** coder 3 decided all 36 (`gold_v2/labels_coder3.json`); coder 2 decided them beside coder 3's labels
(`labels_coder2_compare.json`, agree on 30 of 36 papers; criterion 1 on 32, criterion 2 on 34). `calibration_gold_v2.csv`
is built from coder 2's file, so on the six disagreements coder 2's cell stands. Cells changed against v1: criterion 1 on 12
papers, criterion 2 on 8; verdicts 86 include / 49 exclude / 15 open (v1: 93 / 43 / 14), nine changed. Among the 70 gold
papers the sample-size gate passes or routes: 33 include, 30 exclude, 7 open on criteria 1, 2 and 4.

## Pass 2 on the gold (6 Nov 2026)

`FULLTEXT_PASS=2 python3 -m scripts.screening.fulltext_judge --ids gold_v2/gold_ids.txt`: the full-text judge with the
t1v3 criteria 1, 2 and 4 only (prompt `prompts/fulltext_t1v3_pass2.md`, hash bfeb69ba1e; criteria 3 and 5 are the
gate's), its own store `llm/bfeb69ba1e_<model>/` and `fulltext_scores.csv`. 150 gold papers, $14.90, 15 flagged for a
human (10 did not converge, 5 quotes not found). `python3 -m scripts.screening.pass2_eval` scores it against gold v2:
criterion 1 agrees on 94% of cells (t1v2: 91%; AI-versus-AI excludes now 27 of 28 found, were 18), criterion 2 on 88%
(86%), design 99%. On the 70 gate survivors a cut at 0.1 drops 22 of 30 gold excludes and 2 of 33 includes. Of the 26
disagreeing cells, 7 are on papers both coders decided in round 1 (their decisions stand, the user's call of 6 Nov) and
15 sit on gold-v1 cells no one re-read under t1v3 (non-generative tools, AI as tutor or feedback, puzzles and process
outcomes, emulated tasks now admitted by criterion 2): the 9 of those 15 that the sample-size gate passes or routes are `gold_v2/review_round2.html`
(the other 6 never reach this pass; their v1 cells stay).

**Round 2 built (6 Nov 2026):** one coder decided the nine (`gold_v2/labels_round2.json`); `calibration_gold_v2_1.csv` =
gold v2 with those cells (criterion 1 on 3 papers, criterion 2 on 6, design on 1; verdicts 90 include / 43 exclude / 17
open). The user accepts this gold as final. Against it the pass-2 judge agrees on 94% of criterion-1 cells, 92% of
criterion-2 cells, 99% of design cells. Among the 70 gate survivors (38 include / 24 exclude / 8 open) a cut at 0.05
drops 18 of 24 excludes and 3 of 38 includes; the includes the judge scores lowest are papers where the AI is a feedback
or tutoring tool, or is used in a phase before the measured work (t1v3's own exclusion sentence), which the coders read
as AI in use — an open conflict between the gold and the wording, for the authors.

**Gold v2.2 (6 Nov 2026, the user's decision):** the three gold includes the judge scores lowest on criterion 1 (AI as a
feedback or tutoring tool, or used in a phase before the measured work: adc2e1f5559d, 4f69f336a666, e30f80a03b9c) are
excluded — criterion 1 false, as t1v3 says and as t1v0 already said under criterion 2 ("an AI tutor, feedback tool or
training whose effect is measured afterwards, on unaided performance ... does not meet this"). Recorded as
`labels_round3_authors.json` with `review_round3_key.csv`; `calibration_gold_v2_2.csv` is the gold from here on
(90 → 87 include, 43 → 46 exclude, 17 open). Judge against it: criterion 1 96%, criterion 2 92%, design 99%. Gate
survivors 35 include / 27 exclude / 8 open: a cut at 0.05 drops 21 of 27 excludes and no include; 0.1 drops 23 and one.
The exclusion cut is fixed at 0.05 (the highest value that loses no gold include among the survivors, capped at 0.1;
also the conformal cut at alpha 0.05 from 35 includes).

## The pool under t1v3 and the exclusion audit (10 Nov 2026)

`FULLTEXT_PASS=2 python3 -m scripts.screening.fulltext_judge --ids survivor_ids.txt`: the 295 gate survivors (passed or
routed by the sample-size gate), 225 new papers plus the 70 gold survivors from cache; 0 errors, 53 survivors flagged by
the judge itself. Shares below each cut: 0.05 → 79 (27%), 0.1 → 91 (31%), 0.2 → 102 (35%), 0.5 → 117 (40%); 38 papers
sit in the 0.05–0.5 band and go on to extraction. The run is the first use of t1v3 on the pool; the user's `--approve`
record is pending.

**Exclusion audit** (`scripts/screening/excl_audit.py`): the 79 survivors below 0.05 are the automatic exclusions. 23 are
gold papers (decided; a796d7ebc3ec, the one the gold leaves open, passes on). The other 56 are read blind, all of them,
with 10 decoys mixed in unmarked (papers the judge keeps at 0.5 or above, seed 11): `excl_audit/key.csv` (groups and
judge scores; never shared), `excl_audit/audit.html` (criteria 1, 2 and 4 as t1v3 words them, title and PDF, nothing of
the judge). A paper is a confirmed exclusion when the coder finds a criterion false and passes on otherwise (all true or
anything unclear); with two coders a paper is confirmed only when both confirm. The hosted copy of the page
(https://claude.ai/artifact/6JnjYf3j4B5kAETf6mc4hd, private; labels saved in its store per coder name) links the PDFs in
the private bucket `gs://genai-at-work-pdfs/audit/` (project robustness-506221, EU; readers by IAM grant, nothing
public); `share/excl_audit.zip` is the same page with the PDFs beside it for a laptop. `--score` on the coders' exports
(or the store's documents, written out as `{coder, labels}` JSON) reports confirmed and passed-on papers per group, the
one-sided 95% bound on the share of judge exclusions that could not be confirmed, and writes `passed_on.txt`, the papers
that rejoin the pipeline. Written before any reading: the margin is 5 wrong exclusions per 100. All 56 are read, so for this pool the count is exact
(the k passed-on papers are read in full and rejoin); the one-sided 95% bound (0 of 56 → 5.2%, 1 → 8.2%, 2 → 10.9%) is the
statement about the judge's rate for later updates of the review, where the automatic exclusions will be sampled. Decoys measure the coders' strictness against the
judge, not the judge.

## The gate's second rule and the audit set (17 Nov 2026)

The user adopted the stricter gate rule (`n_first.routing_v2`, `sample_size/n_first_routing_v2.csv`): both runs over 200 → pass; both
at 200 or under, whatever the certainty or unit, or statistics per recipient only in both runs → exclude; no count, runs disagreeing
or mixed units → route. Over the 599: 388 excluded (304 + 84 by the new rule on papers the first version had routed), 147 passed
(117 + 30), 64 routed. The gate's exclusion audit becomes stratified: the 60 of the second set (first version) plus a random 30 of the
84 (`n_sample --set3`, with 15 rule-D passes mixed in unmarked), pooled into one bound over the 388 (`--score-set3`). The same page
settles the 38 routed papers the second pass keeps. Judge survivors: 211; below the cut 62 (17 gold excludes, 1 open passes on,
44 audited); kept 149 (28 in the 0.05–0.5 band). The cut re-checked on the 52 gold survivors: 0.05 catches 17 of 20 excludes and
loses no include (0.1 would lose one), so it stands. The audit page was re-drawn (`excl_audit --draw`: 44 + 10 decoys = 54) and
republished at the same link; the 12 papers that left it are gate exclusions now.
