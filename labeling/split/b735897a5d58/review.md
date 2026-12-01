# Split extraction, a trial — Optimizing Vocational English Writing Teaching with Computer-Assisted Feedback: A Big Data Platform Approach (b735897a5d58)

Four passes run 2026-11-30 20:08 with gemini-3.1-pro-preview, prompt version db533ee319+884c340cb8; 55,606 input and 75,736 output tokens, about $1.02. ✓ = the quote was found on its page (✗ not found). The abstract was withheld.

## a. What the paper estimates

### Tasks

| id | name | description | sample | quote |
|---|---|---|---|---|
| T1 | Professional English writing task | Students completed professional English writing tasks over 16 weeks, receiving either algorithmic feedback or traditional manual correction. | 244 third-year Business English majors | p. 4 ✓ “This study adopted a randomized stratified controlled trial (RCT) to compare the intervention effects of two teaching modes. The experimental group relied on the self-developed VocWriteBench platform” |
| T2 | AI model error correction benchmark | An automated evaluation comparing the ProWritingBERT model against Grammarly on a test set of professional writing errors. | Test set of 2,000 professional writing errors | p. 5 ✓ “Comparative experiments (using a test set of 2,000 professional writing errors with the same distribution as Grammarly’s test set) demonstrated that our model achieved an F1 score of 0.926” |
| T3 | Teacher writing correction task | Teachers grading and providing feedback on student essays. | Teachers | p. 4 ✓ “The teacher correction efficiency refers to the average time (minutes per essay) required for teachers to complete individual writing task corrections” |

### Arms

| id | tasks | reference | control type | label | got | sample | n | n printed in | quote |
|---|---|---|---|---|---|---|---|---|---|
| C | T1 | yes | no_ai_concurrent | Control Group | Traditional manual correction mode without technical support | Business English majors | 118 | p. 4 ✓ “Control Group (n =118; pre-test writing score: M =61.9±9.1; Self-Efficacy Scale score: M =3.1±0.5).” | p. 4 ✓ “while the control group adopted the traditional manual correction mode without technical support.” |
| T1 | T1 |  |  | Experimental Group | VocWriteBench platform with intelligent feedback and strategy recommendation | Business English majors | 126 | p. 4 ✓ “Experimental Group (n=126; pre-test writing score: M =62.3±8.7; Self-Efficacy Scale score: M =3.2±0.6)” | p. 4 ✓ “The experimental group relied on the self-developed VocWriteBench platform, which integrated core modules such as learners’ digital portrait, intelligent feedback generation, and strategy recommendation algorithm” |
| C2 | T1 | yes | no_ai_prior | Pre-intervention | Before platform intervention | Students and trainees |  |  | p. 3 ✓ “By standardizing Z-score normalization on 9-dimensional data, we generated a “pre-intervention (blue) vs post-intervention (red)” radar chart” |
| C3 | T1 | yes | external_norm | Corporate benchmark | Ideal candidate profiles from corporate recruiters | Corporate benchmarks | 2000 | p. 3 ✓ “Using a corpus of 2,000 “ideal candidate” profiles” | p. 3 ✓ “Using a corpus of 2,000 “ideal candidate” profiles annotated by top 500 corporate recruiters, we established professional competency benchmarks” |
| C4 | T2 | yes | other_ai | Grammarly | Grammarly model | AI models |  |  | p. 5 ✓ “significantly outperforming Grammarly’s 0.812 (t=7.34, p<0.001). This improvement stems from the model’s reliance on industry-specific corpora” |
| T2 | T2 |  |  | ProWritingBERT | ProWritingBERT model | AI models |  |  | p. 5 ✓ “we developed a domain-tuned BERT model (ProWritingBERT). Building upon the general BERT architecture, we conducted domain-adaptive pre-training using 1.2 million JD job descriptions” |
| C5 | T3 | yes | no_ai_concurrent | Manual correction mode | Traditional manual correction mode | Teachers |  |  | p. 5 ✓ “reduced individual correction time from 12.5 minutes in the control group to 4.0 minutes” |
| T3 | T3 |  |  | Automated preprocessing | VocWriteBench platform with automated preprocessing | Teachers |  |  | p. 5 ✓ “/professional layer stratégical layer) VocWriteBench platform (including pre-annotated grammar errors and automatic term matching scoring), the experimental group reduced individual correction time” |

### Outcomes

| id | measure | unit | better | class | kind | finding type | measured on | how measured | quote |
|---|---|---|---|---|---|---|---|---|---|
| O_acc | Standardized scores for writing accuracy | score (0-100) | up | performance | rating | productivity_quality | output | composite metric combining grammatical error density and lexical misuse rate | p. 4 ✓ “The standardized scores for writing accuracy were calculated using a composite metric combining grammatical error density (errors per 100 words) and lexical misuse rate” |
| O_term | Professional term usage | terms per text | up | performance | output_count | productivity_time (from the kind; the model said productivity_quality) | output | frequency of core terms extracted from the JD corpus | p. 4 ✓ “The usage of professional terms was quantified using a “post-intervention vs. pre-intervention” ratio, based on the frequency of core terms” |
| O_eff | Self-efficacy scale score | score (1-5) | up | subjective |  | secondary_outcome | worker | self-efficacy scale | p. 6 ✓ “self-efficacy scale scores rise from 3.2 to 3.8 (+19.4%, p<0.05), validating the practical value” |
| O_gram | Grammar error rate | percentage | down | performance | error_count | productivity_quality | output | error data inversion from writing tasks | p. 3 ✓ “-Grammar error rate decreased from 52% to 20% (32 percentage points improvement)” |
| O_vocab | Vocabulary misuse rate | percentage | down | performance | error_count | productivity_quality | output | error data inversion | p. 3 ✓ “-Vocabulary misuse rate reduced from 42% to 15% (27 percentage points improvement)” |
| O_ind_term | Industry-specific terminology error rate | percentage | down | performance | error_count | productivity_quality | output | error data inversion | p. 3 ✓ “-Industry-specific terminology error rate decreased from 78% to 22% (56 percentage points improvement)” |
| O_logic | Logical coherence error rate | percentage | down | performance | error_count | productivity_quality | output | error data inversion | p. 3 ✓ “-Logical coherence error rate decreased from 39% to 14% (25 percentage points improvement)” |
| O_format | Format compliance error rate | percentage | down | performance | error_count | productivity_quality | output | error data inversion | p. 3 ✓ “-Format compliance error rate decreased from 64% to 28% (36 percentage points improvement)” |
| O_cross | Cross-cultural expression error rate | percentage | down | performance | error_count | productivity_quality | output | error data inversion | p. 3 ✓ “-Cross-cultural expression error rate decreased from 30% to 10% (20 percentage points improvement)” |
| O_conf | Confidence level errors in revision hesitation | percentage | down | performance | other | productivity_quality | worker | revision hesitation metrics | p. 3 ✓ “-Confidence level errors in revision hesitation were reduced by 35% post-intervention” |
| O_format_comp | Format compliance | percentage | up | performance | completion_share | productivity_time (from the kind; the model said productivity_quality) | output | platform compliance checker | p. 5 ✓ “Post-experiment analysis shows students’ professional terminology usage increased by 2.8 times (5.2 sessions), while format compliance rose from 64% to 89%.” |
| O_adopt | Adoption rate of teaching strategies | percentage | up | behaviour |  | adoption_usage | worker | natural adoption versus algorithmic recommendation adoption behaviors | p. 5 ✓ “demonstrated a 53% increase in overall adoption rate of algorithmic recommendation strategies” |
| O_f1 | F1 score | score | up | performance | other | productivity_quality | output | comparison with test set annotations | p. 5 ✓ “achieved an F1 score of 0.926 in scenarios like professional term correction” |
| O_time | Individual correction time | minutes per essay | down | performance | duration | productivity_time | worker | average time required for teachers to complete individual writing task corrections | p. 5 ✓ “reduced individual correction time from 12.5 minutes in the control group to 4.0 minutes, achieving a 68% time-saving.” |
| O_eff2 | Manual decision-making time for error-strategy matching | minutes per essay | down | performance | duration | productivity_time | worker | time to match errors to strategies manually | p. 6 ✓ “boosting manual decision-making efficiency for error-strategy matching by 72% (from 12 minutes per essay to 3.4 minutes per essay).” |
| O_teach_eff | Overall teaching efficiency | percentage | up | performance | other | productivity_time | worker | composite metrics measuring time cost and strategy effectiveness | p. 6 ✓ “Through composite metrics measuring time cost and strategy effectiveness, overall teaching efficiency improves by 41.8%” |

### Estimands

| id | task | arm vs ref | outcome | subgroup | horizon | contrast | estimand type | exhibits | statement | quote |
|---|---|---|---|---|---|---|---|---|---|---|
| E1 | T1 | T1 vs C | O_acc | full sample | post-test | ai_vs_no_ai |  |  | In Professional English writing task, Arm A_T1_T versus Arm A_T1_C on Standardized scores for writing accuracy, at post-test. | p. 4 ✓ “significantly outperforming the control group’s improvement of +12.5% (pre-test mean=51.9±8.2 vs post-test mean =58.4±7.5).” |
| E1b | T1 | T1 vs C2 | O_acc | full sample | post-test | pre_vs_post |  |  | In Professional English writing task, Arm A_T1_T versus Arm A_T1_Pre on Standardized scores for writing accuracy, at post-test. | p. 4 ✓ “Experimental Group: Post-test scores increased by 37.2% compared to pre-test (pre-test mean=52.6±7.8 vs post-test mean =72.2±6.1)” |
| E2 | T1 | T1 vs C | O_term | full sample | post-test | ai_vs_no_ai |  |  | In Professional English writing task, Arm A_T1_T versus Arm A_T1_C on Professional term usage, at post-test. | p. 4 ✓ “significantly surpassing the control group’s 0.7-fold increase (pre-test M =3.1 vs. post-test M =5.3).” |
| E2b | T1 | T1 vs C2 | O_term | full sample | post-test | pre_vs_post |  |  | In Professional English writing task, Arm A_T1_T versus Arm A_T1_Pre on Professional term usage, at post-test. | p. 4 ✓ “The experimental group demonstrated a 2.8-fold increase in professional term usage compared to the pre-test” |
| E3 | T1 | T1 vs C2 | O_eff | full sample |  | pre_vs_post |  |  | In Professional English writing task, Arm A_T1_T versus Arm A_T1_Pre on Self-efficacy scale score. | p. 6 ✓ “self-efficacy scale scores rise from 3.2 to 3.8 (+19.4%, p<0.05), validating the practical value” |
| E4 | T1 | T1 vs C2 | O_gram | full sample |  | pre_vs_post |  | Figure 1 | In Professional English writing task, Arm A_T1_T versus Arm A_T1_Pre on Grammar error rate. | p. 3 ✓ “-Grammar error rate decreased from 52% to 20% (32 percentage points improvement)” |
| E5 | T1 | T1 vs C2 | O_vocab | full sample |  | pre_vs_post |  | Figure 1 | In Professional English writing task, Arm A_T1_T versus Arm A_T1_Pre on Vocabulary misuse rate. | p. 3 ✓ “-Vocabulary misuse rate reduced from 42% to 15% (27 percentage points improvement)” |
| E6 | T1 | T1 vs C2 | O_ind_term | full sample |  | pre_vs_post |  | Figure 1 | In Professional English writing task, Arm A_T1_T versus Arm A_T1_Pre on Industry-specific terminology error rate. | p. 3 ✓ “-Industry-specific terminology error rate decreased from 78% to 22% (56 percentage points improvement)” |
| E7 | T1 | T1 vs C2 | O_logic | full sample |  | pre_vs_post |  | Figure 1 | In Professional English writing task, Arm A_T1_T versus Arm A_T1_Pre on Logical coherence error rate. | p. 3 ✓ “-Logical coherence error rate decreased from 39% to 14% (25 percentage points improvement)” |
| E8 | T1 | T1 vs C2 | O_format | full sample |  | pre_vs_post |  | Figure 1 | In Professional English writing task, Arm A_T1_T versus Arm A_T1_Pre on Format compliance error rate. | p. 3 ✓ “-Format compliance error rate decreased from 64% to 28% (36 percentage points improvement)” |
| E9 | T1 | T1 vs C2 | O_cross | full sample |  | pre_vs_post |  | Figure 1 | In Professional English writing task, Arm A_T1_T versus Arm A_T1_Pre on Cross-cultural expression error rate. | p. 3 ✓ “-Cross-cultural expression error rate decreased from 30% to 10% (20 percentage points improvement)” |
| E10 | T1 | T1 vs C2 | O_conf | full sample |  | pre_vs_post |  | Figure 1 | In Professional English writing task, Arm A_T1_T versus Arm A_T1_Pre on Confidence level errors in revision hesitation. | p. 3 ✓ “-Confidence level errors in revision hesitation were reduced by 35% post-intervention” |
| E11 | T1 | T1 vs C2 | O_ind_term | Technical trainees |  | pre_vs_post |  |  | In Professional English writing task, Arm A_T1_T versus Arm A_T1_Pre on Industry-specific terminology error rate, for Technical trainees. | p. 3 ✓ “Their error rate in terminology reached 78% before intervention... which improved to 22% post-intervention.” |
| E12 | T1 | C2 vs C3 | O_ind_term | Technical trainees | pre-intervention | vs_benchmark |  |  | In Professional English writing task, Arm A_T1_Pre versus Arm A_T1_Bench on Industry-specific terminology error rate, for Technical trainees, at pre-intervention. | p. 3 ✓ “showing significant **-level deviation from the benchmark” |
| E13 | T1 | T1 vs C2 | O_cross | Liberal arts trainees |  | pre_vs_post |  |  | In Professional English writing task, Arm A_T1_T versus Arm A_T1_Pre on Cross-cultural expression error rate, for Liberal arts trainees. | p. 3 ✓ “Cultural errors initially stood at 30%... but dropped to 10% post-intervention, eliminating the gap.” |
| E14 | T1 | C2 vs C3 | O_cross | Liberal arts trainees | pre-intervention | vs_benchmark |  |  | In Professional English writing task, Arm A_T1_Pre versus Arm A_T1_Bench on Cross-cultural expression error rate, for Liberal arts trainees, at pre-intervention. | p. 3 ✓ “Cultural errors initially stood at 30%, significantly higher than the benchmark by 5% (p<0.05)” |
| E15 | T1 | T1 vs C2 | O_format_comp | full sample |  | pre_vs_post |  |  | In Professional English writing task, Arm A_T1_T versus Arm A_T1_Pre on Format compliance. | p. 5 ✓ “while format compliance rose from 64% to 89%.” |
| E18 | T1 | T1 vs C | O_adopt | full sample |  | ai_vs_no_ai |  |  | In Professional English writing task, Arm A_T1_T versus Arm A_T1_C on Adoption rate of teaching strategies. | p. 5 ✓ “demonstrated a 53% increase in overall adoption rate of algorithmic recommendation strategies” |
| E19 | T1 | T1 vs C | O_adopt | Professional layer |  | ai_vs_no_ai |  | Figure 2 | In Professional English writing task, Arm A_T1_T versus Arm A_T1_C on Adoption rate of teaching strategies, for Professional layer. | p. 5 ✓ “the platform’s dynamic industry corpus significantly improved precision, boosting adoption rates by 26.2%.” |
| E20 | T1 | T1 vs C | O_adopt | Strategical layer |  | ai_vs_no_ai |  | Figure 2 | In Professional English writing task, Arm A_T1_T versus Arm A_T1_C on Adoption rate of teaching strategies, for Strategical layer. | p. 5 ✓ “platform delivered challenging tasks to high-performing learners, activating an additional 25.3% adoption rate growth.” |
| E21 | T1 | T1 vs C | O_adopt | Basic layer |  | ai_vs_no_ai |  | Figure 2 | In Professional English writing task, Arm A_T1_T versus Arm A_T1_C on Adoption rate of teaching strategies, for Basic layer. | p. 5 ✓ “The algorithm’s efficiency enhancement only achieved marginal improvement (+7.2%).” |
| E16 | T2 | T2 vs C4 | O_f1 | full sample |  | ai_vs_ai |  |  | In AI model error correction benchmark, Arm A_T2_T versus Arm A_T2_C on F1 score. | p. 5 ✓ “achieved an F1 score of 0.926 in scenarios like professional term correction... significantly outperforming Grammarly’s 0.812” |
| E17 | T3 | T3 vs C5 | O_time | full sample |  | ai_vs_no_ai |  |  | In Teacher writing correction task, Arm A_T3_T versus Arm A_T3_C on Individual correction time. | p. 5 ✓ “the experimental group reduced individual correction time from 12.5 minutes in the control group to 4.0 minutes” |
| E24 | T3 | T3 vs C5 | O_eff2 | full sample |  | ai_vs_no_ai |  |  | In Teacher writing correction task, Arm A_T3_T versus Arm A_T3_C on Manual decision-making time for error-strategy matching. | p. 6 ✓ “boosting manual decision-making efficiency for error-strategy matching by 72% (from 12 minutes per essay to 3.4 minutes per essay).” |
| E25 | T3 | T3 vs C5 | O_teach_eff | full sample |  | ai_vs_no_ai |  |  | In Teacher writing correction task, Arm A_T3_T versus Arm A_T3_C on Overall teaching efficiency. | p. 6 ✓ “Through composite metrics measuring time cost and strategy effectiveness, overall teaching efficiency improves by 41.8%” |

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
- p. 5 ✓ “Through automated preprocessing via the VocWriteBench platform (including pre-annotated grammar errors and automatic term matching scoring), the experimental group reduced individual correction time from 12.5 minutes in the control group to 4.0 minutes, achieving a 68% time-saving.” — Reduction in single-essay correction time and total time-saving rate.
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

### E1 — In Professional English writing task, Arm A_T1_T versus Arm A_T1_C on Standardized scores for writing accuracy, at post-test.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_E1 | main | text | Independent samples t-test |  | 58.4 | 7.5 |  |  |  |  | 1.23 | 1.23 | standardized_difference | SDs |  |  |  | <0.001 |  |  | p. 4 ✓ “Independent samples t-tests demonstrated highly significant inter-group differences (p<0.001, Cohen’s d=1.23, large effect size)” |  |

*Why est_E1 is the main estimate:* Cohen's d is reported in the text as the primary effect size for the main T vs C comparison.

### E1b — In Professional English writing task, Arm A_T1_T versus Arm A_T1_Pre on Standardized scores for writing accuracy, at post-test.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_E1b | main | text | Pre-post comparison |  | 52.6 | 7.8 |  | 72.2 | 6.1 |  | 37.2% | 37.2 | percent_change | percent |  |  |  |  |  |  | p. 4 ✓ “Experimental Group: Post-test scores increased by 37.2% compared to pre-test (pre-test mean=52.6±7.8 vs post-test mean =72.2±6.1)” |  |

*Why est_E1b is the main estimate:* Reported in text as main outcome improvement.

### E2 — In Professional English writing task, Arm A_T1_T versus Arm A_T1_C on Professional term usage, at post-test.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_E2 | main | text | Independent samples t-test |  | 5.3 |  |  |  |  |  | 0.97 | 0.97 | standardized_difference | SDs |  |  |  | 0.003 |  |  | p. 4 ✓ “This highly significant inter-group difference (p =0.003, Cohen’s d =0.97, large effect size)” |  |

*Why est_E2 is the main estimate:* Cohen's d is reported in the text as the primary effect size for this comparison.

### E2b — In Professional English writing task, Arm A_T1_T versus Arm A_T1_Pre on Professional term usage, at post-test.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_E2b | main | text | Pre-post comparison |  | 3.2 |  |  | 12.1 |  |  | 2.8 | 2.8 | ratio | fold |  |  |  |  |  |  | p. 4 ✓ “The experimental group demonstrated a 2.8-fold increase in professional term usage compared to the pre-test (M =3.2 terms per text vs. post-test M=12.1 terms per text)” |  |

*Why est_E2b is the main estimate:* Reported in text as main outcome improvement for term usage.

### E3 — In Professional English writing task, Arm A_T1_T versus Arm A_T1_Pre on Self-efficacy scale score.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_E3 | main | text | Pre-post comparison |  | 3.2 |  |  | 3.8 |  |  | +19.4% | 19.4 | percent_change | percent |  |  |  | <0.05 |  |  | p. 6 ✓ “self-efficacy scale scores rise from 3.2 to 3.8 (+19.4%, p<0.05)” |  |

*Why est_E3 is the main estimate:* Reported in text as the result for self-efficacy.

### E4 — In Professional English writing task, Arm A_T1_T versus Arm A_T1_Pre on Grammar error rate.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_E4 | main | text | Pre-post comparison |  | 52.0 |  |  | 20.0 |  |  | 32 | 32.0 | mean_difference | percentage points |  |  |  |  |  |  | p. 3 ✓ “-Grammar error rate decreased from 52% to 20% (32 percentage points improvement)” |  |

*Why est_E4 is the main estimate:* Reported in text.

### E5 — In Professional English writing task, Arm A_T1_T versus Arm A_T1_Pre on Vocabulary misuse rate.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_E5 | main | text | Pre-post comparison |  | 42.0 |  |  | 15.0 |  |  | 27 | 27.0 | mean_difference | percentage points |  |  |  |  |  |  | p. 3 ✓ “-Vocabulary misuse rate reduced from 42% to 15% (27 percentage points improvement)” |  |

*Why est_E5 is the main estimate:* Reported in text.

### E6 — In Professional English writing task, Arm A_T1_T versus Arm A_T1_Pre on Industry-specific terminology error rate.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_E6 | main | text | Pre-post comparison |  | 78.0 |  |  | 22.0 |  |  | 56 | 56.0 | mean_difference | percentage points |  |  |  |  |  |  | p. 3 ✓ “-Industry-specific terminology error rate decreased from 78% to 22% (56 percentage points improvement)” |  |

*Why est_E6 is the main estimate:* Reported in text.

### E7 — In Professional English writing task, Arm A_T1_T versus Arm A_T1_Pre on Logical coherence error rate.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_E7 | main | text | Pre-post comparison |  | 39.0 |  |  | 14.0 |  |  | 25 | 25.0 | mean_difference | percentage points |  |  |  |  |  |  | p. 3 ✓ “-Logical coherence error rate decreased from 39% to 14% (25 percentage points improvement)” |  |

*Why est_E7 is the main estimate:* Reported in text.

### E8 — In Professional English writing task, Arm A_T1_T versus Arm A_T1_Pre on Format compliance error rate.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_E8 | main | text | Pre-post comparison |  | 64.0 |  |  | 28.0 |  |  | 36 | 36.0 | mean_difference | percentage points |  |  |  |  |  |  | p. 3 ✓ “-Format compliance error rate decreased from 64% to 28% (36 percentage points improvement)” |  |

*Why est_E8 is the main estimate:* Reported in text.

### E9 — In Professional English writing task, Arm A_T1_T versus Arm A_T1_Pre on Cross-cultural expression error rate.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_E9 | main | text | Pre-post comparison |  | 30.0 |  |  | 10.0 |  |  | 20 | 20.0 | mean_difference | percentage points |  |  |  |  |  |  | p. 3 ✓ “-Cross-cultural expression error rate decreased from 30% to 10% (20 percentage points improvement)” |  |

*Why est_E9 is the main estimate:* Reported in text.

### E10 — In Professional English writing task, Arm A_T1_T versus Arm A_T1_Pre on Confidence level errors in revision hesitation.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_E10 | main | text | Pre-post comparison |  |  |  |  |  |  |  | 35% | 35.0 | percent_change | percent |  |  |  |  |  |  | p. 3 ✓ “-Confidence level errors in revision hesitation were reduced by 35% post-intervention” |  |

*Why est_E10 is the main estimate:* Reported in text.

### E11 — In Professional English writing task, Arm A_T1_T versus Arm A_T1_Pre on Industry-specific terminology error rate, for Technical trainees.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_E11 | main | text | Pre-post comparison |  | 78.0 |  |  | 22.0 |  |  |  |  |  |  |  |  |  |  |  |  | p. 3 ✓ “Their error rate in terminology reached 78% before intervention, [ 5] showing significant **-level deviation from the benchmark, which improved to 22% post-intervention.” |  |

*Why est_E11 is the main estimate:* Reported in text for this subgroup.

### E12 — In Professional English writing task, Arm A_T1_Pre versus Arm A_T1_Bench on Industry-specific terminology error rate, for Technical trainees, at pre-intervention.

*No estimate mapped.*

### E13 — In Professional English writing task, Arm A_T1_T versus Arm A_T1_Pre on Cross-cultural expression error rate, for Liberal arts trainees.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_E13 | main | text | Pre-post comparison |  | 30.0 |  |  | 10.0 |  |  |  |  |  |  |  |  |  |  |  |  | p. 3 ✓ “Cultural errors initially stood at 30%, significantly higher than the benchmark by 5% (p<0.05), but dropped to 10% post-intervention, eliminating the gap.” |  |

*Why est_E13 is the main estimate:* Reported in text for this subgroup.

### E14 — In Professional English writing task, Arm A_T1_Pre versus Arm A_T1_Bench on Cross-cultural expression error rate, for Liberal arts trainees, at pre-intervention.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_E14 | main | text | Compared against benchmark |  |  |  |  | 30.0 |  |  | 5% | 5.0 | mean_difference | % |  |  |  | <0.05 |  |  | p. 3 ✓ “Cultural errors initially stood at 30%, significantly higher than the benchmark by 5% (p<0.05)” |  |

*Why est_E14 is the main estimate:* Reported in text as deviation from benchmark.

### E15 — In Professional English writing task, Arm A_T1_T versus Arm A_T1_Pre on Format compliance.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_E15 | main | text | Pre-post comparison |  | 64.0 |  |  | 89.0 |  |  |  |  |  |  |  |  |  |  |  |  | p. 5 ✓ “while format compliance rose from 64% to 89%.” |  |

*Why est_E15 is the main estimate:* Reported in text.

### E18 — In Professional English writing task, Arm A_T1_T versus Arm A_T1_C on Adoption rate of teaching strategies.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_E18 | main | text | A/B test |  |  |  |  |  |  |  | 53% | 53.0 | percent_change | percent |  |  |  |  |  |  | p. 5 ✓ “The A/B test based on the two-dimensional adaptation model (Equation 4.2) (Experimental Group n =126, Control Group n =118, Strategy Recommendation as the sole variable) demonstrated a 53% increase in overall adoption rate of algorithmic recommendation strategies (Occupational Level + 26.2%, Strategy Level + 25.3%), with mid-to-high-level strategies (Occupational/Strategy Level) showing over 25% adoption growth.” |  |

*Why est_E18 is the main estimate:* Reported in text as main finding for adoption rate.

### E19 — In Professional English writing task, Arm A_T1_T versus Arm A_T1_C on Adoption rate of teaching strategies, for Professional layer.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_E19 | main | text | A/B test |  |  |  |  |  |  |  | 26.2% | 26.2 | mean_difference | % |  |  |  |  |  |  | p. 5 ✓ “While traditional methods required teachers to manually review 1.2 million JD.com corpora to identify “industry-specific phrase gaps, ” the platform’s dynamic industry corpus significantly improved precision, boosting adoption rates by 26.2%.” |  |

*Why est_E19 is the main estimate:* Reported in text for this layer.

### E20 — In Professional English writing task, Arm A_T1_T versus Arm A_T1_C on Adoption rate of teaching strategies, for Strategical layer.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_E20 | main | text | A/B test |  |  |  |  |  |  |  | 25.3% | 25.3 | mean_difference | % |  |  |  |  |  |  | p. 5 ✓ “Leveraging metaphor detection models (Section 4.2, GPT-4 few-shot training) and learner confidence profiles (Section 4.1), the platform delivered challenging tasks to high-performing learners, activating an additional 25.3% adoption rate growth.” |  |

*Why est_E20 is the main estimate:* Reported in text for this layer.

### E21 — In Professional English writing task, Arm A_T1_T versus Arm A_T1_C on Adoption rate of teaching strategies, for Basic layer.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_E21 | main | text | A/B test |  |  |  |  |  |  |  | +7.2% | 7.2 | mean_difference | % |  |  |  |  |  |  | p. 5 ✓ “The algorithm’s efficiency enhancement only achieved marginal improvement (+7.2%).” |  |

*Why est_E21 is the main estimate:* Reported in text for this layer.

### E16 — In AI model error correction benchmark, Arm A_T2_T versus Arm A_T2_C on F1 score.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_E16 | main | text | Automated evaluation against Grammarly |  | 0.812 |  |  | 0.926 |  | 2000 |  |  |  |  |  |  |  | <0.001 | t=7.34 |  | p. 5 ✓ “Comparative experiments (using a test set of 2,000 professional writing errors with the same distribution as Grammarly’s test set) demonstrated that our model achieved an F1 score of 0.926 in scenarios like professional term correction (e.g., [ 10] misuse of stakeholder alignment) and format compliance verification, significantly outperforming Grammarly’s 0.812 (t=7.34, p<0.001).” |  |

*Why est_E16 is the main estimate:* Reported as the primary result for benchmark task.

### E17 — In Teacher writing correction task, Arm A_T3_T versus Arm A_T3_C on Individual correction time.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_E17 | main | text | Efficiency comparison |  | 12.5 |  |  | 4.0 |  |  | 68% | 68.0 | percent_change | percent |  |  |  |  |  |  | p. 5 ✓ “Through automated preprocessing via the VocWriteBench platform (including pre-annotated grammar errors and automatic term matching scoring), the experimental group reduced individual correction time from 12.5 minutes in the control group to 4.0 minutes, achieving a 68% time-saving.” |  |

*Why est_E17 is the main estimate:* Reported in text.

### E24 — In Teacher writing correction task, Arm A_T3_T versus Arm A_T3_C on Manual decision-making time for error-strategy matching.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_E24 | main | text | Efficiency comparison |  | 12.0 |  |  | 3.4 |  |  | 72% | 72.0 | percent_change | percent |  |  |  |  |  |  | p. 6 ✓ “By integrating Spark stream processing (real-time process data analysis), intelligent feedback generation (multi-strategy collaborative model), and reinforcement learning recommendation algorithms, it reduces teachers’ grading time by 68% (from 12.5 minutes per essay to 4.0 minutes, 5.2 sessions) while boosting manual decision-making efficiency for error-strategy matching by 72% (from 12 minutes per essay to 3.4 minutes per essay).” |  |

*Why est_E24 is the main estimate:* Reported in text.

### E25 — In Teacher writing correction task, Arm A_T3_T versus Arm A_T3_C on Overall teaching efficiency.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_E25 | main | text | Efficiency comparison |  |  |  |  |  |  |  | 41.8% | 41.8 | percent_change | percent |  |  |  |  |  |  | p. 6 ✓ “Through composite metrics measuring time cost and strategy effectiveness, overall teaching efficiency improves by 41.8%, breaking through the efficiency bottleneck of traditional manual grading.” |  |

*Why est_E25 is the main estimate:* Reported in text.

### Estimands without a number

- E12: The text states 'showing significant **-level deviation from the benchmark' but does not print the benchmark error rate or the actual effect size.

### Effect estimates in the exhibits that belong to no estimand

- text, page 4, 'the control group’s improvement of +12.5% (pre-test mean=51.9±8.2 vs post-test mean =58.4±7.5)': Control group vs Pre-test on Standardized scores for writing accuracy
- text, page 4, 'the control group’s 0.7-fold increase (pre-test M =3.1 vs. post-test M =5.3)': Control group vs Pre-test on Professional term usage
- text, page 6, 'grammatical error density decreases by 37.2%': Pre-post on grammatical error density (potentially reusing the 37.2% figure from writing accuracy scores)

## d. Study, task and arm variables

| field | value |
|---|---|
| scale | "micro" (p. 4 ✓) |
| research_design | "field_rct" (p. 4 ✓) |
| identification_strategy | "random_assignment" (p. 4 ✓) |
| experimental_design | "across_person" (p. 4 ✓) |
| unit_of_analysis | "individual" (p. 4 ✓) |
| data_source | ["experimental_data", "job_postings"] (p. 4 ✓) |
| period_start_year | 2023 (p. 4 ✓) |
| period_start_month | 9 |
| period_end_year | 2024 (p. 4 ✓) |
| period_end_month | 7 |
| sample_size | 244 (p. 4 ✓) |
| preregistered | "not_stated" |
| preregistration_id | null |
| also_reported_in | null |
| incentivized | "not_stated" |
| focus_topic | "productivity" (p. 6 ✓) |
| focus_topic_secondary | [] |
| focus_dimension | ["supply"] (p. 6 ✓) |
| study_notes | null |

### Task T1

| field | value |
|---|---|
| task_id | "T1" |
| task_name | "Professional English writing tasks" |
| task_label | "writing_editing" (p. 4 ✓) |
| soc_major_group | "not_applicable" (p. 4 ✓) |
| task_structure | "open_ended" (p. 4 ✓) |
| task_embodiment | "remote" (p. 4 ✓) |
| task_notes | "Students completed professional writing tasks in a 16-week course." |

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
| countries | ["China"] (p. 4 ✓) |
| n_arm | 118 (p. 4 ✓) |
| arm_description | "Traditional manual correction mode without technical support" (p. 4 ✓) |
| arm_notes | null |
| ai_model | null |
| ai_role | "none" (p. 4 ✓) |
| ai_use_required | null |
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
| countries | ["China"] (p. 4 ✓) |
| n_arm | 126 (p. 4 ✓) |
| arm_description | "VocWriteBench platform with intelligent feedback and strategy recommendation" (p. 4 ✓) |
| arm_notes | null |
| ai_model | "VocWriteBench platform" (p. 4 ✓) |
| ai_role | "ai_review" (p. 4 ✓) |
| ai_use_required | "required" (p. 4 ✓) |
| is_agentic | false (p. 4 ✓) |
| ai_measure | "experimental_access" (p. 4 ✓) |

**Arm C2**

| field | value |
|---|---|
| arm_id | "C2" |
| arm_label | "Pre-intervention" |
| is_baseline | true |
| control_type | "no_ai_prior" (p. 3 ✓) |
| sample_population | "third-year Business English majors" (p. 4 ✓) |
| sample_population_type | "students" (p. 4 ✓) |
| sample_expertise | "intermediate" (p. 4 ✓) |
| sample_representativeness | "non_representative_sample" (p. 4 ✓) |
| countries | ["China"] (p. 4 ✓) |
| n_arm | null (p. 3 ✓) |
| arm_description | "Before platform intervention" (p. 3 ✓) |
| arm_notes | null |
| ai_model | null |
| ai_role | "none" (p. 4 ✓) |
| ai_use_required | null |
| is_agentic | null |
| ai_measure | null |

**Arm C3**

| field | value |
|---|---|
| arm_id | "C3" |
| arm_label | "Corporate benchmark" |
| is_baseline | true |
| control_type | "external_norm" (p. 3 ✓) |
| sample_population | "ideal candidate profiles annotated by corporate recruiters" (p. 3 ✓) |
| sample_population_type | "professionals_in_domain" (p. 3 ✓) |
| sample_expertise | "expert" (p. 3 ✓) |
| sample_representativeness | "non_representative_sample" (p. 3 ✓) |
| countries | ["online, unspecified"] (p. 3 ✓) |
| n_arm | 2000 (p. 3 ✓) |
| arm_description | "Ideal candidate profiles from corporate recruiters" (p. 3 ✓) |
| arm_notes | null |
| ai_model | null |
| ai_role | "none" (p. 3 ✓) |
| ai_use_required | null |
| is_agentic | null |
| ai_measure | null |

### Task T2

| field | value |
|---|---|
| task_id | "T2" |
| task_name | "Professional writing error correction benchmark" |
| task_label | null |
| soc_major_group | "not_applicable" (p. 5 ✓) |
| task_structure | "closed" (p. 5 ✓) |
| task_embodiment | "remote" (p. 5 ✓) |
| task_notes | "AI models compared on a test set of errors." |

**Arm C4**

| field | value |
|---|---|
| arm_id | "C4" |
| arm_label | "Grammarly" |
| is_baseline | true |
| control_type | "other_ai" (p. 5 ✓) |
| sample_population | "AI models" (p. 5 ✓) |
| sample_population_type | "ai_alone" (p. 5 ✓) |
| sample_expertise | "not_applicable" (p. 5 ✓) |
| sample_representativeness | "non_representative_sample" (p. 5 ✓) |
| countries | ["online, unspecified"] (p. 5 ✓) |
| n_arm | null (p. 5 ✓) |
| arm_description | "Grammarly model" (p. 5 ✓) |
| arm_notes | null |
| ai_model | "Grammarly" (p. 5 ✓) |
| ai_role | "ai_only" (p. 5 ✓) |
| ai_use_required | "required" (p. 5 ✓) |
| is_agentic | false (p. 5 ✓) |
| ai_measure | "experimental_access" (p. 5 ✓) |

**Arm T2**

| field | value |
|---|---|
| arm_id | "T2" |
| arm_label | "ProWritingBERT" |
| is_baseline | false |
| control_type | null (p. 5 ✓) |
| sample_population | "AI models" (p. 5 ✓) |
| sample_population_type | "ai_alone" (p. 5 ✓) |
| sample_expertise | "not_applicable" (p. 5 ✓) |
| sample_representativeness | "non_representative_sample" (p. 5 ✓) |
| countries | ["online, unspecified"] (p. 5 ✓) |
| n_arm | null (p. 5 ✓) |
| arm_description | "ProWritingBERT model" (p. 5 ✓) |
| arm_notes | null |
| ai_model | "ProWritingBERT" (p. 5 ✓) |
| ai_role | "ai_only" (p. 5 ✓) |
| ai_use_required | "required" (p. 5 ✓) |
| is_agentic | false (p. 5 ✓) |
| ai_measure | "experimental_access" (p. 5 ✓) |

### Task T3

| field | value |
|---|---|
| task_id | "T3" |
| task_name | "Teacher writing correction task" |
| task_label | "evaluating_classifying" (p. 4 ✓) |
| soc_major_group | "25" (p. 4 ✓) |
| task_structure | "open_ended" (p. 4 ✓) |
| task_embodiment | "remote" (p. 4 ✓) |
| task_notes | "Teachers reviewing essays with and without platform assistance." |

**Arm C5**

| field | value |
|---|---|
| arm_id | "C5" |
| arm_label | "Manual correction mode" |
| is_baseline | true |
| control_type | "no_ai_concurrent" (p. 5 ✓) |
| sample_population | "teachers" (p. 4 ✓) |
| sample_population_type | "professionals_in_domain" (p. 4 ✓) |
| sample_expertise | "expert" (p. 4 ✓) |
| sample_representativeness | "non_representative_sample" (p. 4 ✓) |
| countries | ["China"] (p. 4 ✓) |
| n_arm | null (p. 5 ✓) |
| arm_description | "Traditional manual correction mode" (p. 5 ✓) |
| arm_notes | null |
| ai_model | null |
| ai_role | "none" (p. 5 ✓) |
| ai_use_required | null |
| is_agentic | null |
| ai_measure | null |

**Arm T3**

| field | value |
|---|---|
| arm_id | "T3" |
| arm_label | "Automated preprocessing" |
| is_baseline | false |
| control_type | null (p. 5 ✓) |
| sample_population | "teachers" (p. 4 ✓) |
| sample_population_type | "professionals_in_domain" (p. 4 ✓) |
| sample_expertise | "expert" (p. 4 ✓) |
| sample_representativeness | "non_representative_sample" (p. 4 ✓) |
| countries | ["China"] (p. 4 ✓) |
| n_arm | null (p. 5 ✓) |
| arm_description | "VocWriteBench platform with automated preprocessing" (p. 5 ✓) |
| arm_notes | null |
| ai_model | "VocWriteBench platform" (p. 5 ✓) |
| ai_role | "ai_prepares_inputs" (p. 5 ✓) |
| ai_use_required | "required" (p. 5 ✓) |
| is_agentic | false (p. 5 ✓) |
| ai_measure | "experimental_access" (p. 5 ✓) |

## The assembled record and its checks

3 task(s), 8 arm(s), 48 result row(s) (24 reference-arm rows, 48 marked main). Quotes found: 193/194.

### Result rows

| task | arm | vs | measure | subgroup | horizon | role | main | n | mean | sd | effect | se | p | source |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| T1 | C |  | Standardized scores for writing accuracy | full sample | post-test | reference | ✓ |  | 58.4 | 7.5 |  |  |  | text |
| T1 | T1 | C | Standardized scores for writing accuracy | full sample | post-test | main | ✓ |  |  |  | 1.23 |  | <0.001 | text |
| T1 | C2 |  | Standardized scores for writing accuracy | full sample | post-test | reference | ✓ |  | 52.6 | 7.8 |  |  |  | text |
| T1 | T1 | C2 | Standardized scores for writing accuracy | full sample | post-test | main | ✓ |  | 72.2 | 6.1 | 37.2% |  |  | text |
| T1 | C |  | Professional term usage | full sample | post-test | reference | ✓ |  | 5.3 |  |  |  |  | text |
| T1 | T1 | C | Professional term usage | full sample | post-test | main | ✓ |  |  |  | 0.97 |  | 0.003 | text |
| T1 | C2 |  | Professional term usage | full sample | post-test | reference | ✓ |  | 3.2 |  |  |  |  | text |
| T1 | T1 | C2 | Professional term usage | full sample | post-test | main | ✓ |  | 12.1 |  | 2.8 |  |  | text |
| T1 | C2 |  | Self-efficacy scale score | full sample |  | reference | ✓ |  | 3.2 |  |  |  |  | text |
| T1 | T1 | C2 | Self-efficacy scale score | full sample |  | main | ✓ |  | 3.8 |  | +19.4% |  | <0.05 | text |
| T1 | C2 |  | Grammar error rate | full sample |  | reference | ✓ |  | 52.0 |  |  |  |  | text |
| T1 | T1 | C2 | Grammar error rate | full sample |  | main | ✓ |  | 20.0 |  | 32 |  |  | text |
| T1 | C2 |  | Vocabulary misuse rate | full sample |  | reference | ✓ |  | 42.0 |  |  |  |  | text |
| T1 | T1 | C2 | Vocabulary misuse rate | full sample |  | main | ✓ |  | 15.0 |  | 27 |  |  | text |
| T1 | C2 |  | Industry-specific terminology error rate | full sample |  | reference | ✓ |  | 78.0 |  |  |  |  | text |
| T1 | T1 | C2 | Industry-specific terminology error rate | full sample |  | main | ✓ |  | 22.0 |  | 56 |  |  | text |
| T1 | C2 |  | Logical coherence error rate | full sample |  | reference | ✓ |  | 39.0 |  |  |  |  | text |
| T1 | T1 | C2 | Logical coherence error rate | full sample |  | main | ✓ |  | 14.0 |  | 25 |  |  | text |
| T1 | C2 |  | Format compliance error rate | full sample |  | reference | ✓ |  | 64.0 |  |  |  |  | text |
| T1 | T1 | C2 | Format compliance error rate | full sample |  | main | ✓ |  | 28.0 |  | 36 |  |  | text |
| T1 | C2 |  | Cross-cultural expression error rate | full sample |  | reference | ✓ |  | 30.0 |  |  |  |  | text |
| T1 | T1 | C2 | Cross-cultural expression error rate | full sample |  | main | ✓ |  | 10.0 |  | 20 |  |  | text |
| T1 | C2 |  | Confidence level errors in revision hesitation | full sample |  | reference | ✓ |  |  |  |  |  |  | text |
| T1 | T1 | C2 | Confidence level errors in revision hesitation | full sample |  | main | ✓ |  |  |  | 35% |  |  | text |
| T1 | C2 |  | Industry-specific terminology error rate | Technical trainees |  | reference | ✓ |  | 78.0 |  |  |  |  | text |
| T1 | T1 | C2 | Industry-specific terminology error rate | Technical trainees |  | main | ✓ |  | 22.0 |  |  |  |  | text |
| T1 | C2 |  | Cross-cultural expression error rate | Liberal arts trainees |  | reference | ✓ |  | 30.0 |  |  |  |  | text |
| T1 | T1 | C2 | Cross-cultural expression error rate | Liberal arts trainees |  | main | ✓ |  | 10.0 |  |  |  |  | text |
| T1 | C3 |  | Cross-cultural expression error rate | Liberal arts trainees | pre-intervention | reference | ✓ |  |  |  |  |  |  | text |
| T1 | C2 | C3 | Cross-cultural expression error rate | Liberal arts trainees | pre-intervention | main | ✓ |  | 30.0 |  | 5% |  | <0.05 | text |
| T1 | C2 |  | Format compliance | full sample |  | reference | ✓ |  | 64.0 |  |  |  |  | text |
| T1 | T1 | C2 | Format compliance | full sample |  | main | ✓ |  | 89.0 |  |  |  |  | text |
| T1 | C |  | Adoption rate of teaching strategies | full sample |  | reference | ✓ |  |  |  |  |  |  | text |
| T1 | T1 | C | Adoption rate of teaching strategies | full sample |  | main | ✓ |  |  |  | 53% |  |  | text |
| T1 | C |  | Adoption rate of teaching strategies | Professional layer |  | reference | ✓ |  |  |  |  |  |  | text |
| T1 | T1 | C | Adoption rate of teaching strategies | Professional layer |  | main | ✓ |  |  |  | 26.2% |  |  | text |
| T1 | C |  | Adoption rate of teaching strategies | Strategical layer |  | reference | ✓ |  |  |  |  |  |  | text |
| T1 | T1 | C | Adoption rate of teaching strategies | Strategical layer |  | main | ✓ |  |  |  | 25.3% |  |  | text |
| T1 | C |  | Adoption rate of teaching strategies | Basic layer |  | reference | ✓ |  |  |  |  |  |  | text |
| T1 | T1 | C | Adoption rate of teaching strategies | Basic layer |  | main | ✓ |  |  |  | +7.2% |  |  | text |
| T2 | C4 |  | F1 score | full sample |  | reference | ✓ |  | 0.812 |  |  |  |  | text |
| T2 | T2 | C4 | F1 score | full sample |  | main | ✓ |  | 0.926 |  |  |  | <0.001 | text |
| T3 | C5 |  | Individual correction time | full sample |  | reference | ✓ |  | 12.5 |  |  |  |  | text |
| T3 | T3 | C5 | Individual correction time | full sample |  | main | ✓ |  | 4.0 |  | 68% |  |  | text |
| T3 | C5 |  | Manual decision-making time for error-strategy matching | full sample |  | reference | ✓ |  | 12.0 |  |  |  |  | text |
| T3 | T3 | C5 | Manual decision-making time for error-strategy matching | full sample |  | main | ✓ |  | 3.4 |  | 72% |  |  | text |
| T3 | C5 |  | Overall teaching efficiency | full sample |  | reference | ✓ |  |  |  |  |  |  | text |
| T3 | T3 | C5 | Overall teaching efficiency | full sample |  | main | ✓ |  |  |  | 41.8% |  |  | text |

### Checks: 9 failing, 47 warnings

- **fail** `tasks[2].resources_context` quote_not_found: quote not found in the PDF text (p. 4): "automated preprocessing via the VocWriteBench platform"
- **fail** `study.period_start_year` number_not_in_quote: period_start_year = 2023 does not appear in its quote
- **fail** `study.period_end_year` number_not_in_quote: period_end_year = 2024 does not appear in its quote
- **fail** `tasks[0].results[11]` sign_disagrees: effect_value 32.0 has the opposite sign of mean difference -32
- **fail** `tasks[0].results[13]` sign_disagrees: effect_value 27.0 has the opposite sign of mean difference -27
- **fail** `tasks[0].results[15]` sign_disagrees: effect_value 56.0 has the opposite sign of mean difference -56
- **fail** `tasks[0].results[17]` sign_disagrees: effect_value 25.0 has the opposite sign of mean difference -25
- **fail** `tasks[0].results[19]` sign_disagrees: effect_value 36.0 has the opposite sign of mean difference -36
- **fail** `tasks[0].results[21]` sign_disagrees: effect_value 20.0 has the opposite sign of mean difference -20
- **info** `tasks[2].results[1].effect_value` sign_corrected: the sign of the percent change was corrected from the two arms' means (see result_notes)
- **info** `tasks[2].results[3].effect_value` sign_corrected: the sign of the percent change was corrected from the two arms' means (see result_notes)
- **info** `estimands[T1]` grid_gap: task T1: no estimand for T1 vs C on O_cross
- **info** `estimands[T1]` grid_gap: task T1: no estimand for T1 vs C on O_format_comp
- **info** `estimands[T1]` grid_gap: task T1: no estimand for T1 vs C on O_eff
- **info** `estimands[T1]` grid_gap: task T1: no estimand for T1 vs C on O_ind_term
- **info** `estimands[T1]` grid_gap: task T1: no estimand for T1 vs C on O_logic
- **info** `estimands[T1]` grid_gap: task T1: no estimand for T1 vs C on O_format
- **info** `estimands[T1]` grid_gap: task T1: no estimand for T1 vs C on O_conf
- **info** `estimands[T1]` grid_gap: task T1: no estimand for T1 vs C on O_gram
- **info** `estimands[T1]` grid_gap: task T1: no estimand for T1 vs C on O_vocab
- **info** `estimands[T1]` grid_gap: task T1: no estimand for T1 vs C2 on O_adopt
- **info** `estimands[T1]` grid_gap: task T1: no estimand for T1 vs C3 on O_acc
- **info** `estimands[T1]` grid_gap: task T1: no estimand for T1 vs C3 on O_cross
- **info** `estimands[T1]` grid_gap: task T1: no estimand for T1 vs C3 on O_format_comp
- **info** `estimands[T1]` grid_gap: task T1: no estimand for T1 vs C3 on O_adopt
- **info** `estimands[T1]` grid_gap: task T1: no estimand for T1 vs C3 on O_eff
- **info** `estimands[T1]` grid_gap: task T1: no estimand for T1 vs C3 on O_ind_term
- **info** `estimands[T1]` grid_gap: task T1: no estimand for T1 vs C3 on O_term
- **info** `estimands[T1]` grid_gap: task T1: no estimand for T1 vs C3 on O_logic
- **info** `estimands[T1]` grid_gap: task T1: no estimand for T1 vs C3 on O_format
- **info** `estimands[T1]` grid_gap: task T1: no estimand for T1 vs C3 on O_conf
- **info** `estimands[T1]` grid_gap: task T1: no estimand for T1 vs C3 on O_gram
- **info** `estimands[T1]` grid_gap: task T1: no estimand for T1 vs C3 on O_vocab
- **warn** `estimates[est_E1b]` pm_unlabelled: a ± value with no SD or SE label in the table: check which it is before it enters a standardised difference
- **info** `estimates[est_E1]` placement_missing: an estimate for a subgroup or a horizon with no words that place its cell there
- **info** `estimates[est_E1b]` mean_ref_not_outcome_mean: the reference mean is a baseline mean
- **info** `estimates[est_E1b]` placement_missing: an estimate for a subgroup or a horizon with no words that place its cell there
- **info** `estimates[est_E2]` placement_missing: an estimate for a subgroup or a horizon with no words that place its cell there
- **info** `estimates[est_E2b]` mean_ref_not_outcome_mean: the reference mean is a baseline mean
- **info** `estimates[est_E2b]` placement_missing: an estimate for a subgroup or a horizon with no words that place its cell there
- **info** `estimates[est_E3]` mean_ref_not_outcome_mean: the reference mean is a baseline mean
- **info** `estimates[est_E4]` mean_ref_not_outcome_mean: the reference mean is a baseline mean
- **info** `estimates[est_E5]` mean_ref_not_outcome_mean: the reference mean is a baseline mean
- **info** `estimates[est_E6]` mean_ref_not_outcome_mean: the reference mean is a baseline mean
- **info** `estimates[est_E7]` mean_ref_not_outcome_mean: the reference mean is a baseline mean
- **info** `estimates[est_E8]` mean_ref_not_outcome_mean: the reference mean is a baseline mean
- **info** `estimates[est_E9]` mean_ref_not_outcome_mean: the reference mean is a baseline mean
- **info** `estimates[est_E11]` mean_ref_not_outcome_mean: the reference mean is a baseline mean
- **info** `estimates[est_E13]` mean_ref_not_outcome_mean: the reference mean is a baseline mean
- **info** `estimates[est_E14]` no_reference_mean: a difference in the outcome's units with no reference mean printed: no relative change can be read from it
- **info** `estimates[est_E15]` mean_ref_not_outcome_mean: the reference mean is a baseline mean
- **info** `estimates[est_E19]` no_reference_mean: a difference in the outcome's units with no reference mean printed: no relative change can be read from it
- **info** `estimates[est_E19]` placement_missing: an estimate for a subgroup or a horizon with no words that place its cell there
- **info** `estimates[est_E20]` no_reference_mean: a difference in the outcome's units with no reference mean printed: no relative change can be read from it
- **info** `estimates[est_E20]` placement_missing: an estimate for a subgroup or a horizon with no words that place its cell there
- **info** `estimates[est_E21]` no_reference_mean: a difference in the outcome's units with no reference mean printed: no relative change can be read from it

## Stability across runs (primary vs r2)

- tasks: 3 of 3 aligned (3 in r2); arms 8 of 8; outcomes 16 of 16
- estimands: 25 in both runs, 0 only here, 0 only in r2
- estimates: 24 stable, 0 with a differing field, 0 without a counterpart in r2, 0 extra in r2
- design cells equal: study 13/14, tasks 10/12, arms 63/64
- design cells over 0 runs and the primary: 82 agree, 7 settled by a majority (uncertainty marker), 1 unsettled (for a coder)

Disagreements:

- `study.data_source`: ('experimental_data',) by 2 of 3 readings; also ('experimental_data', 'job_postings') (1)
- `study.focus_topic`: 'productivity' by 2 of 3 readings; also other (1)
- `study.focus_topic_secondary`: () by 2 of 3 readings; also ('productivity',) (1)
- `tasks[0].soc_major_group`: 'not_applicable' by 2 of 3 readings; also 13 (1)
- `tasks[0].arms[3].sample_population_type`: 'other' by 2 of 3 readings; also professionals_in_domain (1)
- `tasks[1].task_label`: 3 readings, no majority: None (1), writing_editing (1), evaluating_classifying (1)
- `tasks[1].arms[0].sample_representativeness`: 'non_representative_sample' by 2 of 3 readings; also not_applicable (1)
- `tasks[1].arms[1].sample_representativeness`: 'non_representative_sample' by 2 of 3 readings; also not_applicable (1)
