# The abstract's claims — Too Late to Prune: Generative AI, the Screen, and Team Creative Decisions (a2b5575a20df)

Two calls run 2026-11-17 16:47 with gemini-3.1-pro-preview, prompt version de773e57b5; 34,383 input and 11,428 output tokens, about $0.21. The abstract as printed in the PDF (p. 1, anchored); the introduction pp. 1–9 (19,704 characters, ending at heading: 2.3 Timing, Quality, and Composition), 137 sentences.

10 sentences, 6 results: 4 with a number, 2 without (1 given one by the introduction); 6 restated in the introduction. Against the record: 0 exact, 1 consistent, 4 partial, 1 none; 8/25 stated numbers printed in the mapped estimates.

## The abstract, sentence by sentence

| id | kind | sentence | numbers stated | restated in the introduction | estimates | coverage | numbers printed? | why / flags |
|---|---|---|---|---|---|---|---|---|
| A1 | background | Generative AI makes options cheap and shifts the bottleneck of creative work from generating options to screening them. |  |  |  |  |  |  |
| A2 | background | We argue that AI’s value depends on whether its options arrive before or after the team’s screen. |  |  |  |  |  |  |
| A3 | background | In our model, early options compete for a place in the portfolio; late options arrive after that competition and are kept unscreened. |  |  |  |  |  |  |
| A4 | method | In a preregistered experiment, we randomly assigned 148 three-person teams to five schedules of access to the same language model during a product-design task with timed search and selection stages. | 148, three, five |  |  |  |  |  |
| A5 | result | Moving the same 15 minutes of access from search to selection lowered expert-rated creativity by 0.62 standard deviations, although teams used the model at similar rates. | 15, 0.62 | I36 (p. 3): “In the two focal conditions, teams had access to the assistant for the same 15 minutes, either during search, before the gate (early access), or during selection, after it (late access).” I37 (p. 3): “They used it at similar rates in the two conditions (14.9 and 13.8 queries per team).” I43 (p. 3): “Teams with early access produced submissions rated 0.36 points higher than those of teams with late access (Hedges’ g = 0.62, p = 0.018) and 0.49 points higher than those of teams without AI ( g = 0.83).” | E5_T2_1 | partial | 15 (abstract): not printed; 0.62 (abstract): not printed; 15 (I36): not printed; two (I36): not printed; 14.9 (I37): not printed; 13.8 (I37): not printed; two (I37): not printed; 0.36 (I43): rounded in E5_T2_1.effect_reported; 0.62 (I43): not printed; 0.018 (I43): not printed; 0.49 (I43): not printed; 0.83 (I43): not printed | The record lacks the standardized effect size of 0.62 standard deviations (providing the difference in points in E5 instead), the 15-minute task duration, and the specific usage rates of 14.9 and 13.8 queries per team. |
| A6 | result | Platform logs locate the difference at the screen. |  | I40 (p. 3): “Platform logs let us reconstruct each team’s idea funnel: the pool of ideas it held at the gate, the share of that pool that reached the submission, and the origin of the submitted text.” I46 (p. 4): “Second, the funnel shows where the difference arises.” |  | none |  | A qualitative framing statement about the funnel analysis that the record does not estimate as such. |
| A7 | result | Early access enlarged the pool of ideas fivefold, and teams pruned it. | fivefold | I47 (p. 4): “Early access enlarged the pool at the gate fivefold, from about 4 to about 20 distinct ideas, and teams pruned it to fewer than three proposals; a calibration of the model indicates that a pool of this size can account for the early-access gain.” | E41_tbl4, E52_tbl4 | partial | 4 (I47): rounded in E41_tbl4.mean_ref; 20 (I47): rounded in E41_tbl4.mean_treat; three (I47): rounded in E52_tbl4.mean_treat | The fivefold increase is a computed ratio of the treatment and reference means (19.8 and 3.9) in E41; pruning to fewer than three proposals is a qualitative summary of the treatment mean of 2.87 in E52. ⚑ every stated number printed, but not called exact |
| A8 | result | Late-access teams reached the screen with the same small pool as teams without AI and then searched again, devoting 29% of their selection-stage queries to generating new options, compared with 11% for teams with access throughout. | 29%, 11% | I48 (p. 4): “Late-access teams reached the gate with the same small pool as teams without AI and then largely abandoned it: only 5% of their submitted text existed before the gate, compared with 22% for teams without AI and 71% for teams with early access.” I50 (p. 4): “Third, teams that first received the assistant after the gate used it to search again.” I51 (p. 4): “In the same selection window and under the same system prompt, which directed the assistant toward refinement, teams with late access devoted 29% of their queries to generating new options, compared with 11% for teams with continuous access.” | E43_tbl4, E86_main | partial | 29% (abstract): rounded in E86_main.mean_treat; 11% (abstract): exact in E86_main.mean_ref; 5% (I48): not printed; 22% (I48): not printed; 71% (I48): not printed; 29% (I51): rounded in E86_main.mean_treat; 11% (I51): exact in E86_main.mean_ref | The percentages 29% and 11% are rounded from the explicitly printed means 29.1 and 11.0 in E86; reaching the screen with the same small pool is supported by the near-zero difference in E43. |
| A9 | result | Late access added breadth, not quality: these teams submitted 73% more proposals than did teams without AI. | 73% | I54 (p. 4): “Late access added breadth, not quality: these teams submitted 73% more proposals than did teams without AI, with no detectable gain in rated creativity.” | E2_T2_1, E53_tbl5 | partial | 73% (abstract): not printed; 73% (I54): not printed | The 73% increase is a computed percentage based on the effect and reference mean (1.53 and 2.1) in E53; the lack of a quality gain rests on the non-significant difference in Rated creativity in E2. |
| A10 | result | Language-model judges detected the benefit of access but not the cost of late timing. |  | I57 (p. 4): “A panel of ten frontier language models detected the benefit of access but not the cost of late timing.” | E96_main, E97_main, E100_main | consistent | ten (I57): not printed |  |

## Claims the record does not back in full

- **A5** (partial): “Moving the same 15 minutes of access from search to selection lowered expert-rated creativity by 0.62 standard deviations, although teams used the model at similar rates.” — The record lacks the standardized effect size of 0.62 standard deviations (providing the difference in points in E5 instead), the 15-minute task duration, and the specific usage rates of 14.9 and 13.8 queries per team.
- **A6** (none): “Platform logs locate the difference at the screen.” — A qualitative framing statement about the funnel analysis that the record does not estimate as such.
- **A7** (partial): “Early access enlarged the pool of ideas fivefold, and teams pruned it.” — The fivefold increase is a computed ratio of the treatment and reference means (19.8 and 3.9) in E41; pruning to fewer than three proposals is a qualitative summary of the treatment mean of 2.87 in E52.
- **A8** (partial): “Late-access teams reached the screen with the same small pool as teams without AI and then searched again, devoting 29% of their selection-stage queries to generating new options, compared with 11% for teams with access throughout.” — The percentages 29% and 11% are rounded from the explicitly printed means 29.1 and 11.0 in E86; reaching the screen with the same small pool is supported by the near-zero difference in E43.
- **A9** (partial): “Late access added breadth, not quality: these teams submitted 73% more proposals than did teams without AI.” — The 73% increase is a computed percentage based on the effect and reference mean (1.53 and 2.1) in E53; the lack of a quality gain rests on the non-significant difference in Rated creativity in E2.

## Main estimates no claim rests on

- E1_T2_1: In T1, C1 versus C4 on Rated creativity, for full sample — 0.486*** (Table 2, col (1), row Early-search access (C1))
- E3_T2_1: In T1, C3 versus C4 on Rated creativity, for full sample — 0.479*** (Table 2, col (1), row Full-process access (C3))
- E4_T2_1: In T1, C5 versus C4 on Rated creativity, for full sample — 0.319* (Table 2, col (1), row Early-search + warning (C5))
- E6_T2_1: In T1, C3 versus C1 on Rated creativity, for full sample — -0.007 (Table 2, col (1), row C3 − C1)
- E7_T2_1: In T1, C5 versus C1 on Rated creativity, for full sample — -0.167 (Table 2, col (1), row C5 − C1)
- E8_TE2: In T1, C3 versus C5 on Rated creativity, for full sample — 0.160 (Table E.2, col Difference [95% CI], row Full-process vs. warning (C3–C5))
- E9_T7_1: In T1, C1 versus C4 on Rated creativity, for Industry-expert raters only — 0.778 (Table 7, col Early-search vs. no AI (C1–C4), row Industry-expert raters only (A, D))
- E10_T7_1: In T1, C1 versus C2 on Rated creativity, for Industry-expert raters only — 0.435 (Table 7, col Early-search vs. later-selection (C1–C2), row Industry-expert raters only (A, D))
- E11_T7_1: In T1, C3 versus C4 on Rated creativity, for Industry-expert raters only — 0.700 (Table 7, col Full-process vs. no AI (C3–C4), row Industry-expert raters only (A, D))
- E12_T7_1: In T1, C1 versus C4 on Rated creativity, for Doctoral raters only — 0.195 (Table 7, col Early-search vs. no AI (C1–C4), row Doctoral raters only (B, C))
- E13_T7_1: In T1, C1 versus C2 on Rated creativity, for Doctoral raters only — 0.277 (Table 7, col Early-search vs. later-selection (C1–C2), row Doctoral raters only (B, C))
- E14_T7_1: In T1, C3 versus C4 on Rated creativity, for Doctoral raters only — 0.258 (Table 7, col Full-process vs. no AI (C3–C4), row Doctoral raters only (B, C))
- E15_T3_1: In T1, C1 versus C4 on Rated originality, for full sample — 0.431** (Table 3, col (1) Originality, row Early-search access (C1))
- E16_T3_1: In T1, C2 versus C4 on Rated originality, for full sample — 0.068 (Table 3, col (1) Originality, row Later-selection access (C2))
- E17_T3_1: In T1, C3 versus C4 on Rated originality, for full sample — 0.461*** (Table 3, col (1) Originality, row Full-process access (C3))
- E18_T3_1: In T1, C5 versus C4 on Rated originality, for full sample — 0.332* (Table 3, col (1) Originality, row Early-search + warning (C5))
- E19_T3_1: In T1, C1 versus C2 on Rated originality, for full sample — 0.364** (Table 3, col (1) Originality, row C1 − C2)
- E20_T3_1: In T1, C1 versus C4 on Rated appropriateness, for full sample — 0.530*** (Table 3, col (2) Appropriateness, row Early-search access (C1))
- E21_T3_1: In T1, C2 versus C4 on Rated appropriateness, for full sample — 0.188 (Table 3, col (2) Appropriateness, row Later-selection access (C2))
- E22_T3_1: In T1, C3 versus C4 on Rated appropriateness, for full sample — 0.428*** (Table 3, col (2) Appropriateness, row Full-process access (C3))
- E23_T3_1: In T1, C5 versus C4 on Rated appropriateness, for full sample — 0.203 (Table 3, col (2) Appropriateness, row Early-search + warning (C5))
- E24_T3_1: In T1, C1 versus C2 on Rated appropriateness, for full sample — 0.342*** (Table 3, col (2) Appropriateness, row C1 − C2)
- E25_T3_1: In T1, C1 versus C4 on Rated elaboration, for full sample — 0.695*** (Table 3, col (3) Elaboration, row Early-search access (C1))
- E26_T3_1: In T1, C2 versus C4 on Rated elaboration, for full sample — 0.326* (Table 3, col (3) Elaboration, row Later-selection access (C2))
- E27_T3_1: In T1, C3 versus C4 on Rated elaboration, for full sample — 0.579*** (Table 3, col (3) Elaboration, row Full-process access (C3))
- E28_T3_1: In T1, C5 versus C4 on Rated elaboration, for full sample — 0.338** (Table 3, col (3) Elaboration, row Early-search + warning (C5))
- E29_T3_1: In T1, C1 versus C2 on Rated elaboration, for full sample — 0.369* (Table 3, col (3) Elaboration, row C1 − C2)
- E30_T5_1: In T1, C2 versus C3 on Rated elaboration, for full sample — -0.25 (Table 5, panel A. Submission and process measures, col (2) Rated elaboration, row C2 − C3)
- E31_T3_1: In T1, C1 versus C4 on Rated originality quality, for full sample — 0.483*** (Table 3, col (4) Originality quality, row Early-search access (C1))
- E32_T3_1: In T1, C2 versus C4 on Rated originality quality, for full sample — 0.123 (Table 3, col (4) Originality quality, row Later-selection access (C2))
- E33_T3_1: In T1, C3 versus C4 on Rated originality quality, for full sample — 0.442*** (Table 3, col (4) Originality quality, row Full-process access (C3))
- E34_T3_1: In T1, C5 versus C4 on Rated originality quality, for full sample — 0.347** (Table 3, col (4) Originality quality, row Early-search + warning (C5))
- E35_T3_1: In T1, C1 versus C2 on Rated originality quality, for full sample — 0.360** (Table 3, col (4) Originality quality, row C1 − C2)
- E36_T3_1: In T1, C1 versus C4 on Rated text quality, for full sample — 0.502*** (Table 3, col (5) Text quality, row Early-search access (C1))
- E37_T3_1: In T1, C2 versus C4 on Rated text quality, for full sample — 0.183 (Table 3, col (5) Text quality, row Later-selection access (C2))
- E38_T3_1: In T1, C3 versus C4 on Rated text quality, for full sample — 0.408*** (Table 3, col (5) Text quality, row Full-process access (C3))
- E39_T3_1: In T1, C5 versus C4 on Rated text quality, for full sample — 0.456*** (Table 3, col (5) Text quality, row Early-search + warning (C5))
- E40_T3_1: In T1, C1 versus C2 on Rated text quality, for full sample — 0.319* (Table 3, col (5) Text quality, row C1 − C2)
- E42_tbl4: In T1, C1 versus C2 on Pool at the gate (distinct ideas) All, for full sample — +16.0 (Table 4, panel Panel B. Differences (Welch tests;p in parentheses), col Pool at the gate (distinct ideas) All, row Early-search−later-selection)
- E44_tbl4: In T1, C1 versus C4 on Pool at the gate (distinct ideas) Team's own, for full sample — -2.7 (Table 4, panel Panel B. Differences (Welch tests;p in parentheses), col Team’s own, row Early-search−no AI)
- E45_tbl4: In T1, C1 versus C2 on Pool at the gate (distinct ideas) Team's own, for full sample — -2.6 (Table 4, panel Panel B. Differences (Welch tests;p in parentheses), col Team’s own, row Early-search−later-selection)
- E46_tbl4: In T1, C2 versus C4 on Pool at the gate (distinct ideas) Team's own, for full sample — -0.1 (Table 4, panel Panel B. Differences (Welch tests;p in parentheses), col Team’s own, row Later-selection−no AI)
- E47_tbl4: In T1, C1 versus C4 on Pool at the gate (distinct ideas) AI-derived, for full sample — +18.6 (Table 4, panel Panel B. Differences (Welch tests;p in parentheses), col AI-derived, row Early-search−no AI)
- E48_tbl4: In T1, C1 versus C2 on Pool at the gate (distinct ideas) AI-derived, for full sample — +18.6 (Table 4, panel Panel B. Differences (Welch tests;p in parentheses), col AI-derived, row Early-search−later-selection)
- E49_tbl4: In T1, C1 versus C4 on Pool ideas in submission, for full sample — +3.9 (Table 4, panel Panel B. Differences (Welch tests;p in parentheses), col Pool ideas in submission, row Early-search−no AI)
- E50_tbl4: In T1, C1 versus C2 on Pool ideas in submission, for full sample — +4.7 (Table 4, panel Panel B. Differences (Welch tests;p in parentheses), col Pool ideas in submission, row Early-search−later-selection)
- E51_tbl4: In T1, C2 versus C4 on Pool ideas in submission, for full sample — -0.8 (Table 4, panel Panel B. Differences (Welch tests;p in parentheses), col Pool ideas in submission, row Later-selection−no AI)
- E52_tbl5: In T1, C1 versus C4 on Proposals per submission, for full sample — 0.74* (Table 5, panel Panel A. Submission and process measures, col (1) Proposals per submission, row Early-search access (C1))
- E54_tbl5: In T1, C3 versus C4 on Proposals per submission, for full sample — 0.39 (Table 5, panel Panel A. Submission and process measures, col (1) Proposals per submission, row Full-process access (C3))
- E55_tbl5: In T1, C5 versus C4 on Proposals per submission, for full sample — 0.12 (Table 5, panel Panel A. Submission and process measures, col (1) Proposals per submission, row Early-search + warning (C5))
- E56_tbl5: In T1, C1 versus C2 on Proposals per submission, for full sample — -0.78 (Table 5, panel Panel A. Submission and process measures, col (1) Proposals per submission, row C1 − C2)
- E57_tbl5: In T1, C2 versus C3 on Proposals per submission, for full sample — 1.13* (Table 5, panel Panel A. Submission and process measures, col (1) Proposals per submission, row C2 − C3)
- E58_tblE6: In T1, C3 versus C1 on Proposals per submission, for full sample — -0.35 (Table E.6, col (4) Number of proposals, row C3 − C1)
- E59_tbl4: In T1, C1 versus C4 on Submission text from before the gate, for full sample — +48 pp (Table 4, panel Panel B. Differences (Welch tests;p in parentheses), col Submission text from before the gate, row Early-search−no AI)
- E60_tbl4: In T1, C1 versus C2 on Submission text from before the gate, for full sample — +65 pp (Table 4, panel Panel B. Differences (Welch tests;p in parentheses), col Submission text from before the gate, row Early-search−later-selection)
- E61_tbl4: In T1, C2 versus C4 on Submission text from before the gate, for full sample — -17 pp (Table 4, panel Panel B. Differences (Welch tests;p in parentheses), col Submission text from before the gate, row Later-selection−no AI)
- E62_tbl5: In T1, C1 versus C4 on Submission length, for full sample — 220.5*** (Table 5, panel Panel A. Submission and process measures, col (3) Submission length (chars), row Early-search access (C1))
- E63_tbl5: In T1, C2 versus C4 on Submission length, for full sample — 310.9*** (Table 5, panel Panel A. Submission and process measures, col (3) Submission length (chars), row Later-selection access (C2))
- E64_tbl5: In T1, C3 versus C4 on Submission length, for full sample — 262.9** (Table 5, panel Panel A. Submission and process measures, col (3) Submission length (chars), row Full-process access (C3))
- E65_tbl5: In T1, C5 versus C4 on Submission length, for full sample — 129.6* (Table 5, panel Panel A. Submission and process measures, col (3) Submission length (chars), row Early-search + warning (C5))
- E66_tbl5: In T1, C1 versus C2 on Submission length, for full sample — -90.5 (Table 5, panel Panel A. Submission and process measures, col (3) Submission length (chars), row C1 − C2)
- E67_tbl5: In T1, C2 versus C3 on Submission length, for full sample — 48.0 (Table 5, panel Panel A. Submission and process measures, col (3) Submission length (chars), row C2 − C3)
- E68_tbl5: In T1, C1 versus C4 on Characters per proposal, for full sample — 28.6 (Table 5, panel Panel A. Submission and process measures, col (4) Characters per proposal, row Early-search access (C1))
- E69_tbl5: In T1, C2 versus C4 on Characters per proposal, for full sample — 15.2 (Table 5, panel Panel A. Submission and process measures, col (4) Characters per proposal, row Later-selection access (C2))
- E70_tbl5: In T1, C3 versus C4 on Characters per proposal, for full sample — 120.2 (Table 5, panel Panel A. Submission and process measures, col (4) Characters per proposal, row Full-process access (C3))
- E71_tbl5: In T1, C5 versus C4 on Characters per proposal, for full sample — 97.5* (Table 5, panel Panel A. Submission and process measures, col (4) Characters per proposal, row Early-search + warning (C5))
- E72_tbl5: In T1, C1 versus C2 on Characters per proposal, for full sample — 13.4 (Table 5, panel Panel A. Submission and process measures, col (4) Characters per proposal, row C1 − C2)
- E73_tbl5: In T1, C2 versus C3 on Characters per proposal, for full sample — -105.0 (Table 5, panel Panel A. Submission and process measures, col (4) Characters per proposal, row C2 − C3)
- E74_tbl5: In T1, C1 versus C4 on Stage-1 chat volume, for full sample — 1.02*** (Table 5, panel Panel A. Submission and process measures, col (5) Stage-1 chat (1,000 chars), row Early-search access (C1))
- E75_tbl5: In T1, C2 versus C4 on Stage-1 chat volume, for full sample — -0.02 (Table 5, panel Panel A. Submission and process measures, col (5) Stage-1 chat (1,000 chars), row Later-selection access (C2))
- E76_tbl5: In T1, C3 versus C4 on Stage-1 chat volume, for full sample — 1.04*** (Table 5, panel Panel A. Submission and process measures, col (5) Stage-1 chat (1,000 chars), row Full-process access (C3))
- E77_tbl5: In T1, C5 versus C4 on Stage-1 chat volume, for full sample — 1.14*** (Table 5, panel Panel A. Submission and process measures, col (5) Stage-1 chat (1,000 chars), row Early-search + warning (C5))
- E78_tbl5: In T1, C1 versus C2 on Stage-1 chat volume, for full sample — 1.04*** (Table 5, panel Panel A. Submission and process measures, col (5) Stage-1 chat (1,000 chars), row C1 − C2)
- E79_tbl5: In T1, C2 versus C3 on Stage-1 chat volume, for full sample — -1.06*** (Table 5, panel Panel A. Submission and process measures, col (5) Stage-1 chat (1,000 chars), row C2 − C3)
- E80_tbl5: In T1, C1 versus C4 on Semantic dispersion, for full sample — 0.033*** (Table 5, panel Panel A. Submission and process measures, col (6) Semantic dispersion, row Early-search access (C1))
- E81_main: In T1, C2 versus C4 on Semantic dispersion, for full sample — 0.032*** (Table 5, panel Panel A, col (6) Semantic dispersion, row Later-selection access (C2))
- E82_main: In T1, C3 versus C4 on Semantic dispersion, for full sample — 0.037*** (Table 5, panel Panel A, col (6) Semantic dispersion, row Full-process access (C3))
- E83_main: In T1, C5 versus C4 on Semantic dispersion, for full sample — 0.030*** (Table 5, panel Panel A, col (6) Semantic dispersion, row Early-search + warning (C5))
- E84_main: In T1, C1 versus C2 on Semantic dispersion, for full sample — 0.002 (Table 5, panel Panel A, col (6) Semantic dispersion, row C1 − C2)
- E85_main: In T1, C2 versus C3 on Semantic dispersion, for full sample — −0.005 (Table 5, panel Panel A, col (6) Semantic dispersion, row C2 − C3)
- E87_main: In T1, C2 versus C3 on Generation queries per team, for full sample — 2.87 (Table 5, panel Panel B caption)
- E88_main: In T1, C2 versus C1 on Share of idea units entered the submission, for full sample — +8.3*** (Table 6, panel Panel B, col Entered the submission, row Late vs. early options: C2 (S2) − C1 (S1))
- E89_main: In T1, C2 versus C3 on Share of idea units entered the submission, for full sample — +2.7 (Table 6, panel Panel B, col Entered the submission, row Same window: C2 (S2) − C3 (S2))
- E90_main: In T1, C2 versus C1 on Share of idea units entered near-verbatim, for full sample — +6.1** (Table 6, panel Panel B, col Entered near-verbatim, row Late vs. early options: C2 (S2) − C1 (S1))
- E91_main: In T1, C2 versus C3 on Share of idea units entered near-verbatim, for full sample — +6.6** (Table 6, panel Panel B, col Entered near-verbatim, row Same window: C2 (S2) − C3 (S2))
- E92_main: In T1, C2 versus C1 on Share of idea units shared in team chat, for full sample — −0.8 (Table 6, panel Panel B, col Shared in team chat, row Late vs. early options: C2 (S2) − C1 (S1))
- E93_main: In T1, C2 versus C3 on Share of idea units shared in team chat, for full sample — +4.2 (Table 6, panel Panel B, col Shared in team chat, row Same window: C2 (S2) − C3 (S2))
- E94_main: In T1, C2 versus C1 on Share of idea units entered without being shared, for full sample — +5.1*** (Table 6, panel Panel B, col Entered without being shared, row Late vs. early options: C2 (S2) − C1 (S1))
- E95_main: In T1, C2 versus C3 on Share of idea units entered without being shared, for full sample — −2.0 (Table 6, panel Panel B, col Entered without being shared, row Same window: C2 (S2) − C3 (S2))
- E98_main: In T1, C3 versus C4 on AI panel score, for full sample — 1.411*** (Table 8, panel Panel A, col (2) AI panel (10 models), row Full-process access (C3))
- E99_main: In T1, C5 versus C4 on AI panel score, for full sample — 0.577** (Table 8, panel Panel A, col (2) AI panel (10 models), row Early-search + warning (C5))
- E101_main: In T1, C1 versus C4 on AI minus human z-scores, for full sample — −0.085 (Table 8, panel Panel A, col (4) AI minus human, row Early-search access (C1))
- E102_main: In T1, C2 versus C4 on AI minus human z-scores, for full sample — 0.577** (Table 8, panel Panel A, col (4) AI minus human, row Later-selection access (C2))
- E103_main: In T1, C3 versus C4 on AI minus human z-scores, for full sample — 0.642*** (Table 8, panel Panel A, col (4) AI minus human, row Full-process access (C3))
- E104_main: In T1, C5 versus C4 on AI minus human z-scores, for full sample — 0.068 (Table 8, panel Panel A, col (4) AI minus human, row Early-search + warning (C5))
- E105_main: In T1, C1 versus C2 on AI minus human z-scores, for full sample — −0.662*** (Table 8, panel Panel A, col (4) AI minus human, row C1 − C2)
- E106_main: In T1, C1 versus C4 on Best proposal score, for full sample — 0.646*** (Table E.6, col (2) Best proposal score, row Early-search access (C1))
- E107_main: In T1, C2 versus C4 on Best proposal score, for full sample — 0.426*** (Table E.6, col (2) Best proposal score, row Later-selection access (C2))
- E108_main: In T1, C3 versus C4 on Best proposal score, for full sample — 0.541*** (Table E.6, col (2) Best proposal score, row Full-process access (C3))
- E109_main: In T1, C5 versus C4 on Best proposal score, for full sample — 0.366*** (Table E.6, col (2) Best proposal score, row Early-search + warning (C5))
- E110_main: In T1, C1 versus C2 on Best proposal score, for full sample — 0.221* (Table E.6, col (2) Best proposal score, row C1 − C2)
- E111_main: In T1, C3 versus C1 on Best proposal score, for full sample — −0.105 (Table E.6, col (2) Best proposal score, row C3 − C1)
- E112_main: In T1, C1 versus C4 on Total score, for full sample — 4.25*** (Table E.6, col (3) Total score (sum), row Early-search access (C1))
- E113_main: In T1, C2 versus C4 on Total score, for full sample — 6.31*** (Table E.6, col (3) Total score (sum), row Later-selection access (C2))
- E114_main: In T1, C3 versus C4 on Total score, for full sample — 2.85 (Table E.6, col (3) Total score (sum), row Full-process access (C3))
- E115_main: In T1, C5 versus C4 on Total score, for full sample — 1.00 (Table E.6, col (3) Total score (sum), row Early-search + warning (C5))
- E116_main: In T1, C1 versus C2 on Total score, for full sample — −2.06 (Table E.6, col (3) Total score (sum), row C1 − C2)
- E117_main: In T1, C3 versus C1 on Total score, for full sample — −1.41 (Table E.6, col (3) Total score (sum), row C3 − C1)
- E118_main: In T1, C2 versus C1 on AI-derived share of submission sentences, for full sample — +0.167 (Table G.4, panel Panel A, col C2 − C1, row AI-derived share of submission sentences)
- E119_main: In T1, C2 versus C3 on AI-derived share of submission sentences, for full sample — −0.110 (Table G.4, panel Panel A, col C2 − C3, row AI-derived share of submission sentences)
- E120_main: In T1, C1 versus C4 on AI-derived share of submission sentences, for full sample — +0.650 (Table G.4, panel Panel A, col C1 − C4, row AI-derived share of submission sentences)
- E121_1: In T1, C5 versus C1 on AI-derived share of submission sentences, for full sample — −0.182 (Table G.4, panel Panel A, col C5 − C1, row AI-derived share of submission sentences)
- E122_1: In T1, C2 versus C1 on AI-derived share of submission sentences never shared in chat, for full sample — +0.062 (Table G.4, panel Panel A, col C2 − C1, row of which never shared in chat)
- E123_1: In T1, C2 versus C3 on AI-derived share of submission sentences never shared in chat, for full sample — −0.201 (Table G.4, panel Panel A, col C2 − C3, row of which never shared in chat)
- E124_1: In T1, C1 versus C4 on AI-derived share of submission sentences never shared in chat, for full sample — +0.133 (Table G.4, panel Panel A, col C1 − C4, row of which never shared in chat)
- E125_1: In T1, C5 versus C1 on AI-derived share of submission sentences never shared in chat, for full sample — −0.049 (Table G.4, panel Panel A, col C5 − C1, row of which never shared in chat)
- E126_1: In T1, C2 versus C1 on AI-derived share of submission sentences shared in chat, for full sample — +0.104 (Table G.4, panel Panel A, col C2 − C1, row of which shared in chat)
- E127_1: In T1, C2 versus C3 on AI-derived share of submission sentences shared in chat, for full sample — +0.091 (Table G.4, panel Panel A, col C2 − C3, row of which shared in chat)
- E128_1: In T1, C1 versus C4 on AI-derived share of submission sentences shared in chat, for full sample — +0.517 (Table G.4, panel Panel A, col C1 − C4, row of which shared in chat)
- E129_1: In T1, C5 versus C1 on AI-derived share of submission sentences shared in chat, for full sample — −0.133 (Table G.4, panel Panel A, col C5 − C1, row of which shared in chat)

## Estimates by the claims that rest on them

| estimate | role | estimand | effect as printed | claims |
|---|---|---|---|---|
| E5_T2_1 | main | In T1, C1 versus C2 on Rated creativity, for full sample | 0.356** | A5 |
| E41_tbl4 | main | In T1, C1 versus C4 on Pool at the gate (distinct ideas) All, for full sample | +15.9 | A7 |
| E52_tbl4 | supporting | In T1, C1 versus C4 on Proposals per submission, for full sample | +0.76 | A7 |
| E43_tbl4 | main | In T1, C2 versus C4 on Pool at the gate (distinct ideas) All, for full sample | -0.1 | A8 |
| E86_main | main | In T1, C2 versus C3 on Share of queries to generating new options, for full sample | 18.1 percentage points | A8 |
| E2_T2_1 | main | In T1, C2 versus C4 on Rated creativity, for full sample | 0.130 | A9 |
| E53_tbl5 | main | In T1, C2 versus C4 on Proposals per submission, for full sample | 1.53*** | A9 |
| E96_main | main | In T1, C1 versus C4 on AI panel score, for full sample | 0.703*** | A10 |
| E97_main | main | In T1, C2 versus C4 on AI panel score, for full sample | 0.779*** | A10 |
| E100_main | main | In T1, C1 versus C2 on AI panel score, for full sample | −0.075 | A10 |
