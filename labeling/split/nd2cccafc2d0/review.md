# Split extraction, a trial — Can large language models help predict results from a complex behavioural science study? (nd2cccafc2d0)

Four passes run 2026-12-03 05:29 with gemini-3.1-pro-preview, prompt version db533ee319+884c340cb8; 95,184 input and 87,231 output tokens, about $1.24. ✓ = the quote was found on its page (✗ not found). The abstract was withheld.

## a. What the paper estimates

### Tasks

| id | name | description | sample | quote |
|---|---|---|---|---|
| T1 | LLMs as stand-alone forecasting tools | Ensembles of 50 effect size forecasts for 24 effects from an anger expression study were generated using GPT-3.5 and GPT-4 as stand-alone tools. | GPT-3.5 and GPT-4 | p. 3 ✓ “For study 1, we generated ensembles of 50 effect size forecasts with GPT-3.5 (model gpt-3.5-turbo-0613) and GPT-4 (model gpt-4-0613) under default parameter settings as stand-alone tools.” |
| T2 | Human/AI collaborative forecasting | Participants provided initial unaided forecasts for 24 effects, then revised their forecasts with access to either a GPT-4 powered chatbot or Internet searches. | participants from a university subject pool | p. 3 ✓ “In the ‘ChatGPT setting’, participants provided an initial unaided set of forecasts for the 24 effects. They were then provided access to a GPT-4 powered chatbot and allowed to revise their estimates.” |

### Arms

| id | tasks | reference | control type | label | got | sample | n | n printed in | quote |
|---|---|---|---|---|---|---|---|---|---|
| C | T1 | yes | expert_benchmark | Researcher cohort | Forecasts from a cohort of researchers | researchers | 119 | p. 4 ✓ “researcher cohort (n = 119)” | p. 4 ✓ “Forecasts from a cohort of researchers (see (Tierney W, unpublished data)) are shown for comparison.” |
| T1 | T1 |  |  | GPT-3.5 | GPT-3.5 (model gpt-3.5-turbo-0613) as stand-alone tools | GPT-3.5 | 43 | p. 4 ✓ “GPT-3.5 (43 valid runs)” | p. 3 ✓ “For study 1, we generated ensembles of 50 effect size forecasts with GPT-3.5 (model gpt-3.5-turbo-0613)” |
| T2 | T1 |  |  | GPT-4 | GPT-4 (model gpt-4-0613) under default parameter settings as stand-alone tools | GPT-4 | 50 | p. 4 ✓ “GPT-4 (50 runs)” | p. 3 ✓ “and GPT-4 (model gpt-4-0613) under default parameter settings as stand-alone tools.” |
| C2 | T2 | yes | no_ai_prior | ChatGPT setting (initial) | initial unaided set of forecasts | participants from a university subject pool | 116 | p. 5 ✓ “Of the remaining 223 participants, 116 were in the ChatGPT setting” | p. 3 ✓ “In the ‘ChatGPT setting’, participants provided an initial unaided set of forecasts for the 24 effects.” |
| T3 | T2 |  |  | ChatGPT setting (revised) | access to a GPT-4 powered chatbot and allowed to revise their estimates | participants from a university subject pool | 116 | p. 5 ✓ “Of the remaining 223 participants, 116 were in the ChatGPT setting” | p. 3 ✓ “They were then provided access to a GPT-4 powered chatbot and allowed to revise their estimates.” |
| C3 | T2 | yes | no_ai_prior | Internet setting (initial) | initial unaided set of forecasts | participants from a university subject pool | 107 | p. 5 ✓ “and 107 in the Internet setting.” | p. 3 ✓ “In the ‘Internet setting’, participants also provided an initial unaided set of forecasts for the 24 effects.” |
| C4 | T2 | yes | placebo_tool | Internet setting (revised) | revise their estimates with the help of information through Internet searches | participants from a university subject pool | 107 | p. 5 ✓ “and 107 in the Internet setting.” | p. 3 ✓ “They were then allowed to revise their estimates with the help of information through Internet searches but were not allowed to use AI chatbots.” |

### Outcomes

| id | measure | unit | better | class | kind | finding type | measured on | how measured | quote |
|---|---|---|---|---|---|---|---|---|---|
| O1 | Average squared errors of individual forecasts |  | down | performance | other | productivity_quality | output | the average squared error over the 24 forecasts an individual made | p. 9 ✓ “The average squared error between forecasted and observed effects is well-suited to quantify accuracy for these continuous variables” |
| O2 | Correlations with observed effects of individual forecasts | Pearson correlation coefficient | up | performance | other | productivity_quality | output | Pearson correlation coefficient between the 24 forecasted and observed effect sizes | p. 9 ✓ “The Pearson correlation between forecasted and observed effects is used as a second accuracy metric because it is robust with respect to participants’ potential difficulties in judging the overall magnitude of experimental effects.” |
| O3 | Average squared error of aggregated forecasts |  | down | performance | other | productivity_quality | output | average squared error of the aggregated response | p. 4 ✓ “Table 1. Average squared errors and correlations with observed outcomes for (a) individual forecasts, and (b) aggregated forecasts.” |
| O4 | Correlation of aggregated forecasts | Pearson correlation coefficient | up | performance | other | productivity_quality | output | correlation between the observed effects and aggregated response | p. 4 ✓ “(b) aggregated forecasts average squared error correlation with observed effects: columns:  \| estimate \| 95% CI \| estimate \| 95% CI” |
| O5 | Change of accuracies from initial to revised forecasts (average squared errors) |  | down | performance | other | productivity_quality | output | reduction of error | p. 6 ✓ “In the ChatGPT setting, revised forecasts are more accurate than initial forecasts, both in terms of smaller average squared errors” |
| O6 | Change of accuracies from initial to revised forecasts (correlations) |  | up | performance | other | productivity_quality | output | increases in correlation | p. 6 ✓ “Figure 3. Change of accuracies from initial to revised forecasts. In the ChatGPT setting, revised forecasts are more accurate than initial forecasts” |

### Estimands

| id | task | arm vs ref | outcome | subgroup | horizon | contrast | estimand type | exhibits | statement | quote |
|---|---|---|---|---|---|---|---|---|---|---|
| E1 | T1 | T1 vs C | O1 | full sample |  | vs_benchmark |  | Table 1, Figure 1 | In LLMs as stand-alone forecasting tools, GPT-3.5 versus Researcher cohort on Average squared errors of individual forecasts. | p. 3 ✓ “For both metrics, the accuracy was lower compared to the forecasts made by researchers with domain expertise (average squared errors: Wilcoxon rank-sum test, p < 0.001” |
| E2 | T1 | T1 vs C | O2 | full sample |  | vs_benchmark |  | Table 1, Figure 1 | In LLMs as stand-alone forecasting tools, GPT-3.5 versus Researcher cohort on Correlations with observed effects of individual forecasts. | p. 3 ✓ “correlation coefficients: two-sample t-test, p < 0.001; see also table 1 and the electronic supplementary material, tables ST4 and ST5).” |
| E3 | T1 | T2 vs C | O1 | full sample |  | vs_benchmark |  | Table 1, Figure 1 | In LLMs as stand-alone forecasting tools, GPT-4 versus Researcher cohort on Average squared errors of individual forecasts. | p. 4 ✓ “not statistically significantly different from the forecasts from the researcher cohort (Wilcoxon 1.0 0.8 0.6 0.4 0.2 0.0 Density 5 4” |
| E4 | T1 | T2 vs C | O2 | full sample |  | vs_benchmark |  | Table 1, Figure 1 | In LLMs as stand-alone forecasting tools, GPT-4 versus Researcher cohort on Correlations with observed effects of individual forecasts. | p. 5 ✓ “GPT-4 as a stand-alone tool again displays performance in the forecasting task that is comparable to our cohort of researchers with domain expertise” |
| E5 | T1 | T2 vs T1 | O1 | full sample |  | ai_vs_ai |  | Table 1, Figure 1 | In LLMs as stand-alone forecasting tools, GPT-4 versus GPT-3.5 on Average squared errors of individual forecasts. | p. 5 ✓ “which is smaller compared to the output from GPT-3.5 (Wilcoxon rank-sum test, p < 0.001; for details see §4 and the electronic supplementary material” |
| E6 | T1 | T2 vs T1 | O2 | full sample |  | ai_vs_ai |  | Table 1, Figure 1 | In LLMs as stand-alone forecasting tools, GPT-4 versus GPT-3.5 on Correlations with observed effects of individual forecasts. | p. 5 ✓ “They were statistically significantly larger when compared to GPT-3.5 (two-sample t-test, p < 0.001; for details see §4 and the electronic supplementary material, table ST5).” |
| E7 | T1 | T1 vs C | O3 | full sample |  | vs_benchmark |  | Table 1 | In LLMs as stand-alone forecasting tools, GPT-3.5 versus Researcher cohort on Average squared error of aggregated forecasts. | p. 3 ✓ “an aggregated response that used the average predictions from GPT-3.5 across the 43 valid responses had an average squared error of 0.1, compared to 0.02” |
| E8 | T1 | T1 vs C | O4 | full sample |  | vs_benchmark |  | Table 1 | In LLMs as stand-alone forecasting tools, GPT-3.5 versus Researcher cohort on Correlation of aggregated forecasts. | p. 3 ✓ “and the correlation between the observed effects and aggregated response was 0.07, compared to 0.87 observed for the aggregated responses from the researcher cohort” |
| E9 | T1 | T2 vs C | O3 | full sample |  | vs_benchmark |  | Table 1 | In LLMs as stand-alone forecasting tools, GPT-4 versus Researcher cohort on Average squared error of aggregated forecasts. | p. 5 ✓ “aggregated response that used the average predictions from GPT-4 across the 50 repetitions had an average squared error of 0.03” |
| E10 | T1 | T2 vs C | O4 | full sample |  | vs_benchmark |  | Table 1 | In LLMs as stand-alone forecasting tools, GPT-4 versus Researcher cohort on Correlation of aggregated forecasts. | p. 5 ✓ “the correlation between the observed effects and an aggregated response that used the average predictions from GPT-4 prediction was 0.89” |
| E11 | T2 | T3 vs C2 | O1 | full sample |  | pre_vs_post |  | Table 1, Figure 3 | In Human/AI collaborative forecasting, ChatGPT setting (revised) versus ChatGPT setting (initial) on Average squared errors of individual forecasts. | p. 5 ✓ “In the ChatGPT setting, the participants’ average squared forecasting error decreased after revisions (median 0.27 for the initial vs 0.23 for the revised forecasts).” |
| E12 | T2 | T3 vs C2 | O2 | full sample |  | pre_vs_post |  | Table 1, Figure 3 | In Human/AI collaborative forecasting, ChatGPT setting (revised) versus ChatGPT setting (initial) on Correlations with observed effects of individual forecasts. | p. 5 ✓ “Furthermore, in the ChatGPT setting, the participants’ correlations between forecasted and observed effects increased after revisions (mean 0.43 for initial vs 0.48 for revised forecasts)” |
| E13 | T2 | T3 vs C4 | O1 | full sample |  | ai_vs_no_ai |  | Table 1, Figure 3 | In Human/AI collaborative forecasting, ChatGPT setting (revised) versus Internet setting (revised) on Average squared errors of individual forecasts. | p. 5 ✓ “Comparing across the settings, we find suggestive evidence that revised forecasts from the ChatGPT setting had smaller average squared errors than the revised forecasts from the Internet setting” |
| E14 | T2 | T3 vs C4 | O2 | full sample |  | ai_vs_no_ai |  | Table 1, Figure 3 | In Human/AI collaborative forecasting, ChatGPT setting (revised) versus Internet setting (revised) on Correlations with observed effects of individual forecasts. | p. 5 ✓ “Similarly, we find suggestive evidence that the revised forecasts from the ChatGPT setting had higher correlations with observed effects, compared to the revised forecasts from the Internet setting” |
| E15 | T2 | T3 vs C4 | O5 | full sample |  | ai_vs_no_ai |  | Figure 3 | In Human/AI collaborative forecasting, ChatGPT setting (revised) versus Internet setting (revised) on Change of accuracies from initial to revised forecasts (average squared errors). | p. 6 ✓ “differ significantly between the settings (rank sum tests on reduction of error: W = 5432, p = 0.11” |
| E16 | T2 | T3 vs C4 | O6 | full sample |  | ai_vs_no_ai |  | Figure 3 | In Human/AI collaborative forecasting, ChatGPT setting (revised) versus Internet setting (revised) on Change of accuracies from initial to revised forecasts (correlations). | p. 6 ✓ “t-tests for increases in correlation: t207.37= 0.35, p = 0.72; note that these tests were not pre-registered” |

## b. The exhibits as printed

### Table 1 (p. 4) — Table 1. Average squared errors and correlations with observed outcomes for (a) individual forecasts, and (b) aggregated forecasts.

Cells found on the page: 60/60 (table_cells).

**Panel (a) individual forecasts average squared errors correlations with observed effects**

**(a) individual forecasts average squared errors correlations with observed effects**
|  | min | max | median | mean | min | max | median | mean |
|---|---|---|---|---|---|---|---|---|
| researcher cohort (n = 119) | 0.02 | 3.33 | 0.09 | 0.22 | -0.24 | 0.95 | 0.67 | 0.61 |
| GPT-3.5 (43 valid runs) | 0.08 | 0.71 | 0.19 | 0.22 | -0.36 | 0.45 | 0.02 | 0.03 |
| GPT-4 (50 runs) | 0.03 | 0.39 | 0.09 | 0.11 | 0.45 | 0.91 | 0.79 | 0.75 |
| hybrid setting— GPT, initial ( n = 107) | 0.05 | 4.11 | 0.27 | 0.42 | -0.29 | 0.92 | 0.49 | 0.43 |
| hybrid setting— GPT, revised ( n = 107) | 0.03 | 4.88 | 0.23 | 0.35 | -0.3 | 0.95 | 0.59 | 0.48 |
| hybrid setting— Internet, initial ( n = 116) | 0.06 | 5.79 | 0.3 | 0.57 | -0.48 | 0.91 | 0.31 | 0.34 |
| hybrid setting— Internet, revised ( n = 116) | 0.08 | 4.92 | 0.28 | 0.48 | -0.58 | 0.92 | 0.41 | 0.37 |

**Panel (b) aggregated forecasts average squared error correlation with observed effects**

**(b) aggregated forecasts average squared error correlation with observed effects**
|  | estimate | 95% CI | estimate | 95% CI |
|---|---|---|---|---|
| researcher cohort | 0.02 | 0.01 .. 0.04 | 0.87 | 0.71 .. 0.94 |
| GPT-3.5 | 0.1 | 0.06 .. 0.15 | 0.07 | -0.35 .. 0.46 |
| GPT-4 | 0.03 | 0.01 .. 0.04 | 0.89 | 0.76 .. 0.95 |
| hybrid setting— GPT, initial | 0.13 | 0.09 .. 0.16 | 0.92 | 0.82 .. 0.96 |
| hybrid setting— GPT, revised | 0.08 | 0.06 .. 0.11 | 0.92 | 0.82 .. 0.96 |
| hybrid setting— Internet, initial | 0.17 | 0.12 .. 0.22 | 0.84 | 0.65 .. 0.93 |
| hybrid setting— Internet, revised | 0.13 | 0.09 .. 0.17 | 0.84 | 0.67 .. 0.93 |

### Figure 1 (p. 4) — Figure 1. Performance of responses of GPT-3.5 and GPT-4. The LLMs responded to a prompt asking for predictions of the effect sizes in the anger expression study (Tierney W, unpublished data). Forecasts from a cohort of researchers (see (Tierney W, unpublished data)) are shown for comparison. (a) Distributions of individual average squared errors. Forecasts from the researcher cohort and GPT-4 display a similar forecasting error, with GPT-4 avoiding very large forecasting errors sometimes made by human forecasters. Errors for the responses by GPT-3.5 tend to be larger. ( b) Distribution of correlations between individual forecast and observed effect size. Correlations between forecasted and observed effects are typically positive for the researcher cohort, and always positive for GPT-4. For GPT-3.5, the correlations centre around 0.

Distributions of individual average squared errors and correlations for GPT-3.5, GPT-4, and the researcher sample.

| label | value |
|---|---|
| Density | 1.0 |
| Density | 0.8 |
| Density | 0.6 |
| Density | 0.4 |
| Density | 0.2 |
| Density | 0.0 |
| Average error (log-transformed) | -4 |
| Average error (log-transformed) | -3 |
| Average error (log-transformed) | -2 |
| Average error (log-transformed) | -1 |
| Average error (log-transformed) | 0 |
| Average error (log-transformed) | 1 |
| Average error (log-transformed) | 2 |
| Density | 5 |
| Density | 4 |
| Density | 3 |
| Density | 2 |
| Density | 1 |
| Density | 0 |
| Correlation coefficient | -0.5 |
| Correlation coefficient | 0.0 |
| Correlation coefficient | 0.5 |
| Correlation coefficient | 1.0 |

Numbers found on the page: 23/23.

### Figure 2 (p. 6) — Figure 2. Accuracy of the initial responses of participants from a university subject pool. ( a) Distributions of individual average squared errors. ( b) Distribution of correlations between individual forecast and observed effect size. For both metrics, the forecasts from the student cohort tend to be less accurate compared to the forecasts from the researcher cohort. The distribution of correlation coefficients for the student cohort appears to show two peaks, one near 0, and one near the peak observed for the researcher cohort.

Distributions of individual average squared errors and correlations for the student sample versus the researcher sample.

| label | value |
|---|---|
| Density | 0.8 |
| Density | 0.6 |
| Density | 0.4 |
| Density | 0.2 |
| Density | 0.0 |
| Average error (log-transformed) | -4 |
| Average error (log-transformed) | -3 |
| Average error (log-transformed) | -2 |
| Average error (log-transformed) | -1 |
| Average error (log-transformed) | 0 |
| Average error (log-transformed) | 1 |
| Average error (log-transformed) | 2 |
| Density | 2.5 |
| Density | 2.0 |
| Density | 1.5 |
| Density | 1.0 |
| Density | 0.5 |
| Density | 0.0 |
| Correlation coefficient | -0.5 |
| Correlation coefficient | 0.0 |
| Correlation coefficient | 0.5 |
| Correlation coefficient | 1.0 |

Numbers found on the page: 22/22.

### Figure 3 (p. 6) — Figure 3. Change of accuracies from initial to revised forecasts. In the ChatGPT setting, revised forecasts are more accurate than initial forecasts, both in terms of smaller average squared errors ( a) and higher correlations between forecasted and observed effects ( b) Changes in accuracy in the Internet setting are not statistically different from 0. Revised forecasts from the GPT setting are more accurate compared to revised forecasts from the Internet setting. * denotes p < 0.05, ** denotes p < 0.005.

Change in average errors and correlations between initial and revised forecasts for ChatGPT and Internet settings.

| label | value |
|---|---|
| Average squared errors, log-transformed | 2 |
| Average squared errors, log-transformed | 1 |
| Average squared errors, log-transformed | 0 |
| Average squared errors, log-transformed | -1 |
| Average squared errors, log-transformed | -2 |
| Average squared errors, log-transformed | -3 |
| Correlation coefficients | -0.5 |
| Correlation coefficients | 0.0 |
| Correlation coefficients | 0.5 |
| Correlation coefficients | 1.0 |
| Annotation | p = 0.0046 ** |
| Annotation | p = 0.006 * |
| Annotation | p = 0.017 * |
| Annotation | p = 0.026 * |
| Annotation | p = 0.14 |
| Annotation | p = 0.67 |

Numbers found on the page: 16/16.

### Numbers stated in the text

- p. 2 ✓ “We used 24 effect sizes from a recent crowdsourced study (Tierney W, unpublished data) investigating reactions to female and male professionals who express anger in a professional environment.” — number of effect sizes used
- p. 2 ✓ “Using a many-design approach, independent teams of researchers created 27 experimental designs manipulating both emotional expression (anger or no-anger) and the gender of the target (female or male).” — number of experimental designs
- p. 2 ✓ “A large number of participants ( n = 7 665, both female and male) from 23 countries were recruited into the experiment.” — participant sample size and number of countries
- p. 2 ✓ “Each participant was randomized into a single between-subjects condition and then evaluated the target person on numeric scales along six characteristics (competence, warmth, being ‘out-of-control’, dominance, assertiveness and accorded status).” — number of characteristics evaluated
- p. 2 ✓ “The anger expression study contains a forecasting component, where effect size forecasts were elicited from a cohort of researchers ( n = 119) through an incentivized survey (see Supplement 17 in (Tierney W, unpublished data); electronic supplementary material; and §4 for further detail).” — researcher cohort sample size
- p. 3 ✓ “This cohort was able to anticipate the replication results, in that forecasted and observed effect sizes were statistically significantly positively correlated (r = 0.87).” — correlation between forecasted and observed effect sizes for researchers
- p. 3 ✓ “In brief, for study 1, we generated ensembles of 50 effect size forecasts with GPT-3.5 (model gpt-3.5-turbo-0613) and GPT-4 (model gpt-4-0613) under default parameter settings as stand-alone tools.” — number of forecasts generated by LLMs
- p. 3 ✓ “For several calls the model returned, for instance, 25 rather than 24 values.” — incorrect number of values returned by model
- p. 3 ✓ “Of the 50 sampled responses, we excluded seven from further analysis, which either did not consist of 24 values or were not between the bounds of effect sizes of Cohen’s d = ± 3 as used for the human cohorts.” — number of excluded GPT-3.5 responses and bounds
- p. 3 ✓ “For the 43 included responses from GPT-3.5, there was variation in the returned values, with the standard deviations for predictions for an effect falling in the range between 0.26 and 0.45 (see the electronic supplementary material, table ST2).” — standard deviations for GPT-3.5 predictions
- p. 3 ✓ “The average squared errors of the individual forecasts had a median of 0.19 (see table 1 and figure 1a); the correlations between returned values and observed effect sizes fell in the range between -0.36 and 0.45, and clustered around 0 (see table 1 and figure 1b).” — median average squared error and correlations for GPT-3.5 individual forecasts
- p. 3 ✓ “Furthermore, an aggregated response that used the average predictions from GPT-3.5 across the 43 valid responses had an average squared error of 0.1, compared to 0.02 for the aggregated response of forecasts from the researchers cohort; and the correlation between the observed effects and aggregated response was 0.07, compared to 0.87 observed for the aggregated responses from the researcher cohort (see table 1 for further details, including 95% confidence intervals (CIs)).” — aggregated response errors and correlations for GPT-3.5 vs researcher cohort
- p. 3 ✓ “As observed for GPT-3.5, there was variation in the returned values, with standard deviations for the individual effect size predictions ranging from 0.13 to 0.64.” — standard deviations for GPT-4 predictions
- p. 5 ✓ “In stark contrast to GPT-3.5, correlations between returned values and observed effects were always positive for GPT-4 and centred around 0.75–0.85 (see table 1 and figure 1 b).” — correlation range for GPT-4 forecasts
- p. 5 ✓ “They were statistically significantly larger when compared to GPT-3.5 (two-sample t-test, p < 0.001; for details see §4 and the electronic supplementary material, table ST5).” — p-value comparing GPT-4 and GPT-3.5 correlation coefficients
- p. 5 ✓ “Moreover, an aggregated response that used the average predictions from GPT-4 across the 50 repetitions had an average squared error of 0.03, and the correlation between the observed effects and an aggregated response that used the average predictions from GPT-4 prediction was 0.89 (see table 1 ).” — aggregated error and correlation for GPT-4 predictions
- p. 5 ✓ “The human/AI collaborative forecasting experiments were conducted at the University of Auckland from 26 Sep to 18 Oct 2023. In total, we recruited 226 participants.” — total number of participants recruited for study 2
- p. 5 ✓ “Survey data from three participants were excluded, following the preregistered exclusion criteria: in two cases participants accidentally submitted incomplete surveys, and in one case a participant in the Internet setting used AI chatbots.” — number of excluded participants
- p. 5 ✓ “Of the remaining 223 participants, 116 were in the ChatGPT setting, and 107 in the Internet setting.” — participant breakdown by experimental setting
- p. 5 ✓ “Average squared errors were larger (median 0.28 vs 0.09; Wilcoxon rank-sum test, p < 0.001; for details see §4 and the electronic supplementary material, table ST4) and correlations between forecasted and observed effects lower (mean 0.38 vs 0.61; two-sample t-test, p < 0.001; for details see §4 and the electronic supplementary material, table ST5).” — comparison of individual accuracies between student and researcher cohorts
- p. 5 ✓ “The average squared error of the aggregated initial responses is 0.13 in the GPT setting and 0.17 in the Internet setting (see table 1 ).” — aggregated initial response errors for GPT and Internet settings
- p. 5 ✓ “However, despite the relatively low accuracy of the individual initial forecasts, the aggregated responses are highly correlated with the observed outcomes (0.92 for the initial responses in the GPT setting and 0.84 for the initial responses in the Internet setting).” — correlation of aggregated initial responses with outcomes
- p. 5 ✓ “In the ChatGPT setting, the participants’ average squared forecasting error decreased after revisions (median 0.27 for the initial vs 0.23 for the revised forecasts).” — change in median average squared error in ChatGPT setting
- p. 5 ✓ “The decrease is statistically significant (Wilcoxon signed rank test, V = 3670, p = 0.0046).” — statistical significance of the error decrease in ChatGPT setting
- p. 5 ✓ “In the Internet setting, the participants’ average squared forecasting error also decreased after revisions (median 0.30 for the initial vs 0.28 for the revised forecasts) but the decrease is not statistically significant ( V = 2596, p = 0.67).” — change in median average squared error in Internet setting
- p. 5 ✓ “Furthermore, in the ChatGPT setting, the participants’ correlations between forecasted and observed effects increased after revisions (mean 0.43 for initial vs 0.48 for revised forecasts), with suggestive evidence for the increase ( t115 = −2.43, p = 0.017).” — change in mean correlations in ChatGPT setting
- p. 5 ✓ “In the Internet setting, the participants’ correlations between forecasted and observed effects increased after revisions (mean 0.34 for initial vs 0.37 for revised forecasts) but again the increase is not statistically significant (t106 = −1.50, p = 0.14).” — change in mean correlations in Internet setting
- p. 5 ✓ “Comparing across the settings, we find suggestive evidence that revised forecasts from the ChatGPT setting had smaller average squared errors than the revised forecasts from the Internet setting ( W = 4874, p = 0.006).” — comparison of revised forecast errors between settings
- p. 5 ✓ “Similarly, we find suggestive evidence that the revised forecasts from the ChatGPT setting had higher correlations with observed effects, compared to the revised forecasts from the Internet setting (t219.27= 2.24, p = 0.026).” — comparison of revised forecast correlations between settings
- p. 6 ✓ “However, there is suggestive evidence of effects for forecaster gender (estimate: 0.12, p = 0.017 for female vs male forecasters) and political orientation (estimate: − 0.048, p = 0.005 with increasing conservative views on a seven-point scale) on the correlation between initial forecasts and observed outcomes.” — effect of forecaster gender and political orientation on correlation
- p. 9 ✓ “Participants had 25 min to read the instructions and complete their initial predictions.” — time allowed for initial predictions
- p. 9 ✓ “They had an additional 25 min to complete this task, and faced no constraints in how they queried the language model.” — time allowed for revised predictions
- p. 9 ✓ “Participants received a fixed payment of NZD 20 for participating in the experiment; one in four participants was randomly selected to receive a bonus of up to NZD 25 that was calculated as NZD max(0.25-( SqErr * 25)), with SqErr being the average over the squared error of one randomly selected effect from the initial survey and one randomly selected effect from the revised survey.” — participant compensation and performance bonus
- p. 9 ✓ “We set the target sample size to a minimum of 110 participants in each setting, and we stopped recruiting once this number had been reached.” — target sample size per setting

## c. The estimates mapped to the estimands

### E1 — In LLMs as stand-alone forecasting tools, GPT-3.5 versus Researcher cohort on Average squared errors of individual forecasts.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E1 | main | Table 1, panel (a) individual forecasts average squared errors, col mean, row GPT-3.5 (43 valid runs) | Comparison of per-arm means with Wilcoxon rank-sum test | 119 | 0.22 |  | 43 | 0.22 |  |  |  |  |  |  |  |  |  | <0.001 |  |  | p. 4 ✓ “GPT-3.5 (43 valid runs) \| 0.08 \| 0.71 \| 0.19 \| 0.22” | p. 5 ✓ “Thus, for both metrics, the accuracy was lower compared to the forecasts made by researchers with domain expertise (average squared errors: Wilcoxon rank-sum test, p < 0.001” |

*Why E1 is the main estimate:* Primary specification for this comparison, reported in the main table and text.

### E2 — In LLMs as stand-alone forecasting tools, GPT-3.5 versus Researcher cohort on Correlations with observed effects of individual forecasts.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E2 | main | Table 1, panel (a) individual forecasts correlations with observed effects, col mean, row GPT-3.5 (43 valid runs) | Comparison of per-arm means with two-sample t-test | 119 | 0.61 |  | 43 | 0.03 |  |  |  |  |  |  |  |  |  | <0.001 |  |  | p. 4 ✓ “GPT-3.5 (43 valid runs) \| -0.36 \| 0.45 \| 0.02 \| 0.03” | p. 5 ✓ “...correlation coefficients: two-sample t-test, p < 0.001; see also table 1...” |

*Why E2 is the main estimate:* Primary specification for this comparison, reported in the main table and text.

### E3 — In LLMs as stand-alone forecasting tools, GPT-4 versus Researcher cohort on Average squared errors of individual forecasts.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E3 | main | Table 1, panel (a) individual forecasts average squared errors, col mean, row GPT-4 (50 runs) | Comparison of per-arm means with Wilcoxon rank-sum test | 119 | 0.22 |  | 50 | 0.11 |  |  |  |  |  |  |  |  | 0.822 | 0.822 |  |  | p. 4 ✓ “GPT-4 (50 runs) \| 0.03 \| 0.39 \| 0.09 \| 0.11” | p. 5 ✗ “...not statistically significantly different from the forecasts from the researcher cohort (Wilcoxon rank-sum test, p = 0.822; for details see §4 and the electronic supplementary material, table ST4).” |

*Why E3 is the main estimate:* Primary specification for this comparison.

### E4 — In LLMs as stand-alone forecasting tools, GPT-4 versus Researcher cohort on Correlations with observed effects of individual forecasts.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E4 | main | Table 1, panel (a) individual forecasts correlations with observed effects, col mean, row GPT-4 (50 runs) | Comparison of per-arm means | 119 | 0.61 |  | 50 | 0.75 |  |  |  |  |  |  |  |  |  |  |  |  | p. 4 ✓ “GPT-4 (50 runs) \| 0.45 \| 0.91 \| 0.79 \| 0.75” |  |

*Why E4 is the main estimate:* Primary specification for this comparison.

### E5 — In LLMs as stand-alone forecasting tools, GPT-4 versus GPT-3.5 on Average squared errors of individual forecasts.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E5 | main | Table 1, panel (a) individual forecasts average squared errors, col mean, row GPT-4 (50 runs) | Comparison of per-arm means with Wilcoxon rank-sum test | 43 | 0.22 |  | 50 | 0.11 |  |  |  |  |  |  |  |  |  | <0.001 |  |  | p. 4 ✓ “GPT-4 (50 runs) \| 0.03 \| 0.39 \| 0.09 \| 0.11” | p. 4 ✓ “The average squared errors of the individual forecasts... had a median of 0.09, which is smaller compared to the output from GPT-3.5 (Wilcoxon rank-sum test, p < 0.001...” |

*Why E5 is the main estimate:* Primary specification for this comparison.

### E6 — In LLMs as stand-alone forecasting tools, GPT-4 versus GPT-3.5 on Correlations with observed effects of individual forecasts.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E6 | main | Table 1, panel (a) individual forecasts correlations with observed effects, col mean, row GPT-4 (50 runs) | Comparison of per-arm means with two-sample t-test | 43 | 0.03 |  | 50 | 0.75 |  |  |  |  |  |  |  |  |  | <0.001 |  |  | p. 4 ✓ “GPT-4 (50 runs) \| 0.45 \| 0.91 \| 0.79 \| 0.75” | p. 5 ✓ “They were statistically significantly larger when compared to GPT-3.5 (two-sample t-test, p < 0.001...” |

*Why E6 is the main estimate:* Primary specification for this comparison.

### E7 — In LLMs as stand-alone forecasting tools, GPT-3.5 versus Researcher cohort on Average squared error of aggregated forecasts.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E7 | main | Table 1, panel (b) aggregated forecasts average squared error, col estimate, row GPT-3.5 | Comparison of aggregated responses |  | 0.02 |  |  | 0.1 |  |  |  |  |  |  |  |  |  |  |  |  | p. 4 ✓ “GPT-3.5 \| 0.1 \| 0.06 .. 0.15” |  |

*Why E7 is the main estimate:* Primary specification for this aggregated outcome.

### E8 — In LLMs as stand-alone forecasting tools, GPT-3.5 versus Researcher cohort on Correlation of aggregated forecasts.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E8 | main | Table 1, panel (b) aggregated forecasts correlation with observed effects, col estimate, row GPT-3.5 | Comparison of aggregated responses |  | 0.87 |  |  | 0.07 |  |  |  |  |  |  |  |  |  |  |  |  | p. 4 ✓ “GPT-3.5 \| 0.07 \| -0.35 .. 0.46” |  |

*Why E8 is the main estimate:* Primary specification for this aggregated outcome.

### E9 — In LLMs as stand-alone forecasting tools, GPT-4 versus Researcher cohort on Average squared error of aggregated forecasts.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E9 | main | Table 1, panel (b) aggregated forecasts average squared error, col estimate, row GPT-4 | Comparison of aggregated responses |  | 0.02 |  |  | 0.03 |  |  |  |  |  |  |  |  |  |  |  |  | p. 4 ✓ “GPT-4 \| 0.03 \| 0.01 .. 0.04” |  |

*Why E9 is the main estimate:* Primary specification for this aggregated outcome.

### E10 — In LLMs as stand-alone forecasting tools, GPT-4 versus Researcher cohort on Correlation of aggregated forecasts.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E10 | main | Table 1, panel (b) aggregated forecasts correlation with observed effects, col estimate, row GPT-4 | Comparison of aggregated responses |  | 0.87 |  |  | 0.89 |  |  |  |  |  |  |  |  |  |  |  |  | p. 4 ✓ “GPT-4 \| 0.89 \| 0.76 .. 0.95” |  |

*Why E10 is the main estimate:* Primary specification for this aggregated outcome.

### E11 — In Human/AI collaborative forecasting, ChatGPT setting (revised) versus ChatGPT setting (initial) on Average squared errors of individual forecasts.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E11 | main | Table 1, panel (a) individual forecasts average squared errors, col mean, row hybrid setting— GPT, revised ( n = 107) | Comparison of per-arm means with Wilcoxon signed rank test | 107 | 0.42 |  | 107 | 0.35 |  |  |  |  |  |  |  |  | 0.0046 | 0.0046 | V = 3670 |  | p. 4 ✓ “hybrid setting— GPT, revised ( n = 107) \| 0.03 \| 4.88 \| 0.23 \| 0.35” | p. 5 ✓ “The decrease is statistically significant (Wilcoxon signed rank test, V = 3670, p = 0.0046).” |

*Why E11 is the main estimate:* Primary specification for within-participant changes.

### E12 — In Human/AI collaborative forecasting, ChatGPT setting (revised) versus ChatGPT setting (initial) on Correlations with observed effects of individual forecasts.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E12 | main | Table 1, panel (a) individual forecasts correlations with observed effects, col mean, row hybrid setting— GPT, revised ( n = 107) | Comparison of per-arm means with paired t-test | 107 | 0.43 |  | 107 | 0.48 |  |  |  |  |  |  |  |  | 0.017 | 0.017 | t115 = −2.43 |  | p. 4 ✓ “hybrid setting— GPT, revised ( n = 107) \| -0.3 \| 0.95 \| 0.59 \| 0.48” | p. 5 ✓ “Furthermore, in the ChatGPT setting, the participants’ correlations between forecasted and observed effects increased after revisions (mean 0.43 for initial vs 0.48 for revised forecasts), with suggestive evidence for the increase ( t115 = −2.43, p = 0.017).” |

*Why E12 is the main estimate:* Primary specification for within-participant changes.

### E13 — In Human/AI collaborative forecasting, ChatGPT setting (revised) versus Internet setting (revised) on Average squared errors of individual forecasts.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E13 | main | Table 1, panel (a) individual forecasts average squared errors, col mean, row hybrid setting— GPT, revised ( n = 107) | Comparison of per-arm means with rank sum test | 116 | 0.48 |  | 107 | 0.35 |  |  |  |  |  |  |  |  | 0.006 | 0.006 | W = 4874 |  | p. 4 ✓ “hybrid setting— GPT, revised ( n = 107) \| 0.03 \| 4.88 \| 0.23 \| 0.35” | p. 5 ✓ “Comparing across the settings, we find suggestive evidence that revised forecasts from the ChatGPT setting had smaller average squared errors than the revised forecasts from the Internet setting ( W = 4874, p = 0.006).” |

*Why E13 is the main estimate:* Primary specification comparing across settings.

### E14 — In Human/AI collaborative forecasting, ChatGPT setting (revised) versus Internet setting (revised) on Correlations with observed effects of individual forecasts.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E14 | main | Table 1, panel (a) individual forecasts correlations with observed effects, col mean, row hybrid setting— GPT, revised ( n = 107) | Comparison of per-arm means with t-test | 116 | 0.37 |  | 107 | 0.48 |  |  |  |  |  |  |  |  | 0.026 | 0.026 | t219.27= 2.24 |  | p. 4 ✓ “hybrid setting— GPT, revised ( n = 107) \| -0.3 \| 0.95 \| 0.59 \| 0.48” | p. 5 ✓ “Similarly, we find suggestive evidence that the revised forecasts from the ChatGPT setting had higher correlations with observed effects, compared to the revised forecasts from the Internet setting (t219.27= 2.24, p = 0.026).” |

*Why E14 is the main estimate:* Primary specification comparing across settings.

### E15 — In Human/AI collaborative forecasting, ChatGPT setting (revised) versus Internet setting (revised) on Change of accuracies from initial to revised forecasts (average squared errors).

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E15 | main | text | Rank sum test on reduction of error (difference in differences) |  |  |  |  |  |  |  |  |  |  |  |  |  | 0.11 | 0.11 | W = 5432 |  | p. 6 ✓ “differ significantly between the settings (rank sum tests on reduction of error: W = 5432, p = 0.11” |  |

*Why E15 is the main estimate:* Primary difference-in-differences test reported in the text.

### E16 — In Human/AI collaborative forecasting, ChatGPT setting (revised) versus Internet setting (revised) on Change of accuracies from initial to revised forecasts (correlations).

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E16 | main | text | t-test for increases in correlation (difference in differences) |  |  |  |  |  |  |  |  |  |  |  |  |  | 0.72 | 0.72 | t207.37= 0.35 |  | p. 6 ✓ “t-tests for increases in correlation: t207.37= 0.35, p = 0.72” |  |

*Why E16 is the main estimate:* Primary difference-in-differences test reported in the text.

### Effect estimates in the exhibits that belong to no estimand

- Table 1, Row hybrid setting— Internet, revised ( n = 116) vs hybrid setting— Internet, initial ( n = 116): Internet setting (revised) versus Internet setting (initial) on Average squared errors of individual forecasts
- text, page 6, effects for forecaster gender and political orientation: Effect of forecaster gender and political orientation on the correlation between initial forecasts and observed outcomes

## d. Study, task and arm variables

| field | value |
|---|---|
| scale | "micro" (p. 2 ✓) |
| research_design | "lab_rct" (p. 3 ✓) |
| identification_strategy | "random_assignment" (p. 3 ✓) |
| experimental_design | "within_person" (p. 9 ✓) |
| unit_of_analysis | "individual" (p. 9 ✓) |
| data_source | ["experimental_data"] (p. 5 ✓) |
| period_start_year | 2023 (p. 5 ✓) |
| period_start_month | 9 |
| period_end_year | 2023 (p. 5 ✓) |
| period_end_month | 10 |
| sample_size | 223 (p. 5 ✓) |
| preregistered | "yes" (p. 3 ✓) |
| preregistration_id | "osf.io/g5zcx" (p. 9 ✓) |
| also_reported_in | null |
| incentivized | "yes" (p. 9 ✓) |
| focus_topic | "other" [proposed: predicting research outcomes] (p. 2 ✓) |
| focus_topic_secondary | ["substitute_complement"] (p. 3 ✓) |
| focus_dimension | ["supply"] (p. 2 ✓) |
| study_notes | "Study 1 compares LLMs to an expert baseline. Study 2 is a lab RCT predicting the same outcomes." |

### Task T1

| field | value |
|---|---|
| task_id | "T1" |
| task_name | "LLMs as stand-alone forecasting tools" |
| task_label | "evaluating_classifying" (p. 7 ✓) |
| soc_major_group | "19" (p. 7 ✓) |
| task_structure | "closed" (p. 2 ✓) |
| task_embodiment | "remote" (p. 8 ✓) |
| task_notes | "AI models compared against human researchers." |

**Arm C**

| field | value |
|---|---|
| arm_id | "C" |
| arm_label | "Researcher cohort" |
| is_baseline | true |
| control_type | "expert_benchmark" (p. 4 ✓) |
| sample_population | "cohort of researchers" (p. 2 ✓) |
| sample_population_type | "professionals_in_domain" (p. 2 ✓) |
| sample_expertise | "expert" (p. 3 ✓) |
| sample_representativeness | "non_representative_sample" (p. 2 ✓) |
| countries | ["online, unspecified"] (p. 2 ✓) |
| n_arm | 119 (p. 4 ✓) |
| arm_description | "Forecasts from a cohort of researchers" (p. 4 ✓) |
| arm_notes | null |
| ai_model | null |
| ai_role | "none" (p. 2 ✓) |
| ai_use_required | null |
| is_agentic | null |
| ai_measure | null |

**Arm T1**

| field | value |
|---|---|
| arm_id | "T1" |
| arm_label | "GPT-3.5" |
| is_baseline | false |
| control_type | null (p. 3 ✓) |
| sample_population | "GPT-3.5" (p. 3 ✓) |
| sample_population_type | "ai_alone" (p. 3 ✓) |
| sample_expertise | "not_applicable" (p. 3 ✓) |
| sample_representativeness | "non_representative_sample" (p. 3 ✓) |
| countries | ["online, unspecified"] (p. 3 ✓) |
| n_arm | 43 (p. 4 ✓) |
| arm_description | "GPT-3.5 (model gpt-3.5-turbo-0613) as stand-alone tools" (p. 3 ✓) |
| arm_notes | null |
| ai_model | "gpt-3.5-turbo-0613" (p. 3 ✓) |
| ai_role | "ai_only" (p. 3 ✓) |
| ai_use_required | "required" (p. 3 ✓) |
| is_agentic | false (p. 3 ✓) |
| ai_measure | "experimental_access" (p. 3 ✓) |

**Arm T2**

| field | value |
|---|---|
| arm_id | "T2" |
| arm_label | "GPT-4" |
| is_baseline | false |
| control_type | null (p. 3 ✓) |
| sample_population | "GPT-4" (p. 3 ✓) |
| sample_population_type | "ai_alone" (p. 3 ✓) |
| sample_expertise | "not_applicable" (p. 3 ✓) |
| sample_representativeness | "non_representative_sample" (p. 3 ✓) |
| countries | ["online, unspecified"] (p. 3 ✓) |
| n_arm | 50 (p. 4 ✓) |
| arm_description | "GPT-4 (model gpt-4-0613) under default parameter settings as stand-alone tools" (p. 3 ✓) |
| arm_notes | null |
| ai_model | "gpt-4-0613" (p. 3 ✓) |
| ai_role | "ai_only" (p. 3 ✓) |
| ai_use_required | "required" (p. 3 ✓) |
| is_agentic | false (p. 3 ✓) |
| ai_measure | "experimental_access" (p. 3 ✓) |

### Task T2

| field | value |
|---|---|
| task_id | "T2" |
| task_name | "Human/AI collaborative forecasting" |
| task_label | "evaluating_classifying" (p. 9 ✓) |
| soc_major_group | "19" (p. 9 ✓) |
| task_structure | "closed" (p. 4 ✓) |
| task_embodiment | "remote" (p. 9 ✓) |
| task_notes | "Initial unaided predictions compared to revised predictions." |

**Arm C2**

| field | value |
|---|---|
| arm_id | "C2" |
| arm_label | "ChatGPT setting (initial)" |
| is_baseline | true |
| control_type | "no_ai_prior" (p. 3 ✓) |
| sample_population | "participants from a university subject pool" (p. 3 ✓) |
| sample_population_type | "students" (p. 9 ✓) |
| sample_expertise | "novice" (p. 7 ✓) |
| sample_representativeness | "non_representative_sample" (p. 3 ✓) |
| countries | ["New Zealand"] (p. 5 ✓) |
| n_arm | 116 (p. 5 ✓) |
| arm_description | "initial unaided set of forecasts" (p. 3 ✓) |
| arm_notes | null |
| ai_model | null |
| ai_role | "none" (p. 3 ✓) |
| ai_use_required | null |
| is_agentic | null |
| ai_measure | null |

**Arm T3**

| field | value |
|---|---|
| arm_id | "T3" |
| arm_label | "ChatGPT setting (revised)" |
| is_baseline | false |
| control_type | null (p. 3 ✓) |
| sample_population | "participants from a university subject pool" (p. 3 ✓) |
| sample_population_type | "students" (p. 9 ✓) |
| sample_expertise | "novice" (p. 7 ✓) |
| sample_representativeness | "non_representative_sample" (p. 3 ✓) |
| countries | ["New Zealand"] (p. 5 ✓) |
| n_arm | 116 (p. 5 ✓) |
| arm_description | "access to a GPT-4 powered chatbot and allowed to revise their estimates" (p. 3 ✓) |
| arm_notes | null |
| ai_model | "GPT-4" (p. 3 ✓) |
| ai_role | "open_ended_assistance" (p. 9 ✓) |
| ai_use_required | "optional" (p. 9 ✓) |
| is_agentic | false (p. 3 ✓) |
| ai_measure | "experimental_access" (p. 3 ✓) |

**Arm C3**

| field | value |
|---|---|
| arm_id | "C3" |
| arm_label | "Internet setting (initial)" |
| is_baseline | true |
| control_type | "no_ai_prior" (p. 3 ✓) |
| sample_population | "participants from a university subject pool" (p. 3 ✓) |
| sample_population_type | "students" (p. 9 ✓) |
| sample_expertise | "novice" (p. 7 ✓) |
| sample_representativeness | "non_representative_sample" (p. 3 ✓) |
| countries | ["New Zealand"] (p. 5 ✓) |
| n_arm | 107 (p. 5 ✓) |
| arm_description | "initial unaided set of forecasts" (p. 3 ✓) |
| arm_notes | null |
| ai_model | null |
| ai_role | "none" (p. 3 ✓) |
| ai_use_required | null |
| is_agentic | null |
| ai_measure | null |

**Arm C4**

| field | value |
|---|---|
| arm_id | "C4" |
| arm_label | "Internet setting (revised)" |
| is_baseline | true |
| control_type | "placebo_tool" (p. 3 ✓) |
| sample_population | "participants from a university subject pool" (p. 3 ✓) |
| sample_population_type | "students" (p. 9 ✓) |
| sample_expertise | "novice" (p. 7 ✓) |
| sample_representativeness | "non_representative_sample" (p. 3 ✓) |
| countries | ["New Zealand"] (p. 5 ✓) |
| n_arm | 107 (p. 5 ✓) |
| arm_description | "revise their estimates with the help of information through Internet searches" (p. 3 ✓) |
| arm_notes | null |
| ai_model | null |
| ai_role | "none" (p. 3 ✓) |
| ai_use_required | null |
| is_agentic | null |
| ai_measure | null |

## The assembled record and its checks

2 task(s), 7 arm(s), 28 result row(s) (12 reference-arm rows, 28 marked main). Quotes found: 148/150.

### Result rows

| task | arm | vs | measure | subgroup | horizon | role | main | n | mean | sd | effect | se | p | source |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| T1 | C |  | Average squared errors of individual forecasts | full sample |  | reference | ✓ | 119 | 0.22 |  |  |  |  | Table 1, panel (a) individual forecasts average squared errors, col mean, row GPT-3.5 (43 valid runs) |
| T1 | T1 | C | Average squared errors of individual forecasts | full sample |  | main | ✓ | 43 | 0.22 |  |  |  | <0.001 | Table 1, panel (a) individual forecasts average squared errors, col mean, row GPT-3.5 (43 valid runs) |
| T1 | C |  | Correlations with observed effects of individual forecasts | full sample |  | reference | ✓ | 119 | 0.61 |  |  |  |  | Table 1, panel (a) individual forecasts correlations with observed effects, col mean, row GPT-3.5 (43 valid runs) |
| T1 | T1 | C | Correlations with observed effects of individual forecasts | full sample |  | main | ✓ | 43 | 0.03 |  |  |  | <0.001 | Table 1, panel (a) individual forecasts correlations with observed effects, col mean, row GPT-3.5 (43 valid runs) |
| T1 | T2 | C | Average squared errors of individual forecasts | full sample |  | main | ✓ | 50 | 0.11 |  |  |  | 0.822 | Table 1, panel (a) individual forecasts average squared errors, col mean, row GPT-4 (50 runs) |
| T1 | T2 | C | Correlations with observed effects of individual forecasts | full sample |  | main | ✓ | 50 | 0.75 |  |  |  |  | Table 1, panel (a) individual forecasts correlations with observed effects, col mean, row GPT-4 (50 runs) |
| T1 | T1 |  | Average squared errors of individual forecasts | full sample |  | reference | ✓ | 43 | 0.22 |  |  |  |  | Table 1, panel (a) individual forecasts average squared errors, col mean, row GPT-4 (50 runs) |
| T1 | T2 | T1 | Average squared errors of individual forecasts | full sample |  | main | ✓ | 50 | 0.11 |  |  |  | <0.001 | Table 1, panel (a) individual forecasts average squared errors, col mean, row GPT-4 (50 runs) |
| T1 | T1 |  | Correlations with observed effects of individual forecasts | full sample |  | reference | ✓ | 43 | 0.03 |  |  |  |  | Table 1, panel (a) individual forecasts correlations with observed effects, col mean, row GPT-4 (50 runs) |
| T1 | T2 | T1 | Correlations with observed effects of individual forecasts | full sample |  | main | ✓ | 50 | 0.75 |  |  |  | <0.001 | Table 1, panel (a) individual forecasts correlations with observed effects, col mean, row GPT-4 (50 runs) |
| T1 | C |  | Average squared error of aggregated forecasts | full sample |  | reference | ✓ |  | 0.02 |  |  |  |  | Table 1, panel (b) aggregated forecasts average squared error, col estimate, row GPT-3.5 |
| T1 | T1 | C | Average squared error of aggregated forecasts | full sample |  | main | ✓ |  | 0.1 |  |  |  |  | Table 1, panel (b) aggregated forecasts average squared error, col estimate, row GPT-3.5 |
| T1 | C |  | Correlation of aggregated forecasts | full sample |  | reference | ✓ |  | 0.87 |  |  |  |  | Table 1, panel (b) aggregated forecasts correlation with observed effects, col estimate, row GPT-3.5 |
| T1 | T1 | C | Correlation of aggregated forecasts | full sample |  | main | ✓ |  | 0.07 |  |  |  |  | Table 1, panel (b) aggregated forecasts correlation with observed effects, col estimate, row GPT-3.5 |
| T1 | T2 | C | Average squared error of aggregated forecasts | full sample |  | main | ✓ |  | 0.03 |  |  |  |  | Table 1, panel (b) aggregated forecasts average squared error, col estimate, row GPT-4 |
| T1 | T2 | C | Correlation of aggregated forecasts | full sample |  | main | ✓ |  | 0.89 |  |  |  |  | Table 1, panel (b) aggregated forecasts correlation with observed effects, col estimate, row GPT-4 |
| T2 | C2 |  | Average squared errors of individual forecasts | full sample |  | reference | ✓ | 107 | 0.42 |  |  |  |  | Table 1, panel (a) individual forecasts average squared errors, col mean, row hybrid setting— GPT, revised ( n = 107) |
| T2 | T3 | C2 | Average squared errors of individual forecasts | full sample |  | main | ✓ | 107 | 0.35 |  |  |  | 0.0046 | Table 1, panel (a) individual forecasts average squared errors, col mean, row hybrid setting— GPT, revised ( n = 107) |
| T2 | C2 |  | Correlations with observed effects of individual forecasts | full sample |  | reference | ✓ | 107 | 0.43 |  |  |  |  | Table 1, panel (a) individual forecasts correlations with observed effects, col mean, row hybrid setting— GPT, revised ( n = 107) |
| T2 | T3 | C2 | Correlations with observed effects of individual forecasts | full sample |  | main | ✓ | 107 | 0.48 |  |  |  | 0.017 | Table 1, panel (a) individual forecasts correlations with observed effects, col mean, row hybrid setting— GPT, revised ( n = 107) |
| T2 | C4 |  | Average squared errors of individual forecasts | full sample |  | reference | ✓ | 116 | 0.48 |  |  |  |  | Table 1, panel (a) individual forecasts average squared errors, col mean, row hybrid setting— GPT, revised ( n = 107) |
| T2 | T3 | C4 | Average squared errors of individual forecasts | full sample |  | main | ✓ | 107 | 0.35 |  |  |  | 0.006 | Table 1, panel (a) individual forecasts average squared errors, col mean, row hybrid setting— GPT, revised ( n = 107) |
| T2 | C4 |  | Correlations with observed effects of individual forecasts | full sample |  | reference | ✓ | 116 | 0.37 |  |  |  |  | Table 1, panel (a) individual forecasts correlations with observed effects, col mean, row hybrid setting— GPT, revised ( n = 107) |
| T2 | T3 | C4 | Correlations with observed effects of individual forecasts | full sample |  | main | ✓ | 107 | 0.48 |  |  |  | 0.026 | Table 1, panel (a) individual forecasts correlations with observed effects, col mean, row hybrid setting— GPT, revised ( n = 107) |
| T2 | C4 |  | Change of accuracies from initial to revised forecasts (average squared errors) | full sample |  | reference | ✓ |  |  |  |  |  |  | text |
| T2 | T3 | C4 | Change of accuracies from initial to revised forecasts (average squared errors) | full sample |  | main | ✓ |  |  |  |  |  | 0.11 | text |
| T2 | C4 |  | Change of accuracies from initial to revised forecasts (correlations) | full sample |  | reference | ✓ |  |  |  |  |  |  | text |
| T2 | T3 | C4 | Change of accuracies from initial to revised forecasts (correlations) | full sample |  | main | ✓ |  |  |  |  |  | 0.72 | text |

### Checks: 7 failing, 41 warnings

- **fail** `tasks[0].results[4].stats` quote_not_found: quote not found in the PDF text (p. 4): "GPT-4 (50 runs) | 0.03 | 0.39 | 0.09 | 0.11 | ...not statistically significantly different from the forecasts from the r"
- **fail** `tasks[0].results[4].effect` quote_not_found: quote not found in the PDF text (p. 4): "GPT-4 (50 runs) | 0.03 | 0.39 | 0.09 | 0.11 | ...not statistically significantly different from the forecasts from the r"
- **fail** `estimates[E1]` duplicate_source_cell: 2 estimates cite the same cell (Table 1, row 1, column 4): E1, E2
- **fail** `estimates[E3]` duplicate_source_cell: 4 estimates cite the same cell (Table 1, row 2, column 4): E3, E4, E5, E6
- **fail** `estimates[E7]` duplicate_source_cell: 2 estimates cite the same cell (Table 1, row 1, column 1): E7, E8
- **fail** `estimates[E9]` duplicate_source_cell: 2 estimates cite the same cell (Table 1, row 2, column 1): E9, E10
- **fail** `estimates[E11]` duplicate_source_cell: 4 estimates cite the same cell (Table 1, row 4, column 4): E11, E12, E13, E14
- **warn** `tasks[1].results[4]` n_exceeds_arm: n 116 exceeds the arm's n_arm 107
- **warn** `tasks[1].results[6]` n_exceeds_arm: n 116 exceeds the arm's n_arm 107
- **warn** `estimates[E2]` number_not_in_source_row: mean_ref = 0.61 is not in the cited row “GPT-3.5 (43 valid runs)” nor its SE row
- **warn** `estimates[E3]` number_not_in_source_row: p_value = 0.822 is not in the cited row “GPT-4 (50 runs)” nor its SE row
- **warn** `estimates[E3]` number_not_in_source_row: mean_ref = 0.22 is not in the cited row “GPT-4 (50 runs)” nor its SE row
- **warn** `estimates[E4]` number_not_in_source_row: mean_ref = 0.61 is not in the cited row “GPT-4 (50 runs)” nor its SE row
- **warn** `estimates[E5]` number_not_in_source_row: mean_ref = 0.22 is not in the cited row “GPT-4 (50 runs)” nor its SE row
- **warn** `estimates[E7]` number_not_in_source_row: mean_ref = 0.02 is not in the cited row “GPT-3.5” nor its SE row
- **warn** `estimates[E8]` number_not_in_source_row: mean_ref = 0.87 is not in the cited row “GPT-3.5” nor its SE row
- **warn** `estimates[E9]` number_not_in_source_row: mean_ref = 0.02 is not in the cited row “GPT-4” nor its SE row
- **warn** `estimates[E10]` number_not_in_source_row: mean_ref = 0.87 is not in the cited row “GPT-4” nor its SE row
- **warn** `estimates[E11]` number_not_in_source_row: p_value = 0.0046 is not in the cited row “hybrid setting— GPT, revised ( n = 107)” nor its SE row
- **warn** `estimates[E11]` number_not_in_source_row: mean_ref = 0.42 is not in the cited row “hybrid setting— GPT, revised ( n = 107)” nor its SE row
- **warn** `estimates[E12]` number_not_in_source_row: p_value = 0.017 is not in the cited row “hybrid setting— GPT, revised ( n = 107)” nor its SE row
- **warn** `estimates[E12]` number_not_in_source_row: mean_ref = 0.43 is not in the cited row “hybrid setting— GPT, revised ( n = 107)” nor its SE row
- **warn** `estimates[E13]` number_not_in_source_row: p_value = 0.006 is not in the cited row “hybrid setting— GPT, revised ( n = 107)” nor its SE row
- **warn** `estimates[E14]` number_not_in_source_row: p_value = 0.026 is not in the cited row “hybrid setting— GPT, revised ( n = 107)” nor its SE row
- **warn** `estimates[E14]` number_not_in_source_row: mean_ref = 0.37 is not in the cited row “hybrid setting— GPT, revised ( n = 107)” nor its SE row
- **warn** `exhibits[Table 1].panels[0].rows[0]` exhibit_row_unreferenced: row “researcher cohort (n = 119)” of Table 1 (a) individual forecasts average squared errors correlations with observed effects carries coefficients but no estimate cites it
- **warn** `exhibits[Table 1].panels[0].rows[3]` exhibit_row_unreferenced: row “hybrid setting— GPT, initial ( n = 107)” of Table 1 (a) individual forecasts average squared errors correlations with observed effects carries coefficients but no estimate cites it
- **info** `exhibits[Table 1].panels[0].rows[5]` exhibit_row_unreferenced: row “hybrid setting— Internet, initial ( n = 116)” of Table 1 (a) individual forecasts average squared errors correlations with observed effects carries coefficients but no estimate cites it
- **info** `exhibits[Table 1].panels[0].rows[6]` exhibit_row_unreferenced: row “hybrid setting— Internet, revised ( n = 116)” of Table 1 (a) individual forecasts average squared errors correlations with observed effects carries coefficients but no estimate cites it
- **warn** `exhibits[Table 1].panels[0].header[1]` exhibit_column_unreferenced: column “min” of Table 1 (a) individual forecasts average squared errors correlations with observed effects is never cited although the panel is in use
- **warn** `exhibits[Table 1].panels[0].header[2]` exhibit_column_unreferenced: column “max” of Table 1 (a) individual forecasts average squared errors correlations with observed effects is never cited although the panel is in use
- **warn** `exhibits[Table 1].panels[0].header[3]` exhibit_column_unreferenced: column “median” of Table 1 (a) individual forecasts average squared errors correlations with observed effects is never cited although the panel is in use
- **warn** `exhibits[Table 1].panels[0].header[5]` exhibit_column_unreferenced: column “min” of Table 1 (a) individual forecasts average squared errors correlations with observed effects is never cited although the panel is in use
- **warn** `exhibits[Table 1].panels[0].header[6]` exhibit_column_unreferenced: column “max” of Table 1 (a) individual forecasts average squared errors correlations with observed effects is never cited although the panel is in use
- **warn** `exhibits[Table 1].panels[0].header[7]` exhibit_column_unreferenced: column “median” of Table 1 (a) individual forecasts average squared errors correlations with observed effects is never cited although the panel is in use
- **warn** `exhibits[Table 1].panels[0].header[8]` exhibit_column_unreferenced: column “mean” of Table 1 (a) individual forecasts average squared errors correlations with observed effects is never cited although the panel is in use
- **warn** `exhibits[Table 1].panels[1].rows[0]` exhibit_row_unreferenced: row “researcher cohort” of Table 1 (b) aggregated forecasts average squared error correlation with observed effects carries coefficients but no estimate cites it
- **warn** `exhibits[Table 1].panels[1].rows[3]` exhibit_row_unreferenced: row “hybrid setting— GPT, initial” of Table 1 (b) aggregated forecasts average squared error correlation with observed effects carries coefficients but no estimate cites it
- **warn** `exhibits[Table 1].panels[1].rows[4]` exhibit_row_unreferenced: row “hybrid setting— GPT, revised” of Table 1 (b) aggregated forecasts average squared error correlation with observed effects carries coefficients but no estimate cites it
- **info** `exhibits[Table 1].panels[1].rows[5]` exhibit_row_unreferenced: row “hybrid setting— Internet, initial” of Table 1 (b) aggregated forecasts average squared error correlation with observed effects carries coefficients but no estimate cites it
- **info** `exhibits[Table 1].panels[1].rows[6]` exhibit_row_unreferenced: row “hybrid setting— Internet, revised” of Table 1 (b) aggregated forecasts average squared error correlation with observed effects carries coefficients but no estimate cites it
- **warn** `exhibits[Table 1].panels[1].header[3]` exhibit_column_unreferenced: column “estimate” of Table 1 (b) aggregated forecasts average squared error correlation with observed effects is never cited although the panel is in use
- **info** `estimands[T2]` grid_gap: task T2: no estimand for T3 vs C2 on O5
- **info** `estimands[T2]` grid_gap: task T2: no estimand for T3 vs C2 on O6
- **info** `estimands[T2]` grid_gap: task T2: no estimand for T3 vs C3 on O5
- **info** `estimands[T2]` grid_gap: task T2: no estimand for T3 vs C3 on O2
- **info** `estimands[T2]` grid_gap: task T2: no estimand for T3 vs C3 on O1
- **info** `estimands[T2]` grid_gap: task T2: no estimand for T3 vs C3 on O6

## Stability across runs (primary vs r2)

- tasks: 2 of 2 aligned (2 in r2); arms 7 of 7; outcomes 6 of 6
- estimands: 16 in both runs, 0 only here, 0 only in r2
- estimates: 16 stable, 0 with a differing field, 0 without a counterpart in r2, 0 extra in r2
- design cells equal: study 12/14, tasks 8/8, arms 56/56
- design cells over 0 runs and the primary: 74 agree, 4 settled by a majority (uncertainty marker), 0 unsettled (for a coder)

Disagreements:

- `study.experimental_design`: 'within_person' by 2 of 3 readings; also across_person (1)
- `study.focus_topic_secondary`: () by 2 of 3 readings; also ('substitute_complement',) (1)
- `tasks[0].arms[1].sample_expertise`: 'not_applicable' by 2 of 3 readings; also not_stated (1)
- `tasks[0].arms[2].sample_expertise`: 'not_applicable' by 2 of 3 readings; also not_stated (1)
