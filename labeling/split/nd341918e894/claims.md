# The abstract's claims — Coding Alone? AI-Assisted Software Work and the Decoupling of Productivity from Public Knowledge-Infrastructure Participation (nd341918e894)

Two calls run 2026-12-03 16:00 with gemini-3.1-pro-preview, prompt version de773e57b5; 11,601 input and 10,684 output tokens, about $0.15. The abstract as printed in the PDF (p. 1, anchored); the introduction pp. 1–3 (7,127 characters, ending at heading: 2. Theoretical Framework and Literature ), 40 sentences.

9 sentences, 4 results: 1 with a number, 3 without (1 given one by the introduction); 3 restated in the introduction. Against the record: 0 exact, 3 consistent, 1 partial, 0 none; 2/6 stated numbers printed in the mapped estimates.

## The abstract, sentence by sentence

| id | kind | sentence | numbers stated | restated in the introduction | estimates | coverage | numbers printed? | why / flags |
|---|---|---|---|---|---|---|---|---|
| A1 | background | Complex knowledge work depends on individual output and on public exchanges that document problems, evaluate contributions, route expertise, and preserve reusable knowledge. |  |  |  |  |  |  |
| A2 | background | Software work makes this infrastructure unusually visible through GitHub issues, reviews, comments, mentions, and cross-project ties. |  |  |  |  |  |  |
| A3 | background | As generative AI coding tools become private, on-demand sources of task support, it is unclear whether productive output remains tightly coupled with participation in this GitHub-visible public knowledge infrastructure. |  |  |  |  |  |  |
| A4 | method | This study examines that question using a balanced panel of approximately 38,000 freelance developers on GitHub observed quarterly from 2019 to 2025 (approximately 1,080,000 person-quarter observations), estimating within-person changes in the association between a Productivity Index and a Social Connectivity Index. | 38,000, 2019, 2025, 1,080,000 |  |  |  |  |  |
| A5 | result | Two-way fixed effects models estimate a substantively large weakening after mid-2022 (−0.138 SD, about 44 percent of the pre-AI slope), and the pattern remains stable across alternative operationalizations, model specifications, and sample definitions. | −0.138, 44 percent | I22 (p. 2): “The productivity– infrastructure link weakens sharply after mid-2022; the timing coincides with major AI tool releases, and in a survey-linked subsample of 237 developers, it tracks each person’s self-reported adoption quarter rather than a shared calendar cutoff.” I26 (p. 2): “Empirically, it documents a substantively large and robust weakening in the within-person association between a composite Productivity Index and a Social Connectivity Index after 2022-Q2, with the exact effect size and robustness distribution reported in the Results Section.” | est_T1_O1_main, est_T1_O1_rob1, est_T1_O1_rob2, est_T1_O2, est_T1_O3, est_T1_O1_Intensive, est_T1_O1_W4 | partial | −0.138 (abstract): exact in est_T1_O1_main.effect_reported; 44 (abstract): not printed; 237 (I22): not printed; quarter (I22): not printed | The record contains the exact -0.138 SD estimate from the main specification and several alternative specification estimates to support the stability claim, but it lacks the computed 44 percent value relative to the pre-AI slope. |
| A6 | result | A survey-linked subsample ( n = 237) provides individual-level triangulation: the weakening aligns with developers’ self-reported AI adoption dates, and heavier AI users exhibit larger decoupling. |  | I22 (p. 2): “The productivity– infrastructure link weakens sharply after mid-2022; the timing coincides with major AI tool releases, and in a survey-linked subsample of 237 developers, it tracks each person’s self-reported adoption quarter rather than a shared calendar cutoff.” | est_T2_O1_main, est_T2_O1_dose, est_T2_O1_kp1, est_T2_O1_kp2, est_T2_O1_kp3, est_T2_O1_kp4, est_T2_O1_kp5, est_T2_O1_kp6 | consistent | 237 (I22): not printed; quarter (I22): rounded in est_T2_O1_kp4.ci_low |  (note: The introduction restates the alignment with self-reported adoption dates but does not explicitly mention that heavier AI users exhibit larger decoupling.) |
| A7 | result | Decomposition by exchange function is selective: public exchanges with more direct private AI support pathways (information seeking, troubleshooting, preliminary evaluation) weaken more than exchanges anchored in contextual judgment and new-tie formation. |  |  | est_T1_O4, est_T1_O5, est_T1_O6, est_T1_O7, est_T1_O8 | consistent |  |  (note: The introduction mentions that a decomposition was performed (I27) but does not state the specific findings of this decomposition.) |
| A8 | result | This study documents a large-scale behavioral decoupling between productive output and visible GitHub-based public knowledge-infrastructure participation in a real-world problem-solving setting. |  | I29 (p. 3): “links AI productivity research with distributed-cognition, knowledge-infrastructure, and collective intelligence work by documenting a pattern in which AI-era task performance is less tightly coupled with the public exchanges that maintain reusable knowledge, peer evaluation, and exposure to new perspectives.” | est_T1_O1_main | consistent |  |  |
| A9 | implication | The pattern is consistent with cognitive offloading as one micro-level pathway, while direct process evidence is left to future work. | one |  |  |  |  |  |

## Claims the record does not back in full

- **A5** (partial): “Two-way fixed effects models estimate a substantively large weakening after mid-2022 (−0.138 SD, about 44 percent of the pre-AI slope), and the pattern remains stable across alternative operationalizations, model specifications, and sample definitions.” — The record contains the exact -0.138 SD estimate from the main specification and several alternative specification estimates to support the stability claim, but it lacks the computed 44 percent value relative to the pre-AI slope.

## Main estimates no claim rests on

- est_T1_O1_km4: In Panel analysis of freelance developers, Post-AI availability versus Pre-AI baseline on Association between Productivity Index and outgoing Social Connectivity Index, at k = -4. — 0.008 (Table 8, col δk, row k = −4)
- est_T1_O1_km3: In Panel analysis of freelance developers, Post-AI availability versus Pre-AI baseline on Association between Productivity Index and outgoing Social Connectivity Index, at k = -3. — −0.011 (Table 8, col δk, row k = −3)
- est_T1_O1_km2: In Panel analysis of freelance developers, Post-AI availability versus Pre-AI baseline on Association between Productivity Index and outgoing Social Connectivity Index, at k = -2. — 0.018 (Table 8, col δk, row k = −2)
- est_T1_O1_k0: In Panel analysis of freelance developers, Post-AI availability versus Pre-AI baseline on Association between Productivity Index and outgoing Social Connectivity Index, at k = 0. — −0.014 (Table 8, col δk, row k = 0)
- est_T1_O1_kp1: In Panel analysis of freelance developers, Post-AI availability versus Pre-AI baseline on Association between Productivity Index and outgoing Social Connectivity Index, at k = +1. — −0.031 ** (Table 8, col δk, row k = +1)
- est_T1_O1_kp2: In Panel analysis of freelance developers, Post-AI availability versus Pre-AI baseline on Association between Productivity Index and outgoing Social Connectivity Index, at k = +2. — −0.058 *** (Table 8, col δk, row k = +2)
- est_T1_O1_kp3: In Panel analysis of freelance developers, Post-AI availability versus Pre-AI baseline on Association between Productivity Index and outgoing Social Connectivity Index, at k = +3. — −0.087 *** (Table 8, col δk, row k = +3)
- est_T1_O1_kp4: In Panel analysis of freelance developers, Post-AI availability versus Pre-AI baseline on Association between Productivity Index and outgoing Social Connectivity Index, at k = +4. — −0.104 *** (Table 8, col δk, row k = +4)
- est_T1_O1_kp5: In Panel analysis of freelance developers, Post-AI availability versus Pre-AI baseline on Association between Productivity Index and outgoing Social Connectivity Index, at k = +5. — −0.119 *** (Table 8, col δk, row k = +5)
- est_T1_O1_kp6: In Panel analysis of freelance developers, Post-AI availability versus Pre-AI baseline on Association between Productivity Index and outgoing Social Connectivity Index, at k = +6. — −0.131 *** (Table 8, col δk, row k = +6)
- est_T1_O10: In Panel analysis of freelance developers, Post-AI availability versus Pre-AI baseline on Commits per quarter. — None (Table 6, col Pre-AI Mean (2021Q1–2022Q1), row Commits per quarter)
- est_T1_O11: In Panel analysis of freelance developers, Post-AI availability versus Pre-AI baseline on Merged PRs per quarter. — None (Table 6, col Pre-AI Mean (2021Q1–2022Q1), row Merged PRs per quarter)
- est_T1_O12: In Panel analysis of freelance developers, Post-AI availability versus Pre-AI baseline on Reviews given per quarter. — None (Table 6, col Pre-AI Mean (2021Q1–2022Q1), row Reviews given per quarter)
- est_T1_O13: In Panel analysis of freelance developers, Post-AI availability versus Pre-AI baseline on Issue comments on others' repositories. — None (Table 6, col Pre-AI Mean (2021Q1–2022Q1), row Issue comments (others’ repos))
- est_T1_O14: In Panel analysis of freelance developers, Post-AI availability versus Pre-AI baseline on @-mentions sent per quarter. — None (Table 6, col Pre-AI Mean (2021Q1–2022Q1), row @-mentions sent per quarter)
- est_T1_O15: In Panel analysis of freelance developers, Post-AI availability versus Pre-AI baseline on Unique interaction partners. — None (Table 6, col Pre-AI Mean (2021Q1–2022Q1), row Unique interaction partners)
- est_T1_O16: In Panel analysis of freelance developers, Post-AI availability versus Pre-AI baseline on Active days per quarter. — None (Table 6, col Pre-AI Mean (2021Q1–2022Q1), row Active days per quarter)
- est_T2_O9: In Survey subsample of developers, Post-adoption versus Pre-adoption baseline on Self-reported change in help-seeking frequency. — 58.2 (text)
- est_T2_O1_km4: In Survey subsample of developers, Post-adoption versus Pre-adoption baseline on Association between Productivity Index and outgoing Social Connectivity Index, at k = -4. — 0.019 (Table 9, col δk, row k = −4)
- est_T2_O1_km3: In Survey subsample of developers, Post-adoption versus Pre-adoption baseline on Association between Productivity Index and outgoing Social Connectivity Index, at k = -3. — −0.024 (Table 9, col δk, row k = −3)
- est_T2_O1_km2: In Survey subsample of developers, Post-adoption versus Pre-adoption baseline on Association between Productivity Index and outgoing Social Connectivity Index, at k = -2. — 0.038 (Table 9, col δk, row k = −2)
- est_T2_O1_k0: In Survey subsample of developers, Post-adoption versus Pre-adoption baseline on Association between Productivity Index and outgoing Social Connectivity Index, at k = 0. — −0.028 (Table 9, col δk, row k = 0)
- est_T3_O1: In Employee comparison, Employee Post-AI availability versus Employee Pre-AI baseline on Association between Productivity Index and outgoing Social Connectivity Index. — −0.072 (text)

## Estimates by the claims that rest on them

| estimate | role | estimand | effect as printed | claims |
|---|---|---|---|---|
| est_T1_O1_main | main | In Panel analysis of freelance developers, Post-AI availability versus Pre-AI baseline on Association between Productivi | −0.138 *** | A5, A8 |
| est_T1_O1_rob1 | robustness | In Panel analysis of freelance developers, Post-AI availability versus Pre-AI baseline on Association between Productivi | −0.131 | A5 |
| est_T1_O1_rob2 | robustness | In Panel analysis of freelance developers, Post-AI availability versus Pre-AI baseline on Association between Productivi | −0.144 | A5 |
| est_T1_O2 | main | In Panel analysis of freelance developers, Post-AI availability versus Pre-AI baseline on Association between merged PR  | −0.091 *** | A5 |
| est_T1_O3 | main | In Panel analysis of freelance developers, Post-AI availability versus Pre-AI baseline on Association between Productivi | −0.112 *** | A5 |
| est_T1_O1_Intensive | main | In Panel analysis of freelance developers, Post-AI availability versus Pre-AI baseline on Association between Productivi | −0.094 *** | A5 |
| est_T1_O1_W4 | main | In Panel analysis of freelance developers, Post-AI availability versus Pre-AI baseline on Association between Productivi | −0.134 | A5 |
| est_T2_O1_main | main | In Survey subsample of developers, Post-adoption versus Pre-adoption baseline on Association between Productivity Index  | −0.168 | A6 |
| est_T2_O1_dose | main | In Survey subsample of developers, Post-adoption versus Pre-adoption baseline on Association between Productivity Index  | −0.057 | A6 |
| est_T2_O1_kp1 | main | In Survey subsample of developers, Post-adoption versus Pre-adoption baseline on Association between Productivity Index  | −0.064 † | A6 |
| est_T2_O1_kp2 | main | In Survey subsample of developers, Post-adoption versus Pre-adoption baseline on Association between Productivity Index  | −0.103 ** | A6 |
| est_T2_O1_kp3 | main | In Survey subsample of developers, Post-adoption versus Pre-adoption baseline on Association between Productivity Index  | −0.139 *** | A6 |
| est_T2_O1_kp4 | main | In Survey subsample of developers, Post-adoption versus Pre-adoption baseline on Association between Productivity Index  | −0.161 *** | A6 |
| est_T2_O1_kp5 | main | In Survey subsample of developers, Post-adoption versus Pre-adoption baseline on Association between Productivity Index  | −0.174 *** | A6 |
| est_T2_O1_kp6 | main | In Survey subsample of developers, Post-adoption versus Pre-adoption baseline on Association between Productivity Index  | −0.183 *** | A6 |
| est_T1_O4 | main | In Panel analysis of freelance developers, Post-AI availability versus Pre-AI baseline on Association between Productivi | −0.098 | A7 |
| est_T1_O5 | main | In Panel analysis of freelance developers, Post-AI availability versus Pre-AI baseline on Association between Productivi | −0.091 | A7 |
| est_T1_O6 | main | In Panel analysis of freelance developers, Post-AI availability versus Pre-AI baseline on Association between Productivi | −0.083 | A7 |
| est_T1_O7 | main | In Panel analysis of freelance developers, Post-AI availability versus Pre-AI baseline on Association between Productivi | −0.042 | A7 |
| est_T1_O8 | main | In Panel analysis of freelance developers, Post-AI availability versus Pre-AI baseline on Association between Productivi | −0.047 | A7 |
