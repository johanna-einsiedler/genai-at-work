# The abstract's claims — The Effects of Generative AI on High-Skilled Work: Evidence from Three Field Experiments with Software Developers (569ee61eb9f2)

Two calls run 2026-10-30 21:29 with gemini-3.1-pro-preview, prompt version de773e57b5; 16,416 input and 6,740 output tokens, about $0.11. The abstract as printed in the PDF (p. 1, head); the introduction pp. 1–4 (9,127 characters, ending at heading: 2 Setting and Experiments), 49 sentences.

4 sentences, 2 results: 1 with a number, 1 without (0 given one by the introduction); 2 restated in the introduction. Against the record: 1 exact, 0 consistent, 0 partial, 1 none; 4/4 stated numbers printed in the mapped estimates.

## The abstract, sentence by sentence

| id | kind | sentence | numbers stated | restated in the introduction | estimates | coverage | numbers printed? | why / flags |
|---|---|---|---|---|---|---|---|---|
| A1 | method | This study evaluates the effect of generative AI on software developer productivity via randomized controlled trials at Microsoft, Accenture, and an anonymous Fortune 100 company . | 100 |  |  |  |  |  |
| A2 | method | These ﬁeld experiments, run by the companies as part of their ordinary course of business, provided a random subset of developers with access to an AI-based coding assistant suggesting intelligent code completions. |  |  |  |  |  |  |
| A3 | result | Though each experiment is noisy and results vary across experiments, when data is combined across three experiments and 4,867 developers, our analysis reveals a 26.08% increase (SE: 10.3%) in completed tasks among developers using the AI tool. | 26.08%, 10.3% | I17 (p. 2): “Our preferred estimates from an instrumental variable regression suggest that usage of the coding assistant causes a 26.08% (SE: 10.3%) increase in the weekly number of completed tasks for those using the tool.” | est_e19_main | exact | 26.08% (abstract): exact in est_e19_main.effect_reported; 10.3% (abstract): exact in est_e19_main.se; 26.08% (I17): exact in est_e19_main.effect_reported; 10.3% (I17): exact in est_e19_main.se | 26.08% and SE 10.3% in est_e19_main |
| A4 | result | Notably , less experienced developers had higher adoption rates and greater productivity gains. |  | I25 (p. 3): “Consistent with the former, we ﬁnd that generative AI yields greater productivity gains for lower-ability workers, even when workers are performing tasks according to their tenure or seniority .” I46 (p. 4): “them, we also ﬁnd suggestive evidence that these gains are primarily driven by improved output from recent hires and employees in more junior roles.” |  | none |  | The record lacks estimates for subgroups by experience, tenure, or ability (note: The introduction restates the greater productivity gains for less experienced (or lower-ability) developers, but does not explicitly mention their higher adoption rates.) |

## Claims the record does not back in full

- **A4** (none): “Notably , less experienced developers had higher adoption rates and greater productivity gains.” — The record lacks estimates for subgroups by experience, tenure, or ability

## Main estimates no claim rests on

- est_e1_main: In Microsoft, Treatment vs Control on Pull Requests — 27.38** (Table 3, col Microsoft W-IV, row Pull Requests)
- est_e3_main: In Microsoft, Treatment vs Control on Commits — 18.32 (Table 3, col Microsoft W-IV, row Commits)
- est_e5_main: In Microsoft, Treatment vs Control on Builds — 23.19 (Table 3, col Microsoft W-IV, row Builds)
- est_e7_main: In Microsoft, Treatment vs Control on Build Success Rate — -1.34 (Table 3, col Microsoft W-IV, row Build Success Rate)
- est_e9_main: In Accenture, Treatment vs Control on Pull Requests — 17.94 (Table 3, col Accenture W-IV, row Pull Requests)
- est_e11_main: In Accenture, Treatment vs Control on Commits — -4.48 (Table 3, col Accenture W-IV, row Commits)
- est_e13_main: In Accenture, Treatment vs Control on Builds — 92.40*** (Table 3, col Accenture W-IV, row Builds)
- est_e15_main: In Accenture, Treatment vs Control on Build Success Rate — -17.40** (Table 3, col Accenture W-IV, row Build Success Rate)
- est_e17_main: In Anonymous, Treatment vs Control on Pull Requests — 54.03 (Table 3, col Anon. Comp. W-IV, row Pull Requests)
- est_e21_main: In Pooled, Treatment vs Control on Commits — 13.55 (Table 3, col Pooled W-IV, row Commits)
- est_e23_main: In Pooled, Treatment vs Control on Builds — 38.38*** (Table 3, col Pooled W-IV, row Builds)
- est_e25_main: In Pooled, Treatment vs Control on Build Success Rate — -5.53 (Table 3, col Pooled W-IV, row Build Success Rate)
- est_e27_main: In Microsoft, Treatment vs Control on Approval Rate — 9.88*** (Table 4, col Weighted IV, row Approval Rate)
- est_e29_main: In Microsoft, Treatment vs Control on Any Approver? — 6.87* (Table 4, col Weighted IV, row Any Approver?)
- est_e31_main: In Microsoft, Treatment vs Control on # Comments Received — 22.65 (Table 4, col Weighted IV, row # Comments Received)
- est_e33_main: In Microsoft, Treatment vs Control on # Conflicts — 7.52 (Table 4, col Weighted IV, row # Conflicts)
- est_e35_main: In Microsoft, Treatment vs Control on # Conflicts Per File — -9.50 (Table 4, col Weighted IV, row # Conflicts Per File)
- est_e37_main: In Microsoft, Treatment vs Control on Hours To PR Completion — -7.02 (Table 4, col Weighted IV, row Hours To PR Completion)
- est_e39_main: In Microsoft, Treatment vs Control on Pull Requests at Initial phase — 22.19 (Table 5, col Microsoft IV, row Pull Requests)
- est_e41_main: In Microsoft, Treatment vs Control on Commits at Initial phase — 18.19 (Table 5, col Microsoft IV, row Commits)
- est_e43_main: In Microsoft, Treatment vs Control on Builds at Initial phase — 28.89 (Table 5, col Microsoft IV, row Builds)
- est_e45_main: In Microsoft, Treatment vs Control on Build Success Rate at Initial phase — 1.81 (Table 5, col Microsoft IV, row Build Success Rate)
- est_e47_main: In Accenture, Treatment vs Control on Pull Requests at Initial phase — 18.65 (Table 5, col Accenture IV, row Pull Requests)
- est_e49_main: In Accenture, Treatment vs Control on Commits at Initial phase — 3.28 (Table 5, col Accenture IV, row Commits)
- est_e51_main: In Accenture, Treatment vs Control on Builds at Initial phase — 111.90*** (Table 5, col Accenture IV, row Builds)
- est_e53_main: In Accenture, Treatment vs Control on Build Success Rate at Initial phase — -17.24* (Table 5, col Accenture IV, row Build Success Rate)
- est_e55_main: In Pooled, Treatment vs Control on Pull Requests at Initial phase — 20.16 (Table 5, col Pooled IV, row Pull Requests)
- est_e57_main: In Pooled, Treatment vs Control on Commits at Initial phase — 11.93 (Table 5, col Pooled IV, row Commits)
- est_e59_main: In Pooled, Treatment vs Control on Builds at Initial phase — 64.84*** (Table 5, col Pooled IV, row Builds)
- est_e61_main: In Pooled, Treatment vs Control on Build Success Rate at Initial phase — -5.14 (Table 5, col Pooled IV, row Build Success Rate)
- est_e63_main: In Pooled, Treatment vs Control on Pull Requests at Short Term — 32.39* (Table 6, col WIV Short Term, row Pull Requests)
- est_e65_main: In Pooled, Treatment vs Control on Pull Requests at Long Term — 31.51 (Table 6, col WIV Long Term, row Pull Requests)
- est_e67_main: In Pooled, Treatment vs Control on Commits at Short Term — 29.33 (Table 6, col WIV Short Term, row Commits)
- est_e69_main: In Pooled, Treatment vs Control on Commits at Long Term — 14.83 (Table 6, col WIV Long Term, row Commits)
- est_e71_main: In Pooled, Treatment vs Control on Builds at Short Term — 36.21 (Table 6, col WIV Short Term, row Builds)
- est_e73_main: In Pooled, Treatment vs Control on Builds at Long Term — 19.55 (Table 6, col WIV Long Term, row Builds)
- est_e75_main: In Pooled, Treatment vs Control on Build Success Rate at Short Term — -5.47 (Table 6, col WIV Short Term, row Build Success Rate)
- est_e77_main: In Pooled, Treatment vs Control on Build Success Rate at Long Term — 1.39 (Table 6, col WIV Long Term, row Build Success Rate)
- est_e79_main: In First Accenture, Treatment vs Control on Pull Requests — -39.18 (Table 8, col Accenture #1, row Pull Requests)
- est_e80_main: In First Accenture, Treatment vs Control on Commits — 43.04 (Table 8, col Accenture #1, row Commits)
- est_e81_main: In First Accenture, Treatment vs Control on Builds — 12.33 (Table 8, col Accenture #1, row Builds)
- est_e82_main: In First Accenture, Treatment vs Control on Build Success Rate — -0.99 (Table 8, col Accenture #1, row Build Success Rate)

## Estimates by the claims that rest on them

| estimate | role | estimand | effect as printed | claims |
|---|---|---|---|---|
| est_e19_main | main | In Pooled, Treatment vs Control on Pull Requests | 26.08** | A3 |
