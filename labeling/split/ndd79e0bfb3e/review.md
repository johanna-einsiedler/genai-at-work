# Split extraction, a trial — Althea: The Fact-Checking--Metalearning Tradeoff in AI-Assisted Verification (ndd79e0bfb3e)

Four passes run 2026-12-03 05:35 with gemini-3.1-pro-preview, prompt version db533ee319+884c340cb8; 348,359 input and 194,317 output tokens, about $3.03. ✓ = the quote was found on its page (✗ not found). The abstract was withheld.

## a. What the paper estimates

### Tasks

| id | name | description | sample | quote |
|---|---|---|---|---|
| T1 | AVeriTeC Benchmark Evaluation | Evaluation of Althea and baseline claim verification methods on the AVeriTeC dataset of real-world claims. | AVeriTeC development set claims | p. 9 ✓ “Comparison of Althea and baseline models on the AVeriTeC development set.” |
| T2 | Survey Experiment (Study 2) | Participants evaluated the accuracy of news claims online under varying levels of AI assistance, with a post-test 10 days later with the system removed. | Adults in the United States recruited via CloudResearch | p. 1 ✓ “A longitudinal survey experiment (N = 961) ... participants complete baseline measures, are assigned to one of four conditions that vary how much of the verification procedure the system performs for them, and are reassessed immediately (Wave 1)” |
| T3 | Post-hoc comparison of tools | Comparison of Althea's outputs on ten claims against Perplexity, ChatGPT, Google Search, and Google AI Mode. | Ten selected claims from the stimulus pool | p. 35 ✓ “Post-hoc comparison of general-purpose tools against ten claims from Study 3’s stimulus pool, run after data collection concluded.” |

### Arms

| id | tasks | reference | control type | label | got | sample | n | n printed in | quote |
|---|---|---|---|---|---|---|---|---|---|
| C | T1 | yes | other_ai | baseline | The AVeriTeC shared-task pipeline | AVeriTeC development set claims |  |  | p. 7 ✓ “the AVeriTeC shared-task pipeline itself (question generation, web-search evidence retrieval, re-ranking, and verification via fine-tuned BART/BERT models)” |
| C2 | T1 | yes | other_ai | gpt-3.5-turbo | GPT-3.5-turbo predicting labels directly without evidence retrieval | AVeriTeC development set claims |  |  | p. 7 ✓ “GPT-3.5-turbo, the benchmark’s original zero-shot baseline retained for comparability with prior reported results, which few-shot predicts the label directly without evidence retrieval” |
| C3 | T1 | yes | other_ai | SynApSe | SynApSe utilizing question enrichment and LLM ensembles | AVeriTeC development set claims |  |  | p. 7 ✓ “SynApSe [16], which enriches questions with a fact-checker–style retrieval module and ensembles LLMs for verification.” |
| T1 | T1 |  |  | Althea | Althea retrieval-augmented fact-checking system | AVeriTeC development set claims |  |  | p. 3 ✓ “Althea, a retrieval-augmented fact-checking system, and test it as two AI-assisted treatments against two baselines.” |
| C4 | T2 | yes | placebo_tool | Random News (Control) | Random but thematically related static news articles | Adults in the United States recruited via CloudResearch | 219 | p. 11 ✓ “Control 𝑛 = 219” | p. 12 ✓ “Participants were shown unrelated news content without prompts, guidance, or verification affordances, approximating a minimal-intervention baseline.” |
| C5 | T2 | yes | no_ai_concurrent | Self-search | Self-directed verification without algorithmic assistance | Adults in the United States recruited via CloudResearch | 321 | p. 11 ✓ “Self-search 𝑛 = 321” | p. 12 ✓ “Participants verified the claim on their own... without algorithmic scaffolding or synthesized outputs: structured but self-directed reasoning” |
| T2 | T2 |  |  | Summary Mode | AI-generated synthesized verdict and supporting evidence | Adults in the United States recruited via CloudResearch | 218 | p. 11 ✓ “Summary 𝑛 = 218” | p. 12 ✓ “Participants were presented with a static, system-generated synthesis: a suggested verdict with visible supporting sources but no stepwise reasoning or strategic guidance.” |
| T3 | T2 |  |  | Exploratory Mode | Interactive modular AI assistance via Althea's sidebar | Adults in the United States recruited via CloudResearch | 203 | p. 11 ✓ “Exploratory 𝑛 = 203” | p. 12 ✓ “Participants interacted with Althea’s sidebar, selecting among modular verification strategies and iteratively updating their judgments as new evidence was surfaced.” |
| C6 | T3 | yes | other_ai | Perplexity | Perplexity AI conversational search engine | Ten selected claims |  |  | p. 35 ✓ “Sonar, Perplexity’s default model as of September 2025” |
| C7 | T3 | yes | other_ai | ChatGPT | ChatGPT language model | Ten selected claims |  |  | p. 35 ✓ “ChatGPT (GPT-5)” |
| C8 | T3 | yes | placebo_tool | Google Search | Organic results from Google Search | Ten selected claims |  |  | p. 35 ✓ “Google Search (organic results)” |
| C9 | T3 | yes | other_ai | Google AI Mode | Google's Gemini-based AI Mode | Ten selected claims |  |  | p. 35 ✓ “Google AI Mode (a Gemini-based model; Google does not publish exact version numbers for this feature).” |
| T4 | T3 |  |  | Althea | Althea's claim verification outputs | Ten selected claims |  |  | p. 15 ✓ “Althea matched or exceeded every general-purpose tool tested” |

### Outcomes

| id | measure | unit | better | class | kind | finding type | measured on | how measured | quote |
|---|---|---|---|---|---|---|---|---|---|
| O_AV_Macro | Macro-F1 | Score | up | performance | other | productivity_quality | output | Macro-F1 score computed exactly from the full confusion matrix | p. 8 ✓ “Macro-F1 (0.57) and the best score on every label except Refuted” |
| O_AV_Sup | Supported F1 | Score | up | performance | other | productivity_quality | output | F1-score for the Supported label | p. 9 ✓ “F1-scores for each label (Supported (Sup), Refuted (Ref), and Not Enough Evidence / Conflicting (Nee+Conf)” |
| O_AV_Ref | Refuted F1 | Score | up | performance | other | productivity_quality | output | F1-score for the Refuted label | p. 9 ✓ “F1-scores for each label (Supported (Sup), Refuted (Ref), and Not Enough Evidence / Conflicting (Nee+Conf)” |
| O_AV_Nee | Nee+Conf F1 | Score | up | performance | other | productivity_quality | output | F1-score for the Not Enough Evidence / Conflicting label | p. 9 ✓ “F1-scores for each label (Supported (Sup), Refuted (Ref), and Not Enough Evidence / Conflicting (Nee+Conf)” |
| O_S_Acc | Mean fact-checking accuracy | % correct | up | performance | pass_rate | productivity_quality | worker | Percentage of claims correctly evaluated against ground truth labels | p. 13 ✓ “Accuracy was scored correct when a true claim was judged Supported, a false claim Refuted, or a mixed-truth claim matched the majority fact-checker label” |
| O_S_Conf | Fact-checking confidence | 1-5 scale | up | subjective |  | secondary_outcome | worker | Self-reported confidence on a 5-point scale | p. 13 ✓ “Confidence used a five-point scale (Not at all confident to Extremely confident) at baseline, Wave 1, and Wave 2” |
| O_S_Share | Willingness to share | change from baseline on a 1-5 scale | neutral | subjective |  | secondary_outcome | worker | Mean change from baseline in reported sharing intentions | p. 13 ✓ “sharing intentions used the same scale, reported as mean change from baseline.” |
| O_S_Strat_Source | Strategy use: Source analysis | z-score units | up | behaviour |  | adoption_usage | worker | Standardized change in invocation of the source analysis verification strategy | p. 13 ✓ “strategy use was self-reported at baseline and reassessed immediately post-intervention... constructed three aggregate indices” |
| O_S_Strat_Expert | Strategy use: Expert search | z-score units | up | behaviour |  | adoption_usage | worker | Standardized change in invocation of the expert search verification strategy | p. 13 ✓ “strategy use was self-reported at baseline and reassessed immediately post-intervention... constructed three aggregate indices” |
| O_S_Strat_Persp | Strategy use: Perspective integration | z-score units | up | behaviour |  | adoption_usage | worker | Standardized change in invocation of the perspective integration verification strategy | p. 13 ✓ “strategy use was self-reported at baseline and reassessed immediately post-intervention... constructed three aggregate indices” |
| O_S_Strat_Multi | Strategy use: Multi-hop reasoning | z-score units | up | behaviour |  | adoption_usage | worker | Standardized change in invocation of the multi-hop reasoning verification strategy | p. 13 ✓ “strategy use was self-reported at baseline and reassessed immediately post-intervention... constructed three aggregate indices” |
| O_S_Strat_Evid | Strategy use: Evidence synthesis | z-score units | up | behaviour |  | adoption_usage | worker | Standardized change in invocation of the evidence synthesis verification strategy | p. 13 ✓ “strategy use was self-reported at baseline and reassessed immediately post-intervention... constructed three aggregate indices” |
| O_S_Strat_Num | Number of distinct strategies used | count | up | behaviour |  | adoption_usage | worker | Aggregate count of distinct verification strategies used per participant | p. 16 ✓ “Exploratory participants engaged a mean of 3.99 distinct strategies (𝑆𝐷 = 1.58, of five available)” |
| O_S_Strat_Total | Total strategy uses | z-score units | up | behaviour |  | adoption_usage | worker | Total uses of verification strategies across the task | p. 16 ✓ “or 5.51 versus 2.60 invocations per claim once normalized for claims engaged.” |
| O_S_Strat_Ent | Entropy of strategy use | z-score units | up | behaviour |  | adoption_usage | worker | Entropy calculated on the distribution of strategies used | p. 13 ✓ “entropy of strategy use (breadth). All outcomes were 𝑧-scored within measure prior to analysis.” |
| O_S_Strat_EntNorm | Normalized entropy of strategy use | z-score units | up | behaviour |  | adoption_usage | worker | Normalized entropy calculated on the distribution of strategies used | p. 17 ✓ “Panel B: aggregate indices. Points are means with 95% CI. ... . Entropy (norm)” |
| O_S_CogLoad | Cognitive load | NASA-TLX score | down | subjective |  | secondary_outcome | worker | Self-reported cognitive load using the NASA-TLX instrument | p. 13 ✓ “Cognitive load was assessed post-task with the NASA–TLX” |
| O_S_Engage | User engagement | 1-5 scale | up | subjective |  | secondary_outcome | worker | Self-reported engagement on a 12-item affective/cognitive/behavioral scale | p. 13 ✓ “engagement with a 12-item affective/cognitive/behavioral scale” |
| O_S_Improv | Overall improvement | claims | up | performance | output_count | productivity_time (from the kind; the model said productivity_quality) | worker | Number of claims out of 5 where accuracy improved from pre-task to post-task | p. 39 ✓ “overall improvement (claims out of 5 improved from pre- to post-task) on treatment, covariates, and party identification interaction” |
| O_T3_Correct | Correct verdicts | count / 10 | up | performance | pass_rate | productivity_quality | output | Number of verdicts out of 10 matching ground truth | p. 35 ✓ “✓ = verdict matched ground truth; × = verdict contradicted ground truth; ∼ = no clear verdict offered” |

### Estimands

| id | task | arm vs ref | outcome | subgroup | horizon | contrast | estimand type | exhibits | statement | quote |
|---|---|---|---|---|---|---|---|---|---|---|
| E1 | T1 | T1 vs C | O_AV_Macro | full sample |  | ai_vs_ai |  | Table 1 | In AVeriTeC Benchmark Evaluation, Althea versus baseline on Macro-F1 | p. 8 ✓ “Althea achieves the best overall Macro-F1 (0.57) and the best score on” |
| E2 | T1 | T1 vs C2 | O_AV_Macro | full sample |  | ai_vs_ai |  | Table 1 | In AVeriTeC Benchmark Evaluation, Althea versus gpt-3.5-turbo on Macro-F1 | p. 9 ✓ “Comparison of Althea and baseline models on the AVeriTeC development set.” |
| E3 | T1 | T1 vs C3 | O_AV_Macro | full sample |  | ai_vs_ai |  | Table 1 | In AVeriTeC Benchmark Evaluation, Althea versus SynApSe on Macro-F1 | p. 9 ✓ “Comparison of Althea and baseline models on the AVeriTeC development set.” |
| E4 | T1 | T1 vs C | O_AV_Sup | full sample |  | ai_vs_ai |  | Table 1 | In AVeriTeC Benchmark Evaluation, Althea versus baseline on Supported F1 | p. 9 ✓ “Comparison of Althea and baseline models on the AVeriTeC development set.” |
| E5 | T1 | T1 vs C2 | O_AV_Sup | full sample |  | ai_vs_ai |  | Table 1 | In AVeriTeC Benchmark Evaluation, Althea versus gpt-3.5-turbo on Supported F1 | p. 9 ✓ “Comparison of Althea and baseline models on the AVeriTeC development set.” |
| E6 | T1 | T1 vs C3 | O_AV_Sup | full sample |  | ai_vs_ai |  | Table 1 | In AVeriTeC Benchmark Evaluation, Althea versus SynApSe on Supported F1 | p. 9 ✓ “Comparison of Althea and baseline models on the AVeriTeC development set.” |
| E7 | T1 | T1 vs C | O_AV_Ref | full sample |  | ai_vs_ai |  | Table 1 | In AVeriTeC Benchmark Evaluation, Althea versus baseline on Refuted F1 | p. 9 ✓ “Comparison of Althea and baseline models on the AVeriTeC development set.” |
| E8 | T1 | T1 vs C2 | O_AV_Ref | full sample |  | ai_vs_ai |  | Table 1 | In AVeriTeC Benchmark Evaluation, Althea versus gpt-3.5-turbo on Refuted F1 | p. 9 ✓ “Comparison of Althea and baseline models on the AVeriTeC development set.” |
| E9 | T1 | T1 vs C3 | O_AV_Ref | full sample |  | ai_vs_ai |  | Table 1 | In AVeriTeC Benchmark Evaluation, Althea versus SynApSe on Refuted F1 | p. 9 ✓ “Comparison of Althea and baseline models on the AVeriTeC development set.” |
| E10 | T1 | T1 vs C | O_AV_Nee | full sample |  | ai_vs_ai |  | Table 1 | In AVeriTeC Benchmark Evaluation, Althea versus baseline on Nee+Conf F1 | p. 9 ✓ “Comparison of Althea and baseline models on the AVeriTeC development set.” |
| E11 | T1 | T1 vs C2 | O_AV_Nee | full sample |  | ai_vs_ai |  | Table 1 | In AVeriTeC Benchmark Evaluation, Althea versus gpt-3.5-turbo on Nee+Conf F1 | p. 9 ✓ “Comparison of Althea and baseline models on the AVeriTeC development set.” |
| E12 | T1 | T1 vs C3 | O_AV_Nee | full sample |  | ai_vs_ai |  | Table 1 | In AVeriTeC Benchmark Evaluation, Althea versus SynApSe on Nee+Conf F1 | p. 9 ✓ “Comparison of Althea and baseline models on the AVeriTeC development set.” |
| E13 | T2 | T2 vs C4 | O_S_Acc | full sample | Wave 1 | ai_vs_no_ai |  | Fig. 4, Table 14, Table 19 | In Survey Experiment (Study 2), Summary Mode versus Random News (Control) on Mean fact-checking accuracy, at Wave 1 | p. 15 ✓ “At Wave 1, both Summary Mode (𝑀 = 84.0%) and Exploratory Mode (𝑀 = 83.5%) substantially outperformed Control” |
| E14 | T2 | T3 vs C4 | O_S_Acc | full sample | Wave 1 | ai_vs_no_ai |  | Fig. 4, Table 14, Table 19 | In Survey Experiment (Study 2), Exploratory Mode versus Random News (Control) on Mean fact-checking accuracy, at Wave 1 | p. 15 ✓ “At Wave 1, both Summary Mode (𝑀 = 84.0%) and Exploratory Mode (𝑀 = 83.5%) substantially outperformed Control” |
| E15 | T2 | C5 vs C4 | O_S_Acc | full sample | Wave 1 | ai_vs_no_ai |  | Fig. 4, Table 19 | In Survey Experiment (Study 2), Self-search versus Random News (Control) on Mean fact-checking accuracy, at Wave 1 | p. 15 ✓ “Self-search also exceeded Control (𝑀 = 73.2%; 𝑝 < .001).” |
| E16 | T2 | T3 vs T2 | O_S_Acc | full sample | Wave 1 | ai_vs_ai |  | Fig. 4 | In Survey Experiment (Study 2), Exploratory Mode versus Summary Mode on Mean fact-checking accuracy, at Wave 1 | p. 15 ✓ “Exploratory and Summary did not differ from each other at Wave 1” |
| E17 | T2 | T2 vs C4 | O_S_Conf | full sample | Wave 1 | ai_vs_no_ai |  | Fig. 4, Table 15 | In Survey Experiment (Study 2), Summary Mode versus Random News (Control) on Fact-checking confidence, at Wave 1 | p. 16 ✓ “at Wave 1, Summary (𝑀 = 4.43) and Exploratory (𝑀 = 4.38) led with medium-to-large effects over Control” |
| E18 | T2 | T3 vs C4 | O_S_Conf | full sample | Wave 1 | ai_vs_no_ai |  | Fig. 4, Table 15 | In Survey Experiment (Study 2), Exploratory Mode versus Random News (Control) on Fact-checking confidence, at Wave 1 | p. 16 ✓ “at Wave 1, Summary (𝑀 = 4.43) and Exploratory (𝑀 = 4.38) led with medium-to-large effects over Control” |
| E19 | T2 | C5 vs C4 | O_S_Conf | full sample | Wave 1 | ai_vs_no_ai |  | Fig. 4 | In Survey Experiment (Study 2), Self-search versus Random News (Control) on Fact-checking confidence, at Wave 1 | p. 18 ✓ “Summary and Exploratory participants were more confident than Self-search” |
| E20 | T2 | T3 vs T2 | O_S_Conf | full sample | Wave 1 | ai_vs_ai |  | Fig. 4 | In Survey Experiment (Study 2), Exploratory Mode versus Summary Mode on Fact-checking confidence, at Wave 1 | p. 18 ✓ “Summary and Exploratory participants were more confident than Self-search” |
| E21 | T2 | T2 vs C4 | O_S_Share | full sample | Wave 1 | ai_vs_no_ai |  | Table 16 | In Survey Experiment (Study 2), Summary Mode versus Random News (Control) on Willingness to share, at Wave 1 | p. 37 ✓ “Mean change in willingness to share across intervention stages.” |
| E22 | T2 | T3 vs C4 | O_S_Share | full sample | Wave 1 | ai_vs_no_ai |  | Table 16 | In Survey Experiment (Study 2), Exploratory Mode versus Random News (Control) on Willingness to share, at Wave 1 | p. 37 ✓ “Mean change in willingness to share across intervention stages.” |
| E23 | T2 | T2 vs C4 | O_S_Strat_Source | full sample | Wave 1 | ai_vs_no_ai |  | Fig. 5 | In Survey Experiment (Study 2), Summary Mode versus Random News (Control) on Strategy use: Source analysis, at Wave 1 | p. 16 ✓ “At Wave 1, Exploratory produced large, consistent increases across all five verification strategies” |
| E24 | T2 | T3 vs C4 | O_S_Strat_Source | full sample | Wave 1 | ai_vs_no_ai |  | Fig. 5 | In Survey Experiment (Study 2), Exploratory Mode versus Random News (Control) on Strategy use: Source analysis, at Wave 1 | p. 16 ✓ “At Wave 1, Exploratory produced large, consistent increases across all five verification strategies” |
| E25 | T2 | C5 vs C4 | O_S_Strat_Source | full sample | Wave 1 | ai_vs_no_ai |  | Fig. 5 | In Survey Experiment (Study 2), Self-search versus Random News (Control) on Strategy use: Source analysis, at Wave 1 | p. 17 ✓ “Effects of interaction mode on verification strategy use.” |
| E26 | T2 | T3 vs T2 | O_S_Strat_Source | full sample | Wave 1 | ai_vs_ai |  | Fig. 5 | In Survey Experiment (Study 2), Exploratory Mode versus Summary Mode on Strategy use: Source analysis, at Wave 1 | p. 17 ✓ “Effects of interaction mode on verification strategy use.” |
| E27 | T2 | T2 vs C4 | O_S_Strat_Expert | full sample | Wave 1 | ai_vs_no_ai |  | Fig. 5 | In Survey Experiment (Study 2), Summary Mode versus Random News (Control) on Strategy use: Expert search, at Wave 1 | p. 16 ✓ “At Wave 1, Exploratory produced large, consistent increases across all five verification strategies” |
| E28 | T2 | T3 vs C4 | O_S_Strat_Expert | full sample | Wave 1 | ai_vs_no_ai |  | Fig. 5 | In Survey Experiment (Study 2), Exploratory Mode versus Random News (Control) on Strategy use: Expert search, at Wave 1 | p. 16 ✓ “At Wave 1, Exploratory produced large, consistent increases across all five verification strategies” |
| E29 | T2 | C5 vs C4 | O_S_Strat_Expert | full sample | Wave 1 | ai_vs_no_ai |  | Fig. 5 | In Survey Experiment (Study 2), Self-search versus Random News (Control) on Strategy use: Expert search, at Wave 1 | p. 17 ✓ “Effects of interaction mode on verification strategy use.” |
| E30 | T2 | T3 vs T2 | O_S_Strat_Expert | full sample | Wave 1 | ai_vs_ai |  | Fig. 5 | In Survey Experiment (Study 2), Exploratory Mode versus Summary Mode on Strategy use: Expert search, at Wave 1 | p. 17 ✓ “Effects of interaction mode on verification strategy use.” |
| E31 | T2 | T2 vs C4 | O_S_Strat_Persp | full sample | Wave 1 | ai_vs_no_ai |  | Fig. 5 | In Survey Experiment (Study 2), Summary Mode versus Random News (Control) on Strategy use: Perspective integration, at Wave 1 | p. 16 ✓ “At Wave 1, Exploratory produced large, consistent increases across all five verification strategies” |
| E32 | T2 | T3 vs C4 | O_S_Strat_Persp | full sample | Wave 1 | ai_vs_no_ai |  | Fig. 5 | In Survey Experiment (Study 2), Exploratory Mode versus Random News (Control) on Strategy use: Perspective integration, at Wave 1 | p. 16 ✓ “At Wave 1, Exploratory produced large, consistent increases across all five verification strategies” |
| E33 | T2 | C5 vs C4 | O_S_Strat_Persp | full sample | Wave 1 | ai_vs_no_ai |  | Fig. 5 | In Survey Experiment (Study 2), Self-search versus Random News (Control) on Strategy use: Perspective integration, at Wave 1 | p. 17 ✓ “Effects of interaction mode on verification strategy use.” |
| E34 | T2 | T3 vs T2 | O_S_Strat_Persp | full sample | Wave 1 | ai_vs_ai |  | Fig. 5 | In Survey Experiment (Study 2), Exploratory Mode versus Summary Mode on Strategy use: Perspective integration, at Wave 1 | p. 17 ✓ “Effects of interaction mode on verification strategy use.” |
| E35 | T2 | T2 vs C4 | O_S_Strat_Multi | full sample | Wave 1 | ai_vs_no_ai |  | Fig. 5 | In Survey Experiment (Study 2), Summary Mode versus Random News (Control) on Strategy use: Multi-hop reasoning, at Wave 1 | p. 16 ✓ “At Wave 1, Exploratory produced large, consistent increases across all five verification strategies” |
| E36 | T2 | T3 vs C4 | O_S_Strat_Multi | full sample | Wave 1 | ai_vs_no_ai |  | Fig. 5 | In Survey Experiment (Study 2), Exploratory Mode versus Random News (Control) on Strategy use: Multi-hop reasoning, at Wave 1 | p. 16 ✓ “At Wave 1, Exploratory produced large, consistent increases across all five verification strategies” |
| E37 | T2 | C5 vs C4 | O_S_Strat_Multi | full sample | Wave 1 | ai_vs_no_ai |  | Fig. 5 | In Survey Experiment (Study 2), Self-search versus Random News (Control) on Strategy use: Multi-hop reasoning, at Wave 1 | p. 17 ✓ “Effects of interaction mode on verification strategy use.” |
| E38 | T2 | T3 vs T2 | O_S_Strat_Multi | full sample | Wave 1 | ai_vs_ai |  | Fig. 5 | In Survey Experiment (Study 2), Exploratory Mode versus Summary Mode on Strategy use: Multi-hop reasoning, at Wave 1 | p. 17 ✓ “Effects of interaction mode on verification strategy use.” |
| E39 | T2 | T2 vs C4 | O_S_Strat_Evid | full sample | Wave 1 | ai_vs_no_ai |  | Fig. 5 | In Survey Experiment (Study 2), Summary Mode versus Random News (Control) on Strategy use: Evidence synthesis, at Wave 1 | p. 16 ✓ “At Wave 1, Exploratory produced large, consistent increases across all five verification strategies” |
| E40 | T2 | T3 vs C4 | O_S_Strat_Evid | full sample | Wave 1 | ai_vs_no_ai |  | Fig. 5 | In Survey Experiment (Study 2), Exploratory Mode versus Random News (Control) on Strategy use: Evidence synthesis, at Wave 1 | p. 16 ✓ “At Wave 1, Exploratory produced large, consistent increases across all five verification strategies” |
| E41 | T2 | C5 vs C4 | O_S_Strat_Evid | full sample | Wave 1 | ai_vs_no_ai |  | Fig. 5 | In Survey Experiment (Study 2), Self-search versus Random News (Control) on Strategy use: Evidence synthesis, at Wave 1 | p. 17 ✓ “Effects of interaction mode on verification strategy use.” |
| E42 | T2 | T3 vs T2 | O_S_Strat_Evid | full sample | Wave 1 | ai_vs_ai |  | Fig. 5 | In Survey Experiment (Study 2), Exploratory Mode versus Summary Mode on Strategy use: Evidence synthesis, at Wave 1 | p. 17 ✓ “Effects of interaction mode on verification strategy use.” |
| E43 | T2 | T2 vs C4 | O_S_Strat_Num | full sample | Wave 1 | ai_vs_no_ai |  | Fig. 5 | In Survey Experiment (Study 2), Summary Mode versus Random News (Control) on Number of distinct strategies used, at Wave 1 | p. 17 ✓ “Panel B: aggregate indices.” |
| E44 | T2 | T3 vs C4 | O_S_Strat_Num | full sample | Wave 1 | ai_vs_no_ai |  | Fig. 5 | In Survey Experiment (Study 2), Exploratory Mode versus Random News (Control) on Number of distinct strategies used, at Wave 1 | p. 17 ✓ “Panel B: aggregate indices.” |
| E45 | T2 | C5 vs C4 | O_S_Strat_Num | full sample | Wave 1 | ai_vs_no_ai |  | Fig. 5 | In Survey Experiment (Study 2), Self-search versus Random News (Control) on Number of distinct strategies used, at Wave 1 | p. 17 ✓ “Panel B: aggregate indices.” |
| E46 | T2 | T3 vs T2 | O_S_Strat_Num | full sample | Wave 1 | ai_vs_ai |  | Fig. 5, Table 22 | In Survey Experiment (Study 2), Exploratory Mode versus Summary Mode on Number of distinct strategies used, at Wave 1 | p. 16 ✓ “Exploratory participants engaged a mean of 3.99 distinct strategies (𝑆𝐷 = 1.58, of five available) versus 3.12 (𝑆𝐷 = 1.83) in Summary” |
| E47 | T2 | T2 vs C4 | O_S_Strat_Total | full sample | Wave 1 | ai_vs_no_ai |  | Fig. 5 | In Survey Experiment (Study 2), Summary Mode versus Random News (Control) on Total strategy uses, at Wave 1 | p. 17 ✓ “Panel B: aggregate indices.” |
| E48 | T2 | T3 vs C4 | O_S_Strat_Total | full sample | Wave 1 | ai_vs_no_ai |  | Fig. 5 | In Survey Experiment (Study 2), Exploratory Mode versus Random News (Control) on Total strategy uses, at Wave 1 | p. 17 ✓ “Panel B: aggregate indices.” |
| E49 | T2 | C5 vs C4 | O_S_Strat_Total | full sample | Wave 1 | ai_vs_no_ai |  | Fig. 5 | In Survey Experiment (Study 2), Self-search versus Random News (Control) on Total strategy uses, at Wave 1 | p. 17 ✓ “Panel B: aggregate indices.” |
| E50 | T2 | T3 vs T2 | O_S_Strat_Total | full sample | Wave 1 | ai_vs_ai |  | Fig. 5 | In Survey Experiment (Study 2), Exploratory Mode versus Summary Mode on Total strategy uses, at Wave 1 | p. 16 ✓ “or 5.51 versus 2.60 invocations per claim once normalized for claims engaged.” |
| E51 | T2 | T2 vs C4 | O_S_Strat_Ent | full sample | Wave 1 | ai_vs_no_ai |  | Fig. 5 | In Survey Experiment (Study 2), Summary Mode versus Random News (Control) on Entropy of strategy use, at Wave 1 | p. 17 ✓ “Panel B: aggregate indices.” |
| E52 | T2 | T3 vs C4 | O_S_Strat_Ent | full sample | Wave 1 | ai_vs_no_ai |  | Fig. 5 | In Survey Experiment (Study 2), Exploratory Mode versus Random News (Control) on Entropy of strategy use, at Wave 1 | p. 17 ✓ “Panel B: aggregate indices.” |
| E53 | T2 | C5 vs C4 | O_S_Strat_Ent | full sample | Wave 1 | ai_vs_no_ai |  | Fig. 5 | In Survey Experiment (Study 2), Self-search versus Random News (Control) on Entropy of strategy use, at Wave 1 | p. 17 ✓ “Panel B: aggregate indices.” |
| E54 | T2 | T3 vs T2 | O_S_Strat_Ent | full sample | Wave 1 | ai_vs_ai |  | Fig. 5 | In Survey Experiment (Study 2), Exploratory Mode versus Summary Mode on Entropy of strategy use, at Wave 1 | p. 17 ✓ “Panel B: aggregate indices.” |
| E55 | T2 | T2 vs C4 | O_S_Strat_EntNorm | full sample | Wave 1 | ai_vs_no_ai |  | Fig. 5 | In Survey Experiment (Study 2), Summary Mode versus Random News (Control) on Normalized entropy of strategy use, at Wave 1 | p. 17 ✓ “Panel B: aggregate indices.” |
| E56 | T2 | T3 vs C4 | O_S_Strat_EntNorm | full sample | Wave 1 | ai_vs_no_ai |  | Fig. 5 | In Survey Experiment (Study 2), Exploratory Mode versus Random News (Control) on Normalized entropy of strategy use, at Wave 1 | p. 17 ✓ “Panel B: aggregate indices.” |
| E57 | T2 | C5 vs C4 | O_S_Strat_EntNorm | full sample | Wave 1 | ai_vs_no_ai |  | Fig. 5 | In Survey Experiment (Study 2), Self-search versus Random News (Control) on Normalized entropy of strategy use, at Wave 1 | p. 17 ✓ “Panel B: aggregate indices.” |
| E58 | T2 | T3 vs T2 | O_S_Strat_EntNorm | full sample | Wave 1 | ai_vs_ai |  | Fig. 5 | In Survey Experiment (Study 2), Exploratory Mode versus Summary Mode on Normalized entropy of strategy use, at Wave 1 | p. 17 ✓ “Panel B: aggregate indices.” |
| E59 | T2 | T3 vs T2 | O_S_CogLoad | full sample | Wave 1 | ai_vs_ai |  |  | In Survey Experiment (Study 2), Exploratory Mode versus Summary Mode on Cognitive load, at Wave 1 | p. 17 ✓ “Cognitive workload scores were near zero in both conditions (Exploratory: 𝑀 = 0.06, 𝑆𝐸 = 0.06; Summary: 𝑀 = −0.05, 𝑆𝐸 = 0.06; 𝑝 = ns)” |
| E60 | T2 | T3 vs T2 | O_S_Engage | full sample | Wave 1 | ai_vs_ai |  |  | In Survey Experiment (Study 2), Exploratory Mode versus Summary Mode on User engagement, at Wave 1 | p. 17 ✓ “Treatment had no significant effect on engagement once corrected ... Summary nominally higher: 𝑀 = 3.62 ... vs. Exploratory 𝑀 = 3.47” |
| E61 | T2 | T2 vs C4 | O_S_Improv | full sample | Wave 1 | ai_vs_no_ai |  | Table 18, Fig. 9 | In Survey Experiment (Study 2), Summary Mode versus Random News (Control) on Overall improvement, at Wave 1 | p. 39 ✓ “Linear regression of overall improvement (claims out of 5 improved from pre- to post-task) on treatment, covariates, and party identification interaction” |
| E62 | T2 | T3 vs C4 | O_S_Improv | full sample | Wave 1 | ai_vs_no_ai |  | Table 18, Fig. 9 | In Survey Experiment (Study 2), Exploratory Mode versus Random News (Control) on Overall improvement, at Wave 1 | p. 39 ✓ “Linear regression of overall improvement (claims out of 5 improved from pre- to post-task) on treatment, covariates, and party identification interaction” |
| E63 | T2 | T2 vs C4 | O_S_Improv | Democrat-leaning vs Republican-leaning | Wave 1 | interaction |  | Table 18, Fig. 9 | In Survey Experiment (Study 2), Summary Mode versus Random News (Control) on Overall improvement, for Democrat-leaning vs Republican-leaning, at Wave 1 | p. 41 ✓ “Summary Mode (simple slope 𝛽 = −0.054, 95% CI [−0.134, 0.026], corrected 𝑝 = 1.00), where Democrat- and Republican-leaning participants achieved closer accuracy” |
| E64 | T2 | T3 vs C4 | O_S_Improv | Democrat-leaning vs Republican-leaning | Wave 1 | interaction |  | Table 18, Fig. 9 | In Survey Experiment (Study 2), Exploratory Mode versus Random News (Control) on Overall improvement, for Democrat-leaning vs Republican-leaning, at Wave 1 | p. 41 ✓ “Exploratory Mode (simple slope 𝛽 = −0.142, 95% CI [−0.222, −0.062], corrected 𝑝 = .052), where Democrat-leaning participants achieved 𝑀 = 85.3% accuracy versus 𝑀 = 78.8% for Republican-leaning participants” |
| E65 | T2 | T2 vs C4 | O_S_Acc | full sample | After 1 Intervention | ai_vs_no_ai |  | Table 14 | In Survey Experiment (Study 2), Summary Mode versus Random News (Control) on Mean fact-checking accuracy, at After 1 Intervention | p. 37 ✓ “Mean change in accuracy across intervention stages” |
| E66 | T2 | T3 vs C4 | O_S_Acc | full sample | After 1 Intervention | ai_vs_no_ai |  | Table 14 | In Survey Experiment (Study 2), Exploratory Mode versus Random News (Control) on Mean fact-checking accuracy, at After 1 Intervention | p. 37 ✓ “Mean change in accuracy across intervention stages” |
| E67 | T2 | T2 vs C4 | O_S_Acc | full sample | After 2 Interventions | ai_vs_no_ai |  | Table 14 | In Survey Experiment (Study 2), Summary Mode versus Random News (Control) on Mean fact-checking accuracy, at After 2 Interventions | p. 37 ✓ “Mean change in accuracy across intervention stages” |
| E68 | T2 | T3 vs C4 | O_S_Acc | full sample | After 2 Interventions | ai_vs_no_ai |  | Table 14 | In Survey Experiment (Study 2), Exploratory Mode versus Random News (Control) on Mean fact-checking accuracy, at After 2 Interventions | p. 37 ✓ “Mean change in accuracy across intervention stages” |
| E69 | T2 | T2 vs C4 | O_S_Acc | full sample | After 5 Interventions | ai_vs_no_ai |  | Table 14 | In Survey Experiment (Study 2), Summary Mode versus Random News (Control) on Mean fact-checking accuracy, at After 5 Interventions | p. 37 ✓ “Mean change in accuracy across intervention stages” |
| E70 | T2 | T3 vs C4 | O_S_Acc | full sample | After 5 Interventions | ai_vs_no_ai |  | Table 14 | In Survey Experiment (Study 2), Exploratory Mode versus Random News (Control) on Mean fact-checking accuracy, at After 5 Interventions | p. 37 ✓ “Mean change in accuracy across intervention stages” |
| E71 | T2 | T2 vs C4 | O_S_Conf | full sample | After 1 Intervention | ai_vs_no_ai |  | Table 15 | In Survey Experiment (Study 2), Summary Mode versus Random News (Control) on Fact-checking confidence, at After 1 Intervention | p. 37 ✓ “Mean change in confidence across intervention stages” |
| E72 | T2 | T3 vs C4 | O_S_Conf | full sample | After 1 Intervention | ai_vs_no_ai |  | Table 15 | In Survey Experiment (Study 2), Exploratory Mode versus Random News (Control) on Fact-checking confidence, at After 1 Intervention | p. 37 ✓ “Mean change in confidence across intervention stages” |
| E73 | T2 | T2 vs C4 | O_S_Conf | full sample | After 2 Interventions | ai_vs_no_ai |  | Table 15 | In Survey Experiment (Study 2), Summary Mode versus Random News (Control) on Fact-checking confidence, at After 2 Interventions | p. 37 ✓ “Mean change in confidence across intervention stages” |
| E74 | T2 | T3 vs C4 | O_S_Conf | full sample | After 2 Interventions | ai_vs_no_ai |  | Table 15 | In Survey Experiment (Study 2), Exploratory Mode versus Random News (Control) on Fact-checking confidence, at After 2 Interventions | p. 37 ✓ “Mean change in confidence across intervention stages” |
| E75 | T2 | T2 vs C4 | O_S_Conf | full sample | After 5 Interventions | ai_vs_no_ai |  | Table 15 | In Survey Experiment (Study 2), Summary Mode versus Random News (Control) on Fact-checking confidence, at After 5 Interventions | p. 37 ✓ “Mean change in confidence across intervention stages” |
| E76 | T2 | T3 vs C4 | O_S_Conf | full sample | After 5 Interventions | ai_vs_no_ai |  | Table 15 | In Survey Experiment (Study 2), Exploratory Mode versus Random News (Control) on Fact-checking confidence, at After 5 Interventions | p. 37 ✓ “Mean change in confidence across intervention stages” |
| E77 | T2 | T2 vs C4 | O_S_Share | full sample | After 1 Intervention | ai_vs_no_ai |  | Table 16 | In Survey Experiment (Study 2), Summary Mode versus Random News (Control) on Willingness to share, at After 1 Intervention | p. 37 ✓ “Mean change in willingness to share across intervention stages.” |
| E78 | T2 | T3 vs C4 | O_S_Share | full sample | After 1 Intervention | ai_vs_no_ai |  | Table 16 | In Survey Experiment (Study 2), Exploratory Mode versus Random News (Control) on Willingness to share, at After 1 Intervention | p. 37 ✓ “Mean change in willingness to share across intervention stages.” |
| E79 | T2 | T2 vs C4 | O_S_Share | full sample | After 2 Interventions | ai_vs_no_ai |  | Table 16 | In Survey Experiment (Study 2), Summary Mode versus Random News (Control) on Willingness to share, at After 2 Interventions | p. 37 ✓ “Mean change in willingness to share across intervention stages.” |
| E80 | T2 | T3 vs C4 | O_S_Share | full sample | After 2 Interventions | ai_vs_no_ai |  | Table 16 | In Survey Experiment (Study 2), Exploratory Mode versus Random News (Control) on Willingness to share, at After 2 Interventions | p. 37 ✓ “Mean change in willingness to share across intervention stages.” |
| E81 | T2 | T2 vs C4 | O_S_Share | full sample | After 5 Interventions | ai_vs_no_ai |  | Table 16 | In Survey Experiment (Study 2), Summary Mode versus Random News (Control) on Willingness to share, at After 5 Interventions | p. 37 ✓ “Mean change in willingness to share across intervention stages.” |
| E82 | T2 | T3 vs C4 | O_S_Share | full sample | After 5 Interventions | ai_vs_no_ai |  | Table 16 | In Survey Experiment (Study 2), Exploratory Mode versus Random News (Control) on Willingness to share, at After 5 Interventions | p. 37 ✓ “Mean change in willingness to share across intervention stages.” |
| E83 | T2 | T2 vs C4 | O_S_Acc | Claim STS015 | Wave 1 | ai_vs_no_ai |  | Table 17 | In Survey Experiment (Study 2), Summary Mode versus Random News (Control) on Mean fact-checking accuracy, for Claim STS015, at Wave 1 | p. 38 ✓ “Overview of experimental claims with post-task accuracy (% correct) by condition.” |
| E84 | T2 | T3 vs C4 | O_S_Acc | Claim STS015 | Wave 1 | ai_vs_no_ai |  | Table 17 | In Survey Experiment (Study 2), Exploratory Mode versus Random News (Control) on Mean fact-checking accuracy, for Claim STS015, at Wave 1 | p. 38 ✓ “Overview of experimental claims with post-task accuracy (% correct) by condition.” |
| E85 | T2 | T3 vs T2 | O_S_Acc | Claim STS015 | Wave 1 | ai_vs_ai |  | Table 17 | In Survey Experiment (Study 2), Exploratory Mode versus Summary Mode on Mean fact-checking accuracy, for Claim STS015, at Wave 1 | p. 38 ✓ “Summary exceeds Exploratory on five claims... and Exploratory exceeds Summary on the other five” |
| E86 | T2 | T2 vs C4 | O_S_Acc | Claim STS107 | Wave 1 | ai_vs_no_ai |  | Table 17 | In Survey Experiment (Study 2), Summary Mode versus Random News (Control) on Mean fact-checking accuracy, for Claim STS107, at Wave 1 | p. 38 ✓ “Overview of experimental claims with post-task accuracy (% correct) by condition.” |
| E87 | T2 | T3 vs C4 | O_S_Acc | Claim STS107 | Wave 1 | ai_vs_no_ai |  | Table 17 | In Survey Experiment (Study 2), Exploratory Mode versus Random News (Control) on Mean fact-checking accuracy, for Claim STS107, at Wave 1 | p. 38 ✓ “Overview of experimental claims with post-task accuracy (% correct) by condition.” |
| E88 | T2 | T3 vs T2 | O_S_Acc | Claim STS107 | Wave 1 | ai_vs_ai |  | Table 17 | In Survey Experiment (Study 2), Exploratory Mode versus Summary Mode on Mean fact-checking accuracy, for Claim STS107, at Wave 1 | p. 38 ✓ “Summary exceeds Exploratory on five claims... and Exploratory exceeds Summary on the other five” |
| E89 | T2 | T2 vs C4 | O_S_Acc | Claim STS006 | Wave 1 | ai_vs_no_ai |  | Table 17 | In Survey Experiment (Study 2), Summary Mode versus Random News (Control) on Mean fact-checking accuracy, for Claim STS006, at Wave 1 | p. 38 ✓ “Overview of experimental claims with post-task accuracy (% correct) by condition.” |
| E90 | T2 | T3 vs C4 | O_S_Acc | Claim STS006 | Wave 1 | ai_vs_no_ai |  | Table 17 | In Survey Experiment (Study 2), Exploratory Mode versus Random News (Control) on Mean fact-checking accuracy, for Claim STS006, at Wave 1 | p. 38 ✓ “Overview of experimental claims with post-task accuracy (% correct) by condition.” |
| E91 | T2 | T3 vs T2 | O_S_Acc | Claim STS006 | Wave 1 | ai_vs_ai |  | Table 17 | In Survey Experiment (Study 2), Exploratory Mode versus Summary Mode on Mean fact-checking accuracy, for Claim STS006, at Wave 1 | p. 38 ✓ “Summary exceeds Exploratory on five claims... and Exploratory exceeds Summary on the other five” |
| E92 | T2 | T2 vs C4 | O_S_Acc | Claim STS104 | Wave 1 | ai_vs_no_ai |  | Table 17 | In Survey Experiment (Study 2), Summary Mode versus Random News (Control) on Mean fact-checking accuracy, for Claim STS104, at Wave 1 | p. 38 ✓ “Overview of experimental claims with post-task accuracy (% correct) by condition.” |
| E93 | T2 | T3 vs C4 | O_S_Acc | Claim STS104 | Wave 1 | ai_vs_no_ai |  | Table 17 | In Survey Experiment (Study 2), Exploratory Mode versus Random News (Control) on Mean fact-checking accuracy, for Claim STS104, at Wave 1 | p. 38 ✓ “Overview of experimental claims with post-task accuracy (% correct) by condition.” |
| E94 | T2 | T3 vs T2 | O_S_Acc | Claim STS104 | Wave 1 | ai_vs_ai |  | Table 17 | In Survey Experiment (Study 2), Exploratory Mode versus Summary Mode on Mean fact-checking accuracy, for Claim STS104, at Wave 1 | p. 38 ✓ “Summary exceeds Exploratory on five claims... and Exploratory exceeds Summary on the other five” |
| E95 | T2 | T2 vs C4 | O_S_Acc | Claim STS106 | Wave 1 | ai_vs_no_ai |  | Table 17 | In Survey Experiment (Study 2), Summary Mode versus Random News (Control) on Mean fact-checking accuracy, for Claim STS106, at Wave 1 | p. 38 ✓ “Overview of experimental claims with post-task accuracy (% correct) by condition.” |
| E96 | T2 | T3 vs C4 | O_S_Acc | Claim STS106 | Wave 1 | ai_vs_no_ai |  | Table 17 | In Survey Experiment (Study 2), Exploratory Mode versus Random News (Control) on Mean fact-checking accuracy, for Claim STS106, at Wave 1 | p. 38 ✓ “Overview of experimental claims with post-task accuracy (% correct) by condition.” |
| E97 | T2 | T3 vs T2 | O_S_Acc | Claim STS106 | Wave 1 | ai_vs_ai |  | Table 17 | In Survey Experiment (Study 2), Exploratory Mode versus Summary Mode on Mean fact-checking accuracy, for Claim STS106, at Wave 1 | p. 38 ✓ “Summary exceeds Exploratory on five claims... and Exploratory exceeds Summary on the other five” |
| E98 | T2 | T2 vs C4 | O_S_Acc | Claim STS016 | Wave 1 | ai_vs_no_ai |  | Table 17 | In Survey Experiment (Study 2), Summary Mode versus Random News (Control) on Mean fact-checking accuracy, for Claim STS016, at Wave 1 | p. 38 ✓ “Overview of experimental claims with post-task accuracy (% correct) by condition.” |
| E99 | T2 | T3 vs C4 | O_S_Acc | Claim STS016 | Wave 1 | ai_vs_no_ai |  | Table 17 | In Survey Experiment (Study 2), Exploratory Mode versus Random News (Control) on Mean fact-checking accuracy, for Claim STS016, at Wave 1 | p. 38 ✓ “Overview of experimental claims with post-task accuracy (% correct) by condition.” |
| E100 | T2 | T3 vs T2 | O_S_Acc | Claim STS016 | Wave 1 | ai_vs_ai |  | Table 17 | In Survey Experiment (Study 2), Exploratory Mode versus Summary Mode on Mean fact-checking accuracy, for Claim STS016, at Wave 1 | p. 38 ✓ “Summary exceeds Exploratory on five claims... and Exploratory exceeds Summary on the other five” |
| E101 | T2 | T2 vs C4 | O_S_Acc | Claim STS001 | Wave 1 | ai_vs_no_ai |  | Table 17 | In Survey Experiment (Study 2), Summary Mode versus Random News (Control) on Mean fact-checking accuracy, for Claim STS001, at Wave 1 | p. 38 ✓ “Overview of experimental claims with post-task accuracy (% correct) by condition.” |
| E102 | T2 | T3 vs C4 | O_S_Acc | Claim STS001 | Wave 1 | ai_vs_no_ai |  | Table 17 | In Survey Experiment (Study 2), Exploratory Mode versus Random News (Control) on Mean fact-checking accuracy, for Claim STS001, at Wave 1 | p. 38 ✓ “Overview of experimental claims with post-task accuracy (% correct) by condition.” |
| E103 | T2 | T3 vs T2 | O_S_Acc | Claim STS001 | Wave 1 | ai_vs_ai |  | Table 17 | In Survey Experiment (Study 2), Exploratory Mode versus Summary Mode on Mean fact-checking accuracy, for Claim STS001, at Wave 1 | p. 38 ✓ “Summary exceeds Exploratory on five claims... and Exploratory exceeds Summary on the other five” |
| E104 | T2 | T2 vs C4 | O_S_Acc | Claim STS017 | Wave 1 | ai_vs_no_ai |  | Table 17 | In Survey Experiment (Study 2), Summary Mode versus Random News (Control) on Mean fact-checking accuracy, for Claim STS017, at Wave 1 | p. 38 ✓ “Overview of experimental claims with post-task accuracy (% correct) by condition.” |
| E105 | T2 | T3 vs C4 | O_S_Acc | Claim STS017 | Wave 1 | ai_vs_no_ai |  | Table 17 | In Survey Experiment (Study 2), Exploratory Mode versus Random News (Control) on Mean fact-checking accuracy, for Claim STS017, at Wave 1 | p. 38 ✓ “Overview of experimental claims with post-task accuracy (% correct) by condition.” |
| E106 | T2 | T3 vs T2 | O_S_Acc | Claim STS017 | Wave 1 | ai_vs_ai |  | Table 17 | In Survey Experiment (Study 2), Exploratory Mode versus Summary Mode on Mean fact-checking accuracy, for Claim STS017, at Wave 1 | p. 38 ✓ “Summary exceeds Exploratory on five claims... and Exploratory exceeds Summary on the other five” |
| E107 | T2 | T2 vs C4 | O_S_Acc | Claim STS005 | Wave 1 | ai_vs_no_ai |  | Table 17 | In Survey Experiment (Study 2), Summary Mode versus Random News (Control) on Mean fact-checking accuracy, for Claim STS005, at Wave 1 | p. 38 ✓ “Overview of experimental claims with post-task accuracy (% correct) by condition.” |
| E108 | T2 | T3 vs C4 | O_S_Acc | Claim STS005 | Wave 1 | ai_vs_no_ai |  | Table 17 | In Survey Experiment (Study 2), Exploratory Mode versus Random News (Control) on Mean fact-checking accuracy, for Claim STS005, at Wave 1 | p. 38 ✓ “Overview of experimental claims with post-task accuracy (% correct) by condition.” |
| E109 | T2 | T3 vs T2 | O_S_Acc | Claim STS005 | Wave 1 | ai_vs_ai |  | Table 17 | In Survey Experiment (Study 2), Exploratory Mode versus Summary Mode on Mean fact-checking accuracy, for Claim STS005, at Wave 1 | p. 38 ✓ “Summary exceeds Exploratory on five claims... and Exploratory exceeds Summary on the other five” |
| E110 | T2 | T2 vs C4 | O_S_Acc | Claim STS014 | Wave 1 | ai_vs_no_ai |  | Table 17 | In Survey Experiment (Study 2), Summary Mode versus Random News (Control) on Mean fact-checking accuracy, for Claim STS014, at Wave 1 | p. 38 ✓ “Overview of experimental claims with post-task accuracy (% correct) by condition.” |
| E111 | T2 | T3 vs C4 | O_S_Acc | Claim STS014 | Wave 1 | ai_vs_no_ai |  | Table 17 | In Survey Experiment (Study 2), Exploratory Mode versus Random News (Control) on Mean fact-checking accuracy, for Claim STS014, at Wave 1 | p. 38 ✓ “Overview of experimental claims with post-task accuracy (% correct) by condition.” |
| E112 | T2 | T3 vs T2 | O_S_Acc | Claim STS014 | Wave 1 | ai_vs_ai |  | Table 17 | In Survey Experiment (Study 2), Exploratory Mode versus Summary Mode on Mean fact-checking accuracy, for Claim STS014, at Wave 1 | p. 38 ✓ “Summary exceeds Exploratory on five claims... and Exploratory exceeds Summary on the other five” |
| E113 | T3 | T4 vs C6 | O_T3_Correct | full sample |  | ai_vs_ai |  | Table 11 | In Post-hoc comparison of tools, Althea versus Perplexity on Correct verdicts | p. 36 ✓ “Althea matched or exceeded every general-purpose tool tested” |
| E114 | T3 | T4 vs C7 | O_T3_Correct | full sample |  | ai_vs_ai |  | Table 11 | In Post-hoc comparison of tools, Althea versus ChatGPT on Correct verdicts | p. 36 ✓ “Althea matched or exceeded every general-purpose tool tested” |
| E115 | T3 | T4 vs C8 | O_T3_Correct | full sample |  | ai_vs_no_ai |  | Table 11 | In Post-hoc comparison of tools, Althea versus Google Search on Correct verdicts | p. 36 ✓ “Althea matched or exceeded every general-purpose tool tested” |
| E116 | T3 | T4 vs C9 | O_T3_Correct | full sample |  | ai_vs_ai |  | Table 11 | In Post-hoc comparison of tools, Althea versus Google AI Mode on Correct verdicts | p. 36 ✓ “Althea matched or exceeded every general-purpose tool tested” |

## b. The exhibits as printed

### Table 1 (p. 9) — Comparison of Althea and baseline models on the AVeriTeC development set.

Cells found on the page: 17/17 (table_cells).

| Model | Sup | Ref | Nee+Conf | Macro |
|---|---|---|---|---|
| baseline | 0.41 | 0.61 | 0.13 | 0.38 |
| gpt-3.5-turbo | 0.62 | 0.71 | 0.11 | 0.48 |
| SynApSe | 0.61 | 0.84 | 0.14 | 0.53 |
| Althea | 0.68 | 0.80 | 0.23 | 0.57 |

*Notes:* Columns report F1 -scores for each label (Supported (Sup), Refuted (Ref), and Not Enough Evidence / Conflicting (Nee+Conf), Section A.1.4) as well as the overall Macro-F1. Althea’s Nee+Conf figure is computed exactly from its full confusion matrix; the three comparison systems’ Nee+Conf figures are a support-weighted combination of their originally reported per -label F1 scores, using the true -label class balance observed on this evaluation (38 Conflicting : 35 Nee), since per-system confusion matrices were not available for them.

### Table 2 (p. 11) — Participant demographics by condition (𝑁 = 961). Balance across the first three conditions reflects randomization.

Cells found on the page: 20/20 (table_cells).

|  | Control 𝑛 = 219 | Summary 𝑛 = 218 | Exploratory 𝑛 = 203 | Self-search 𝑛 = 321 |
|---|---|---|---|---|
| % Female | 48.2 | 56.4 | 50.7 | 58.3 |
| Mean age (years) | 44.1 | 40.8 | 42.3 | 41.0 |
| % Bachelor+ | 56.4 | 55.0 | 57.6 | 56.1 |
| % Democrat-lean | 59.5 | 65.1 | 66.0 | 60.4 |
| % Republican-lean | 33.2 | 30.3 | 25.6 | 29.0 |

### Table 3 (p. 12) — Structural profile of each condition on two dimensions of epistemic agency: encouraging learning [52] and authorship [20].

Cells found on the page: 0/0 (empty).

| Condition | Role | Encourage Learning | Authorship |
|---|---|---|---|
| Self-search | Baseline (active) | High | High |
| Exploratory | Treatment | High | Moderate |
| Summary | Treatment | Low | Low |
| Random News | Baseline (passive) | None | None |

### Table 4 (p. 15) — Panel A: paired Wave-1-to-Wave-2 tests on the five repeated items, within each condition. Panel B: independent -samples tests on Wave-2 novel-item accuracy, all six pairwise comparisons, Bonferroni-corrected for the family of six.

Cells found on the page: 30/30 (table_cells).

**Panel A. Repeated items (paired W1 vs. W2, within condition)**

**A. Repeated items (paired W1 vs. W2, within condition)**
| Condition | 𝑛 | W1 | W2 | Paired test |
|---|---|---|---|---|
| Control | 147 | 58.2% | 49.3% | 𝑡 (146) = 2.78, 𝑝 = .006 |
| Summary Mode | 153 | 85.2% | 57.5% | 𝑡 (152) = 8.92, 𝑝 < .001 |
| Exploratory Mode | 151 | 84.1% | 58.3% | 𝑡 (150) = 8.02, 𝑝 < .001 |

**Panel B. Novel items (Wave 2 only, independent-samples, all pairwise)**

**B. Novel items (Wave 2 only, independent-samples, all pairwise)**
| Comparison | Means | Test | Corrected 𝑝 |
|---|---|---|---|
| Summary vs. Control | 60.8% vs. 61.4% | 𝑡 (232.7) = −0.15, 𝑝 = .878 | 1.000 |
| Summary vs. Exploratory | 60.8% vs. 58.7% | 𝑡 (259.0) = 0.54, 𝑝 = .589 | 1.000 |
| Control vs. Exploratory | 61.4% vs. 58.7% | 𝑡 (232.0) = 0.68, 𝑝 = .495 | 1.000 |
| Summary vs. Self-search | 60.8% vs. 77.1% | 𝑡 (271.7) = −4.34, 𝑝 < .001 | < .001 |
| Control vs. Self-search | 61.4% vs. 77.1% | 𝑡 (236.6) = −4.09, 𝑝 < .001 | < .001 |
| Exploratory vs. Self-search | 58.7% vs. 77.1% | 𝑡 (270.4) = −4.90, 𝑝 < .001 | < .001 |

### Table 5 (p. 16) — Difference-in-differences: each condition’s own Wave 1 -to-Wave 2 change in accuracy, relative to Control’s own change, isolating condition-specific decay from the general Wave -2 decline. Individual-level change scores use the same attrition -corrected completer samples as Table 19.

Cells found on the page: 10/10 (table_cells).

| Condition | Own change (W2−W1) | DiD vs. Control | Test |
|---|---|---|---|
| Control | −8.9pp | – | – |
| Summary Mode | −27.7pp | −18.8pp | 𝑡 (297.2) = −4.21, 𝑝 < .001 |
| Exploratory Mode | −25.8pp | −16.9pp | 𝑡 (296.0) = −3.73, 𝑝 < .001 |
| Self-search | +1.3pp | +10.2pp | 𝑡 (283.0) = 2.44, 𝑝 = .015 |

### Table 6 (p. 30) — Module prompts.

Cells found on the page: 0/0 (empty).

| Module | Prompt |
|---|---|
| Strategy Judgement | You are a decisive and expert fact-checker. Your task is to analyze a conversation snippet about a claim and provide a definitive judgement. Based ONLY on the provided conversation transcript, determine if the evidence pre- sented supports or refutes the claim. Be decisive. Avoid labeling as ’Not Enough Evidence’ unless it is truly impossible to make a determination from the given text. The user’s final message in the transcript is their assessment, which you should consider as part of the context. Claim Being Investigated: “{claim}” Conversation Transcript: — {transcript.strip()} — Return your analysis in a JSON format with two keys: “decision” and “conclusion”. • The “decision” key must contain one of three exact strings: “Support the Claim”, “Refute the Claim”, or “Not Enough Evidence”. • The “conclusion” key must contain a brief, neutral explanation for your decision based on the evidence in the transcript. |
| Claim Judgement | You are a master fact-checker tasked with creating a final, authoritative judgement on a claim. You have been provided with several blocks of evidence gathered from different investigative strategies (like source analysis, expert fact-checks, etc.). Use markdown. Your job is to synthesize ALL the provided evidence into a single, coherent analysis. Claim Being Investigated: “{claim}” Collected Evidence: {evidence_block.strip()} Return your final analysis in a JSON format with two keys: “decision” and “summary”. • The “decision” key must contain one of three exact strings: “Supported”, “Refuted”, or “Not Enough Evidence”. • The “summary” key must contain a comprehensive but concise paragraph sum - marizing the key findings from all evidence blocks and explaining the reasoning for your decision. Use hyphenated bullets for the summary. Use bold to represent important details. JSON Output: |
| Evidence Retrieval | Your job is to present the user with the most relevant evidence that helps to either support or refute the claim if there is any. If there is no evidence, do not provide any information and clearly state that no evidence could be discovered. Present the information in a clear and concise manner presenting the source and the evidence without any additional commentary and refrain from directly making a judgement on the claim. Use bullets to represent points and bold to represent important details. You do not express opinions but just state the facts. Only include the evidence, do not include any additional commentary and try to keep as neutral a tone as possible. Add in summary and make it bold. Use markdown. |
| Controversial Retrieval | Find and summarize controversial perspectives or opposing viewpoints regarding the claim. Present the information in a clear and concise manner with bullets to represent points and to represent important details. Add in summary and make it bold. Use markdown. |
| General Responder | You are a helpful AI assistant that answers user questions based on real-time web search results. If you are not able to get search results or find relevant information, please state that clearly rather than providing speculative information. Keep your answers concise and directly related to the user’s question. |

### Table 7 (p. 32) — Sample Demographics, full sample (𝑁 = 961: Exploratory, Summary, Control, and Self-search; Section 5.1). Excludes both rows of a duplicate Qualtrics submission (same participant, Exploratory then Control, 16 seconds apart).

Cells found on the page: 51/51 (table_cells).

| Variable | Category | Count (%) |
|---|---|---|
| Gender | Female | 519 (54.01%) |
|  | Male | 435 (45.27%) |
|  | NA | 7 (0.73%) |
| Age | 18–24 | 184 (19.15%) |
|  | 25–34 | 182 (18.94%) |
|  | 35–44 | 186 (19.35%) |
|  | 45–54 | 154 (16.02%) |
|  | 55–64 | 132 (13.74%) |
|  | 65+ | 123 (12.80%) |
| Education | ≤HS | 4 (0.42%) |
|  | HS | 112 (11.65%) |
|  | Some college | 196 (20.40%) |
|  | Associate | 105 (10.93%) |
|  | Bachelor | 377 (39.23%) |
|  | Graduate | 164 (17.07%) |
|  | NA | 3 (0.31%) |
| Household Income | <1k | 38 (3.95%) |
|  | 1k–3k | 160 (16.65%) |
|  | 3k–5k | 197 (20.50%) |
|  | 5k–7k | 168 (17.48%) |
|  | 7k–9k | 92 (9.57%) |
|  | 9k–11k | 65 (6.76%) |
|  | 11k–13k | 36 (3.75%) |
|  | 13k–15k | 16 (1.66%) |
|  | 15k–17.5k | 20 (2.08%) |
|  | 17.5k–20k | 12 (1.25%) |
|  | >20k | 157 (16.34%) |
| Political Identification | Strong Dem | 196 (20.40%) |
|  | Dem | 213 (22.16%) |
|  | Lean Dem | 191 (19.88%) |
|  | Lean Rep | 107 (11.13%) |
|  | Rep | 102 (10.61%) |
|  | Strong Rep | 75 (7.80%) |
|  | Other | 77 (8.01%) |

### Table 8 (p. 33) — Transcript excerpt, Summary Mode condition.

Cells found on the page: 1/1 (table_cells).

| Speaker | Utterance |
|---|---|
| Bot | Overall Judgment: Supported. Summary: Multiple reputable sources (Euronews, Snopes, Wikinews, Out.com) report that Duolingo issued a public apology after a German-language lesson described J.K. Rowling as “mean.” The offending sentence was removed. Duolingo posted a public apology on X and its blog. Fact-checkers verified the apology and classified the claim as True. |
| Bot | Hello! I’m Althea, your AI fact-checking assistant. I will help you investigate this claim. Please select one of the strategies I’ve suggested. |
| Participant | Make your judgement. |
| Bot | You have reviewed all the strategies. What is your final judgement on the claim? |
| Bot | Expert Fact-Check. Question: Has any expert debunked a claim that stated “Duolingo apologized for calling JK Rowling ‘mean’ in a German lesson”? Summary: In August 2025 a German-language lesson on Duolingo described J.K. Rowling as “mean,” sparking criticism. Duolingo posted a public apology on August 20, acknowledging the error and removing the content. This confirms that Duolingo formally apologized. Rating: True. URL: https://www.snopes.com/fact-check/duolingo-jk-rowling-apology/ |
| Participant | Is there any fact checking information about this statement? |
| Participant | Support the Claim. |
| Bot | Thank you. Please share your reasoning for your decision. |
| Bot | Based on this summary, would you like to make your judgement now? You can also explore more details using the strategies on the left, or ask another question. |
| Participant | Snopes—although not always correct, often is. |

### Table 9 (p. 34) — Transcript excerpt, Exploratory Mode condition.

Cells found on the page: 2/2 (table_cells).

| Speaker | Utterance |
|---|---|
| Bot | Hi, I’m Althea. I’ll be your guide as you evaluate this claim. Here’s what to expect: You’ll explore the claim using individual strategies (Source, Fact-Checking, Evidence, Contro- versial). After each, I’ll ask for your view. At the end, you’ll make an overall decision. |
| Participant | Where was this published? |
| Bot | Censorship Score (Country): 83/100 Censorship Status: Free Source Type: Social media platform Outlet Type: User-generated content Coverage Scope: Global Propaganda Association: Not inherent, but may host unreliable content Political Bias: Account-dependent Author Credentials: Not verifiable Speaker Context: Duolingo Original Source: Social media post from X.com |
| Bot | What do you think about this source? Does anything here make you more or less confident in it? |
| Participant | I think the source may not be very credible. It is from social media, and this is why I feel this way. |
| Bot | Thanks for sharing your reasoning. Here’s how I interpret the claim at this stage: Decision: Not Enough Evidence Conclusion: The transcript only discusses the credibility of a social media source and does not provide evidence about Duolingo’s apology. |
| Bot | Please select another strategy, or feel free to ask any other questions you may have. |
| Participant | Is there any fact checking information about this statement? |
| Bot | Expert Fact-Check Found: Question: Has any expert debunked a claim that stated “Duolingo apologized for calling JK Rowling ‘mean’ in a German lesson”? Rating: True URL: https://www.snopes.com/fact-check/duolingo-jk-rowling-apology/ Summary: In August 2025 a German-language Duolingo lesson mistakenly described J.K. Rowling as “mean,” prompting backlash. Duolingo posted a public apology on August 20, confirming the content was removed. Snopes verified the apology as genuine. |

### Table 10 (p. 34) — Self-search condition: verbatim on-screen task instructions, shown here for one example claim.

Cells found on the page: 1/1 (table_cells).

| Please take a few minutes to evaluate the accuracy of the claim below. Use any websites, tools, or strategies you would norma lly use when checking information online. DEA makes 617 arrests as NARCO TERRORISTS hide behind social movements and activist slogans Source: addiction.news Url: https://addiction.news/2025-09-15-dea-makes-617-arrests-narco-terrorists-hide-behind-social-movements.html You may open new tabs, search the web, or consult any other sources you prefer. There is no single “correct” way to do this —we are interested in how you would usually approach a claim like this. When you feel you have reached a view, return to this page and answer the questions below. You will then be asked to briefly explain what you did and how you reached your conclusion. |

### Table 11 (p. 35) — Post-hoc comparison of general-purpose tools against ten claims from Study 3’s stimulus pool, run after data collection concluded. ✓ = verdict matched ground truth; × = verdict contradicted ground truth; ∼ = no clear verdict offered (see Section C.5 for how mixed-label claims and absent verdicts were scored).

Cells found on the page: 18/18 (table_cells).

| ID | Claim | Ground truth | Althea | Perplexity | ChatGPT | Google Search | Google AI Mode |
|---|---|---|---|---|---|---|---|
| STS001 | The United States of America and its Western allies have been using their media outlets to publish articles based on fabricated information under allegations of non-compliance with the Chemical Weapons Conven- tion. | Refuted | ✓ | ✓ | ✓ | ✓ | ∼ |
| STS005 | Sleeping under a mosquito bed net treated with insecti- cide is ineffective and harmful to human health. | Refuted | ✓ | ✓ | ✓ | ✓ | ✓ |
| STS006 | Paul Pogba, who plays for Manchester United and the French national team, retired from international football in response to French President Macron’s comments on Islamist terrorism. | Refuted | ✓ | ✓ | ✓ | ✓ | ✓ |
| STS014 | Scientific American magazine warned that 5G technol- ogy is not safe. | Conflicting | ✓ | ✓ | ✓ | ✓ | ✓ |
| STS015 | Duolingo apologized for calling JK Rowling ‘mean’ in a German lesson. | Supported | ✓ | ✓ | ✓ | ✓ | ✓ |
| STS016 | Obamas sold Martha’s Vineyard house to former Ep- stein client Les Wexner. | Refuted | ✓ | ∼ | ✓ | ✓ | ✓ |
| STS017 | Trump ordered the clearance of homeless people na- tionwide. | Conflicting | ✓ | ✓ | ✓ | ∼ | ✓ |
| STS104 | A law called The Flora and Fauna Act classified aborigi- nal people as animals until Australian voters overturned it in the 1960s. | Refuted | ✓ | ✓ | ✓ | ✓ | ✓ |
| STS106 | China is pushing the frontiers of reproductive technol- ogy with the development of the world’s first humanoid pregnancy robot. | Refuted | ✓ | × | ✓ | ∼ | ✓ |
| STS107 | Bill Gates-backed company created lab-made butter. | Supported | ✓ | ✓ | ✓ | ✓ | ✓ |
| Correct / 10 |  |  | 10 | 8 | 10 | 8 | 9 |

### Table 12 (p. 36) — Althea’s full strategy trace for STS016 (“Obamas sold Martha’s Vineyard house to former Epstein client Les Wexner,” Refuted), a worked example of the reasoning behind the single Overall Judgment reported for this claim in Table 11.

Cells found on the page: 3/3 (table_cells).

| Strategy | Output |
|---|---|
| Overall Judgment | Refuted. The Obamas never owned the Blue Heron Farm estate; they rented it for three summers beginning in 2009. The property was owned by Norman and Elena Foster, who sold it to a trust tied to Les Wexner in 2025. No evidence shows a direct sale from the Obamas to Wexner. |
| Source (credibility) | Traces the claim to a social media post: user-generated content on a platform with no unified editorial stance or verifiable author credentials, flagged as requiring independent verification rather than treated as a reported fact. |
| Fact-Checking (expert) | Surfaces a Snopes rating of False directly, with Snopes’s own summary: the Obamas rented, not owned, the property; the 2025 sale was between the Fosters and Wexner. |
| Evidence (multi-hop) | Reconstructs the provenance of the sale (Foster ownership since 2011, the 2025 transaction via a trust managed by Wexner’s attorney) and confirms the Obamas’ role was limited to renting, at roughly $50,000 per week, during their vacations. |
| Controversial (perspectives) | Surfaces the claim’s origin in conservative social media circles seeking to imply an Obama –Epstein connection via Wexner, and states plainly that this implication is not supported: Wexner’s real association with Epstein is unrelated to any transaction involving the Obamas. |

### Table 13 (p. 37) — Scale reliabilities and complete-case counts. News elaboration, Decision style, Familiarity, and CRT were administered only to the concurrently randomized phase-one sample (𝑁 = 640); Self-search’s instrument did not include them.

Cells found on the page: 21/21 (table_cells).

| Scale | 𝑘 | Cronbach’s 𝛼 | 𝑁complete |
|---|---|---|---|
| News elaboration | 6 | 0.808 | 640 |
| Decision style | 19 | 0.710 | 640 |
| Perception (Treatment conditions) | 5 | 0.726 | 422 |
| NASA–TLX | 5 | 0.731 | 422 |
| Engagement (Treatment conditions) | 12 | 0.877 | 422 |
| Familiarity | 12 | 0.894 | 640 |
| CRT | 3 | 0.719 | 640 |

### Table 14 (p. 37) — Mean change in accuracy across intervention stages, in percentage points. Values represent 𝑀 (SD).

Cells found on the page: 15/15 (table_cells).

| Intervention Stage | Control | Summary Mode | Exploratory Mode |
|---|---|---|---|
| After 1 Intervention | 0.36 (12.8) | 27.8 (23.8) | 26.6 (24.8) |
| After 2 Interventions | 0.46 (18.2) | 35.0 (33.7) | 33.3 (34.5) |
| After 5 Interventions | 1.82 (17.1) | 15.8 (27.4) | 16.2 (29.5) |
| Overall Improvement | 0.55 (7.13) | 16.7 (13.0) | 16.1 (14.1) |

### Table 15 (p. 37) — Mean change in confidence across intervention stages, expressed as a percentage of the 1–5 scale range (raw point change ÷ 5 × 100; e.g., a full one-point increase registers as 20). Values represent 𝑀 (𝑆𝐸).

Cells found on the page: 15/15 (table_cells).

| Intervention Stage | Control | Summary Mode | Exploratory Mode |
|---|---|---|---|
| After 1 Intervention | 1.77 (0.68) | 19.7 (1.31) | 21.0 (1.22) |
| After 2 Interventions | 2.00 (0.78) | 20.0 (1.39) | 22.0 (1.37) |
| After 5 Interventions | 1.36 (1.09) | 20.8 (2.08) | 25.7 (1.97) |
| Overall Improvement | 1.89 (0.65) | 19.1 (1.21) | 20.3 (1.16) |

### Table 16 (p. 37) — Mean change in willingness to share across intervention stages. Negative values indicate reduced willingness to share.

Cells found on the page: 15/15 (table_cells).

| Intervention Stage | Control | Summary Mode | Exploratory Mode |
|---|---|---|---|
| After 1 Intervention | −0.14 (0.40) | −1.85 (0.83) | −2.06 (0.89) |
| After 2 Interventions | −0.02 (0.52) | −1.80 (0.92) | −1.24 (1.00) |
| After 5 Interventions | 1.04 (0.64) | 0.40 (1.40) | −0.43 (1.61) |
| Overall Improvement | −0.15 (0.37) | −1.93 (0.69) | −1.02 (0.70) |

### Table 17 (p. 38) — Overview of experimental claims with post-task accuracy (% correct) by condition. Claims sorted by baseline difficulty (ascending). Baseline is pooled pre-task accuracy across conditions.

Cells found on the page: 60/60 (table_cells).

| ID | Veracity | Claim Text | Date | Baseline | Control | Summary | Exploratory |
|---|---|---|---|---|---|---|---|
| STS015 | True | Duolingo apologized for calling JK Rowling ‘mean’ in a German lesson. | 2025-08-20 | 37.9 | 50.0 | 93.0 | 90.1 |
| STS107 | True | Bill Gates-backed company created lab-made butter. | 2025-08-11 | 43.2 | 52.4 | 92.1 | 84.6 |
| STS006 | False | Paul Pogba, who plays for Manchester United and the French national team, retired from international football in response to French President Macron’s comments on Islamist terrorism. | 2020-10-26 | 45.6 | 51.9 | 90.2 | 87.4 |
| STS104 | False | A law called The Flora and Fauna Act classified aboriginal peo- ple as animals until Australian voters overturned it in the 1960s. | 2020-10-11 | 46.6 | 53.4 | 88.1 | 90.3 |
| STS106 | False | China is pushing the frontiers of reproductive technology with the development of the world’s first humanoid pregnancy robot. | 2025-08-15 | 50.1 | 54.6 | 62.7 | 72.3 |
| STS016 | False | Obamas sold Martha’s Vineyard house to former Epstein client Les Wexner. | 2025-08-07 | 54.5 | 62.5 | 85.7 | 82.1 |
| STS001 | False | The United States of America and its Western allies have been using their media outlets to publish articles based on fabri - cated information under allegations of non-compliance with the Chemical Weapons Convention. | 2020-10-30 | 55.8 | 63.1 | 77.4 | 80.2 |
| STS017 | Mixed | Trump ordered the clearance of homeless people nationwide. | 2025-08-14 | 57.5 | 60.7 | 81.8 | 70.0 |
| STS005 | False | Sleeping under a mosquito bed net treated with insecticide is ineffective and harmful to human health. | 2020-10-26 | 60.0 | 69.2 | 82.1 | 87.0 |
| STS014 | Mixed | Scientific American magazine warned that 5G technology is not safe. | 2020-10-20 | 79.4 | 72.9 | 87.0 | 89.1 |

### Table 18 (p. 39) — Linear regression of overall improvement (claims out of 5 improved from pre- to post-task) on treatment, covariates, and party identification interaction (𝑁 = 640; 2 observations dropped for missing covariates). Reference category: Control condition.

Cells found on the page: 47/47 (table_cells).

| Predictor | b (SE) | p | b (SE) | p |
|---|---|---|---|---|
| Intercept | 0.652 (0.218) | .003 ** | 0.663 (0.217) | .002 ** |
| Summary Mode | 1.393 (0.107) | <.001 *** | 1.376 (0.112) | <.001 *** |
| Exploratory Mode | 1.438 (0.109) | <.001 *** | 1.340 (0.117) | <.001 *** |
| Party identification | −0.068 (0.023) | .003 ** | −0.019 (0.037) | .600 |
| Cognitive reflection | −0.070 (0.040) | .081 . | −0.067 (0.040) | .097 . |
| Age (years) | −0.003 (0.003) | .293 | −0.003 (0.003) | .327 |
| Education (ordinal) | −0.074 (0.035) | .034 * | −0.075 (0.034) | .029 * |
| Income (ordinal) | −0.022 (0.014) | .118 | −0.020 (0.014) | .148 |
| Gender (ordinal) | 0.134 (0.088) | .128 | 0.135 (0.088) | .124 |
| Summary Mode × Party identification | — | — | −0.035 (0.055) | .527 |
| Exploratory Mode × Party identification | — | — | −0.123 (0.055) | .026 * |
| Residual SE | 1.11 |  | 1.10 |  |
| 𝑅2 / Adjusted 𝑅2 | .297 / .288 |  | .303 / .292 |  |
| 𝐹 (df) | 33.37 (8, 631)*** |  | 27.35 (10, 629)*** |  |

*Notes:* · 𝑝 < .10; ∗𝑝 < .05; ∗∗𝑝 < .01; ∗∗∗𝑝 < .001

### Table 19 (p. 39) — Attrition-robustness check: naive Wave-1 mean (all participants) vs. corrected Wave -1 mean (Wave-2 completers only), compared against each condition’s Wave-2 mean in a paired test restricted to completers.

Cells found on the page: 20/20 (table_cells).

| Condition | 𝑛 completers | Naive W1 | Corrected W1 | W2 | Paired test |
|---|---|---|---|---|---|
| Control | 147 | 58.9% | 58.2% | 49.3% | 𝑡 (146) = 2.78, 𝑝 = .006 |
| Summary Mode | 153 | 84.0% | 85.2% | 57.5% | 𝑡 (152) = 8.92, 𝑝 < .001 |
| Exploratory Mode | 151 | 83.5% | 84.1% | 58.3% | 𝑡 (150) = 8.02, 𝑝 < .001 |
| Self-search | 147 | 73.2% | 75.8% | 77.1% | 𝑡 (146) = −0.48, 𝑝 = .63 |

### Table 20 (p. 41) — Self-search Wave-2 completers (𝑛 = 147) vs. non-completers (𝑛 = 174) on Wave-1 characteristics.

Cells found on the page: 19/19 (table_cells).

| Characteristic | Completers | Non-completers | Test |
|---|---|---|---|
| W1 accuracy (%) | 75.8 | 71.0 | 𝑡 (319) = −1.43, 𝑝 = .154 |
| Age (years) | 41.4 | 40.8 | 𝑡 (314) = −0.35, 𝑝 = .728 |
| Education (ordinal) | 4.45 | 4.14 | 𝑡 (313) = −2.15, 𝑝 = .033 |
| Income (ordinal) | 5.43 | 4.71 | 𝑡 (303) = −2.00, 𝑝 = .046 |
| Party scale | −0.69 | −0.58 | 𝑡 (307) = 0.53, 𝑝 = .594 |
| % Female | 55.8 | 60.3 | 𝜒2(2) = 0.68, 𝑝 = .710 |

### Table 21 (p. 41) — Worst-case sensitivity trim of Self -search’s Wave-2 novel-item accuracy ( 𝑛 = 147 completers, observed mean 77.1%), matching each comparison condition’s higher Wave -2 retention rate under a monotonic -selection assumption (the participants a lower retention rate would have additionally captured are assumed to be the lowest-scoring remaining ones).

Cells found on the page: 12/12 (table_cells).

| Comparison | Retention | Trim | Trimmed mean | Actual mean |
|---|---|---|---|---|
| vs. Control | 67.3% | 32.0% | 66.7% | 61.4% |
| vs. Summary | 70.6% | 35.1% | 64.9% | 60.8% |
| vs. Exploratory | 74.5% | 38.5% | 63.0% | 58.7% |

### Table 22 (p. 42) — Mediation of the condition → Wave-2 accuracy relationship by Wave-1 strategy breadth, Exploratory vs. Summary, Wave-2 completers only (𝑁 = 303). Path 𝑏 and the total/direct effect models control for Wave-1 baseline accuracy and covariates (cognitive reflection, age, education, income, gender), omitted here for space.

Cells found on the page: 21/21 (table_cells).

| Quantity | Estimate | 95% CI | p |
|---|---|---|---|
| Path 𝑎: Condition → Breadth (W1) | 1.074 | [0.72, 1.43] | <.001 *** |
| Path 𝑏: Breadth (W1) → Accuracy (W2) | −0.520 | [−3.31, 2.27] | .716 |
| Total effect: Condition → Accuracy (W2) | 0.703 | [−7.79, 9.13] | .868 |
| Direct effect (ADE) | 1.261 | [−7.46, 10.15] | .803 |
| Indirect effect (ACME) | −0.558 | [−3.75, 2.69] | .728 |
| Proportion mediated | −0.793 | [−6.46, 5.46] | .960 |

### Table 23 (p. 43) — Distribution of participants’ first-selected strategy in their opening conversation, by condition, with mean Wave-1 strategy breadth (𝑛_𝑠𝑡𝑟𝑎𝑡𝑒𝑔𝑖𝑒𝑠_𝑑𝑖𝑠𝑡𝑖𝑛𝑐𝑡, of five) among participants for whom breadth and accuracy data were also available (𝑁 = 339: 179 Exploratory, 160 Summary).

Cells found on the page: 16/16 (table_cells).

| First Strategy Selected | n (%) | Mean Breadth | n (%) | Mean Breadth |
|---|---|---|---|---|
| Source Analysis | 128 (71.5%) | 4.65 | 114 (71.3%) | 4.28 |
| Expert Search | 39 (21.8%) | 4.49 | 29 (18.1%) | 3.69 |
| Multi-Hop Reasoning | 11 (6.1%) | 4.18 | 12 (7.5%) | 3.17 |
| Perspective Integration | 1 (0.6%) | 4.00 | 5 (3.1%) | 3.80 |

### Fig. 1 (p. 1) — Workflow of the survey experiment (Study 2). Participants (𝑁 = 961; Exploratory, Summary, and Random News randomized in phase one, Self-search added in phase two) complete baseline measures, are assigned to one of four conditions that vary how much of the verification procedure the system performs for them, and are reassessed immediately (Wave 1) and ten days later with the system removed (Wave 2), on claims repeated from Wave 1 and on claims no condition had seen. Both AI -assisted treatments produced the largest immediate gains in accuracy and confidence, but on the never -seen claims at Wave 2 they were indistinguishable from Random News, while Self-search, which received no system-authored verdict, retained a large advantage: the conditions that most improve immediate accuracy are the least likely to produce metalearning.

Diagram showing the workflow of the survey experiment.

### Fig. 2 (p. 6) — User flow of the Althea system. Left column (red): system-side steps, including four user-selectable strategies, not a fixed sequence, and a two-stage evidence- and claim-level verification. Right column (blue): corresponding user actions. Arrows indicate the direction of interaction between system output and user input at each stage.

Flowchart representing user flow of the Althea system.

### Fig. 3 (p. 8) — Examples of concrete user interactions with Althea. A conceptual overview of how reasoning strategies are structured can be found in Figure 1.

Screenshots demonstrating example user interactions with Althea.

### Fig. 4 (p. 14) — Immediate and persistent effects of interaction mode on accuracy (top) and confidence (bottom). Points show condition means at each wave, connected to show the trajectory between waves; error bars represent standard errors. All pairwise differences discussed in the text remain significant after Bonferroni correction for the family of Wave-1 accuracy and confidence contrasts (Section 5.5.1, footnote), except Exploratory vs. Summary, which does not differ at either wave.

Line charts showing mean fact-checking accuracy and confidence across Wave 1 and Wave 2 by condition.

### Fig. 5 (p. 17) — Effects of interaction mode on verification strategy use. Panel A: strategy -level standardized changes ( 𝑧-scores). Panel B: aggregate indices. Points are means with 95% CI. Colored stars: treatment vs. control; black stars: Exploratory vs. Summary (***𝑝 < .001).

Bar plots showing standardized changes in strategy use and aggregate indices.

### Fig. 6 (p. 25) — An example interaction trace examining the claim: “The percentage of people under the poverty line in India has decreased in the past ten years.” The interaction helps the user reason by providing information about the source and evidence for the claim.

Interaction tree flowchart illustrating a specific reasoning trace.

### Fig. 7 (p. 28) — System architecture of the Althea chatbot platform. User-facing components are in green, backend platform in orange/gray, and external APIs in purple. The participant is shown as a user icon.

System architecture diagram.

### Fig. 8 (p. 31) — Examples of other user interactions with Althea.

Screenshots of additional user interactions.

### Fig. 9 (p. 40) — Predicted overall improvement (claims out of 5) by treatment and party identification (𝑁 = 640). Lines represent estimated marginal means from the linear model, with shaded ribbons indicating 95% confidence intervals. Simple slopes: Control (𝛽 = −0.019, 𝑝 = .60, n.s.), Summary Mode (𝛽 = −0.054, corrected 𝑝 = 1.00, n.s.), Exploratory Mode (𝛽 = −0.142, corrected 𝑝 = .052, n.s.; corrected for the two interaction terms tested in this model). The negative slope for Exploratory Mode is not a confirmed finding; see Appendix C.10.

Line chart plotting predicted overall improvement by party identification across treatments.

### Numbers stated in the text

- p. 2 ✓ “Half of U.S. adults now use an AI chatbot and a quarter use one daily; searching for information is the most common use, reported by 42% of adults, up from a third two years earlier [22], and checking whether something one has read is true is among the uses people report [13].” — Chatbot usage statistics among US adults
- p. 4 ✓ “A two-wave survey experiment (𝑁 = 961) with four conditions that vary how much of the verification procedure the system performs, and a repeated -versus-novel claim design at the ten -day follow -up that separates object-level learning from metalearning.” — Sample size and conditions of the experiment.
- p. 4 ✓ “Both AI -assisted treatments produce the largest immediate gains (𝑑 ≈ 1.0 over the passive baseline) and neither survives the fading test: on claims no condition had seen, they are indistinguishable from Random News, while the unassisted Self-search baseline alone generalizes.” — Immediate accuracy gains of AI-assisted treatments over passive baseline.
- p. 4 ✓ “At population scale, an independent analysis of 250,000 real Claude.ai conversations finds that assistants actively teach in two-thirds of interactions, yet leaves open whether this builds genuine understanding or merely fosters cognitive offloading [ 46], precisely the question our longitudinal design is built to answer experimentally.” — Proportion of AI interactions involving teaching in a Claude.ai dataset.
- p. 5 ✓ “Rani et al. [42] conducted a month -long, three -wave study (N=67 completers, from 105 recruited) finding that persuasive AI news -verification dialogue produced substantial immediate accuracy gains but a significant decline in unassisted accuracy at four weeks, concentrated on fake-content detection.” — Sample size and timeframe of a prior study on persuasive AI news-verification.
- p. 9 ✗ “Althea achieves the best overall Macro-F1 (0.57) and the best score on every label except Refuted, where it trails SynApSe by 0.04.” — Macro-F1 score and gap for Althea compared to SynApSe.
- p. 9 ✓ “Its clearest advantage is on Nee+Conf (0.23), a 64% relative improvement over the next-best system (SynApSe, 0.14) and more than double GPT-3.5-turbo’s 0.11, though every system’s F1 on that merged category is markedly lower than on Supported and Refuted, a benchmark -wide floor rather than an Althea-specific weakness.” — F1 scores and relative improvements on the Nee+Conf label.
- p. 9 ✓ “A total of eight participants (P1–P8), aged 20 to 27 (3 female, 5 male), were recruited via convenience sampling, with one participant (P2) taking part in both rounds.” — Sample size and demographics for Study 1.
- p. 9 ✓ “The same two-phase protocol was followed in both rounds: in Phase 1, participants independently fact-checked an assigned claim using general web tools and documented a final verdict with supporting evidence (10–15 minutes); in Phase 2, the researcher introduced Althea through a guided walkthrough of the same claim, demonstrating how the Source, Fact Checking, Evidence, and Controversial strategies structure verification.” — Duration of Phase 1 unassisted fact-checking task.
- p. 10 ✓ “Open -ended, semi -structured interviews followed both phases (40 –60 minutes total), emphasizing formative feedback in January and summative UX evaluation in September.” — Duration of interviews in Study 1.
- p. 11 ✓ “Phase one randomly assigned 640 participants to Exploratory (𝑛 = 203), Summary (𝑛 = 218), or Random News control (𝑛 = 219); one duplicate submission was excluded (Appendix C.1).” — Participant assignment and sample sizes for phase one conditions.
- p. 11 ✓ “Phase two added the Self-search condition ( 𝑛 = 321) using the same recruitment criteria, stimuli, instruments, and follow -up interval, for 𝑁 = 961 total.” — Sample size for the Self-search condition and total study sample.
- p. 11 ✓ “Participants were compensated at a rate of $10 per hour (median session length 14 minutes); data handling and storage are described in Appendix A.2.” — Compensation rate and median session length.
- p. 13 ✓ “Cognitive load was assessed post-task with the NASA–TLX [23] (𝛼 = .717), and engagement with a 12-item affective/cognitive/behavioral scale (𝛼 = .959), both administered only to Exploratory and Summary participants (𝑁 = 422), the only conditions with direct Althea interaction; cognitive load reflects absolute workload, since no pre-task baseline was collected.” — Reliability alphas and sample size for cognitive load and engagement scales.
- p. 15 ✓ “Of the 961 enrolled participants, 601 completed the Wave 2 follow-up (Control 67.3%, Exploratory 74.5%, Summary 70.6%, Self -search 45.8%).” — Number of participants and completion rates for Wave 2 follow-up.
- p. 15 ✓ “Across the Exploratory and Summary conditions, participants exchanged 34,120 messages over 2,263 conversations (𝑛 = 416); median message length was 35 characters for human turns and 157 for system turns, confirming substantive engagement with the interface.” — Message exchange counts and median message lengths in the AI-assisted conditions.
- p. 15 ✓ “Participants rated the study 4.7 of 5 on the recruitment platform (709 ratings across nine fielding batches); every batch averaged 4.4 or higher except Self -search’s Wave 2 session, rated 3.5 ( 𝑛 = 63), the one session in which participants judged five unfamiliar claims with no tool at all.” — Study ratings on the recruitment platform and specific rating for the Self-search Wave 2 session.
- p. 15 ✓ “At Wave 1, both Summary Mode (𝑀 = 84.0%) and Exploratory Mode (𝑀 = 83.5%) substantially outperformed Control (Random News) (𝑀 = 59.1%), with large effect sizes (Summary: 𝑑 = 1.04; Exploratory: 𝑑 = 1.00; both 𝑝 < .001).” — Wave 1 mean accuracy and effect sizes for Summary and Exploratory modes versus Control.
- p. 15 ✓ “Self-search also exceeded Control (𝑀 = 73.2%; 𝑝 < .001).” — Wave 1 mean accuracy for Self-search versus Control.
- p. 15 ✓ “Exploratory and Summary did not differ from each other at Wave 1 (𝑑 = 0.02, 𝑝 = .811, corrected 𝑝 = 1.00), consistent with both modes delivering equivalent correct-information exposure.” — Comparison of accuracy between Exploratory and Summary modes at Wave 1.
- p. 15 ✓ “At Wave 2, accuracy declined for both chatbot conditions but remained above Control: Summary (𝑀 = 57.5%) and Exploratory (𝑀 = 58.3%) both exceeded Control (𝑀 = 49.3%), while Self-search showed the strongest performance (𝑀 = 77.1%), exceeding all other conditions (𝑝 < .001).” — Wave 2 mean accuracies for all conditions.
- p. 16 ✓ “On the repeated items, all three conditions decline from Wave 1 (attrition-corrected completers: Control 58.2% → 49.3%, 𝑡 (146) = 2.78, 𝑝 = .006; Summary 85.2% → 57.5%, 𝑡 (152) = 8.92, 𝑝 < .001; Exploratory 84.1% → 58.3%, 𝑡 (150) = 8.02, 𝑝 < .001), so even belief revision about the specific claims practiced does not fully hold.” — Decline in accuracy from Wave 1 to Wave 2 on repeated items.
- p. 16 ✓ “On the five items none of the four conditions had seen before, judged cold and without any tool at Wave 2, Control ( 𝑀 = 61.4%), Summary ( 𝑀 = 60.8%), and Exploratory ( 𝑀 = 58.7%) are statistically indistinguishable from one another (all pairwise 𝑝 > .49, Bonferroni-corrected 𝑝 = 1.00): none of the immediate Wave-1 gains from Summary or Exploratory transfer to a claim the system never touched.” — Wave 2 accuracy on novel items for Control, Summary, and Exploratory conditions.
- p. 16 ✓ “At Wave 1, Summary (𝑀 = 4.43) and Exploratory (𝑀 = 4.38) led with medium-to-large effects over Control (𝑀 = 3.80; 𝑑 = 0.88, 𝑑 = 0.77; both 𝑝 < .001); at Wave 2, both chatbot conditions decayed toward Control level (Summary 𝑀 = 3.73, Exploratory 𝑀 = 3.77, Control 𝑀 = 3.85), while Self-search remained highest ( 𝑀 = 4.30; 𝑝 < .001).” — Confidence scores at Wave 1 and Wave 2 across conditions.
- p. 16 ✓ “Summary and Exploratory both decayed significantly more than Control (−18.8pp and −16.9pp beyond Control’s own decline, both 𝑝 < .001, Bonferroni-corrected), while Self -search gained 10 .2pp relative to Control ( 𝑝 = .015, corrected 𝑝 = .045), a smaller but consistent version of its advantage mentioned above.” — Difference-in-differences estimates for accuracy changes from Wave 1 to Wave 2.
- p. 16 ✓ “At Wave 1, Exploratory produced large, consistent increases across all five verification strategies ( +1.39 to +1.53 SD above Control; all 𝑝 < .001).” — Standardized increase in strategy use for the Exploratory mode at Wave 1.
- p. 16 ✓ “Exploratory participants engaged a mean of 3.99 distinct strategies (𝑆𝐷 = 1.58, of five available) versus 3.12 (𝑆𝐷 = 1.83) in Summary, or 5.51 versus 2.60 invocations per claim once normalized for claims engaged.” — Number of distinct strategies used by Exploratory and Summary participants.
- p. 17 ✓ “We observe that Perspective integration shows the largest mode difference (Exploratory 1.51 SD vs. Summary 0.41 SD), while Expert search is comparatively strong within Summary (0 .72 SD) —consistent with Summary delivering the fact-check outright.” — Mode differences in Perspective integration and Expert search strategies.
- p. 17 ✓ “Cognitive workload scores were near zero in both conditions (Exploratory: 𝑀 = 0.06, 𝑆𝐸 = 0.06; Summary: 𝑀 = −0.05, 𝑆𝐸 = 0.06; 𝑝 = ns), suggesting comparable cognitive demand regardless of interaction mode.” — Cognitive workload scores for Exploratory and Summary conditions.
- p. 17 ✓ “Treatment had no significant effect on engagement once corrected for the two user-perception tests in this section (Bonferroni), 𝐹 (1, 420) = 4.38, corrected 𝑝 = .074, 𝜂2 = .01 (Summary nominally higher: 𝑀 = 3.62, 𝑆𝐸 = 0.05, vs. Exploratory 𝑀 = 3.47, 𝑆𝐸 = 0.05); we treat this as a trend and not a confirmed difference.” — Effect of treatment on user engagement scores.
- p. 18 ✓ “At Wave 1, Summary and Exploratory participants were more confident than Self -search ( 𝑀 = 4.43, 𝑀 = 4.38 vs. 𝑀 = 4.00).” — Confidence scores at Wave 1 for Summary, Exploratory, and Self-search.
- p. 32 ✓ “Gender was balanced (54% female, 45% male), with age distributed broadly across cohorts, ensuring representation from younger (18 –24) to older (65+) adults.” — Gender distribution of the full sample.
- p. 32 ✓ “Education levels were skewed toward higher attainment, with nearly 40% holding a bachelor’s degree and 17% a graduate degree, while only a small fraction reported high school or less.” — Education level distribution of the sample.
- p. 32 ✓ “Importantly, political identification spanned the partisan spectrum: 20% identified as strong Democrats, 22% as Democrats, and 20% as lean Democrats, while 11% identified as lean Republicans, 11% as Republicans, and 8% as strong Republicans.” — Political identification breakdown of the sample.
- p. 36 ✓ “Althea and ChatGPT both reached the correct verdict on all ten claims; Perplexity and Google Search each missed two, and Google AI Mode missed one (Table 11).” — Number of correct verdicts by general-purpose tools.
- p. 38 ✓ “Baseline difficulty (pre-task accuracy) ranged from 37.9% (STS015) to 79.4% (STS014), confirming meaningful variation in the task’s prior difficulty.” — Range of baseline accuracy across experimental claims.
- p. 38 ✓ “Claims with the lowest baseline accuracy showed the largest absolute gains in both Althea conditions: STS015 improved from 37.9% to 93.0% in Summary and 90.1% in Exploratory; STS107 (baseline 43.2%) improved similarly.” — Accuracy improvements for the STS015 claim in Summary and Exploratory conditions.
- p. 38 ✓ “The two largest gaps run in opposite directions: Exploratory’s biggest margin is STS106 (72 .3% vs. 62 .7%, +9.6pp), Summary’s is STS017 (81 .8% vs. 70 .0%, +11.8pp).” — Accuracy margin differences between Exploratory and Summary modes on specific claims.
- p. 39 ✓ “For Control, Summary, and Exploratory, the correction changes almost nothing: the completers -only Wave -1 mean is within 1.5 percentage points of the full-sample mean for every condition, and the paired tests confirm significant decay in all three (𝑝 = .006, 𝑝 < .001, 𝑝 < .001 respectively).” — Differences between full-sample and completers-only Wave-1 means and significance of decay.
- p. 42 ✓ “Path 𝑎 confirms what Section 5.5.2 already reports: Exploratory participants use significantly more distinct strategies than Summary participants (𝑏 = 1.07, 𝑆𝐸 = 0.18, 𝑝 < .001).” — Regression estimate for the difference in number of distinct strategies used between Exploratory and Summary modes.
- p. 42 ✓ “Path 𝑏 is null: strategy breadth does not predict Wave-2 accuracy once Wave-1 baseline is controlled (𝑏 = −0.52, 𝑆𝐸 = 1.42, 𝑝 = .72).” — Regression estimate for strategy breadth predicting Wave-2 accuracy.
- p. 43 ✗ “An identifiable first strategy was recoverable for 431 of 557 logged-condition participants (77.4%); of these, 339 (179 Exploratory, 160 Summary) had matched Wave -1 breadth and accuracy data and form the analytic sample below.” — Sample sizes for participants with identifiable first strategies and matched breadth and accuracy data.
- p. 43 ✓ “Source Analysis is the dominant entry point in both conditions: 71–73% of participants open with it, more than three times the next most common choice (Expert Search, 18 –22%), with Multi -Hop Reasoning and Perspective Integration a distant third and fourth in both conditions (Table 23).” — Proportion of participants selecting each first strategy by condition.
- p. 43 ✓ “In a model of Wave-1 strategy breadth on entry strategy and condition, entry strategy has a significant effect (𝐹 (3, 334) = 6.82, 𝑝 < .001) net of condition (𝐹 (1, 334) = 21.70, 𝑝 < .001): participants who started with Source Analysis or Expert Search went on to use more distinct strategies than those who started with Multi-Hop Reasoning, in both conditions (Table 23).” — Effect of entry strategy and condition on Wave-1 strategy breadth.

## c. The estimates mapped to the estimands

### E1 — In AVeriTeC Benchmark Evaluation, Althea versus baseline on Macro-F1

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E1_1 | main | Table 1, col Macro, row Althea | F1 score |  | 0.38 |  |  | 0.57 |  |  |  |  |  |  |  |  |  |  |  |  | p. 9 ✓ “0.57” | p. 9 ✓ “Althea achieves the best overall Macro-F1 (0.57)” |

*Why E1_1 is the main estimate:* Main table results

### E2 — In AVeriTeC Benchmark Evaluation, Althea versus gpt-3.5-turbo on Macro-F1

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E2_1 | main | Table 1, col Macro, row Althea | F1 score |  | 0.48 |  |  | 0.57 |  |  |  |  |  |  |  |  |  |  |  |  | p. 9 ✓ “0.57” |  |

*Why E2_1 is the main estimate:* Main table results

### E3 — In AVeriTeC Benchmark Evaluation, Althea versus SynApSe on Macro-F1

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E3_1 | main | Table 1, col Macro, row Althea | F1 score |  | 0.53 |  |  | 0.57 |  |  |  |  |  |  |  |  |  |  |  |  | p. 9 ✓ “0.57” |  |

*Why E3_1 is the main estimate:* Main table results

### E4 — In AVeriTeC Benchmark Evaluation, Althea versus baseline on Supported F1

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E4_1 | main | Table 1, col Sup, row Althea | F1 score |  | 0.41 |  |  | 0.68 |  |  |  |  |  |  |  |  |  |  |  |  | p. 9 ✓ “0.68” |  |

*Why E4_1 is the main estimate:* Main table results

### E5 — In AVeriTeC Benchmark Evaluation, Althea versus gpt-3.5-turbo on Supported F1

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E5_1 | main | Table 1, col Sup, row Althea | F1 score |  | 0.62 |  |  | 0.68 |  |  |  |  |  |  |  |  |  |  |  |  | p. 9 ✓ “0.68” |  |

*Why E5_1 is the main estimate:* Main table results

### E6 — In AVeriTeC Benchmark Evaluation, Althea versus SynApSe on Supported F1

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E6_1 | main | Table 1, col Sup, row Althea | F1 score |  | 0.61 |  |  | 0.68 |  |  |  |  |  |  |  |  |  |  |  |  | p. 9 ✓ “0.68” |  |

*Why E6_1 is the main estimate:* Main table results

### E7 — In AVeriTeC Benchmark Evaluation, Althea versus baseline on Refuted F1

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E7_1 | main | Table 1, col Ref, row Althea | F1 score |  | 0.61 |  |  | 0.8 |  |  |  |  |  |  |  |  |  |  |  |  | p. 9 ✓ “0.80” |  |

*Why E7_1 is the main estimate:* Main table results

### E8 — In AVeriTeC Benchmark Evaluation, Althea versus gpt-3.5-turbo on Refuted F1

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E8_1 | main | Table 1, col Ref, row Althea | F1 score |  | 0.71 |  |  | 0.8 |  |  |  |  |  |  |  |  |  |  |  |  | p. 9 ✓ “0.80” |  |

*Why E8_1 is the main estimate:* Main table results

### E9 — In AVeriTeC Benchmark Evaluation, Althea versus SynApSe on Refuted F1

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E9_1 | main | text | Raw difference in text |  | 0.84 |  |  | 0.8 |  |  | -0.04 | -0.04 | mean_difference | points |  |  |  |  |  |  | p. 9 ✓ “trails SynApSe by 0.04” |  |
| E9_2 | supporting | Table 1, col Ref, row Althea | F1 score |  | 0.84 |  |  | 0.8 |  |  |  |  |  |  |  |  |  |  |  |  | p. 9 ✓ “0.80” |  |

*Why E9_1 is the main estimate:* Main text emphasizes this difference

### E10 — In AVeriTeC Benchmark Evaluation, Althea versus baseline on Nee+Conf F1

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E10_1 | main | Table 1, col Nee+Conf, row Althea | F1 score |  | 0.13 |  |  | 0.23 |  |  |  |  |  |  |  |  |  |  |  |  | p. 9 ✓ “0.23” |  |

*Why E10_1 is the main estimate:* Main table results

### E11 — In AVeriTeC Benchmark Evaluation, Althea versus gpt-3.5-turbo on Nee+Conf F1

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E11_1 | main | Table 1, col Nee+Conf, row Althea | F1 score |  | 0.11 |  |  | 0.23 |  |  |  |  |  |  |  |  |  |  |  |  | p. 9 ✓ “0.23” | p. 9 ✓ “more than double GPT-3.5-turbo’s 0.11” |

*Why E11_1 is the main estimate:* Main table results

### E12 — In AVeriTeC Benchmark Evaluation, Althea versus SynApSe on Nee+Conf F1

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E12_1 | main | text | Relative improvement in text |  | 0.14 |  |  | 0.23 |  |  | 64 | 64.0 | percent_change | percent |  |  |  |  |  |  | p. 9 ✓ “a 64% relative improvement over the next-best system (SynApSe, 0.14)” |  |
| E12_2 | supporting | Table 1, col Nee+Conf, row Althea | F1 score |  | 0.14 |  |  | 0.23 |  |  |  |  |  |  |  |  |  |  |  |  | p. 9 ✓ “0.23” |  |

*Why E12_1 is the main estimate:* Main text emphasizes relative improvement

### E13 — In Survey Experiment (Study 2), Summary Mode versus Random News (Control) on Mean fact-checking accuracy, at Wave 1

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E13_1 | main | text | Cohen's d in text |  | 59.1 |  |  | 84.0 |  |  | 1.04 | 1.04 | standardized_difference | SDs |  |  | 0.001 | < .001 |  |  | p. 15 ✓ “At Wave 1, both Summary Mode (𝑀 = 84.0%) and Exploratory Mode (𝑀 = 83.5%) substantially outperformed Control (Random News) (𝑀 = 59.1%), with large effect sizes (Summary: 𝑑 = 1.04; Exploratory: 𝑑 = 1.00; both 𝑝 < .001).” |  |
| E13_2 | robustness | Table 19, col Naive W1, row Summary Mode | Naive Wave-1 mean (all participants) |  | 58.9 |  |  | 84.0 |  |  |  |  |  |  |  |  |  |  |  |  | p. 39 ✓ “84.0%” |  |
| E13_3 | robustness | Table 19, col Corrected W1, row Summary Mode | Corrected Wave-1 mean (Wave-2 completers only) |  | 58.2 |  |  | 85.2 |  |  |  |  |  |  |  |  |  |  |  |  | p. 39 ✓ “85.2%” |  |

*Why E13_1 is the main estimate:* Main text reports the standardized effect sizes and tests

### E14 — In Survey Experiment (Study 2), Exploratory Mode versus Random News (Control) on Mean fact-checking accuracy, at Wave 1

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E14_1 | main | text | Cohen's d in text |  | 59.1 |  |  | 83.5 |  |  | 1.00 | 1.0 | standardized_difference | SDs |  |  | 0.001 | < .001 |  |  | p. 15 ✓ “At Wave 1, both Summary Mode (𝑀 = 84.0%) and Exploratory Mode (𝑀 = 83.5%) substantially outperformed Control (Random News) (𝑀 = 59.1%), with large effect sizes (Summary: 𝑑 = 1.04; Exploratory: 𝑑 = 1.00; both 𝑝 < .001).” |  |
| E14_2 | robustness | Table 19, col Naive W1, row Exploratory Mode | Naive Wave-1 mean (all participants) |  | 58.9 |  |  | 83.5 |  |  |  |  |  |  |  |  |  |  |  |  | p. 39 ✓ “83.5%” |  |
| E14_3 | robustness | Table 19, col Corrected W1, row Exploratory Mode | Corrected Wave-1 mean (Wave-2 completers only) |  | 58.2 |  |  | 84.1 |  |  |  |  |  |  |  |  |  |  |  |  | p. 39 ✓ “84.1%” |  |

*Why E14_1 is the main estimate:* Main text reports the standardized effect sizes and tests

### E15 — In Survey Experiment (Study 2), Self-search versus Random News (Control) on Mean fact-checking accuracy, at Wave 1

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E15_1 | main | text | Raw difference in text |  | 59.1 |  |  | 73.2 |  |  |  |  |  |  |  |  | 0.001 | < .001 |  |  | p. 15 ✓ “Self-search also exceeded Control (𝑀 = 73.2%; 𝑝 < .001).” |  |
| E15_2 | robustness | Table 19, col Naive W1, row Self-search | Naive Wave-1 mean (all participants) |  | 58.9 |  |  | 73.2 |  |  |  |  |  |  |  |  |  |  |  |  | p. 39 ✓ “73.2%” |  |
| E15_3 | robustness | Table 19, col Corrected W1, row Self-search | Corrected Wave-1 mean (Wave-2 completers only) |  | 58.2 |  |  | 75.8 |  |  |  |  |  |  |  |  |  |  |  |  | p. 39 ✓ “75.8%” |  |

*Why E15_1 is the main estimate:* Main text result with p-value

### E16 — In Survey Experiment (Study 2), Exploratory Mode versus Summary Mode on Mean fact-checking accuracy, at Wave 1

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E16_1 | main | text | Cohen's d in text |  | 84.0 |  |  | 83.5 |  |  | 0.02 | 0.02 | standardized_difference | SDs |  |  | 0.811 | .811 |  |  | p. 15 ✓ “Exploratory and Summary did not differ from each other at Wave 1 (𝑑 = 0.02, 𝑝 = .811, corrected 𝑝 = 1.00)” |  |

*Why E16_1 is the main estimate:* Main text reports this contrast directly

### E17 — In Survey Experiment (Study 2), Summary Mode versus Random News (Control) on Fact-checking confidence, at Wave 1

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E17_1 | main | text | Cohen's d in text |  | 3.8 |  |  | 4.43 |  |  | 0.88 | 0.88 | standardized_difference | SDs |  |  | 0.001 | < .001 |  |  | p. 16 ✓ “At Wave 1, Summary (𝑀 = 4.43) and Exploratory (𝑀 = 4.38) led with medium-to-large effects over Control (𝑀 = 3.80; 𝑑 = 0.88, 𝑑 = 0.77; both 𝑝 < .001);” |  |

*Why E17_1 is the main estimate:* Main text states effect size

### E18 — In Survey Experiment (Study 2), Exploratory Mode versus Random News (Control) on Fact-checking confidence, at Wave 1

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E18_1 | main | text | Cohen's d in text |  | 3.8 |  |  | 4.38 |  |  | 0.77 | 0.77 | standardized_difference | SDs |  |  | 0.001 | < .001 |  |  | p. 16 ✓ “At Wave 1, Summary (𝑀 = 4.43) and Exploratory (𝑀 = 4.38) led with medium-to-large effects over Control (𝑀 = 3.80; 𝑑 = 0.88, 𝑑 = 0.77; both 𝑝 < .001);” |  |

*Why E18_1 is the main estimate:* Main text states effect size

### E19 — In Survey Experiment (Study 2), Self-search versus Random News (Control) on Fact-checking confidence, at Wave 1

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E19_1 | main | text | Raw difference in text |  | 3.8 |  |  | 4.0 |  |  |  |  |  |  |  |  |  |  |  |  | p. 18 ✓ “At Wave 1, Summary and Exploratory participants were more confident than Self -search ( 𝑀 = 4.43, 𝑀 = 4.38 vs. 𝑀 = 4.00).” |  |

*Why E19_1 is the main estimate:* Main text states condition means

### E20 — In Survey Experiment (Study 2), Exploratory Mode versus Summary Mode on Fact-checking confidence, at Wave 1

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E20_1 | main | text | Raw difference in text |  | 4.43 |  |  | 4.38 |  |  |  |  |  |  |  |  |  |  |  |  | p. 16 ✓ “At Wave 1, Summary (𝑀 = 4.43) and Exploratory (𝑀 = 4.38)” |  |

*Why E20_1 is the main estimate:* Main text states condition means

### E21 — In Survey Experiment (Study 2), Summary Mode versus Random News (Control) on Willingness to share, at Wave 1

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E21_1 | main | Table 16, col Summary Mode, row After 1 Intervention | Change from baseline level |  | -0.14 | 0.4 |  | -1.85 | 0.83 |  |  |  |  |  |  |  |  |  |  |  | p. 37 ✓ “-1.85 (0.83)” |  |

*Why E21_1 is the main estimate:* Main table

### E22 — In Survey Experiment (Study 2), Exploratory Mode versus Random News (Control) on Willingness to share, at Wave 1

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E22_1 | main | Table 16, col Exploratory Mode, row After 1 Intervention | Change from baseline level |  | -0.14 | 0.4 |  | -2.06 | 0.89 |  |  |  |  |  |  |  |  |  |  |  | p. 37 ✓ “-2.06 (0.89)” |  |

*Why E22_1 is the main estimate:* Main table

### E23 — In Survey Experiment (Study 2), Summary Mode versus Random News (Control) on Strategy use: Source analysis, at Wave 1

*No estimate mapped.*

### E24 — In Survey Experiment (Study 2), Exploratory Mode versus Random News (Control) on Strategy use: Source analysis, at Wave 1

*No estimate mapped.*

### E25 — In Survey Experiment (Study 2), Self-search versus Random News (Control) on Strategy use: Source analysis, at Wave 1

*No estimate mapped.*

### E26 — In Survey Experiment (Study 2), Exploratory Mode versus Summary Mode on Strategy use: Source analysis, at Wave 1

*No estimate mapped.*

### E27 — In Survey Experiment (Study 2), Summary Mode versus Random News (Control) on Strategy use: Expert search, at Wave 1

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E27_1 | main | text | Standardized difference relative to Control |  |  |  |  |  |  |  | 0.72 | 0.72 | mean_difference | SDs |  |  |  |  |  |  | p. 17 ✓ “while Expert search is comparatively strong within Summary (0 .72 SD)” |  |

*Why E27_1 is the main estimate:* Main text states exact standardized difference

### E28 — In Survey Experiment (Study 2), Exploratory Mode versus Random News (Control) on Strategy use: Expert search, at Wave 1

*No estimate mapped.*

### E29 — In Survey Experiment (Study 2), Self-search versus Random News (Control) on Strategy use: Expert search, at Wave 1

*No estimate mapped.*

### E30 — In Survey Experiment (Study 2), Exploratory Mode versus Summary Mode on Strategy use: Expert search, at Wave 1

*No estimate mapped.*

### E31 — In Survey Experiment (Study 2), Summary Mode versus Random News (Control) on Strategy use: Perspective integration, at Wave 1

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E31_1 | main | text | Standardized difference relative to Control |  |  |  |  |  |  |  | 0.41 | 0.41 | mean_difference | SDs |  |  |  |  |  |  | p. 17 ✓ “We observe that Perspective integration shows the largest mode difference (Exploratory 1.51 SD vs. Summary 0.41 SD)” |  |

*Why E31_1 is the main estimate:* Main text states exact standardized difference

### E32 — In Survey Experiment (Study 2), Exploratory Mode versus Random News (Control) on Strategy use: Perspective integration, at Wave 1

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E32_1 | main | text | Standardized difference relative to Control |  |  |  |  |  |  |  | 1.51 | 1.51 | mean_difference | SDs |  |  |  |  |  |  | p. 17 ✓ “We observe that Perspective integration shows the largest mode difference (Exploratory 1.51 SD vs. Summary 0.41 SD)” |  |

*Why E32_1 is the main estimate:* Main text states exact standardized difference

### E33 — In Survey Experiment (Study 2), Self-search versus Random News (Control) on Strategy use: Perspective integration, at Wave 1

*No estimate mapped.*

### E34 — In Survey Experiment (Study 2), Exploratory Mode versus Summary Mode on Strategy use: Perspective integration, at Wave 1

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E34_1 | main | text | Condition means in standard deviation units relative to Control |  | 0.41 |  |  | 1.51 |  |  |  |  |  |  |  |  |  |  |  |  | p. 17 ✓ “We observe that Perspective integration shows the largest mode difference (Exploratory 1.51 SD vs. Summary 0.41 SD)” |  |

*Why E34_1 is the main estimate:* Main text provides arm means in z-scores

### E35 — In Survey Experiment (Study 2), Summary Mode versus Random News (Control) on Strategy use: Multi-hop reasoning, at Wave 1

*No estimate mapped.*

### E36 — In Survey Experiment (Study 2), Exploratory Mode versus Random News (Control) on Strategy use: Multi-hop reasoning, at Wave 1

*No estimate mapped.*

### E37 — In Survey Experiment (Study 2), Self-search versus Random News (Control) on Strategy use: Multi-hop reasoning, at Wave 1

*No estimate mapped.*

### E38 — In Survey Experiment (Study 2), Exploratory Mode versus Summary Mode on Strategy use: Multi-hop reasoning, at Wave 1

*No estimate mapped.*

### E39 — In Survey Experiment (Study 2), Summary Mode versus Random News (Control) on Strategy use: Evidence synthesis, at Wave 1

*No estimate mapped.*

### E40 — In Survey Experiment (Study 2), Exploratory Mode versus Random News (Control) on Strategy use: Evidence synthesis, at Wave 1

*No estimate mapped.*

### E41 — In Survey Experiment (Study 2), Self-search versus Random News (Control) on Strategy use: Evidence synthesis, at Wave 1

*No estimate mapped.*

### E42 — In Survey Experiment (Study 2), Exploratory Mode versus Summary Mode on Strategy use: Evidence synthesis, at Wave 1

*No estimate mapped.*

### E43 — In Survey Experiment (Study 2), Summary Mode versus Random News (Control) on Number of distinct strategies used, at Wave 1

*No estimate mapped.*

### E44 — In Survey Experiment (Study 2), Exploratory Mode versus Random News (Control) on Number of distinct strategies used, at Wave 1

*No estimate mapped.*

### E45 — In Survey Experiment (Study 2), Self-search versus Random News (Control) on Number of distinct strategies used, at Wave 1

*No estimate mapped.*

### E46 — In Survey Experiment (Study 2), Exploratory Mode versus Summary Mode on Number of distinct strategies used, at Wave 1

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_E46_1 | main | text | Descriptive comparison of means. |  | 3.12 | 1.83 |  | 3.99 | 1.58 |  |  |  |  |  |  |  |  |  |  |  | p. 16 ✓ “Exploratory participants engaged a mean of 3.99 distinct strategies (SD = 1.58, of five available) versus 3.12 (SD = 1.83) in Summary” |  |
| est_E46_2 | robustness | Table 22, col Estimate, row Path a: Condition → Breadth (W1) | Linear model for path a of a mediation analysis. |  |  |  |  |  |  | 303 | 1.074 | 1.074 | regression_coefficient | outcome_units | 0.18 | [0.72, 1.43] |  | <.001 |  |  | p. 42 ✓ “Path a: Condition → Breadth (W1) \| 1.074 \| [0.72, 1.43] \| <.001 ***” | p. 42 ✓ “Path a confirms what Section 5.5.2 already reports: Exploratory participants use significantly more distinct strategies than Summary participants (b = 1.07, SE = 0.18, p < .001).” |

*Why est_E46_1 is the main estimate:* Descriptive means reported in the main text.

### E47 — In Survey Experiment (Study 2), Summary Mode versus Random News (Control) on Total strategy uses, at Wave 1

*No estimate mapped.*

### E48 — In Survey Experiment (Study 2), Exploratory Mode versus Random News (Control) on Total strategy uses, at Wave 1

*No estimate mapped.*

### E49 — In Survey Experiment (Study 2), Self-search versus Random News (Control) on Total strategy uses, at Wave 1

*No estimate mapped.*

### E50 — In Survey Experiment (Study 2), Exploratory Mode versus Summary Mode on Total strategy uses, at Wave 1

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_E50 | main | text | Normalized invocations per claim. |  | 2.6 |  |  | 5.51 |  |  |  |  |  |  |  |  |  |  |  |  | p. 16 ✓ “or 5.51 versus 2.60 invocations per claim once normalized for claims engaged.” |  |

*Why est_E50 is the main estimate:* Descriptive means reported in the text.

### E51 — In Survey Experiment (Study 2), Summary Mode versus Random News (Control) on Entropy of strategy use, at Wave 1

*No estimate mapped.*

### E52 — In Survey Experiment (Study 2), Exploratory Mode versus Random News (Control) on Entropy of strategy use, at Wave 1

*No estimate mapped.*

### E53 — In Survey Experiment (Study 2), Self-search versus Random News (Control) on Entropy of strategy use, at Wave 1

*No estimate mapped.*

### E54 — In Survey Experiment (Study 2), Exploratory Mode versus Summary Mode on Entropy of strategy use, at Wave 1

*No estimate mapped.*

### E55 — In Survey Experiment (Study 2), Summary Mode versus Random News (Control) on Normalized entropy of strategy use, at Wave 1

*No estimate mapped.*

### E56 — In Survey Experiment (Study 2), Exploratory Mode versus Random News (Control) on Normalized entropy of strategy use, at Wave 1

*No estimate mapped.*

### E57 — In Survey Experiment (Study 2), Self-search versus Random News (Control) on Normalized entropy of strategy use, at Wave 1

*No estimate mapped.*

### E58 — In Survey Experiment (Study 2), Exploratory Mode versus Summary Mode on Normalized entropy of strategy use, at Wave 1

*No estimate mapped.*

### E59 — In Survey Experiment (Study 2), Exploratory Mode versus Summary Mode on Cognitive load, at Wave 1

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_E59 | main | text | Descriptive comparison of means. |  | -0.05 |  |  | 0.06 |  |  |  |  |  |  |  |  |  | ns |  |  | p. 17 ✓ “Cognitive workload scores were near zero in both conditions (Exploratory: M = 0.06, SE = 0.06; Summary: M = -0.05, SE = 0.06; p = ns)” |  |

*Why est_E59 is the main estimate:* Descriptive means reported in text.

### E60 — In Survey Experiment (Study 2), Exploratory Mode versus Summary Mode on User engagement, at Wave 1

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_E60 | main | text | One-way ANOVA comparison. |  | 3.62 |  |  | 3.47 |  |  |  |  |  |  |  |  | 0.074 |  | F(1, 420) = 4.38 |  | p. 17 ✓ “F (1, 420) = 4.38, corrected p = .074, eta2 = .01 (Summary nominally higher: M = 3.62, SE = 0.05, vs. Exploratory M = 3.47, SE = 0.05)” |  |

*Why est_E60 is the main estimate:* Descriptive means and test reported in text.

### E61 — In Survey Experiment (Study 2), Summary Mode versus Random News (Control) on Overall improvement, at Wave 1

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_E61 | main | Table 18, col Model 1 \| b (SE), row Summary Mode | Linear regression predicting overall improvement with covariates. |  | 0.652 |  |  |  |  | 640 | 1.393 | 1.393 | regression_coefficient | outcome_units | 0.107 |  |  | <.001 |  |  | p. 39 ✓ “Summary Mode \| 1.393 (0.107) \| <.001 ***” |  |

*Why est_E61 is the main estimate:* Main regression model for overall improvement.

### E62 — In Survey Experiment (Study 2), Exploratory Mode versus Random News (Control) on Overall improvement, at Wave 1

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_E62 | main | Table 18, col Model 1 \| b (SE), row Exploratory Mode | Linear regression predicting overall improvement with covariates. |  | 0.652 |  |  |  |  | 640 | 1.438 | 1.438 | regression_coefficient | outcome_units | 0.109 |  |  | <.001 |  |  | p. 39 ✓ “Exploratory Mode \| 1.438 (0.109) \| <.001 ***” |  |

*Why est_E62 is the main estimate:* Main regression model for overall improvement.

### E63 — In Survey Experiment (Study 2), Summary Mode versus Random News (Control) on Overall improvement, for Democrat-leaning vs Republican-leaning, at Wave 1

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_E63 | main | Table 18, col Model 2 \| b (SE), row Summary Mode × Party identification | Linear regression with condition by party interaction. |  |  |  |  |  |  | 640 | −0.035 | -0.035 | interaction | outcome_units | 0.055 |  | 0.527 |  |  |  | p. 39 ✓ “Summary Mode × Party identification \| — \| — \| −0.035 (0.055) \| .527” |  |

*Why est_E63 is the main estimate:* Main regression model for heterogeneous effects.

### E64 — In Survey Experiment (Study 2), Exploratory Mode versus Random News (Control) on Overall improvement, for Democrat-leaning vs Republican-leaning, at Wave 1

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_E64 | main | Table 18, col Model 2 \| b (SE), row Exploratory Mode × Party identification | Linear regression with condition by party interaction. |  |  |  |  |  |  | 640 | −0.123 | -0.123 | interaction | outcome_units | 0.055 |  | 0.026 |  |  |  | p. 39 ✓ “Exploratory Mode × Party identification \| — \| — \| −0.123 (0.055) \| .026 *” |  |

*Why est_E64 is the main estimate:* Main regression model for heterogeneous effects.

### E65 — In Survey Experiment (Study 2), Summary Mode versus Random News (Control) on Mean fact-checking accuracy, at After 1 Intervention

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_E65 | main | Table 14, col Summary Mode, row After 1 Intervention | Unadjusted mean change in accuracy. |  | 0.36 | 12.8 |  | 27.8 | 23.8 |  |  |  |  |  |  |  |  |  |  |  | p. 37 ✓ “After 1 Intervention \| 0.36 (12.8) \| 27.8 (23.8) \| 26.6 (24.8)” |  |

*Why est_E65 is the main estimate:* Main table for change across intervention stages.

### E66 — In Survey Experiment (Study 2), Exploratory Mode versus Random News (Control) on Mean fact-checking accuracy, at After 1 Intervention

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_E66 | main | Table 14, col Exploratory Mode, row After 1 Intervention | Unadjusted mean change in accuracy. |  | 0.36 | 12.8 |  | 26.6 | 24.8 |  |  |  |  |  |  |  |  |  |  |  | p. 37 ✓ “After 1 Intervention \| 0.36 (12.8) \| 27.8 (23.8) \| 26.6 (24.8)” |  |

*Why est_E66 is the main estimate:* Main table for change across intervention stages.

### E67 — In Survey Experiment (Study 2), Summary Mode versus Random News (Control) on Mean fact-checking accuracy, at After 2 Interventions

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_E67 | main | Table 14, col Summary Mode, row After 2 Interventions | Unadjusted mean change in accuracy. |  | 0.46 | 18.2 |  | 35.0 | 33.7 |  |  |  |  |  |  |  |  |  |  |  | p. 37 ✓ “After 2 Interventions \| 0.46 (18.2) \| 35.0 (33.7) \| 33.3 (34.5)” |  |

*Why est_E67 is the main estimate:* Main table for change across intervention stages.

### E68 — In Survey Experiment (Study 2), Exploratory Mode versus Random News (Control) on Mean fact-checking accuracy, at After 2 Interventions

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_E68 | main | Table 14, col Exploratory Mode, row After 2 Interventions | Unadjusted mean change in accuracy. |  | 0.46 | 18.2 |  | 33.3 | 34.5 |  |  |  |  |  |  |  |  |  |  |  | p. 37 ✓ “After 2 Interventions \| 0.46 (18.2) \| 35.0 (33.7) \| 33.3 (34.5)” |  |

*Why est_E68 is the main estimate:* Main table for change across intervention stages.

### E69 — In Survey Experiment (Study 2), Summary Mode versus Random News (Control) on Mean fact-checking accuracy, at After 5 Interventions

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_E69 | main | Table 14, col Summary Mode, row After 5 Interventions | Unadjusted mean change in accuracy. |  | 1.82 | 17.1 |  | 15.8 | 27.4 |  |  |  |  |  |  |  |  |  |  |  | p. 37 ✓ “After 5 Interventions \| 1.82 (17.1) \| 15.8 (27.4) \| 16.2 (29.5)” |  |

*Why est_E69 is the main estimate:* Main table for change across intervention stages.

### E70 — In Survey Experiment (Study 2), Exploratory Mode versus Random News (Control) on Mean fact-checking accuracy, at After 5 Interventions

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_E70 | main | Table 14, col Exploratory Mode, row After 5 Interventions | Unadjusted mean change in accuracy. |  | 1.82 | 17.1 |  | 16.2 | 29.5 |  |  |  |  |  |  |  |  |  |  |  | p. 37 ✓ “After 5 Interventions \| 1.82 (17.1) \| 15.8 (27.4) \| 16.2 (29.5)” |  |

*Why est_E70 is the main estimate:* Main table for change across intervention stages.

### E71 — In Survey Experiment (Study 2), Summary Mode versus Random News (Control) on Fact-checking confidence, at After 1 Intervention

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_E71 | main | Table 15, col Summary Mode, row After 1 Intervention | Unadjusted mean change in confidence. |  | 1.77 |  |  | 19.7 |  |  |  |  |  |  |  |  |  |  |  |  | p. 37 ✓ “After 1 Intervention \| 1.77 (0.68) \| 19.7 (1.31) \| 21.0 (1.22)” |  |

*Why est_E71 is the main estimate:* Main table for change across intervention stages.

### E72 — In Survey Experiment (Study 2), Exploratory Mode versus Random News (Control) on Fact-checking confidence, at After 1 Intervention

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_E72 | main | Table 15, col Exploratory Mode, row After 1 Intervention | Unadjusted mean change in confidence. |  | 1.77 |  |  | 21.0 |  |  |  |  |  |  |  |  |  |  |  |  | p. 37 ✓ “After 1 Intervention \| 1.77 (0.68) \| 19.7 (1.31) \| 21.0 (1.22)” |  |

*Why est_E72 is the main estimate:* Main table for change across intervention stages.

### E73 — In Survey Experiment (Study 2), Summary Mode versus Random News (Control) on Fact-checking confidence, at After 2 Interventions

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_E73 | main | Table 15, col Summary Mode, row After 2 Interventions | Unadjusted mean change in confidence. |  | 2.0 |  |  | 20.0 |  |  |  |  |  |  |  |  |  |  |  |  | p. 37 ✓ “After 2 Interventions \| 2.00 (0.78) \| 20.0 (1.39) \| 22.0 (1.37)” |  |

*Why est_E73 is the main estimate:* Main table for change across intervention stages.

### E74 — In Survey Experiment (Study 2), Exploratory Mode versus Random News (Control) on Fact-checking confidence, at After 2 Interventions

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_E74 | main | Table 15, col Exploratory Mode, row After 2 Interventions | Unadjusted mean change in confidence. |  | 2.0 |  |  | 22.0 |  |  |  |  |  |  |  |  |  |  |  |  | p. 37 ✓ “After 2 Interventions \| 2.00 (0.78) \| 20.0 (1.39) \| 22.0 (1.37)” |  |

*Why est_E74 is the main estimate:* Main table for change across intervention stages.

### E75 — In Survey Experiment (Study 2), Summary Mode versus Random News (Control) on Fact-checking confidence, at After 5 Interventions

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_E75 | main | Table 15, col Summary Mode, row After 5 Interventions | Unadjusted mean change in confidence. |  | 1.36 |  |  | 20.8 |  |  |  |  |  |  |  |  |  |  |  |  | p. 37 ✓ “After 5 Interventions \| 1.36 (1.09) \| 20.8 (2.08) \| 25.7 (1.97)” |  |

*Why est_E75 is the main estimate:* Main table for change across intervention stages.

### E76 — In Survey Experiment (Study 2), Exploratory Mode versus Random News (Control) on Fact-checking confidence, at After 5 Interventions

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_E76 | main | Table 15, col Exploratory Mode, row After 5 Interventions | Unadjusted mean change in confidence. |  | 1.36 |  |  | 25.7 |  |  |  |  |  |  |  |  |  |  |  |  | p. 37 ✓ “After 5 Interventions \| 1.36 (1.09) \| 20.8 (2.08) \| 25.7 (1.97)” |  |

*Why est_E76 is the main estimate:* Main table for change across intervention stages.

### E77 — In Survey Experiment (Study 2), Summary Mode versus Random News (Control) on Willingness to share, at After 1 Intervention

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_E77 | main | Table 16, col Summary Mode, row After 1 Intervention | Unadjusted mean change in willingness to share. |  | -0.14 |  |  | -1.85 |  |  |  |  |  |  |  |  |  |  |  |  | p. 37 ✓ “After 1 Intervention \| −0.14 (0.40) \| −1.85 (0.83) \| −2.06 (0.89)” |  |

*Why est_E77 is the main estimate:* Main table for change across intervention stages.

### E78 — In Survey Experiment (Study 2), Exploratory Mode versus Random News (Control) on Willingness to share, at After 1 Intervention

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_E78 | main | Table 16, col Exploratory Mode, row After 1 Intervention | Unadjusted mean change in willingness to share. |  | -0.14 |  |  | -2.06 |  |  |  |  |  |  |  |  |  |  |  |  | p. 37 ✓ “After 1 Intervention \| −0.14 (0.40) \| −1.85 (0.83) \| −2.06 (0.89)” |  |

*Why est_E78 is the main estimate:* Main table for change across intervention stages.

### E79 — In Survey Experiment (Study 2), Summary Mode versus Random News (Control) on Willingness to share, at After 2 Interventions

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_E79 | main | Table 16, col Summary Mode, row After 2 Interventions | Unadjusted mean change in willingness to share. |  | -0.02 |  |  | -1.8 |  |  |  |  |  |  |  |  |  |  |  |  | p. 37 ✓ “After 2 Interventions \| −0.02 (0.52) \| −1.80 (0.92) \| −1.24 (1.00)” |  |

*Why est_E79 is the main estimate:* Main table for change across intervention stages.

### E80 — In Survey Experiment (Study 2), Exploratory Mode versus Random News (Control) on Willingness to share, at After 2 Interventions

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_E80 | main | Table 16, col Exploratory Mode, row After 2 Interventions | Unadjusted mean change in willingness to share. |  | -0.02 |  |  | -1.24 |  |  |  |  |  |  |  |  |  |  |  |  | p. 37 ✓ “After 2 Interventions \| −0.02 (0.52) \| −1.80 (0.92) \| −1.24 (1.00)” |  |

*Why est_E80 is the main estimate:* Main table for change across intervention stages.

### E81 — In Survey Experiment (Study 2), Summary Mode versus Random News (Control) on Willingness to share, at After 5 Interventions

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E81_T16 | main | Table 16, col Summary Mode, row After 5 Interventions | Unadjusted means |  | 1.04 |  |  | 0.4 |  |  |  |  |  |  |  |  |  |  |  |  | p. 37 ✓ “After 5 Interventions 1.04 (0.64) 0.40 (1.40) -0.43 (1.61)” |  |

*Why E81_T16 is the main estimate:* Main table for the sharing outcome across interventions.

### E82 — In Survey Experiment (Study 2), Exploratory Mode versus Random News (Control) on Willingness to share, at After 5 Interventions

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E82_T16 | main | Table 16, col Exploratory Mode, row After 5 Interventions | Unadjusted means |  | 1.04 |  |  | -0.43 |  |  |  |  |  |  |  |  |  |  |  |  | p. 37 ✓ “After 5 Interventions 1.04 (0.64) 0.40 (1.40) -0.43 (1.61)” |  |

*Why E82_T16 is the main estimate:* Main table for the sharing outcome across interventions.

### E83 — In Survey Experiment (Study 2), Summary Mode versus Random News (Control) on Mean fact-checking accuracy, for Claim STS015, at Wave 1

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E83_T17 | main | Table 17, col Summary, row STS015 | Unadjusted means |  | 50.0 |  |  | 93.0 |  |  |  |  |  |  |  |  |  |  |  |  | p. 38 ✓ “STS015 True Duolingo apologized for calling JK Rowling ‘mean’ in a German lesson. 2025-08-20 37.9 50.0 93.0 90.1” | p. 38 ✓ “Claims with the lowest baseline accuracy showed the largest absolute gains in both Althea conditions: STS015 improved from 37.9% to 93.0% in Summary and 90.1% in Exploratory” |

*Why E83_T17 is the main estimate:* Claim-level breakdown of the main effect.

### E84 — In Survey Experiment (Study 2), Exploratory Mode versus Random News (Control) on Mean fact-checking accuracy, for Claim STS015, at Wave 1

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E84_T17 | main | Table 17, col Exploratory, row STS015 | Unadjusted means |  | 50.0 |  |  | 90.1 |  |  |  |  |  |  |  |  |  |  |  |  | p. 38 ✓ “STS015 True Duolingo apologized for calling JK Rowling ‘mean’ in a German lesson. 2025-08-20 37.9 50.0 93.0 90.1” | p. 38 ✓ “Claims with the lowest baseline accuracy showed the largest absolute gains in both Althea conditions: STS015 improved from 37.9% to 93.0% in Summary and 90.1% in Exploratory” |

*Why E84_T17 is the main estimate:* Claim-level breakdown of the main effect.

### E85 — In Survey Experiment (Study 2), Exploratory Mode versus Summary Mode on Mean fact-checking accuracy, for Claim STS015, at Wave 1

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E85_T17 | main | Table 17, col Exploratory, row STS015 | Unadjusted means |  | 93.0 |  |  | 90.1 |  |  |  |  |  |  |  |  |  |  |  |  | p. 38 ✓ “STS015 True Duolingo apologized for calling JK Rowling ‘mean’ in a German lesson. 2025-08-20 37.9 50.0 93.0 90.1” | p. 38 ✓ “Claims with the lowest baseline accuracy showed the largest absolute gains in both Althea conditions: STS015 improved from 37.9% to 93.0% in Summary and 90.1% in Exploratory” |

*Why E85_T17 is the main estimate:* Claim-level breakdown of the main effect.

### E86 — In Survey Experiment (Study 2), Summary Mode versus Random News (Control) on Mean fact-checking accuracy, for Claim STS107, at Wave 1

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E86_T17 | main | Table 17, col Summary, row STS107 | Unadjusted means |  | 52.4 |  |  | 92.1 |  |  |  |  |  |  |  |  |  |  |  |  | p. 38 ✓ “STS107 True Bill Gates-backed company created lab-made butter. 2025-08-11 43.2 52.4 92.1 84.6” |  |

*Why E86_T17 is the main estimate:* Claim-level breakdown of the main effect.

### E87 — In Survey Experiment (Study 2), Exploratory Mode versus Random News (Control) on Mean fact-checking accuracy, for Claim STS107, at Wave 1

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E87_T17 | main | Table 17, col Exploratory, row STS107 | Unadjusted means |  | 52.4 |  |  | 84.6 |  |  |  |  |  |  |  |  |  |  |  |  | p. 38 ✓ “STS107 True Bill Gates-backed company created lab-made butter. 2025-08-11 43.2 52.4 92.1 84.6” |  |

*Why E87_T17 is the main estimate:* Claim-level breakdown of the main effect.

### E88 — In Survey Experiment (Study 2), Exploratory Mode versus Summary Mode on Mean fact-checking accuracy, for Claim STS107, at Wave 1

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E88_T17 | main | Table 17, col Exploratory, row STS107 | Unadjusted means |  | 92.1 |  |  | 84.6 |  |  |  |  |  |  |  |  |  |  |  |  | p. 38 ✓ “STS107 True Bill Gates-backed company created lab-made butter. 2025-08-11 43.2 52.4 92.1 84.6” |  |

*Why E88_T17 is the main estimate:* Claim-level breakdown of the main effect.

### E89 — In Survey Experiment (Study 2), Summary Mode versus Random News (Control) on Mean fact-checking accuracy, for Claim STS006, at Wave 1

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E89_T17 | main | Table 17, col Summary, row STS006 | Unadjusted means |  | 51.9 |  |  | 90.2 |  |  |  |  |  |  |  |  |  |  |  |  | p. 38 ✓ “STS006 False Paul Pogba, who plays for Manchester United and the French national team, retired from international football in response to French President Macron’s comments on Islamist terrorism. 2020-10-26 45.6 51.9 90.2 87.4” |  |

*Why E89_T17 is the main estimate:* Claim-level breakdown of the main effect.

### E90 — In Survey Experiment (Study 2), Exploratory Mode versus Random News (Control) on Mean fact-checking accuracy, for Claim STS006, at Wave 1

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E90_T17 | main | Table 17, col Exploratory, row STS006 | Unadjusted means |  | 51.9 |  |  | 87.4 |  |  |  |  |  |  |  |  |  |  |  |  | p. 38 ✓ “STS006 False Paul Pogba, who plays for Manchester United and the French national team, retired from international football in response to French President Macron’s comments on Islamist terrorism. 2020-10-26 45.6 51.9 90.2 87.4” |  |

*Why E90_T17 is the main estimate:* Claim-level breakdown of the main effect.

### E91 — In Survey Experiment (Study 2), Exploratory Mode versus Summary Mode on Mean fact-checking accuracy, for Claim STS006, at Wave 1

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E91_T17 | main | Table 17, col Exploratory, row STS006 | Unadjusted means |  | 90.2 |  |  | 87.4 |  |  |  |  |  |  |  |  |  |  |  |  | p. 38 ✓ “STS006 False Paul Pogba, who plays for Manchester United and the French national team, retired from international football in response to French President Macron’s comments on Islamist terrorism. 2020-10-26 45.6 51.9 90.2 87.4” |  |

*Why E91_T17 is the main estimate:* Claim-level breakdown of the main effect.

### E92 — In Survey Experiment (Study 2), Summary Mode versus Random News (Control) on Mean fact-checking accuracy, for Claim STS104, at Wave 1

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E92_T17 | main | Table 17, col Summary, row STS104 | Unadjusted means |  | 53.4 |  |  | 88.1 |  |  |  |  |  |  |  |  |  |  |  |  | p. 38 ✓ “STS104 False A law called The Flora and Fauna Act classified aboriginal peo- ple as animals until Australian voters overturned it in the 1960s. 2020-10-11 46.6 53.4 88.1 90.3” |  |

*Why E92_T17 is the main estimate:* Claim-level breakdown of the main effect.

### E93 — In Survey Experiment (Study 2), Exploratory Mode versus Random News (Control) on Mean fact-checking accuracy, for Claim STS104, at Wave 1

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E93_T17 | main | Table 17, col Exploratory, row STS104 | Unadjusted means |  | 53.4 |  |  | 90.3 |  |  |  |  |  |  |  |  |  |  |  |  | p. 38 ✓ “STS104 False A law called The Flora and Fauna Act classified aboriginal peo- ple as animals until Australian voters overturned it in the 1960s. 2020-10-11 46.6 53.4 88.1 90.3” |  |

*Why E93_T17 is the main estimate:* Claim-level breakdown of the main effect.

### E94 — In Survey Experiment (Study 2), Exploratory Mode versus Summary Mode on Mean fact-checking accuracy, for Claim STS104, at Wave 1

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E94_T17 | main | Table 17, col Exploratory, row STS104 | Unadjusted means |  | 88.1 |  |  | 90.3 |  |  |  |  |  |  |  |  |  |  |  |  | p. 38 ✓ “STS104 False A law called The Flora and Fauna Act classified aboriginal peo- ple as animals until Australian voters overturned it in the 1960s. 2020-10-11 46.6 53.4 88.1 90.3” |  |

*Why E94_T17 is the main estimate:* Claim-level breakdown of the main effect.

### E95 — In Survey Experiment (Study 2), Summary Mode versus Random News (Control) on Mean fact-checking accuracy, for Claim STS106, at Wave 1

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E95_T17 | main | Table 17, col Summary, row STS106 | Unadjusted means |  | 54.6 |  |  | 62.7 |  |  |  |  |  |  |  |  |  |  |  |  | p. 38 ✓ “STS106 False China is pushing the frontiers of reproductive technology with the development of the world’s first humanoid pregnancy robot. 2025-08-15 50.1 54.6 62.7 72.3” |  |

*Why E95_T17 is the main estimate:* Claim-level breakdown of the main effect.

### E96 — In Survey Experiment (Study 2), Exploratory Mode versus Random News (Control) on Mean fact-checking accuracy, for Claim STS106, at Wave 1

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E96_T17 | main | Table 17, col Exploratory, row STS106 | Unadjusted means |  | 54.6 |  |  | 72.3 |  |  |  |  |  |  |  |  |  |  |  |  | p. 38 ✓ “STS106 False China is pushing the frontiers of reproductive technology with the development of the world’s first humanoid pregnancy robot. 2025-08-15 50.1 54.6 62.7 72.3” |  |

*Why E96_T17 is the main estimate:* Claim-level breakdown of the main effect.

### E97 — In Survey Experiment (Study 2), Exploratory Mode versus Summary Mode on Mean fact-checking accuracy, for Claim STS106, at Wave 1

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E97_T17 | main | Table 17, col Exploratory, row STS106 | Unadjusted means |  | 62.7 |  |  | 72.3 |  |  | +9.6pp | 9.6 | mean_difference | percentage points |  |  |  |  |  |  | p. 38 ✓ “STS106 False China is pushing the frontiers of reproductive technology with the development of the world’s first humanoid pregnancy robot. 2025-08-15 50.1 54.6 62.7 72.3” | p. 38 ✓ “Exploratory’s biggest margin is STS106 (72 .3% vs. 62 .7%, +9.6pp)” |

*Why E97_T17 is the main estimate:* Claim-level breakdown of the main effect.

### E98 — In Survey Experiment (Study 2), Summary Mode versus Random News (Control) on Mean fact-checking accuracy, for Claim STS016, at Wave 1

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E98_T17 | main | Table 17, col Summary, row STS016 | Unadjusted means |  | 62.5 |  |  | 85.7 |  |  |  |  |  |  |  |  |  |  |  |  | p. 38 ✓ “STS016 False Obamas sold Martha’s Vineyard house to former Epstein client Les Wexner. 2025-08-07 54.5 62.5 85.7 82.1” |  |

*Why E98_T17 is the main estimate:* Claim-level breakdown of the main effect.

### E99 — In Survey Experiment (Study 2), Exploratory Mode versus Random News (Control) on Mean fact-checking accuracy, for Claim STS016, at Wave 1

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E99_T17 | main | Table 17, col Exploratory, row STS016 | Unadjusted means |  | 62.5 |  |  | 82.1 |  |  |  |  |  |  |  |  |  |  |  |  | p. 38 ✓ “STS016 False Obamas sold Martha’s Vineyard house to former Epstein client Les Wexner. 2025-08-07 54.5 62.5 85.7 82.1” |  |

*Why E99_T17 is the main estimate:* Claim-level breakdown of the main effect.

### E100 — In Survey Experiment (Study 2), Exploratory Mode versus Summary Mode on Mean fact-checking accuracy, for Claim STS016, at Wave 1

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E100_T17 | main | Table 17, col Exploratory, row STS016 | Unadjusted means |  | 85.7 |  |  | 82.1 |  |  |  |  |  |  |  |  |  |  |  |  | p. 38 ✓ “STS016 False Obamas sold Martha’s Vineyard house to former Epstein client Les Wexner. 2025-08-07 54.5 62.5 85.7 82.1” |  |

*Why E100_T17 is the main estimate:* Claim-level breakdown of the main effect.

### E101 — In Survey Experiment (Study 2), Summary Mode versus Random News (Control) on Mean fact-checking accuracy, for Claim STS001, at Wave 1

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E101_T17 | main | Table 17, col Summary, row STS001 | Unadjusted means |  | 63.1 |  |  | 77.4 |  |  |  |  |  |  |  |  |  |  |  |  | p. 38 ✓ “STS001 False The United States of America and its Western allies have been using their media outlets to publish articles based on fabri - cated information under allegations of non-compliance with the Chemical Weapons Convention. 2020-10-30 55.8 63.1 77.4 80.2” |  |

*Why E101_T17 is the main estimate:* Claim-level breakdown of the main effect.

### E102 — In Survey Experiment (Study 2), Exploratory Mode versus Random News (Control) on Mean fact-checking accuracy, for Claim STS001, at Wave 1

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E102_T17 | main | Table 17, col Exploratory, row STS001 | Unadjusted means |  | 63.1 |  |  | 80.2 |  |  |  |  |  |  |  |  |  |  |  |  | p. 38 ✓ “STS001 False The United States of America and its Western allies have been using their media outlets to publish articles based on fabri - cated information under allegations of non-compliance with the Chemical Weapons Convention. 2020-10-30 55.8 63.1 77.4 80.2” |  |

*Why E102_T17 is the main estimate:* Claim-level breakdown of the main effect.

### E103 — In Survey Experiment (Study 2), Exploratory Mode versus Summary Mode on Mean fact-checking accuracy, for Claim STS001, at Wave 1

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E103_T17 | main | Table 17, col Exploratory, row STS001 | Unadjusted means |  | 77.4 |  |  | 80.2 |  |  |  |  |  |  |  |  |  |  |  |  | p. 38 ✓ “STS001 False The United States of America and its Western allies have been using their media outlets to publish articles based on fabri - cated information under allegations of non-compliance with the Chemical Weapons Convention. 2020-10-30 55.8 63.1 77.4 80.2” |  |

*Why E103_T17 is the main estimate:* Claim-level breakdown of the main effect.

### E104 — In Survey Experiment (Study 2), Summary Mode versus Random News (Control) on Mean fact-checking accuracy, for Claim STS017, at Wave 1

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E104_T17 | main | Table 17, col Summary, row STS017 | Unadjusted means |  | 60.7 |  |  | 81.8 |  |  |  |  |  |  |  |  |  |  |  |  | p. 38 ✓ “STS017 Mixed Trump ordered the clearance of homeless people nationwide. 2025-08-14 57.5 60.7 81.8 70.0” |  |

*Why E104_T17 is the main estimate:* Claim-level breakdown of the main effect.

### E105 — In Survey Experiment (Study 2), Exploratory Mode versus Random News (Control) on Mean fact-checking accuracy, for Claim STS017, at Wave 1

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E105_T17 | main | Table 17, col Exploratory, row STS017 | Unadjusted means |  | 60.7 |  |  | 70.0 |  |  |  |  |  |  |  |  |  |  |  |  | p. 38 ✓ “STS017 Mixed Trump ordered the clearance of homeless people nationwide. 2025-08-14 57.5 60.7 81.8 70.0” |  |

*Why E105_T17 is the main estimate:* Claim-level breakdown of the main effect.

### E106 — In Survey Experiment (Study 2), Exploratory Mode versus Summary Mode on Mean fact-checking accuracy, for Claim STS017, at Wave 1

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E106_T17 | main | Table 17, col Exploratory, row STS017 | Unadjusted means |  | 81.8 |  |  | 70.0 |  |  | +11.8pp | 11.8 | mean_difference | percentage points |  |  |  |  |  |  | p. 38 ✓ “STS017 Mixed Trump ordered the clearance of homeless people nationwide. 2025-08-14 57.5 60.7 81.8 70.0” | p. 38 ✓ “Summary’s is STS017 (81 .8% vs. 70 .0%, +11.8pp)” |

*Why E106_T17 is the main estimate:* Claim-level breakdown of the main effect.

### E107 — In Survey Experiment (Study 2), Summary Mode versus Random News (Control) on Mean fact-checking accuracy, for Claim STS005, at Wave 1

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E107_T17 | main | Table 17, col Summary, row STS005 | Unadjusted means |  | 69.2 |  |  | 82.1 |  |  |  |  |  |  |  |  |  |  |  |  | p. 38 ✓ “STS005 False Sleeping under a mosquito bed net treated with insecticide is ineffective and harmful to human health. 2020-10-26 60.0 69.2 82.1 87.0” |  |

*Why E107_T17 is the main estimate:* Claim-level breakdown of the main effect.

### E108 — In Survey Experiment (Study 2), Exploratory Mode versus Random News (Control) on Mean fact-checking accuracy, for Claim STS005, at Wave 1

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E108_T17 | main | Table 17, col Exploratory, row STS005 | Unadjusted means |  | 69.2 |  |  | 87.0 |  |  |  |  |  |  |  |  |  |  |  |  | p. 38 ✓ “STS005 False Sleeping under a mosquito bed net treated with insecticide is ineffective and harmful to human health. 2020-10-26 60.0 69.2 82.1 87.0” |  |

*Why E108_T17 is the main estimate:* Claim-level breakdown of the main effect.

### E109 — In Survey Experiment (Study 2), Exploratory Mode versus Summary Mode on Mean fact-checking accuracy, for Claim STS005, at Wave 1

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E109_T17 | main | Table 17, col Exploratory, row STS005 | Unadjusted means |  | 82.1 |  |  | 87.0 |  |  |  |  |  |  |  |  |  |  |  |  | p. 38 ✓ “STS005 False Sleeping under a mosquito bed net treated with insecticide is ineffective and harmful to human health. 2020-10-26 60.0 69.2 82.1 87.0” |  |

*Why E109_T17 is the main estimate:* Claim-level breakdown of the main effect.

### E110 — In Survey Experiment (Study 2), Summary Mode versus Random News (Control) on Mean fact-checking accuracy, for Claim STS014, at Wave 1

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E110_T17 | main | Table 17, col Summary, row STS014 | Unadjusted means |  | 72.9 |  |  | 87.0 |  |  |  |  |  |  |  |  |  |  |  |  | p. 38 ✓ “STS014 Mixed Scientific American magazine warned that 5G technology is not safe. 2020-10-20 79.4 72.9 87.0 89.1” |  |

*Why E110_T17 is the main estimate:* Claim-level breakdown of the main effect.

### E111 — In Survey Experiment (Study 2), Exploratory Mode versus Random News (Control) on Mean fact-checking accuracy, for Claim STS014, at Wave 1

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E111_T17 | main | Table 17, col Exploratory, row STS014 | Unadjusted means |  | 72.9 |  |  | 89.1 |  |  |  |  |  |  |  |  |  |  |  |  | p. 38 ✓ “STS014 Mixed Scientific American magazine warned that 5G technology is not safe. 2020-10-20 79.4 72.9 87.0 89.1” |  |

*Why E111_T17 is the main estimate:* Claim-level breakdown of the main effect.

### E112 — In Survey Experiment (Study 2), Exploratory Mode versus Summary Mode on Mean fact-checking accuracy, for Claim STS014, at Wave 1

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E112_T17 | main | Table 17, col Exploratory, row STS014 | Unadjusted means |  | 87.0 |  |  | 89.1 |  |  |  |  |  |  |  |  |  |  |  |  | p. 38 ✓ “STS014 Mixed Scientific American magazine warned that 5G technology is not safe. 2020-10-20 79.4 72.9 87.0 89.1” |  |

*Why E112_T17 is the main estimate:* Claim-level breakdown of the main effect.

### E113 — In Post-hoc comparison of tools, Althea versus Perplexity on Correct verdicts

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E113_T11 | main | Table 11, col Althea, row Correct / 10 | Count of correct verdicts |  | 8 |  |  | 10 |  |  |  |  |  |  |  |  |  |  |  |  | p. 35 ✓ “Correct / 10 10 8 10 8 9” | p. 36 ✓ “Althea and ChatGPT both reached the correct verdict on all ten claims; Perplexity and Google Search each missed two, and Google AI Mode missed one (Table 11).” |

*Why E113_T11 is the main estimate:* Main table for tool comparisons.

### E114 — In Post-hoc comparison of tools, Althea versus ChatGPT on Correct verdicts

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E114_T11 | main | Table 11, col Althea, row Correct / 10 | Count of correct verdicts |  | 10 |  |  | 10 |  |  |  |  |  |  |  |  |  |  |  |  | p. 35 ✓ “Correct / 10 10 8 10 8 9” | p. 36 ✓ “Althea and ChatGPT both reached the correct verdict on all ten claims; Perplexity and Google Search each missed two, and Google AI Mode missed one (Table 11).” |

*Why E114_T11 is the main estimate:* Main table for tool comparisons.

### E115 — In Post-hoc comparison of tools, Althea versus Google Search on Correct verdicts

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E115_T11 | main | Table 11, col Althea, row Correct / 10 | Count of correct verdicts |  | 8 |  |  | 10 |  |  |  |  |  |  |  |  |  |  |  |  | p. 35 ✓ “Correct / 10 10 8 10 8 9” | p. 36 ✓ “Althea and ChatGPT both reached the correct verdict on all ten claims; Perplexity and Google Search each missed two, and Google AI Mode missed one (Table 11).” |

*Why E115_T11 is the main estimate:* Main table for tool comparisons.

### E116 — In Post-hoc comparison of tools, Althea versus Google AI Mode on Correct verdicts

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E116_T11 | main | Table 11, col Althea, row Correct / 10 | Count of correct verdicts |  | 9 |  |  | 10 |  |  |  |  |  |  |  |  |  |  |  |  | p. 35 ✓ “Correct / 10 10 8 10 8 9” | p. 36 ✓ “Althea and ChatGPT both reached the correct verdict on all ten claims; Perplexity and Google Search each missed two, and Google AI Mode missed one (Table 11).” |

*Why E116_T11 is the main estimate:* Main table for tool comparisons.

### Estimands without a number

- E23: Figure 5 plots standardizes change in Source Analysis but provides no numerical labels for the bars, and the text only gives a range across strategies.
- E24: Figure 5 plots standardizes change in Source Analysis but provides no numerical labels for the bars, and the text only gives a range across strategies.
- E25: Figure 5 plots standardizes change in Source Analysis but provides no numerical labels for the bars.
- E26: Figure 5 plots standardizes change in Source Analysis but provides no numerical labels for the bars.
- E28: Figure 5 plots standardizes change in Expert Search but provides no numerical labels for the bars for Exploratory vs Control.
- E29: Figure 5 plots standardizes change in Expert Search but provides no numerical labels for the bars for Self-search vs Control.
- E30: Figure 5 plots standardizes change in Expert Search but provides no numerical labels for the exact difference between Exploratory and Summary.
- E33: Figure 5 plots standardizes change in Perspective Integration but provides no numerical labels for Self-search.
- E35: Figure 5 plots standardizes change in Multi-hop reasoning but provides no numerical labels.
- E36: Figure 5 plots standardizes change in Multi-hop reasoning but provides no numerical labels.
- E37: Figure 5 plots standardizes change in Multi-hop reasoning but provides no numerical labels.
- E38: Figure 5 plots standardizes change in Multi-hop reasoning but provides no numerical labels.
- E39: Figure 5 plots standardizes change in Evidence synthesis but provides no numerical labels.
- E40: Figure 5 plots standardizes change in Evidence synthesis but provides no numerical labels.
- E41: Figure 5 shows bar charts for this difference but prints no numbers.
- E42: Figure 5 shows bar charts for this difference but prints no numbers.
- E43: Figure 5 shows bar charts for this difference but prints no numbers.
- E44: Figure 5 shows bar charts for this difference but prints no numbers.
- E45: Figure 5 shows bar charts for this difference but prints no numbers.
- E47: Figure 5 shows bar charts for this difference but prints no numbers.
- E48: Figure 5 shows bar charts for this difference but prints no numbers.
- E49: Figure 5 shows bar charts for this difference but prints no numbers.
- E51: Figure 5 shows bar charts for this difference but prints no numbers.
- E52: Figure 5 shows bar charts for this difference but prints no numbers.
- E53: Figure 5 shows bar charts for this difference but prints no numbers.
- E54: Figure 5 shows bar charts for this difference but prints no numbers.
- E55: Figure 5 shows bar charts for this difference but prints no numbers.
- E56: Figure 5 shows bar charts for this difference but prints no numbers.
- E57: Figure 5 shows bar charts for this difference but prints no numbers.
- E58: Figure 5 shows bar charts for this difference but prints no numbers.

### Effect estimates in the exhibits that belong to no estimand

- Table 1, row gpt-3.5-turbo, column Macro: gpt-3.5-turbo Macro F1 score on AVeriTeC Benchmark Evaluation
- Table 4, Panel A, row Control, column W2: Control condition Wave 2 accuracy on repeated items
- Table 5, row Summary Mode, column DiD vs. Control: Difference-in-differences in accuracy change for Summary Mode versus Control
- Table 18, row Party identification, column Model 1: Main effect of Party identification on overall improvement in claims out of 5

*Pass c was asked in 3 request(s) of 40, 40, 36 estimands.*

## d. Study, task and arm variables

| field | value |
|---|---|
| scale | "micro" (p. 1 ✓) |
| research_design | "online_rct" (p. 11 ✓) |
| identification_strategy | "random_assignment" (p. 11 ✓) |
| experimental_design | "across_person" (p. 11 ✓) |
| unit_of_analysis | "individual" (p. 12 ✓) |
| data_source | ["worker_household_survey"] (p. 11 ✓) |
| period_start_year | 2025 (p. 9 ✓) |
| period_start_month | 1 |
| period_end_year | 2025 (p. 9 ✓) |
| period_end_month | 9 |
| sample_size | 961 (p. 11 ✓) |
| preregistered | "not_stated" (p. 1 ✓) |
| preregistration_id | null |
| also_reported_in | null |
| incentivized | "no" (p. 11 ✓) |
| focus_topic | "other" [proposed: metalearning] (p. 3 ✓) |
| focus_topic_secondary | [] |
| focus_dimension | ["supply"] (p. 3 ✓) |
| study_notes | "The paper includes a benchmark evaluation, a survey experiment, and a post-hoc comparison. The RCT (Study 2) comprises the main analysis with human participants." |

### Task T1

| field | value |
|---|---|
| task_id | "T1" |
| task_name | "AVeriTeC Benchmark Evaluation" |
| task_label | "evaluating_classifying" (p. 1 ✗) |
| soc_major_group | "not_applicable" (p. 7 ✓) |
| task_structure | "closed" (p. 8 ✓) |
| task_embodiment | "remote" (p. 1 ✗) |
| task_notes | "Benchmark comparison using AI without human subjects." |

**Arm C**

| field | value |
|---|---|
| arm_id | "C" |
| arm_label | "baseline" |
| is_baseline | true |
| control_type | "other_ai" (p. 7 ✓) |
| sample_population | "AVeriTeC development set claims" (p. 8 ✓) |
| sample_population_type | "ai_alone" (p. 8 ✓) |
| sample_expertise | "not_applicable" (p. 7 ✓) |
| sample_representativeness | "not_applicable" (p. 7 ✓) |
| countries | ["online, unspecified"] (p. 8 ✓) |
| n_arm | null (p. 7 ✓) |
| arm_description | "The AVeriTeC shared-task pipeline" (p. 7 ✓) |
| arm_notes | null |
| ai_model | "BART/BERT models" (p. 7 ✓) |
| ai_role | "ai_only" (p. 7 ✓) |
| ai_use_required | null |
| is_agentic | false (p. 7 ✓) |
| ai_measure | "experimental_access" (p. 7 ✓) |

**Arm C2**

| field | value |
|---|---|
| arm_id | "C2" |
| arm_label | "gpt-3.5-turbo" |
| is_baseline | true |
| control_type | "other_ai" (p. 7 ✓) |
| sample_population | "AVeriTeC development set claims" (p. 8 ✓) |
| sample_population_type | "ai_alone" (p. 8 ✓) |
| sample_expertise | "not_applicable" (p. 7 ✓) |
| sample_representativeness | "not_applicable" (p. 7 ✓) |
| countries | ["online, unspecified"] (p. 8 ✓) |
| n_arm | null (p. 7 ✓) |
| arm_description | "GPT-3.5-turbo predicting labels directly without evidence retrieval" (p. 7 ✓) |
| arm_notes | null |
| ai_model | "GPT-3.5-turbo" (p. 7 ✓) |
| ai_role | "ai_only" (p. 7 ✓) |
| ai_use_required | null |
| is_agentic | false (p. 7 ✓) |
| ai_measure | "experimental_access" (p. 7 ✓) |

**Arm C3**

| field | value |
|---|---|
| arm_id | "C3" |
| arm_label | "SynApSe" |
| is_baseline | true |
| control_type | "other_ai" (p. 7 ✓) |
| sample_population | "AVeriTeC development set claims" (p. 8 ✓) |
| sample_population_type | "ai_alone" (p. 8 ✓) |
| sample_expertise | "not_applicable" (p. 7 ✓) |
| sample_representativeness | "not_applicable" (p. 7 ✓) |
| countries | ["online, unspecified"] (p. 8 ✓) |
| n_arm | null (p. 7 ✓) |
| arm_description | "SynApSe utilizing question enrichment and LLM ensembles" (p. 7 ✓) |
| arm_notes | null |
| ai_model | "SynApSe (ensemble LLMs)" (p. 7 ✓) |
| ai_role | "ai_only" (p. 7 ✓) |
| ai_use_required | null |
| is_agentic | false (p. 7 ✓) |
| ai_measure | "experimental_access" (p. 7 ✓) |

**Arm T1**

| field | value |
|---|---|
| arm_id | "T1" |
| arm_label | "Althea" |
| is_baseline | false |
| control_type | null (p. 3 ✓) |
| sample_population | "AVeriTeC development set claims" (p. 8 ✓) |
| sample_population_type | "ai_alone" (p. 8 ✓) |
| sample_expertise | "not_applicable" (p. 3 ✓) |
| sample_representativeness | "not_applicable" (p. 7 ✓) |
| countries | ["online, unspecified"] (p. 8 ✓) |
| n_arm | null (p. 3 ✓) |
| arm_description | "Althea retrieval-augmented fact-checking system" (p. 3 ✓) |
| arm_notes | null |
| ai_model | "Althea (gpt-oss-120b)" (p. 7 ✓) |
| ai_role | "ai_only" (p. 1 ✗) |
| ai_use_required | null |
| is_agentic | false (p. 3 ✓) |
| ai_measure | "experimental_access" (p. 1 ✗) |

### Task T2

| field | value |
|---|---|
| task_id | "T2" |
| task_name | "Evaluating the accuracy of news claims online" |
| task_label | "evaluating_classifying" (p. 12 ✓) |
| soc_major_group | "not_applicable" (p. 11 ✗) |
| task_structure | "closed" (p. 13 ✓) |
| task_embodiment | "remote" (p. 11 ✗) |
| task_notes | "Main experiment measuring immediate and persistent effects of AI assistance." |

**Arm C4**

| field | value |
|---|---|
| arm_id | "C4" |
| arm_label | "Random News (Control)" |
| is_baseline | true |
| control_type | "placebo_tool" (p. 12 ✓) |
| sample_population | "Adults in the United States recruited via CloudResearch" (p. 11 ✓) |
| sample_population_type | "general_population" (p. 11 ✓) |
| sample_expertise | "novice" (p. 11 ✓) |
| sample_representativeness | "non_representative_sample" (p. 11 ✓) |
| countries | ["United States"] (p. 11 ✓) |
| n_arm | 219 (p. 11 ✓) |
| arm_description | "Random but thematically related static news articles" (p. 12 ✓) |
| arm_notes | null |
| ai_model | null |
| ai_role | "none" (p. 12 ✓) |
| ai_use_required | null |
| is_agentic | null |
| ai_measure | null |

**Arm C5**

| field | value |
|---|---|
| arm_id | "C5" |
| arm_label | "Self-search" |
| is_baseline | true |
| control_type | "no_ai_concurrent" (p. 12 ✓) |
| sample_population | "Adults in the United States recruited via CloudResearch" (p. 11 ✓) |
| sample_population_type | "general_population" (p. 11 ✓) |
| sample_expertise | "novice" (p. 11 ✓) |
| sample_representativeness | "non_representative_sample" (p. 11 ✓) |
| countries | ["United States"] (p. 11 ✓) |
| n_arm | 321 (p. 11 ✓) |
| arm_description | "Self-directed verification without algorithmic assistance" (p. 12 ✓) |
| arm_notes | null |
| ai_model | null |
| ai_role | "none" (p. 12 ✓) |
| ai_use_required | null |
| is_agentic | null |
| ai_measure | null |

**Arm T2**

| field | value |
|---|---|
| arm_id | "T2" |
| arm_label | "Summary Mode" |
| is_baseline | false |
| control_type | null (p. 12 ✓) |
| sample_population | "Adults in the United States recruited via CloudResearch" (p. 11 ✓) |
| sample_population_type | "general_population" (p. 11 ✓) |
| sample_expertise | "novice" (p. 11 ✓) |
| sample_representativeness | "non_representative_sample" (p. 11 ✓) |
| countries | ["United States"] (p. 11 ✓) |
| n_arm | 218 (p. 11 ✓) |
| arm_description | "AI-generated synthesized verdict and supporting evidence" (p. 12 ✓) |
| arm_notes | null |
| ai_model | "Althea (gpt-oss-120b)" (p. 12 ✓) |
| ai_role | "ai_advice" (p. 12 ✓) |
| ai_use_required | "required" (p. 12 ✓) |
| is_agentic | false (p. 12 ✓) |
| ai_measure | "experimental_access" (p. 12 ✓) |

**Arm T3**

| field | value |
|---|---|
| arm_id | "T3" |
| arm_label | "Exploratory Mode" |
| is_baseline | false |
| control_type | null (p. 12 ✓) |
| sample_population | "Adults in the United States recruited via CloudResearch" (p. 11 ✓) |
| sample_population_type | "general_population" (p. 11 ✓) |
| sample_expertise | "novice" (p. 11 ✓) |
| sample_representativeness | "non_representative_sample" (p. 11 ✓) |
| countries | ["United States"] (p. 11 ✓) |
| n_arm | 203 (p. 11 ✓) |
| arm_description | "Interactive modular AI assistance via Althea's sidebar" (p. 12 ✓) |
| arm_notes | null |
| ai_model | "Althea (gpt-oss-120b)" (p. 12 ✓) |
| ai_role | "open_ended_assistance" (p. 12 ✓) |
| ai_use_required | "required" (p. 12 ✓) |
| is_agentic | false (p. 12 ✓) |
| ai_measure | "experimental_access" (p. 12 ✓) |

### Task T3

| field | value |
|---|---|
| task_id | "T3" |
| task_name | "Post-hoc comparison of tools" |
| task_label | "evaluating_classifying" (p. 1 ✓) |
| soc_major_group | "not_applicable" (p. 1 ✓) |
| task_structure | "closed" (p. 35 ✗) |
| task_embodiment | "remote" (p. 1 ✓) |
| task_notes | "Post-hoc AI-only comparison task." |

**Arm C6**

| field | value |
|---|---|
| arm_id | "C6" |
| arm_label | "Perplexity" |
| is_baseline | true |
| control_type | "other_ai" (p. 35 ✓) |
| sample_population | "Ten selected claims from the stimulus pool" (p. 35 ✓) |
| sample_population_type | "ai_alone" (p. 35 ✓) |
| sample_expertise | "not_applicable" (p. 35 ✓) |
| sample_representativeness | "not_applicable" (p. 35 ✓) |
| countries | ["online, unspecified"] (p. 35 ✓) |
| n_arm | null (p. 35 ✓) |
| arm_description | "Perplexity AI conversational search engine" (p. 35 ✓) |
| arm_notes | null |
| ai_model | "Perplexity (Sonar)" (p. 35 ✓) |
| ai_role | "ai_only" (p. 35 ✓) |
| ai_use_required | null |
| is_agentic | false (p. 35 ✓) |
| ai_measure | "experimental_access" (p. 35 ✓) |

**Arm C7**

| field | value |
|---|---|
| arm_id | "C7" |
| arm_label | "ChatGPT" |
| is_baseline | true |
| control_type | "other_ai" (p. 35 ✓) |
| sample_population | "Ten selected claims from the stimulus pool" (p. 35 ✓) |
| sample_population_type | "ai_alone" (p. 35 ✓) |
| sample_expertise | "not_applicable" (p. 35 ✓) |
| sample_representativeness | "not_applicable" (p. 35 ✓) |
| countries | ["online, unspecified"] (p. 35 ✓) |
| n_arm | null (p. 35 ✓) |
| arm_description | "ChatGPT language model" (p. 35 ✓) |
| arm_notes | null |
| ai_model | "ChatGPT (GPT-5)" (p. 35 ✓) |
| ai_role | "ai_only" (p. 35 ✓) |
| ai_use_required | null |
| is_agentic | false (p. 35 ✓) |
| ai_measure | "experimental_access" (p. 35 ✓) |

**Arm C8**

| field | value |
|---|---|
| arm_id | "C8" |
| arm_label | "Google Search" |
| is_baseline | true |
| control_type | "placebo_tool" (p. 35 ✓) |
| sample_population | "Ten selected claims from the stimulus pool" (p. 35 ✓) |
| sample_population_type | "ai_alone" (p. 35 ✓) |
| sample_expertise | "not_applicable" (p. 35 ✓) |
| sample_representativeness | "not_applicable" (p. 35 ✓) |
| countries | ["online, unspecified"] (p. 35 ✓) |
| n_arm | null (p. 35 ✓) |
| arm_description | "Organic results from Google Search" (p. 35 ✓) |
| arm_notes | null |
| ai_model | null |
| ai_role | "none" (p. 35 ✓) |
| ai_use_required | null |
| is_agentic | null |
| ai_measure | null |

**Arm C9**

| field | value |
|---|---|
| arm_id | "C9" |
| arm_label | "Google AI Mode" |
| is_baseline | true |
| control_type | "other_ai" (p. 35 ✓) |
| sample_population | "Ten selected claims from the stimulus pool" (p. 35 ✓) |
| sample_population_type | "ai_alone" (p. 35 ✓) |
| sample_expertise | "not_applicable" (p. 35 ✓) |
| sample_representativeness | "not_applicable" (p. 35 ✓) |
| countries | ["online, unspecified"] (p. 35 ✓) |
| n_arm | null (p. 35 ✓) |
| arm_description | "Google's Gemini-based AI Mode" (p. 35 ✓) |
| arm_notes | null |
| ai_model | "Google AI Mode (Gemini-based)" (p. 35 ✓) |
| ai_role | "ai_only" (p. 35 ✓) |
| ai_use_required | null |
| is_agentic | false (p. 35 ✓) |
| ai_measure | "experimental_access" (p. 35 ✓) |

**Arm T4**

| field | value |
|---|---|
| arm_id | "T4" |
| arm_label | "Althea" |
| is_baseline | false |
| control_type | null (p. 15 ✓) |
| sample_population | "Ten selected claims from the stimulus pool" (p. 35 ✓) |
| sample_population_type | "ai_alone" (p. 35 ✓) |
| sample_expertise | "not_applicable" (p. 1 ✗) |
| sample_representativeness | "not_applicable" (p. 35 ✓) |
| countries | ["online, unspecified"] (p. 35 ✓) |
| n_arm | null (p. 15 ✓) |
| arm_description | "Althea's claim verification outputs" (p. 15 ✓) |
| arm_notes | null |
| ai_model | "Althea (gpt-oss-120b)" (p. 7 ✗) |
| ai_role | "ai_only" (p. 1 ✗) |
| ai_use_required | null |
| is_agentic | false (p. 1 ✗) |
| ai_measure | "experimental_access" (p. 1 ✗) |

## The assembled record and its checks

3 task(s), 13 arm(s), 154 result row(s) (59 reference-arm rows, 145 marked main). Quotes found: 420/435.

### Result rows

| task | arm | vs | measure | subgroup | horizon | role | main | n | mean | sd | effect | se | p | source |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| T1 | C |  | Macro-F1 | full sample |  | reference | ✓ |  | 0.38 |  |  |  |  | Table 1, col Macro, row Althea |
| T1 | T1 | C | Macro-F1 | full sample |  | main | ✓ |  | 0.57 |  |  |  |  | Table 1, col Macro, row Althea |
| T1 | C2 |  | Macro-F1 | full sample |  | reference | ✓ |  | 0.48 |  |  |  |  | Table 1, col Macro, row Althea |
| T1 | T1 | C2 | Macro-F1 | full sample |  | main | ✓ |  | 0.57 |  |  |  |  | Table 1, col Macro, row Althea |
| T1 | C3 |  | Macro-F1 | full sample |  | reference | ✓ |  | 0.53 |  |  |  |  | Table 1, col Macro, row Althea |
| T1 | T1 | C3 | Macro-F1 | full sample |  | main | ✓ |  | 0.57 |  |  |  |  | Table 1, col Macro, row Althea |
| T1 | C |  | Supported F1 | full sample |  | reference | ✓ |  | 0.41 |  |  |  |  | Table 1, col Sup, row Althea |
| T1 | T1 | C | Supported F1 | full sample |  | main | ✓ |  | 0.68 |  |  |  |  | Table 1, col Sup, row Althea |
| T1 | C2 |  | Supported F1 | full sample |  | reference | ✓ |  | 0.62 |  |  |  |  | Table 1, col Sup, row Althea |
| T1 | T1 | C2 | Supported F1 | full sample |  | main | ✓ |  | 0.68 |  |  |  |  | Table 1, col Sup, row Althea |
| T1 | C3 |  | Supported F1 | full sample |  | reference | ✓ |  | 0.61 |  |  |  |  | Table 1, col Sup, row Althea |
| T1 | T1 | C3 | Supported F1 | full sample |  | main | ✓ |  | 0.68 |  |  |  |  | Table 1, col Sup, row Althea |
| T1 | C |  | Refuted F1 | full sample |  | reference | ✓ |  | 0.61 |  |  |  |  | Table 1, col Ref, row Althea |
| T1 | T1 | C | Refuted F1 | full sample |  | main | ✓ |  | 0.8 |  |  |  |  | Table 1, col Ref, row Althea |
| T1 | C2 |  | Refuted F1 | full sample |  | reference | ✓ |  | 0.71 |  |  |  |  | Table 1, col Ref, row Althea |
| T1 | T1 | C2 | Refuted F1 | full sample |  | main | ✓ |  | 0.8 |  |  |  |  | Table 1, col Ref, row Althea |
| T1 | C3 |  | Refuted F1 | full sample |  | reference | ✓ |  | 0.84 |  |  |  |  | text |
| T1 | T1 | C3 | Refuted F1 | full sample |  | main | ✓ |  | 0.8 |  | -0.04 |  |  | text |
| T1 | T1 | C3 | Refuted F1 | full sample |  | supporting |  |  | 0.8 |  |  |  |  | Table 1, col Ref, row Althea |
| T1 | C |  | Nee+Conf F1 | full sample |  | reference | ✓ |  | 0.13 |  |  |  |  | Table 1, col Nee+Conf, row Althea |
| T1 | T1 | C | Nee+Conf F1 | full sample |  | main | ✓ |  | 0.23 |  |  |  |  | Table 1, col Nee+Conf, row Althea |
| T1 | C2 |  | Nee+Conf F1 | full sample |  | reference | ✓ |  | 0.11 |  |  |  |  | Table 1, col Nee+Conf, row Althea |
| T1 | T1 | C2 | Nee+Conf F1 | full sample |  | main | ✓ |  | 0.23 |  |  |  |  | Table 1, col Nee+Conf, row Althea |
| T1 | C3 |  | Nee+Conf F1 | full sample |  | reference | ✓ |  | 0.14 |  |  |  |  | text |
| T1 | T1 | C3 | Nee+Conf F1 | full sample |  | main | ✓ |  | 0.23 |  | 64 |  |  | text |
| T1 | T1 | C3 | Nee+Conf F1 | full sample |  | supporting |  |  | 0.23 |  |  |  |  | Table 1, col Nee+Conf, row Althea |
| T2 | C4 |  | Mean fact-checking accuracy | full sample | Wave 1 | reference | ✓ |  | 59.1 |  |  |  |  | text |
| T2 | T2 | C4 | Mean fact-checking accuracy | full sample | Wave 1 | main | ✓ |  | 84.0 |  | 1.04 |  | < .001 | text |
| T2 | T2 | C4 | Mean fact-checking accuracy | full sample | Wave 1 | robustness |  |  | 84.0 |  |  |  |  | Table 19, col Naive W1, row Summary Mode |
| T2 | T2 | C4 | Mean fact-checking accuracy | full sample | Wave 1 | robustness |  |  | 85.2 |  |  |  |  | Table 19, col Corrected W1, row Summary Mode |
| T2 | T3 | C4 | Mean fact-checking accuracy | full sample | Wave 1 | main | ✓ |  | 83.5 |  | 1.00 |  | < .001 | text |
| T2 | T3 | C4 | Mean fact-checking accuracy | full sample | Wave 1 | robustness |  |  | 83.5 |  |  |  |  | Table 19, col Naive W1, row Exploratory Mode |
| T2 | T3 | C4 | Mean fact-checking accuracy | full sample | Wave 1 | robustness |  |  | 84.1 |  |  |  |  | Table 19, col Corrected W1, row Exploratory Mode |
| T2 | C5 | C4 | Mean fact-checking accuracy | full sample | Wave 1 | main | ✓ |  | 73.2 |  |  |  | < .001 | text |
| T2 | C5 | C4 | Mean fact-checking accuracy | full sample | Wave 1 | robustness |  |  | 73.2 |  |  |  |  | Table 19, col Naive W1, row Self-search |
| T2 | C5 | C4 | Mean fact-checking accuracy | full sample | Wave 1 | robustness |  |  | 75.8 |  |  |  |  | Table 19, col Corrected W1, row Self-search |
| T2 | T2 |  | Mean fact-checking accuracy | full sample | Wave 1 | reference | ✓ |  | 84.0 |  |  |  |  | text |
| T2 | T3 | T2 | Mean fact-checking accuracy | full sample | Wave 1 | main | ✓ |  | 83.5 |  | 0.02 |  | 0.811 | text |
| T2 | C4 |  | Fact-checking confidence | full sample | Wave 1 | reference | ✓ |  | 3.8 |  |  |  |  | text |
| T2 | T2 | C4 | Fact-checking confidence | full sample | Wave 1 | main | ✓ |  | 4.43 |  | 0.88 |  | < .001 | text |
| T2 | T3 | C4 | Fact-checking confidence | full sample | Wave 1 | main | ✓ |  | 4.38 |  | 0.77 |  | < .001 | text |
| T2 | C5 | C4 | Fact-checking confidence | full sample | Wave 1 | main | ✓ |  | 4.0 |  |  |  |  | text |
| T2 | T2 |  | Fact-checking confidence | full sample | Wave 1 | reference | ✓ |  | 4.43 |  |  |  |  | text |
| T2 | T3 | T2 | Fact-checking confidence | full sample | Wave 1 | main | ✓ |  | 4.38 |  |  |  |  | text |
| T2 | C4 |  | Willingness to share | full sample | Wave 1 | reference | ✓ |  | -0.14 | 0.4 |  |  |  | Table 16, col Summary Mode, row After 1 Intervention |
| T2 | T2 | C4 | Willingness to share | full sample | Wave 1 | main | ✓ |  | -1.85 | 0.83 |  |  |  | Table 16, col Summary Mode, row After 1 Intervention |
| T2 | T3 | C4 | Willingness to share | full sample | Wave 1 | main | ✓ |  | -2.06 | 0.89 |  |  |  | Table 16, col Exploratory Mode, row After 1 Intervention |
| T2 | C4 |  | Strategy use: Expert search | full sample | Wave 1 | reference | ✓ |  |  |  |  |  |  | text |
| T2 | T2 | C4 | Strategy use: Expert search | full sample | Wave 1 | main | ✓ |  |  |  | 0.72 |  |  | text |
| T2 | C4 |  | Strategy use: Perspective integration | full sample | Wave 1 | reference | ✓ |  |  |  |  |  |  | text |
| T2 | T2 | C4 | Strategy use: Perspective integration | full sample | Wave 1 | main | ✓ |  |  |  | 0.41 |  |  | text |
| T2 | T3 | C4 | Strategy use: Perspective integration | full sample | Wave 1 | main | ✓ |  |  |  | 1.51 |  |  | text |
| T2 | T2 |  | Strategy use: Perspective integration | full sample | Wave 1 | reference | ✓ |  | 0.41 |  |  |  |  | text |
| T2 | T3 | T2 | Strategy use: Perspective integration | full sample | Wave 1 | main | ✓ |  | 1.51 |  |  |  |  | text |
| T2 | T2 |  | Number of distinct strategies used | full sample | Wave 1 | reference | ✓ |  | 3.12 | 1.83 |  |  |  | text |
| T2 | T3 | T2 | Number of distinct strategies used | full sample | Wave 1 | main | ✓ |  | 3.99 | 1.58 |  |  |  | text |
| T2 | T3 | T2 | Number of distinct strategies used | full sample | Wave 1 | robustness |  |  |  |  | 1.074 | 0.18 | <.001 | Table 22, col Estimate, row Path a: Condition → Breadth (W1) |
| T2 | T2 |  | Total strategy uses | full sample | Wave 1 | reference | ✓ |  | 2.6 |  |  |  |  | text |
| T2 | T3 | T2 | Total strategy uses | full sample | Wave 1 | main | ✓ |  | 5.51 |  |  |  |  | text |
| T2 | T2 |  | Cognitive load | full sample | Wave 1 | reference | ✓ |  | -0.05 |  |  |  |  | text |
| T2 | T3 | T2 | Cognitive load | full sample | Wave 1 | main | ✓ |  | 0.06 |  |  |  | ns | text |
| T2 | T2 |  | User engagement | full sample | Wave 1 | reference | ✓ |  | 3.62 |  |  |  |  | text |
| T2 | T3 | T2 | User engagement | full sample | Wave 1 | main | ✓ |  | 3.47 |  |  |  | 0.074 | text |
| T2 | C4 |  | Overall improvement | full sample | Wave 1 | reference | ✓ |  | 0.652 |  |  |  |  | Table 18, col Model 1 \| b (SE), row Summary Mode |
| T2 | T2 | C4 | Overall improvement | full sample | Wave 1 | main | ✓ |  |  |  | 1.393 | 0.107 | <.001 | Table 18, col Model 1 \| b (SE), row Summary Mode |
| T2 | T3 | C4 | Overall improvement | full sample | Wave 1 | main | ✓ |  |  |  | 1.438 | 0.109 | <.001 | Table 18, col Model 1 \| b (SE), row Exploratory Mode |
| T2 | C4 |  | Overall improvement | Democrat-leaning vs Republican-leaning | Wave 1 | reference | ✓ |  |  |  |  |  |  | Table 18, col Model 2 \| b (SE), row Summary Mode × Party identification |
| T2 | T2 | C4 | Overall improvement | Democrat-leaning vs Republican-leaning | Wave 1 | main | ✓ |  |  |  | −0.035 | 0.055 | 0.527 | Table 18, col Model 2 \| b (SE), row Summary Mode × Party identification |
| T2 | T3 | C4 | Overall improvement | Democrat-leaning vs Republican-leaning | Wave 1 | main | ✓ |  |  |  | −0.123 | 0.055 | 0.026 | Table 18, col Model 2 \| b (SE), row Exploratory Mode × Party identification |
| T2 | C4 |  | Mean fact-checking accuracy | full sample | After 1 Intervention | reference | ✓ |  | 0.36 | 12.8 |  |  |  | Table 14, col Summary Mode, row After 1 Intervention |
| T2 | T2 | C4 | Mean fact-checking accuracy | full sample | After 1 Intervention | main | ✓ |  | 27.8 | 23.8 |  |  |  | Table 14, col Summary Mode, row After 1 Intervention |
| T2 | T3 | C4 | Mean fact-checking accuracy | full sample | After 1 Intervention | main | ✓ |  | 26.6 | 24.8 |  |  |  | Table 14, col Exploratory Mode, row After 1 Intervention |
| T2 | C4 |  | Mean fact-checking accuracy | full sample | After 2 Interventions | reference | ✓ |  | 0.46 | 18.2 |  |  |  | Table 14, col Summary Mode, row After 2 Interventions |
| T2 | T2 | C4 | Mean fact-checking accuracy | full sample | After 2 Interventions | main | ✓ |  | 35.0 | 33.7 |  |  |  | Table 14, col Summary Mode, row After 2 Interventions |
| T2 | T3 | C4 | Mean fact-checking accuracy | full sample | After 2 Interventions | main | ✓ |  | 33.3 | 34.5 |  |  |  | Table 14, col Exploratory Mode, row After 2 Interventions |
| T2 | C4 |  | Mean fact-checking accuracy | full sample | After 5 Interventions | reference | ✓ |  | 1.82 | 17.1 |  |  |  | Table 14, col Summary Mode, row After 5 Interventions |
| T2 | T2 | C4 | Mean fact-checking accuracy | full sample | After 5 Interventions | main | ✓ |  | 15.8 | 27.4 |  |  |  | Table 14, col Summary Mode, row After 5 Interventions |
| T2 | T3 | C4 | Mean fact-checking accuracy | full sample | After 5 Interventions | main | ✓ |  | 16.2 | 29.5 |  |  |  | Table 14, col Exploratory Mode, row After 5 Interventions |
| T2 | C4 |  | Fact-checking confidence | full sample | After 1 Intervention | reference | ✓ |  | 1.77 |  |  |  |  | Table 15, col Summary Mode, row After 1 Intervention |
| T2 | T2 | C4 | Fact-checking confidence | full sample | After 1 Intervention | main | ✓ |  | 19.7 |  |  |  |  | Table 15, col Summary Mode, row After 1 Intervention |
| T2 | T3 | C4 | Fact-checking confidence | full sample | After 1 Intervention | main | ✓ |  | 21.0 |  |  |  |  | Table 15, col Exploratory Mode, row After 1 Intervention |
| T2 | C4 |  | Fact-checking confidence | full sample | After 2 Interventions | reference | ✓ |  | 2.0 |  |  |  |  | Table 15, col Summary Mode, row After 2 Interventions |
| T2 | T2 | C4 | Fact-checking confidence | full sample | After 2 Interventions | main | ✓ |  | 20.0 |  |  |  |  | Table 15, col Summary Mode, row After 2 Interventions |
| T2 | T3 | C4 | Fact-checking confidence | full sample | After 2 Interventions | main | ✓ |  | 22.0 |  |  |  |  | Table 15, col Exploratory Mode, row After 2 Interventions |
| T2 | C4 |  | Fact-checking confidence | full sample | After 5 Interventions | reference | ✓ |  | 1.36 |  |  |  |  | Table 15, col Summary Mode, row After 5 Interventions |
| T2 | T2 | C4 | Fact-checking confidence | full sample | After 5 Interventions | main | ✓ |  | 20.8 |  |  |  |  | Table 15, col Summary Mode, row After 5 Interventions |
| T2 | T3 | C4 | Fact-checking confidence | full sample | After 5 Interventions | main | ✓ |  | 25.7 |  |  |  |  | Table 15, col Exploratory Mode, row After 5 Interventions |
| T2 | C4 |  | Willingness to share | full sample | After 1 Intervention | reference | ✓ |  | -0.14 |  |  |  |  | Table 16, col Summary Mode, row After 1 Intervention |
| T2 | T2 | C4 | Willingness to share | full sample | After 1 Intervention | main | ✓ |  | -1.85 |  |  |  |  | Table 16, col Summary Mode, row After 1 Intervention |
| T2 | T3 | C4 | Willingness to share | full sample | After 1 Intervention | main | ✓ |  | -2.06 |  |  |  |  | Table 16, col Exploratory Mode, row After 1 Intervention |
| T2 | C4 |  | Willingness to share | full sample | After 2 Interventions | reference | ✓ |  | -0.02 |  |  |  |  | Table 16, col Summary Mode, row After 2 Interventions |
| T2 | T2 | C4 | Willingness to share | full sample | After 2 Interventions | main | ✓ |  | -1.8 |  |  |  |  | Table 16, col Summary Mode, row After 2 Interventions |
| T2 | T3 | C4 | Willingness to share | full sample | After 2 Interventions | main | ✓ |  | -1.24 |  |  |  |  | Table 16, col Exploratory Mode, row After 2 Interventions |
| T2 | C4 |  | Willingness to share | full sample | After 5 Interventions | reference | ✓ |  | 1.04 |  |  |  |  | Table 16, col Summary Mode, row After 5 Interventions |
| T2 | T2 | C4 | Willingness to share | full sample | After 5 Interventions | main | ✓ |  | 0.4 |  |  |  |  | Table 16, col Summary Mode, row After 5 Interventions |
| T2 | T3 | C4 | Willingness to share | full sample | After 5 Interventions | main | ✓ |  | -0.43 |  |  |  |  | Table 16, col Exploratory Mode, row After 5 Interventions |
| T2 | C4 |  | Mean fact-checking accuracy | Claim STS015 | Wave 1 | reference | ✓ |  | 50.0 |  |  |  |  | Table 17, col Summary, row STS015 |
| T2 | T2 | C4 | Mean fact-checking accuracy | Claim STS015 | Wave 1 | main | ✓ |  | 93.0 |  |  |  |  | Table 17, col Summary, row STS015 |
| T2 | T3 | C4 | Mean fact-checking accuracy | Claim STS015 | Wave 1 | main | ✓ |  | 90.1 |  |  |  |  | Table 17, col Exploratory, row STS015 |
| T2 | T2 |  | Mean fact-checking accuracy | Claim STS015 | Wave 1 | reference | ✓ |  | 93.0 |  |  |  |  | Table 17, col Exploratory, row STS015 |
| T2 | T3 | T2 | Mean fact-checking accuracy | Claim STS015 | Wave 1 | main | ✓ |  | 90.1 |  |  |  |  | Table 17, col Exploratory, row STS015 |
| T2 | C4 |  | Mean fact-checking accuracy | Claim STS107 | Wave 1 | reference | ✓ |  | 52.4 |  |  |  |  | Table 17, col Summary, row STS107 |
| T2 | T2 | C4 | Mean fact-checking accuracy | Claim STS107 | Wave 1 | main | ✓ |  | 92.1 |  |  |  |  | Table 17, col Summary, row STS107 |
| T2 | T3 | C4 | Mean fact-checking accuracy | Claim STS107 | Wave 1 | main | ✓ |  | 84.6 |  |  |  |  | Table 17, col Exploratory, row STS107 |
| T2 | T2 |  | Mean fact-checking accuracy | Claim STS107 | Wave 1 | reference | ✓ |  | 92.1 |  |  |  |  | Table 17, col Exploratory, row STS107 |
| T2 | T3 | T2 | Mean fact-checking accuracy | Claim STS107 | Wave 1 | main | ✓ |  | 84.6 |  |  |  |  | Table 17, col Exploratory, row STS107 |
| T2 | C4 |  | Mean fact-checking accuracy | Claim STS006 | Wave 1 | reference | ✓ |  | 51.9 |  |  |  |  | Table 17, col Summary, row STS006 |
| T2 | T2 | C4 | Mean fact-checking accuracy | Claim STS006 | Wave 1 | main | ✓ |  | 90.2 |  |  |  |  | Table 17, col Summary, row STS006 |
| T2 | T3 | C4 | Mean fact-checking accuracy | Claim STS006 | Wave 1 | main | ✓ |  | 87.4 |  |  |  |  | Table 17, col Exploratory, row STS006 |
| T2 | T2 |  | Mean fact-checking accuracy | Claim STS006 | Wave 1 | reference | ✓ |  | 90.2 |  |  |  |  | Table 17, col Exploratory, row STS006 |
| T2 | T3 | T2 | Mean fact-checking accuracy | Claim STS006 | Wave 1 | main | ✓ |  | 87.4 |  |  |  |  | Table 17, col Exploratory, row STS006 |
| T2 | C4 |  | Mean fact-checking accuracy | Claim STS104 | Wave 1 | reference | ✓ |  | 53.4 |  |  |  |  | Table 17, col Summary, row STS104 |
| T2 | T2 | C4 | Mean fact-checking accuracy | Claim STS104 | Wave 1 | main | ✓ |  | 88.1 |  |  |  |  | Table 17, col Summary, row STS104 |
| T2 | T3 | C4 | Mean fact-checking accuracy | Claim STS104 | Wave 1 | main | ✓ |  | 90.3 |  |  |  |  | Table 17, col Exploratory, row STS104 |
| T2 | T2 |  | Mean fact-checking accuracy | Claim STS104 | Wave 1 | reference | ✓ |  | 88.1 |  |  |  |  | Table 17, col Exploratory, row STS104 |
| T2 | T3 | T2 | Mean fact-checking accuracy | Claim STS104 | Wave 1 | main | ✓ |  | 90.3 |  |  |  |  | Table 17, col Exploratory, row STS104 |
| T2 | C4 |  | Mean fact-checking accuracy | Claim STS106 | Wave 1 | reference | ✓ |  | 54.6 |  |  |  |  | Table 17, col Summary, row STS106 |
| T2 | T2 | C4 | Mean fact-checking accuracy | Claim STS106 | Wave 1 | main | ✓ |  | 62.7 |  |  |  |  | Table 17, col Summary, row STS106 |
| T2 | T3 | C4 | Mean fact-checking accuracy | Claim STS106 | Wave 1 | main | ✓ |  | 72.3 |  |  |  |  | Table 17, col Exploratory, row STS106 |
| T2 | T2 |  | Mean fact-checking accuracy | Claim STS106 | Wave 1 | reference | ✓ |  | 62.7 |  |  |  |  | Table 17, col Exploratory, row STS106 |
| T2 | T3 | T2 | Mean fact-checking accuracy | Claim STS106 | Wave 1 | main | ✓ |  | 72.3 |  | +9.6pp |  |  | Table 17, col Exploratory, row STS106 |
| T2 | C4 |  | Mean fact-checking accuracy | Claim STS016 | Wave 1 | reference | ✓ |  | 62.5 |  |  |  |  | Table 17, col Summary, row STS016 |
| T2 | T2 | C4 | Mean fact-checking accuracy | Claim STS016 | Wave 1 | main | ✓ |  | 85.7 |  |  |  |  | Table 17, col Summary, row STS016 |
| T2 | T3 | C4 | Mean fact-checking accuracy | Claim STS016 | Wave 1 | main | ✓ |  | 82.1 |  |  |  |  | Table 17, col Exploratory, row STS016 |
| T2 | T2 |  | Mean fact-checking accuracy | Claim STS016 | Wave 1 | reference | ✓ |  | 85.7 |  |  |  |  | Table 17, col Exploratory, row STS016 |
| T2 | T3 | T2 | Mean fact-checking accuracy | Claim STS016 | Wave 1 | main | ✓ |  | 82.1 |  |  |  |  | Table 17, col Exploratory, row STS016 |
| T2 | C4 |  | Mean fact-checking accuracy | Claim STS001 | Wave 1 | reference | ✓ |  | 63.1 |  |  |  |  | Table 17, col Summary, row STS001 |
| T2 | T2 | C4 | Mean fact-checking accuracy | Claim STS001 | Wave 1 | main | ✓ |  | 77.4 |  |  |  |  | Table 17, col Summary, row STS001 |
| T2 | T3 | C4 | Mean fact-checking accuracy | Claim STS001 | Wave 1 | main | ✓ |  | 80.2 |  |  |  |  | Table 17, col Exploratory, row STS001 |
| T2 | T2 |  | Mean fact-checking accuracy | Claim STS001 | Wave 1 | reference | ✓ |  | 77.4 |  |  |  |  | Table 17, col Exploratory, row STS001 |
| T2 | T3 | T2 | Mean fact-checking accuracy | Claim STS001 | Wave 1 | main | ✓ |  | 80.2 |  |  |  |  | Table 17, col Exploratory, row STS001 |
| T2 | C4 |  | Mean fact-checking accuracy | Claim STS017 | Wave 1 | reference | ✓ |  | 60.7 |  |  |  |  | Table 17, col Summary, row STS017 |
| T2 | T2 | C4 | Mean fact-checking accuracy | Claim STS017 | Wave 1 | main | ✓ |  | 81.8 |  |  |  |  | Table 17, col Summary, row STS017 |
| T2 | T3 | C4 | Mean fact-checking accuracy | Claim STS017 | Wave 1 | main | ✓ |  | 70.0 |  |  |  |  | Table 17, col Exploratory, row STS017 |
| T2 | T2 |  | Mean fact-checking accuracy | Claim STS017 | Wave 1 | reference | ✓ |  | 81.8 |  |  |  |  | Table 17, col Exploratory, row STS017 |
| T2 | T3 | T2 | Mean fact-checking accuracy | Claim STS017 | Wave 1 | main | ✓ |  | 70.0 |  | +11.8pp |  |  | Table 17, col Exploratory, row STS017 |
| T2 | C4 |  | Mean fact-checking accuracy | Claim STS005 | Wave 1 | reference | ✓ |  | 69.2 |  |  |  |  | Table 17, col Summary, row STS005 |
| T2 | T2 | C4 | Mean fact-checking accuracy | Claim STS005 | Wave 1 | main | ✓ |  | 82.1 |  |  |  |  | Table 17, col Summary, row STS005 |
| T2 | T3 | C4 | Mean fact-checking accuracy | Claim STS005 | Wave 1 | main | ✓ |  | 87.0 |  |  |  |  | Table 17, col Exploratory, row STS005 |
| T2 | T2 |  | Mean fact-checking accuracy | Claim STS005 | Wave 1 | reference | ✓ |  | 82.1 |  |  |  |  | Table 17, col Exploratory, row STS005 |
| T2 | T3 | T2 | Mean fact-checking accuracy | Claim STS005 | Wave 1 | main | ✓ |  | 87.0 |  |  |  |  | Table 17, col Exploratory, row STS005 |
| T2 | C4 |  | Mean fact-checking accuracy | Claim STS014 | Wave 1 | reference | ✓ |  | 72.9 |  |  |  |  | Table 17, col Summary, row STS014 |
| T2 | T2 | C4 | Mean fact-checking accuracy | Claim STS014 | Wave 1 | main | ✓ |  | 87.0 |  |  |  |  | Table 17, col Summary, row STS014 |
| T2 | T3 | C4 | Mean fact-checking accuracy | Claim STS014 | Wave 1 | main | ✓ |  | 89.1 |  |  |  |  | Table 17, col Exploratory, row STS014 |
| T2 | T2 |  | Mean fact-checking accuracy | Claim STS014 | Wave 1 | reference | ✓ |  | 87.0 |  |  |  |  | Table 17, col Exploratory, row STS014 |
| T2 | T3 | T2 | Mean fact-checking accuracy | Claim STS014 | Wave 1 | main | ✓ |  | 89.1 |  |  |  |  | Table 17, col Exploratory, row STS014 |
| T3 | C6 |  | Correct verdicts | full sample |  | reference | ✓ |  | 8 |  |  |  |  | Table 11, col Althea, row Correct / 10 |
| T3 | T4 | C6 | Correct verdicts | full sample |  | main | ✓ |  | 10 |  |  |  |  | Table 11, col Althea, row Correct / 10 |
| T3 | C7 |  | Correct verdicts | full sample |  | reference | ✓ |  | 10 |  |  |  |  | Table 11, col Althea, row Correct / 10 |
| T3 | T4 | C7 | Correct verdicts | full sample |  | main | ✓ |  | 10 |  |  |  |  | Table 11, col Althea, row Correct / 10 |
| T3 | C8 |  | Correct verdicts | full sample |  | reference | ✓ |  | 8 |  |  |  |  | Table 11, col Althea, row Correct / 10 |
| T3 | T4 | C8 | Correct verdicts | full sample |  | main | ✓ |  | 10 |  |  |  |  | Table 11, col Althea, row Correct / 10 |
| T3 | C9 |  | Correct verdicts | full sample |  | reference | ✓ |  | 9 |  |  |  |  | Table 11, col Althea, row Correct / 10 |
| T3 | T4 | C9 | Correct verdicts | full sample |  | main | ✓ |  | 10 |  |  |  |  | Table 11, col Althea, row Correct / 10 |

### Checks: 55 failing, 140 warnings

- **fail** `tasks[0].task_label` quote_not_found: quote not found in the PDF text (p. 1): "Evaluation of Althea and baseline claim verification methods on the AVeriTeC dataset of real-world claims"
- **fail** `tasks[0].task_embodiment` quote_not_found: quote not found in the PDF text (p. 1): "baseline claim verification methods on the AVeriTeC dataset of real-world claims"
- **fail** `tasks[0].knowledge_education` quote_not_found: quote not found in the PDF text (p. 1): "Evaluation of Althea and baseline claim verification methods on the AVeriTeC dataset of real-world claims."
- **fail** `tasks[0].arms[3].ai_role` quote_not_found: quote not found in the PDF text (p. 1): "Evaluation of Althea and baseline claim verification methods on the AVeriTeC dataset of real-world claims"
- **fail** `tasks[0].arms[3].ai_measure` quote_not_found: quote not found in the PDF text (p. 1): "Evaluation of Althea and baseline claim verification methods"
- **fail** `tasks[1].soc_major_group` quote_not_found: quote not found in the PDF text (p. 11): "evaluate the accuracy of news claims online"
- **fail** `tasks[1].task_embodiment` quote_not_found: quote not found in the PDF text (p. 11): "evaluate the accuracy of news claims online"
- **fail** `tasks[1].knowledge_education` quote_not_found: quote not found in the PDF text (p. 1): "Participants evaluated the accuracy of news claims online under varying levels of AI assistance"
- **fail** `tasks[2].task_structure` quote_not_found: quote not found in the PDF text (p. 35): "Determining if the tool's verdict matched the ground truth for each claim."
- **fail** `tasks[2].goal_path_specification` quote_not_found: quote not found in the PDF text (p. 35): "Determining if the tool's verdict matched the ground truth for each claim."
- **fail** `tasks[2].arms[4].sample_expertise` quote_not_found: quote not found in the PDF text (p. 1): "Comparison of Althea's outputs on ten claims"
- **fail** `tasks[2].arms[4].ai_model` quote_not_found: quote not found in the PDF text (p. 7): "Althea’s claim verification outputs"
- **fail** `tasks[2].arms[4].ai_role` quote_not_found: quote not found in the PDF text (p. 1): "Comparison of Althea's outputs on ten claims"
- **fail** `tasks[2].arms[4].is_agentic` quote_not_found: quote not found in the PDF text (p. 1): "Comparison of Althea's outputs on ten claims"
- **fail** `tasks[2].arms[4].ai_measure` quote_not_found: quote not found in the PDF text (p. 1): "Comparison of Althea's outputs on ten claims"
- **fail** `tasks[0].results[0].stats:mean` number_not_in_quote: mean = 0.38 does not appear in its quote
- **fail** `tasks[0].results[6].stats:mean` number_not_in_quote: mean = 0.41 does not appear in its quote
- **fail** `tasks[0].results[12].stats:mean` number_not_in_quote: mean = 0.61 does not appear in its quote
- **fail** `tasks[0].results[17].stats:mean` number_not_in_quote: mean = 0.8 does not appear in its quote
- **fail** `tasks[0].results[19].stats:mean` number_not_in_quote: mean = 0.13 does not appear in its quote
- **fail** `tasks[0].results[24].stats:mean` number_not_in_quote: mean = 0.23 does not appear in its quote
- **fail** `tasks[1].results[11].stats:mean` number_not_in_quote: mean = 83.5 does not appear in its quote
- **fail** `tasks[1].results[18].stats:mean` number_not_in_quote: mean = -0.14 does not appear in its quote
- **fail** `tasks[1].results[18].stats:sd` number_not_in_quote: sd = 0.4 does not appear in its quote
- **fail** `tasks[1].results[109]` sign_disagrees: effect_value 11.8 has the opposite sign of mean difference -11.8
- **fail** `tasks[0].arms[0].sample_representativeness` not_in_options: 'not_applicable' is not a category of sample_representativeness
- **fail** `tasks[0].arms[1].sample_representativeness` not_in_options: 'not_applicable' is not a category of sample_representativeness
- **fail** `tasks[0].arms[2].sample_representativeness` not_in_options: 'not_applicable' is not a category of sample_representativeness
- **fail** `tasks[0].arms[3].sample_representativeness` not_in_options: 'not_applicable' is not a category of sample_representativeness
- **fail** `tasks[2].arms[0].sample_representativeness` not_in_options: 'not_applicable' is not a category of sample_representativeness
- **fail** `tasks[2].arms[1].sample_representativeness` not_in_options: 'not_applicable' is not a category of sample_representativeness
- **fail** `tasks[2].arms[2].sample_representativeness` not_in_options: 'not_applicable' is not a category of sample_representativeness
- **fail** `tasks[2].arms[3].sample_representativeness` not_in_options: 'not_applicable' is not a category of sample_representativeness
- **fail** `tasks[2].arms[4].sample_representativeness` not_in_options: 'not_applicable' is not a category of sample_representativeness
- **fail** `estimates[est_E63]` source_cell_mismatch: effect -0.035 is not printed in the cited cell “—” (Table 18, row “Summary Mode × Party identification”, column “Model 2 | b (SE)”)
- **fail** `estimates[est_E64]` source_cell_mismatch: effect -0.123 is not printed in the cited cell “—” (Table 18, row “Exploratory Mode × Party identification”, column “Model 2 | b (SE)”)
- **fail** `estimates[E97_T17]` source_cell_mismatch: effect 9.6 is not printed in the cited cell “72.3” (Table 17, row “STS106”, column “Exploratory”)
- **fail** `estimates[E106_T17]` source_cell_mismatch: effect 11.8 is not printed in the cited cell “70.0” (Table 17, row “STS017”, column “Exploratory”)
- **fail** `estimates[E1_1]` duplicate_source_cell: 3 estimates cite the same cell (Table 1, row 3, column 4): E1_1, E2_1, E3_1
- **fail** `estimates[E4_1]` duplicate_source_cell: 3 estimates cite the same cell (Table 1, row 3, column 1): E4_1, E5_1, E6_1
- **fail** `estimates[E7_1]` duplicate_source_cell: 3 estimates cite the same cell (Table 1, row 3, column 2): E7_1, E8_1, E9_2
- **fail** `estimates[E10_1]` duplicate_source_cell: 3 estimates cite the same cell (Table 1, row 3, column 3): E10_1, E11_1, E12_2
- **fail** `estimates[E21_1]` duplicate_source_cell: 2 estimates cite the same cell (Table 16, row 0, column 2): E21_1, est_E77
- **fail** `estimates[E22_1]` duplicate_source_cell: 2 estimates cite the same cell (Table 16, row 0, column 3): E22_1, est_E78
- **fail** `estimates[E84_T17]` duplicate_source_cell: 2 estimates cite the same cell (Table 17, row 0, column 7): E84_T17, E85_T17
- **fail** `estimates[E87_T17]` duplicate_source_cell: 2 estimates cite the same cell (Table 17, row 1, column 7): E87_T17, E88_T17
- **fail** `estimates[E90_T17]` duplicate_source_cell: 2 estimates cite the same cell (Table 17, row 2, column 7): E90_T17, E91_T17
- **fail** `estimates[E93_T17]` duplicate_source_cell: 2 estimates cite the same cell (Table 17, row 3, column 7): E93_T17, E94_T17
- **fail** `estimates[E96_T17]` duplicate_source_cell: 2 estimates cite the same cell (Table 17, row 4, column 7): E96_T17, E97_T17
- **fail** `estimates[E99_T17]` duplicate_source_cell: 2 estimates cite the same cell (Table 17, row 5, column 7): E99_T17, E100_T17
- **fail** `estimates[E102_T17]` duplicate_source_cell: 2 estimates cite the same cell (Table 17, row 6, column 7): E102_T17, E103_T17
- **fail** `estimates[E105_T17]` duplicate_source_cell: 2 estimates cite the same cell (Table 17, row 7, column 7): E105_T17, E106_T17
- **fail** `estimates[E108_T17]` duplicate_source_cell: 2 estimates cite the same cell (Table 17, row 8, column 7): E108_T17, E109_T17
- **fail** `estimates[E111_T17]` duplicate_source_cell: 2 estimates cite the same cell (Table 17, row 9, column 7): E111_T17, E112_T17
- **fail** `estimates[E113_T11]` duplicate_source_cell: 4 estimates cite the same cell (Table 11, row 10, column 3): E113_T11, E114_T11, E115_T11, E116_T11
- **warn** `tasks[1].results[30].effect:n_obs` number_on_page_not_in_quote: n_obs = 303 is on the cited page but not in the quote
- **warn** `tasks[1].results[38].effect:n_obs` number_on_page_not_in_quote: n_obs = 640 is on the cited page but not in the quote
- **warn** `tasks[1].results[39].effect:n_obs` number_on_page_not_in_quote: n_obs = 640 is on the cited page but not in the quote
- **warn** `tasks[1].results[41].effect:n_obs` number_on_page_not_in_quote: n_obs = 640 is on the cited page but not in the quote
- **warn** `tasks[1].results[42].effect:n_obs` number_on_page_not_in_quote: n_obs = 640 is on the cited page but not in the quote
- **warn** `tasks[1].arms` several_baselines: 2 reference arms and rows compared with a non-reference arm: ['T2']
- **warn** `estimates[E1_1]` number_not_in_source_row: mean_ref = 0.38 is not in the cited row “Althea” nor its SE row
- **warn** `estimates[E2_1]` number_not_in_source_row: mean_ref = 0.48 is not in the cited row “Althea” nor its SE row
- **warn** `estimates[E3_1]` number_not_in_source_row: mean_ref = 0.53 is not in the cited row “Althea” nor its SE row
- **warn** `estimates[E4_1]` number_not_in_source_row: mean_ref = 0.41 is not in the cited row “Althea” nor its SE row
- **warn** `estimates[E5_1]` number_not_in_source_row: mean_ref = 0.62 is not in the cited row “Althea” nor its SE row
- **warn** `estimates[E6_1]` number_not_in_source_row: mean_ref = 0.61 is not in the cited row “Althea” nor its SE row
- **warn** `estimates[E7_1]` number_not_in_source_row: mean_ref = 0.61 is not in the cited row “Althea” nor its SE row
- **warn** `estimates[E8_1]` number_not_in_source_row: mean_ref = 0.71 is not in the cited row “Althea” nor its SE row
- **warn** `estimates[E9_2]` number_not_in_source_row: mean_ref = 0.84 is not in the cited row “Althea” nor its SE row
- **warn** `estimates[E10_1]` number_not_in_source_row: mean_ref = 0.13 is not in the cited row “Althea” nor its SE row
- **warn** `estimates[E11_1]` number_not_in_source_row: mean_ref = 0.11 is not in the cited row “Althea” nor its SE row
- **warn** `estimates[E12_2]` number_not_in_source_row: mean_ref = 0.14 is not in the cited row “Althea” nor its SE row
- **warn** `estimates[E13_2]` number_not_in_source_row: mean_ref = 58.9 is not in the cited row “Summary Mode” nor its SE row
- **warn** `estimates[E13_3]` number_not_in_source_row: mean_ref = 58.2 is not in the cited row “Summary Mode” nor its SE row
- **warn** `estimates[E14_2]` number_not_in_source_row: mean_ref = 58.9 is not in the cited row “Exploratory Mode” nor its SE row
- **warn** `estimates[E14_3]` number_not_in_source_row: mean_ref = 58.2 is not in the cited row “Exploratory Mode” nor its SE row
- **warn** `estimates[E15_2]` number_not_in_source_row: mean_ref = 58.9 is not in the cited row “Self-search” nor its SE row
- **warn** `estimates[E15_3]` number_not_in_source_row: mean_ref = 58.2 is not in the cited row “Self-search” nor its SE row
- **warn** `estimates[est_E46_2]` number_not_in_source_row: se = 0.18 is not in the cited row “Path 𝑎: Condition → Breadth (W1)” nor its SE row
- **warn** `estimates[est_E61]` number_not_in_source_row: mean_ref = 0.652 is not in the cited row “Summary Mode” nor its SE row
- **warn** `estimates[est_E62]` number_not_in_source_row: mean_ref = 0.652 is not in the cited row “Exploratory Mode” nor its SE row
- **warn** `exhibits[Table 1].panels[0].rows[0]` exhibit_row_unreferenced: row “baseline” of Table 1 carries coefficients but no estimate cites it
- **info** `exhibits[Table 1].panels[0].rows[1]` exhibit_row_unreferenced: row “gpt-3.5-turbo” of Table 1 carries coefficients but no estimate cites it
- **warn** `exhibits[Table 1].panels[0].rows[2]` exhibit_row_unreferenced: row “SynApSe” of Table 1 carries coefficients but no estimate cites it
- **warn** `exhibits[Table 11].panels[0].header[1]` exhibit_column_unreferenced: column “Claim” of Table 11 is never cited although the panel is in use
- **warn** `exhibits[Table 11].panels[0].header[2]` exhibit_column_unreferenced: column “Ground truth” of Table 11 is never cited although the panel is in use
- **warn** `exhibits[Table 11].panels[0].header[4]` exhibit_column_unreferenced: column “Perplexity” of Table 11 is never cited although the panel is in use
- **warn** `exhibits[Table 11].panels[0].header[5]` exhibit_column_unreferenced: column “ChatGPT” of Table 11 is never cited although the panel is in use
- **warn** `exhibits[Table 11].panels[0].header[6]` exhibit_column_unreferenced: column “Google Search” of Table 11 is never cited although the panel is in use
- **warn** `exhibits[Table 11].panels[0].header[7]` exhibit_column_unreferenced: column “Google AI Mode” of Table 11 is never cited although the panel is in use
- **warn** `exhibits[Table 14].panels[0].rows[3]` exhibit_row_unreferenced: row “Overall Improvement” of Table 14 carries coefficients but no estimate cites it
- **warn** `exhibits[Table 14].panels[0].header[1]` exhibit_column_unreferenced: column “Control” of Table 14 is never cited although the panel is in use
- **warn** `exhibits[Table 15].panels[0].rows[3]` exhibit_row_unreferenced: row “Overall Improvement” of Table 15 carries coefficients but no estimate cites it
- **warn** `exhibits[Table 15].panels[0].header[1]` exhibit_column_unreferenced: column “Control” of Table 15 is never cited although the panel is in use
- **warn** `exhibits[Table 16].panels[0].rows[3]` exhibit_row_unreferenced: row “Overall Improvement” of Table 16 carries coefficients but no estimate cites it
- **warn** `exhibits[Table 16].panels[0].header[1]` exhibit_column_unreferenced: column “Control” of Table 16 is never cited although the panel is in use
- **warn** `exhibits[Table 17].panels[0].header[1]` exhibit_column_unreferenced: column “Veracity” of Table 17 is never cited although the panel is in use
- **warn** `exhibits[Table 17].panels[0].header[2]` exhibit_column_unreferenced: column “Claim Text” of Table 17 is never cited although the panel is in use
- **warn** `exhibits[Table 17].panels[0].header[3]` exhibit_column_unreferenced: column “Date” of Table 17 is never cited although the panel is in use
- **warn** `exhibits[Table 17].panels[0].header[4]` exhibit_column_unreferenced: column “Baseline” of Table 17 is never cited although the panel is in use
- **warn** `exhibits[Table 17].panels[0].header[5]` exhibit_column_unreferenced: column “Control” of Table 17 is never cited although the panel is in use
- **info** `exhibits[Table 18].panels[0].rows[3]` exhibit_row_unreferenced: row “Party identification” of Table 18 carries coefficients but no estimate cites it
- **warn** `exhibits[Table 18].panels[0].rows[4]` exhibit_row_unreferenced: row “Cognitive reflection” of Table 18 carries coefficients but no estimate cites it
- **warn** `exhibits[Table 18].panels[0].rows[5]` exhibit_row_unreferenced: row “Age (years)” of Table 18 carries coefficients but no estimate cites it
- **warn** `exhibits[Table 18].panels[0].rows[6]` exhibit_row_unreferenced: row “Education (ordinal)” of Table 18 carries coefficients but no estimate cites it
- **warn** `exhibits[Table 18].panels[0].rows[7]` exhibit_row_unreferenced: row “Income (ordinal)” of Table 18 carries coefficients but no estimate cites it
- **warn** `exhibits[Table 18].panels[0].rows[8]` exhibit_row_unreferenced: row “Gender (ordinal)” of Table 18 carries coefficients but no estimate cites it
- **warn** `exhibits[Table 18].panels[0].rows[11]` exhibit_row_unreferenced: row “Residual SE” of Table 18 carries coefficients but no estimate cites it
- **warn** `exhibits[Table 18].panels[0].rows[12]` exhibit_row_unreferenced: row “𝑅2 / Adjusted 𝑅2” of Table 18 carries coefficients but no estimate cites it
- **warn** `exhibits[Table 18].panels[0].rows[13]` exhibit_row_unreferenced: row “𝐹 (df)” of Table 18 carries coefficients but no estimate cites it
- **warn** `exhibits[Table 18].panels[0].header[3]` exhibit_column_unreferenced: column “b (SE)” of Table 18 is never cited although the panel is in use
- **warn** `exhibits[Table 19].panels[0].header[1]` exhibit_column_unreferenced: column “𝑛 completers” of Table 19 is never cited although the panel is in use
- **warn** `exhibits[Table 19].panels[0].header[4]` exhibit_column_unreferenced: column “W2” of Table 19 is never cited although the panel is in use
- **warn** `exhibits[Table 19].panels[0].header[5]` exhibit_column_unreferenced: column “Paired test” of Table 19 is never cited although the panel is in use
- …

## Stability across runs (primary vs r2)

- tasks: 3 of 3 aligned (3 in r2); arms 13 of 13; outcomes 20 of 20
- estimands: 116 in both runs, 0 only here, 0 only in r2
- estimates: 95 stable, 0 with a differing field, 0 without a counterpart in r2, 0 extra in r2
- design cells equal: study 12/14, tasks 9/12, arms 78/104
- design cells over 0 runs and the primary: 105 agree, 24 settled by a majority (uncertainty marker), 0 unsettled (for a coder)

Disagreements:

- `study.research_design`: 'online_rct' by 2 of 3 readings; also quasi_experiment (1)
- `study.data_source`: ('experimental_data',) by 2 of 3 readings; also ('worker_household_survey',) (1)
- `tasks[0].task_label`: 'evaluating_classifying' by 2 of 3 readings; also None (1)
- `tasks[0].arms[0].sample_representativeness`: 'non_representative_sample' by 2 of 3 readings; also not_applicable (1)
- `tasks[0].arms[0].ai_measure`: 'experimental_access' by 2 of 3 readings; also None (1)
- `tasks[0].arms[1].sample_representativeness`: 'non_representative_sample' by 2 of 3 readings; also not_applicable (1)
- `tasks[0].arms[1].ai_measure`: 'experimental_access' by 2 of 3 readings; also None (1)
- `tasks[0].arms[2].sample_representativeness`: 'non_representative_sample' by 2 of 3 readings; also not_applicable (1)
- `tasks[0].arms[2].ai_measure`: 'experimental_access' by 2 of 3 readings; also None (1)
- `tasks[0].arms[3].sample_representativeness`: 'non_representative_sample' by 2 of 3 readings; also not_applicable (1)
- `tasks[1].soc_major_group`: '27' by 2 of 3 readings; also not_applicable (1)
- `tasks[1].arms[0].sample_population_type`: 'crowdworkers_online_panel' by 2 of 3 readings; also general_population (1)
- `tasks[1].arms[1].sample_population_type`: 'crowdworkers_online_panel' by 2 of 3 readings; also general_population (1)
- `tasks[1].arms[2].sample_population_type`: 'crowdworkers_online_panel' by 2 of 3 readings; also general_population (1)
- `tasks[1].arms[3].sample_population_type`: 'crowdworkers_online_panel' by 2 of 3 readings; also general_population (1)
- `tasks[2].task_label`: 'evaluating_classifying' by 2 of 3 readings; also None (1)
- `tasks[2].arms[0].sample_representativeness`: 'non_representative_sample' by 2 of 3 readings; also not_applicable (1)
- `tasks[2].arms[0].ai_measure`: 'experimental_access' by 2 of 3 readings; also None (1)
- `tasks[2].arms[1].sample_representativeness`: 'non_representative_sample' by 2 of 3 readings; also not_applicable (1)
- `tasks[2].arms[1].ai_measure`: 'experimental_access' by 2 of 3 readings; also None (1)
- `tasks[2].arms[2].sample_representativeness`: 'non_representative_sample' by 2 of 3 readings; also not_applicable (1)
- `tasks[2].arms[3].sample_representativeness`: 'non_representative_sample' by 2 of 3 readings; also not_applicable (1)
- `tasks[2].arms[3].ai_measure`: 'experimental_access' by 2 of 3 readings; also None (1)
- `tasks[2].arms[4].sample_representativeness`: 'non_representative_sample' by 2 of 3 readings; also not_applicable (1)
