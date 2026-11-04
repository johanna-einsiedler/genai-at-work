# Split extraction, a trial — Optimizing Vocational English Writing Teaching with Computer-Assisted Feedback: A Big Data Platform Approach (b735897a5d58)

Four passes run 2026-11-04 01:02 with gemini-3.1-pro-preview, prompt version 6c23d30a34+34d215c804; 60,977 input and 60,419 output tokens, about $0.85. ✓ = the quote was found on its page (✗ not found). The abstract was withheld.

## a. What the paper estimates

### Tasks

| id | name | description | sample | quote |
|---|---|---|---|---|
| T1 | Vocational English writing course | A 16-week randomized controlled trial comparing a big data-driven platform to traditional manual correction in a professional writing course. | 244 third-year Business English majors | p. 4 ✓ “A sample of 244 third-year Business English majors from a uni-versity was selected using the following criteria” |
| T2 | Professional writing error correction benchmark | Evaluating the domain-tuned BERT model on a test set of professional writing errors against Grammarly. | a test set of 2,000 professional writing errors | p. 5 ✓ “Comparative experiments (using a test set of 2,000 professional writing errors with the same distribution as Grammarly’s test set) demonstrated that our model achieved an F1 score” |

### Arms

| id | tasks | reference | control type | label | got | sample | n | n printed in | quote |
|---|---|---|---|---|---|---|---|---|---|
| C | T1 | yes | no_ai_concurrent | Control Group | traditional manual correction mode without technical support | third-year Business English majors | 118 | p. 4 ✓ “Control Group (n =118; pre-test writing score: M =61.9±9.1; Self-Efficacy Scale score: M =3.1±0.5).” | p. 4 ✓ “the control group adopted the traditional manual correction mode without technical support.” |
| T1 | T1 |  |  | Experimental Group | VocWriteBench platform with intelligent feedback and strategy recommendation | third-year Business English majors | 126 | p. 4 ✓ “Experimental Group (n=126; pre-test writing score: M =62.3±8.7; Self-Efficacy Scale score: M =3.2±0.6)” | p. 4 ✓ “The experimental group relied on the self-developed VocWriteBench platform, which integrated core modules such as learners’ digital portrait, intelligent feedback generation, and strategy recommen-dation algorithm” |
| T2 | T1 | yes | no_ai_prior | Pre-intervention baseline | Students' baseline state before the 16-week intervention | Experimental Group students before intervention | 126 | p. 4 ✓ “Experimental Group (n=126; pre-test writing score: M =62.3±8.7; Self-Efficacy Scale score: M =3.2±0.6)” | p. 4 ✓ “Experimental Group (n=126; pre-test writing score: M =62.3±8.7; Self-Efficacy Scale score: M =3.2±0.6)” |
| T3 | T2 | yes | other_ai | Grammarly | Grammarly's general error correction model | test set of professional writing errors | 2000 | p. 5 ✓ “using a test set of 2,000 professional writing errors with the same distribution as Grammarly’s test set” | p. 5 ✓ “demonstrated that our model achieved an F1 score of 0.926 in scenarios like professional term correction (e.g., [ 10] misuse of stakeholder alignment) and format compliance verification, significantly” |
| T4 | T2 |  |  | ProWritingBERT | domain-tuned BERT model (ProWritingBERT) | test set of professional writing errors | 2000 | p. 5 ✓ “using a test set of 2,000 professional writing errors with the same distribution as Grammarly’s test set” | p. 5 ✓ “To address the characteristics of professional writing scenarios, we developed a domain-tuned BERT model (ProWritingBERT).” |

### Outcomes

| id | measure | unit | better | class | kind | finding type | measured on | how measured | quote |
|---|---|---|---|---|---|---|---|---|---|
| O1 | Writing accuracy | composite score (0-100) | up | performance | rating | productivity_quality | output | calculated using a composite metric combining grammatical error density and lexical misuse rate | p. 4 ✓ “The standardized scores for writing accuracy were cal-culated using a composite metric combining grammatical error density (errors per 100 words) and lexical misuse rate” |
| O2 | Professional term usage | terms per text | up | performance | other | productivity_quality | output | based on the frequency of core terms extracted from the JD corpus | p. 4 ✓ “The usage of professional terms was quantified using a “post-intervention vs. pre-intervention” ratio, based on the frequency of core terms” |
| O3 | Teacher correction efficiency | minutes per essay | down | performance | duration | productivity_time | worker | average time required for teachers to complete individual writing task corrections | p. 4 ✓ “The teacher correction efficiency refers to the average time (min-utes per essay) required for teachers to complete individual writing task corrections” |
| O4 | Self-efficacy | scale score | up | subjective |  | secondary_outcome | worker | Self-Efficacy Scale | p. 6 ✓ “self-efficacy scale scores rise from 3.2 to 3.8 (+19.4%, p<0.05), validating the practical value of the “process-capability dual-track optimization” model” |
| O5 | Strategy adoption rate | percentage | up | behaviour |  | adoption_usage | worker | adoption behaviors in the experimental group compared to control | p. 5 ✓ “test based on the two-dimensional adaptation model (Equation 4.2) (Experimental Group n =126, Control Group n =118, Strategy Recommendation as the sole variable) demonstrated a 53% increase in overall adoption rate of algorithmic recommendation strategies” |
| O6 | Model correction accuracy | F1 score | up | performance | other | productivity_quality | output | comparative experiments using a test set of 2,000 professional writing errors | p. 5 ✓ “demonstrated that our model achieved an F1 score of 0.926 in scenarios like profes-sional term correction” |

### Estimands

| id | task | arm vs ref | outcome | subgroup | horizon | contrast | estimand type | exhibits | statement | quote |
|---|---|---|---|---|---|---|---|---|---|---|
| E1 | T1 | T1 vs C | O1 | full sample | post-test | ai_vs_no_ai | itt |  | In the vocational English writing course, Experimental Group versus Control Group on Writing accuracy, for the full sample, at post-test. | p. 4 ✓ “Experimental Group: Post-test scores increased by 37.2% compared to pre-test (pre-test mean=52.6±7.8 vs post-test mean =72.2±6.1), significantly outperforming the control group’s improvement of +12.5%” |
| E2 | T1 | T1 vs C | O2 | full sample | post-test | ai_vs_no_ai | itt |  | In the vocational English writing course, Experimental Group versus Control Group on Professional term usage, for the full sample, at post-test. | p. 4 ✓ “The experimental group demonstrated a 2.8-fold increase in professional term usage compared to the pre-test (M =3.2 terms per text vs. post-test M=12.1 terms per text), significantly surpassing the control group’s 0.7-fold increase” |
| E3 | T1 | T1 vs C | O3 | full sample |  | ai_vs_no_ai | itt |  | In the vocational English writing course, Experimental Group versus Control Group on Teacher correction efficiency, for the full sample. | p. 5 ✓ “the experimental group reduced individual correction time from 12.5 minutes in the control group to 4.0 minutes, achieving a 68% time-saving.” |
| E4 | T1 | T1 vs T2 | O4 | full sample | post-test | pre_vs_post | itt |  | In the vocational English writing course, Experimental Group versus Pre-intervention baseline on Self-efficacy, for the full sample, at post-test. | p. 6 ✓ “self-efficacy scale scores rise from 3.2 to 3.8 (+19.4%, p<0.05), validating the practical value of the “process-capability dual-track optimization” model” |
| E5 | T1 | T1 vs C | O5 | full sample |  | ai_vs_no_ai | itt |  | In the vocational English writing course, Experimental Group versus Control Group on Strategy adoption rate, for the full sample. | p. 5 ✓ “test based on the two-dimensional adaptation model (Equation 4.2) (Experimental Group n =126, Control Group n =118, Strategy Recommendation as the sole variable) demonstrated a 53% increase in overall adoption rate of algorithmic recommendation strategies” |
| E6 | T2 | T4 vs T3 | O6 | full sample |  | ai_vs_ai | not_applicable |  | In the Professional writing error correction benchmark, ProWritingBERT versus Grammarly on Model correction accuracy, for the full sample. | p. 5 ✓ “demonstrated that our model achieved an F1 score of 0.926 in scenarios like professional term correction (e.g., [ 10] misuse of stakeholder alignment) and format compliance verification, significantly” |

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

Radar chart comparing before and after intervention.

### Figure 2 (p. 5) — Figure 2: Hierarchical dependence differences in the adop- tion rate of teaching strategies (basic layer/professional layer stratégical layer)

Chart showing adoption rate differences among teaching strategies.

### Numbers stated in the text

- p. 1 ✓ “Corporate research indicates that 68% of new employees face substantially increased communication costs due to inadequate writing skills, while traditional manual grading suffers from bottlenecks including over 72-hour feedback delays and lack of personalized insights.” — 68% of new employees face increased communication costs, 72-hour feedback delays.
- p. 1 ✓ “Through an AI feedback engine enhanced with industry corpora (92.6% accuracy), dynamic integration of 1.2 million job descrip- tion samples, a 9-dimensional writing competency profiling system (quantitative metrics including grammar, vocabulary, logic, pro- fessionalism, and confidence), and reinforcement learning-driven dynamic teaching strategy recommendation algorithms (improving learning efficiency by 41.8%), this research establishes a “diagnosis- feedback-optimization” closed-loop system.” — AI feedback engine has 92.6% accuracy, integrating 1.2 million JD samples, and improving learning efficiency by 41.8%.
- p. 1 ✓ “The data source layer contains a student writing database with 100,000 anno- tated writing materials (including keyboard input streams, revision history, and other process data, all processed through encryption and desensitization).” — 100,000 annotated writing materials in the student writing database.
- p. 1 ✓ “The industry benchmark corpus collects 12,000 job descriptions from Fortune 500 companies and JD.com, with professional expression benchmarks constructed through com- pliant screening.” — 12,000 job descriptions collected for the industry benchmark corpus.
- p. 1 ✓ “The data processing layer utilizes the Spark stream engine to sup- port batch processing with high-concurrency real-time computing at 1000QPS (achieved through 90G heap memory optimization for low-latency resolution).” — Computing performance reaches 1000QPS using 90G heap memory optimization.
- p. 2 ✓ “The feedback generation model within the intelligent engine layer employs a multi-strategy integrated architecture (combin- ing rule engines with deep learning collaboration, achieving 91.2% accuracy in feedback generation).” — Feedback generation model achieves 91.2% accuracy.
- p. 2 ✓ “The strategy recommendation algorithm operates through a reinforcement learning framework (with 93.5% coverage of scenarios), dynamically generating teach- ing intervention strategies tailored to learners’ profiles.” — Strategy recommendation algorithm achieves 93.5% scenario coverage.
- p. 2 ✓ “In the application layer, the teacher dashboard constructs a real- time data dashboard (automatically updated every 30 seconds), visu- ally presenting core metrics such as writing checkpoints and strat- egy effectiveness.” — Dashboard automatically updates every 30 seconds.
- p. 2 ✓ “The student interface features a three-tier feed- back system (“Grammar Standards-Logical Structure-Professional Expression”) with response latency ≤1 second, enabling instant [ 2] corrections during learning processes.” — Feedback system response latency is ≤1 second.
- p. 2 ✓ “A professional writing benchmark corpus was constructed using multi-platform heterogeneous data sources, aggregating 1.2 mil- lion English job descriptions (JD) [ 3] from LinkedIn (global career platform) and Zhaopin (domestic career platform).” — 1.2 million English job descriptions aggregated for corpus.
- p. 2 ✓ “Through regu- lar expression cleaning and SimHash-based deduplication/noising (with a duplicate filtering rate ≥96.8%), a standardized raw corpus was established.” — Duplicate filtering rate is ≥96.8%.
- p. 2 ✓ “By employing TF-IDF global feature selection combined with BERTopic topic modeling, cross-industry generic phrases (e.g., project lifecycle management) and domain-specific phrases (e.g., agile sprint planning) were precisely extracted, form- ing an industry benchmark corpus containing 18,726 annotated phrases (coverage verification: ≥89.3% alignment with target JD positions).” — Industry benchmark corpus contains 18,726 annotated phrases with ≥89.3% alignment.
- p. 2 ✓ “A quarterly update system was implemented, incor- porating new job data ( ≥50,000 entries per quarter), maintaining the corpus’s industry relevance through incremental pre-training (accuracy verification: ≥92.1% recognition of new job phrases).” — ≥50,000 job data entries updated per quarter, maintaining ≥92.1% recognition accuracy.
- p. 2 ✓ “Through dynamic adaptation based on learner competency pro- files, the system operates in three tiers: 1) Foundation Tier (Com- prehensive Score <40): Focusing on language fundamentals, this tier utilizes GrammarBERT’s error correction results to provide “syntax error localization with scenario-specific professional ex- ample recommendations” (examples selected from a dynamic in- dustry corpus with ≥91.5% relevance).” — Foundation Tier applies for score <40 and gives examples with ≥91.5% relevance.
- p. 2 ✓ “2) Professional Tier (40-70): Enhancing industry-specific expression adaptability, it employs industry-specific phrase matching algorithms to deliver “terminol- ogy substitution suggestions and core phrase supplementation for target positions” (core phrases linked to JD keywords with ≥80% coverage).” — Professional Tier applies for scores 40-70, linking to JD keywords with ≥80% coverage.
- p. 3 ✓ “3) [ 4] Strategy Tier (Score ≥70): Boosting high-level expression competitiveness, this tier integrates metaphor detection models (trained with GPT-4few-shot) and cross-cultural expres- sion models (trained with US/EU/Australia workplace data) to of- fer “rhetorical optimization prompts and cross-cultural expression adjustments” (style referencing Fortune 500 corporate copy with ≥87.2% stylistic alignment).” — Strategy Tier applies for score ≥70 with ≥87.2% stylistic alignment.
- p. 3 ✓ “For learners with low self-efficacy (confidence level ≤3 on a 1-5 scale), we provide foundational en- couragement at the basic level, such as “This revision makes your expression more professional.” — Low self-efficacy is defined as a confidence level of ≤3 on a 1-5 scale.
- p. 3 ✓ “For learners with high self-efficacy (confi- dence level ≥4), we add challenging tasks at the strategic level, like “Try rephrasing arguments using metaphors, referencing in- dustry cases like Amazon’s ’flywheel’ metaphor. ”” — High self-efficacy is defined as a confidence level of ≥4.
- p. 3 ✓ “Specifically: -Grammar error rate decreased from 52% to 20% (32 percentage points improvement) -Vocabulary misuse rate reduced from 42% to 15% (27 percentage points improvement) -Industry-specific terminology error rate decreased from 78% to 22% (56 percentage points improvement) -Logical coherence error rate decreased from 39% to 14% (25 percentage points improvement) -Format compliance error rate decreased from 64% to 28% (36 per- centage points improvement) -Cross-cultural expression error rate decreased from 30% to 10% (20 percentage points improvement)” — Error rates reduced across grammar, vocabulary, terminology, coherence, format, and cross-cultural expression.
- p. 3 ✓ “-Confidence level errors in revision hesitation were reduced by 35% post-intervention (coordinated with decreased grammar/vocabulary errors).” — Revision hesitation errors reduced by 35% post-intervention.
- p. 3 ✓ “Using a corpus of 2,000 “ideal candidate” profiles annotated by top 500 corporate recruiters, we established professional competency benchmarks: The terminology dimension scored 90 points with ≥85% coverage.” — 2,000 ideal candidate profiles yielded a terminology score of 90 points with ≥85% coverage.
- p. 3 ✓ “Technical trainees exhibited “term proficiency (45 points) <innovation capability (79 points)”.” — Technical trainees scored 45 points in term proficiency and 79 points in innovation capability.
- p. 3 ✓ “Their error rate in terminology reached 78% before intervention, [ 5] showing signif- icant **-level deviation from the benchmark, which improved to 22% post-intervention.” — Terminology error rate improved from 78% before intervention to 22% post-intervention.
- p. 3 ✓ “Liberal arts trainees demonstrated “cultural literacy (58 points) <format mastery (90 points)”.” — Liberal arts trainees scored 58 points in cultural literacy and 90 points in format mastery.
- p. 3 ✓ “Cultural errors ini- tially stood at 30%, significantly higher than the benchmark by 5% (p<0.05), but dropped to 10% post-intervention, eliminating the gap.” — Cultural errors dropped from an initial 30% to 10% post-intervention.
- p. 3 ✓ “The red area in the radar chart (post-intervention) shows complete contraction, with core competencies like grammar and terminology narrowing their deficits against the benchmark by 70%-85%.” — Deficits against benchmarks for core competencies narrowed by 70%-85%.
- p. 3 ✓ “The strategy candidate set (covering three levels: basic layer, professional layer, and strategy layer) consists of 28 sub-strategies such P(s|e)Sim(s, h)as “grammar rule explanation” and “industry term substitution”.” — The strategy candidate set contains 28 sub-strategies.
- p. 3 ✓ “The effectiveness probability (conditional probability) of each strategy for error type e is determined through a logistic regression model trained on historical teaching data (3,842 20” — Model trained on 3,842 samples from 126 students over 16 weeks.
- p. 4 ✓ “This model outputs the repair success rate of specific errors (e.g., grammatical errors or term misuse) for each strategy pair (e.g., “industry term substitution” has a P(s|e) =0.82 for the “insuf- ficient term matching” error).” — Effectiveness probability for industry term substitution is 0.82.
- p. 4 ✓ “Learners’ historically adopted strategies (e.g., preference for “example sentence demonstration” over “rule explanation”) are converted into feature vectors and matched with candidate strategy vectors (similarity range 0-1, threshold ≥0.6 indicates high compat- ibility).” — Similarity range is 0-1 with a threshold of ≥0.6 for high compatibility.
- p. 4 ✓ “The weight coefficients 𝛼 = 0.7 (error adaptation priority) and 𝛽 = 0.3 (preference adaptation weight) were optimized through grid search (cross-validation accuracy reached 89.3%).” — Weights 𝛼 = 0.7 and 𝛽 = 0.3 were optimized, reaching 89.3% accuracy.
- p. 4 ✓ “Integrating data from three rounds of iterative experiments (in- cluding 16-week experimental data from 2023.09-2024.01 and ad- ditional validation data from 2024.03-2024.07, with a cumulative sample size N =5,218), we minimized the deviation between the proposed strategy recommendation and actual repair effectiveness (loss function: cross-entropy; iteration count: 500 rounds; con- vergence error <0.01).” — Experiments utilized N=5,218 sample size with 500 iterations and convergence error <0.01.
- p. 4 ✓ “By incorporating new [ 7] error types (such as misuse cases of emerging industry terminology) through incremental learn- ing, the algorithm maintained its timeliness (model update cycle ≤30 days).” — The model update cycle was maintained at ≤30 days.
- p. 4 ✓ “A sample of 244 third-year Business English majors from a uni- versity was selected using the following criteria: g1 Completed “Professional English Writing” course; g2 IELTS score <7.0 (to avoid ceiling effect interference).” — Study selected 244 majors with IELTS scores <7.0.
- p. 4 ✓ “Through random stratification to control confounding variables (stratification dimensions: grade level, Busi- ness English course grades), the final groupings were: Experimental Group (n=126; pre-test writing score: M =62.3±8.7; Self-Efficacy Scale score: M =3.2±0.6); Control Group (n =118; pre-test writing score: M =61.9±9.1; Self-Efficacy Scale score: M =3.1±0.5).” — Experimental group (n=126) and Control group (n=118) pre-test scores and baseline measures.
- p. 4 ✓ “The independent sample t-test showed that there was no sig- nificant difference between the groups in the pre-test writing per- formance (p=0.78) and self-efficacy (p =0.42) (p<0.05), [ 8] which ensured the baseline comparability.” — No significant baseline differences between groups in pre-test writing (p=0.78) or self-efficacy (p=0.42).
- p. 4 ✓ “Experimental Group: Post-test scores increased by 37.2% compared to pre-test (pre-test mean=52.6±7.8 vs post-test mean =72.2±6.1), significantly outperforming the control group’s improvement of +12.5% (pre-test mean=51.9±8.2 vs post-test mean =58.4±7.5).” — Experimental group post-test scores increased 37.2%, compared to 12.5% for the control group.
- p. 4 ✓ “Independent sam- ples t-tests demonstrated highly significant inter-group differences (p<0.001, Cohen’s d=1.23, large effect size), [ 9] indicating that the real-time grammar correction through the GrammarBERT model and vocabulary adaptation feedback via the industry-specific phrase matching algorithm effectively reduced language-level errors.” — Highly significant inter-group differences observed with p<0.001 and Cohen’s d=1.23.
- p. 4 ✓ “The experimental group demonstrated a 2.8-fold increase in professional term usage compared to the pre-test (M =3.2 terms per text vs. post- test M=12.1 terms per text), significantly surpassing the control group’s 0.7-fold increase (pre-test M =3.1 vs. post-test M =5.3).” — Experimental group showed a 2.8-fold increase in term usage compared to 0.7-fold for control.
- p. 4 ✓ “This highly significant inter-group difference (p =0.003, Cohen’s d =0.97, large effect size) validates the effectiveness of the platform’s dy- namic industry corpus (extracted through TF-IDF+BERTopic) and professional adaptation analysis engine in enhancing terminology application, thereby aligning writing content more closely with corporate job requirements.” — Highly significant inter-group difference (p=0.003, d=0.97) validates dynamic industry corpus.
- p. 5 ✓ “/professional layer stratégical layer) VocWriteBench platform (including pre-annotated grammar errors and automatic term matching scoring), the experimental group reduced individual correction time from 12.5 minutes in the control group to 4.0 minutes, achieving a 68% time-saving” — Correction time reduced from 12.5 minutes to 4.0 minutes, achieving 68% time-saving.
- p. 5 ✓ “Analysis of strategy adoption behaviors in the experimental group (n=126) reveals hierarchical differences between algorithmic rec- ommendation strategies and natural adoption strategies, as shown in Figure 2.” — Experimental group (n=126) showed hierarchical strategy adoption behaviors.
- p. 5 ✓ “At the foundational layer, grammar correction demon- strated higher acceptance rates (82.5%) due to its inherent ne- cessity for writing quality and ease of manual verification.” — Grammar correction demonstrated 82.5% acceptance rates.
- p. 5 ✓ “The algorithm’s efficiency enhancement only achieved marginal im- provement (+7.2%).” — Algorithm efficiency enhancement yielded a marginal improvement of +7.2%.
- p. 5 ✓ “While traditional methods required teachers to manually review 1.2 million JD.com corpora to identify “industry-specific phrase gaps, ” the platform’s dynamic industry corpus significantly improved precision, boosting adoption rates by 26.2%.” — Dynamic industry corpus boosted adoption rates by 26.2%.
- p. 5 ✓ “Leveraging metaphor detection models (Section 4.2, GPT-4 few-shot training) and learner confidence profiles (Section 4.1), the platform delivered challenging tasks to high-performing learners, activating an additional 25.3% adoption rate growth.” — Challenging tasks activated an additional 25.3% adoption rate growth.
- p. 5 ✓ “Building upon the general BERT architecture, we conducted domain- adaptive pre-training using 1.2 million JD job descriptions (training rounds: 15; learning rate: 3 ×10⁻⁵; batch size: 32) and integrated GrammarBERT’s syntax correction module.” — Pre-training used 1.2 million descriptions, 15 rounds, 3×10⁻⁵ learning rate, and batch size 32.
- p. 5 ✓ “Comparative exper- iments (using a test set of 2,000 professional writing errors with the same distribution as Grammarly’s test set) demonstrated that our model achieved an F1 score of 0.926 in scenarios like profes- sional term correction (e.g., [ 10] misuse of stakeholder alignment) and format compliance verification, significantly outperforming Grammarly’s 0.812 (t=7.34, p<0.001).” — Model achieved an F1 score of 0.926 compared to Grammarly’s 0.812 (t=7.34, p<0.001).
- p. 5 ✓ “This improvement stems from the model’s reliance on industry-specific corpora, which reduces recognition accuracy for sector-specific expressions by 34%.” — Model dependency reduces recognition accuracy by 34%.
- p. 5 ✓ “The A/B test based on the two-dimensional adaptation model (Equation 4.2) (Experimental Group n =126, Control Group n =118, Strategy Recommendation as the sole variable) demonstrated a 53% increase in overall adoption rate of algorithmic recommendation strategies (Occupational Level + 26.2%, Strategy Level + 25.3%), with mid-to-high-level strategies (Occupational/Strategy Level) showing over 25% adoption growth.” — Overall adoption rate of strategies increased by 53%.
- p. 5 ✓ “Through Spark stream processing engine (Section 3.1), real-time capture of pro- cess characteristics like “revision hesitation duration” and “error clustering patterns” enabled early warnings for writing bottlenecks (e.g., stagnation caused by term deficiency), reducing grammatical error rates from 52% to 20%.” — Grammatical error rates were reduced from 52% to 20%.
- p. 5 ✓ “The dynamic updating of the [ 12] 9- dimensional competency profile (iterated every 7 days with learning curve correlation weights 𝛼 = 0.6) empowered teachers to customize “industry-specific phrase check-in tasks” for students with term gaps and “transition word reinforcement training” for those with logical weaknesses, creating a closed-loop system of “competency diagnosis-strategic intervention-effectiveness verification”.” — Competency profile iterates every 7 days with weights 𝛼 = 0.6.
- p. 5 ✓ “The dynamic industry corpus establishes a triangular closed- loop system of “enterprise needs → teaching content → learning outcomes”, with quarterly integration of 50,000 new job position data points.” — 50,000 new job position data points integrated quarterly.
- p. 5 ✓ “Post-experiment analysis shows stu- dents’ professional terminology usage increased by 2.8 times (5.2 sessions), while format compliance rose from 64% to 89%.” — Terminology usage increased by 2.8 times and format compliance rose from 64% to 89%.
- p. 6 ✓ “On the instructor dashboard, key driver features for strategy recom- mendations are visualized (e.g., “term matching <0.75” being the core trigger for the “industry term substitution” strategy with a SHAP value of 0.62).” — Term matching <0.75 triggers substitution strategy with a SHAP value of 0.62.
- p. 6 ✓ “Student feedback includes explainable anno- tations (e.g., “This recommendation is based on adoption records from 87% of similar learners, belowhelping improve job-specific keyword coverage”), which not only enhances learning trust but also supports metacognitive development (e.g., understanding “why this strategy was recommended”) [15].” — Recommendations based on adoption records from 87% of similar learners.
- p. 6 ✓ “This study validates through a 16-week randomized controlled trial (N=244) that the big data-driven professional writing teaching platform achieves dual leaps in “teaching efficiency and learning outcomes”.” — 16-week randomized controlled trial validates the platform with N=244.
- p. 6 ✓ “By integrating Spark stream processing (real-time pro- cess data analysis), intelligent feedback generation (multi-strategy collaborative model), and reinforcement learning recommendation algorithms, it reduces teachers’ grading time by 68% (from 12.5 minutes per essay to 4.0 minutes, 5.2 sessions) while boosting man- ual decision-making efficiency for error-strategy matching by 72% (from 12 minutes per essay to 3.4 minutes per essay).” — Grading time reduced by 68% (from 12.5 to 4.0 minutes) and decision-making efficiency boosted by 72%.
- p. 6 ✓ “Through composite metrics measuring time cost and strategy effectiveness, overall teaching efficiency improves by 41.8%, breaking through the efficiency bottleneck of traditional manual grading.” — Overall teaching efficiency improved by 41.8%.
- p. 6 ✓ “Learners demonstrate significant progress in core dimensions: grammatical error density decreases by 37.2%; industry term usage increases 2.8 times; self-efficacy scale scores rise from 3.2 to 3.8 (+19.4%, p<0.05), validating the practical value of the “process-capability dual-track optimization” model (6.2 session).” — Error density decreased by 37.2%, term usage increased 2.8 times, and self-efficacy scores rose (+19.4%).

## c. The estimates mapped to the estimands

### E1 — In the vocational English writing course, Experimental Group versus Control Group on Writing accuracy, for the full sample, at post-test.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_E1_1 | main | text | Independent samples t-test at post-test | 118 | 58.4 | 7.5 | 126 | 72.2 | 6.1 |  | d=1.23 | 1.23 | standardized_difference | SDs |  |  |  | <0.001 |  |  | p. 4 ✓ “Experimental Group: Post-test scores increased by 37.2% compared to pre-test (pre-test mean=52.6±7.8 vs post-test mean =72.2±6.1), significantly outperforming the control group’s improvement of +12.5% (pre-test mean=51.9±8.2 vs post-test mean =58.4±7.5). Independent sam- ples t-tests demonstrated highly significant inter-group differences (p<0.001, Cohen’s d=1.23, large effect size)” |  |

*Why est_E1_1 is the main estimate:* It is the primary result reported for writing accuracy comparing experimental to control group at post-test.

### E2 — In the vocational English writing course, Experimental Group versus Control Group on Professional term usage, for the full sample, at post-test.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_E2_1 | main | text | Independent samples t-test at post-test | 118 | 5.3 |  | 126 | 12.1 |  |  | d =0.97 | 0.97 | standardized_difference | SDs |  |  | 0.003 |  |  |  | p. 4 ✓ “The experimental group demonstrated a 2.8-fold increase in professional term usage compared to the pre-test (M =3.2 terms per text vs. post- test M=12.1 terms per text), significantly surpassing the control group’s 0.7-fold increase (pre-test M =3.1 vs. post-test M =5.3). This highly significant inter-group difference (p =0.003, Cohen’s d =0.97, large effect size)” |  |

*Why est_E2_1 is the main estimate:* It is the main comparison between groups for professional term usage at post-test.

### E3 — In the vocational English writing course, Experimental Group versus Control Group on Teacher correction efficiency, for the full sample.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_E3_1 | main | text | Comparison of correction time |  | 12.5 |  |  | 4.0 |  |  | 68% | 68 | percent_change | percent |  |  |  |  |  |  | p. 5 ✓ “the experimental group reduced individual correction time from 12.5 minutes in the control group to 4.0 minutes, achieving a 68% time-saving” |  |

*Why est_E3_1 is the main estimate:* It is the main outcome reported for teacher correction efficiency.

### E4 — In the vocational English writing course, Experimental Group versus Pre-intervention baseline on Self-efficacy, for the full sample, at post-test.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_E4_1 | main | text | Pre-post comparison for experimental group |  | 3.2 |  |  | 3.8 |  |  | +19.4% | 19.4 | percent_change | percent |  |  |  | p<0.05 |  |  | p. 6 ✓ “self-efficacy scale scores rise from 3.2 to 3.8 (+19.4%, p<0.05)” |  |

*Why est_E4_1 is the main estimate:* It represents the primary finding regarding self-efficacy improvement.

### E5 — In the vocational English writing course, Experimental Group versus Control Group on Strategy adoption rate, for the full sample.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_E5_1 | main | text | A/B test using two-dimensional adaptation model | 118 |  |  | 126 |  |  |  | 53% | 53 | percent_change | percent |  |  |  |  |  |  | p. 5 ✓ “The A/B test based on the two-dimensional adaptation model (Equation 4.2) (Experimental Group n =126, Control Group n =118, Strategy Recommendation as the sole variable) demonstrated a 53% increase in overall adoption rate of algorithmic recommendation strategies” |  |

*Why est_E5_1 is the main estimate:* It quantifies the main treatment effect on the strategy adoption rate.

### E6 — In the Professional writing error correction benchmark, ProWritingBERT versus Grammarly on Model correction accuracy, for the full sample.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_E6_1 | main | text | Comparative experiments on test set |  | 0.812 |  |  | 0.926 |  | 2000 |  |  | mean_difference |  |  |  |  | p<0.001 | t=7.34 |  | p. 5 ✓ “Comparative exper- iments (using a test set of 2,000 professional writing errors with the same distribution as Grammarly’s test set) demonstrated that our model achieved an F1 score of 0.926 in scenarios like profes- sional term correction (e.g., [ 10] misuse of stakeholder alignment) and format compliance verification, significantly outperforming Grammarly’s 0.812 (t=7.34, p<0.001).” |  |

*Why est_E6_1 is the main estimate:* It evaluates the benchmark accuracy of the proposed model against a baseline.

### Effect estimates in the exhibits that belong to no estimand

- text, page 3: pre-post change in grammar error rate for the experimental group
- text, page 3: pre-post change in format compliance error rate for the experimental group
- text, page 6: improvement in manual decision-making efficiency for error-strategy matching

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
| preregistered | "not_stated" (p. 4 ✓) |
| incentivized | "not_stated" (p. 4 ✓) |
| focus_topic | ["productivity", "other"] [proposed: learning outcomes] (p. 6 ✓) |
| focus_dimension | ["supply"] (p. 6 ✓) |
| study_notes | "The study consists of two main parts: a 16-week RCT evaluating a platform for vocational English writing among university students, and an algorithmic benchmark test against Grammarly." |

### Task T1

| field | value |
|---|---|
| task_id | "T1" |
| task_name | "Vocational English writing course" |
| task_label | "writing" (p. 4 ✓) |
| soc_major_group | "13" (p. 4 ✓) |
| task_structure | "open_ended" (p. 3 ✓) |
| task_embodiment | "remote" (p. 4 ✓) |
| task_notes | "T1 evaluates both the students' writing competency improvements and the teachers' grading efficiency." |

**Arm C**

| field | value |
|---|---|
| arm_id | "C" |
| arm_label | "Control Group" |
| is_baseline | true |
| control_type | "no_ai_concurrent" (p. 4 ✓) |
| sample_population | "Control Group" (p. 4 ✓) |
| sample_population_type | "students" (p. 4 ✓) |
| sample_expertise | "intermediate" (p. 4 ✓) |
| sample_representativeness | "non_representative_sample" (p. 4 ✓) |
| countries | ["China"] (p. 2 ✓) |
| n_arm | 118 (p. 4 ✓) |
| arm_description | "traditional manual correction mode without technical support" (p. 4 ✓) |
| arm_notes | null |
| ai_model | null (p. 4 ✓) |
| ai_role | "none" (p. 4 ✓) |
| is_agentic | null (p. 4 ✓) |
| ai_measure | null (p. 4 ✓) |

**Arm T1**

| field | value |
|---|---|
| arm_id | "T1" |
| arm_label | "Experimental Group" |
| is_baseline | false |
| control_type | null (p. 4 ✓) |
| sample_population | "Experimental Group" (p. 4 ✓) |
| sample_population_type | "students" (p. 4 ✓) |
| sample_expertise | "intermediate" (p. 4 ✓) |
| sample_representativeness | "non_representative_sample" (p. 4 ✓) |
| countries | ["China"] (p. 2 ✓) |
| n_arm | 126 (p. 4 ✓) |
| arm_description | "VocWriteBench platform with intelligent feedback and strategy recommendation" (p. 4 ✓) |
| arm_notes | null |
| ai_model | "VocWriteBench platform" (p. 4 ✓) |
| ai_role | "ai_review" (p. 2 ✓) |
| is_agentic | false (p. 4 ✓) |
| ai_measure | "experimental_access" (p. 4 ✓) |

**Arm T2**

| field | value |
|---|---|
| arm_id | "T2" |
| arm_label | "Pre-intervention baseline" |
| is_baseline | true |
| control_type | "no_ai_prior" (p. 4 ✓) |
| sample_population | "Experimental Group (pre-test)" (p. 4 ✓) |
| sample_population_type | "students" (p. 4 ✓) |
| sample_expertise | "intermediate" (p. 4 ✓) |
| sample_representativeness | "non_representative_sample" (p. 4 ✓) |
| countries | ["China"] (p. 2 ✓) |
| n_arm | 126 (p. 4 ✓) |
| arm_description | "Students' baseline state before the 16-week intervention" (p. 4 ✓) |
| arm_notes | null |
| ai_model | null (p. 4 ✓) |
| ai_role | "none" (p. 4 ✓) |
| is_agentic | null (p. 4 ✓) |
| ai_measure | null (p. 4 ✓) |

### Task T2

| field | value |
|---|---|
| task_id | "T2" |
| task_name | "Professional writing error correction benchmark" |
| task_label | "editing_feedback" (p. 5 ✓) |
| soc_major_group | "not_applicable" (p. 5 ✓) |
| task_structure | "closed" (p. 5 ✓) |
| task_embodiment | "remote" (p. 5 ✓) |
| task_notes | "Algorithmic evaluation comparing ProWritingBERT against Grammarly on a test set." |

**Arm T3**

| field | value |
|---|---|
| arm_id | "T3" |
| arm_label | "Grammarly" |
| is_baseline | true |
| control_type | "other_ai" (p. 5 ✓) |
| sample_population | "test set of 2,000 professional writing errors" (p. 5 ✓) |
| sample_population_type | "other" [proposed: dataset] (p. 5 ✓) |
| sample_expertise | "not_applicable" (p. 5 ✓) |
| sample_representativeness | "non_representative_sample" (p. 5 ✓) |
| countries | ["online, unspecified"] (p. 5 ✓) |
| n_arm | 2000 (p. 5 ✓) |
| arm_description | "Grammarly's general error correction model" (p. 5 ✓) |
| arm_notes | null |
| ai_model | "Grammarly" (p. 5 ✓) |
| ai_role | "ai_only" (p. 5 ✓) |
| is_agentic | false (p. 5 ✓) |
| ai_measure | "experimental_access" (p. 5 ✓) |

**Arm T4**

| field | value |
|---|---|
| arm_id | "T4" |
| arm_label | "ProWritingBERT" |
| is_baseline | false |
| control_type | null (p. 5 ✓) |
| sample_population | "test set of 2,000 professional writing errors" (p. 5 ✓) |
| sample_population_type | "other" [proposed: dataset] (p. 5 ✓) |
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

2 task(s), 5 arm(s), 12 result row(s) (6 reference-arm rows, 12 marked main). Quotes found: 107/107.

### Result rows

| task | arm | vs | measure | subgroup | horizon | role | main | n | mean | sd | effect | se | p | source |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| T1 | C |  | Writing accuracy | full sample | post-test | reference | ✓ | 118 | 58.4 | 7.5 |  |  |  | text |
| T1 | T1 | C | Writing accuracy | full sample | post-test | main | ✓ | 126 | 72.2 | 6.1 | d=1.23 |  | <0.001 | text |
| T1 | C |  | Professional term usage | full sample | post-test | reference | ✓ | 118 | 5.3 |  |  |  |  | text |
| T1 | T1 | C | Professional term usage | full sample | post-test | main | ✓ | 126 | 12.1 |  | d =0.97 |  | 0.003 | text |
| T1 | C |  | Teacher correction efficiency | full sample |  | reference | ✓ |  | 12.5 |  |  |  |  | text |
| T1 | T1 | C | Teacher correction efficiency | full sample |  | main | ✓ |  | 4.0 |  | 68% |  |  | text |
| T1 | T2 |  | Self-efficacy | full sample | post-test | reference | ✓ |  | 3.2 |  |  |  |  | text |
| T1 | T1 | T2 | Self-efficacy | full sample | post-test | main | ✓ |  | 3.8 |  | +19.4% |  | p<0.05 | text |
| T1 | C |  | Strategy adoption rate | full sample |  | reference | ✓ | 118 |  |  |  |  |  | text |
| T1 | T1 | C | Strategy adoption rate | full sample |  | main | ✓ | 126 |  |  | 53% |  |  | text |
| T2 | T3 |  | Model correction accuracy | full sample |  | reference | ✓ |  | 0.812 |  |  |  |  | text |
| T2 | T4 | T3 | Model correction accuracy | full sample |  | main | ✓ |  | 0.926 |  |  |  | p<0.001 | text |

### Checks: 3 failing, 13 warnings

- **fail** `tasks[0].arms` several_baselines: more than one baseline arm
- **fail** `tasks[0].arms` n_arm_exceeds_sample: sum of n_arm 370 exceeds sample_size 244
- **fail** `tasks[1].arms` n_arm_exceeds_sample: sum of n_arm 4000 exceeds sample_size 244
- **warn** `tasks[0].results[0].stats:n` number_on_page_not_in_quote: n = 118 is on the cited page but not in the quote
- **warn** `tasks[0].results[1].stats:n` number_on_page_not_in_quote: n = 126 is on the cited page but not in the quote
- **warn** `tasks[0].results[2].stats:n` number_on_page_not_in_quote: n = 118 is on the cited page but not in the quote
- **warn** `tasks[0].results[3].stats:n` number_on_page_not_in_quote: n = 126 is on the cited page but not in the quote
- **warn** `tasks[0].results[2].measure_kind` other_without_term: measure_kind is other without a proposed term
- **warn** `tasks[0].results[3].measure_kind` other_without_term: measure_kind is other without a proposed term
- **warn** `tasks[1].results[0].measure_kind` other_without_term: measure_kind is other without a proposed term
- **warn** `tasks[1].results[1].measure_kind` other_without_term: measure_kind is other without a proposed term
- **info** `estimands[T1]` grid_gap: task T1: no estimand for T1 vs C on O4
- **info** `estimands[T1]` grid_gap: task T1: no estimand for T1 vs T2 on O1
- **info** `estimands[T1]` grid_gap: task T1: no estimand for T1 vs T2 on O2
- **info** `estimands[T1]` grid_gap: task T1: no estimand for T1 vs T2 on O5
- **info** `estimands[T1]` grid_gap: task T1: no estimand for T1 vs T2 on O3

## Stability across runs (primary vs r2)

- tasks: 2 of 2 aligned (2 in r2); arms 5 of 5; outcomes 5 of 6
- estimands: 5 in both runs, 1 only here, 5 only in r2
- estimates: 2 stable, 4 with a differing field, 0 without a counterpart in r2, 0 extra in r2 (1 matched by their cell under another estimand)
- design cells equal: study 12/13, tasks 8/8, arms 39/40

Disagreements:

- `study.focus_topic`: the runs give ('other', 'productivity') and ('productivity',)
- `tasks[0].arms[1].ai_model`: the runs give 'VocWriteBench platform' and 'VocWriteBench'
- `tasks[0].results[1]`: estimate est_E1_1: run r2 gives n_obs=244
- `tasks[0].results[3]`: estimate est_E2_1: run r2 gives n_obs=244
- `tasks[0].results[5]`: estimate est_E3_1: run r2 gives effect_value=68.0
- `tasks[0].results[9]`: estimate est_E5_1: run r2 gives n_obs=244, effect_value=53.0
