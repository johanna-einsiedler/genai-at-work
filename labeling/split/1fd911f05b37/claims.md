# The abstract's claims — When Generative AI Devalues Quantity Signals: Strategic Reallocation on Online Programming Platforms (1fd911f05b37)

Two calls run 2026-12-03 15:57 with gemini-3.1-pro-preview, prompt version de773e57b5; 6,667 input and 3,885 output tokens, about $0.06. The abstract as printed in the PDF (p. 2, head); the introduction pp. 2–5 (11,339 characters, ending at heading: Methodology), 65 sentences.

7 sentences, 3 results: 0 with a number, 3 without (0 given one by the introduction); 3 restated in the introduction. Against the record: 0 exact, 3 consistent, 0 partial, 0 none; 0/0 stated numbers printed in the mapped estimates.

## The abstract, sentence by sentence

| id | kind | sentence | numbers stated | restated in the introduction | estimates | coverage | numbers printed? | why / flags |
|---|---|---|---|---|---|---|---|---|
| A1 | background | Information asymmetry in software recruitment drives employers to rely on Online Programming Platforms (OPPs), where submission counts traditionally served as costly, reliable signals. |  |  |  |  |  |  |
| A2 | background | However, Generative AI (GAI) drastically lowers coding costs, inflating quantity metrics and triggering "signal devaluation." |  |  |  |  |  |  |
| A3 | background | How do users maintain distinctiveness amidst these devalued signals? |  |  |  |  |  |  |
| A4 | result | Applying Synthetic Difference -in- Differences to a large panel of HackerRank users around ChatGPT's release, we identify a "strategic reallocation": users shift their effort from submission volume toward task difficulty, focusing on complex problems where AI still struggles. |  | I24 (p. 3): “To address these questions, we treat the public release of ChatGPT as an exogenous shock and leverage its initial geographic access restrictions to construct a quasi -natural experiment.” I25 (p. 3): “Using a comprehensive dataset from HackerRank and the synthetic difference-in-differences (SDID) method (Arkhangelsky et al., 2021), we identify a clear pattern of strategic reallocation: while aggregate submission volume remains stagnant, the average difficulty of tasks solved by users has significantly increased.” | est_E1_1, est_E2_1 | consistent |  |  |
| A5 | result | Notably, low-skill users escalate difficulty to capture signal premiums, whereas high -skill incumbents strategically withdraw to avoid information noise. |  | I26 (p. 3): “We also f ind that lowskill users attempt to "climb" the difficulty ladder, while high -skill incumbents exhibit a "strategic retreat" from the noise.” | est_E4_1, est_E5_1, est_E8_1 | consistent |  |  |
| A6 | result | Crucially, we isolate this signaling motive from pure productivity gains from GAI , demonstrating that only "signal vulnerable" users lacking external credentials drive this escalation. |  | I64 (p. 5): “In contrast, "signal -vulnerable" users lacking external endorsements urgently need to escalate difficulty to restore distinctiveness.” I65 (p. 5): “Therefore, our theoretical expectation is that the reallocation toward high -difficulty tasks is not a universal productivity leap, but is predominantly driven by "signal-vulnerable" users attempting to repair their signal premium.” | est_E13_1, est_E14_1 | consistent |  |  (note: The introduction states this finding as a theoretical expectation rather than a confirmed result.) |
| A7 | implication | This study provides critical insights for reshaping talent screening and platform governance in the AI era. |  |  |  |  |  |  |

## Main estimates no claim rests on

- est_E3_1: In HackerRank algorithm submissions, GAI-accessible users versus Geo-blocked users on Weekly Submissions, for Low-skill. — 0.01063 (Table 2, col ATT Estimate, row Low-skill)
- est_E6_1: In HackerRank algorithm submissions, GAI-accessible users versus Geo-blocked users on Weekly Avg. Difficulty, for High-skill. — -0.00074 (Table 2, col ATT Estimate, row High-skill)
- est_E7_1: In HackerRank algorithm submissions, GAI-accessible users versus Geo-blocked users on Weekly Submissions, for Newcomers. — 0.00901 (Table 2, col ATT Estimate, row Newcomers)
- est_E9_1: In HackerRank algorithm submissions, GAI-accessible users versus Geo-blocked users on Weekly Avg. Difficulty, for Newcomers. — 0.00017 (Table 2, col ATT Estimate, row Newcomers)
- est_E10_1: In HackerRank algorithm submissions, GAI-accessible users versus Geo-blocked users on Weekly Avg. Difficulty, for Incumbents. — 0.00028 (Table 2, col ATT Estimate, row Incumbents)
- est_E11_1: In HackerRank algorithm submissions, GAI-accessible users versus Geo-blocked users on Weekly Submissions, for With alternative signaling. — 0.10026 (Table 3, col ATT Estimate, row With alternative signaling)
- est_E12_1: In HackerRank algorithm submissions, GAI-accessible users versus Geo-blocked users on Weekly Submissions, for Without alternative signaling. — -0.02438* (Table 3, col ATT Estimate, row Without alternative signaling)

## Estimates by the claims that rest on them

| estimate | role | estimand | effect as printed | claims |
|---|---|---|---|---|
| est_E1_1 | main | In HackerRank algorithm submissions, GAI-accessible users versus Geo-blocked users on Weekly Submissions. | -0.00587 | A4 |
| est_E2_1 | main | In HackerRank algorithm submissions, GAI-accessible users versus Geo-blocked users on Weekly Avg. Difficulty. | 0.00046*** | A4 |
| est_E4_1 | main | In HackerRank algorithm submissions, GAI-accessible users versus Geo-blocked users on Weekly Submissions, for High-skill | -0.22447** | A5 |
| est_E5_1 | main | In HackerRank algorithm submissions, GAI-accessible users versus Geo-blocked users on Weekly Avg. Difficulty, for Low-sk | 0.00081*** | A5 |
| est_E8_1 | main | In HackerRank algorithm submissions, GAI-accessible users versus Geo-blocked users on Weekly Submissions, for Incumbents | -0.08038*** | A5 |
| est_E13_1 | main | In HackerRank algorithm submissions, GAI-accessible users versus Geo-blocked users on Weekly Avg. Difficulty, for With a | 0.00153 | A6 |
| est_E14_1 | main | In HackerRank algorithm submissions, GAI-accessible users versus Geo-blocked users on Weekly Avg. Difficulty, for Withou | 0.00032* | A6 |
