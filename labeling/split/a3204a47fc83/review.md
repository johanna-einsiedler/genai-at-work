# Split extraction, a trial — Does a general-purpose large language model improve physicians’ clinical reasoning? (a3204a47fc83)

Four passes run 2026-11-30 20:08 with gemini-3.1-pro-preview, prompt version db533ee319+884c340cb8; 109,304 input and 68,267 output tokens, about $1.04. ✓ = the quote was found on its page (✗ not found). The abstract was withheld.

## a. What the paper estimates

### Tasks

| id | name | description | sample | quote |
|---|---|---|---|---|
| T1 | Clinical vignettes | Physicians complete 4-5 standardized clinical vignettes, progressing from initial patient encounter to diagnosis and management. | Physicians in Indonesia, Kenya, and the Netherlands | p. 11 ✓ “we recruited 249 physicians to complete 4-5 clinical patent vignettes in controlled environments” |
| T2 | Follow-up survey | A short survey capturing demographic information, experimental experience, beliefs on AI, and perceived usefulness. | Physicians in Indonesia, Kenya, and the Netherlands | p. 13 ✓ “After completing the vignettes, participants in all three countries were asked to complete a short survey.” |

### Arms

| id | tasks | reference | control type | label | got | sample | n | n printed in | quote |
|---|---|---|---|---|---|---|---|---|---|
| C | T1, T2 | yes | no_ai_concurrent | Without access | Without access to the LLM, asked not to use internet search or scientific manuals | Physicians assigned to the control group |  |  | p. 12 ✓ “control group (those "without access") participants were asked not to use internet search to avoid contamination.” |
| T1 | T1, T2 |  |  | With access | Access to GPT-4o via an online interface | Physicians assigned to the intervention group |  |  | p. 12 ✓ “Intervention group participants were given access to an LLM (GPT-4o) via the OpenAI API through an interface developed by Maastricht University.” |
| C2 | T1 | yes | ai_alone | LLM alone | GPT-4o solving the vignettes zero-shot | GPT-4o |  |  | p. 16 ✓ “we input the vignette cases exactly as they were shown to physicians into GPT-4o just once, using no fine-tuned prompting” |

### Outcomes

| id | measure | unit | better | class | kind | finding type | measured on | how measured | quote |
|---|---|---|---|---|---|---|---|---|---|
| O1 | Percent correct score | percent | up | performance | pass_rate | productivity_quality | output | Weighted sum of present items based on an evidence-based rubric | p. 13 ✓ “The primary outcome was calculated as the weighted sum of present items divided by the weighted sum of total possible items, creating a percent correct score per vignette.” |
| O2 | Inter-quartile Range (IQR) of scores | percent | neutral | performance | dispersion | performance_dispersion | worker | Spread of the percent correct scores | p. 14 ✓ “In Indonesia, we found a larger dispersion of scores or Inter-quartile Range (IQR) for physicians with access” |
| O3 | Standard deviation of scores | percentage points | neutral | performance | dispersion | performance_dispersion | worker | Standard deviation of the percent correct scores | p. 14 ✓ “Standard deviations were larger for physicians with access in Indonesia” |
| O4 | Difference between highest and lowest scores | percent | neutral | performance | dispersion | performance_dispersion | worker | Difference between maximum and minimum scores | p. 14 ✓ “In the Indonesian sample, the difference between the lowest and the highest scorers was greater for those with access” |
| O5 | Agreement with occupation replacement risk | Likert scale | neutral | subjective |  | secondary_outcome | worker | Self-reported on a survey scale | p. 19 ✓ “In response to the statement: "My occupation is at the risk of being replaced by Generative AI in the next 10 years,"” |
| O6 | Agreement with productivity increase | Likert scale | up | subjective |  | secondary_outcome | worker | Self-reported on a survey scale | p. 20 ✓ “The majority of doctors in all three countries agreed with the statement, "Generative AI will make workers in my occupation more productive” |
| O7 | Agreement with stress reduction | Likert scale | up | subjective |  | secondary_outcome | worker | Self-reported on a survey scale | p. 21 ✓ “Another dimension of perceived usefulness is whether the doctors agree with the statement, "Using Generative AI at work will reduce my stress."” |
| O8 | Agreement that using chatbot improved performance | Likert scale | up | subjective |  | secondary_outcome | worker | Self-reported on a survey scale | p. 21 ✓ “The doctors were also asked about their perceptions about the overall usefulness of the LLM in improving performance.” |
| O9 | Agreement that chatbot was useful in providing diagnosis | Likert scale | up | subjective |  | secondary_outcome | worker | Self-reported on a survey scale | p. 22 ✓ “With respect to the tasks that it was most useful for, doctors in Indonesia and Kenya overwhelmingly reported that it was useful for diagnoses” |

### Estimands

| id | task | arm vs ref | outcome | subgroup | horizon | contrast | estimand type | exhibits | statement | quote |
|---|---|---|---|---|---|---|---|---|---|---|
| E1 | T1 | T1 vs C | O1 | Indonesia |  | ai_vs_no_ai |  | Table 2, Figure 2 | In Clinical vignettes, T1 versus C on Percent correct score, for Indonesia. | p. 14 ✓ “The results of the experiment demonstrated that overall physicians in all three countries "with access" to the LLM performed better than those without access.” |
| E2 | T1 | T1 vs C | O1 | Kenya |  | ai_vs_no_ai |  | Table 2, Figure 2 | In Clinical vignettes, T1 versus C on Percent correct score, for Kenya. | p. 14 ✓ “We observed the largest difference between physicians with and without LLM access in the Kenyan sample 18%” |
| E3 | T1 | T1 vs C | O1 | The Netherlands |  | ai_vs_no_ai |  | Table 2, Figure 2 | In Clinical vignettes, T1 versus C on Percent correct score, for The Netherlands. | p. 14 ✓ “and the Netherlands 7.2%” |
| E4 | T1 | T1 vs C | O1 | Indonesia vs Kenya |  | interaction |  | Table 3 | In Clinical vignettes, T1 versus C on Percent correct score, for Indonesia vs Kenya. | p. 15 ✓ “a corresponding larger difference between the Indonesian and Kenyan physicians of 7.3%.” |
| E5 | T1 | T1 vs C | O1 | Indonesia vs The Netherlands |  | interaction |  | Table 3 | In Clinical vignettes, T1 versus C on Percent correct score, for Indonesia vs The Netherlands. | p. 15 ✓ “difference between the Indonesian and Dutch physicians of -3.5%” |
| E6 | T1 | T1 vs C | O1 | Kenya vs The Netherlands |  | interaction |  | Table 3 | In Clinical vignettes, T1 versus C on Percent correct score, for Kenya vs The Netherlands. | p. 15 ✓ “We found a significant reduction in the cross-country difference in mean physicians scores between the Kenyan and Dutch samples (-10.8%).” |
| E7 | T1 | T1 vs C2 | O1 | Indonesia |  | human_ai_vs_ai |  |  | In Clinical vignettes, T1 versus C2 on Percent correct score, for Indonesia. | p. 16 ✓ “In Indonesia, the LLM scored 66.7%, putting it below the 90th percentile (69.4%).” |
| E8 | T1 | T1 vs C2 | O1 | Kenya |  | human_ai_vs_ai |  |  | In Clinical vignettes, T1 versus C2 on Percent correct score, for Kenya. | p. 16 ✓ “In Kenya, the LLM scored 70.2%, putting it below the 75th percentile (72.4%).” |
| E9 | T1 | T1 vs C2 | O1 | The Netherlands |  | human_ai_vs_ai |  |  | In Clinical vignettes, T1 versus C2 on Percent correct score, for The Netherlands. | p. 16 ✓ “While, in the Netherlands the LLM scored 74.2%, putting it above the 90th percentile (72.9%)” |
| E10 | T1 | C vs C2 | O1 | Indonesia |  | human_ai_vs_ai |  |  | In Clinical vignettes, C versus C2 on Percent correct score, for Indonesia. | p. 16 ✓ “the model outperformed the highest-scoring physicians who did not have access to an LLM in Indonesia” |
| E11 | T1 | C vs C2 | O1 | Kenya |  | human_ai_vs_ai |  |  | In Clinical vignettes, C versus C2 on Percent correct score, for Kenya. | p. 16 ✓ “Kenya (LLM=70.2%, Best Physician=64.5%)” |
| E12 | T1 | C vs C2 | O1 | The Netherlands |  | human_ai_vs_ai |  |  | In Clinical vignettes, C versus C2 on Percent correct score, for The Netherlands. | p. 16 ✓ “and the Netherlands (LLM=74.2%, Best Physician=64.4%)” |
| E13 | T1 | T1 vs C | O1 | High Usage vs Low Usage (Indonesia) |  | ai_vs_no_ai |  | Figure 3 | In Clinical vignettes, T1 versus C on Percent correct score, for High Usage vs Low Usage (Indonesia). | p. 16 ✓ “In Indonesia, we found that the High Usage sub-group scored higher than the Low Usage subgroup on our vignettes by 16.1%.” |
| E14 | T1 | T1 vs C | O1 | High Usage vs Low Usage (Kenya) |  | ai_vs_no_ai |  | Figure 3 | In Clinical vignettes, T1 versus C on Percent correct score, for High Usage vs Low Usage (Kenya). | p. 16 ✓ “In Kenya, the estimated difference was 8.4%.” |
| E15 | T1 | T1 vs C | O1 | High Usage vs Low Usage (The Netherlands) |  | ai_vs_no_ai |  | Figure 3 | In Clinical vignettes, T1 versus C on Percent correct score, for High Usage vs Low Usage (The Netherlands). | p. 16 ✓ “In the Netherlands, the difference was 7.5%.” |
| E16 | T1 | T1 vs C | O1 | Internal Medicine (Kenya) |  | ai_vs_no_ai |  | Figure 4 | In Clinical vignettes, T1 versus C on Percent correct score, for Internal Medicine (Kenya). | p. 17 ✓ “estimated mean difference for the internal medicine subgroup in Kenya is 10.7” |
| E17 | T1 | T1 vs C | O1 | Other specializations (Kenya) |  | ai_vs_no_ai |  | Figure 4 | In Clinical vignettes, T1 versus C on Percent correct score, for Other specializations (Kenya). | p. 17 ✓ “while for the physicians in other specialisations the effect is 20.4.” |
| E18 | T1 | T1 vs C | O1 | Other specializations vs Internal Medicine (Kenya) |  | interaction |  | Figure 4 | In Clinical vignettes, T1 versus C on Percent correct score, for Other specializations vs Internal Medicine (Kenya). | p. 17 ✓ “LLM access may reduce performance variability between internal medicine specialists and non-specialists.” |
| E19 | T1 | T1 vs C | O2 | Indonesia |  | ai_vs_no_ai |  | Table 2 | In Clinical vignettes, T1 versus C on Inter-quartile Range (IQR) of scores, for Indonesia. | p. 14 ✓ “for physicians with access (17.7%) compared to those without (10.1%)” |
| E20 | T1 | T1 vs C | O2 | Kenya |  | ai_vs_no_ai |  | Table 2 | In Clinical vignettes, T1 versus C on Inter-quartile Range (IQR) of scores, for Kenya. | p. 14 ✓ “In contrast, for the Kenyan samples the dispersion (IQR) was narrower for those with access (9.7%) compared to those without” |
| E21 | T1 | T1 vs C | O2 | The Netherlands |  | ai_vs_no_ai |  | Table 2 | In Clinical vignettes, T1 versus C on Inter-quartile Range (IQR) of scores, for The Netherlands. | p. 14 ✓ “In the Netherlands, we observed a similar IQR for those with access (10.8%) to those without (9%).” |
| E22 | T1 | T1 vs C | O3 | Indonesia |  | ai_vs_no_ai |  | Table 2 | In Clinical vignettes, T1 versus C on Standard deviation of scores, for Indonesia. | p. 14 ✓ “compared to those without (9.5)” |
| E23 | T1 | T1 vs C | O3 | Kenya |  | ai_vs_no_ai |  | Table 2 | In Clinical vignettes, T1 versus C on Standard deviation of scores, for Kenya. | p. 14 ✓ “Standard deviations were broadly similar in Kenya.” |
| E24 | T1 | T1 vs C | O3 | The Netherlands |  | ai_vs_no_ai |  | Table 2 | In Clinical vignettes, T1 versus C on Standard deviation of scores, for The Netherlands. | p. 14 ✓ “and also for those with access in the Netherlands (10.9) compared to without (6.5).” |
| E25 | T1 | T1 vs C | O4 | Indonesia |  | ai_vs_no_ai |  | Table 2 | In Clinical vignettes, T1 versus C on Difference between highest and lowest scores, for Indonesia. | p. 14 ✓ “was greater for those with access (49.5%) than without (42.2%)” |
| E26 | T1 | T1 vs C | O4 | Kenya |  | ai_vs_no_ai |  | Table 2 | In Clinical vignettes, T1 versus C on Difference between highest and lowest scores, for Kenya. | p. 15 ✓ “In Kenya, we detected a similar difference for those with access (39.9%) compared to those without (37.4%).” |
| E27 | T1 | T1 vs C | O4 | The Netherlands |  | ai_vs_no_ai |  | Table 2 | In Clinical vignettes, T1 versus C on Difference between highest and lowest scores, for The Netherlands. | p. 15 ✓ “where the difference for those with access (55.9%) was larger than for those without (25.4%).” |
| E28 | T2 | T1 vs C | O5 | Indonesia |  | ai_vs_no_ai |  | Figure 5 | In Follow-up survey, T1 versus C on Agreement with occupation replacement risk, for Indonesia. | p. 19 ✓ “In Indonesia and Kenya, these sentiments were slightly stronger amongst the treatment group than the control group” |
| E29 | T2 | T1 vs C | O5 | Kenya |  | ai_vs_no_ai |  | Figure 5 | In Follow-up survey, T1 versus C on Agreement with occupation replacement risk, for Kenya. | p. 19 ✓ “these sentiments were slightly stronger amongst the treatment group than the control group” |
| E30 | T2 | T1 vs C | O5 | The Netherlands |  | ai_vs_no_ai |  | Figure 5 | In Follow-up survey, T1 versus C on Agreement with occupation replacement risk, for The Netherlands. | p. 19 ✓ “views were even more sanguine in the Netherlands, with the majority disagreeing or strongly disagreeing.” |
| E31 | T2 | T1 vs C | O6 | Indonesia |  | ai_vs_no_ai |  | Figure 6 | In Follow-up survey, T1 versus C on Agreement with productivity increase, for Indonesia. | p. 20 ✓ “with the treatment group responding slightly more positively in Kenya and the Netherlands in comparison with Indonesia.” |
| E32 | T2 | T1 vs C | O6 | Kenya |  | ai_vs_no_ai |  | Figure 6 | In Follow-up survey, T1 versus C on Agreement with productivity increase, for Kenya. | p. 20 ✓ “the treatment group responding slightly more positively in Kenya” |
| E33 | T2 | T1 vs C | O6 | The Netherlands |  | ai_vs_no_ai |  | Figure 6 | In Follow-up survey, T1 versus C on Agreement with productivity increase, for The Netherlands. | p. 20 ✓ “and the Netherlands in comparison with Indonesia.” |
| E34 | T2 | T1 vs C | O7 | Indonesia |  | ai_vs_no_ai |  | Figure 7 | In Follow-up survey, T1 versus C on Agreement with stress reduction, for Indonesia. | p. 21 ✓ “In Indonesia and Kenya, on the other hand, most doctors agreed that it would reduce their stress.” |
| E35 | T2 | T1 vs C | O7 | Kenya |  | ai_vs_no_ai |  | Figure 7 | In Follow-up survey, T1 versus C on Agreement with stress reduction, for Kenya. | p. 21 ✓ “most doctors agreed that it would reduce their stress.” |
| E36 | T2 | T1 vs C | O7 | The Netherlands |  | ai_vs_no_ai |  | Figure 7 | In Follow-up survey, T1 versus C on Agreement with stress reduction, for The Netherlands. | p. 21 ✓ “doctors in the Netherlands, particularly in the treatment group, are overwhelmingly neutral” |
| E37 | T2 | T1 vs C | O8 | Indonesia |  | ai_vs_no_ai |  | Figure 8 | In Follow-up survey, T1 versus C on Agreement that using chatbot improved performance, for Indonesia. | p. 21 ✓ “In Indonesia, 60% agreed and 10% strongly agreed with the statement that it improved performance” |
| E38 | T2 | T1 vs C | O8 | Kenya |  | ai_vs_no_ai |  | Figure 8 | In Follow-up survey, T1 versus C on Agreement that using chatbot improved performance, for Kenya. | p. 21 ✓ “Kenyan doctors were also overwhelmingly positive with 70% agreeing” |
| E39 | T2 | T1 vs C | O9 | Indonesia |  | ai_vs_no_ai |  | Figure 9 | In Follow-up survey, T1 versus C on Agreement that chatbot was useful in providing diagnosis, for Indonesia. | p. 22 ✓ “doctors in Indonesia and Kenya overwhelmingly reported that it was useful for diagnoses” |
| E40 | T2 | T1 vs C | O9 | Kenya |  | ai_vs_no_ai |  | Figure 9 | In Follow-up survey, T1 versus C on Agreement that chatbot was useful in providing diagnosis, for Kenya. | p. 22 ✓ “reported that it was useful for diagnoses” |

## b. The exhibits as printed

### Table 1 (p. 11) — Baseline Characteristics

Cells found on the page: 36/36 (table_cells).

|  | Indonesia Intervention | Indonesia Control | Kenya Intervention | Kenya Control | Netherlands Intervention | Netherlands Control |
|---|---|---|---|---|---|---|
| Career Stage |  |  |  |  |  |  |
| Attending | 0 (0%) | 0 (0%) | 0 (0%) | 0 (0%) | 8 (16%) | 9 (16%) |
| Resident | 41 (100%) | 40 (100%) | 30 (100%) | 30 (100%) | 42 (84%) | 49 (84%) |
| Specialty |  |  |  |  |  |  |
| Internal/Family | 41 (100%) | 40 (100%) | 18 (60%) | 9 (30%) | 50 (100%) | 58 (100%) |
| Other | 41 (100%) | 40 (100%) | 30 (100%) | 30 (100%) | 50 (100%) | 58 (100%) |
| Years Since Start of Medical Education |  |  |  |  |  |  |
| Mean (SD) | 12.9 (3) | 13 (3.5) | 11.8 (3) | 11.8 (3.9) | 14.6 (8.8) | 13.3 (8) |
| Median(IQR) | 13 (12-15) | 13 (11.5-14) | 11 (10-13) | 11 (9-13) | 11 (9-15) | 11 (9-13) |

### Table 2 (p. 15) — Scores of those doctors “without access” and those “with access”

Cells found on the page: 18/18 (table_cells).

|  | Without Access | With Access |
|---|---|---|
| Indonesia |  |  |
| Mean score (Std. Dev) | 39.2 (9.5) | 49.9 (12.9) |
| Median score (IQR) | 38.9 (34.4-44.5) | 49.0 (39.7-57.4) |
| Min-Max diff. (Min-Max) | 42.2 (17.6-59.8) | 49.5 (27.1-76.6) |
| Kenya |  |  |
| Mean score (Std. Dev) | 47.0 (10.0) | 65.0 (10.4) |
| Median score (IQR) | 48.1 (37.8-54.7) | 66.8 (62.7-72.4) |
| Min-Max diff. (Min-Max) | 37.4 (27.1-64.5) | 39.9 (41-80.9) |
| The Netherlands |  |  |
| Mean score (Std. Dev) | 54.2 (6.5) | 61.4 (10.9) |
| Median score (IQR) | 55.5 (50.6-59.6) | 61.9 (57.9-68.7) |
| Min-Max diff. (Min-Max) | 25.4 (39-64.4) | 55.9 (24.4-80.3) |

### Table 3 (p. 15) — Cross-country differences in scores

Cells found on the page: 3/3 (table_cells).

|  |  |
|---|---|
| Indonesia - Kenya | 7.3% (95% CI: 0.1 to 14.5, p=0.05) |
| Indonesia - The Netherlands ভর্তি | -3.5% (95% CI: -9.6 to 2.5, p=0.25) |
| Kenya - The Netherlands | -10.8% (95% CI: -17 to -4.6, p<0.001) |

### Table A.1 (p. 31) — Potential task automation score and justification, Generalist Medical Practitioner (ISCO 2211)

Cells found on the page: 11/11 (table_cells).

| Tasks of Generalist Medical Practitioner (2211) | Score | Justification summary1 |
|---|---|---|
| Conducting physical examinations of patients and interviewing them and their families to determine their health status; | 0.155 | Primarily a hands-on, human-centric task requiring significant medical expertise, interpersonal skills, and real-time decision-making. Generative AI could potentially assist with some aspects, such as summarizing patient history or generating preliminary reports based on symptoms. |
| Ordering laboratory tests, X-rays and other diagnostic procedures and analysing findings to determine the nature of disorders or illnesses; | 0.35 | Requires significant expertise and clinical judgment. Generative AI can aid in the processing and analysis of medical data, suggesting preliminary interpretations or highlighting potential issues based on extensive data sets. However, the nuanced understanding of patient history, symptoms, and complex medical data needed for accurate diagnosis remains largely dependent on human expertise. |
| Providing continuing medical care for patients including prescribing, administering, counselling on and monitoring curative treatments and preventive measures; | 0.215 | Requires a high degree of medical expertise, clinical judgment, and interpersonal skills. While Generative AI could potentially assist with certain administrative tasks (e.g., accessing patient records, generating summaries of medical literature), the core aspects of this task—diagnosis, treatment planning, patient interaction, and monitoring—demand human expertise and cannot be fully automated. |
| Performing surgery and other clinical procedures; | 0.13 | Requires precise manual dexterity, real-time decision-making, and patient interaction—all areas where Generative AI currently offers minimal direct automation potential. While AI might assist in pre-operative planning, data analysis, and supporting decision-making processes, the core surgical activities remain fundamentally human-centric. |
| Advising individuals, families and communities on health, nutrition and lifestyle which aid prevention or treatment of disease and disorders; | 0.31 | Involves significant human interaction, personalized guidance, and adaptability, which are challenging for Generative AI to fully automate. However, AI can play a supportive role in providing content and data analysis. |
| Providing referrals to patients and families for specialized care in hospitals, rehabilitation centres or other types of health care centres; | 0.31 | Involves clinical assessment and referral decisions based on patient-specific factors. AI may assist with information retrieval and administrative streamlining, but decision authority remains with the physician. |
| Identifying, managing and providing referrals for complications before, during and after childbirth; | 0.22 | Requires diagnosis, risk assessment and personalised care planning under uncertainty. GenAI can assist with information retrieval, but core clinical judgment remains essential. |
| Recording patients' medical information and history and exchanging information with specialist practitioners and other health workers as required for continuing medical care; | 0.355 | While Generative AI can assist with data entry, summarizing patient histories, and potentially generating standardized reports, it cannot replace the human element of clinical judgment, patient interaction, and the need to handle sensitive medical information responsibly. Considering the balance between automatable and non-automatable aspects, the score reflects a moderate potential for automation, acknowledging AI's supportive role but emphasizing the continued importance of human medical professionals. |
| Reporting births, deaths and notifiable diseases to government authorities to meet legal and professional requirements; | 0.373 | Includes structured reporting and compliance activities where AI can support drafting and data processing. Human judgment remains necessary to ensure accuracy, legal compliance and case interpretation. |
| Conducting research in human health and medical services and disseminating the findings such as through scientific reports | 0.478 | Involves several steps amenable to Generative AI assistance but also retains crucial elements requiring human expertise. The task requires human oversight to ensure accuracy, interpret complex data, and provide nuanced insights, though there is potential for AI to contribute to the writing and data analysis aspects. |
| Planning and participating in programmes designed to prevent the occurrence and spread of common diseases. | 0.313 | Generative AI can assist in aspects like generating educational materials, analyzing epidemiological data, and potentially optimizing resource allocation. However, the crucial elements of program design, implementation, and adaptation to specific contexts require human expertise and judgment. |

*Notes:* 1 From Gmyrek et al. 2025. See full justifications in 4-digit scores here: https://github.com/pgmyrek/2025_GenAI_scores_ISCO08

### Figure 1 (p. 8) — Distribution of Potential Task Automation Scores in 6-Digit Medical Occupations in Poland

Distribution of potential task automation scores

### Figure 2 (p. 14) — Performance results of physicians with LLM access compared with those without LLM access, Indonesia, Kenya and the Netherlands

Performance results of physicians with and without LLM access

### Figure 3 (p. 17) — Physician performance with LLM depending on degree of usage

Physician performance with LLM depending on degree of usage

### Figure 4 (p. 18) — Performance of physicians in internal medicine and other specializations

Performance of physicians in internal medicine and other specializations

### Figure 5 (p. 20) — Responses to “my occupation is at risk of being replaced by Generative AI”

Responses to occupation replacement risk

### Figure 6 (p. 20) — Responses to “Generative AI will make workers in my occupation more productive”

Responses to productivity increase

### Figure 7 (p. 21) — Responses to “using Generative AI at work will reduce my stress”

Responses to stress reduction

### Figure 8 (p. 22) — Responses to “using the chatbot improved my performance in this experiment”, Indonesia and Kenya only

Responses to performance improvement

### Figure 9 (p. 23) — Responses to “using the chatbot was useful in providing diagnosis”, Indonesia and Kenya only

Responses to usefulness in diagnosis

### Numbers stated in the text

- p. 9 ✓ “By 2030, the World Health Organization estimates a shortfall of roughly 11 million healthcare workers, with the burden concentrated in low and lower-middle-income countries (WHO, 2024).” — Shortfall of healthcare workers
- p. 10 ✓ “The average potential task automation score for generalist medical practitioner (2211) at 0.29 is relatively low, compared with other ISCO-08 occupations in the ILO index.” — Task automation score for generalist medical practitioners
- p. 10 ✓ “Dispersion across tasks is also limited (standard deviation of 0.1), indicating that exposure to GenAI is not driven by a small subset of highly automatable tasks but rather reflects the overall structure of medical work.” — Standard deviation of task automation score
- p. 11 ✓ “Through university networks in the participating institutions, we recruited 249 physicians to complete 4-5 clinical patent vignettes in controlled environments: computer labs in Indonesia and the Netherlands, and educational consultation rooms in Kenya.” — Number of recruited physicians and vignettes
- p. 11 ✓ “Table 1 reports sample characteristics for participants recruited across the three sites, Indonesia enrolled 81 residents (41 intervention, 40 control) with a median of approximately 13 years since starting medical education; Kenya enrolled 60 residents (30 intervention, 30 control) with a median of 11 years; and the Netherlands enrolled 109 participants (50 intervention, 58 control), comprising mostly residents (84%) alongside some attendings (16%), with a median of 11 years since starting medical education.” — Sample characteristics and assignment by country
- p. 12 ✓ “Participants across all three countries reported high levels of agreement: 89% in Indonesia, 92% in Kenya, and 94% in the Netherlands.” — Agreement that patient cases were representative
- p. 13 ✓ “Graders were recruited through university networks and included recently graduated internal medicine physicians in Indonesia (n=11) and Kenya (n=4), and final-year medical students in the Netherlands (n=8).” — Number of graders per country
- p. 14 ✓ “We observed the largest difference between physicians with and without LLM access in the Kenyan sample 18%, followed by Indonesia 10.7% and the Netherlands 7.2%.” — Score difference between physicians with and without LLM access
- p. 14 ✓ “In Indonesia, we found a larger dispersion of scores or Inter-quartile Range (IQR) for physicians with access (17.7%) compared to those without (10.1%).” — Score dispersion for Indonesian physicians
- p. 14 ✓ “In contrast, for the Kenyan samples the dispersion (IQR) was narrower for those with access (9.7%) compared to those without (16.9%).” — Score dispersion for Kenyan physicians
- p. 14 ✓ “In the Netherlands, we observed a similar IQR for those with access (10.8%) to those without (9%).” — Score dispersion for Dutch physicians
- p. 14 ✓ “Standard deviations were larger for physicians with access in Indonesia (12.9) compared to those without (9.5) and also for those with access in the Netherlands (10.9) compared to without (6.5).” — Standard deviations of scores
- p. 14 ✓ “In the Indonesian sample, the difference between the lowest and the highest scorers was greater for those with access (49.5%) than without (42.2%) (See Table 2).” — Min-max score difference in Indonesia
- p. 18 ✓ “ILO Working Paper 175 for the Netherlands, where the difference for those with access (55.9%) was larger than for those without (25.4” — Min-max score difference in the Netherlands
- p. 15 ✓ “In Kenya, we detected a similar difference for those with access (39.9%) compared to those without (37.4%).” — Min-max score difference in Kenya
- p. 15 ✓ “Intriguingly, in the Netherlands, we found the lowest scores in the group with access (24.4%).” — Lowest score in the Netherlands with access
- p. 15 ✓ “Investigating cross-country differences, we found that physicians without LLM access had the lowest mean score in Indonesia (39.2%), followed by those in Kenya (47%) and in the Netherlands (54.2%).” — Mean scores without LLM access
- p. 15 ✓ “For those with access, we found the lowest mean score in Indonesia (49.9%), followed by the Netherlands (61.4%), and Kenya (65%).” — Mean scores with LLM access
- p. 15 ✓ “We found a significant reduction in the cross-country difference in mean physicians scores between the Kenyan and Dutch samples (-10.8%).” — Reduction in cross-country difference
- p. 15 ✓ “We found a smaller, but still negative, effect for the difference between the Indonesian and Dutch physicians of -3.5% and a corresponding larger difference between the Indonesian and Kenyan physicians of 7.3%.” — Cross-country differences
- p. 16 ✓ “Returning to Figure 2, we see that the model outperformed the highest-scoring physicians who did not have access to an LLM in Indonesia (LLM=66.7%, Best Physician=59.8%), Kenya (LLM=70.2%, Best Physician=64.5%), and the Netherlands (LLM=74.2%, Best Physician=64.4%).” — LLM benchmark vs best physicians without access
- p. 16 ✓ “In Indonesia, the LLM scored 66.7%, putting it below the 90th percentile (69.4%).” — LLM performance percentile in Indonesia
- p. 16 ✓ “In Kenya, the LLM scored 70.2%, putting it below the 75th percentile (72.4%).” — LLM performance percentile in Kenya
- p. 16 ✓ “While, in the Netherlands the LLM scored 74.2%, putting it above the 90th percentile (72.9%), but below the 95th percentile (77.4%).” — LLM performance percentile in the Netherlands
- p. 16 ✓ “For Indonesia, the median use was for 44% of steps (IQR 0.19 to 0.83) the lowest in our sample; Kenya had the highest use, using it on average for 93% of steps (IQR 0.78 to 0.97); physicians in the Netherlands used it in 68% of steps (IQR 0.44 to 0.88).” — Median LLM usage per vignette step
- p. 16 ✓ “In Indonesia, we found that the High Usage sub-group scored higher than the Low Usage subgroup on our vignettes by 16.1%.” — Score difference by usage subgroup in Indonesia
- p. 16 ✓ “In Kenya, the estimated difference was 8.4%. In the Netherlands, the difference was 7.5%.” — Score difference by usage subgroup in Kenya and Netherlands
- p. 17 ✓ “The estimated mean difference for the internal medicine subgroup in Kenya is 10.7, while for the physicians in other specialisations the effect is 20.4.” — Mean difference in scores by specialisation in Kenya
- p. 19 ✓ “In addition, in-depth, qualitative interviews were undertaken with 15 doctors in Indonesia and 19 doctors in Kenya.” — Qualitative interview sample size
- p. 21 ✓ “In Indonesia, 60% agreed and 10% strongly agreed with the statement that it improved performance, whereas 10% disagreed.” — Perceived improvement in performance in Indonesia
- p. 21 ✓ “Kenyan doctors were also overwhelmingly positive with 70% agreeing, 10% strongly agreeing and 10% disagreeing.” — Perceived improvement in performance in Kenya
- p. 22 ✓ “For the question on whether it “was useful”, 80% of Indonesian and Kenyan doctors agreed or strongly agreed with the statement.” — Perceived usefulness of LLM
- p. 23 ✓ “Yes, it’s quite helpful. But around 20% of the responses don’t seem accurate, and when we cross-check manually, the answers often don’t match.” — Perceived inaccuracy rate of LLM
- p. 26 ✓ “The study demonstrates that LLM access produced the largest performance improvement in Kenya (+18 percentage points) and reduced cross-country gaps in average physician scores.” — LLM access performance improvement in Kenya
- p. 27 ✓ “Even among frontier proprietary models, benchmarking on clinically derived electronic health record tasks reveals substantial performance ceilings, with the best-performing model achieving a 70 per cent success rate across 300 physician-written scenarios underscoring that the gap between open-weight alternatives and proprietary systems compounds an already incomplete level of reliability (Jiang et al, 2025).” — AI benchmark success rate on clinical scenarios
- p. 28 ✓ “A systematic review of 24 studies evaluating demographic disparities in medical LLMs found measurable biases in over 90 per cent of cases examined (Omar et al., 2025).” — Prevalence of demographic bias in medical LLMs

## c. The estimates mapped to the estimands

### E1 — In Clinical vignettes, T1 versus C on Percent correct score, for Indonesia.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E1_text | main | text | Raw difference in means |  | 39.2 | 9.5 |  | 49.9 | 12.9 |  | 10.7% | 10.7 | mean_difference | percent |  |  |  |  |  |  | p. 14 ✓ “We observed the largest difference between physicians with and without LLM access in the Kenyan sample 18%, followed by Indonesia 10.7% and the Netherlands 7.2%.” |  |

*Why E1_text is the main estimate:* Primary result stated in the text

### E2 — In Clinical vignettes, T1 versus C on Percent correct score, for Kenya.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E2_text | main | text | Raw difference in means |  | 47.0 | 10.0 |  | 65.0 | 10.4 |  | 18% | 18 | mean_difference | percent |  |  |  |  |  |  | p. 14 ✓ “We observed the largest difference between physicians with and without LLM access in the Kenyan sample 18%, followed by Indonesia 10.7% and the Netherlands 7.2%.” |  |

*Why E2_text is the main estimate:* Primary result stated in the text

### E3 — In Clinical vignettes, T1 versus C on Percent correct score, for The Netherlands.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E3_text | main | text | Raw difference in means |  | 54.2 | 6.5 |  | 61.4 | 10.9 |  | 7.2% | 7.2 | mean_difference | percent |  |  |  |  |  |  | p. 14 ✓ “We observed the largest difference between physicians with and without LLM access in the Kenyan sample 18%, followed by Indonesia 10.7% and the Netherlands 7.2%.” |  |

*Why E3_text is the main estimate:* Primary result stated in the text

### E4 — In Clinical vignettes, T1 versus C on Percent correct score, for Indonesia vs Kenya.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E4_tab3 | main | Table 3, row Indonesia - Kenya | Difference-in-differences across countries |  |  |  |  |  |  |  | 7.3% | 7.3 | difference_in_differences | percent |  | [0.1, 14.5] | 0.05 | p=0.05 |  |  | p. 15 ✓ “7.3% (95% CI: 0.1 to 14.5, p=0.05)” | p. 15 ✓ “We found a smaller, but still negative, effect for the difference between the Indonesian and Dutch physicians of -3.5% and a corresponding larger difference between the Indonesian and Kenyan physicians of 7.3%.” |

*Why E4_tab3 is the main estimate:* Primary result for cross-country difference

### E5 — In Clinical vignettes, T1 versus C on Percent correct score, for Indonesia vs The Netherlands.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E5_tab3 | main | Table 3, row Indonesia - The Netherlands ভর্তি | Difference-in-differences across countries |  |  |  |  |  |  |  | -3.5% | -3.5 | difference_in_differences | percent |  | [-9.6, 2.5] | 0.25 | p=0.25 |  |  | p. 15 ✓ “-3.5% (95% CI: -9.6 to 2.5, p=0.25)” | p. 15 ✓ “We found a smaller, but still negative, effect for the difference between the Indonesian and Dutch physicians of -3.5%” |

*Why E5_tab3 is the main estimate:* Primary result for cross-country difference

### E6 — In Clinical vignettes, T1 versus C on Percent correct score, for Kenya vs The Netherlands.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E6_tab3 | main | Table 3, row Kenya - The Netherlands | Difference-in-differences across countries |  |  |  |  |  |  |  | -10.8% | -10.8 | difference_in_differences | percent |  | [-17, -4.6] |  | p<0.001 |  |  | p. 15 ✓ “-10.8% (95% CI: -17 to -4.6, p<0.001)” | p. 15 ✓ “We found a significant reduction in the cross-country difference in mean physicians scores between the Kenyan and Dutch samples (-10.8%).” |

*Why E6_tab3 is the main estimate:* Primary result for cross-country difference

### E7 — In Clinical vignettes, T1 versus C2 on Percent correct score, for Indonesia.

*No estimate mapped.*

### E8 — In Clinical vignettes, T1 versus C2 on Percent correct score, for Kenya.

*No estimate mapped.*

### E9 — In Clinical vignettes, T1 versus C2 on Percent correct score, for The Netherlands.

*No estimate mapped.*

### E10 — In Clinical vignettes, C versus C2 on Percent correct score, for Indonesia.

*No estimate mapped.*

### E11 — In Clinical vignettes, C versus C2 on Percent correct score, for Kenya.

*No estimate mapped.*

### E12 — In Clinical vignettes, C versus C2 on Percent correct score, for The Netherlands.

*No estimate mapped.*

### E13 — In Clinical vignettes, T1 versus C on Percent correct score, for High Usage vs Low Usage (Indonesia).

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E13_text | main | text | Difference in means by usage subgroup |  |  |  |  |  |  |  | 16.1% | 16.1 | mean_difference | percent |  |  |  |  |  |  | p. 16 ✓ “In Indonesia, we found that the High Usage sub-group scored higher than the Low Usage subgroup on our vignettes by 16.1%.” |  |

*Why E13_text is the main estimate:* Subgroup analysis based on usage intensity

### E14 — In Clinical vignettes, T1 versus C on Percent correct score, for High Usage vs Low Usage (Kenya).

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E14_text | main | text | Difference in means by usage subgroup |  |  |  |  |  |  |  | 8.4% | 8.4 | mean_difference | percent |  |  |  |  |  |  | p. 16 ✓ “In Kenya, the estimated difference was 8.4%.” |  |

*Why E14_text is the main estimate:* Subgroup analysis based on usage intensity

### E15 — In Clinical vignettes, T1 versus C on Percent correct score, for High Usage vs Low Usage (The Netherlands).

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E15_text | main | text | Difference in means by usage subgroup |  |  |  |  |  |  |  | 7.5% | 7.5 | mean_difference | percent |  |  |  |  |  |  | p. 16 ✓ “In the Netherlands, the difference was 7.5%.” |  |

*Why E15_text is the main estimate:* Subgroup analysis based on usage intensity

### E16 — In Clinical vignettes, T1 versus C on Percent correct score, for Internal Medicine (Kenya).

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E16_text | main | text | Difference in means for Internal Medicine subgroup |  |  |  |  |  |  |  | 10.7 | 10.7 | mean_difference | percent |  |  |  |  |  |  | p. 17 ✓ “The estimated mean difference for the internal medicine subgroup in Kenya is 10.7” |  |

*Why E16_text is the main estimate:* Subgroup analysis by specialization

### E17 — In Clinical vignettes, T1 versus C on Percent correct score, for Other specializations (Kenya).

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E17_text | main | text | Difference in means for other specializations subgroup |  |  |  |  |  |  |  | 20.4 | 20.4 | mean_difference | percent |  |  |  |  |  |  | p. 17 ✓ “while for the physicians in other specialisations the effect is 20.4.” |  |

*Why E17_text is the main estimate:* Subgroup analysis by specialization

### E18 — In Clinical vignettes, T1 versus C on Percent correct score, for Other specializations vs Internal Medicine (Kenya).

*No estimate mapped.*

### E19 — In Clinical vignettes, T1 versus C on Inter-quartile Range (IQR) of scores, for Indonesia.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E19_text | main | text | Inter-quartile Range of scores |  | 10.1 |  |  | 17.7 |  |  |  |  |  |  |  |  |  |  |  |  | p. 14 ✓ “In Indonesia, we found a larger dispersion of scores or Inter-quartile Range (IQR) for physicians with access (17.7%) compared to those without (10.1%).” |  |

*Why E19_text is the main estimate:* Outcome is a measure of score dispersion

### E20 — In Clinical vignettes, T1 versus C on Inter-quartile Range (IQR) of scores, for Kenya.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E20_text | main | text | Inter-quartile Range of scores |  | 16.9 |  |  | 9.7 |  |  |  |  |  |  |  |  |  |  |  |  | p. 14 ✓ “In contrast, for the Kenyan samples the dispersion (IQR) was narrower for those with access (9.7%) compared to those without (16.9%).” |  |

*Why E20_text is the main estimate:* Outcome is a measure of score dispersion

### E21 — In Clinical vignettes, T1 versus C on Inter-quartile Range (IQR) of scores, for The Netherlands.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E21_text | main | text | Inter-quartile Range of scores |  | 9.0 |  |  | 10.8 |  |  |  |  |  |  |  |  |  |  |  |  | p. 14 ✓ “In the Netherlands, we observed a similar IQR for those with access (10.8%) to those without (9%).” |  |

*Why E21_text is the main estimate:* Outcome is a measure of score dispersion

### E22 — In Clinical vignettes, T1 versus C on Standard deviation of scores, for Indonesia.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E22_tab2 | main | Table 2, panel Indonesia, row Mean score (Std. Dev) | Standard deviation of scores |  | 9.5 |  |  | 12.9 |  |  |  |  |  |  |  |  |  |  |  |  | p. 18 ✓ “39.2 (9.5)” | p. 14 ✓ “Standard deviations were larger for physicians with access in Indonesia (12.9) compared to those without (9.5)” |

*Why E22_tab2 is the main estimate:* Outcome is a measure of score dispersion

### E23 — In Clinical vignettes, T1 versus C on Standard deviation of scores, for Kenya.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E23_tab2 | main | Table 2, panel Kenya, row Mean score (Std. Dev) | Standard deviation of scores |  | 10.0 |  |  | 10.4 |  |  |  |  |  |  |  |  |  |  |  |  | p. 18 ✓ “47.0 (10.0)” |  |

*Why E23_tab2 is the main estimate:* Outcome is a measure of score dispersion

### E24 — In Clinical vignettes, T1 versus C on Standard deviation of scores, for The Netherlands.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E24_tab2 | main | Table 2, panel The Netherlands, row Mean score (Std. Dev) | Standard deviation of scores |  | 6.5 |  |  | 10.9 |  |  |  |  |  |  |  |  |  |  |  |  | p. 18 ✓ “54.2 (6.5)” | p. 14 ✓ “also for those with access in the Netherlands (10.9) compared to without (6.5).” |

*Why E24_tab2 is the main estimate:* Outcome is a measure of score dispersion

### E25 — In Clinical vignettes, T1 versus C on Difference between highest and lowest scores, for Indonesia.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E25_tab2 | main | Table 2, panel Indonesia, row Min-Max diff. (Min-Max) | Difference between highest and lowest scores |  | 42.2 |  |  | 49.5 |  |  |  |  |  |  |  |  |  |  |  |  | p. 15 ✓ “42.2 (17.6-59.8)” | p. 14 ✓ “In the Indonesian sample, the difference between the lowest and the highest scorers was greater for those with access (49.5%) than without (42.2%) (See Table 2).” |

*Why E25_tab2 is the main estimate:* Outcome is a measure of score dispersion

### E26 — In Clinical vignettes, T1 versus C on Difference between highest and lowest scores, for Kenya.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E26_tab2 | main | Table 2, panel Kenya, row Min-Max diff. (Min-Max) | Difference between highest and lowest scores |  | 37.4 |  |  | 39.9 |  |  |  |  |  |  |  |  |  |  |  |  | p. 15 ✓ “37.4 (27.1-64.5)” | p. 15 ✓ “In Kenya, we detected a similar difference for those with access (39.9%) compared to those without (37.4%).” |

*Why E26_tab2 is the main estimate:* Outcome is a measure of score dispersion

### E27 — In Clinical vignettes, T1 versus C on Difference between highest and lowest scores, for The Netherlands.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E27_tab2 | main | Table 2, panel The Netherlands, row Min-Max diff. (Min-Max) | Difference between highest and lowest scores |  | 25.4 |  |  | 55.9 |  |  |  |  |  |  |  |  |  |  |  |  | p. 15 ✓ “25.4 (39-64.4)” | p. 18 ✓ “ILO Working Paper 175 for the Netherlands, where the difference for those with access (55.9%) was larger than for those without (25.4” |

*Why E27_tab2 is the main estimate:* Outcome is a measure of score dispersion

### E28 — In Follow-up survey, T1 versus C on Agreement with occupation replacement risk, for Indonesia.

*No estimate mapped.*

### E29 — In Follow-up survey, T1 versus C on Agreement with occupation replacement risk, for Kenya.

*No estimate mapped.*

### E30 — In Follow-up survey, T1 versus C on Agreement with occupation replacement risk, for The Netherlands.

*No estimate mapped.*

### E31 — In Follow-up survey, T1 versus C on Agreement with productivity increase, for Indonesia.

*No estimate mapped.*

### E32 — In Follow-up survey, T1 versus C on Agreement with productivity increase, for Kenya.

*No estimate mapped.*

### E33 — In Follow-up survey, T1 versus C on Agreement with productivity increase, for The Netherlands.

*No estimate mapped.*

### E34 — In Follow-up survey, T1 versus C on Agreement with stress reduction, for Indonesia.

*No estimate mapped.*

### E35 — In Follow-up survey, T1 versus C on Agreement with stress reduction, for Kenya.

*No estimate mapped.*

### E36 — In Follow-up survey, T1 versus C on Agreement with stress reduction, for The Netherlands.

*No estimate mapped.*

### E37 — In Follow-up survey, T1 versus C on Agreement that using chatbot improved performance, for Indonesia.

*No estimate mapped.*

### E38 — In Follow-up survey, T1 versus C on Agreement that using chatbot improved performance, for Kenya.

*No estimate mapped.*

### E39 — In Follow-up survey, T1 versus C on Agreement that chatbot was useful in providing diagnosis, for Indonesia.

*No estimate mapped.*

### E40 — In Follow-up survey, T1 versus C on Agreement that chatbot was useful in providing diagnosis, for Kenya.

*No estimate mapped.*

### Estimands without a number

- E7: The text reports the AI score alone but does not print a difference between the T1 and C2 arms.
- E8: The text reports the AI score alone but does not print a difference between the T1 and C2 arms.
- E9: The text reports the AI score alone but does not print a difference between the T1 and C2 arms.
- E10: The text does not print a comparison of means between C and C2.
- E11: The text does not print a comparison of means between C and C2.
- E12: The text does not print a comparison of means between C and C2.
- E18: The interaction effect between specializations in Kenya is not explicitly estimated as a single number.
- E28: Figure 5 provides a visual comparison between intervention and control on occupation replacement risk but does not print the numbers.
- E29: Figure 5 provides a visual comparison between intervention and control on occupation replacement risk but does not print the numbers.
- E30: Figure 5 provides a visual comparison between intervention and control on occupation replacement risk but does not print the numbers.
- E31: Figure 6 visually compares intervention and control on productivity increase without printing numbers.
- E32: Figure 6 visually compares intervention and control on productivity increase without printing numbers.
- E33: Figure 6 visually compares intervention and control on productivity increase without printing numbers.
- E34: Figure 7 visually compares intervention and control on stress reduction without printing numbers.
- E35: Figure 7 visually compares intervention and control on stress reduction without printing numbers.
- E36: Figure 7 visually compares intervention and control on stress reduction without printing numbers.
- E37: Figures 8 and the related text survey only the intervention group regarding perceived performance improvement; the T1 vs C comparison is not estimated.
- E38: Figures 8 and the related text survey only the intervention group regarding perceived performance improvement; the T1 vs C comparison is not estimated.
- E39: Figures 9 and the related text survey only the intervention group regarding perceived usefulness; the T1 vs C comparison is not estimated.
- E40: Figures 9 and the related text survey only the intervention group regarding perceived usefulness; the T1 vs C comparison is not estimated.

## d. Study, task and arm variables

| field | value |
|---|---|
| scale | "micro" (p. 9 ✓) |
| research_design | "lab_rct" (p. 11 ✓) |
| identification_strategy | "random_assignment" (p. 11 ✓) |
| experimental_design | "across_person" (p. 12 ✓) |
| unit_of_analysis | "individual" (p. 9 ✓) |
| data_source | ["experimental_data"] (p. 11 ✓) |
| period_start_year | null |
| period_start_month | null |
| period_end_year | null |
| period_end_month | null |
| sample_size | 249 (p. 11 ✓) |
| preregistered | "not_stated" (p. 11 ✓) |
| preregistration_id | null |
| also_reported_in | null |
| incentivized | "not_stated" (p. 11 ✓) |
| focus_topic | "productivity" (p. 9 ✓) |
| focus_topic_secondary | ["inequality"] (p. 9 ✓) |
| focus_dimension | ["supply"] (p. 9 ✓) |
| study_notes | "Multi-country lab experiment with physicians." |

### Task T1

| field | value |
|---|---|
| task_id | "T1" |
| task_name | "complete 4-5 clinical patent vignettes" |
| task_label | "analytical_problem_solving" (p. 12 ✓) |
| soc_major_group | "29" (p. 9 ✓) |
| task_structure | "open_ended" (p. 13 ✓) |
| task_embodiment | "remote" (p. 12 ✓) |
| task_notes | null |

**Arm C**

| field | value |
|---|---|
| arm_id | "C" |
| arm_label | "Without access" |
| is_baseline | true |
| control_type | "no_ai_concurrent" (p. 12 ✓) |
| sample_population | "physicians in Indonesia, Kenya, and the Netherlands" (p. 9 ✓) |
| sample_population_type | "professionals_in_domain" (p. 9 ✓) |
| sample_expertise | "expert" (p. 9 ✓) |
| sample_representativeness | "non_representative_sample" (p. 11 ✓) |
| countries | ["Indonesia", "Kenya", "Netherlands"] (p. 9 ✓) |
| n_arm | null (p. 12 ✓) |
| arm_description | "Without access to the LLM, asked not to use internet search or scientific manuals" (p. 12 ✓) |
| arm_notes | null |
| ai_model | null |
| ai_role | "none" (p. 12 ✓) |
| ai_use_required | null |
| is_agentic | null |
| ai_measure | null |

**Arm T1**

| field | value |
|---|---|
| arm_id | "T1" |
| arm_label | "With access" |
| is_baseline | false |
| control_type | null (p. 12 ✓) |
| sample_population | "physicians in Indonesia, Kenya, and the Netherlands" (p. 9 ✓) |
| sample_population_type | "professionals_in_domain" (p. 9 ✓) |
| sample_expertise | "expert" (p. 9 ✓) |
| sample_representativeness | "non_representative_sample" (p. 11 ✓) |
| countries | ["Indonesia", "Kenya", "Netherlands"] (p. 9 ✓) |
| n_arm | null (p. 12 ✓) |
| arm_description | "Access to GPT-4o via an online interface" (p. 12 ✓) |
| arm_notes | null |
| ai_model | "GPT-4o" (p. 12 ✓) |
| ai_role | "open_ended_assistance" (p. 12 ✓) |
| ai_use_required | "optional" (p. 12 ✓) |
| is_agentic | false (p. 12 ✓) |
| ai_measure | "experimental_access" (p. 12 ✓) |

**Arm C2**

| field | value |
|---|---|
| arm_id | "C2" |
| arm_label | "LLM alone" |
| is_baseline | true |
| control_type | "ai_alone" (p. 16 ✓) |
| sample_population | "GPT-4o" (p. 16 ✓) |
| sample_population_type | "ai_alone" (p. 16 ✓) |
| sample_expertise | "not_stated" (p. 16 ✓) |
| sample_representativeness | "non_representative_sample" (p. 16 ✓) |
| countries | ["online, unspecified"] (p. 16 ✓) |
| n_arm | null (p. 16 ✓) |
| arm_description | "GPT-4o solving the vignettes zero-shot" (p. 16 ✓) |
| arm_notes | null |
| ai_model | "GPT-4o" (p. 16 ✓) |
| ai_role | "ai_only" (p. 16 ✓) |
| ai_use_required | null |
| is_agentic | false (p. 16 ✓) |
| ai_measure | "experimental_access" (p. 16 ✓) |

### Task T2

| field | value |
|---|---|
| task_id | "T2" |
| task_name | "complete a short survey" |
| task_label | null (p. 13 ✓) |
| soc_major_group | "not_applicable" (p. 13 ✓) |
| task_structure | null (p. 13 ✓) |
| task_embodiment | "remote" (p. 12 ✓) |
| task_notes | null |

**Arm C**

| field | value |
|---|---|
| arm_id | "C" |
| arm_label | "Without access" |
| is_baseline | true |
| control_type | "no_ai_concurrent" (p. 12 ✓) |
| sample_population | "physicians in Indonesia, Kenya, and the Netherlands" (p. 9 ✓) |
| sample_population_type | "professionals_in_domain" (p. 9 ✓) |
| sample_expertise | "expert" (p. 9 ✓) |
| sample_representativeness | "non_representative_sample" (p. 11 ✓) |
| countries | ["Indonesia", "Kenya", "Netherlands"] (p. 9 ✓) |
| n_arm | null (p. 12 ✓) |
| arm_description | "Without access to the LLM, asked not to use internet search or scientific manuals" (p. 12 ✓) |
| arm_notes | null |
| ai_model | null |
| ai_role | "none" (p. 12 ✓) |
| ai_use_required | null |
| is_agentic | null |
| ai_measure | null |

**Arm T1**

| field | value |
|---|---|
| arm_id | "T1" |
| arm_label | "With access" |
| is_baseline | false |
| control_type | null (p. 12 ✓) |
| sample_population | "physicians in Indonesia, Kenya, and the Netherlands" (p. 9 ✓) |
| sample_population_type | "professionals_in_domain" (p. 9 ✓) |
| sample_expertise | "expert" (p. 9 ✓) |
| sample_representativeness | "non_representative_sample" (p. 11 ✓) |
| countries | ["Indonesia", "Kenya", "Netherlands"] (p. 9 ✓) |
| n_arm | null (p. 12 ✓) |
| arm_description | "Access to GPT-4o via an online interface" (p. 12 ✓) |
| arm_notes | null |
| ai_model | null |
| ai_role | "none" (p. 13 ✓) |
| ai_use_required | null |
| is_agentic | null |
| ai_measure | null |

## The assembled record and its checks

2 task(s), 5 arm(s), 40 result row(s) (20 reference-arm rows, 40 marked main). Quotes found: 139/140.

### Result rows

| task | arm | vs | measure | subgroup | horizon | role | main | n | mean | sd | effect | se | p | source |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| T1 | C |  | Percent correct score | Indonesia |  | reference | ✓ |  | 39.2 | 9.5 |  |  |  | text |
| T1 | T1 | C | Percent correct score | Indonesia |  | main | ✓ |  | 49.9 | 12.9 | 10.7% |  |  | text |
| T1 | C |  | Percent correct score | Kenya |  | reference | ✓ |  | 47.0 | 10.0 |  |  |  | text |
| T1 | T1 | C | Percent correct score | Kenya |  | main | ✓ |  | 65.0 | 10.4 | 18% |  |  | text |
| T1 | C |  | Percent correct score | The Netherlands |  | reference | ✓ |  | 54.2 | 6.5 |  |  |  | text |
| T1 | T1 | C | Percent correct score | The Netherlands |  | main | ✓ |  | 61.4 | 10.9 | 7.2% |  |  | text |
| T1 | C |  | Percent correct score | Indonesia vs Kenya |  | reference | ✓ |  |  |  |  |  |  | Table 3, row Indonesia - Kenya |
| T1 | T1 | C | Percent correct score | Indonesia vs Kenya |  | main | ✓ |  |  |  | 7.3% |  | 0.05 | Table 3, row Indonesia - Kenya |
| T1 | C |  | Percent correct score | Indonesia vs The Netherlands |  | reference | ✓ |  |  |  |  |  |  | Table 3, row Indonesia - The Netherlands ভর্তি |
| T1 | T1 | C | Percent correct score | Indonesia vs The Netherlands |  | main | ✓ |  |  |  | -3.5% |  | 0.25 | Table 3, row Indonesia - The Netherlands ভর্তি |
| T1 | C |  | Percent correct score | Kenya vs The Netherlands |  | reference | ✓ |  |  |  |  |  |  | Table 3, row Kenya - The Netherlands |
| T1 | T1 | C | Percent correct score | Kenya vs The Netherlands |  | main | ✓ |  |  |  | -10.8% |  | p<0.001 | Table 3, row Kenya - The Netherlands |
| T1 | C |  | Percent correct score | High Usage vs Low Usage (Indonesia) |  | reference | ✓ |  |  |  |  |  |  | text |
| T1 | T1 | C | Percent correct score | High Usage vs Low Usage (Indonesia) |  | main | ✓ |  |  |  | 16.1% |  |  | text |
| T1 | C |  | Percent correct score | High Usage vs Low Usage (Kenya) |  | reference | ✓ |  |  |  |  |  |  | text |
| T1 | T1 | C | Percent correct score | High Usage vs Low Usage (Kenya) |  | main | ✓ |  |  |  | 8.4% |  |  | text |
| T1 | C |  | Percent correct score | High Usage vs Low Usage (The Netherlands) |  | reference | ✓ |  |  |  |  |  |  | text |
| T1 | T1 | C | Percent correct score | High Usage vs Low Usage (The Netherlands) |  | main | ✓ |  |  |  | 7.5% |  |  | text |
| T1 | C |  | Percent correct score | Internal Medicine (Kenya) |  | reference | ✓ |  |  |  |  |  |  | text |
| T1 | T1 | C | Percent correct score | Internal Medicine (Kenya) |  | main | ✓ |  |  |  | 10.7 |  |  | text |
| T1 | C |  | Percent correct score | Other specializations (Kenya) |  | reference | ✓ |  |  |  |  |  |  | text |
| T1 | T1 | C | Percent correct score | Other specializations (Kenya) |  | main | ✓ |  |  |  | 20.4 |  |  | text |
| T1 | C |  | Inter-quartile Range (IQR) of scores | Indonesia |  | reference | ✓ |  | 10.1 |  |  |  |  | text |
| T1 | T1 | C | Inter-quartile Range (IQR) of scores | Indonesia |  | main | ✓ |  | 17.7 |  |  |  |  | text |
| T1 | C |  | Inter-quartile Range (IQR) of scores | Kenya |  | reference | ✓ |  | 16.9 |  |  |  |  | text |
| T1 | T1 | C | Inter-quartile Range (IQR) of scores | Kenya |  | main | ✓ |  | 9.7 |  |  |  |  | text |
| T1 | C |  | Inter-quartile Range (IQR) of scores | The Netherlands |  | reference | ✓ |  | 9.0 |  |  |  |  | text |
| T1 | T1 | C | Inter-quartile Range (IQR) of scores | The Netherlands |  | main | ✓ |  | 10.8 |  |  |  |  | text |
| T1 | C |  | Standard deviation of scores | Indonesia |  | reference | ✓ |  | 9.5 |  |  |  |  | Table 2, panel Indonesia, row Mean score (Std. Dev) |
| T1 | T1 | C | Standard deviation of scores | Indonesia |  | main | ✓ |  | 12.9 |  |  |  |  | Table 2, panel Indonesia, row Mean score (Std. Dev) |
| T1 | C |  | Standard deviation of scores | Kenya |  | reference | ✓ |  | 10.0 |  |  |  |  | Table 2, panel Kenya, row Mean score (Std. Dev) |
| T1 | T1 | C | Standard deviation of scores | Kenya |  | main | ✓ |  | 10.4 |  |  |  |  | Table 2, panel Kenya, row Mean score (Std. Dev) |
| T1 | C |  | Standard deviation of scores | The Netherlands |  | reference | ✓ |  | 6.5 |  |  |  |  | Table 2, panel The Netherlands, row Mean score (Std. Dev) |
| T1 | T1 | C | Standard deviation of scores | The Netherlands |  | main | ✓ |  | 10.9 |  |  |  |  | Table 2, panel The Netherlands, row Mean score (Std. Dev) |
| T1 | C |  | Difference between highest and lowest scores | Indonesia |  | reference | ✓ |  | 42.2 |  |  |  |  | Table 2, panel Indonesia, row Min-Max diff. (Min-Max) |
| T1 | T1 | C | Difference between highest and lowest scores | Indonesia |  | main | ✓ |  | 49.5 |  |  |  |  | Table 2, panel Indonesia, row Min-Max diff. (Min-Max) |
| T1 | C |  | Difference between highest and lowest scores | Kenya |  | reference | ✓ |  | 37.4 |  |  |  |  | Table 2, panel Kenya, row Min-Max diff. (Min-Max) |
| T1 | T1 | C | Difference between highest and lowest scores | Kenya |  | main | ✓ |  | 39.9 |  |  |  |  | Table 2, panel Kenya, row Min-Max diff. (Min-Max) |
| T1 | C |  | Difference between highest and lowest scores | The Netherlands |  | reference | ✓ |  | 25.4 |  |  |  |  | Table 2, panel The Netherlands, row Min-Max diff. (Min-Max) |
| T1 | T1 | C | Difference between highest and lowest scores | The Netherlands |  | main | ✓ |  | 55.9 |  |  |  |  | Table 2, panel The Netherlands, row Min-Max diff. (Min-Max) |

### Checks: 8 failing, 22 warnings

- **fail** `tasks[0].resources_context` quote_not_found: quote not found in the PDF text (p. 12): "without access to internet search or scientific manuals"
- **fail** `tasks[0].results[1].stats:mean` number_not_in_quote: mean = 49.9 does not appear in its quote
- **fail** `tasks[0].results[1].stats:sd` number_not_in_quote: sd = 12.9 does not appear in its quote
- **fail** `tasks[0].results[3].stats:mean` number_not_in_quote: mean = 65.0 does not appear in its quote
- **fail** `tasks[0].results[3].stats:sd` number_not_in_quote: sd = 10.4 does not appear in its quote
- **fail** `tasks[0].results[5].stats:mean` number_not_in_quote: mean = 61.4 does not appear in its quote
- **fail** `tasks[0].results[5].stats:sd` number_not_in_quote: sd = 10.9 does not appear in its quote
- **fail** `tasks[0].results[31].stats:mean` number_not_in_quote: mean = 10.4 does not appear in its quote
- **warn** `estimates[E23_tab2]` number_not_in_source_row: mean_ref = 10.0 is not in the cited row “Mean score (Std. Dev)” nor its SE row
- **warn** `estimates[E23_tab2]` number_not_in_source_row: mean_treat = 10.4 is not in the cited row “Mean score (Std. Dev)” nor its SE row
- **warn** `estimates[E24_tab2]` number_not_in_source_row: mean_ref = 6.5 is not in the cited row “Mean score (Std. Dev)” nor its SE row
- **warn** `estimates[E24_tab2]` number_not_in_source_row: mean_treat = 10.9 is not in the cited row “Mean score (Std. Dev)” nor its SE row
- **warn** `estimates[E26_tab2]` number_not_in_source_row: mean_ref = 37.4 is not in the cited row “Min-Max diff. (Min-Max)” nor its SE row
- **warn** `estimates[E26_tab2]` number_not_in_source_row: mean_treat = 39.9 is not in the cited row “Min-Max diff. (Min-Max)” nor its SE row
- **warn** `estimates[E27_tab2]` number_not_in_source_row: mean_ref = 25.4 is not in the cited row “Min-Max diff. (Min-Max)” nor its SE row
- **warn** `estimates[E27_tab2]` number_not_in_source_row: mean_treat = 55.9 is not in the cited row “Min-Max diff. (Min-Max)” nor its SE row
- **warn** `exhibits[Table 2].panels[0].rows[7]` exhibit_row_unreferenced: row “Min-Max diff. (Min-Max)” of Table 2 carries coefficients but no estimate cites it
- **warn** `exhibits[Table 2].panels[0].header[1]` exhibit_column_unreferenced: column “Without Access” of Table 2 is never cited although the panel is in use
- **warn** `exhibits[Table 2].panels[0].header[2]` exhibit_column_unreferenced: column “With Access” of Table 2 is never cited although the panel is in use
- **info** `estimands[T1]` grid_gap: task T1: no estimand for T1 vs C2 on O2
- **info** `estimands[T1]` grid_gap: task T1: no estimand for T1 vs C2 on O3
- **info** `estimands[T1]` grid_gap: task T1: no estimand for T1 vs C2 on O4
- **info** `estimates[E4_tab3]` no_reference_mean: a difference in the outcome's units with no reference mean printed: no relative change can be read from it
- **info** `estimates[E5_tab3]` no_reference_mean: a difference in the outcome's units with no reference mean printed: no relative change can be read from it
- **info** `estimates[E6_tab3]` no_reference_mean: a difference in the outcome's units with no reference mean printed: no relative change can be read from it
- **info** `estimates[E13_text]` no_reference_mean: a difference in the outcome's units with no reference mean printed: no relative change can be read from it
- **info** `estimates[E14_text]` no_reference_mean: a difference in the outcome's units with no reference mean printed: no relative change can be read from it
- **info** `estimates[E15_text]` no_reference_mean: a difference in the outcome's units with no reference mean printed: no relative change can be read from it
- **info** `estimates[E16_text]` no_reference_mean: a difference in the outcome's units with no reference mean printed: no relative change can be read from it
- **info** `estimates[E17_text]` no_reference_mean: a difference in the outcome's units with no reference mean printed: no relative change can be read from it

## Stability across runs (primary vs r2)

- tasks: 2 of 2 aligned (2 in r2); arms 3 of 3; outcomes 9 of 9
- estimands: 40 in both runs, 0 only here, 0 only in r2
- estimates: 20 stable, 0 with a differing field, 0 without a counterpart in r2, 0 extra in r2
- design cells equal: study 13/14, tasks 7/8, arms 37/40
- design cells over 0 runs and the primary: 55 agree, 6 settled by a majority (uncertainty marker), 0 unsettled (for a coder)

Disagreements:

- `study.focus_topic_secondary`: ('inequality',) by 2 of 3 readings; also () (1)
- `tasks[0].arms[2].sample_expertise`: 'not_applicable' by 2 of 3 readings; also not_stated (1)
- `tasks[1].task_embodiment`: None by 2 of 3 readings; also remote (1)
- `tasks[1].arms[1].ai_role`: 'none' by 2 of 3 readings; also open_ended_assistance (1)
- `tasks[1].arms[1].is_agentic`: False by 2 of 3 readings; also None (1)
- `tasks[1].arms[1].ai_measure`: 'experimental_access' by 2 of 3 readings; also None (1)
