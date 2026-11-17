# The abstract's claims — The Effects of Generative AI on High-Skilled Work: Evidence from Three Field Experiments with Software Developers (569ee61eb9f2)

Two calls run 2026-11-17 06:57 with gemini-3.1-pro-preview, prompt version de773e57b5; 17,521 input and 7,635 output tokens, about $0.13. The abstract as printed in the PDF (p. 1, head); the introduction pp. 1–4 (9,127 characters, ending at heading: 2 Setting and Experiments), 49 sentences.

4 sentences, 2 results: 1 with a number, 1 without (0 given one by the introduction); 2 restated in the introduction. Against the record: 1 exact, 0 consistent, 1 partial, 0 none; 4/4 stated numbers printed in the mapped estimates.

## The abstract, sentence by sentence

| id | kind | sentence | numbers stated | restated in the introduction | estimates | coverage | numbers printed? | why / flags |
|---|---|---|---|---|---|---|---|---|
| A1 | method | This study evaluates the effect of generative AI on software developer productivity via randomized controlled trials at Microsoft, Accenture, and an anonymous Fortune 100 company . | 100 |  |  |  |  |  |
| A2 | method | These ﬁeld experiments, run by the companies as part of their ordinary course of business, provided a random subset of developers with access to an AI-based coding assistant suggesting intelligent code completions. |  |  |  |  |  |  |
| A3 | result | Though each experiment is noisy and results vary across experiments, when data is combined across three experiments and 4,867 developers, our analysis reveals a 26.08% increase (SE: 10.3%) in completed tasks among developers using the AI tool. | 26.08%, 10.3% | I17 (p. 2): “Our preferred estimates from an instrumental variable regression suggest that usage of the coding assistant causes a 26.08% (SE: 10.3%) increase in the weekly number of completed tasks for those using the tool.” | est_10 | exact | 26.08% (abstract): exact in est_10.effect_reported; 10.3% (abstract): exact in est_10.se; 26.08% (I17): exact in est_10.effect_reported; 10.3% (I17): exact in est_10.se | The stated 26.08% increase and 10.3% standard error exactly match the pooled analysis estimate for pull requests (est_10). |
| A4 | result | Notably , less experienced developers had higher adoption rates and greater productivity gains. |  | I25 (p. 3): “Consistent with the former, we ﬁnd that generative AI yields greater productivity gains for lower-ability workers, even when workers are performing tasks according to their tenure or seniority .” I46 (p. 4): “them, we also ﬁnd suggestive evidence that these gains are primarily driven by improved output from recent hires and employees in more junior roles.” | est_46, est_47 | partial |  | The record includes estimates showing higher adoption rates for less experienced (shorter tenure and junior) developers, but lacks printed estimates for their greater productivity gains, which are only plotted in figures without specific numbers. (note: The introduction restates the greater productivity gains for less experienced (or lower-ability) developers, but does not explicitly mention their higher adoption rates.) |

## Claims the record does not back in full

- **A4** (partial): “Notably , less experienced developers had higher adoption rates and greater productivity gains.” — The record includes estimates showing higher adoption rates for less experienced (shorter tenure and junior) developers, but lacks printed estimates for their greater productivity gains, which are only plotted in figures without specific numbers.

## Main estimates no claim rests on

- est_1: In Microsoft Experiment, Treatment at Microsoft versus Control at Microsoft on Pull Requests, for full sample. — 27.38** (Table 3, col Microsoft W-IV, row Pull Requests)
- est_2: In Microsoft Experiment, Treatment at Microsoft versus Control at Microsoft on Commits, for full sample. — 18.32 (Table 3, col Microsoft W-IV, row Commits)
- est_3: In Microsoft Experiment, Treatment at Microsoft versus Control at Microsoft on Builds, for full sample. — 23.19 (Table 3, col Microsoft W-IV, row Builds)
- est_4: In Microsoft Experiment, Treatment at Microsoft versus Control at Microsoft on Build success rate, for full sample. — -1.34 (Table 3, col Microsoft W-IV, row Build Success Rate)
- est_5: In Accenture Experiment, Treatment at Accenture versus Control at Accenture on Pull Requests, for full sample. — 17.94 (Table 3, col Accenture W-IV, row Pull Requests)
- est_6: In Accenture Experiment, Treatment at Accenture versus Control at Accenture on Commits, for full sample. — -4.48 (Table 3, col Accenture W-IV, row Commits)
- est_7: In Accenture Experiment, Treatment at Accenture versus Control at Accenture on Builds, for full sample. — 92.40*** (Table 3, col Accenture W-IV, row Builds)
- est_8: In Accenture Experiment, Treatment at Accenture versus Control at Accenture on Build success rate, for full sample. — -17.40** (Table 3, col Accenture W-IV, row Build Success Rate)
- est_9: In Anonymous Company Experiment, Treatment at Anonymous Co. versus Control at Anonymous Co. on Pull Requests, for full sample. — 54.03 (Table 3, col Anon. Comp. W-IV, row Pull Requests)
- est_11: In Pooled Analysis, Pooled Treatment versus Pooled Control on Commits, for full sample. — 13.55 (Table 3, col Pooled W-IV, row Commits)
- est_12: In Pooled Analysis, Pooled Treatment versus Pooled Control on Builds, for full sample. — 38.38*** (Table 3, col Pooled W-IV, row Builds)
- est_13: In Pooled Analysis, Pooled Treatment versus Pooled Control on Build success rate, for full sample. — -5.53 (Table 3, col Pooled W-IV, row Build Success Rate)
- est_14: In Microsoft Experiment, Treatment at Microsoft versus Control at Microsoft on Approval rate, for full sample. — 9.88*** (Table 4, col Weighted IV, row Approval Rate)
- est_15: In Microsoft Experiment, Treatment at Microsoft versus Control at Microsoft on Any Approver?, for full sample. — 6.87* (Table 4, col Weighted IV, row Any Approver?)
- est_16: In Microsoft Experiment, Treatment at Microsoft versus Control at Microsoft on Number of Comments Received, for full sample. — 22.65 (Table 4, col Weighted IV, row # Comments Received)
- est_17: In Microsoft Experiment, Treatment at Microsoft versus Control at Microsoft on Number of Conflicts, for full sample. — 7.52 (Table 4, col Weighted IV, row # Conflicts)
- est_18: In Microsoft Experiment, Treatment at Microsoft versus Control at Microsoft on Number of Conflicts Per File, for full sample. — -9.50 (Table 4, col Weighted IV, row # Conflicts Per File)
- est_19: In Microsoft Experiment, Treatment at Microsoft versus Control at Microsoft on Hours To PR Completion, for full sample. — -7.02 (Table 4, col Weighted IV, row Hours To PR Completion)
- est_20: In Microsoft Experiment, Treatment at Microsoft versus Control at Microsoft on Pull Requests, for full sample, at initial phase (before control group adopts). — 3.91 (Table 5, col Microsoft ITT, row Pull Requests)
- est_21: In Microsoft Experiment, Treatment at Microsoft versus Control at Microsoft on Commits, for full sample, at initial phase (before control group adopts). — 3.20 (Table 5, col Microsoft ITT, row Commits)
- est_22: In Microsoft Experiment, Treatment at Microsoft versus Control at Microsoft on Builds, for full sample, at initial phase (before control group adopts). — 5.09 (Table 5, col Microsoft ITT, row Builds)
- est_23: In Microsoft Experiment, Treatment at Microsoft versus Control at Microsoft on Build success rate, for full sample, at initial phase (before control group adopts). — 0.33 (Table 5, col Microsoft ITT, row Build Success Rate)
- est_24: In Accenture Experiment, Treatment at Accenture versus Control at Accenture on Pull Requests, for full sample, at initial phase (before control group adopts). — 9.41 (Table 5, col Accenture ITT, row Pull Requests)
- est_25: In Accenture Experiment, Treatment at Accenture versus Control at Accenture on Commits, for full sample, at initial phase (before control group adopts). — 1.65 (Table 5, col Accenture ITT, row Commits)
- est_26: In Accenture Experiment, Treatment at Accenture versus Control at Accenture on Builds, for full sample, at initial phase (before control group adopts). — 56.45*** (Table 5, col Accenture ITT, row Builds)
- est_27: In Accenture Experiment, Treatment at Accenture versus Control at Accenture on Build success rate, for full sample, at initial phase (before control group adopts). — -9.73* (Table 5, col Accenture ITT, row Build Success Rate)
- est_28: In Pooled Analysis, Pooled Treatment versus Pooled Control on Pull Requests, for full sample, at initial phase (before control group adopts). — 4.66 (Table 5, col Pooled ITT, row Pull Requests)
- est_29: In Pooled Analysis, Pooled Treatment versus Pooled Control on Commits, for full sample, at initial phase (before control group adopts). — 3.08 (Table 5, col Pooled ITT, row Commits)
- est_30: In Pooled Analysis, Pooled Treatment versus Pooled Control on Builds, for full sample, at initial phase (before control group adopts). — 9.49** (Table 5, col Pooled ITT, row Builds)
- est_31: In Pooled Analysis, Pooled Treatment versus Pooled Control on Build success rate, for full sample, at initial phase (before control group adopts). — -0.22 (Table 5, col Pooled ITT, row Build Success Rate)
- est_32: In Pooled Analysis, Pooled Treatment versus Pooled Control on Pull Requests, for full sample, at Short Term. — 32.39* (Table 6, col WIV Short Term, row Pull Requests)
- est_33: In Pooled Analysis, Pooled Treatment versus Pooled Control on Commits, for full sample, at Short Term. — 29.33 (Table 6, col WIV Short Term, row Commits)
- est_34: In Pooled Analysis, Pooled Treatment versus Pooled Control on Builds, for full sample, at Short Term. — 36.21 (Table 6, col WIV Short Term, row Builds)
- est_35: In Pooled Analysis, Pooled Treatment versus Pooled Control on Build success rate, for full sample, at Short Term. — -5.47 (Table 6, col WIV Short Term, row Build Success Rate)
- est_36: In Pooled Analysis, Pooled Treatment versus Pooled Control on Pull Requests, for full sample, at Long Term. — 31.51 (Table 6, col WIV Long Term, row Pull Requests)
- est_37: In Pooled Analysis, Pooled Treatment versus Pooled Control on Commits, for full sample, at Long Term. — 14.83 (Table 6, col WIV Long Term, row Commits)
- est_38: In Pooled Analysis, Pooled Treatment versus Pooled Control on Builds, for full sample, at Long Term. — 19.55 (Table 6, col WIV Long Term, row Builds)
- est_39: In Pooled Analysis, Pooled Treatment versus Pooled Control on Build success rate, for full sample, at Long Term. — 1.39 (Table 6, col WIV Long Term, row Build Success Rate)
- est_40: In First Accenture Experiment, Treatment at First Accenture Experiment versus Control at First Accenture Experiment on Pull Requests, for full sample. — -39.18 (Table 8, col Accenture #1, row Pull Requests)
- est_41: In First Accenture Experiment, Treatment at First Accenture Experiment versus Control at First Accenture Experiment on Commits, for full sample. — 43.04 (Table 8, col Accenture #1, row Commits)
- est_42: In First Accenture Experiment, Treatment at First Accenture Experiment versus Control at First Accenture Experiment on Builds, for full sample. — 12.33 (Table 8, col Accenture #1, row Builds)
- est_43: In First Accenture Experiment, Treatment at First Accenture Experiment versus Control at First Accenture Experiment on Build success rate, for full sample. — -0.99 (Table 8, col Accenture #1, row Build Success Rate)
- est_44: In Microsoft Experiment, Treatment at Microsoft versus Control at Microsoft on Cumulative adoption rate, for full sample. — None (text)
- est_45: In Accenture Experiment, Treatment at Accenture versus Control at Accenture on Cumulative adoption rate, for full sample. — None (text)
- est_48: In Microsoft Experiment, Treatment at Microsoft versus No Comparison Group on Fraction of Suggestions Accepted, for short vs long tenure. — 1.0 (text)
- est_49: In Microsoft Experiment, Treatment at Microsoft versus No Comparison Group on Fraction of Suggestions Accepted, for junior vs senior level. — 0.5 (text)

## Estimates by the claims that rest on them

| estimate | role | estimand | effect as printed | claims |
|---|---|---|---|---|
| est_10 | main | In Pooled Analysis, Pooled Treatment versus Pooled Control on Pull Requests, for full sample. | 26.08** | A3 |
| est_46 | main | In Microsoft Experiment, Treatment at Microsoft versus No Comparison Group on Cumulative adoption rate, for short vs lon | 9.4 | A4 |
| est_47 | main | In Microsoft Experiment, Treatment at Microsoft versus No Comparison Group on Cumulative adoption rate, for junior vs se | 4.7 | A4 |
