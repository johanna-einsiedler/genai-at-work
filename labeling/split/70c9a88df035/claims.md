# The abstract's claims — Generative AI and the Nature of Work (70c9a88df035)

Two calls run 2026-11-17 12:47 with gemini-3.1-pro-preview, prompt version de773e57b5; 23,290 input and 7,354 output tokens, about $0.13. The abstract as printed in the PDF (p. 3, anchored); the introduction pp. 3–8 (13,896 characters, ending at heading: 1 Theoretical Framework), 65 sentences.

11 sentences, 4 results: 1 with a number, 3 without (1 given one by the introduction); 4 restated in the introduction. Against the record: 0 exact, 3 consistent, 1 partial, 0 none; 0/2 stated numbers printed in the mapped estimates.

## The abstract, sentence by sentence

| id | kind | sentence | numbers stated | restated in the introduction | estimates | coverage | numbers printed? | why / flags |
|---|---|---|---|---|---|---|---|---|
| A1 | background | Recent advances in artificial intelligence (AI) technology demonstrate a considerable potential to complement human capital intensive activities. |  |  |  |  |  |  |
| A2 | background | While an emerging literature documents wide-ranging productivity effects of AI, relatively little attention has been paid to how AI might change the nature of work itself. |  |  |  |  |  |  |
| A3 | background | How do individuals, especially those in the knowledge economy, adjust how they work when they start using AI? |  |  |  |  |  |  |
| A4 | method | Using the setting of open source software, we study individual level effects that AI has on task allocation. |  |  |  |  |  |  |
| A5 | method | We exploit a natural experiment arising from the deployment of GitHub Copilot, a generative AI code completion tool for software developers. |  |  |  |  |  |  |
| A6 | method | Leveraging millions of panel observations on work activities over a two year period, we use a program eligibility threshold to investigate the impact of AI technology on the task allocation of software developers within a quasi-experimental regression discontinuity design. | millions, two |  |  |  |  |  |
| A7 | result | We find that having access to Copilot induces such individuals to shift task allocation towards their core work of coding activities and away from non-core project management activities. |  | I32 (p. 6): “We start with a panel of 187,489 distinct developers observed weekly from June 2022 through June 2023, which results in millions of developer-week observations for Copilot usage and activity levels in public GitHub repositories.2 Within the data set of top developers, we find that those who receive free access to Copilot during the general access period increase their relative share of coding tasks while reducing their relative share of project management activities.” I46 (p. 7): “We show that when software developers leverage AI more, they reallocate their efforts towards technical coding activities and away from auxiliary project management activities that involve social interactions with other developers.” | E5_Table2_Coding1, E6_Table2_PM1 | consistent | 187,489 (I32): not printed |  |
| A8 | result | We identify two underlying mechanisms driving this shift - an increase in independent rather than collaborative work, and an increase in exploration activities rather than exploitation. | two | I34 (p. 6): “We dig further into the mechanisms underlying these effects and find that they are driven by an increase in independent behavior (and a related decrease in collaborative behavior) and an increase in exploration behavior (rather than exploitation).” | E23_Table3_NewRepos1, E24_Table3_OldRepos1, E53_TableA8_Collab1 | partial | two (abstract): not printed | The claim states the number 'two' (for two mechanisms), which is a structural count rather than an estimated quantity; however, the estimates consistently show increased exploration (new repositories) over exploitation (old repositories) and a decrease in collaborators (indicating more independent work). |
| A9 | result | The main effects are greater for individuals with relatively lower ability. |  | I35 (p. 6): “Further, we find lower ability developers who receive access to AI increase coding and reduce project management to a greater extent than their higher ability peers.” | E27_Table4_CentLow, E28_Table4_CentHigh, E29_Table4_AchLow, E30_Table4_AchHigh, E31_Table4_FolLow, E32_Table4_FolHigh, E33_Table4_TenureLow, E34_Table4_TenureHigh, E35_Table4_PMCentLow, E36_Table4_PMCentHigh, E37_Table4_PMAchLow, E38_Table4_PMAchHigh, E39_Table4_PMFolLow, E40_Table4_PMFolHigh, E41_Table4_PMTenureLow, E42_Table4_PMTenureHigh | consistent |  |  |
| A10 | result | Our results are robust to alternate identification strategies, bandwidth and kernel selections, and variable definitions. |  | I36 (p. 6): “The results are robust to the standard regression discontinuity design tests and to different estimation procedures including difference-in-difference and matching.” | E5_TableC2_Uniform, E5_TableC3_MSE, E5_TableC6_5, E5_TableC7_1, E5_TableC8_1, E6_TableC2_Uniform, E6_TableC3_MSE, E6_TableC6_5, E6_TableC7_1, E6_TableC8_1 | consistent |  |  |
| A11 | implication | Overall, our estimates point towards a large potential for AI to transform work processes and to potentially flatten organizational hierarchies in the knowledge economy. |  |  |  |  |  |  |

## Claims the record does not back in full

- **A8** (partial): “We identify two underlying mechanisms driving this shift - an increase in independent rather than collaborative work, and an increase in exploration activities rather than exploitation.” — The claim states the number 'two' (for two mechanisms), which is a structural count rather than an estimated quantity; however, the estimates consistently show increased exploration (new repositories) over exploitation (old repositories) and a decrease in collaborators (indicating more independent work).

## Main estimates no claim rests on

- E1_Table1_TotalDays: In Open source software development, Eligible for free Copilot versus Ineligible for free Copilot on Total number of days the Copilot AI was used, for full sample — 6.896*** (Table 1, col Total Days, row 1 (Eligible ))
- E2_Table1_EverUse: In Open source software development, Eligible for free Copilot versus Ineligible for free Copilot on Whether a developer ever adopted the AI, for full sample — 0.061** (Table 1, col Ever Use, row 1 (Eligible ))
- E3_Table1_DaysWeek: In Open source software development, Eligible for free Copilot versus Ineligible for free Copilot on Days per week of AI adoption, for full sample — 0.125*** (Table 1, col Days/Week, row 1 (Eligible ))
- E4_Table1_Exposure: In Open source software development, Eligible for free Copilot versus Ineligible for free Copilot on Exposure shares (cumulative days of AI adoption over cumulative total days), for full sample — 0.018*** (Table 1, col Exposure, row 1 (Eligible ))
- E25_Table3_Language1: In Open source software development, Eligible for free Copilot versus Ineligible for free Copilot on Cumulative number of distinct programming languages exposed to, for full sample — 1.753*** (Table 3, panel Panel B: Languages, col Language Exposure, row 1 (Eligible ))
- E26_Table3_Salary1: In Open source software development, Eligible for free Copilot versus Ineligible for free Copilot on Cumulative programming language exposure weighted by median salary, for full sample — 0.014*** (Table 3, panel Panel B: Languages, col Salary Exposure, row 1 (Eligible ))
- E43_TableA6_FirmNo: In Open source software development, Eligible for free Copilot versus Ineligible for free Copilot on Share of coding activities, for Firm Affiliated No — 0.059*** (Table A6, col Coding Firm Affiliated No, row 1 (Eligible ))
- E44_TableA6_FirmYes: In Open source software development, Eligible for free Copilot versus Ineligible for free Copilot on Share of coding activities, for Firm Affiliated Yes — 0.068*** (Table A6, col Coding Firm Affiliated Yes, row 1 (Eligible ))
- E45_TableA6_PMFirmNo: In Open source software development, Eligible for free Copilot versus Ineligible for free Copilot on Share of project management activities, for Firm Affiliated No — -0.118*** (Table A6, col Project Management Firm Affiliated No, row 1 (Eligible ))
- E46_TableA6_PMFirmYes: In Open source software development, Eligible for free Copilot versus Ineligible for free Copilot on Share of project management activities, for Firm Affiliated Yes — -0.095*** (Table A6, col Project Management Firm Affiliated Yes, row 1 (Eligible ))
- E47_TableA7_Cent1: In Open source software development, Eligible for free Copilot versus Ineligible for free Copilot on Share of repository activity (centrality), for full sample — 0.076*** (Table A7, panel Panel A: Individual level, col Centrality, row 1 (Eligible ))
- E48_TableA7_Ach1: In Open source software development, Eligible for free Copilot versus Ineligible for free Copilot on Number of GitHub achievements, for full sample — 1.824*** (Table A7, panel Panel A: Individual level, col Achievements, row 1 (Eligible ))
- E49_TableA7_PR1: In Open source software development, Eligible for free Copilot versus Ineligible for free Copilot on Pull request acceptance rate, for full sample — 0.036*** (Table A7, panel Panel A: Individual level, col PR Acceptance Rate, row 1 (Eligible ))
- E50_TableA7_CVE2: In Open source software development, Eligible for free Copilot versus Ineligible for free Copilot on Number of critical Common Vulnerabilities and Exposures (CVEs), for full sample — -1.405*** (Table A7, panel Panel B: Repository level, col Critical CVEs, row 1 (Eligible ))
- E51_TableA7_CI1: In Open source software development, Eligible for free Copilot versus Ineligible for free Copilot on Adoption of continuous integration tools, for full sample — 0.038*** (Table A7, panel Panel B: Repository level, col Continuous Integration, row 1 (Eligible ))
- E52_TableA7_DS1: In Open source software development, Eligible for free Copilot versus Ineligible for free Copilot on Adoption of dependency scanning tools, for full sample — 0.029*** (Table A7, panel Panel B: Repository level, col Dependency Scanning, row 1 (Eligible ))
- E54_TableC4_Coding: In Open source software development, Eligible for free Copilot versus Ineligible for free Copilot on Coding activities (absolute), for full sample — 94.377*** (Table C4, col Coding, row 1 (Eligible ))
- E55_TableC4_PM: In Open source software development, Eligible for free Copilot versus Ineligible for free Copilot on Project management activities (absolute), for full sample — -68.497*** (Table C4, col Project Management, row 1 (Eligible ))
- E56_TableC5_Comment: In Open source software development, Eligible for free Copilot versus Ineligible for free Copilot on Share of Comment activities, for full sample — -0.014*** (Table C5, col Comment, row 1 (Eligible ))
- E57_TableC5_Reaction: In Open source software development, Eligible for free Copilot versus Ineligible for free Copilot on Share of Reaction activities, for full sample — 0.018*** (Table C5, col Reaction, row 1 (Eligible ))
- E58_TableC5_Starring: In Open source software development, Eligible for free Copilot versus Ineligible for free Copilot on Share of Starring activities, for full sample — 0.045*** (Table C5, col Starring, row 1 (Eligible ))
- E59_TableC5_Unstarring: In Open source software development, Eligible for free Copilot versus Ineligible for free Copilot on Share of Unstarring activities, for full sample — 0.006*** (Table C5, col Unstarring, row 1 (Eligible ))
- E60_TableC5_Residual: In Open source software development, Eligible for free Copilot versus Ineligible for free Copilot on Share of Residual activities, for full sample — 0.056*** (Table C5, col Residual, row 1 (Eligible ))
- E91_TableC8_StudentCoding1: In Student open source software development, Students (1 year complimentary) versus Non-students (1 month trial) on Share of coding activities, for full sample — 0.0010*** (Table C8, panel Panel B: Differences-in-differences, student access, col Coding, row 1 (Eligible ))
- E92_TableC8_StudentPM1: In Student open source software development, Students (1 year complimentary) versus Non-students (1 month trial) on Share of project management activities, for full sample — -0.013*** (Table C8, panel Panel B: Differences-in-differences, student access, col Project Management, row 1 (Eligible ))

## Estimates by the claims that rest on them

| estimate | role | estimand | effect as printed | claims |
|---|---|---|---|---|
| E5_Table2_Coding1 | main | In Open source software development, Eligible for free Copilot versus Ineligible for free Copilot on Share of coding act | 0.054*** | A7 |
| E6_Table2_PM1 | main | In Open source software development, Eligible for free Copilot versus Ineligible for free Copilot on Share of project ma | -0.100*** | A7 |
| E23_Table3_NewRepos1 | main | In Open source software development, Eligible for free Copilot versus Ineligible for free Copilot on Cumulative exposure | 0.484*** | A8 |
| E24_Table3_OldRepos1 | main | In Open source software development, Eligible for free Copilot versus Ineligible for free Copilot on Cumulative count of | -0.087*** | A8 |
| E53_TableA8_Collab1 | main | In Open source software development, Eligible for free Copilot versus Ineligible for free Copilot on Cumulative mean num | -17.251*** | A8 |
| E27_Table4_CentLow | main | In Open source software development, Eligible for free Copilot versus Ineligible for free Copilot on Share of coding act | 0.061*** | A9 |
| E28_Table4_CentHigh | main | In Open source software development, Eligible for free Copilot versus Ineligible for free Copilot on Share of coding act | 0.021*** | A9 |
| E29_Table4_AchLow | main | In Open source software development, Eligible for free Copilot versus Ineligible for free Copilot on Share of coding act | 0.082*** | A9 |
| E30_Table4_AchHigh | main | In Open source software development, Eligible for free Copilot versus Ineligible for free Copilot on Share of coding act | 0.046*** | A9 |
| E31_Table4_FolLow | main | In Open source software development, Eligible for free Copilot versus Ineligible for free Copilot on Share of coding act | 0.098*** | A9 |
| E32_Table4_FolHigh | main | In Open source software development, Eligible for free Copilot versus Ineligible for free Copilot on Share of coding act | 0.043*** | A9 |
| E33_Table4_TenureLow | main | In Open source software development, Eligible for free Copilot versus Ineligible for free Copilot on Share of coding act | 0.112*** | A9 |
| E34_Table4_TenureHigh | main | In Open source software development, Eligible for free Copilot versus Ineligible for free Copilot on Share of coding act | 0.025*** | A9 |
| E35_Table4_PMCentLow | main | In Open source software development, Eligible for free Copilot versus Ineligible for free Copilot on Share of project ma | -0.142*** | A9 |
| E36_Table4_PMCentHigh | main | In Open source software development, Eligible for free Copilot versus Ineligible for free Copilot on Share of project ma | -0.054*** | A9 |
| E37_Table4_PMAchLow | main | In Open source software development, Eligible for free Copilot versus Ineligible for free Copilot on Share of project ma | -0.149*** | A9 |
| E38_Table4_PMAchHigh | main | In Open source software development, Eligible for free Copilot versus Ineligible for free Copilot on Share of project ma | -0.084*** | A9 |
| E39_Table4_PMFolLow | main | In Open source software development, Eligible for free Copilot versus Ineligible for free Copilot on Share of project ma | -0.154*** | A9 |
| E40_Table4_PMFolHigh | main | In Open source software development, Eligible for free Copilot versus Ineligible for free Copilot on Share of project ma | -0.061*** | A9 |
| E41_Table4_PMTenureLow | main | In Open source software development, Eligible for free Copilot versus Ineligible for free Copilot on Share of project ma | -0.160*** | A9 |
| E42_Table4_PMTenureHigh | main | In Open source software development, Eligible for free Copilot versus Ineligible for free Copilot on Share of project ma | -0.067*** | A9 |
| E5_TableC2_Uniform | robustness | In Open source software development, Eligible for free Copilot versus Ineligible for free Copilot on Share of coding act | 0.054*** | A10 |
| E5_TableC3_MSE | robustness | In Open source software development, Eligible for free Copilot versus Ineligible for free Copilot on Share of coding act | 0.043*** | A10 |
| E5_TableC6_5 | robustness | In Open source software development, Eligible for free Copilot versus Ineligible for free Copilot on Share of coding act | 0.044*** | A10 |
| E5_TableC7_1 | robustness | In Open source software development, Eligible for free Copilot versus Ineligible for free Copilot on Share of coding act | 0.038*** | A10 |
| E5_TableC8_1 | robustness | In Open source software development, Eligible for free Copilot versus Ineligible for free Copilot on Share of coding act | 0.032*** | A10 |
| E6_TableC2_Uniform | robustness | In Open source software development, Eligible for free Copilot versus Ineligible for free Copilot on Share of project ma | -0.100*** | A10 |
| E6_TableC3_MSE | robustness | In Open source software development, Eligible for free Copilot versus Ineligible for free Copilot on Share of project ma | -0.100*** | A10 |
| E6_TableC6_5 | robustness | In Open source software development, Eligible for free Copilot versus Ineligible for free Copilot on Share of project ma | -0.089*** | A10 |
| E6_TableC7_1 | robustness | In Open source software development, Eligible for free Copilot versus Ineligible for free Copilot on Share of project ma | -0.099*** | A10 |
| E6_TableC8_1 | robustness | In Open source software development, Eligible for free Copilot versus Ineligible for free Copilot on Share of project ma | -0.033*** | A10 |
