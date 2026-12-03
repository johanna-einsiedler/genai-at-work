# The abstract's claims — Does AI Cheapen Talk? Theory and Evidence from Global Entrepreneurship and Hiring (ndf6d8c749a4)

Two calls run 2026-12-03 16:04 with gemini-3.1-pro-preview, prompt version de773e57b5; 22,533 input and 5,852 output tokens, about $0.12. The abstract as printed in the PDF (p. 1, head); the introduction pp. 1–5 (9,763 characters, ending at heading: 2 Theoretical Framework), 64 sentences.

8 sentences, 4 results: 1 with a number, 3 without (0 given one by the introduction); 4 restated in the introduction. Against the record: 1 exact, 1 consistent, 0 partial, 2 none; 4/4 stated numbers printed in the mapped estimates.

## The abstract, sentence by sentence

| id | kind | sentence | numbers stated | restated in the introduction | estimates | coverage | numbers printed? | why / flags |
|---|---|---|---|---|---|---|---|---|
| A1 | background | Screening human capital based on signals such as job applications or entrepreneurial pitches is crucial for organizations. |  |  |  |  |  |  |
| A2 | background | Signals are often informative insofar as they require differential knowledge and effort to produce. |  |  |  |  |  |  |
| A3 | background | Generative AI (GAI) complicates screening by lowering the cost of producing impressive signals. |  |  |  |  |  |  |
| A4 | result | We model the informational effects of GAI, showing that applicants’ access to GAI can increase—but also decrease—an evaluator’s screening mistakes. |  | I19 (p. 2): “The model shows that the informational effects of GAI are ambiguous, contrary to the “epistemic apocalypse” prediction.” I20 (p. 2): “We derive theoretical conditions in which GAI could decrease the accuracy of screening as well as increase it.” |  | none |  | The claim summarizes the predictions of a theoretical model, whereas the record only contains empirical estimates. |
| A5 | result | This result depends on how GAI affects experts’ signals compared to non-experts’. |  | I30 (p. 3): “We show that the effect of GAI on screening accuracy depends on a key theoretical parameter: how correlated each candidate’s signal boost from GAI and the candidate’s expertise are.” |  | none |  | The claim rests on a theoretical parameter describing the correlation between signal boost and expertise, which is not empirically estimated in the record. |
| A6 | result | Using experiments in hiring and startup investing, we estimate that senders’ access to GAI (ChatGPT) lowers screening accuracy by 4-9% for employers and startup investors. | 4-9% | I26 (p. 3): “On average, candidates’ access to GAI causes information losses equivalent to a 4-9% increase in screening errors (the difference between predicted and actual expertise).” | E10_1, E10_2, E11_1, E11_2 | exact | 4 (abstract): exact in E10_2.text_quote; 9% (abstract): exact in E10_2.text_quote; 4 (I26): exact in E10_2.text_quote; 9% (I26): exact in E10_2.text_quote | The stated 4-9% increase in errors matches the 0.041 to 0.092 estimates (4.1% to 9.2%) for the log variance of receiver belief and the log of squared error. |
| A7 | result | Consistent with our model, senders’ access to GAI also improves screening accuracy in some settings—in our case, among senders from non-English-speaking countries. |  | I34 (p. 3): “Rather than destroying information, we show that GAI in these settings enhances the signal’s informational content, helping evaluators separate experts and non-experts more effectively than without GAI.” I35 (p. 3): “Although this finding may appear to be a theoretical curiosity, we find empirical evidence of this, particularly when senders are from non-English-speaking countries.” I38 (p. 4): “Screening accuracy is thus higher when certain candidates can use GAI.” | E22_1, E23_1, E52_1, E53_est1 | consistent |  |  |
| A8 | implication | These results show that GAI can profoundly shape screening accuracy. |  |  |  |  |  |  |

## Claims the record does not back in full

- **A4** (none): “We model the informational effects of GAI, showing that applicants’ access to GAI can increase—but also decrease—an evaluator’s screening mistakes.” — The claim summarizes the predictions of a theoretical model, whereas the record only contains empirical estimates.
- **A5** (none): “This result depends on how GAI affects experts’ signals compared to non-experts’.” — The claim rests on a theoretical parameter describing the correlation between signal boost and expertise, which is not empirically estimated in the record.

## Main estimates no claim rests on

- E1_3: In All contexts pooled, Pitches written with ChatGPT versus Pitches written without ChatGPT on Receiver's belief about sender expertise. — .0076 (Table D7, col (2), row ChatGPT)
- E2_3: In All contexts pooled, Pitches written with ChatGPT versus Pitches written without ChatGPT on Variance of receiver's belief about sender expertise. — .0059*** (Table 5, col (2), row ChatGPT)
- E3_2: In All contexts pooled, Pitches written with ChatGPT versus Pitches written without ChatGPT on Squared error of receiver's belief. — .0011 (Table 5, col (6), row ChatGPT)
- E4_2: In All contexts pooled, Pitches written with ChatGPT versus Pitches written without ChatGPT on Pitch quality rating. — .12*** (Table 7, col (2), row ChatGPT)
- E5_2: In All contexts pooled, Pitches written with ChatGPT versus Pitches written without ChatGPT on Pitch quality NLP rating. — 17*** (Table 7, col (6), row ChatGPT)
- E6_2: In All contexts pooled, Pitches written with ChatGPT versus Pitches written without ChatGPT on Variance of receiver rating. — -.13*** (Table 8, col (2), row ChatGPT)
- E7_2: In All contexts pooled, Pitches written with ChatGPT versus Pitches written without ChatGPT on Variance of NLP rating. — -186*** (Table 8, col (6), row ChatGPT)
- E8_2: In All contexts pooled, Pitches written with ChatGPT versus Pitches written without ChatGPT on Willingness to pay for costlier signal. — 2.4*** (Table 9, col (2), row ChatGPT)
- E9_2: In All contexts pooled, Pitches written with ChatGPT versus Pitches written without ChatGPT on Willingness to pay for costlier signal rating. — .12*** (Table 9, col (6), row ChatGPT)
- E12_2: In All contexts pooled, Pitches written with ChatGPT versus Pitches written without ChatGPT on Log of pitch quality rating. — .056*** (Table 7, col (4), row ChatGPT)
- E13_2: In All contexts pooled, Pitches written with ChatGPT versus Pitches written without ChatGPT on Log of NLP rating. — .32*** (Table 7, col (8), row ChatGPT)
- E14_1: In All contexts pooled, Pitches written with ChatGPT versus Pitches written without ChatGPT on Log of variance of rating. — -.54*** (Table 2, col Difference, row Log(Variance of Rating))
- E15_1: In All contexts pooled, Pitches written with ChatGPT versus Pitches written without ChatGPT on Log of variance of NLP rating. — -.87*** (Table 2, col Difference, row Log(Variance of NLP Rating))
- E16_2: In All contexts pooled, Pitches written with ChatGPT versus Pitches written without ChatGPT on Log of willingness to pay. — .089*** (Table 9, col (4), row ChatGPT)
- E17_1: In All contexts pooled, Pitches written with ChatGPT versus Pitches written without ChatGPT on Percentile of Signal Level. — .023*** (Table D19, col (2), row ChatGPT)
- E18_1: In All contexts pooled, Pitches written with ChatGPT versus Pitches written without ChatGPT on Percentile of P(Expertise). — .01 (Table D20, col (2), row ChatGPT)
- E20_1: In All contexts pooled, Pitches written with ChatGPT versus Pitches written without ChatGPT on Log of willingness to pay rating. — .061*** (Table 9, col (8), row ChatGPT)
- E24_1: In All contexts pooled, Pitches written with ChatGPT versus Pitches written without ChatGPT on Log of pitch quality rating, for Non-English-speaking vs English-speaking senders. — -.048* (Table 10, col (3), row ChatGPT×Non-English)
- E25_1: In All contexts pooled, Pitches written with ChatGPT versus Pitches written without ChatGPT on Log of NLP rating, for Non-English-speaking vs English-speaking senders. — -.092*** (Table 10, col (4), row ChatGPT×Non-English)
- E26_1: In All contexts pooled, Pitches written with ChatGPT versus Pitches written without ChatGPT on Log of variance of rating, for Non-English-speaking vs English-speaking senders. — .15 (Table 10, col (5), row ChatGPT×Non-English)
- E27_1: In All contexts pooled, Pitches written with ChatGPT versus Pitches written without ChatGPT on Log of variance of NLP rating, for Non-English-speaking vs English-speaking senders. — .14 (Table 10, col (6), row ChatGPT×Non-English)
- E28_1: In All contexts pooled, Pitches written with ChatGPT versus Pitches written without ChatGPT on Log of willingness to pay, for Non-English-speaking vs English-speaking senders. — -.048 (Table 10, col (7), row ChatGPT×Non-English)
- E29_1: In All contexts pooled, Pitches written with ChatGPT versus Pitches written without ChatGPT on Squared error of receiver's belief, for Startup vs Hiring setting. — .019 (Table D2, col (1), row ChatGPT×Startup)
- E30_1: In All contexts pooled, Pitches written with ChatGPT versus Pitches written without ChatGPT on Variance of receiver's belief about sender expertise, for Startup vs Hiring setting. — .0058 (Table D2, col (2), row ChatGPT×Startup)
- E31_1: In All contexts pooled, Pitches written with ChatGPT versus Pitches written without ChatGPT on Pitch quality rating, for Startup vs Hiring setting. — .06 (Table D2, col (3), row ChatGPT×Startup)
- E32_1: In All contexts pooled, Pitches written with ChatGPT versus Pitches written without ChatGPT on Pitch quality NLP rating, for Startup vs Hiring setting. — 9.2*** (Table D2, col (4), row ChatGPT×Startup)
- E33_1: In All contexts pooled, Pitches written with ChatGPT versus Pitches written without ChatGPT on Variance of receiver rating, for Startup vs Hiring setting. — -.019 (Table D2, col (5), row ChatGPT×Startup)
- E34_1: In All contexts pooled, Pitches written with ChatGPT versus Pitches written without ChatGPT on Variance of NLP rating, for Startup vs Hiring setting. — -42 (Table D2, col (6), row ChatGPT×Startup)
- E35_1: In All contexts pooled, Pitches written with ChatGPT versus Pitches written without ChatGPT on Receiver's belief about sender expertise, for Between-receiver variation sample. — .02 (Table D21, col Difference, row Receiver’s Belief Sender is an Expert (p))
- E42_2: In All contexts pooled, Pitches written with ChatGPT versus Pitches written without ChatGPT on Willingness to pay for costlier signal, for Between-receiver variation sample. — .58 (Table D25, col (2), row ChatGPT)
- E58_1: In Management consulting recruitment context, Pitches written with ChatGPT versus Pitches written without ChatGPT on Mention of LDA Topic: General Business Experience. — -0.007 (Table D12, col (1), row ChatGPT)
- E63_1: In Data science recruitment context, Pitches written with ChatGPT versus Pitches written without ChatGPT on Mention of LDA Topic: Data Science Analytical. — 0.015 (Table D13, col (1), row ChatGPT)
- E68_1: In Retail startup context, Pitches written with ChatGPT versus Pitches written without ChatGPT on Mention of LDA Topic: Retail Training. — -0.009 (Table D14, col (1), row ChatGPT)
- E73_1: In Education startup context, Pitches written with ChatGPT versus Pitches written without ChatGPT on Mention of LDA Topic: Small Business. — 0.025 (Table D15, col (1), row ChatGPT)
- E36_est3: In All contexts pooled, Pitches written with ChatGPT versus Pitches written without ChatGPT on Variance of receiver's belief about sender expertise, for Between-receiver variation sample. — .011** (Table D22, col (2), row ChatGPT)
- E37_est3: In All contexts pooled, Pitches written with ChatGPT versus Pitches written without ChatGPT on Squared error of receiver's belief, for Between-receiver variation sample. — .0029 (Table D22, col (6), row ChatGPT)
- E38_est3: In All contexts pooled, Pitches written with ChatGPT versus Pitches written without ChatGPT on Pitch quality rating, for Between-receiver variation sample. — -.041 (Table D23, col (2), row ChatGPT)
- E39_est3: In All contexts pooled, Pitches written with ChatGPT versus Pitches written without ChatGPT on Pitch quality NLP rating, for Between-receiver variation sample. — 17*** (Table D23, col (6), row ChatGPT)
- E40_est3: In All contexts pooled, Pitches written with ChatGPT versus Pitches written without ChatGPT on Variance of receiver rating, for Between-receiver variation sample. — -.3** (Table D24, col (2), row ChatGPT)
- E41_est3: In All contexts pooled, Pitches written with ChatGPT versus Pitches written without ChatGPT on Variance of NLP rating, for Between-receiver variation sample. — -121*** (Table D24, col (6), row ChatGPT)
- E43_est3: In All contexts pooled, Pitches written with ChatGPT versus Pitches written without ChatGPT on Willingness to pay for costlier signal rating, for Between-receiver variation sample. — .029 (Table D25, col (6), row ChatGPT)
- E44_est3: In All contexts pooled, Pitches written with ChatGPT versus Pitches written without ChatGPT on Log variance of receiver belief, for Between-receiver variation sample. — .076** (Table D22, col (4), row ChatGPT)
- E45_est3: In All contexts pooled, Pitches written with ChatGPT versus Pitches written without ChatGPT on Log of squared error, for Between-receiver variation sample. — .15 (Table D22, col (8), row ChatGPT)
- E46_est3: In All contexts pooled, Pitches written with ChatGPT versus Pitches written without ChatGPT on Log of pitch quality rating, for Between-receiver variation sample. — .0075 (Table D23, col (4), row ChatGPT)
- E47_est3: In All contexts pooled, Pitches written with ChatGPT versus Pitches written without ChatGPT on Log of NLP rating, for Between-receiver variation sample. — .31*** (Table D23, col (8), row ChatGPT)
- E48_est3: In All contexts pooled, Pitches written with ChatGPT versus Pitches written without ChatGPT on Log of variance of rating, for Between-receiver variation sample. — -.71*** (Table D24, col (4), row ChatGPT)
- E49_est3: In All contexts pooled, Pitches written with ChatGPT versus Pitches written without ChatGPT on Log of variance of NLP rating, for Between-receiver variation sample. — -.9*** (Table D24, col (8), row ChatGPT)
- E50_est3: In All contexts pooled, Pitches written with ChatGPT versus Pitches written without ChatGPT on Log of willingness to pay, for Between-receiver variation sample. — .059 (Table D25, col (4), row ChatGPT)
- E51_est2: In All contexts pooled, Pitches written with ChatGPT versus Pitches written without ChatGPT on Log of willingness to pay rating, for Between-receiver variation sample. — .036 (Table D25, col (8), row ChatGPT)
- E54_est1: In All contexts pooled, Pitches written with ChatGPT versus Pitches written without ChatGPT on Log of pitch quality rating, for Non-English-speaking vs English-speaking senders (between-receiver variation sample). — .059 (Table D26, col (3), row ChatGPT×Non-English)
- E55_est1: In All contexts pooled, Pitches written with ChatGPT versus Pitches written without ChatGPT on Log of NLP rating, for Non-English-speaking vs English-speaking senders (between-receiver variation sample). — -.12*** (Table D26, col (4), row ChatGPT×Non-English)
- E56_est1: In All contexts pooled, Pitches written with ChatGPT versus Pitches written without ChatGPT on Log of variance of rating, for Non-English-speaking vs English-speaking senders (between-receiver variation sample). — -.22 (Table D26, col (5), row ChatGPT×Non-English)
- E57_est1: In All contexts pooled, Pitches written with ChatGPT versus Pitches written without ChatGPT on Log of variance of NLP rating, for Non-English-speaking vs English-speaking senders (between-receiver variation sample). — -.68** (Table D26, col (6), row ChatGPT×Non-English)
- E59_est1: In Management consulting recruitment context, Pitches written with ChatGPT versus Pitches written without ChatGPT on Mention of LDA Topic: Strategic Consulting Client Management. — -.035+ (Table D12, col Strategic Consulting Client Management, row ChatGPT)
- E60_est1: In Management consulting recruitment context, Pitches written with ChatGPT versus Pitches written without ChatGPT on Mention of LDA Topic: Project Role Research. — 0.009 (Table D12, col Project Role Research, row ChatGPT)
- E61_est1: In Management consulting recruitment context, Pitches written with ChatGPT versus Pitches written without ChatGPT on Mention of LDA Topic: Data Science. — -.045* (Table D12, col Data Science, row ChatGPT)
- E62_est1: In Management consulting recruitment context, Pitches written with ChatGPT versus Pitches written without ChatGPT on Mention of LDA Topic: Business Analysis. — -.088*** (Table D12, col Business Analysis, row ChatGPT)
- E64_est1: In Data science recruitment context, Pitches written with ChatGPT versus Pitches written without ChatGPT on Mention of LDA Topic: Client-Oriented Roles. — -0.005 (Table D13, col Client-Oriented Roles, row ChatGPT)
- E65_est1: In Data science recruitment context, Pitches written with ChatGPT versus Pitches written without ChatGPT on Mention of LDA Topic: Technical Management. — -0.002 (Table D13, col Technical Management, row ChatGPT)
- E66_est1: In Data science recruitment context, Pitches written with ChatGPT versus Pitches written without ChatGPT on Mention of LDA Topic: Science Teamwork. — 0.004 (Table D13, col Science Teamwork, row ChatGPT)
- E67_est1: In Data science recruitment context, Pitches written with ChatGPT versus Pitches written without ChatGPT on Mention of LDA Topic: Strategic Projects. — 0.012 (Table D13, col Strategic Projects, row ChatGPT)
- E69_est1: In Retail startup context, Pitches written with ChatGPT versus Pitches written without ChatGPT on Mention of LDA Topic: Retail Customer Exp.. — 0.062* (Table D14, col Retail Customer Exp., row ChatGPT)
- E70_est1: In Retail startup context, Pitches written with ChatGPT versus Pitches written without ChatGPT on Mention of LDA Topic: Fashion Product-Focused. — 0.016 (Table D14, col Fashion Product-Focused, row ChatGPT)
- E71_est1: In Retail startup context, Pitches written with ChatGPT versus Pitches written without ChatGPT on Mention of LDA Topic: Education Workforce. — -0.026 (Table D14, col Education Workforce, row ChatGPT)
- E72_est1: In Retail startup context, Pitches written with ChatGPT versus Pitches written without ChatGPT on Mention of LDA Topic: Retail Challenges. — -0.020 (Table D14, col Retail Challenges, row ChatGPT)
- E74_est1: In Education startup context, Pitches written with ChatGPT versus Pitches written without ChatGPT on Mention of LDA Topic: Customer Experience. — 0.033 (Table D15, col Customer Experience, row ChatGPT)
- E75_est1: In Education startup context, Pitches written with ChatGPT versus Pitches written without ChatGPT on Mention of LDA Topic: Business Challenges. — 0.000 (Table D15, col Business Challenges, row ChatGPT)
- E76_est1: In Education startup context, Pitches written with ChatGPT versus Pitches written without ChatGPT on Mention of LDA Topic: Education Skill. — -0.115*** (Table D15, col Education Skill, row ChatGPT)
- E77_est1: In Education startup context, Pitches written with ChatGPT versus Pitches written without ChatGPT on Mention of LDA Topic: Specialized Training. — -0.059** (Table D15, col Specialized Training, row ChatGPT)

## Estimates by the claims that rest on them

| estimate | role | estimand | effect as printed | claims |
|---|---|---|---|---|
| E10_1 | supporting | In All contexts pooled, Pitches written with ChatGPT versus Pitches written without ChatGPT on Log variance of receiver  | .043*** | A6 |
| E10_2 | main | In All contexts pooled, Pitches written with ChatGPT versus Pitches written without ChatGPT on Log variance of receiver  | .041*** | A6 |
| E11_1 | supporting | In All contexts pooled, Pitches written with ChatGPT versus Pitches written without ChatGPT on Log of squared error. | .092** | A6 |
| E11_2 | main | In All contexts pooled, Pitches written with ChatGPT versus Pitches written without ChatGPT on Log of squared error. | .077* | A6 |
| E22_1 | main | In All contexts pooled, Pitches written with ChatGPT versus Pitches written without ChatGPT on Log of squared error, for | -.34*** | A7 |
| E23_1 | main | In All contexts pooled, Pitches written with ChatGPT versus Pitches written without ChatGPT on Log variance of receiver  | -.038 | A7 |
| E52_1 | main | In All contexts pooled, Pitches written with ChatGPT versus Pitches written without ChatGPT on Log of squared error, for | -.4 | A7 |
| E53_est1 | main | In All contexts pooled, Pitches written with ChatGPT versus Pitches written without ChatGPT on Log variance of receiver  | -.06 | A7 |
