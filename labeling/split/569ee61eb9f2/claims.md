# The abstract's claims — The Effects of Generative AI on High-Skilled Work: Evidence from Three Field Experiments with Software Developers (569ee61eb9f2)

Two calls run 2026-11-30 23:26 with gemini-3.1-pro-preview, prompt version de773e57b5; 25,011 input and 6,987 output tokens, about $0.13. The abstract as printed in the PDF (p. 1, head); the introduction pp. 1–4 (9,127 characters, ending at heading: 2 Setting and Experiments), 49 sentences.

4 sentences, 2 results: 1 with a number, 1 without (0 given one by the introduction); 2 restated in the introduction. Against the record: 1 exact, 0 consistent, 0 partial, 1 none; 4/4 stated numbers printed in the mapped estimates.

## The abstract, sentence by sentence

| id | kind | sentence | numbers stated | restated in the introduction | estimates | coverage | numbers printed? | why / flags |
|---|---|---|---|---|---|---|---|---|
| A1 | method | This study evaluates the effect of generative AI on software developer productivity via randomized controlled trials at Microsoft, Accenture, and an anonymous Fortune 100 company . | 100 |  |  |  |  |  |
| A2 | method | These ﬁeld experiments, run by the companies as part of their ordinary course of business, provided a random subset of developers with access to an AI-based coding assistant suggesting intelligent code completions. |  |  |  |  |  |  |
| A3 | result | Though each experiment is noisy and results vary across experiments, when data is combined across three experiments and 4,867 developers, our analysis reveals a 26.08% increase (SE: 10.3%) in completed tasks among developers using the AI tool. | 26.08%, 10.3% | I17 (p. 2): “Our preferred estimates from an instrumental variable regression suggest that usage of the coding assistant causes a 26.08% (SE: 10.3%) increase in the weekly number of completed tasks for those using the tool.” | E139_WIV | exact | 26.08% (abstract): exact in E139_WIV.effect_reported; 10.3% (abstract): exact in E139_WIV.se; 26.08% (I17): exact in E139_WIV.effect_reported; 10.3% (I17): exact in E139_WIV.se | 26.08 and 10.3 in E139_WIV |
| A4 | result | Notably , less experienced developers had higher adoption rates and greater productivity gains. |  | I25 (p. 3): “Consistent with the former, we ﬁnd that generative AI yields greater productivity gains for lower-ability workers, even when workers are performing tasks according to their tenure or seniority .” I46 (p. 4): “them, we also ﬁnd suggestive evidence that these gains are primarily driven by improved output from recent hires and employees in more junior roles.” |  | none |  | The record lacks numerical estimates for adoption rates or productivity gains split by experience, tenure, or prior productivity, as the paper only provides charts without printed numbers for these subgroups. (note: The introduction restates the greater productivity gains for less experienced (or lower-ability) developers, but does not explicitly mention their higher adoption rates.) |

## Claims the record does not back in full

- **A4** (none): “Notably , less experienced developers had higher adoption rates and greater productivity gains.” — The record lacks numerical estimates for adoption rates or productivity gains split by experience, tenure, or prior productivity, as the paper only provides charts without printed numbers for these subgroups.

## Main estimates no claim rests on

- EST_E1_WIV: In Microsoft Experiment, Treatment (Microsoft) versus Control (Microsoft) on completed pull requests. — 27.38** (Table 3, col Microsoft W-IV, row Pull Requests)
- EST_E2_ITT: In Microsoft Experiment, Treatment (Microsoft) versus Control (Microsoft) on completed pull requests, at before significant control group adoption. — 3.91 (Table 5, col Microsoft ITT, row Pull Requests)
- EST_E29_WIV: In Microsoft Experiment, Treatment (Microsoft) versus Control (Microsoft) on completed pull requests, at Short Term. — 32.39* (Table 6, col WIV Short Term, row Pull Requests)
- EST_E30_WIV: In Microsoft Experiment, Treatment (Microsoft) versus Control (Microsoft) on completed pull requests, at Long Term. — 31.51 (Table 6, col WIV Long Term, row Pull Requests)
- EST_E31_WIV: In Microsoft Experiment, Treatment (Microsoft) versus Control (Microsoft) on commits. — 18.32 (Table 3, col Microsoft W-IV, row Commits)
- EST_E32_ITT: In Microsoft Experiment, Treatment (Microsoft) versus Control (Microsoft) on commits, at before significant control group adoption. — 3.20 (Table 5, col Microsoft ITT, row Commits)
- est_E59_WIV: In Microsoft Experiment, Treatment (Microsoft) versus Control (Microsoft) on commits, at Short Term. — 29.33 (Table 6, col WIV Short Term, row Commits)
- est_E60_WIV: In Microsoft Experiment, Treatment (Microsoft) versus Control (Microsoft) on commits, at Long Term. — 14.83 (Table 6, col WIV Long Term, row Commits)
- est_E61_WIV: In Microsoft Experiment, Treatment (Microsoft) versus Control (Microsoft) on builds. — 23.19 (Table 3, col Microsoft W-IV, row Builds)
- est_E62_IV: In Microsoft Experiment, Treatment (Microsoft) versus Control (Microsoft) on builds, at before significant control group adoption. — 28.89 (Table 5, col Microsoft IV, row Builds)
- E89_2: In Microsoft Experiment, Treatment (Microsoft) versus Control (Microsoft) on builds, at Short Term. — 36.21 (Table 6, col WIV Short Term, row Builds)
- E90_2: In Microsoft Experiment, Treatment (Microsoft) versus Control (Microsoft) on builds, at Long Term. — 19.55 (Table 6, col WIV Long Term, row Builds)
- E91_1: In Microsoft Experiment, Treatment (Microsoft) versus Control (Microsoft) on build success rate. — -1.34 (Table 3, col Microsoft W-IV, row Build Success Rate)
- E92_1: In Microsoft Experiment, Treatment (Microsoft) versus Control (Microsoft) on build success rate, at before significant control group adoption. — 0.33 (Table 5, col Microsoft ITT, row Build Success Rate)
- E119_2: In Microsoft Experiment, Treatment (Microsoft) versus Control (Microsoft) on build success rate, at Short Term. — -5.47 (Table 6, col WIV Short Term, row Build Success Rate)
- E120_2: In Microsoft Experiment, Treatment (Microsoft) versus Control (Microsoft) on build success rate, at Long Term. — 1.39 (Table 6, col WIV Long Term, row Build Success Rate)
- E121_WIV: In Microsoft Experiment, Treatment (Microsoft) versus Control (Microsoft) on Approval Rate. — 9.88*** (Table 4, col Weighted IV, row Approval Rate)
- E122_WIV: In Microsoft Experiment, Treatment (Microsoft) versus Control (Microsoft) on Any Approver?. — 6.87* (Table 4, col Weighted IV, row Any Approver?)
- E123_WIV: In Microsoft Experiment, Treatment (Microsoft) versus Control (Microsoft) on # Comments Received. — 22.65 (Table 4, col Weighted IV, row # Comments Received)
- E124_WIV: In Microsoft Experiment, Treatment (Microsoft) versus Control (Microsoft) on # Conflicts. — 7.52 (Table 4, col Weighted IV, row # Conﬂicts)
- E125_WIV: In Microsoft Experiment, Treatment (Microsoft) versus Control (Microsoft) on # Conflicts Per File. — -9.50 (Table 4, col Weighted IV, row # Conﬂicts Per File)
- E126_WIV: In Microsoft Experiment, Treatment (Microsoft) versus Control (Microsoft) on Hours To PR Completion. — -7.02 (Table 4, col Weighted IV, row Hours To PR Completion)
- E128_WIV: In Accenture Experiment, Treatment (Accenture) versus Control (Accenture) on completed pull requests. — 17.94 (Table 3, col Accenture W-IV, row Pull Requests)
- E129_IV: In Accenture Experiment, Treatment (Accenture) versus Control (Accenture) on completed pull requests, at before significant control group adoption. — 18.65 (Table 5, col Accenture IV, row Pull Requests)
- E130_WIV: In Accenture Experiment, Treatment (Accenture) versus Control (Accenture) on commits. — -4.48 (Table 3, col Accenture W-IV, row Commits)
- E131_IV: In Accenture Experiment, Treatment (Accenture) versus Control (Accenture) on commits, at before significant control group adoption. — 3.28 (Table 5, col Accenture IV, row Commits)
- E132_WIV: In Accenture Experiment, Treatment (Accenture) versus Control (Accenture) on builds. — 92.40*** (Table 3, col Accenture W-IV, row Builds)
- E133_IV: In Accenture Experiment, Treatment (Accenture) versus Control (Accenture) on builds, at before significant control group adoption. — 111.90*** (Table 5, col Accenture IV, row Builds)
- E134_WIV: In Accenture Experiment, Treatment (Accenture) versus Control (Accenture) on build success rate. — -17.40** (Table 3, col Accenture W-IV, row Build Success Rate)
- E135_IV: In Accenture Experiment, Treatment (Accenture) versus Control (Accenture) on build success rate, at before significant control group adoption. — -17.24* (Table 5, col Accenture IV, row Build Success Rate)
- E137_WIV: In Anonymous Company Experiment, Treatment (Anonymous) versus Control (Anonymous) on completed pull requests. — 54.03 (Table 3, col Anon. Comp. W-IV, row Pull Requests)
- E140_WIV: In Pooled Analysis, Treatment (Pooled) versus Control (Pooled) on commits. — 13.55 (Table 3, col Pooled W-IV, row Commits)
- E141_WIV: In Pooled Analysis, Treatment (Pooled) versus Control (Pooled) on builds. — 38.38*** (Table 3, col Pooled W-IV, row Builds)
- E142_WIV: In Pooled Analysis, Treatment (Pooled) versus Control (Pooled) on build success rate. — -5.53 (Table 3, col Pooled W-IV, row Build Success Rate)
- E143_IV: In Pooled Analysis, Treatment (Pooled) versus Control (Pooled) on completed pull requests, at before significant control group adoption. — 20.16 (Table 5, col Pooled IV, row Pull Requests)
- E144_IV: In Pooled Analysis, Treatment (Pooled) versus Control (Pooled) on commits, at before significant control group adoption. — 11.93 (Table 5, col Pooled IV, row Commits)
- E145_IV: In Pooled Analysis, Treatment (Pooled) versus Control (Pooled) on builds, at before significant control group adoption. — 64.84*** (Table 5, col Pooled IV, row Builds)
- E146_IV: In Pooled Analysis, Treatment (Pooled) versus Control (Pooled) on build success rate, at before significant control group adoption. — -5.14 (Table 5, col Pooled IV, row Build Success Rate)
- E147_WIV: In First Accenture Experiment, Treatment (Accenture 1) versus Control (Accenture 1) on completed pull requests. — -39.18 (Table 8, col Accenture #1, row Pull Requests)
- E148_WIV: In First Accenture Experiment, Treatment (Accenture 1) versus Control (Accenture 1) on commits. — 43.04 (Table 8, col Accenture #1, row Commits)
- E149_WIV: In First Accenture Experiment, Treatment (Accenture 1) versus Control (Accenture 1) on builds. — 12.33 (Table 8, col Accenture #1, row Builds)
- E150_WIV: In First Accenture Experiment, Treatment (Accenture 1) versus Control (Accenture 1) on build success rate. — -0.99 (Table 8, col Accenture #1, row Build Success Rate)

## Estimates by the claims that rest on them

| estimate | role | estimand | effect as printed | claims |
|---|---|---|---|---|
| E139_WIV | main | In Pooled Analysis, Treatment (Pooled) versus Control (Pooled) on completed pull requests. | 26.08** | A3 |
