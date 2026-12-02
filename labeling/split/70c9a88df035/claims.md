# The abstract's claims — Generative AI and the Nature of Work (70c9a88df035)

Two calls run 2026-11-30 23:26 with gemini-3.1-pro-preview, prompt version de773e57b5; 9,577 input and 4,870 output tokens, about $0.08. The abstract as printed in the PDF (p. 3, anchored); the introduction pp. 3–8 (13,896 characters, ending at heading: 1 Theoretical Framework), 65 sentences.

11 sentences, 4 results: 1 with a number, 3 without (1 given one by the introduction); 4 restated in the introduction. Against the record: 0 exact, 4 consistent, 0 partial, 0 none; 1/2 stated numbers printed in the mapped estimates.

## The abstract, sentence by sentence

| id | kind | sentence | numbers stated | restated in the introduction | estimates | coverage | numbers printed? | why / flags |
|---|---|---|---|---|---|---|---|---|
| A1 | background | Recent advances in artificial intelligence (AI) technology demonstrate a considerable potential to complement human capital intensive activities. |  |  |  |  |  |  |
| A2 | background | While an emerging literature documents wide-ranging productivity effects of AI, relatively little attention has been paid to how AI might change the nature of work itself. |  |  |  |  |  |  |
| A3 | background | How do individuals, especially those in the knowledge economy, adjust how they work when they start using AI? |  |  |  |  |  |  |
| A4 | method | Using the setting of open source software, we study individual level effects that AI has on task allocation. |  |  |  |  |  |  |
| A5 | method | We exploit a natural experiment arising from the deployment of GitHub Copilot, a generative AI code completion tool for software developers. |  |  |  |  |  |  |
| A6 | method | Leveraging millions of panel observations on work activities over a two year period, we use a program eligibility threshold to investigate the impact of AI technology on the task allocation of software developers within a quasi-experimental regression discontinuity design. | millions, two |  |  |  |  |  |
| A7 | result | We find that having access to Copilot induces such individuals to shift task allocation towards their core work of coding activities and away from non-core project management activities. |  | I32 (p. 6): “We start with a panel of 187,489 distinct developers observed weekly from June 2022 through June 2023, which results in millions of developer-week observations for Copilot usage and activity levels in public GitHub repositories.2 Within the data set of top developers, we find that those who receive free access to Copilot during the general access period increase their relative share of coding tasks while reducing their relative share of project management activities.” I46 (p. 7): “We show that when software developers leverage AI more, they reallocate their efforts towards technical coding activities and away from auxiliary project management activities that involve social interactions with other developers.” | E5_T2_C_1, E6_T2_C_3 | consistent | 187,489 (I32): not printed |  |
| A8 | result | We identify two underlying mechanisms driving this shift - an increase in independent rather than collaborative work, and an increase in exploration activities rather than exploitation. | two | I34 (p. 6): “We dig further into the mechanisms underlying these effects and find that they are driven by an increase in independent behavior (and a related decrease in collaborative behavior) and an increase in exploration behavior (rather than exploitation).” | E7_T3A_C_1, E8_T3A_C_3, E9_T3B_C_1, E15_TA7_C_1, E16_TA8_C_1 | consistent | two (abstract): rounded in E9_T3B_C_1.effect_reported |  ⚑ every stated number printed, but not called exact |
| A9 | result | The main effects are greater for individuals with relatively lower ability. |  | I35 (p. 6): “Further, we find lower ability developers who receive access to AI increase coding and reduce project management to a greater extent than their higher ability peers.” | E11_T4A_C_1, E12_T4A_C_2 | consistent |  |  |
| A10 | result | Our results are robust to alternate identification strategies, bandwidth and kernel selections, and variable definitions. |  | I36 (p. 6): “The results are robust to the standard regression discontinuity design tests and to different estimation procedures including difference-in-difference and matching.” | E5_TC2_C_1, E5_TC7_C_1, E5_TC8A_C_1, E17_TC8B_C_1 | consistent |  |  |
| A11 | implication | Overall, our estimates point towards a large potential for AI to transform work processes and to potentially flatten organizational hierarchies in the knowledge economy. |  |  |  |  |  |  |

## Main estimates no claim rests on

- E1_T1_C_1: In Open source software contribution by developers, Eligible for free Copilot versus Ineligible for free Copilot on Total Days, for full sample. — 6.896*** (Table 1, col Total Days, row 1 (Eligible ))
- E2_T1_C_2: In Open source software contribution by developers, Eligible for free Copilot versus Ineligible for free Copilot on Ever Use, for full sample. — 0.061** (Table 1, col Ever Use, row 1 (Eligible ))
- E3_T1_C_3: In Open source software contribution by developers, Eligible for free Copilot versus Ineligible for free Copilot on Days/Week, for full sample. — 0.125*** (Table 1, col Days/Week, row 1 (Eligible ))
- E4_T1_C_4: In Open source software contribution by developers, Eligible for free Copilot versus Ineligible for free Copilot on Exposure, for full sample. — 0.018*** (Table 1, col Exposure, row 1 (Eligible ))
- E10_T3B_C_3: In Open source software contribution by developers, Eligible for free Copilot versus Ineligible for free Copilot on Salary Exposure, for full sample. — 0.014*** (Table 3, panel Panel B: Languages, col Salary Exposure, row 1 (Eligible ))
- E13_TA6_C_1: In Open source software contribution by developers, Eligible for free Copilot versus Ineligible for free Copilot on Coding, for Firm Affiliated No. — 0.059*** (Table A6, col Coding Firm Affiliated No, row 1 (Eligible ))

## Estimates by the claims that rest on them

| estimate | role | estimand | effect as printed | claims |
|---|---|---|---|---|
| E5_T2_C_1 | main | In Open source software contribution by developers, Eligible for free Copilot versus Ineligible for free Copilot on Codi | 0.054*** | A7 |
| E6_T2_C_3 | main | In Open source software contribution by developers, Eligible for free Copilot versus Ineligible for free Copilot on Proj | -0.100*** | A7 |
| E7_T3A_C_1 | main | In Open source software contribution by developers, Eligible for free Copilot versus Ineligible for free Copilot on New  | 0.484*** | A8 |
| E8_T3A_C_3 | main | In Open source software contribution by developers, Eligible for free Copilot versus Ineligible for free Copilot on Old  | -0.087*** | A8 |
| E9_T3B_C_1 | main | In Open source software contribution by developers, Eligible for free Copilot versus Ineligible for free Copilot on Lang | 1.753*** | A8 |
| E15_TA7_C_1 | main | In Open source software contribution by developers, Eligible for free Copilot versus Ineligible for free Copilot on Cent | 0.076*** | A8 |
| E16_TA8_C_1 | main | In Open source software contribution by developers, Eligible for free Copilot versus Ineligible for free Copilot on Numb | -17.251*** | A8 |
| E11_T4A_C_1 | main | In Open source software contribution by developers, Eligible for free Copilot versus Ineligible for free Copilot on Codi | 0.061*** | A9 |
| E12_T4A_C_2 | main | In Open source software contribution by developers, Eligible for free Copilot versus Ineligible for free Copilot on Codi | 0.021*** | A9 |
| E5_TC2_C_1 | robustness | In Open source software contribution by developers, Eligible for free Copilot versus Ineligible for free Copilot on Codi | 0.054*** | A10 |
| E5_TC7_C_1 | robustness | In Open source software contribution by developers, Eligible for free Copilot versus Ineligible for free Copilot on Codi | 0.038*** | A10 |
| E5_TC8A_C_1 | robustness | In Open source software contribution by developers, Eligible for free Copilot versus Ineligible for free Copilot on Codi | 0.032*** | A10 |
| E17_TC8B_C_1 | main | In Student open source software contribution, Students versus Non-students on Coding, for full sample. | 0.0010*** | A10 |
