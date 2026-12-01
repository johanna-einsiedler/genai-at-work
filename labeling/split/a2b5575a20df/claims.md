# The abstract's claims — Too Late to Prune: Generative AI, the Screen, and Team Creative Decisions (a2b5575a20df)

Two calls run 2026-11-30 23:29 with gemini-3.1-pro-preview, prompt version de773e57b5; 45,047 input and 12,657 output tokens, about $0.24. The abstract as printed in the PDF (p. 1, anchored); the introduction pp. 1–9 (19,704 characters, ending at heading: 2.3 Timing, Quality, and Composition), 137 sentences.

10 sentences, 6 results: 4 with a number, 2 without (1 given one by the introduction); 6 restated in the introduction. Against the record: 1 exact, 1 consistent, 3 partial, 1 none; 19/25 stated numbers printed in the mapped estimates.

## The abstract, sentence by sentence

| id | kind | sentence | numbers stated | restated in the introduction | estimates | coverage | numbers printed? | why / flags |
|---|---|---|---|---|---|---|---|---|
| A1 | background | Generative AI makes options cheap and shifts the bottleneck of creative work from generating options to screening them. |  |  |  |  |  |  |
| A2 | background | We argue that AI’s value depends on whether its options arrive before or after the team’s screen. |  |  |  |  |  |  |
| A3 | background | In our model, early options compete for a place in the portfolio; late options arrive after that competition and are kept unscreened. |  |  |  |  |  |  |
| A4 | method | In a preregistered experiment, we randomly assigned 148 three-person teams to five schedules of access to the same language model during a product-design task with timed search and selection stages. | 148, three, five |  |  |  |  |  |
| A5 | result | Moving the same 15 minutes of access from search to selection lowered expert-rated creativity by 0.62 standard deviations, although teams used the model at similar rates. | 15, 0.62 | I36 (p. 3): “In the two focal conditions, teams had access to the assistant for the same 15 minutes, either during search, before the gate (early access), or during selection, after it (late access).” I37 (p. 3): “They used it at similar rates in the two conditions (14.9 and 13.8 queries per team).” I43 (p. 3): “Teams with early access produced submissions rated 0.36 points higher than those of teams with late access (Hedges’ g = 0.62, p = 0.018) and 0.49 points higher than those of teams without AI ( g = 0.83).” | E1_TableE2_diff, E1_TableE2_g, E5_Table2_col1, E5_TableE2_diff, E5_TableE2_g, E128_main | partial | 15 (abstract): rounded in E128_main.mean_ref; 0.62 (abstract): exact in E5_TableE2_diff.text_quote; 15 (I36): rounded in E128_main.mean_ref; two (I36): not printed; 14.9 (I37): exact in E128_main.mean_ref; 13.8 (I37): not printed; two (I37): not printed; 0.36 (I43): rounded in E5_Table2_col1.effect_reported; 0.62 (I43): exact in E5_TableE2_diff.text_quote; 0.018 (I43): exact in E5_TableE2_diff.p_value; 0.49 (I43): rounded in E1_TableE2_diff.effect_reported; 0.83 (I43): exact in E1_TableE2_diff.text_quote | Lacks the 13.8 queries for late access and its comparison to early access; 0.62 is printed exactly in E5_TableE2_g and 0.83 in E1_TableE2_g. |
| A6 | result | Platform logs locate the difference at the screen. |  | I40 (p. 3): “Platform logs let us reconstruct each team’s idea funnel: the pool of ideas it held at the gate, the share of that pool that reached the submission, and the origin of the submitted text.” I46 (p. 4): “Second, the funnel shows where the difference arises.” |  | none |  | A qualitative statement organizing the funnel analysis, not an estimate itself. |
| A7 | result | Early access enlarged the pool of ideas fivefold, and teams pruned it. | fivefold | I47 (p. 4): “Early access enlarged the pool at the gate fivefold, from about 4 to about 20 distinct ideas, and teams pruned it to fewer than three proposals; a calibration of the model indicates that a pool of this size can account for the early-access gain.” | E48_1, E59_1, E59_2 | partial | 4 (I47): rounded in E48_1.mean_ref; 20 (I47): rounded in E48_1.mean_treat; three (I47): rounded in E59_2.mean_treat | The numbers fivefold, 20, and three are rounded or computed from the printed means 19.8, 3.9, and 2.87 in E48_1 and E59_2; the calibration is absent from the record. ⚑ every stated number printed, but not called exact |
| A8 | result | Late-access teams reached the screen with the same small pool as teams without AI and then searched again, devoting 29% of their selection-stage queries to generating new options, compared with 11% for teams with access throughout. | 29%, 11% | I48 (p. 4): “Late-access teams reached the gate with the same small pool as teams without AI and then largely abandoned it: only 5% of their submitted text existed before the gate, compared with 22% for teams without AI and 71% for teams with early access.” I50 (p. 4): “Third, teams that first received the assistant after the gate used it to search again.” I51 (p. 4): “In the same selection window and under the same system prompt, which directed the assistant toward refinement, teams with late access devoted 29% of their queries to generating new options, compared with 11% for teams with continuous access.” | E66_1, E68_1, E93_main | exact | 29% (abstract): rounded in E93_main.mean_treat; 11% (abstract): exact in E93_main.mean_ref; 5% (I48): exact in E66_1.text_quote; 22% (I48): exact in E66_1.mean_ref; 71% (I48): exact in E66_1.mean_treat; 29% (I51): rounded in E93_main.mean_treat; 11% (I51): exact in E93_main.mean_ref | 71, 22, and 5 are printed in E66_1 and E68_1 |
| A9 | result | Late access added breadth, not quality: these teams submitted 73% more proposals than did teams without AI. | 73% | I54 (p. 4): “Late access added breadth, not quality: these teams submitted 73% more proposals than did teams without AI, with no detectable gain in rated creativity.” | E2_TableE2_diff, E61_1, E61_2 | partial | 73% (abstract): not printed; 73% (I54): not printed | 73% is computed from the proposal means 3.63 and 2.1 in E61_2, not printed in the record. |
| A10 | result | Language-model judges detected the benefit of access but not the cost of late timing. |  | I57 (p. 4): “A panel of ten frontier language models detected the benefit of access but not the cost of late timing.” | E114_main, E115_main, E116_main, E118_main | consistent | ten (I57): not printed |  |

## Claims the record does not back in full

- **A5** (partial): “Moving the same 15 minutes of access from search to selection lowered expert-rated creativity by 0.62 standard deviations, although teams used the model at similar rates.” — Lacks the 13.8 queries for late access and its comparison to early access; 0.62 is printed exactly in E5_TableE2_g and 0.83 in E1_TableE2_g.
- **A6** (none): “Platform logs locate the difference at the screen.” — A qualitative statement organizing the funnel analysis, not an estimate itself.
- **A7** (partial): “Early access enlarged the pool of ideas fivefold, and teams pruned it.” — The numbers fivefold, 20, and three are rounded or computed from the printed means 19.8, 3.9, and 2.87 in E48_1 and E59_2; the calibration is absent from the record.
- **A9** (partial): “Late access added breadth, not quality: these teams submitted 73% more proposals than did teams without AI.” — 73% is computed from the proposal means 3.63 and 2.1 in E61_2, not printed in the record.

## Main estimates no claim rests on

- E3_TableE2_diff: In T1, C3 versus C4 on Rated creativity composite. — 0.479 (Table E.2, col Difference [95% CI], row Full-process vs. no AI (C3–C4))
- E4_TableE2_diff: In T1, C5 versus C4 on Rated creativity composite. — 0.319 (Table E.2, col Difference [95% CI], row Warning vs. no AI (C5–C4))
- E6_TableE2_diff: In T1, C3 versus C1 on Rated creativity composite. — -0.007 (Table E.2, col Difference [95% CI], row Full-process vs. early-search (C3–C1))
- E7_TableE2_diff: In T1, C5 versus C1 on Rated creativity composite. — -0.167 (Table E.2, col Difference [95% CI], row Warning vs. early-search (C5–C1))
- E8_TableE5_diff: In T1, C1 versus C4 on Rated creativity composite, for Backpack + pet accessory task. — 0.58 (Table E.5, col C1–C4, row Backpack + pet accessory)
- E9_TableE5_diff: In T1, C2 versus C4 on Rated creativity composite, for Backpack + pet accessory task. — 0.41 (Table E.5, col C2–C4, row Backpack + pet accessory)
- E10_TableE5_diff: In T1, C3 versus C4 on Rated creativity composite, for Backpack + pet accessory task. — 0.65 (Table E.5, col C3–C4, row Backpack + pet accessory)
- E11_TableE5_diff: In T1, C5 versus C4 on Rated creativity composite, for Backpack + pet accessory task. — 0.31 (Table E.5, col C5–C4, row Backpack + pet accessory)
- E12_TableE5_diff: In T1, C1 versus C2 on Rated creativity composite, for Backpack + pet accessory task. — 0.17 (Table E.5, col C1–C2, row Backpack + pet accessory)
- E13_TableE5_diff: In T1, C1 versus C4 on Rated creativity composite, for Refrigerator + calendar task. — 0.20 (Table E.5, col C1–C4, row Refrigerator + calendar)
- E14_TableE5_diff: In T1, C2 versus C4 on Rated creativity composite, for Refrigerator + calendar task. — -0.44 (Table E.5, col C2–C4, row Refrigerator + calendar)
- E15_TableE5_diff: In T1, C3 versus C4 on Rated creativity composite, for Refrigerator + calendar task. — 0.07 (Table E.5, col C3–C4, row Refrigerator + calendar)
- E16_TableE5_diff: In T1, C5 versus C4 on Rated creativity composite, for Refrigerator + calendar task. — 0.27 (Table E.5, col C5–C4, row Refrigerator + calendar)
- E17_TableE5_diff: In T1, C1 versus C2 on Rated creativity composite, for Refrigerator + calendar task. — 0.64 (Table E.5, col C1–C2, row Refrigerator + calendar)
- E18_TableE5_diff: In T1, C1 versus C4 on Rated creativity composite, for Shoes + map task. — 0.65 (Table E.5, col C1–C4, row Shoes + map)
- E19_TableE5_diff: In T1, C2 versus C4 on Rated creativity composite, for Shoes + map task. — 0.37 (Table E.5, col C2–C4, row Shoes + map)
- E20_main: In T1, C3 versus C4 on Rated creativity composite, for Shoes + map task. — 0.67 (Table E.5, col C3–C4, row Shoes + map)
- E21_main: In T1, C5 versus C4 on Rated creativity composite, for Shoes + map task. — 0.33 (Table E.5, col C5–C4, row Shoes + map)
- E22_main: In T1, C1 versus C2 on Rated creativity composite, for Shoes + map task. — 0.28 (Table E.5, col C1–C2, row Shoes + map)
- E23_main: In T1, C1 versus C4 on Rated originality. — 0.431** (Table 3, col (1) Originality, row Early-search access (C1))
- E24_main: In T1, C2 versus C4 on Rated originality. — 0.068 (Table 3, col (1) Originality, row Later-selection access (C2))
- E25_main: In T1, C3 versus C4 on Rated originality. — 0.461*** (Table 3, col (1) Originality, row Full-process access (C3))
- E26_main: In T1, C5 versus C4 on Rated originality. — 0.332* (Table 3, col (1) Originality, row Early-search + warning (C5))
- E27_main: In T1, C1 versus C2 on Rated originality. — 0.364** (Table 3, col (1) Originality, row C1 − C2)
- E28_main: In T1, C1 versus C4 on Rated appropriateness. — 0.530*** (Table 3, col (2) Appropriateness, row Early-search access (C1))
- E29_main: In T1, C2 versus C4 on Rated appropriateness. — 0.188 (Table 3, col (2) Appropriateness, row Later-selection access (C2))
- E30_main: In T1, C3 versus C4 on Rated appropriateness. — 0.428*** (Table 3, col (2) Appropriateness, row Full-process access (C3))
- E31_main: In T1, C5 versus C4 on Rated appropriateness. — 0.203 (Table 3, col (2) Appropriateness, row Early-search + warning (C5))
- E32_main: In T1, C1 versus C2 on Rated appropriateness. — 0.342*** (Table 3, col (2) Appropriateness, row C1 − C2)
- E33_main: In T1, C1 versus C4 on Rated elaboration. — 0.695*** (Table 3, col (3) Elaboration, row Early-search access (C1))
- E34_main: In T1, C2 versus C4 on Rated elaboration. — 0.326* (Table 3, col (3) Elaboration, row Later-selection access (C2))
- E35_main: In T1, C3 versus C4 on Rated elaboration. — 0.579*** (Table 3, col (3) Elaboration, row Full-process access (C3))
- E36_main: In T1, C5 versus C4 on Rated elaboration. — 0.338** (Table 3, col (3) Elaboration, row Early-search + warning (C5))
- E37_main: In T1, C1 versus C2 on Rated elaboration. — 0.369* (Table 3, col (3) Elaboration, row C1 − C2)
- E38_main: In T1, C1 versus C4 on Rated originality quality. — 0.483*** (Table 3, col (4) Originality quality, row Early-search access (C1))
- E39_main: In T1, C2 versus C4 on Rated originality quality. — 0.123 (Table 3, col (4) Originality quality, row Later-selection access (C2))
- E40_1: In T1, C3 versus C4 on Rated originality quality. — 0.442*** (Table 3, col (4) Originality quality, row Full-process access (C3))
- E41_1: In T1, C5 versus C4 on Rated originality quality. — 0.347** (Table 3, col (4) Originality quality, row Early-search + warning (C5))
- E42_1: In T1, C1 versus C2 on Rated originality quality. — 0.360** (Table 3, col (4) Originality quality, row C1 − C2)
- E43_1: In T1, C1 versus C4 on Rated text quality. — 0.502*** (Table 3, col (5) Text quality, row Early-search access (C1))
- E44_1: In T1, C2 versus C4 on Rated text quality. — 0.183 (Table 3, col (5) Text quality, row Later-selection access (C2))
- E45_1: In T1, C3 versus C4 on Rated text quality. — 0.408*** (Table 3, col (5) Text quality, row Full-process access (C3))
- E46_1: In T1, C5 versus C4 on Rated text quality. — 0.456*** (Table 3, col (5) Text quality, row Early-search + warning (C5))
- E47_1: In T1, C1 versus C2 on Rated text quality. — 0.319* (Table 3, col (5) Text quality, row C1 − C2)
- E49_1: In T1, C1 versus C2 on Pool at the gate (all distinct ideas). — +16.0 (<0.001) (Table 4, panel Panel B. Differences (Welch tests;p in parentheses), col Pool at the gate (distinct ideas) All, row Early-search−later-selection)
- E50_1: In T1, C2 versus C4 on Pool at the gate (all distinct ideas). — −0.1 (0.870) (Table 4, panel Panel B. Differences (Welch tests;p in parentheses), col Pool at the gate (distinct ideas) All, row Later-selection−no AI)
- E51_1: In T1, C1 versus C4 on Pool at the gate (team's own distinct ideas). — −2.7 (<0.001) (Table 4, panel Panel B. Differences (Welch tests;p in parentheses), col Team’s own, row Early-search−no AI)
- E52_1: In T1, C1 versus C2 on Pool at the gate (team's own distinct ideas). — −2.6 (<0.001) (Table 4, panel Panel B. Differences (Welch tests;p in parentheses), col Team’s own, row Early-search−later-selection)
- E53_1: In T1, C2 versus C4 on Pool at the gate (team's own distinct ideas). — −0.1 (0.870) (Table 4, panel Panel B. Differences (Welch tests;p in parentheses), col Team’s own, row Later-selection−no AI)
- E54_1: In T1, C1 versus C4 on Pool at the gate (AI-derived distinct ideas). — +18.6 (<0.001) (Table 4, panel Panel B. Differences (Welch tests;p in parentheses), col AI-derived, row Early-search−no AI)
- E55_1: In T1, C1 versus C2 on Pool at the gate (AI-derived distinct ideas). — +18.6 (<0.001) (Table 4, panel Panel B. Differences (Welch tests;p in parentheses), col AI-derived, row Early-search−later-selection)
- E56_1: In T1, C1 versus C4 on Pool ideas in submission. — +3.9 (<0.001) (Table 4, panel Panel B. Differences (Welch tests;p in parentheses), col Pool ideas in submission, row Early-search−no AI)
- E57_1: In T1, C1 versus C2 on Pool ideas in submission. — +4.7 (<0.001) (Table 4, panel Panel B. Differences (Welch tests;p in parentheses), col Pool ideas in submission, row Early-search−later-selection)
- E58_1: In T1, C2 versus C4 on Pool ideas in submission. — −0.8 (0.007) (Table 4, panel Panel B. Differences (Welch tests;p in parentheses), col Pool ideas in submission, row Later-selection−no AI)
- E60_1: In T1, C1 versus C2 on Proposals per submission. — −0.78 (Table 5, panel Panel A. Submission and process measures, col (1) Proposals per submission, row C1 − C2)
- E62_1: In T1, C3 versus C4 on Proposals per submission. — 0.39 (Table 5, panel Panel A. Submission and process measures, col (1) Proposals per submission, row Full-process access (C3))
- E63_1: In T1, C5 versus C4 on Proposals per submission. — 0.12 (Table 5, panel Panel A. Submission and process measures, col (1) Proposals per submission, row Early-search + warning (C5))
- E64_1: In T1, C2 versus C3 on Proposals per submission. — 1.13* (Table 5, panel Panel A. Submission and process measures, col (1) Proposals per submission, row C2 − C3)
- E65_1: In T1, C3 versus C1 on Proposals per submission. — −0.35 (Table E.6, col (4) Number of proposals, row C3 − C1)
- E67_1: In T1, C1 versus C2 on Submission text from before the gate. — +65 pp (Table 4, panel Panel B. Differences (Welch tests;p in parentheses), col Submission text from before the gate, row Early-search−later-selection)
- E69_1: In T1, C1 versus C4 on Submission length. — 220.5*** (Table 5, panel Panel A. Submission and process measures, col (3) Submission length (chars), row Early-search access (C1))
- E70_1: In T1, C2 versus C4 on Submission length. — 310.9*** (Table 5, panel Panel A. Submission and process measures, col (3) Submission length (chars), row Later-selection access (C2))
- E71_1: In T1, C3 versus C4 on Submission length. — 262.9** (Table 5, panel Panel A. Submission and process measures, col (3) Submission length (chars), row Full-process access (C3))
- E72_1: In T1, C5 versus C4 on Submission length. — 129.6* (Table 5, panel Panel A. Submission and process measures, col (3) Submission length (chars), row Early-search + warning (C5))
- E73_1: In T1, C1 versus C2 on Submission length. — −90.5 (Table 5, panel Panel A. Submission and process measures, col (3) Submission length (chars), row C1 − C2)
- E74_1: In T1, C2 versus C3 on Submission length. — 48.0 (Table 5, panel Panel A. Submission and process measures, col (3) Submission length (chars), row C2 − C3)
- E75_1: In T1, C1 versus C4 on Characters per proposal. — 28.6 (Table 5, panel Panel A. Submission and process measures, col (4) Characters per proposal, row Early-search access (C1))
- E76_1: In T1, C2 versus C4 on Characters per proposal. — 15.2 (Table 5, panel Panel A. Submission and process measures, col (4) Characters per proposal, row Later-selection access (C2))
- E77_1: In T1, C3 versus C4 on Characters per proposal. — 120.2 (Table 5, panel Panel A. Submission and process measures, col (4) Characters per proposal, row Full-process access (C3))
- E78_1: In T1, C5 versus C4 on Characters per proposal. — 97.5* (Table 5, panel Panel A. Submission and process measures, col (4) Characters per proposal, row Early-search + warning (C5))
- E79_main: In T1, C1 versus C2 on Characters per proposal. — 13.4 (Table 5, panel Panel A. Submission and process measures, col (4) Characters per proposal, row C1 − C2)
- E80_main: In T1, C2 versus C3 on Characters per proposal. — −105.0 (Table 5, panel Panel A. Submission and process measures, col (4) Characters per proposal, row C2 − C3)
- E81_main: In T1, C1 versus C4 on Stage-1 chat volume. — 1.02*** (Table 5, panel Panel A. Submission and process measures, col (5) Stage-1 chat (1,000 chars), row Early-search access (C1))
- E82_main: In T1, C2 versus C4 on Stage-1 chat volume. — −0.02 (Table 5, panel Panel A. Submission and process measures, col (5) Stage-1 chat (1,000 chars), row Later-selection access (C2))
- E83_main: In T1, C3 versus C4 on Stage-1 chat volume. — 1.04*** (Table 5, panel Panel A. Submission and process measures, col (5) Stage-1 chat (1,000 chars), row Full-process access (C3))
- E84_main: In T1, C5 versus C4 on Stage-1 chat volume. — 1.14*** (Table 5, panel Panel A. Submission and process measures, col (5) Stage-1 chat (1,000 chars), row Early-search + warning (C5))
- E85_main: In T1, C1 versus C2 on Stage-1 chat volume. — 1.04*** (Table 5, panel Panel A. Submission and process measures, col (5) Stage-1 chat (1,000 chars), row C1 − C2)
- E86_main: In T1, C2 versus C3 on Stage-1 chat volume. — −1.06*** (Table 5, panel Panel A. Submission and process measures, col (5) Stage-1 chat (1,000 chars), row C2 − C3)
- E87_main: In T1, C1 versus C4 on Semantic dispersion. — 0.033*** (Table 5, panel Panel A. Submission and process measures, col (6) Semantic dispersion, row Early-search access (C1))
- E88_main: In T1, C2 versus C4 on Semantic dispersion. — 0.032*** (Table 5, panel Panel A. Submission and process measures, col (6) Semantic dispersion, row Later-selection access (C2))
- E89_main: In T1, C3 versus C4 on Semantic dispersion. — 0.037*** (Table 5, panel Panel A. Submission and process measures, col (6) Semantic dispersion, row Full-process access (C3))
- E90_main: In T1, C5 versus C4 on Semantic dispersion. — 0.030*** (Table 5, panel Panel A. Submission and process measures, col (6) Semantic dispersion, row Early-search + warning (C5))
- E91_main: In T1, C1 versus C2 on Semantic dispersion. — 0.002 (Table 5, panel Panel A. Submission and process measures, col (6) Semantic dispersion, row C1 − C2)
- E92_main: In T1, C2 versus C3 on Semantic dispersion. — −0.005 (Table 5, panel Panel A. Submission and process measures, col (6) Semantic dispersion, row C2 − C3)
- E94_main: In T1, C2 versus C1 on Idea units entered the submission. — +8.3*** (Table 6, panel Panel B, col Entered the submission, row Late vs. early options: C2 (S2) − C1 (S1))
- E95_main: In T1, C2 versus C3 on Idea units entered the submission. — +2.7 (Table 6, panel Panel B, col Entered the submission, row Same window: C2 (S2) − C3 (S2))
- E96_main: In T1, C2 versus C1 on Idea units entered near-verbatim. — +6.1** (Table 6, panel Panel B, col Entered near-verbatim, row Late vs. early options: C2 (S2) − C1 (S1))
- E97_main: In T1, C2 versus C3 on Idea units entered near-verbatim. — +6.6** (Table 6, panel Panel B, col Entered near-verbatim, row Same window: C2 (S2) − C3 (S2))
- E98_main: In T1, C2 versus C1 on Idea units shared in team chat. — −0.8 (Table 6, panel Panel B. Differences in percentage points (unit level, task fixed effects, team-clustered s.e.), col Shared in team chat, row Late vs. early options: C2 (S2) − C1 (S1))
- E99_main: In T1, C2 versus C3 on Idea units shared in team chat. — +4.2 (Table 6, panel Panel B. Differences in percentage points (unit level, task fixed effects, team-clustered s.e.), col Shared in team chat, row Same window: C2 (S2) − C3 (S2))
- E100_main: In T1, C2 versus C1 on Idea units entered without being shared. — +5.1*** (Table 6, panel Panel B. Differences in percentage points (unit level, task fixed effects, team-clustered s.e.), col Entered without being shared, row Late vs. early options: C2 (S2) − C1 (S1))
- E101_main: In T1, C2 versus C3 on Idea units entered without being shared. — −2.0 (Table 6, panel Panel B. Differences in percentage points (unit level, task fixed effects, team-clustered s.e.), col Entered without being shared, row Same window: C2 (S2) − C3 (S2))
- E102_main: In T1, C1 versus C4 on Best proposal score. — 0.646*** (Table E.6, col (2) Best proposal score, row Early-search access (C1))
- E103_main: In T1, C2 versus C4 on Best proposal score. — 0.426*** (Table E.6, col (2) Best proposal score, row Later-selection access (C2))
- E104_main: In T1, C3 versus C4 on Best proposal score. — 0.541*** (Table E.6, col (2) Best proposal score, row Full-process access (C3))
- E105_main: In T1, C5 versus C4 on Best proposal score. — 0.366*** (Table E.6, col (2) Best proposal score, row Early-search + warning (C5))
- E106_main: In T1, C1 versus C2 on Best proposal score. — 0.221* (Table E.6, col (2) Best proposal score, row C1 − C2)
- E107_main: In T1, C3 versus C1 on Best proposal score. — −0.105 (Table E.6, col (2) Best proposal score, row C3 − C1)
- E108_main: In T1, C1 versus C4 on Total score (sum). — 4.25*** (Table E.6, col (3) Total score (sum), row Early-search access (C1))
- E109_main: In T1, C2 versus C4 on Total score (sum). — 6.31*** (Table E.6, col (3) Total score (sum), row Later-selection access (C2))
- E110_main: In T1, C3 versus C4 on Total score (sum). — 2.85 (Table E.6, col (3) Total score (sum), row Full-process access (C3))
- E111_main: In T1, C5 versus C4 on Total score (sum). — 1.00 (Table E.6, col (3) Total score (sum), row Early-search + warning (C5))
- E112_main: In T1, C1 versus C2 on Total score (sum). — −2.06 (Table E.6, col (3) Total score (sum), row C1 − C2)
- E113_main: In T1, C3 versus C1 on Total score (sum). — −1.41 (Table E.6, col (3) Total score (sum), row C3 − C1)
- E117_main: In T1, C5 versus C4 on Rated creativity by AI panel. — 0.577** (Table 8, panel Panel A. Condition effects by evaluator (standardized team scores), col (2) AI panel (10 models), row Early-search + warning (C5))
- E119_main: In T1, C1 versus C4 on Difference between AI and human standardized team scores. — −0.085 (Table 8, panel Panel A, col (4) AI minus human, row Early-search access (C1))
- E120_main: In T1, C2 versus C4 on Difference between AI and human standardized team scores. — 0.577** (Table 8, panel Panel A, col (4) AI minus human, row Later-selection access (C2))
- E121_main: In T1, C3 versus C4 on Difference between AI and human standardized team scores. — 0.642*** (Table 8, panel Panel A, col (4) AI minus human, row Full-process access (C3))
- E122_main: In T1, C5 versus C4 on Difference between AI and human standardized team scores. — 0.068 (Table 8, panel Panel A, col (4) AI minus human, row Early-search + warning (C5))
- E123_main: In T1, C1 versus C2 on Difference between AI and human standardized team scores. — −0.662*** (Table 8, panel Panel A, col (4) AI minus human, row C1 − C2)
- E124_main: In T1, C2 versus C1 on AI-derived share of submission sentences. — +0.167 (0.008) (Table G.4, panel Panel A, col C2 − C1, row AI-derived share of submission sentences)
- E125_main: In T1, C2 versus C3 on AI-derived share of submission sentences. — −0.110 (0.009) (Table G.4, panel Panel A, col C2 − C3, row AI-derived share of submission sentences)
- E126_main: In T1, C1 versus C4 on AI-derived share of submission sentences. — +0.650 (< 0.001) (Table G.4, panel Panel A, col C1 − C4, row AI-derived share of submission sentences)
- E127_main: In T1, C5 versus C1 on AI-derived share of submission sentences. — −0.182 (0.020) (Table G.4, panel Panel A, col C5 − C1, row AI-derived share of submission sentences)
- E129_main: In T1, C2 versus C1 on Semantic proximity. — 0.051 (Table H.2, panel Panel B, col Estimate (s.e.), row C2 vs. C1)
- E130_main: In T1, C3 versus C1 on Semantic proximity. — 0.081 (Table H.2, panel Panel B, col Estimate (s.e.), row C3 vs. C1)
- E131_main: In T1, C5 versus C1 on Semantic proximity. — −0.064 (Table H.2, panel Panel B, col Estimate (s.e.), row C5 vs. C1)

## Estimates by the claims that rest on them

| estimate | role | estimand | effect as printed | claims |
|---|---|---|---|---|
| E1_TableE2_diff | main | In T1, C1 versus C4 on Rated creativity composite. | 0.486 | A5 |
| E1_TableE2_g | robustness | In T1, C1 versus C4 on Rated creativity composite. | 0.83 | A5 |
| E5_Table2_col1 | supporting | In T1, C1 versus C2 on Rated creativity composite. | 0.356** | A5 |
| E5_TableE2_diff | main | In T1, C1 versus C2 on Rated creativity composite. | 0.356 | A5 |
| E5_TableE2_g | robustness | In T1, C1 versus C2 on Rated creativity composite. | 0.62 | A5 |
| E128_main | main | In T1, C5 versus C1 on Assistant queries per team. |  | A5 |
| E48_1 | main | In T1, C1 versus C4 on Pool at the gate (all distinct ideas). | +15.9 (<0.001) | A7 |
| E59_1 | main | In T1, C1 versus C4 on Proposals per submission. | 0.74* | A7 |
| E59_2 | supporting | In T1, C1 versus C4 on Proposals per submission. | +0.76 | A7 |
| E66_1 | main | In T1, C1 versus C4 on Submission text from before the gate. | +48 pp | A8 |
| E68_1 | main | In T1, C2 versus C4 on Submission text from before the gate. | −17 pp | A8 |
| E93_main | main | In T1, C2 versus C3 on Share of generation queries. | 18.1 percentage points | A8 |
| E2_TableE2_diff | main | In T1, C2 versus C4 on Rated creativity composite. | 0.130 | A9 |
| E61_1 | main | In T1, C2 versus C4 on Proposals per submission. | 1.53*** | A9 |
| E61_2 | supporting | In T1, C2 versus C4 on Proposals per submission. | +1.53 | A9 |
| E114_main | main | In T1, C1 versus C4 on Rated creativity by AI panel. | 0.703*** | A10 |
| E115_main | main | In T1, C2 versus C4 on Rated creativity by AI panel. | 0.779*** | A10 |
| E116_main | main | In T1, C3 versus C4 on Rated creativity by AI panel. | 1.411*** | A10 |
| E118_main | main | In T1, C1 versus C2 on Rated creativity by AI panel. | −0.075 | A10 |
