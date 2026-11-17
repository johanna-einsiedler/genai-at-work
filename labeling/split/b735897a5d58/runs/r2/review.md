# Split extraction, a trial — Optimizing Vocational English Writing Teaching with Computer-Assisted Feedback: A Big Data Platform Approach (b735897a5d58)

Four passes run 2026-11-17 06:15 with gemini-3.1-pro-preview, prompt version 810861b1ac+afbb8492d2; 55,418 input and 80,650 output tokens, about $1.08. ✓ = the quote was found on its page (✗ not found). The abstract was withheld.

## a. What the paper estimates

### Tasks

| id | name | description | sample | quote |
|---|---|---|---|---|
| T1 | 16-week RCT of vocational English writing platform | Students completed professional English writing tasks over 16 weeks, and teachers provided corrections, comparing a big data-driven platform (VocWriteBench) with traditional manual correction. | 244 third-year Business English majors and their teachers | p. 4 ✓ “A sample of 244 third-year Business English majors from a university was selected... The experimental group relied on the self-developed VocWriteBench platform... while the control group adopted the traditional manual correction mode” |
| T2 | AI feedback generation model evaluation | Comparative experiment testing the domain-tuned BERT model against Grammarly on a dataset of professional writing errors. | test set of 2,000 professional writing errors | p. 5 ✓ “Comparative experiments (using a test set of 2,000 professional writing errors with the same distribution as Grammarly’s test set) demonstrated that our model achieved an F1 score” |

### Arms

| id | tasks | reference | control type | label | got | sample | n | n printed in | quote |
|---|---|---|---|---|---|---|---|---|---|
| C | T1 | yes | no_ai_concurrent | Control Group | Traditional manual correction mode without technical support | Business English majors and their teachers | 118 | p. 4 ✓ “Control Group (n =118; pre-test writing score: M =61.9±9.1; Self-Efficacy Scale score: M =3.1±0.5).” | p. 4 ✓ “while the control group adopted the traditional manual correction mode without technical support.” |
| C2 | T1 | yes | no_ai_prior | Experimental Group pre-intervention | Before using the VocWriteBench platform | Business English majors in the experimental group | 126 | p. 4 ✓ “Experimental Group (n=126; pre-test writing score: M =62.3±8.7; Self-Efficacy Scale score: M =3.2±0.6)” | p. 4 ✓ “Experimental Group: Post-test scores increased by 37.2% compared to pre-test” |
| C3 | T1 | yes | no_ai_prior | Control Group pre-intervention | Before the 16-week traditional instruction period | Business English majors in the control group | 118 | p. 4 ✓ “Control Group (n =118; pre-test writing score: M =61.9±9.1; Self-Efficacy Scale score: M =3.1±0.5).” | p. 4 ✓ “significantly outperforming the control group’s improvement of +12.5% (pre-test mean=51.9±8.2 vs post-test mean =58.4±7.5).” |
| C4 | T1 | yes | external_norm | Professional competency benchmarks | Ideal candidate profiles annotated by corporate recruiters | Ideal candidate profiles | 2000 | p. 3 ✓ “Using a corpus of 2,000 “ideal candidate” profiles annotated by top 500 corporate recruiters, we established professional competency benchmarks” | p. 3 ✓ “Using a corpus of 2,000 “ideal candidate” profiles annotated by top 500 corporate recruiters, we established professional competency benchmarks” |
| T1 | T1 |  |  | Experimental Group | VocWriteBench platform (intelligent feedback generation, strategy recommendation algorithm, and 9-dimensional competency digital profile) | Business English majors and their teachers | 126 | p. 4 ✓ “Experimental Group (n=126; pre-test writing score: M =62.3±8.7; Self-Efficacy Scale score: M =3.2±0.6)” | p. 4 ✓ “The experimental group relied on the self-developed VocWriteBench platform, which integrated core modules such as learners’ digital portrait, intelligent feedback generation” |
| C5 | T2 | yes | other_ai | Grammarly | Grammarly system | test set of professional writing errors | 2000 | p. 5 ✓ “using a test set of 2,000 professional writing errors with the same distribution as Grammarly’s test set” | p. 5 ✓ “significantly outperforming Grammarly’s 0.812 (t=7.34, p<0.001).” |
| T2 | T2 |  |  | ProWritingBERT | Domain-tuned BERT model integrated with GrammarBERT’s syntax correction module | test set of professional writing errors | 2000 | p. 5 ✓ “using a test set of 2,000 professional writing errors with the same distribution as Grammarly’s test set” | p. 5 ✓ “demonstrated that our model achieved an F1 score of 0.926 in scenarios like professional term correction” |

### Outcomes

| id | measure | unit | better | class | kind | finding type | measured on | how measured | quote |
|---|---|---|---|---|---|---|---|---|---|
| O_ACCURACY | Writing accuracy score | 0-100 points | up | performance | rating | productivity_quality | output | composite metric combining grammatical error density and lexical misuse rate | p. 4 ✓ “The standardized scores for writing accuracy were calculated using a composite metric combining grammatical error density (errors per 100 words) and lexical misuse rate” |
| O_TERMS | Professional term usage | terms per text | up | performance | output_count | productivity_time (from the kind; the model said productivity_quality) | output | frequency of core terms extracted from the JD corpus | p. 4 ✓ “The usage of professional terms was quantified using a “post-intervention vs. pre-intervention” ratio, based on the frequency of core terms” |
| O_TIME | Teacher correction time | minutes per essay | down | performance | duration | productivity_time | worker | average time required for teachers to complete individual writing task corrections | p. 4 ✓ “The teacher correction efficiency refers to the average time (minutes per essay) required for teachers to complete individual writing task corrections” |
| O_EFFICACY | Self-efficacy score | 1-5 scale | up | subjective |  | secondary_outcome | worker | Self-Efficacy Scale | p. 4 ✓ “Self-Efficacy Scale score: M =3.2±0.6” |
| O_ADOPTION | Strategy adoption rate | % | up | behaviour |  | adoption_usage | worker | adoption behaviors of teaching strategies | p. 5 ✓ “Analysis of strategy adoption behaviors in the experimental group (n=126) reveals hierarchical differences between algorithmic recommendation strategies and natural adoption strategies” |
| O_GRAMMAR_ERR | Grammar error rate | % | down | performance | error_count | productivity_quality | output | error data inversion | p. 3 ✓ “-Grammar error rate decreased from 52% to 20% (32 percentage points improvement)” |
| O_VOCAB_ERR | Vocabulary misuse rate | % | down | performance | error_count | productivity_quality | output | error data inversion | p. 3 ✓ “-Vocabulary misuse rate reduced from 42% to 15% (27 percentage points improvement)” |
| O_TERM_ERR | Industry-specific terminology error rate | % | down | performance | error_count | productivity_quality | output | error data inversion | p. 3 ✓ “-Industry-specific terminology error rate decreased from 78% to 22% (56 percentage points improvement)” |
| O_LOGIC_ERR | Logical coherence error rate | % | down | performance | error_count | productivity_quality | output | error data inversion | p. 3 ✓ “-Logical coherence error rate decreased from 39% to 14% (25 percentage points improvement)” |
| O_FORMAT_ERR | Format compliance error rate | % | down | performance | error_count | productivity_quality | output | error data inversion | p. 3 ✓ “-Format compliance error rate decreased from 64% to 28% (36 percentage points improvement)” |
| O_CULTURAL_ERR | Cross-cultural expression error rate | % | down | performance | error_count | productivity_quality | output | error data inversion | p. 3 ✓ “-Cross-cultural expression error rate decreased from 30% to 10% (20 percentage points improvement)” |
| O_HESITATION | Confidence level errors in revision hesitation | % | down | behaviour |  | other | worker | process feature tracking | p. 3 ✓ “Confidence level errors in revision hesitation were reduced by 35% post-intervention” |
| O_DECISION_TIME | Manual decision-making efficiency for error-strategy matching | minutes per essay | down | performance | duration | productivity_time | worker | time tracked | p. 6 ✓ “boosting manual decision-making efficiency for error-strategy matching by 72% (from 12 minutes per essay to 3.4 minutes per essay).” |
| O_OVERALL_EFF | Overall teaching efficiency | % | up | performance | other | productivity_time | worker | composite metrics measuring time cost and strategy effectiveness | p. 6 ✓ “Through composite metrics measuring time cost and strategy effectiveness, overall teaching efficiency improves by 41.8%” |
| O_F1 | F1 score | score | up | performance | pass_rate | productivity_quality | output | evaluation on a test set of errors | p. 5 ✓ “demonstrated that our model achieved an F1 score of 0.926 in scenarios like professional term correction” |

### Estimands

| id | task | arm vs ref | outcome | subgroup | horizon | contrast | estimand type | exhibits | statement | quote |
|---|---|---|---|---|---|---|---|---|---|---|
| E1 | T1 | T1 vs C | O_ACCURACY | full sample | post-test | ai_vs_no_ai |  |  | In 16-week RCT of vocational English writing platform, Experimental Group versus Control Group on Writing accuracy score, at post-test | p. 4 ✓ “Experimental Group: Post-test scores increased by 37.2% compared to pre-test (pre-test mean=52.6±7.8 vs post-test mean =72.2±6.1), significantly outperforming the control group’s improvement” |
| E2 | T1 | T1 vs C2 | O_ACCURACY | full sample | post-test | pre_vs_post |  |  | In 16-week RCT of vocational English writing platform, Experimental Group versus Experimental Group pre-intervention on Writing accuracy score, at post-test | p. 4 ✓ “Experimental Group: Post-test scores increased by 37.2% compared to pre-test (pre-test mean=52.6±7.8 vs post-test mean =72.2±6.1)” |
| E3 | T1 | C vs C3 | O_ACCURACY | full sample | post-test | pre_vs_post |  |  | In 16-week RCT of vocational English writing platform, Control Group versus Control Group pre-intervention on Writing accuracy score, at post-test | p. 4 ✓ “significantly outperforming the control group’s improvement of +12.5% (pre-test mean=51.9±8.2 vs post-test mean =58.4±7.5).” |
| E4 | T1 | T1 vs C | O_TERMS | full sample | post-test | ai_vs_no_ai |  |  | In 16-week RCT of vocational English writing platform, Experimental Group versus Control Group on Professional term usage, at post-test | p. 4 ✓ “The experimental group demonstrated a 2.8-fold increase in professional term usage... significantly surpassing the control group’s 0.7-fold increase” |
| E5 | T1 | T1 vs C2 | O_TERMS | full sample | post-test | pre_vs_post |  |  | In 16-week RCT of vocational English writing platform, Experimental Group versus Experimental Group pre-intervention on Professional term usage, at post-test | p. 4 ✓ “The experimental group demonstrated a 2.8-fold increase in professional term usage compared to the pre-test (M =3.2 terms per text vs. post-test M=12.1 terms per text)” |
| E6 | T1 | C vs C3 | O_TERMS | full sample | post-test | pre_vs_post |  |  | In 16-week RCT of vocational English writing platform, Control Group versus Control Group pre-intervention on Professional term usage, at post-test | p. 4 ✓ “significantly surpassing the control group’s 0.7-fold increase (pre-test M =3.1 vs. post-test M =5.3).” |
| E7 | T1 | T1 vs C | O_TIME | full sample |  | ai_vs_no_ai |  |  | In 16-week RCT of vocational English writing platform, Experimental Group versus Control Group on Teacher correction time | p. 5 ✓ “the experimental group reduced individual correction time from 12.5 minutes in the control group to 4.0 minutes, achieving a 68% time-saving.” |
| E8 | T1 | T1 vs C | O_ADOPTION | full sample |  | ai_vs_no_ai |  |  | In 16-week RCT of vocational English writing platform, Experimental Group versus Control Group on Strategy adoption rate | p. 5 ✓ “The A/B test based on the two-dimensional adaptation model... demonstrated a 53% increase in overall adoption rate of algorithmic recommendation strategies” |
| E9 | T1 | T1 vs C | O_ADOPTION | basic layer |  | ai_vs_no_ai |  | Figure 2 | In 16-week RCT of vocational English writing platform, Experimental Group versus Control Group on Strategy adoption rate, for basic layer | p. 5 ✓ “At the foundational layer, grammar correction demonstrated higher acceptance rates... The algorithm’s efficiency enhancement only achieved marginal improvement (+7.2%).” |
| E10 | T1 | T1 vs C | O_ADOPTION | professional layer |  | ai_vs_no_ai |  | Figure 2 | In 16-week RCT of vocational English writing platform, Experimental Group versus Control Group on Strategy adoption rate, for professional layer | p. 5 ✓ “the platform’s dynamic industry corpus significantly improved precision, boosting adoption rates by 26.2%.” |
| E11 | T1 | T1 vs C | O_ADOPTION | strategy layer |  | ai_vs_no_ai |  | Figure 2 | In 16-week RCT of vocational English writing platform, Experimental Group versus Control Group on Strategy adoption rate, for strategy layer | p. 5 ✓ “activating an additional 25.3% adoption rate growth.” |
| E12 | T1 | T1 vs C2 | O_GRAMMAR_ERR | full sample | post-intervention | pre_vs_post |  | Figure 1 | In 16-week RCT of vocational English writing platform, Experimental Group versus Experimental Group pre-intervention on Grammar error rate, at post-intervention | p. 3 ✓ “-Grammar error rate decreased from 52% to 20% (32 percentage points improvement)” |
| E13 | T1 | T1 vs C2 | O_VOCAB_ERR | full sample | post-intervention | pre_vs_post |  | Figure 1 | In 16-week RCT of vocational English writing platform, Experimental Group versus Experimental Group pre-intervention on Vocabulary misuse rate, at post-intervention | p. 3 ✓ “-Vocabulary misuse rate reduced from 42% to 15% (27 percentage points improvement)” |
| E14 | T1 | T1 vs C2 | O_TERM_ERR | full sample | post-intervention | pre_vs_post |  | Figure 1 | In 16-week RCT of vocational English writing platform, Experimental Group versus Experimental Group pre-intervention on Industry-specific terminology error rate, at post-intervention | p. 3 ✓ “-Industry-specific terminology error rate decreased from 78% to 22% (56 percentage points improvement)” |
| E15 | T1 | T1 vs C2 | O_LOGIC_ERR | full sample | post-intervention | pre_vs_post |  | Figure 1 | In 16-week RCT of vocational English writing platform, Experimental Group versus Experimental Group pre-intervention on Logical coherence error rate, at post-intervention | p. 3 ✓ “-Logical coherence error rate decreased from 39% to 14% (25 percentage points improvement)” |
| E16 | T1 | T1 vs C2 | O_FORMAT_ERR | full sample | post-intervention | pre_vs_post |  | Figure 1 | In 16-week RCT of vocational English writing platform, Experimental Group versus Experimental Group pre-intervention on Format compliance error rate, at post-intervention | p. 3 ✓ “-Format compliance error rate decreased from 64% to 28% (36 percentage points improvement)” |
| E17 | T1 | T1 vs C2 | O_CULTURAL_ERR | full sample | post-intervention | pre_vs_post |  | Figure 1 | In 16-week RCT of vocational English writing platform, Experimental Group versus Experimental Group pre-intervention on Cross-cultural expression error rate, at post-intervention | p. 3 ✓ “-Cross-cultural expression error rate decreased from 30% to 10% (20 percentage points improvement)” |
| E18 | T1 | C2 vs C4 | O_TERM_ERR | Technical trainees | pre-intervention | vs_benchmark |  |  | In 16-week RCT of vocational English writing platform, Experimental Group pre-intervention versus Professional competency benchmarks on Industry-specific terminology error rate, for Technical trainees, at pre-intervention | p. 3 ✓ “Their error rate in terminology reached 78% before intervention, [ 5] showing significant **-level deviation from the benchmark” |
| E19 | T1 | T1 vs C4 | O_TERM_ERR | Technical trainees | post-intervention | vs_benchmark |  |  | In 16-week RCT of vocational English writing platform, Experimental Group versus Professional competency benchmarks on Industry-specific terminology error rate, for Technical trainees, at post-intervention | p. 3 ✓ “Their error rate in terminology reached 78% before intervention, [ 5] showing significant **-level deviation from the benchmark, which improved to 22% post-intervention” |
| E20 | T1 | T1 vs C2 | O_TERM_ERR | Technical trainees | post-intervention | pre_vs_post |  |  | In 16-week RCT of vocational English writing platform, Experimental Group versus Experimental Group pre-intervention on Industry-specific terminology error rate, for Technical trainees, at post-intervention | p. 3 ✓ “Their error rate in terminology reached 78% before intervention, [ 5] showing significant **-level deviation from the benchmark, which improved to 22% post-intervention” |
| E21 | T1 | C2 vs C4 | O_CULTURAL_ERR | Liberal arts trainees | pre-intervention | vs_benchmark |  |  | In 16-week RCT of vocational English writing platform, Experimental Group pre-intervention versus Professional competency benchmarks on Cross-cultural expression error rate, for Liberal arts trainees, at pre-intervention | p. 3 ✓ “Cultural errors initially stood at 30%, significantly higher than the benchmark by 5% (p<0.05)” |
| E22 | T1 | T1 vs C4 | O_CULTURAL_ERR | Liberal arts trainees | post-intervention | vs_benchmark |  |  | In 16-week RCT of vocational English writing platform, Experimental Group versus Professional competency benchmarks on Cross-cultural expression error rate, for Liberal arts trainees, at post-intervention | p. 3 ✓ “Cultural errors initially stood at 30%, significantly higher than the benchmark by 5% (p<0.05), but dropped to 10% post-intervention, eliminating the gap.” |
| E23 | T1 | T1 vs C2 | O_CULTURAL_ERR | Liberal arts trainees | post-intervention | pre_vs_post |  |  | In 16-week RCT of vocational English writing platform, Experimental Group versus Experimental Group pre-intervention on Cross-cultural expression error rate, for Liberal arts trainees, at post-intervention | p. 3 ✓ “Cultural errors initially stood at 30%, significantly higher than the benchmark by 5% (p<0.05), but dropped to 10% post-intervention, eliminating the gap.” |
| E24 | T1 | T1 vs C2 | O_HESITATION | full sample | post-intervention | pre_vs_post |  | Figure 1 | In 16-week RCT of vocational English writing platform, Experimental Group versus Experimental Group pre-intervention on Confidence level errors in revision hesitation, at post-intervention | p. 3 ✓ “Confidence level errors in revision hesitation were reduced by 35% post-intervention” |
| E25 | T1 | T1 vs C | O_DECISION_TIME | full sample |  | ai_vs_no_ai |  |  | In 16-week RCT of vocational English writing platform, Experimental Group versus Control Group on Manual decision-making efficiency for error-strategy matching | p. 6 ✓ “boosting manual decision-making efficiency for error-strategy matching by 72% (from 12 minutes per essay to 3.4 minutes per essay).” |
| E26 | T1 | T1 vs C | O_OVERALL_EFF | full sample |  | ai_vs_no_ai |  |  | In 16-week RCT of vocational English writing platform, Experimental Group versus Control Group on Overall teaching efficiency | p. 6 ✓ “Through composite metrics measuring time cost and strategy effectiveness, overall teaching efficiency improves by 41.8%” |
| E27 | T1 | T1 vs C2 | O_EFFICACY | full sample | post-intervention | pre_vs_post |  |  | In 16-week RCT of vocational English writing platform, Experimental Group versus Experimental Group pre-intervention on Self-efficacy score, at post-intervention | p. 6 ✓ “self-efficacy scale scores rise from 3.2 to 3.8 (+19.4%, p<0.05)” |
| E28 | T2 | T2 vs C5 | O_F1 | full sample |  | ai_vs_ai |  |  | In AI feedback generation model evaluation, ProWritingBERT versus Grammarly on F1 score | p. 5 ✓ “demonstrated that our model achieved an F1 score of 0.926... significantly outperforming Grammarly’s 0.812” |

## b. The exhibits as printed

### Table 1 (p. 2) — Mapping relationship between theoretical pillars and technical implementation

Cells found on the page: 2/2 (table_cells).

| Theoretical pillars | Technology is the solution | Breakthrough direction |
|---|---|---|
| Process writing theory | Based on the full-link data tracking technology, the keyboard input flow and revision history data in the writing process are collected in real time, and the real-time processing and analysis of the whole-dimensional process data are realized through the Spark big data computing framework | A real-time intervention timing prediction model based on process features is constructed, and the key features such as error occurrence frequency and revision time are used as training basis to realize accurate prediction and dynamic intervention of writing checkpoints |
| Social cognitive theory | A 9-dimensional digital portrait system of learners’ abilities is constructed to quantify grammar, vocabulary, logic, professionalism, confidence and other indicators, and simultaneously realize the accurate modeling of psychological characteristics such as self-efficacy | Develop personalized feedback emotional incentive strategies, and dynamically adjust the feedback mode according to psychological indicators such as confidence in the portrait: strengthen encouraging guidance for learners with low self-efficacy, and focus on challenging feedback for learners with high self-efficacy |
| Industry demand analysis | Based on the corpus of 1.2 million job descriptions (JD), TF-IDF and BERTopic algorithms were used for natural language processing to extract high-frequency industry phrases and core keywords of jobs | Establish a dynamic alignment mechanism between feedback content and enterprise standards, rely on industry chunk matching algorithm, take the coverage rate of job keywords as the core quantitative indicator, to ensure that the writing expression accurately meets the language norms and practical needs of target positions |

### Table 2 (p. 3) — The implementation path of indicators of multi-dimensional writing analysis engine

Cells found on the page: 6/6 (table_cells).

| dimension | Implementation path | Output indicators |
|---|---|---|
| Language accuracy | The domain-tuned version of the GrammarBERT model (trained on Lang8 professional corpus for 10 rounds with a learning rate of 5e-5) | Error density (number of errors per 100 words, mean ±0.3) and error type distribution (percentage of grammatical errors/percentage of spelling errors, percentage accuracy) |
| Occupational fit | The algorithm integrates industry corpus cosine similarity algorithm (similarity threshold = 0.75) + post-keyword matching model (sequence matching based on BiLSTM) | Coverage rate of job keywords (standard value ≥85%, accurate to two decimal places), matching degree of industry blocks (0-1 points, interval 0.01) |
| Logical coherence | Based on the self-developed discourse coherence toolkit (integrating RST discourse tree features and BERT sequence features, open source tool: GPLv3 protocol) | Conjunction density (the number of conjunctions per paragraph, mean ±1) and paragraph entropy (the quantification of logical complexity, entropy value range 0-3, interval 0.1) |

### Figure 1 (p. 4) — Intervention before and after comparison of the capability radar chart (blue: before intervention, red: after intervention)

The figure illustrates a capability radar chart before and after intervention. It contains no printed numbers in the provided text.

### Figure 2 (p. 5) — Hierarchical dependence differences in the adoption rate of teaching strategies (basic layer/professional layer stratégical layer)

The figure shows hierarchical dependence differences in adoption rate, but no explicit numbers are printed in the provided text.

### Numbers stated in the text

- p. 1 ✓ “Corporate research indicates that 68% of new employees face substantially increased communication costs due to inadequate writing skills, while traditional manual grading suffers from bottlenecks including over 72-hour feedback delays and lack of personalized insights.” — Issues in traditional writing instruction and feedback delays.
- p. 1 ✓ “The data source layer contains a student writing database with 100,000 annotated writing materials (including keyboard input streams, revision history, and other process data, all processed through encryption and desensitization).” — Size of the student writing database.
- p. 1 ✓ “The industry benchmark corpus collects 12,000 job descriptions from Fortune 500 companies and JD.com, with professional expression benchmarks constructed through compliant screening.” — Size of the industry benchmark corpus.
- p. 1 ✓ “The data processing layer utilizes the Spark stream engine to support batch processing with high-concurrency real-time computing at 1000QPS (achieved through 90G heap memory optimization for low-latency resolution).” — Computing performance and memory optimization of the Spark stream engine.
- p. 2 ✓ “The feedback generation model within the intelligent engine layer employs a multi-strategy integrated architecture (combining rule engines with deep learning collaboration, achieving 91.2% accuracy in feedback generation).” — Accuracy of the feedback generation model.
- p. 2 ✓ “The strategy recommendation algorithm operates through a reinforcement learning framework (with 93.5% coverage of scenarios), dynamically generating teaching intervention strategies tailored to learners’ profiles.” — Scenario coverage of the strategy recommendation algorithm.
- p. 2 ✓ “Through regular expression cleaning and SimHash-based deduplication/noising (with a duplicate filtering rate ≥96.8%), a standardized raw corpus was established.” — Duplicate filtering rate in corpus construction.
- p. 2 ✓ “A quarterly update system was implemented, incorporating new job data ( ≥50,000 entries per quarter), maintaining the corpus’s industry relevance through incremental pre-training (accuracy verification: ≥92.1% recognition of new job phrases).” — Volume of quarterly update job data and accuracy of new phrase recognition.
- p. 3 ✓ “Their error rate in terminology reached 78% before intervention, [ 5] showing significant **-level deviation from the benchmark, which improved to 22% post-intervention.” — Reduction in terminology error rate for technical trainees.
- p. 3 ✓ “Cultural errors initially stood at 30%, significantly higher than the benchmark by 5% (p<0.05), but dropped to 10% post-intervention, eliminating the gap.” — Reduction in cultural error rate post-intervention.
- p. 3 ✓ “The effectiveness probability (conditional probability) of each strategy for error type e is determined through a logistic regression model trained on historical teaching data (3,842 20” — Training data details for the logistic regression model.
- p. 4 ✓ “The weight coefficients 𝛼 = 0.7 (error adaptation priority) and 𝛽 = 0.3 (preference adaptation weight) were optimized through grid search (cross-validation accuracy reached 89.3%).” — Weight coefficient values and cross-validation accuracy.
- p. 4 ✓ “Experimental Group (n=126; pre-test writing score: M =62.3±8.7; Self-Efficacy Scale score: M =3.2±0.6); Control Group (n =118; pre-test writing score: M =61.9±9.1; Self-Efficacy Scale score: M =3.1±0.5).” — Baseline sample sizes, pre-test writing scores, and self-efficacy scores.
- p. 4 ✓ “The independent sample t-test showed that there was no significant difference between the groups in the pre-test writing performance (p=0.78) and self-efficacy (p =0.42) (p<0.05), [ 8] which ensured the baseline comparability.” — P-values proving baseline comparability between experimental and control groups.
- p. 4 ✓ “Experimental Group: Post-test scores increased by 37.2% compared to pre-test (pre-test mean=52.6±7.8 vs post-test mean =72.2±6.1), significantly outperforming the control group’s improvement of +12.5% (pre-test mean=51.9±8.2 vs post-test mean =58.4±7.5).” — Pre-test and post-test scores comparison for experimental and control groups.
- p. 4 ✓ “The experimental group demonstrated a 2.8-fold increase in professional term usage compared to the pre-test (M =3.2 terms per text vs. post-test M=12.1 terms per text), significantly surpassing the control group’s 0.7-fold increase (pre-test M =3.1 vs. post-test M =5.3).” — Increase in professional term usage across groups.
- p. 5 ✓ “/professional layer stratégical layer) VocWriteBench platform (including pre-annotated grammar errors and automatic term matching scoring), the experimental group reduced individual correction time from 12.5 minutes in the control group to 4.0 minutes, achieving a 68% time-saving” — Reduction in individual correction time due to automated preprocessing.
- p. 5 ✓ “At the foundational layer, grammar correction demonstrated higher acceptance rates (82.5%) due to its inherent necessity for writing quality and ease of manual verification.” — Acceptance rate of grammar correction strategy.
- p. 5 ✓ “Comparative experiments (using a test set of 2,000 professional writing errors with the same distribution as Grammarly’s test set) demonstrated that our model achieved an F1 score of 0.926 in scenarios like professional term correction (e.g., [ 10] misuse of stakeholder alignment) and format compliance verification, significantly outperforming Grammarly’s 0.812 (t=7.34, p<0.001).” — F1 score performance of the proposed model versus Grammarly.
- p. 5 ✓ “Through Spark stream processing engine (Section 3.1), real-time capture of process characteristics like “revision hesitation duration” and “error clustering patterns” enabled early warnings for writing bottlenecks (e.g., stagnation caused by term deficiency), reducing grammatical error rates from 52% to 20%.” — Grammatical error rate reduction due to real-time process data tracking.
- p. 5 ✓ “Post-experiment analysis shows students’ professional terminology usage increased by 2.8 times (5.2 sessions), while format compliance rose from 64% to 89%.” — Improvements in professional terminology usage and format compliance.
- p. 6 ✓ “By integrating Spark stream processing (real-time process data analysis), intelligent feedback generation (multi-strategy collaborative model), and reinforcement learning recommendation algorithms, it reduces teachers’ grading time by 68% (from 12.5 minutes per essay to 4.0 minutes, 5.2 sessions) while boosting manual decision-making efficiency for error-strategy matching by 72% (from 12 minutes per essay to 3.4 minutes per essay).” — Reductions in teachers' grading time and efficiency increases in manual decision-making.
- p. 6 ✓ “Learners demonstrate significant progress in core dimensions: grammatical error density decreases by 37.2%; industry term usage increases 2.8 times; self-efficacy scale scores rise from 3.2 to 3.8 (+19.4%, p<0.05), validating the practical value of the “process-capability dual-track optimization” model (6.2 session).” — Overall learner progress across grammatical error density, term usage, and self-efficacy.

## c. The estimates mapped to the estimands

### E1 — In 16-week RCT of vocational English writing platform, Experimental Group versus Control Group on Writing accuracy score, at post-test

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_E1 | main | text | Independent samples t-test | 118 | 58.4 | 7.5 | 126 | 72.2 | 6.1 | 244 | 1.23 | 1.23 | standardized_difference | SDs |  |  |  | <0.001 |  |  | p. 4 ✓ “Independent samples t-tests demonstrated highly significant inter-group differences (p<0.001, Cohen’s d=1.23, large effect size)” |  |

*Why est_E1 is the main estimate:* Main result for writing accuracy

### E2 — In 16-week RCT of vocational English writing platform, Experimental Group versus Experimental Group pre-intervention on Writing accuracy score, at post-test

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_E2 | main | text | Unadjusted difference |  | 52.6 | 7.8 |  | 72.2 | 6.1 | 126 | 37.2 | 37.2 | percent_change | percent |  |  |  |  |  |  | p. 4 ✓ “Experimental Group: Post-test scores increased by 37.2% compared to pre-test (pre-test mean=52.6±7.8 vs post-test mean =72.2±6.1)” |  |

*Why est_E2 is the main estimate:* Main pre-post comparison for experimental group accuracy

### E3 — In 16-week RCT of vocational English writing platform, Control Group versus Control Group pre-intervention on Writing accuracy score, at post-test

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_E3 | main | text | Unadjusted difference |  | 51.9 | 8.2 |  | 58.4 | 7.5 | 118 | +12.5 | 12.5 | percent_change | percent |  |  |  |  |  |  | p. 4 ✓ “significantly outperforming the control group’s improvement of +12.5% (pre-test mean=51.9±8.2 vs post-test mean =58.4±7.5)” |  |

*Why est_E3 is the main estimate:* Main pre-post comparison for control group accuracy

### E4 — In 16-week RCT of vocational English writing platform, Experimental Group versus Control Group on Professional term usage, at post-test

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_E4 | main | text | Inter-group difference test | 118 | 5.3 |  | 126 | 12.1 |  | 244 | 0.97 | 0.97 | standardized_difference | SDs |  |  | 0.003 | 0.003 |  |  | p. 4 ✓ “This highly significant inter-group difference (p =0.003, Cohen’s d =0.97, large effect size) validates the effectiveness” |  |

*Why est_E4 is the main estimate:* Main result for professional term usage

### E5 — In 16-week RCT of vocational English writing platform, Experimental Group versus Experimental Group pre-intervention on Professional term usage, at post-test

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_E5 | main | text | Unadjusted difference |  | 3.2 |  |  | 12.1 |  | 126 | 2.8 | 2.8 | ratio | fold increase |  |  |  |  |  |  | p. 4 ✓ “The experimental group demonstrated a 2.8-fold increase in professional term usage compared to the pre-test (M =3.2 terms per text vs. post-test M=12.1 terms per text)” |  |

*Why est_E5 is the main estimate:* Pre-post change for experimental group term usage

### E6 — In 16-week RCT of vocational English writing platform, Control Group versus Control Group pre-intervention on Professional term usage, at post-test

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_E6 | main | text | Unadjusted difference |  | 3.1 |  |  | 5.3 |  | 118 | 0.7 | 0.7 | ratio | fold increase |  |  |  |  |  |  | p. 4 ✓ “significantly surpassing the control group’s 0.7-fold increase (pre-test M =3.1 vs. post-test M =5.3).” |  |

*Why est_E6 is the main estimate:* Pre-post change for control group term usage

### E7 — In 16-week RCT of vocational English writing platform, Experimental Group versus Control Group on Teacher correction time

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_E7 | main | text | Unadjusted difference |  | 12.5 |  |  | 4.0 |  |  | 68 | 68 | percent_change | percent |  |  |  |  |  |  | p. 5 ✓ “the experimental group reduced individual correction time from 12.5 minutes in the control group to 4.0 minutes, achieving a 68% time-saving” |  |

*Why est_E7 is the main estimate:* Main result for teacher correction time

### E8 — In 16-week RCT of vocational English writing platform, Experimental Group versus Control Group on Strategy adoption rate

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_E8 | main | text | A/B test | 118 |  |  | 126 |  |  | 244 | 53 | 53 | percent_change | percent |  |  |  |  |  |  | p. 5 ✓ “demonstrated a 53% increase in overall adoption rate of algorithmic recommendation strategies” |  |

*Why est_E8 is the main estimate:* Main result for overall adoption rate

### E9 — In 16-week RCT of vocational English writing platform, Experimental Group versus Control Group on Strategy adoption rate, for basic layer

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_E9 | main | text | Unadjusted difference |  |  |  |  | 82.5 |  |  | +7.2 | 7.2 | percent_change | percent |  |  |  |  |  |  | p. 5 ✓ “The algorithm’s efficiency enhancement only achieved marginal improvement (+7.2%).” |  |

*Why est_E9 is the main estimate:* Subgroup result for basic layer adoption

### E10 — In 16-week RCT of vocational English writing platform, Experimental Group versus Control Group on Strategy adoption rate, for professional layer

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_E10 | main | text | Unadjusted difference |  |  |  |  |  |  |  | 26.2 | 26.2 | percent_change | percent |  |  |  |  |  |  | p. 5 ✓ “boosting adoption rates by 26.2%.” |  |

*Why est_E10 is the main estimate:* Subgroup result for professional layer adoption

### E11 — In 16-week RCT of vocational English writing platform, Experimental Group versus Control Group on Strategy adoption rate, for strategy layer

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_E11 | main | text | Unadjusted difference |  |  |  |  |  |  |  | 25.3 | 25.3 | percent_change | percent |  |  |  |  |  |  | p. 5 ✓ “activating an additional 25.3% adoption rate growth.” |  |

*Why est_E11 is the main estimate:* Subgroup result for strategy layer adoption

### E12 — In 16-week RCT of vocational English writing platform, Experimental Group versus Experimental Group pre-intervention on Grammar error rate, at post-intervention

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_E12 | main | text | Unadjusted difference |  | 52 |  |  | 20 |  |  | 32 | 32 | mean_difference | percentage points |  |  |  |  |  |  | p. 3 ✓ “Grammar error rate decreased from 52% to 20% (32 percentage points improvement)” |  |

*Why est_E12 is the main estimate:* Main pre-post comparison for grammar error rate

### E13 — In 16-week RCT of vocational English writing platform, Experimental Group versus Experimental Group pre-intervention on Vocabulary misuse rate, at post-intervention

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_E13 | main | text | Unadjusted difference |  | 42 |  |  | 15 |  |  | 27 | 27 | mean_difference | percentage points |  |  |  |  |  |  | p. 3 ✓ “Vocabulary misuse rate reduced from 42% to 15% (27 percentage points improvement)” |  |

*Why est_E13 is the main estimate:* Main pre-post comparison for vocabulary misuse rate

### E14 — In 16-week RCT of vocational English writing platform, Experimental Group versus Experimental Group pre-intervention on Industry-specific terminology error rate, at post-intervention

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_E14 | main | text | Unadjusted difference |  | 78 |  |  | 22 |  |  | 56 | 56 | mean_difference | percentage points |  |  |  |  |  |  | p. 3 ✓ “Industry-specific terminology error rate decreased from 78% to 22% (56 percentage points improvement)” |  |

*Why est_E14 is the main estimate:* Main pre-post comparison for terminology error rate

### E15 — In 16-week RCT of vocational English writing platform, Experimental Group versus Experimental Group pre-intervention on Logical coherence error rate, at post-intervention

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_E15 | main | text | Unadjusted difference |  | 39 |  |  | 14 |  |  | 25 | 25 | mean_difference | percentage points |  |  |  |  |  |  | p. 3 ✓ “Logical coherence error rate decreased from 39% to 14% (25 percentage points improvement)” |  |

*Why est_E15 is the main estimate:* Main pre-post comparison for logical coherence error rate

### E16 — In 16-week RCT of vocational English writing platform, Experimental Group versus Experimental Group pre-intervention on Format compliance error rate, at post-intervention

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_E16 | main | text | Unadjusted difference |  | 64 |  |  | 28 |  |  | 36 | 36 | mean_difference | percentage points |  |  |  |  |  |  | p. 3 ✓ “Format compliance error rate decreased from 64% to 28% (36 percentage points improvement)” |  |

*Why est_E16 is the main estimate:* Main pre-post comparison for format compliance error rate

### E17 — In 16-week RCT of vocational English writing platform, Experimental Group versus Experimental Group pre-intervention on Cross-cultural expression error rate, at post-intervention

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_E17 | main | text | Unadjusted difference |  | 30 |  |  | 10 |  |  | 20 | 20 | mean_difference | percentage points |  |  |  |  |  |  | p. 3 ✓ “Cross-cultural expression error rate decreased from 30% to 10% (20 percentage points improvement)” |  |

*Why est_E17 is the main estimate:* Main pre-post comparison for cross-cultural expression error rate

### E18 — In 16-week RCT of vocational English writing platform, Experimental Group pre-intervention versus Professional competency benchmarks on Industry-specific terminology error rate, for Technical trainees, at pre-intervention

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_E18 | main | text | Unadjusted difference |  |  |  | 78 | 78 |  |  |  |  |  |  |  |  |  | ** |  |  | p. 3 ✓ “Their error rate in terminology reached 78% before intervention, [ 5] showing significant **-level deviation from the benchmark” |  |

*Why est_E18 is the main estimate:* Pre-intervention term error rate for technical trainees vs benchmark

### E19 — In 16-week RCT of vocational English writing platform, Experimental Group versus Professional competency benchmarks on Industry-specific terminology error rate, for Technical trainees, at post-intervention

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_E19 | main | text | Unadjusted difference |  |  |  | 22 | 22 |  |  |  |  |  |  |  |  |  |  |  |  | p. 3 ✓ “which improved to 22% post-intervention.” |  |

*Why est_E19 is the main estimate:* Post-intervention term error rate for technical trainees vs benchmark

### E20 — In 16-week RCT of vocational English writing platform, Experimental Group versus Experimental Group pre-intervention on Industry-specific terminology error rate, for Technical trainees, at post-intervention

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_E20 | main | text | Unadjusted difference |  | 78 |  |  | 22 |  |  |  |  |  |  |  |  |  |  |  |  | p. 3 ✓ “Their error rate in terminology reached 78% before intervention, [ 5] showing significant **-level deviation from the benchmark, which improved to 22% post-intervention.” |  |

*Why est_E20 is the main estimate:* Pre-post comparison for technical trainees term error rate

### E21 — In 16-week RCT of vocational English writing platform, Experimental Group pre-intervention versus Professional competency benchmarks on Cross-cultural expression error rate, for Liberal arts trainees, at pre-intervention

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_E21 | main | text | Unadjusted difference |  | 25 |  |  | 30 |  |  | 5 | 5 | mean_difference | percent |  |  |  | <0.05 |  |  | p. 3 ✓ “Cultural errors initially stood at 30%, significantly higher than the benchmark by 5% (p<0.05)” |  |

*Why est_E21 is the main estimate:* Pre-intervention cultural error rate for liberal arts vs benchmark

### E22 — In 16-week RCT of vocational English writing platform, Experimental Group versus Professional competency benchmarks on Cross-cultural expression error rate, for Liberal arts trainees, at post-intervention

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_E22 | main | text | Unadjusted difference |  |  |  | 10 | 10 |  |  |  |  |  |  |  |  |  |  |  |  | p. 3 ✓ “but dropped to 10% post-intervention, eliminating the gap.” |  |

*Why est_E22 is the main estimate:* Post-intervention cultural error rate for liberal arts vs benchmark

### E23 — In 16-week RCT of vocational English writing platform, Experimental Group versus Experimental Group pre-intervention on Cross-cultural expression error rate, for Liberal arts trainees, at post-intervention

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_E23 | main | text | Unadjusted difference |  | 30 |  |  | 10 |  |  |  |  |  |  |  |  |  |  |  |  | p. 3 ✓ “Cultural errors initially stood at 30%, significantly higher than the benchmark by 5% (p<0.05), but dropped to 10% post-intervention” |  |

*Why est_E23 is the main estimate:* Pre-post comparison for liberal arts cultural error rate

### E24 — In 16-week RCT of vocational English writing platform, Experimental Group versus Experimental Group pre-intervention on Confidence level errors in revision hesitation, at post-intervention

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_E24 | main | text | Unadjusted difference |  |  |  |  |  |  |  | 35 | 35 | percent_change | percent |  |  |  |  |  |  | p. 3 ✓ “Confidence level errors in revision hesitation were reduced by 35% post-intervention” |  |

*Why est_E24 is the main estimate:* Main pre-post comparison for confidence level errors

### E25 — In 16-week RCT of vocational English writing platform, Experimental Group versus Control Group on Manual decision-making efficiency for error-strategy matching

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_E25 | main | text | Unadjusted difference |  | 12.0 |  |  | 3.4 |  |  | 72 | 72.0 | percent_change | percent |  |  |  |  |  |  | p. 6 ✓ “boosting manual decision-making efficiency for error-strategy matching by 72% (from 12 minutes per essay to 3.4 minutes per essay).” |  |

*Why est_E25 is the main estimate:* Main result for decision-making efficiency

### E26 — In 16-week RCT of vocational English writing platform, Experimental Group versus Control Group on Overall teaching efficiency

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_E26 | main | text | Composite metric difference |  |  |  |  |  |  |  | 41.8 | 41.8 | percent_change | percent |  |  |  |  |  |  | p. 6 ✓ “overall teaching efficiency improves by 41.8%” |  |

*Why est_E26 is the main estimate:* Main result for overall teaching efficiency

### E27 — In 16-week RCT of vocational English writing platform, Experimental Group versus Experimental Group pre-intervention on Self-efficacy score, at post-intervention

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_E27 | main | text | Unadjusted difference |  | 3.2 |  |  | 3.8 |  |  | +19.4 | 19.4 | percent_change | percent |  |  |  | <0.05 |  |  | p. 6 ✓ “self-efficacy scale scores rise from 3.2 to 3.8 (+19.4%, p<0.05)” |  |

*Why est_E27 is the main estimate:* Main pre-post comparison for self-efficacy

### E28 — In AI feedback generation model evaluation, ProWritingBERT versus Grammarly on F1 score

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_E28 | main | text | Comparative experiment |  | 0.812 |  |  | 0.926 |  | 2000 |  |  | mean_difference |  |  |  |  | <0.001 | t=7.34 |  | p. 5 ✓ “our model achieved an F1 score of 0.926 in scenarios like professional term correction (e.g., [ 10] misuse of stakeholder alignment) and format compliance verification, significantly outperforming Grammarly’s 0.812 (t=7.34, p<0.001).” |  |

*Why est_E28 is the main estimate:* Main model evaluation result

### Effect estimates in the exhibits that belong to no estimand

- text, Page 5: Pre-post change in format compliance for Experimental Group
- text, Page 6: Pre-post change in grammatical error density for Experimental Group

## d. Study, task and arm variables

| field | value |
|---|---|
| scale | "micro" (p. 4 ✓) |
| research_design | "field_rct" (p. 4 ✓) |
| identification_strategy | "random_assignment" (p. 4 ✓) |
| experimental_design | "across_person" (p. 4 ✓) |
| unit_of_analysis | "individual" (p. 4 ✓) |
| data_source | ["experimental_data"] (p. 4 ✓) |
| period_start_year | 2023 (p. 4 ✓) |
| period_start_month | 9 |
| period_end_year | 2024 (p. 4 ✓) |
| period_end_month | 1 |
| sample_size | 244 (p. 4 ✓) |
| preregistered | "not_stated" |
| incentivized | "not_stated" |
| focus_topic | "productivity" (p. 6 ✓) |
| focus_topic_secondary | ["other"] [proposed: learning outcomes] (p. 6 ✓) |
| focus_dimension | ["supply"] (p. 6 ✓) |
| study_notes | "The paper includes a main 16-week RCT on students and a secondary benchmarking study against Grammarly on a dataset." |

### Task T1

| field | value |
|---|---|
| task_id | "T1" |
| task_name | "Professional English writing and feedback" |
| task_label | "writing" (p. 4 ✓) |
| soc_major_group | "not_applicable" (p. 4 ✓) |
| task_structure | "open_ended" (p. 4 ✓) |
| task_embodiment | "remote" (p. 4 ✓) |
| task_notes | "Students wrote the essays while teachers corrected them. The platform provided automated correction to help teachers speed up grading and provided feedback to students." |

**Arm C**

| field | value |
|---|---|
| arm_id | "C" |
| arm_label | "Control Group" |
| is_baseline | true |
| control_type | "no_ai_concurrent" (p. 4 ✓) |
| sample_population | "third-year Business English majors" (p. 4 ✓) |
| sample_population_type | "students" (p. 4 ✓) |
| sample_expertise | "intermediate" (p. 4 ✓) |
| sample_representativeness | "non_representative_sample" (p. 4 ✓) |
| countries | ["China"] (p. 1 ✓) |
| n_arm | 118 (p. 4 ✓) |
| arm_description | "Traditional manual correction mode without technical support" (p. 4 ✓) |
| arm_notes | "Concurrent control group without AI." |
| ai_model | null |
| ai_role | "none" |
| is_agentic | null |
| ai_measure | null |

**Arm C2**

| field | value |
|---|---|
| arm_id | "C2" |
| arm_label | "Experimental Group pre-intervention" |
| is_baseline | true |
| control_type | "no_ai_prior" (p. 4 ✓) |
| sample_population | "third-year Business English majors" (p. 4 ✓) |
| sample_population_type | "students" (p. 4 ✓) |
| sample_expertise | "intermediate" (p. 4 ✓) |
| sample_representativeness | "non_representative_sample" (p. 4 ✓) |
| countries | ["China"] (p. 1 ✓) |
| n_arm | 126 (p. 4 ✓) |
| arm_description | "Before using the VocWriteBench platform" (p. 4 ✓) |
| arm_notes | null |
| ai_model | null |
| ai_role | "none" |
| is_agentic | null |
| ai_measure | null |

**Arm C3**

| field | value |
|---|---|
| arm_id | "C3" |
| arm_label | "Control Group pre-intervention" |
| is_baseline | true |
| control_type | "no_ai_prior" (p. 4 ✓) |
| sample_population | "third-year Business English majors" (p. 4 ✓) |
| sample_population_type | "students" (p. 4 ✓) |
| sample_expertise | "intermediate" (p. 4 ✓) |
| sample_representativeness | "non_representative_sample" (p. 4 ✓) |
| countries | ["China"] (p. 1 ✓) |
| n_arm | 118 (p. 4 ✓) |
| arm_description | "Before the 16-week traditional instruction period" (p. 4 ✓) |
| arm_notes | null |
| ai_model | null |
| ai_role | "none" |
| is_agentic | null |
| ai_measure | null |

**Arm C4**

| field | value |
|---|---|
| arm_id | "C4" |
| arm_label | "Professional competency benchmarks" |
| is_baseline | true |
| control_type | "external_norm" (p. 3 ✓) |
| sample_population | "“ideal candidate” profiles" (p. 3 ✓) |
| sample_population_type | "other" [proposed: candidate profiles] (p. 3 ✓) |
| sample_expertise | "not_applicable" (p. 3 ✓) |
| sample_representativeness | "non_representative_sample" (p. 3 ✓) |
| countries | ["online, unspecified"] (p. 3 ✓) |
| n_arm | 2000 (p. 3 ✓) |
| arm_description | "Ideal candidate profiles annotated by corporate recruiters" (p. 3 ✓) |
| arm_notes | null |
| ai_model | null |
| ai_role | "none" |
| is_agentic | null |
| ai_measure | null |

**Arm T1**

| field | value |
|---|---|
| arm_id | "T1" |
| arm_label | "Experimental Group" |
| is_baseline | false |
| control_type | null (p. 4 ✓) |
| sample_population | "third-year Business English majors" (p. 4 ✓) |
| sample_population_type | "students" (p. 4 ✓) |
| sample_expertise | "intermediate" (p. 4 ✓) |
| sample_representativeness | "non_representative_sample" (p. 4 ✓) |
| countries | ["China"] (p. 1 ✓) |
| n_arm | 126 (p. 4 ✓) |
| arm_description | "VocWriteBench platform (intelligent feedback generation, strategy recommendation algorithm, and 9-dimensional competency digital profile)" (p. 4 ✓) |
| arm_notes | null |
| ai_model | "VocWriteBench platform" (p. 4 ✓) |
| ai_role | "ai_review" (p. 4 ✓) |
| is_agentic | false (p. 4 ✓) |
| ai_measure | "experimental_access" (p. 4 ✓) |

### Task T2

| field | value |
|---|---|
| task_id | "T2" |
| task_name | "Professional writing error correction evaluation" |
| task_label | "editing_feedback" (p. 5 ✓) |
| soc_major_group | "not_applicable" (p. 5 ✓) |
| task_structure | "closed" (p. 5 ✓) |
| task_embodiment | "remote" (p. 5 ✓) |
| task_notes | "This task is an automated benchmarking evaluation rather than human participant task." |

**Arm C5**

| field | value |
|---|---|
| arm_id | "C5" |
| arm_label | "Grammarly" |
| is_baseline | true |
| control_type | "other_ai" (p. 5 ✓) |
| sample_population | "test set of 2,000 professional writing errors" (p. 5 ✓) |
| sample_population_type | "other" [proposed: text dataset] (p. 5 ✓) |
| sample_expertise | "not_applicable" (p. 5 ✓) |
| sample_representativeness | "non_representative_sample" (p. 5 ✓) |
| countries | ["online, unspecified"] (p. 5 ✓) |
| n_arm | 2000 (p. 5 ✓) |
| arm_description | "Grammarly system" (p. 5 ✓) |
| arm_notes | "Reference AI system" |
| ai_model | "Grammarly" (p. 5 ✓) |
| ai_role | "ai_alone" (p. 5 ✓) |
| is_agentic | false (p. 5 ✓) |
| ai_measure | "experimental_access" (p. 5 ✓) |

**Arm T2**

| field | value |
|---|---|
| arm_id | "T2" |
| arm_label | "ProWritingBERT" |
| is_baseline | false |
| control_type | null (p. 5 ✓) |
| sample_population | "test set of 2,000 professional writing errors" (p. 5 ✓) |
| sample_population_type | "other" [proposed: text dataset] (p. 5 ✓) |
| sample_expertise | "not_applicable" (p. 5 ✓) |
| sample_representativeness | "non_representative_sample" (p. 5 ✓) |
| countries | ["online, unspecified"] (p. 5 ✓) |
| n_arm | 2000 (p. 5 ✓) |
| arm_description | "Domain-tuned BERT model integrated with GrammarBERT’s syntax correction module" (p. 5 ✓) |
| arm_notes | null |
| ai_model | "ProWritingBERT" (p. 5 ✓) |
| ai_role | "ai_alone" (p. 5 ✓) |
| is_agentic | false (p. 5 ✓) |
| ai_measure | "experimental_access" (p. 5 ✓) |

## The assembled record and its checks

2 task(s), 7 arm(s), 56 result row(s) (28 reference-arm rows, 56 marked main). Quotes found: 180/180.

### Result rows

| task | arm | vs | measure | subgroup | horizon | role | main | n | mean | sd | effect | se | p | source |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| T1 | C |  | Writing accuracy score | full sample | post-test | reference | ✓ | 118 | 58.4 | 7.5 |  |  |  | text |
| T1 | T1 | C | Writing accuracy score | full sample | post-test | main | ✓ | 126 | 72.2 | 6.1 | 1.23 |  | <0.001 | text |
| T1 | C2 |  | Writing accuracy score | full sample | post-test | reference | ✓ |  | 52.6 | 7.8 |  |  |  | text |
| T1 | T1 | C2 | Writing accuracy score | full sample | post-test | main | ✓ |  | 72.2 | 6.1 | 37.2 |  |  | text |
| T1 | C3 |  | Writing accuracy score | full sample | post-test | reference | ✓ |  | 51.9 | 8.2 |  |  |  | text |
| T1 | C | C3 | Writing accuracy score | full sample | post-test | main | ✓ |  | 58.4 | 7.5 | +12.5 |  |  | text |
| T1 | C |  | Professional term usage | full sample | post-test | reference | ✓ | 118 | 5.3 |  |  |  |  | text |
| T1 | T1 | C | Professional term usage | full sample | post-test | main | ✓ | 126 | 12.1 |  | 0.97 |  | 0.003 | text |
| T1 | C2 |  | Professional term usage | full sample | post-test | reference | ✓ |  | 3.2 |  |  |  |  | text |
| T1 | T1 | C2 | Professional term usage | full sample | post-test | main | ✓ |  | 12.1 |  | 2.8 |  |  | text |
| T1 | C3 |  | Professional term usage | full sample | post-test | reference | ✓ |  | 3.1 |  |  |  |  | text |
| T1 | C | C3 | Professional term usage | full sample | post-test | main | ✓ |  | 5.3 |  | 0.7 |  |  | text |
| T1 | C |  | Teacher correction time | full sample |  | reference | ✓ |  | 12.5 |  |  |  |  | text |
| T1 | T1 | C | Teacher correction time | full sample |  | main | ✓ |  | 4.0 |  | 68 |  |  | text |
| T1 | C |  | Strategy adoption rate | full sample |  | reference | ✓ | 118 |  |  |  |  |  | text |
| T1 | T1 | C | Strategy adoption rate | full sample |  | main | ✓ | 126 |  |  | 53 |  |  | text |
| T1 | C |  | Strategy adoption rate | basic layer |  | reference | ✓ |  |  |  |  |  |  | text |
| T1 | T1 | C | Strategy adoption rate | basic layer |  | main | ✓ |  | 82.5 |  | +7.2 |  |  | text |
| T1 | C |  | Strategy adoption rate | professional layer |  | reference | ✓ |  |  |  |  |  |  | text |
| T1 | T1 | C | Strategy adoption rate | professional layer |  | main | ✓ |  |  |  | 26.2 |  |  | text |
| T1 | C |  | Strategy adoption rate | strategy layer |  | reference | ✓ |  |  |  |  |  |  | text |
| T1 | T1 | C | Strategy adoption rate | strategy layer |  | main | ✓ |  |  |  | 25.3 |  |  | text |
| T1 | C2 |  | Grammar error rate | full sample | post-intervention | reference | ✓ |  | 52 |  |  |  |  | text |
| T1 | T1 | C2 | Grammar error rate | full sample | post-intervention | main | ✓ |  | 20 |  | 32 |  |  | text |
| T1 | C2 |  | Vocabulary misuse rate | full sample | post-intervention | reference | ✓ |  | 42 |  |  |  |  | text |
| T1 | T1 | C2 | Vocabulary misuse rate | full sample | post-intervention | main | ✓ |  | 15 |  | 27 |  |  | text |
| T1 | C2 |  | Industry-specific terminology error rate | full sample | post-intervention | reference | ✓ |  | 78 |  |  |  |  | text |
| T1 | T1 | C2 | Industry-specific terminology error rate | full sample | post-intervention | main | ✓ |  | 22 |  | 56 |  |  | text |
| T1 | C2 |  | Logical coherence error rate | full sample | post-intervention | reference | ✓ |  | 39 |  |  |  |  | text |
| T1 | T1 | C2 | Logical coherence error rate | full sample | post-intervention | main | ✓ |  | 14 |  | 25 |  |  | text |
| T1 | C2 |  | Format compliance error rate | full sample | post-intervention | reference | ✓ |  | 64 |  |  |  |  | text |
| T1 | T1 | C2 | Format compliance error rate | full sample | post-intervention | main | ✓ |  | 28 |  | 36 |  |  | text |
| T1 | C2 |  | Cross-cultural expression error rate | full sample | post-intervention | reference | ✓ |  | 30 |  |  |  |  | text |
| T1 | T1 | C2 | Cross-cultural expression error rate | full sample | post-intervention | main | ✓ |  | 10 |  | 20 |  |  | text |
| T1 | C4 |  | Industry-specific terminology error rate | Technical trainees | pre-intervention | reference | ✓ |  |  |  |  |  |  | text |
| T1 | C2 | C4 | Industry-specific terminology error rate | Technical trainees | pre-intervention | main | ✓ | 78 | 78 |  |  |  | ** | text |
| T1 | C4 |  | Industry-specific terminology error rate | Technical trainees | post-intervention | reference | ✓ |  |  |  |  |  |  | text |
| T1 | T1 | C4 | Industry-specific terminology error rate | Technical trainees | post-intervention | main | ✓ | 22 | 22 |  |  |  |  | text |
| T1 | C2 |  | Industry-specific terminology error rate | Technical trainees | post-intervention | reference | ✓ |  | 78 |  |  |  |  | text |
| T1 | T1 | C2 | Industry-specific terminology error rate | Technical trainees | post-intervention | main | ✓ |  | 22 |  |  |  |  | text |
| T1 | C4 |  | Cross-cultural expression error rate | Liberal arts trainees | pre-intervention | reference | ✓ |  | 25 |  |  |  |  | text |
| T1 | C2 | C4 | Cross-cultural expression error rate | Liberal arts trainees | pre-intervention | main | ✓ |  | 30 |  | 5 |  | <0.05 | text |
| T1 | C4 |  | Cross-cultural expression error rate | Liberal arts trainees | post-intervention | reference | ✓ |  |  |  |  |  |  | text |
| T1 | T1 | C4 | Cross-cultural expression error rate | Liberal arts trainees | post-intervention | main | ✓ | 10 | 10 |  |  |  |  | text |
| T1 | C2 |  | Cross-cultural expression error rate | Liberal arts trainees | post-intervention | reference | ✓ |  | 30 |  |  |  |  | text |
| T1 | T1 | C2 | Cross-cultural expression error rate | Liberal arts trainees | post-intervention | main | ✓ |  | 10 |  |  |  |  | text |
| T1 | C2 |  | Confidence level errors in revision hesitation | full sample | post-intervention | reference | ✓ |  |  |  |  |  |  | text |
| T1 | T1 | C2 | Confidence level errors in revision hesitation | full sample | post-intervention | main | ✓ |  |  |  | 35 |  |  | text |
| T1 | C |  | Manual decision-making efficiency for error-strategy matching | full sample |  | reference | ✓ |  | 12.0 |  |  |  |  | text |
| T1 | T1 | C | Manual decision-making efficiency for error-strategy matching | full sample |  | main | ✓ |  | 3.4 |  | 72 |  |  | text |
| T1 | C |  | Overall teaching efficiency | full sample |  | reference | ✓ |  |  |  |  |  |  | text |
| T1 | T1 | C | Overall teaching efficiency | full sample |  | main | ✓ |  |  |  | 41.8 |  |  | text |
| T1 | C2 |  | Self-efficacy score | full sample | post-intervention | reference | ✓ |  | 3.2 |  |  |  |  | text |
| T1 | T1 | C2 | Self-efficacy score | full sample | post-intervention | main | ✓ |  | 3.8 |  | +19.4 |  | <0.05 | text |
| T2 | C5 |  | F1 score | full sample |  | reference | ✓ |  | 0.812 |  |  |  |  | text |
| T2 | T2 | C5 | F1 score | full sample |  | main | ✓ |  | 0.926 |  |  |  | <0.001 | text |

### Checks: 18 failing, 52 warnings

- **fail** `tasks[0].results[0].stats:mean` number_not_in_quote: mean = 58.4 does not appear in its quote
- **fail** `tasks[0].results[0].stats:sd` number_not_in_quote: sd = 7.5 does not appear in its quote
- **fail** `tasks[0].results[1].stats:mean` number_not_in_quote: mean = 72.2 does not appear in its quote
- **fail** `tasks[0].results[1].stats:sd` number_not_in_quote: sd = 6.1 does not appear in its quote
- **fail** `tasks[0].results[6].stats:mean` number_not_in_quote: mean = 5.3 does not appear in its quote
- **fail** `tasks[0].results[7].stats:mean` number_not_in_quote: mean = 12.1 does not appear in its quote
- **fail** `tasks[0].results[17].stats:mean` number_not_in_quote: mean = 82.5 does not appear in its quote
- **fail** `tasks[0].results[40].stats:mean` number_not_in_quote: mean = 25 does not appear in its quote
- **fail** `tasks[0].arms` n_arm_exceeds_sample: sum of n_arm 2488 exceeds sample_size 244
- **fail** `tasks[0].results[23]` sign_disagrees: effect_value 32 has the opposite sign of mean difference -32
- **fail** `tasks[0].results[25]` sign_disagrees: effect_value 27 has the opposite sign of mean difference -27
- **fail** `tasks[0].results[27]` sign_disagrees: effect_value 56 has the opposite sign of mean difference -56
- **fail** `tasks[0].results[29]` sign_disagrees: effect_value 25 has the opposite sign of mean difference -25
- **fail** `tasks[0].results[31]` sign_disagrees: effect_value 36 has the opposite sign of mean difference -36
- **fail** `tasks[0].results[33]` sign_disagrees: effect_value 20 has the opposite sign of mean difference -20
- **fail** `tasks[1].arms` n_arm_exceeds_sample: sum of n_arm 4000 exceeds sample_size 244
- **fail** `tasks[1].arms[0].ai_role` not_in_options: 'ai_alone' is not a category of ai_role
- **fail** `tasks[1].arms[1].ai_role` not_in_options: 'ai_alone' is not a category of ai_role
- **warn** `tasks[0].results[0].stats:n` number_on_page_not_in_quote: n = 118 is on the cited page but not in the quote
- **warn** `tasks[0].results[1].stats:n` number_on_page_not_in_quote: n = 126 is on the cited page but not in the quote
- **warn** `tasks[0].results[1].effect:n_obs` number_on_page_not_in_quote: n_obs = 244 is on the cited page but not in the quote
- **warn** `tasks[0].results[3].effect:n_obs` number_on_page_not_in_quote: n_obs = 126 is on the cited page but not in the quote
- **warn** `tasks[0].results[5].effect:n_obs` number_on_page_not_in_quote: n_obs = 118 is on the cited page but not in the quote
- **warn** `tasks[0].results[6].stats:n` number_on_page_not_in_quote: n = 118 is on the cited page but not in the quote
- **warn** `tasks[0].results[7].stats:n` number_on_page_not_in_quote: n = 126 is on the cited page but not in the quote
- **warn** `tasks[0].results[7].effect:n_obs` number_on_page_not_in_quote: n_obs = 244 is on the cited page but not in the quote
- **warn** `tasks[0].results[9].effect:n_obs` number_on_page_not_in_quote: n_obs = 126 is on the cited page but not in the quote
- **warn** `tasks[0].results[11].effect:n_obs` number_on_page_not_in_quote: n_obs = 118 is on the cited page but not in the quote
- **warn** `tasks[0].results[14].stats:n` number_on_page_not_in_quote: n = 118 is on the cited page but not in the quote
- **warn** `tasks[0].results[15].stats:n` number_on_page_not_in_quote: n = 126 is on the cited page but not in the quote
- **warn** `tasks[0].results[15].effect:n_obs` number_on_page_not_in_quote: n_obs = 244 is on the cited page but not in the quote
- **warn** `tasks[1].results[1].effect:n_obs` number_on_page_not_in_quote: n_obs = 2000 is on the cited page but not in the quote
- **info** `estimands[T1]` grid_gap: task T1: no estimand for T1 vs C on O_VOCAB_ERR
- **info** `estimands[T1]` grid_gap: task T1: no estimand for T1 vs C on O_EFFICACY
- **info** `estimands[T1]` grid_gap: task T1: no estimand for T1 vs C on O_CULTURAL_ERR
- **info** `estimands[T1]` grid_gap: task T1: no estimand for T1 vs C on O_LOGIC_ERR
- **info** `estimands[T1]` grid_gap: task T1: no estimand for T1 vs C on O_TERM_ERR
- **info** `estimands[T1]` grid_gap: task T1: no estimand for T1 vs C on O_GRAMMAR_ERR
- **info** `estimands[T1]` grid_gap: task T1: no estimand for T1 vs C on O_FORMAT_ERR
- **info** `estimands[T1]` grid_gap: task T1: no estimand for T1 vs C on O_HESITATION
- **info** `estimands[T1]` grid_gap: task T1: no estimand for T1 vs C2 on O_TIME
- **info** `estimands[T1]` grid_gap: task T1: no estimand for T1 vs C2 on O_OVERALL_EFF
- **info** `estimands[T1]` grid_gap: task T1: no estimand for T1 vs C2 on O_ADOPTION
- **info** `estimands[T1]` grid_gap: task T1: no estimand for T1 vs C2 on O_DECISION_TIME
- **info** `estimands[T1]` grid_gap: task T1: no estimand for T1 vs C3 on O_VOCAB_ERR
- **info** `estimands[T1]` grid_gap: task T1: no estimand for T1 vs C3 on O_EFFICACY
- **info** `estimands[T1]` grid_gap: task T1: no estimand for T1 vs C3 on O_TIME
- **info** `estimands[T1]` grid_gap: task T1: no estimand for T1 vs C3 on O_OVERALL_EFF
- **info** `estimands[T1]` grid_gap: task T1: no estimand for T1 vs C3 on O_ACCURACY
- **info** `estimands[T1]` grid_gap: task T1: no estimand for T1 vs C3 on O_ADOPTION
- **info** `estimands[T1]` grid_gap: task T1: no estimand for T1 vs C3 on O_CULTURAL_ERR
- **info** `estimands[T1]` grid_gap: task T1: no estimand for T1 vs C3 on O_TERMS
- **info** `estimands[T1]` grid_gap: task T1: no estimand for T1 vs C3 on O_DECISION_TIME
- **info** `estimands[T1]` grid_gap: task T1: no estimand for T1 vs C3 on O_LOGIC_ERR
- **info** `estimands[T1]` grid_gap: task T1: no estimand for T1 vs C3 on O_TERM_ERR
- **info** `estimands[T1]` grid_gap: task T1: no estimand for T1 vs C3 on O_GRAMMAR_ERR
- **info** `estimands[T1]` grid_gap: task T1: no estimand for T1 vs C3 on O_FORMAT_ERR
- **info** `estimands[T1]` grid_gap: task T1: no estimand for T1 vs C3 on O_HESITATION
- **info** `estimands[T1]` grid_gap: task T1: no estimand for T1 vs C4 on O_VOCAB_ERR
- **info** `estimands[T1]` grid_gap: task T1: no estimand for T1 vs C4 on O_EFFICACY
- **info** `estimands[T1]` grid_gap: task T1: no estimand for T1 vs C4 on O_TIME
- **info** `estimands[T1]` grid_gap: task T1: no estimand for T1 vs C4 on O_OVERALL_EFF
- **info** `estimands[T1]` grid_gap: task T1: no estimand for T1 vs C4 on O_ACCURACY
- **info** `estimands[T1]` grid_gap: task T1: no estimand for T1 vs C4 on O_ADOPTION
- **info** `estimands[T1]` grid_gap: task T1: no estimand for T1 vs C4 on O_TERMS
- **info** `estimands[T1]` grid_gap: task T1: no estimand for T1 vs C4 on O_DECISION_TIME
- **info** `estimands[T1]` grid_gap: task T1: no estimand for T1 vs C4 on O_LOGIC_ERR
- **info** `estimands[T1]` grid_gap: task T1: no estimand for T1 vs C4 on O_GRAMMAR_ERR
- **info** `estimands[T1]` grid_gap: task T1: no estimand for T1 vs C4 on O_FORMAT_ERR
- **info** `estimands[T1]` grid_gap: task T1: no estimand for T1 vs C4 on O_HESITATION
