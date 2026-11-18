# Split extraction, a trial — Optimizing Vocational English Writing Teaching with Computer-Assisted Feedback: A Big Data Platform Approach (b735897a5d58)

Four passes run 2026-11-18 00:46 with gemini-3.1-pro-preview, prompt version 810861b1ac+afbb8492d2; 57,450 input and 80,865 output tokens, about $1.09. ✓ = the quote was found on its page (✗ not found). The abstract was withheld.

## a. What the paper estimates

### Tasks

| id | name | description | sample | quote |
|---|---|---|---|---|
| T1 | Professional English writing course tasks | A 16-week intervention where university students completed professional English writing tasks with either a big data platform or traditional manual correction. | 244 third-year Business English majors from a university | p. 4 ✓ “This study adopted a randomized stratified controlled trial (RCT) to compare the intervention effects of two teaching modes.” |
| T2 | Professional writing error correction benchmark | Testing the ProWritingBERT model against Grammarly on a set of 2,000 professional writing errors. | A test set of 2,000 professional writing errors | p. 5 ✓ “Comparative experiments (using a test set of 2,000 professional writing errors with the same distribution as Grammarly’s test set) demonstrated that our model achieved an F1 score of 0.926” |

### Arms

| id | tasks | reference | control type | label | got | sample | n | n printed in | quote |
|---|---|---|---|---|---|---|---|---|---|
| C | T1 | yes | no_ai_concurrent | Control Group | traditional manual correction mode without technical support | third-year Business English majors | 118 | p. 4 ✓ “Control Group (n =118; pre-test writing score: M =61.9±9.1; Self-Efficacy Scale score: M =3.1±0.5).” | p. 4 ✓ “while the control group adopted the traditional manual correction mode without technical support.” |
| T1 | T1 |  |  | Experimental Group | self-developed VocWriteBench platform | third-year Business English majors | 126 | p. 4 ✓ “Experimental Group (n=126; pre-test writing score: M =62.3±8.7; Self-Efficacy Scale score: M =3.2±0.6);” | p. 4 ✓ “The experimental group relied on the self-developed VocWriteBench platform, which integrated core modules such as learners’ digital portrait, intelligent feedback generation, and strategy recommendation algorithm” |
| C2 | T1 | yes | no_ai_prior | Pre-intervention Experimental Group | Before the VocWriteBench intervention | third-year Business English majors | 126 | p. 4 ✓ “Experimental Group (n=126; pre-test writing score: M =62.3±8.7; Self-Efficacy Scale score: M =3.2±0.6);” | p. 3 ✓ “Through error data inversion combined with multimodal feature fusion, precise characterization of writing capabilities was achieved.” |
| C3 | T1 | yes | no_ai_prior | Pre-intervention Control Group | Before traditional manual correction mode | third-year Business English majors | 118 | p. 4 ✓ “Control Group (n =118; pre-test writing score: M =61.9±9.1; Self-Efficacy Scale score: M =3.1±0.5).” | p. 4 ✓ “Through random stratification to control confounding variables (stratification dimensions: grade level, Business English course grades), the final groupings were:” |
| C4 | T1 | yes | external_norm | Ideal candidate profiles | Professional competency benchmarks annotated by corporate recruiters | Ideal candidate profiles | 2000 | p. 3 ✓ “Using a corpus of 2,000 “ideal candidate” profiles annotated by top 500 corporate recruiters, we established professional competency benchmarks:” | p. 3 ✓ “Using a corpus of 2,000 “ideal candidate” profiles annotated by top 500 corporate recruiters, we established professional competency benchmarks:” |
| C5 | T2 | yes | other_ai | Grammarly | Grammarly | A test set of 2,000 professional writing errors | 2000 | p. 5 ✓ “using a test set of 2,000 professional writing errors with the same distribution as Grammarly’s test set” | p. 5 ✓ “significantly outperforming Grammarly’s 0.812 (t=7.34, p<0.001).” |
| T2 | T2 |  |  | ProWritingBERT | domain-tuned BERT model (ProWritingBERT) | A test set of 2,000 professional writing errors | 2000 | p. 5 ✓ “using a test set of 2,000 professional writing errors with the same distribution as Grammarly’s test set” | p. 5 ✓ “we developed a domain-tuned BERT model (ProWritingBERT).” |

### Outcomes

| id | measure | unit | better | class | kind | finding type | measured on | how measured | quote |
|---|---|---|---|---|---|---|---|---|---|
| O_accuracy | Writing accuracy | score (0-100) | up | performance | rating | productivity_quality | output | calculated using a composite metric combining grammatical error density and lexical misuse rate | p. 4 ✓ “The standardized scores for writing accuracy were calculated using a composite metric combining grammatical error density (errors per 100 words) and lexical misuse rate” |
| O_term_usage | Professional term usage | terms per text | up | performance | output_count | productivity_time (from the kind; the model said productivity_quality) | output | based on the frequency of core terms extracted from the job-related terms database | p. 4 ✓ “The usage of professional terms was quantified using a “post-intervention vs. pre-intervention” ratio, based on the frequency of core terms” |
| O_correction_efficiency | Teacher correction efficiency | minutes per essay | down | performance | duration | productivity_time | worker | average time required for teachers to complete individual writing task corrections | p. 4 ✓ “The teacher correction efficiency refers to the average time (minutes per essay) required for teachers to complete individual writing task corrections” |
| O_strategy_adoption | Overall adoption rate of algorithmic recommendation strategies | percentage | up | behaviour |  | adoption_usage | worker | logged by the system during A/B test | p. 5 ✓ “The A/B test based on the two-dimensional adaptation model... demonstrated a 53% increase in overall adoption rate of algorithmic recommendation strategies” |
| O_grammar_error | Grammar error rate | percentage | down | performance | error_count | productivity_quality | output | error data inversion combined with multimodal feature fusion | p. 3 ✓ “-Grammar error rate decreased from 52% to 20% (32 percentage points improvement)” |
| O_vocab_misuse | Vocabulary misuse rate | percentage | down | performance | error_count | productivity_quality | output | error data inversion combined with multimodal feature fusion | p. 3 ✓ “-Vocabulary misuse rate reduced from 42% to 15% (27 percentage points improvement)” |
| O_term_error | Industry-specific terminology error rate | percentage | down | performance | error_count | productivity_quality | output | error data inversion combined with multimodal feature fusion | p. 3 ✓ “-Industry-specific terminology error rate decreased from 78% to 22% (56 percentage points improvement)” |
| O_logic_error | Logical coherence error rate | percentage | down | performance | error_count | productivity_quality | output | error data inversion combined with multimodal feature fusion | p. 3 ✓ “-Logical coherence error rate decreased from 39% to 14% (25 percentage points improvement)” |
| O_format_error | Format compliance error rate | percentage | down | performance | error_count | productivity_quality | output | error data inversion combined with multimodal feature fusion | p. 3 ✓ “-Format compliance error rate decreased from 64% to 28% (36 percentage points improvement)” |
| O_cultural_error | Cross-cultural expression error rate | percentage | down | performance | error_count | productivity_quality | output | error data inversion combined with multimodal feature fusion | p. 3 ✓ “-Cross-cultural expression error rate decreased from 30% to 10% (20 percentage points improvement)” |
| O_confidence_errors | Confidence level errors in revision hesitation | percentage reduction | down | subjective |  | secondary_outcome | worker | error data inversion combined with multimodal feature fusion | p. 3 ✓ “-Confidence level errors in revision hesitation were reduced by 35% post-intervention” |
| O_decision_efficiency | Manual decision-making efficiency for error-strategy matching | minutes per essay | down | performance | duration | productivity_time | worker | time tracking | p. 6 ✓ “boosting manual decision-making efficiency for error-strategy matching by 72% (from 12 minutes per essay to 3.4 minutes per essay).” |
| O_overall_teaching_eff | Overall teaching efficiency | percentage improvement | up | performance | other | productivity_time | worker | composite metrics measuring time cost and strategy effectiveness | p. 6 ✓ “overall teaching efficiency improves by 41.8%, breaking through the efficiency bottleneck of traditional manual grading.” |
| O_self_efficacy | Self-efficacy scale scores | score (1-5 scale) | up | subjective |  | secondary_outcome | worker | Self-Efficacy Scale | p. 6 ✓ “self-efficacy scale scores rise from 3.2 to 3.8 (+19.4%, p<0.05), validating the practical value of the “process-capability dual-track optimization” model” |
| O_f1_score | F1 score in scenarios like professional term correction and format compliance verification | F1 score | up | performance | other | productivity_quality | output | tested on a set of 2,000 professional writing errors | p. 5 ✓ “demonstrated that our model achieved an F1 score of 0.926 in scenarios like professional term correction” |
| O_format_compliance | Format compliance | percentage | up | performance | pass_rate | productivity_quality | output | post-experiment analysis of writing outputs | p. 5 ✓ “Post-experiment analysis shows students’ professional terminology usage increased by 2.8 times (5.2 sessions), while format compliance rose from 64% to 89%.” |

### Estimands

| id | task | arm vs ref | outcome | subgroup | horizon | contrast | estimand type | exhibits | statement | quote |
|---|---|---|---|---|---|---|---|---|---|---|
| E1 | T1 | T1 vs C | O_accuracy | full sample | post-test | ai_vs_no_ai |  |  | In T1, T_vocwrite versus C_manual on writing accuracy scores, for the full sample, at post-test. | p. 4 ✓ “Independent samples t-tests demonstrated highly significant inter-group differences (p<0.001, Cohen’s d=1.23, large effect size)” |
| E2 | T1 | T1 vs C | O_term_usage | full sample | post-test | ai_vs_no_ai |  |  | In T1, T_vocwrite versus C_manual on professional term usage, for the full sample, at post-test. | p. 4 ✓ “This highly significant inter-group difference (p =0.003, Cohen’s d =0.97, large effect size) validates the effectiveness of the platform’s dynamic industry corpus” |
| E3 | T1 | T1 vs C | O_correction_efficiency | full sample | post-test | ai_vs_no_ai |  |  | In T1, T_vocwrite versus C_manual on teacher correction efficiency, for the full sample, at post-test. | p. 5 ✓ “the experimental group reduced individual correction time from 12.5 minutes in the control group to 4.0 minutes, achieving a 68% time-saving.” |
| E4 | T1 | T1 vs C | O_strategy_adoption | full sample | post-test | ai_vs_no_ai |  | Figure 2 | In T1, T_vocwrite versus C_manual on overall adoption rate of algorithmic recommendation strategies, for the full sample, at post-test. | p. 5 ✓ “The A/B test based on the two-dimensional adaptation model (Equation 4.2) (Experimental Group n =126, Control Group n =118, Strategy Recommendation as the sole variable) demonstrated a 53% increase in overall adoption rate of algorithmic recommendation strategies” |
| E5 | T1 | T1 vs C2 | O_grammar_error | full sample | post-intervention | pre_vs_post |  | Figure 1 | In T1, T_vocwrite versus C_prior on grammar error rate, for the full sample, at post-intervention. | p. 3 ✓ “-Grammar error rate decreased from 52% to 20% (32 percentage points improvement)” |
| E6 | T1 | T1 vs C2 | O_vocab_misuse | full sample | post-intervention | pre_vs_post |  | Figure 1 | In T1, T_vocwrite versus C_prior on vocabulary misuse rate, for the full sample, at post-intervention. | p. 3 ✓ “-Vocabulary misuse rate reduced from 42% to 15% (27 percentage points improvement)” |
| E7 | T1 | T1 vs C2 | O_term_error | full sample | post-intervention | pre_vs_post |  | Figure 1 | In T1, T_vocwrite versus C_prior on industry-specific terminology error rate, for the full sample, at post-intervention. | p. 3 ✓ “-Industry-specific terminology error rate decreased from 78% to 22% (56 percentage points improvement)” |
| E8 | T1 | T1 vs C2 | O_logic_error | full sample | post-intervention | pre_vs_post |  | Figure 1 | In T1, T_vocwrite versus C_prior on logical coherence error rate, for the full sample, at post-intervention. | p. 3 ✓ “-Logical coherence error rate decreased from 39% to 14% (25 percentage points improvement)” |
| E9 | T1 | T1 vs C2 | O_format_error | full sample | post-intervention | pre_vs_post |  | Figure 1 | In T1, T_vocwrite versus C_prior on format compliance error rate, for the full sample, at post-intervention. | p. 3 ✓ “-Format compliance error rate decreased from 64% to 28% (36 percentage points improvement)” |
| E10 | T1 | T1 vs C2 | O_cultural_error | full sample | post-intervention | pre_vs_post |  | Figure 1 | In T1, T_vocwrite versus C_prior on cross-cultural expression error rate, for the full sample, at post-intervention. | p. 3 ✓ “-Cross-cultural expression error rate decreased from 30% to 10% (20 percentage points improvement)” |
| E11 | T1 | T1 vs C2 | O_confidence_errors | full sample | post-intervention | pre_vs_post |  | Figure 1 | In T1, T_vocwrite versus C_prior on confidence level errors in revision hesitation, for the full sample, at post-intervention. | p. 3 ✓ “-Confidence level errors in revision hesitation were reduced by 35% post-intervention (coordinated with decreased grammar/vocabulary errors).” |
| E12 | T1 | T1 vs C4 | O_term_error | Technical trainees | post-intervention | vs_benchmark |  |  | In T1, T_vocwrite versus C_benchmark on industry-specific terminology error rate, for Technical trainees, at post-intervention. | p. 3 ✓ “Their error rate in terminology reached 78% before intervention, [ 5] showing significant **-level deviation from the benchmark, which improved to 22% post-intervention” |
| E13 | T1 | T1 vs C4 | O_cultural_error | Liberal arts trainees | post-intervention | vs_benchmark |  |  | In T1, T_vocwrite versus C_benchmark on cross-cultural expression error rate, for Liberal arts trainees, at post-intervention. | p. 3 ✓ “Cultural errors initially stood at 30%, significantly higher than the benchmark by 5% (p<0.05), but dropped to 10% post-intervention, eliminating the gap.” |
| E14 | T2 | T2 vs C5 | O_f1_score | full sample |  | ai_vs_ai |  |  | In T2, T_prowritingbert versus C_grammarly on F1 score in scenarios like professional term correction and format compliance verification, for the full sample. | p. 5 ✓ “significantly outperforming Grammarly’s 0.812 (t=7.34, p<0.001).” |
| E15 | T1 | T1 vs C | O_decision_efficiency | full sample | post-test | ai_vs_no_ai |  |  | In T1, T_vocwrite versus C_manual on Manual decision-making efficiency for error-strategy matching, for the full sample, at post-test. | p. 6 ✓ “boosting manual decision-making efficiency for error-strategy matching by 72% (from 12 minutes per essay to 3.4 minutes per essay).” |
| E16 | T1 | T1 vs C | O_overall_teaching_eff | full sample | post-test | ai_vs_no_ai |  |  | In T1, T_vocwrite versus C_manual on Overall teaching efficiency, for the full sample, at post-test. | p. 6 ✓ “overall teaching efficiency improves by 41.8%, breaking through the efficiency bottleneck of traditional manual grading.” |
| E17 | T1 | T1 vs C2 | O_self_efficacy | full sample | post-test | pre_vs_post |  |  | In T1, T_vocwrite versus C_prior on Self-efficacy scale scores, for the full sample, at post-test. | p. 6 ✓ “self-efficacy scale scores rise from 3.2 to 3.8 (+19.4%, p<0.05), validating the practical value of the “process-capability dual-track optimization” model” |
| E18 | T1 | T1 vs C2 | O_format_compliance | full sample | post-intervention | pre_vs_post |  |  | In T1, T_vocwrite versus C_prior on Format compliance, for the full sample, at post-intervention. | p. 5 ✓ “Post-experiment analysis shows students’ professional terminology usage increased by 2.8 times (5.2 sessions), while format compliance rose from 64% to 89%.” |
| E19 | T1 | T1 vs C2 | O_term_usage | full sample | post-intervention | pre_vs_post |  |  | In T1, T_vocwrite versus C_prior on Professional term usage, for the full sample, at post-intervention. | p. 5 ✓ “Post-experiment analysis shows students’ professional terminology usage increased by 2.8 times (5.2 sessions), while format compliance rose from 64% to 89%.” |
| E20 | T1 | T1 vs C2 | O_accuracy | full sample | post-intervention | pre_vs_post |  |  | In T1, T_vocwrite versus C_prior on Writing accuracy, for the full sample, at post-intervention. | p. 4 ✓ “Experimental Group: Post-test scores increased by 37.2% compared to pre-test” |
| E21 | T1 | C vs C3 | O_accuracy | full sample | post-intervention | pre_vs_post |  |  | In T1, C_manual versus C_prior_control on Writing accuracy, for the full sample, at post-intervention. | p. 4 ✓ “significantly outperforming the control group’s improvement of +12.5% (pre-test mean=51.9±8.2 vs post-test mean =58.4±7.5).” |
| E22 | T1 | C vs C3 | O_term_usage | full sample | post-intervention | pre_vs_post |  |  | In T1, C_manual versus C_prior_control on Professional term usage, for the full sample, at post-intervention. | p. 4 ✓ “significantly surpassing the control group’s 0.7-fold increase (pre-test M =3.1 vs. post-test M =5.3).” |

## b. The exhibits as printed

### Table 1 (p. 2) — Table 1: Mapping relationship between theoretical pillars and technical implementation

Cells found on the page: 2/2 (table_cells).

| Theoretical pillars | Technology is the solution | Breakthrough direction |
|---|---|---|
| Process writing theory | Based on the full-link data tracking technology, the keyboard input flow and revision history data in the writing process are collected in real time, and the real-time processing and analysis of the whole-dimensional process data are realized through the Spark big data computing framework | A real-time intervention timing prediction model based on process features is constructed, and the key features such as error occurrence frequency and revision time are used as training basis to realize accurate prediction and dynamic intervention of writing checkpoints |
| Social cognitive theory | A 9-dimensional digital portrait system of learners’ abilities is constructed to quantify grammar, vocabulary, logic, professionalism, confidence and other indicators, and simultaneously realize the accurate modeling of psychological characteristics such as self-efficacy | Develop personalized feedback emotional incentive strategies, and dynamically adjust the feedback mode according to psychological indicators such as confidence in the portrait: strengthen encouraging guidance for learners with low self-efficacy, and focus on challenging feedback for learners with high self-efficacy |
| Industry demand analysis | Based on the corpus of 1.2 million job descriptions (JD), TF-IDF and BERTopic algorithms were used for natural language processing to extract high-frequency industry phrases and core keywords of jobs | Establish a dynamic alignment mechanism between feedback content and enterprise standards, rely on industry chunk matching algorithm, take the coverage rate of job keywords as the core quantitative indicator, to ensure that the writing expression accurately meets the language norms and practical needs of target positions |

### Table 2 (p. 3) — Table 2: The implementation path of indicators of multi-dimensional writing analysis engine

Cells found on the page: 6/6 (table_cells).

| dimension | Implementation path | Output indicators |
|---|---|---|
| Language accuracy | The domain-tuned version of the GrammarBERT model (trained on Lang8 professional corpus for 10 rounds with a learning rate of 5e-5) | Error density (number of errors per 100 words, mean ±0.3) and error type distribution (percentage of grammatical errors/percentage of spelling errors, percentage accuracy) |
| Occupational fit | The algorithm integrates industry corpus cosine similarity algorithm (similarity threshold = 0.75) + post-keyword matching model (sequence matching based on BiLSTM) | Coverage rate of job keywords (standard value ≥85%, accurate to two decimal places), matching degree of industry blocks (0-1 points, interval 0.01) |
| Logical coherence | Based on the self-developed discourse coherence toolkit (integrating RST discourse tree features and BERT sequence features, open source tool: GPLv3 protocol) | Conjunction density (the number of conjunctions per paragraph, mean ±1) and paragraph entropy (the quantification of logical complexity, entropy value range 0-3, interval 0.1) |

### Figure 1 (p. 4) — Figure 1: Intervention before and after comparison of the capability radar chart (blue: before intervention, red: after intervention)

Capability radar chart comparison showing competencies before and after intervention.

### Figure 2 (p. 5) — Figure 2: Hierarchical dependence differences in the adoption rate of teaching strategies (basic layer/professional layer stratégical layer)

A chart showing the adoption rate of teaching strategies by hierarchy.

### Numbers stated in the text

- p. 1 ✓ “Corporate research indicates that 68% of new employees face substantially increased communication costs due to inadequate writing skills, while traditional manual grading suffers from bottlenecks including over 72-hour feedback delays and lack of personalized insights.” — Percentage of new employees with writing communication challenges and typical feedback delays in manual grading.
- p. 1 ✓ “Through an AI feedback engine enhanced with industry corpora (92.6% accuracy), dynamic integration of 1.2 million job description samples, a 9-dimensional writing competency profiling system (quantitative metrics including grammar, vocabulary, logic, professionalism, and confidence), and reinforcement learning-driven dynamic teaching strategy recommendation algorithms (improving learning efficiency by 41.8%), this research establishes a “diagnosis-feedback-optimization” closed-loop system.” — Accuracy of AI feedback engine, corpus size, system dimensions, and learning efficiency improvement rate.
- p. 1 ✓ “The data source layer contains a student writing database with 100,000 annotated writing materials (including keyboard input streams, revision history, and other process data, all processed through encryption and desensitization).” — Number of annotated writing materials in the student writing database.
- p. 1 ✓ “The industry benchmark corpus collects 12,000 job descriptions from Fortune 500 companies and JD.com, with professional expression benchmarks constructed through compliant screening.” — Number of job descriptions from enterprises used to build the benchmark corpus.
- p. 1 ✓ “The data processing layer utilizes the Spark stream engine to support batch processing with high-concurrency real-time computing at 1000QPS (achieved through 90G heap memory optimization for low-latency resolution).” — Computing queries per second and heap memory size optimization.
- p. 2 ✓ “The feedback generation model within the intelligent engine layer employs a multi-strategy integrated architecture (combining rule engines with deep learning collaboration, achieving 91.2% accuracy in feedback generation).” — Accuracy achieved by the feedback generation model.
- p. 2 ✓ “The strategy recommendation algorithm operates through a reinforcement learning framework (with 93.5% coverage of scenarios), dynamically generating teaching intervention strategies tailored to learners’ profiles.” — Scenario coverage percentage of the reinforcement learning framework.
- p. 2 ✓ “In the application layer, the teacher dashboard constructs a real-time data dashboard (automatically updated every 30 seconds), visually presenting core metrics such as writing checkpoints and strategy effectiveness.” — Refresh rate of the teacher dashboard.
- p. 2 ✓ “The student interface features a three-tier feedback system (“Grammar Standards-Logical Structure-Professional Expression”) with response latency ≤1 second, enabling instant [ 2] corrections during learning processes.” — Maximum response latency of the feedback system in the student interface.
- p. 2 ✓ “A professional writing benchmark corpus was constructed using multi-platform heterogeneous data sources, aggregating 1.2 million English job descriptions (JD) [ 3] from LinkedIn (global career platform) and Zhaopin (domestic career platform).” — Number of English job descriptions gathered from career platforms.
- p. 2 ✓ “Through regular expression cleaning and SimHash-based deduplication/noising (with a duplicate filtering rate ≥96.8%), a standardized raw corpus was established.” — Filtering rate of duplicate records in corpus establishment.
- p. 2 ✓ “By employing TF-IDF global feature selection combined with BERTopic topic modeling, cross-industry generic phrases (e.g., project lifecycle management) and domain-specific phrases (e.g., agile sprint planning) were precisely extracted, forming an industry benchmark corpus containing 18,726 annotated phrases (coverage verification: ≥89.3% alignment with target JD positions).” — Count of annotated phrases extracted and alignment verification percentage.
- p. 2 ✓ “A quarterly update system was implemented, incorporating new job data ( ≥50,000 entries per quarter), maintaining the corpus’s industry relevance through incremental pre-training (accuracy verification: ≥92.1% recognition of new job phrases).” — Quarterly new job entries integrated and the corresponding recognition accuracy.
- p. 2 ✓ “1) Foundation Tier (Comprehensive Score <40): Focusing on language fundamentals, this tier utilizes GrammarBERT’s error correction results to provide “syntax error localization with scenario-specific professional example recommendations” (examples selected from a dynamic industry corpus with ≥91.5% relevance).” — Score range for Foundation Tier and the dynamic industry corpus relevance percentage.
- p. 2 ✓ “2) Professional Tier (40-70): Enhancing industry-specific expression adaptability, it employs industry-specific phrase matching algorithms to deliver “terminology substitution suggestions and core phrase supplementation for target positions” (core phrases linked to JD keywords with ≥80% coverage).” — Score range for the Professional Tier and the core phrase matching coverage.
- p. 3 ✓ “3) [ 4] Strategy Tier (Score ≥70): Boosting high-level expression competitiveness, this tier integrates metaphor detection models (trained with GPT-4few-shot) and cross-cultural expression models (trained with US/EU/Australia workplace data) to offer “rhetorical optimization prompts and cross-cultural expression adjustments” (style referencing Fortune 500 corporate copy with ≥87.2% stylistic alignment).” — Score threshold for Strategy Tier and the stylistic alignment percentage.
- p. 3 ✓ “For learners with low self-efficacy (confidence level ≤3 on a 1-5 scale), we provide foundational encouragement at the basic level, such as “This revision makes your expression more professional. You’ve grasped the core logic of workplace writing!”” — Confidence level criteria used to define learners with low self-efficacy.
- p. 3 ✓ “For learners with high self-efficacy (confidence level ≥4), we add challenging tasks at the strategic level, like “Try rephrasing arguments using metaphors, referencing industry cases like Amazon’s ’flywheel’ metaphor. ”” — Confidence level threshold for learners to receive strategic challenging tasks.
- p. 3 ✓ “By standardizing Z-score normalization on 9-dimensional data, we generated a “pre-intervention (blue) vs post-intervention (red)” radar chart as shown in Figure 2.” — Number of dimensions standardized for visualizing the radar chart.
- p. 3 ✓ “Using a corpus of 2,000 “ideal candidate” profiles annotated by top 500 corporate recruiters, we established professional competency benchmarks: The terminology dimension scored 90 points with ≥85% coverage.” — Number of ideal candidate profiles used and the terminology score/coverage benchmarks.
- p. 3 ✓ “Technical trainees exhibited “term proficiency (45 points) <innovation capability (79 points)”. Their error rate in terminology reached 78% before intervention, [ 5] showing significant **-level deviation from the benchmark, which improved to 22% post-intervention.” — Terminology and innovation scores for technical trainees, as well as terminology error rates before and after.
- p. 3 ✓ “Liberal arts trainees demonstrated “cultural literacy (58 points) <format mastery (90 points)”. Cultural errors initially stood at 30%, significantly higher than the benchmark by 5% (p<0.05), but dropped to 10% post-intervention, eliminating the gap.” — Scores for liberal arts trainees and changes in their cultural error rates pre- and post-intervention.
- p. 3 ✓ “The red area in the radar chart (post-intervention) shows complete contraction, with core competencies like grammar and terminology narrowing their deficits against the benchmark by 70%-85%.” — Deficit reduction percentage in core competencies observed after the intervention.
- p. 3 ✓ “The strategy candidate set (covering three levels: basic layer, professional layer, and strategy layer) consists of 28 sub-strategies such P(s|e)Sim(s, h)as “grammar rule explanation” and “industry term substitution”.” — Total number of sub-strategies generated within the strategy candidate set.
- p. 3 ✓ “The effectiveness probability (conditional probability) of each strategy for error type e is determined through a logistic regression model trained on historical teaching data (3,842 20” — Size of training data, number of students, and weeks of historical error correction records used.
- p. 4 ✓ “This model outputs the repair success rate of specific errors (e.g., grammatical errors or term misuse) for each strategy pair (e.g., “industry term substitution” has a P(s|e) =0.82 for the “insufficient term matching” error).” — Example conditional probability score for a specific strategy pair addressing a matching error.
- p. 4 ✓ “Learners’ historically adopted strategies (e.g., preference for “example sentence demonstration” over “rule explanation”) are converted into feature vectors and matched with candidate strategy vectors (similarity range 0-1, threshold ≥0.6 indicates high compatibility).” — Similarity range metrics and compatibility threshold for matching strategies to historical learning preferences.
- p. 4 ✓ “The weight coefficients 𝛼 = 0.7 (error adaptation priority) and 𝛽 = 0.3 (preference adaptation weight) were optimized through grid search (cross-validation accuracy reached 89.3%).” — Weight coefficients designated for error and preference adaptation, and grid search cross-validation accuracy.
- p. 4 ✓ “Integrating data from three rounds of iterative experiments (including 16-week experimental data from 2023.09-2024.01 and additional validation data from 2024.03-2024.07, with a cumulative sample size N =5,218), we minimized the deviation between the proposed strategy recommendation and actual repair effectiveness (loss function: cross-entropy; iteration count: 500 rounds; convergence error <0.01).” — Cumulative sample size, iteration rounds, and convergence error from the iterative experiments.
- p. 4 ✓ “A sample of 244 third-year Business English majors from a university was selected using the following criteria: g1 Completed “Professional English Writing” course; g2 IELTS score <7.0 (to avoid ceiling effect interference).” — Selection sample size and IELTS score boundary criteria for experiment participants.
- p. 4 ✓ “Through random stratification to control confounding variables (stratification dimensions: grade level, Business English course grades), the final groupings were: Experimental Group (n=126; pre-test writing score: M =62.3±8.7; Self-Efficacy Scale score: M =3.2±0.6); Control Group (n =118; pre-test writing score: M =61.9±9.1; Self-Efficacy Scale score: M =3.1±0.5).” — Demographics and initial baseline means for the experimental and control groups.
- p. 4 ✓ “The independent sample t-test showed that there was no significant difference between the groups in the pre-test writing performance (p=0.78) and self-efficacy (p =0.42) (p<0.05), [ 8] which ensured the baseline comparability.” — T-test p-values confirming baseline comparability between groups.
- p. 4 ✓ “Experimental Group: Post-test scores increased by 37.2% compared to pre-test (pre-test mean=52.6±7.8 vs post-test mean =72.2±6.1), significantly outperforming the control group’s improvement of +12.5% (pre-test mean=51.9±8.2 vs post-test mean =58.4±7.5).” — Improvement in accuracy scores from pre-test to post-test for the experimental and control groups.
- p. 4 ✓ “The experimental group demonstrated a 2.8-fold increase in professional term usage compared to the pre-test (M =3.2 terms per text vs. post-test M=12.1 terms per text), significantly surpassing the control group’s 0.7-fold increase (pre-test M =3.1 vs. post-test M =5.3).” — Differences in the multiple increase of professional term usage for both groups.
- p. 5 ✓ “/professional layer stratégical layer) VocWriteBench platform (including pre-annotated grammar errors and automatic term matching scoring), the experimental group reduced individual correction time from 12.5 minutes in the control group to 4.0 minutes, achieving a 68% time-saving” — Reduction in single-essay correction time and total time-saving rate.
- p. 5 ✓ “At the foundational layer, grammar correction demonstrated higher acceptance rates (82.5%) due to its inherent necessity for writing quality and ease of manual verification. The algorithm’s efficiency enhancement only achieved marginal improvement (+7.2%).” — Acceptance rate for grammar correction at the basic level and corresponding marginal algorithmic efficiency improvement.
- p. 5 ✓ “While traditional methods required teachers to manually review 1.2 million JD.com corpora to identify “industry-specific phrase gaps, ” the platform’s dynamic industry corpus significantly improved precision, boosting adoption rates by 26.2%.” — Size of manually reviewed corpora replaced by the dynamic industry platform and the subsequent increase in adoption rates.
- p. 5 ✓ “Leveraging metaphor detection models (Section 4.2, GPT-4 few-shot training) and learner confidence profiles (Section 4.1), the platform delivered challenging tasks to high-performing learners, activating an additional 25.3% adoption rate growth.” — Adoption rate growth attributed to delivering challenging tasks triggered by the detection models.
- p. 5 ✓ “Building upon the general BERT architecture, we conducted domain-adaptive pre-training using 1.2 million JD job descriptions (training rounds: 15; learning rate: 3 ×10⁻⁵; batch size: 32) and integrated GrammarBERT’s syntax correction module.” — Pre-training hyperparameter details, iterations, and volume of job descriptions for the domain-tuned BERT model.
- p. 5 ✓ “Comparative experiments (using a test set of 2,000 professional writing errors with the same distribution as Grammarly’s test set) demonstrated that our model achieved an F1 score of 0.926 in scenarios like professional term correction (e.g., [ 10] misuse of stakeholder alignment) and format compliance verification, significantly outperforming Grammarly’s 0.812 (t=7.34, p<0.001).” — Performance F1 score comparison of the model against Grammarly using a professional writing test set.
- p. 5 ✓ “The A/B test based on the two-dimensional adaptation model (Equation 4.2) (Experimental Group n =126, Control Group n =118, Strategy Recommendation as the sole variable) demonstrated a 53% increase in overall adoption rate of algorithmic recommendation strategies (Occupational Level + 26.2%, Strategy Level + 25.3%), with mid-to-high-level strategies (Occupational/Strategy Level) showing over 25% adoption growth.” — Overall algorithm strategy adoption rate increase recorded in the A/B test between group variables.
- p. 5 ✓ “Through Spark stream processing engine (Section 3.1), real-time capture of process characteristics like “revision hesitation duration” and “error clustering patterns” enabled early warnings for writing bottlenecks (e.g., stagnation caused by term deficiency), reducing grammatical error rates from 52% to 20%.” — Reduction recorded in grammatical error rates enabled by real-time tracking of processing traits.
- p. 5 ✓ “The dynamic updating of the [ 12] 9-dimensional competency profile (iterated every 7 days with learning curve correlation weights 𝛼 = 0.6) empowered teachers to customize “industry-specific phrase check-in tasks” for students with term gaps and “transition word reinforcement training” for those with logical weaknesses, creating a closed-loop system of “competency diagnosis-strategic intervention-effectiveness verification”.” — Frequency of updating the competency profile and the designated learning curve correlation weight.
- p. 5 ✓ “The dynamic industry corpus establishes a triangular closed-loop system of “enterprise needs → teaching content → learning outcomes”, with quarterly integration of 50,000 new job position data points.” — The number of new job position entries incorporated into the dynamic industry corpus per quarter.
- p. 5 ✓ “Post-experiment analysis shows students’ professional terminology usage increased by 2.8 times (5.2 sessions), while format compliance rose from 64% to 89%.” — Increase in professional terminology usage and format compliance improvements shown post-experiment.
- p. 6 ✓ “On the instructor dashboard, key driver features for strategy recommendations are visualized (e.g., “term matching <0.75” being the core trigger for the “industry term substitution” strategy with a SHAP value of 0.62).” — Threshold triggering industry term substitution and corresponding SHAP value metric shown on instructor dashboards.
- p. 6 ✓ “Student feedback includes explainable annotations (e.g., “This recommendation is based on adoption records from 87% of similar learners, belowhelping improve job-specific keyword coverage”), which not only enhances learning trust but also supports metacognitive development (e.g., understanding “why this strategy was recommended”) [15].” — Percentage of similar learner adoption records presented in student explainable feedback annotations.
- p. 6 ✓ “This study validates through a 16-week randomized controlled trial (N=244) that the big data-driven professional writing teaching platform achieves dual leaps in “teaching efficiency and learning outcomes”.” — Overall sample size and duration of the study's primary randomized controlled trial validation phase.
- p. 6 ✓ “By integrating Spark stream processing (real-time process data analysis), intelligent feedback generation (multi-strategy collaborative model), and reinforcement learning recommendation algorithms, it reduces teachers’ grading time by 68% (from 12.5 minutes per essay to 4.0 minutes, 5.2 sessions) while boosting manual decision-making efficiency for error-strategy matching by 72% (from 12 minutes per essay to 3.4 minutes per essay).” — Percentage and raw minute reduction in teacher grading times, and manual decision-making efficiency boosts.
- p. 6 ✓ “Through composite metrics measuring time cost and strategy effectiveness, overall teaching efficiency improves by 41.8%, breaking through the efficiency bottleneck of traditional manual grading.” — Total composite improvement in teaching efficiency compared to manual grading.
- p. 6 ✓ “Learners demonstrate significant progress in core dimensions: grammatical error density decreases by 37.2%; industry term usage increases 2.8 times; self-efficacy scale scores rise from 3.2 to 3.8 (+19.4%, p<0.05), validating the practical value of the “process-capability dual-track optimization” model (6.2 session).” — Learner progress measurements across grammar, industry terminology usage, and self-efficacy scores.

## c. The estimates mapped to the estimands

### E1 — In T1, T_vocwrite versus C_manual on writing accuracy scores, for the full sample, at post-test.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_E1 | main | text | Independent samples t-test on post-test writing accuracy | 118 | 58.4 | 7.5 | 126 | 72.2 | 6.1 |  | 1.23 | 1.23 | standardized_difference | SDs |  |  |  | <0.001 |  |  | p. 4 ✓ “Experimental Group: Post-test scores increased by 37.2% compared to pre-test (pre-test mean=52.6±7.8 vs post-test mean =72.2±6.1), significantly outperforming the control group’s improvement of +12.5% (pre-test mean=51.9±8.2 vs post-test mean =58.4±7.5). Independent samples t-tests demonstrated highly significant inter-group differences (p<0.001, Cohen’s d=1.23, large effect size)” |  |

*Why est_E1 is the main estimate:* Main experimental result showing accuracy improvement compared to control

### E2 — In T1, T_vocwrite versus C_manual on professional term usage, for the full sample, at post-test.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_E2 | main | text | Independent samples t-test on professional term usage | 118 | 5.3 |  | 126 | 12.1 |  |  | 0.97 | 0.97 | standardized_difference | SDs |  |  | 0.003 | =0.003 |  |  | p. 4 ✓ “The experimental group demonstrated a 2.8-fold increase in professional term usage compared to the pre-test (M =3.2 terms per text vs. post-test M=12.1 terms per text), significantly surpassing the control group’s 0.7-fold increase (pre-test M =3.1 vs. post-test M =5.3). This highly significant inter-group difference (p =0.003, Cohen’s d =0.97, large effect size)” |  |

*Why est_E2 is the main estimate:* Main experimental result showing term usage difference

### E3 — In T1, T_vocwrite versus C_manual on teacher correction efficiency, for the full sample, at post-test.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_E3 | main | text | Comparison of individual correction time |  | 12.5 |  |  | 4.0 |  |  | 68% | 68 | percent_change | percent |  |  |  |  |  |  | p. 5 ✓ “the experimental group reduced individual correction time from 12.5 minutes in the control group to 4.0 minutes, achieving a 68% time-saving” |  |

*Why est_E3 is the main estimate:* Main result for correction efficiency improvement

### E4 — In T1, T_vocwrite versus C_manual on overall adoption rate of algorithmic recommendation strategies, for the full sample, at post-test.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_E4 | main | text | A/B test of strategy recommendation | 118 |  |  | 126 |  |  |  | 53% | 53 | percent_change | percent |  |  |  |  |  |  | p. 5 ✓ “The A/B test based on the two-dimensional adaptation model (Equation 4.2) (Experimental Group n =126, Control Group n =118, Strategy Recommendation as the sole variable) demonstrated a 53% increase in overall adoption rate of algorithmic recommendation strategies” |  |

*Why est_E4 is the main estimate:* Main result for strategy adoption in A/B test

### E5 — In T1, T_vocwrite versus C_prior on grammar error rate, for the full sample, at post-intervention.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_E5 | main | text | Pre-vs-post comparison on grammar error rate |  | 52 |  |  | 20 |  |  | 32 percentage points improvement | 32 | mean_difference | percentage points |  |  |  |  |  |  | p. 3 ✓ “-Grammar error rate decreased from 52% to 20% (32 percentage points improvement)” |  |

*Why est_E5 is the main estimate:* Radar chart dimension result in text

### E6 — In T1, T_vocwrite versus C_prior on vocabulary misuse rate, for the full sample, at post-intervention.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_E6 | main | text | Pre-vs-post comparison on vocabulary misuse rate |  | 42 |  |  | 15 |  |  | 27 percentage points improvement | 27 | mean_difference | percentage points |  |  |  |  |  |  | p. 3 ✓ “-Vocabulary misuse rate reduced from 42% to 15% (27 percentage points improvement)” |  |

*Why est_E6 is the main estimate:* Radar chart dimension result in text

### E7 — In T1, T_vocwrite versus C_prior on industry-specific terminology error rate, for the full sample, at post-intervention.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_E7 | main | text | Pre-vs-post comparison on term error rate |  | 78 |  |  | 22 |  |  | 56 percentage points improvement | 56 | mean_difference | percentage points |  |  |  |  |  |  | p. 3 ✓ “-Industry-specific terminology error rate decreased from 78% to 22% (56 percentage points improvement)” |  |

*Why est_E7 is the main estimate:* Radar chart dimension result in text

### E8 — In T1, T_vocwrite versus C_prior on logical coherence error rate, for the full sample, at post-intervention.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_E8 | main | text | Pre-vs-post comparison on logic error rate |  | 39 |  |  | 14 |  |  | 25 percentage points improvement | 25 | mean_difference | percentage points |  |  |  |  |  |  | p. 3 ✓ “-Logical coherence error rate decreased from 39% to 14% (25 percentage points improvement)” |  |

*Why est_E8 is the main estimate:* Radar chart dimension result in text

### E9 — In T1, T_vocwrite versus C_prior on format compliance error rate, for the full sample, at post-intervention.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_E9 | main | text | Pre-vs-post comparison on format error rate |  | 64 |  |  | 28 |  |  | 36 percentage points improvement | 36 | mean_difference | percentage points |  |  |  |  |  |  | p. 3 ✓ “-Format compliance error rate decreased from 64% to 28% (36 percentage points improvement)” |  |

*Why est_E9 is the main estimate:* Radar chart dimension result in text

### E10 — In T1, T_vocwrite versus C_prior on cross-cultural expression error rate, for the full sample, at post-intervention.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_E10 | main | text | Pre-vs-post comparison on cultural error rate |  | 30 |  |  | 10 |  |  | 20 percentage points improvement | 20 | mean_difference | percentage points |  |  |  |  |  |  | p. 3 ✓ “-Cross-cultural expression error rate decreased from 30% to 10% (20 percentage points improvement)” |  |

*Why est_E10 is the main estimate:* Radar chart dimension result in text

### E11 — In T1, T_vocwrite versus C_prior on confidence level errors in revision hesitation, for the full sample, at post-intervention.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_E11 | main | text | Pre-vs-post comparison on confidence level errors |  |  |  |  |  |  |  | 35% | 35 | percent_change | percent |  |  |  |  |  |  | p. 3 ✓ “-Confidence level errors in revision hesitation were reduced by 35% post-intervention (coordinated with decreased grammar/vocabulary errors).” |  |

*Why est_E11 is the main estimate:* Radar chart dimension result in text

### E12 — In T1, T_vocwrite versus C_benchmark on industry-specific terminology error rate, for Technical trainees, at post-intervention.

*No estimate mapped.*

### E13 — In T1, T_vocwrite versus C_benchmark on cross-cultural expression error rate, for Liberal arts trainees, at post-intervention.

*No estimate mapped.*

### E14 — In T2, T_prowritingbert versus C_grammarly on F1 score in scenarios like professional term correction and format compliance verification, for the full sample.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_E14 | main | text | Comparative experiment on test set | 2000 | 0.812 |  | 2000 | 0.926 |  |  |  |  | mean_difference |  |  |  |  | <0.001 | t=7.34 |  | p. 5 ✓ “Comparative experiments (using a test set of 2,000 professional writing errors with the same distribution as Grammarly’s test set) demonstrated that our model achieved an F1 score of 0.926 in scenarios like professional term correction (e.g., [ 10] misuse of stakeholder alignment) and format compliance verification, significantly outperforming Grammarly’s 0.812 (t=7.34, p<0.001).” |  |

*Why est_E14 is the main estimate:* Model benchmark result

### E15 — In T1, T_vocwrite versus C_manual on Manual decision-making efficiency for error-strategy matching, for the full sample, at post-test.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_E15 | main | text | Comparison of manual decision-making efficiency |  | 12 |  |  | 3.4 |  |  | 72% | 72 | percent_change | percent |  |  |  |  |  |  | p. 6 ✓ “boosting manual decision-making efficiency for error-strategy matching by 72% (from 12 minutes per essay to 3.4 minutes per essay).” |  |

*Why est_E15 is the main estimate:* Teaching efficiency outcome

### E16 — In T1, T_vocwrite versus C_manual on Overall teaching efficiency, for the full sample, at post-test.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_E16 | main | text | Composite metrics comparison |  |  |  |  |  |  |  | 41.8% | 41.8 | percent_change | percent |  |  |  |  |  |  | p. 6 ✓ “Through composite metrics measuring time cost and strategy effectiveness, overall teaching efficiency improves by 41.8%, breaking through the efficiency bottleneck of traditional manual grading.” |  |

*Why est_E16 is the main estimate:* Overall teaching efficiency metric

### E17 — In T1, T_vocwrite versus C_prior on Self-efficacy scale scores, for the full sample, at post-test.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_E17 | main | text | Pre-vs-post self-efficacy scale scores |  | 3.2 |  |  | 3.8 |  |  | +19.4% | 19.4 | percent_change | percent |  |  |  | <0.05 |  |  | p. 6 ✓ “self-efficacy scale scores rise from 3.2 to 3.8 (+19.4%, p<0.05)” |  |

*Why est_E17 is the main estimate:* Self-efficacy improvement

### E18 — In T1, T_vocwrite versus C_prior on Format compliance, for the full sample, at post-intervention.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_E18 | main | text | Pre-vs-post format compliance |  | 64 |  |  | 89 |  |  |  |  | mean_difference |  |  |  |  |  |  |  | p. 5 ✓ “Post-experiment analysis shows students’ professional terminology usage increased by 2.8 times (5.2 sessions), while format compliance rose from 64% to 89%.” |  |

*Why est_E18 is the main estimate:* Format compliance improvement

### E19 — In T1, T_vocwrite versus C_prior on Professional term usage, for the full sample, at post-intervention.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_E19 | main | text | Pre-vs-post professional term usage |  | 3.2 |  |  | 12.1 |  |  | 2.8-fold increase | 2.8 | ratio | fold |  |  |  |  |  |  | p. 4 ✓ “The experimental group demonstrated a 2.8-fold increase in professional term usage compared to the pre-test (M =3.2 terms per text vs. post-test M=12.1 terms per text)” |  |

*Why est_E19 is the main estimate:* Term usage improvement

### E20 — In T1, T_vocwrite versus C_prior on Writing accuracy, for the full sample, at post-intervention.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_E20 | main | text | Pre-vs-post writing accuracy |  | 52.6 | 7.8 |  | 72.2 | 6.1 |  | 37.2% | 37.2 | percent_change | percent |  |  |  |  |  |  | p. 4 ✓ “Experimental Group: Post-test scores increased by 37.2% compared to pre-test (pre-test mean=52.6±7.8 vs post-test mean =72.2±6.1)” |  |

*Why est_E20 is the main estimate:* Pre-vs-post accuracy improvement

### E21 — In T1, C_manual versus C_prior_control on Writing accuracy, for the full sample, at post-intervention.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_E21 | main | text | Pre-vs-post writing accuracy in control |  | 51.9 | 8.2 |  | 58.4 | 7.5 |  | +12.5% | 12.5 | percent_change | percent |  |  |  |  |  |  | p. 4 ✓ “control group’s improvement of +12.5% (pre-test mean=51.9±8.2 vs post-test mean =58.4±7.5)” |  |

*Why est_E21 is the main estimate:* Pre-vs-post accuracy for control

### E22 — In T1, C_manual versus C_prior_control on Professional term usage, for the full sample, at post-intervention.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_E22 | main | text | Pre-vs-post professional term usage in control |  | 3.1 |  |  | 5.3 |  |  | 0.7-fold increase | 0.7 | ratio | fold |  |  |  |  |  |  | p. 4 ✓ “control group’s 0.7-fold increase (pre-test M =3.1 vs. post-test M =5.3)” |  |

*Why est_E22 is the main estimate:* Pre-vs-post term usage for control

### Estimands without a number

- E12: The text says 'improved to 22% post-intervention' but does not explicitly quantify the post-intervention difference with the benchmark, only mentioning that the gap was narrowed.
- E13: The text states the gap was eliminated ('eliminating the gap') but does not print a specific numerical estimate for the post-intervention difference with the benchmark.

## d. Study, task and arm variables

| field | value |
|---|---|
| scale | "micro" (p. 1 ✓) |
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
| focus_topic | "productivity" (p. 1 ✓) |
| focus_topic_secondary | [] |
| focus_dimension | ["supply"] (p. 1 ✓) |
| study_notes | "The paper includes an RCT comparing a big data platform (VocWriteBench with ProWritingBERT and GrammarBERT) to manual grading for students, as well as an AI benchmark comparison (ProWritingBERT vs Grammarly)." |

### Task T1

| field | value |
|---|---|
| task_id | "T1" |
| task_name | "Professional English writing course tasks" |
| task_label | "writing" (p. 4 ✓) |
| soc_major_group | "27" (p. 4 ✓) |
| task_structure | "open_ended" (p. 4 ✓) |
| task_embodiment | "remote" (p. 1 ✓) |
| task_notes | null |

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
| countries | ["online, unspecified"] (p. 4 ✓) |
| n_arm | 118 (p. 4 ✓) |
| arm_description | "traditional manual correction mode without technical support" (p. 4 ✓) |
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
| countries | ["online, unspecified"] (p. 4 ✓) |
| n_arm | 126 (p. 4 ✓) |
| arm_description | "self-developed VocWriteBench platform" (p. 4 ✓) |
| arm_notes | null |
| ai_model | "VocWriteBench platform" (p. 4 ✓) |
| ai_role | "ai_review" (p. 4 ✓) |
| is_agentic | false (p. 4 ✓) |
| ai_measure | "experimental_access" (p. 4 ✓) |

**Arm C2**

| field | value |
|---|---|
| arm_id | "C2" |
| arm_label | "Pre-intervention Experimental Group" |
| is_baseline | true |
| control_type | "no_ai_prior" (p. 3 ✓) |
| sample_population | "third-year Business English majors" (p. 4 ✓) |
| sample_population_type | "students" (p. 4 ✓) |
| sample_expertise | "intermediate" (p. 4 ✓) |
| sample_representativeness | "non_representative_sample" (p. 4 ✓) |
| countries | ["online, unspecified"] (p. 4 ✓) |
| n_arm | 126 (p. 4 ✓) |
| arm_description | "Before the VocWriteBench intervention" (p. 3 ✓) |
| arm_notes | null |
| ai_model | null |
| ai_role | "none" |
| is_agentic | null |
| ai_measure | null |

**Arm C3**

| field | value |
|---|---|
| arm_id | "C3" |
| arm_label | "Pre-intervention Control Group" |
| is_baseline | true |
| control_type | "no_ai_prior" (p. 4 ✓) |
| sample_population | "third-year Business English majors" (p. 4 ✓) |
| sample_population_type | "students" (p. 4 ✓) |
| sample_expertise | "intermediate" (p. 4 ✓) |
| sample_representativeness | "non_representative_sample" (p. 4 ✓) |
| countries | ["online, unspecified"] (p. 4 ✓) |
| n_arm | 118 (p. 4 ✓) |
| arm_description | "Before traditional manual correction mode" (p. 4 ✓) |
| arm_notes | null |
| ai_model | null |
| ai_role | "none" |
| is_agentic | null |
| ai_measure | null |

**Arm C4**

| field | value |
|---|---|
| arm_id | "C4" |
| arm_label | "Ideal candidate profiles" |
| is_baseline | true |
| control_type | "external_norm" (p. 3 ✓) |
| sample_population | "Ideal candidate profiles" (p. 3 ✓) |
| sample_population_type | "other" [proposed: external benchmark corpus] (p. 3 ✓) |
| sample_expertise | "expert" (p. 3 ✓) |
| sample_representativeness | "non_representative_sample" (p. 3 ✓) |
| countries | ["online, unspecified"] (p. 3 ✓) |
| n_arm | 2000 (p. 3 ✓) |
| arm_description | "Professional competency benchmarks annotated by corporate recruiters" (p. 3 ✓) |
| arm_notes | "Benchmark values against which student improvements were measured." |
| ai_model | null |
| ai_role | "none" |
| is_agentic | null |
| ai_measure | null |

### Task T2

| field | value |
|---|---|
| task_id | "T2" |
| task_name | "Professional writing error correction benchmark" |
| task_label | "editing_feedback" (p. 5 ✓) |
| soc_major_group | "not_applicable" (p. 5 ✓) |
| task_structure | "closed" (p. 5 ✓) |
| task_embodiment | "remote" (p. 5 ✓) |
| task_notes | "AI alone evaluation benchmark." |

**Arm C5**

| field | value |
|---|---|
| arm_id | "C5" |
| arm_label | "Grammarly" |
| is_baseline | true |
| control_type | "other_ai" (p. 5 ✓) |
| sample_population | "test set of 2,000 professional writing errors" (p. 5 ✓) |
| sample_population_type | "other" [proposed: no human subjects] (p. 5 ✓) |
| sample_expertise | "not_applicable" (p. 5 ✓) |
| sample_representativeness | "non_representative_sample" (p. 5 ✓) |
| countries | ["online, unspecified"] (p. 5 ✓) |
| n_arm | 2000 (p. 5 ✓) |
| arm_description | "Grammarly" (p. 5 ✓) |
| arm_notes | null |
| ai_model | "Grammarly" (p. 5 ✓) |
| ai_role | "ai_only" (p. 5 ✓) |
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
| sample_population_type | "other" [proposed: no human subjects] (p. 5 ✓) |
| sample_expertise | "not_applicable" (p. 5 ✓) |
| sample_representativeness | "non_representative_sample" (p. 5 ✓) |
| countries | ["online, unspecified"] (p. 5 ✓) |
| n_arm | 2000 (p. 5 ✓) |
| arm_description | "domain-tuned BERT model (ProWritingBERT)" (p. 5 ✓) |
| arm_notes | null |
| ai_model | "ProWritingBERT" (p. 5 ✓) |
| ai_role | "ai_only" (p. 5 ✓) |
| is_agentic | false (p. 5 ✓) |
| ai_measure | "experimental_access" (p. 5 ✓) |

## The assembled record and its checks

2 task(s), 7 arm(s), 40 result row(s) (20 reference-arm rows, 40 marked main). Quotes found: 155/155.

### Result rows

| task | arm | vs | measure | subgroup | horizon | role | main | n | mean | sd | effect | se | p | source |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| T1 | C |  | Writing accuracy | full sample | post-test | reference | ✓ | 118 | 58.4 | 7.5 |  |  |  | text |
| T1 | T1 | C | Writing accuracy | full sample | post-test | main | ✓ | 126 | 72.2 | 6.1 | 1.23 |  | <0.001 | text |
| T1 | C |  | Professional term usage | full sample | post-test | reference | ✓ | 118 | 5.3 |  |  |  |  | text |
| T1 | T1 | C | Professional term usage | full sample | post-test | main | ✓ | 126 | 12.1 |  | 0.97 |  | 0.003 | text |
| T1 | C |  | Teacher correction efficiency | full sample | post-test | reference | ✓ |  | 12.5 |  |  |  |  | text |
| T1 | T1 | C | Teacher correction efficiency | full sample | post-test | main | ✓ |  | 4.0 |  | 68% |  |  | text |
| T1 | C |  | Overall adoption rate of algorithmic recommendation strategies | full sample | post-test | reference | ✓ | 118 |  |  |  |  |  | text |
| T1 | T1 | C | Overall adoption rate of algorithmic recommendation strategies | full sample | post-test | main | ✓ | 126 |  |  | 53% |  |  | text |
| T1 | C2 |  | Grammar error rate | full sample | post-intervention | reference | ✓ |  | 52 |  |  |  |  | text |
| T1 | T1 | C2 | Grammar error rate | full sample | post-intervention | main | ✓ |  | 20 |  | 32 percentage points improvement |  |  | text |
| T1 | C2 |  | Vocabulary misuse rate | full sample | post-intervention | reference | ✓ |  | 42 |  |  |  |  | text |
| T1 | T1 | C2 | Vocabulary misuse rate | full sample | post-intervention | main | ✓ |  | 15 |  | 27 percentage points improvement |  |  | text |
| T1 | C2 |  | Industry-specific terminology error rate | full sample | post-intervention | reference | ✓ |  | 78 |  |  |  |  | text |
| T1 | T1 | C2 | Industry-specific terminology error rate | full sample | post-intervention | main | ✓ |  | 22 |  | 56 percentage points improvement |  |  | text |
| T1 | C2 |  | Logical coherence error rate | full sample | post-intervention | reference | ✓ |  | 39 |  |  |  |  | text |
| T1 | T1 | C2 | Logical coherence error rate | full sample | post-intervention | main | ✓ |  | 14 |  | 25 percentage points improvement |  |  | text |
| T1 | C2 |  | Format compliance error rate | full sample | post-intervention | reference | ✓ |  | 64 |  |  |  |  | text |
| T1 | T1 | C2 | Format compliance error rate | full sample | post-intervention | main | ✓ |  | 28 |  | 36 percentage points improvement |  |  | text |
| T1 | C2 |  | Cross-cultural expression error rate | full sample | post-intervention | reference | ✓ |  | 30 |  |  |  |  | text |
| T1 | T1 | C2 | Cross-cultural expression error rate | full sample | post-intervention | main | ✓ |  | 10 |  | 20 percentage points improvement |  |  | text |
| T1 | C2 |  | Confidence level errors in revision hesitation | full sample | post-intervention | reference | ✓ |  |  |  |  |  |  | text |
| T1 | T1 | C2 | Confidence level errors in revision hesitation | full sample | post-intervention | main | ✓ |  |  |  | 35% |  |  | text |
| T1 | C |  | Manual decision-making efficiency for error-strategy matching | full sample | post-test | reference | ✓ |  | 12 |  |  |  |  | text |
| T1 | T1 | C | Manual decision-making efficiency for error-strategy matching | full sample | post-test | main | ✓ |  | 3.4 |  | 72% |  |  | text |
| T1 | C |  | Overall teaching efficiency | full sample | post-test | reference | ✓ |  |  |  |  |  |  | text |
| T1 | T1 | C | Overall teaching efficiency | full sample | post-test | main | ✓ |  |  |  | 41.8% |  |  | text |
| T1 | C2 |  | Self-efficacy scale scores | full sample | post-test | reference | ✓ |  | 3.2 |  |  |  |  | text |
| T1 | T1 | C2 | Self-efficacy scale scores | full sample | post-test | main | ✓ |  | 3.8 |  | +19.4% |  | <0.05 | text |
| T1 | C2 |  | Format compliance | full sample | post-intervention | reference | ✓ |  | 64 |  |  |  |  | text |
| T1 | T1 | C2 | Format compliance | full sample | post-intervention | main | ✓ |  | 89 |  |  |  |  | text |
| T1 | C2 |  | Professional term usage | full sample | post-intervention | reference | ✓ |  | 3.2 |  |  |  |  | text |
| T1 | T1 | C2 | Professional term usage | full sample | post-intervention | main | ✓ |  | 12.1 |  | 2.8-fold increase |  |  | text |
| T1 | C2 |  | Writing accuracy | full sample | post-intervention | reference | ✓ |  | 52.6 | 7.8 |  |  |  | text |
| T1 | T1 | C2 | Writing accuracy | full sample | post-intervention | main | ✓ |  | 72.2 | 6.1 | 37.2% |  |  | text |
| T1 | C3 |  | Writing accuracy | full sample | post-intervention | reference | ✓ |  | 51.9 | 8.2 |  |  |  | text |
| T1 | C | C3 | Writing accuracy | full sample | post-intervention | main | ✓ |  | 58.4 | 7.5 | +12.5% |  |  | text |
| T1 | C3 |  | Professional term usage | full sample | post-intervention | reference | ✓ |  | 3.1 |  |  |  |  | text |
| T1 | C | C3 | Professional term usage | full sample | post-intervention | main | ✓ |  | 5.3 |  | 0.7-fold increase |  |  | text |
| T2 | C5 |  | F1 score in scenarios like professional term correction and format compliance verification | full sample |  | reference | ✓ | 2000 | 0.812 |  |  |  |  | text |
| T2 | T2 | C5 | F1 score in scenarios like professional term correction and format compliance verification | full sample |  | main | ✓ | 2000 | 0.926 |  |  |  | <0.001 | text |

### Checks: 8 failing, 50 warnings

- **fail** `tasks[0].arms` n_arm_exceeds_sample: sum of n_arm 2488 exceeds sample_size 244
- **fail** `tasks[0].results[9]` sign_disagrees: effect_value 32 has the opposite sign of mean difference -32
- **fail** `tasks[0].results[11]` sign_disagrees: effect_value 27 has the opposite sign of mean difference -27
- **fail** `tasks[0].results[13]` sign_disagrees: effect_value 56 has the opposite sign of mean difference -56
- **fail** `tasks[0].results[15]` sign_disagrees: effect_value 25 has the opposite sign of mean difference -25
- **fail** `tasks[0].results[17]` sign_disagrees: effect_value 36 has the opposite sign of mean difference -36
- **fail** `tasks[0].results[19]` sign_disagrees: effect_value 20 has the opposite sign of mean difference -20
- **fail** `tasks[1].arms` n_arm_exceeds_sample: sum of n_arm 4000 exceeds sample_size 244
- **warn** `tasks[0].results[0].stats:n` number_on_page_not_in_quote: n = 118 is on the cited page but not in the quote
- **warn** `tasks[0].results[1].stats:n` number_on_page_not_in_quote: n = 126 is on the cited page but not in the quote
- **warn** `tasks[0].results[2].stats:n` number_on_page_not_in_quote: n = 118 is on the cited page but not in the quote
- **warn** `tasks[0].results[3].stats:n` number_on_page_not_in_quote: n = 126 is on the cited page but not in the quote
- **info** `tasks[0].results[5].effect_value` sign_corrected: the sign of the percent change was corrected from the two arms' means (see result_notes)
- **info** `tasks[0].results[23].effect_value` sign_corrected: the sign of the percent change was corrected from the two arms' means (see result_notes)
- **info** `estimands[T1]` grid_gap: task T1: no estimand for T1 vs C on O_format_error
- **info** `estimands[T1]` grid_gap: task T1: no estimand for T1 vs C on O_vocab_misuse
- **info** `estimands[T1]` grid_gap: task T1: no estimand for T1 vs C on O_logic_error
- **info** `estimands[T1]` grid_gap: task T1: no estimand for T1 vs C on O_cultural_error
- **info** `estimands[T1]` grid_gap: task T1: no estimand for T1 vs C on O_term_error
- **info** `estimands[T1]` grid_gap: task T1: no estimand for T1 vs C on O_confidence_errors
- **info** `estimands[T1]` grid_gap: task T1: no estimand for T1 vs C on O_self_efficacy
- **info** `estimands[T1]` grid_gap: task T1: no estimand for T1 vs C on O_format_compliance
- **info** `estimands[T1]` grid_gap: task T1: no estimand for T1 vs C on O_grammar_error
- **info** `estimands[T1]` grid_gap: task T1: no estimand for T1 vs C2 on O_strategy_adoption
- **info** `estimands[T1]` grid_gap: task T1: no estimand for T1 vs C2 on O_correction_efficiency
- **info** `estimands[T1]` grid_gap: task T1: no estimand for T1 vs C2 on O_overall_teaching_eff
- **info** `estimands[T1]` grid_gap: task T1: no estimand for T1 vs C2 on O_decision_efficiency
- **info** `estimands[T1]` grid_gap: task T1: no estimand for T1 vs C3 on O_strategy_adoption
- **info** `estimands[T1]` grid_gap: task T1: no estimand for T1 vs C3 on O_correction_efficiency
- **info** `estimands[T1]` grid_gap: task T1: no estimand for T1 vs C3 on O_format_error
- **info** `estimands[T1]` grid_gap: task T1: no estimand for T1 vs C3 on O_overall_teaching_eff
- **info** `estimands[T1]` grid_gap: task T1: no estimand for T1 vs C3 on O_vocab_misuse
- **info** `estimands[T1]` grid_gap: task T1: no estimand for T1 vs C3 on O_logic_error
- **info** `estimands[T1]` grid_gap: task T1: no estimand for T1 vs C3 on O_accuracy
- **info** `estimands[T1]` grid_gap: task T1: no estimand for T1 vs C3 on O_cultural_error
- **info** `estimands[T1]` grid_gap: task T1: no estimand for T1 vs C3 on O_term_error
- **info** `estimands[T1]` grid_gap: task T1: no estimand for T1 vs C3 on O_confidence_errors
- **info** `estimands[T1]` grid_gap: task T1: no estimand for T1 vs C3 on O_term_usage
- **info** `estimands[T1]` grid_gap: task T1: no estimand for T1 vs C3 on O_self_efficacy
- **info** `estimands[T1]` grid_gap: task T1: no estimand for T1 vs C3 on O_decision_efficiency
- **info** `estimands[T1]` grid_gap: task T1: no estimand for T1 vs C3 on O_format_compliance
- **info** `estimands[T1]` grid_gap: task T1: no estimand for T1 vs C3 on O_grammar_error
- **info** `estimands[T1]` grid_gap: task T1: no estimand for T1 vs C4 on O_strategy_adoption
- **info** `estimands[T1]` grid_gap: task T1: no estimand for T1 vs C4 on O_correction_efficiency
- **info** `estimands[T1]` grid_gap: task T1: no estimand for T1 vs C4 on O_format_error
- **info** `estimands[T1]` grid_gap: task T1: no estimand for T1 vs C4 on O_overall_teaching_eff
- **info** `estimands[T1]` grid_gap: task T1: no estimand for T1 vs C4 on O_vocab_misuse
- **info** `estimands[T1]` grid_gap: task T1: no estimand for T1 vs C4 on O_logic_error
- **info** `estimands[T1]` grid_gap: task T1: no estimand for T1 vs C4 on O_accuracy
- **info** `estimands[T1]` grid_gap: task T1: no estimand for T1 vs C4 on O_confidence_errors
- **info** `estimands[T1]` grid_gap: task T1: no estimand for T1 vs C4 on O_term_usage
- **info** `estimands[T1]` grid_gap: task T1: no estimand for T1 vs C4 on O_self_efficacy
- **info** `estimands[T1]` grid_gap: task T1: no estimand for T1 vs C4 on O_decision_efficiency
- **info** `estimands[T1]` grid_gap: task T1: no estimand for T1 vs C4 on O_format_compliance
- **info** `estimands[T1]` grid_gap: task T1: no estimand for T1 vs C4 on O_grammar_error
- **warn** `estimates[est_E1]` pm_unlabelled: a ± value with no SD or SE label in the table: check which it is before it enters a standardised difference
- **warn** `estimates[est_E20]` pm_unlabelled: a ± value with no SD or SE label in the table: check which it is before it enters a standardised difference
- **warn** `estimates[est_E21]` pm_unlabelled: a ± value with no SD or SE label in the table: check which it is before it enters a standardised difference

## Stability across runs (primary vs r2)

- tasks: 2 of 2 aligned (2 in r2); arms 7 of 7; outcomes 15 of 16
- estimands: 21 in both runs, 1 only here, 7 only in r2
- estimates: 10 stable, 9 with a differing field, 1 without a counterpart in r2, 2 extra in r2
- design cells equal: study 13/14, tasks 7/8, arms 53/56
- design cells over 0 runs and the primary: 73 agree, 5 settled by a majority (uncertainty marker), 0 unsettled (for a coder)

Disagreements:

- `tasks[0].results[1]`: estimate est_E1: run r2 gives n_obs=244
- `tasks[0].results[3]`: estimate est_E2: run r2 gives n_obs=244
- `tasks[0].results[7]`: estimate est_E4: run r2 gives n_obs=244
- `tasks[0].results[23]`: estimate est_E15: run r2 gives mean_ref=12.0, effect_value=72.0
- `tasks[0].results[31]`: estimate est_E19: run r2 gives n_obs=126
- `tasks[0].results[33]`: estimate est_E20: run r2 gives n_obs=126
- `tasks[0].results[35]`: estimate est_E21: run r2 gives n_obs=118
- `tasks[0].results[37]`: estimate est_E22: run r2 gives n_obs=118
- `tasks[1].results[1]`: estimate est_E14: run r2 gives n_ref=None, n_treat=None, n_obs=2000
- `study.focus_topic_secondary`: () by 2 of 3 readings; also ('other',) (1)
- `tasks[0].soc_major_group`: 'not_applicable' by 2 of 3 readings; also 27 (1)
- `tasks[0].arms[4].sample_expertise`: 'expert' by 2 of 3 readings; also not_applicable (1)
- `tasks[1].arms[0].ai_role`: 'ai_alone' by 2 of 3 readings; also ai_only (1)
- `tasks[1].arms[1].ai_role`: 'ai_alone' by 2 of 3 readings; also ai_only (1)
