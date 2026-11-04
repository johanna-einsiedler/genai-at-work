# Split extraction, a trial — Optimizing Vocational English Writing Teaching with Computer-Assisted Feedback: A Big Data Platform Approach (b735897a5d58)

Four passes run 2026-11-04 05:52 with gemini-3.1-pro-preview, prompt version 6c23d30a34+f236623eff; 28,221 input and 8,360 output tokens, about $0.16. ✓ = the quote was found on its page (✗ not found). The abstract was withheld.

## a. What the paper estimates

### Tasks

| id | name | description | sample | quote |
|---|---|---|---|---|
| T1 | Vocational English Writing RCT | A 16-week randomized controlled trial comparing a big data platform (VocWriteBench) with computer-assisted feedback to traditional manual correction for teaching vocational English writing. | 244 third-year Business English majors | p. 4 ✓ “A sample of 244 third-year Business English majors from a university was selected... The experimental group relied on the self-developed VocWriteBench platform... while the control group adopted the traditional manual correction mode without technical support.” |
| T2 | ProWritingBERT Model Evaluation | Comparative experiments evaluating the error correction performance of the domain-tuned ProWritingBERT model against the Grammarly tool. | A test set of 2,000 professional writing errors | p. 5 ✓ “Comparative experiments (using a test set of 2,000 professional writing errors with the same distribution as Grammarly’s test set) demonstrated that our model achieved an F1 score of 0.926” |

### Arms

| id | tasks | reference | control type | label | got | sample | n | n printed in | quote |
|---|---|---|---|---|---|---|---|---|---|
| C | T1 | yes | no_ai_concurrent | Control Group (Manual Correction) | Traditional manual correction mode without technical support | Third-year Business English majors | 118 | p. 4 ✓ “Control Group (n =118; pre-test writing score: M =61.9±9.1; Self-Efficacy Scale score: M =3.1±0.5).” | p. 4 ✓ “the control group adopted the traditional manual correction mode without technical support.” |
| T1 | T1 |  |  | Experimental Group (VocWriteBench) | VocWriteBench platform providing intelligent feedback generation, learner digital portraits, and teaching strategy recommendations. | Third-year Business English majors | 126 | p. 4 ✓ “Experimental Group (n=126; pre-test writing score: M =62.3±8.7; Self-Efficacy Scale score: M =3.2±0.6);” | p. 4 ✓ “The experimental group relied on the self-developed VocWriteBench platform, which integrated core modules such as learners’ digital portrait, intelligent feedback generation, and strategy recommendation algorithm” |
| T2 | T1 | yes | no_ai_prior | Experimental Group (Pre-intervention) | Pre-intervention baseline for the experimental group before using the VocWriteBench platform. | Experimental group students | 126 | p. 4 ✓ “Experimental Group (n=126; pre-test writing score: M =62.3±8.7; Self-Efficacy Scale score: M =3.2±0.6);” | p. 4 ✓ “pre-test mean=52.6±7.8 vs post-test mean =72.2±6.1” |
| T3 | T2 | yes | other_ai | Grammarly Baseline | Grammarly error correction tool | Professional writing errors | 2000 | p. 5 ✓ “using a test set of 2,000 professional writing errors with the same distribution as Grammarly’s test set” | p. 5 ✓ “significantly outperforming Grammarly’s 0.812 (t=7.34, p<0.001).” |
| T4 | T2 |  |  | ProWritingBERT Model | Domain-tuned BERT model (ProWritingBERT) adapted using 1.2 million JD job descriptions. | Professional writing errors | 2000 | p. 5 ✓ “using a test set of 2,000 professional writing errors with the same distribution as Grammarly’s test set” | p. 5 ✓ “we developed a domain-tuned BERT model (ProWritingBERT).” |

### Outcomes

| id | measure | unit | better | class | kind | finding type | measured on | how measured | quote |
|---|---|---|---|---|---|---|---|---|---|
| O_accuracy | Writing accuracy | Standardized score (0-100) | up | performance | rating | productivity_quality | output | Composite metric combining grammatical error density and lexical misuse rate | p. 4 ✓ “The standardized scores for writing accuracy were calculated using a composite metric combining grammatical error density (errors per 100 words) and lexical misuse rate... with scores ranging from 0 to 100” |
| O_term_usage | Usage of professional terms | Terms per text | up | performance | output_count | productivity_time (from the kind; the model said productivity_quality) | output | Frequency of core terms extracted from the 1.2 million job-related terms in the JD corpus | p. 4 ✓ “The usage of professional terms was quantified using a 'post-intervention vs. pre-intervention' ratio, based on the frequency of core terms (e.g., 'agile management', 'ROI analysis')” |
| O_teacher_efficiency | Teacher correction efficiency | Minutes per essay | down | performance | duration | productivity_time | worker | Average time required for teachers to complete individual writing task corrections (including error annotation and feedback drafting) | p. 4 ✓ “The teacher correction efficiency refers to the average time (minutes per essay) required for teachers to complete individual writing task corrections (including error annotation and feedback drafting).” |
| O_overall_efficiency | Overall teaching efficiency | Percentage improvement | up | performance | completion_share | productivity_time | worker | Composite metrics measuring time cost and strategy effectiveness | p. 6 ✓ “Through composite metrics measuring time cost and strategy effectiveness, overall teaching efficiency improves by 41.8%, breaking through the efficiency bottleneck of traditional manual grading.” |
| O_adoption | Adoption rate of teaching strategies | Percentage | up | behaviour |  | adoption_usage | worker | Overall adoption rate of algorithmic recommendation strategies versus natural adoption strategies | p. 5 ✓ “demonstrated a 53% increase in overall adoption rate of algorithmic recommendation strategies” |
| O_self_efficacy | Self-efficacy | Scale score (1-5) | up | subjective |  | secondary_outcome | worker | Self-Efficacy Scale | p. 6 ✓ “self-efficacy scale scores rise from 3.2 to 3.8 (+19.4%, p<0.05), validating the practical value” |
| O_competency_errors | Competency profile error rates | Percentage | down | performance | error_count | productivity_quality | output | Error data inversion mapping error rates across dimensions like grammar, vocabulary, terminology, logic, format, and cross-cultural expression | p. 3 ✓ “Through error data inversion combined with multimodal feature fusion, precise characterization of writing capabilities was achieved. Specifically: -Grammar error rate decreased from 52% to 20%” |
| O_f1_score | Error correction accuracy | F1 score | up | performance | pass_rate | productivity_quality | output | F1 score on a test set of 2,000 professional writing errors | p. 5 ✓ “demonstrated that our model achieved an F1 score of 0.926 in scenarios like professional term correction... significantly outperforming Grammarly’s 0.812” |

### Estimands

| id | task | arm vs ref | outcome | subgroup | horizon | contrast | estimand type | exhibits | statement | quote |
|---|---|---|---|---|---|---|---|---|---|---|
| E1_accuracy | T1 | T1 vs C | O_accuracy | Full sample | Post-test (16 weeks) | ai_vs_no_ai | itt |  | In the Vocational English Writing RCT, the Experimental Group (VocWriteBench) versus the Control Group (Manual Correction) on Writing accuracy, for the full sample, at Post-test (16 weeks). | p. 4 ✓ “Experimental Group: Post-test scores increased by 37.2% compared to pre-test (pre-test mean=52.6±7.8 vs post-test mean =72.2±6.1), significantly outperforming the control group’s improvement of +12.5% (pre-test mean=51.9±8.2 vs post-test mean =58.4±7.5).” |
| E2_terms | T1 | T1 vs C | O_term_usage | Full sample | Post-test (16 weeks) | ai_vs_no_ai | itt |  | In the Vocational English Writing RCT, the Experimental Group (VocWriteBench) versus the Control Group (Manual Correction) on Usage of professional terms, for the full sample, at Post-test (16 weeks). | p. 4 ✓ “The experimental group demonstrated a 2.8-fold increase in professional term usage compared to the pre-test (M =3.2 terms per text vs. post-test M=12.1 terms per text), significantly surpassing the control group’s 0.7-fold increase” |
| E3_teacher_efficiency | T1 | T1 vs C | O_teacher_efficiency | Full sample |  | ai_vs_no_ai | itt |  | In the Vocational English Writing RCT, the Experimental Group (VocWriteBench) versus the Control Group (Manual Correction) on Teacher correction efficiency, for the full sample. | p. 5 ✓ “the experimental group reduced individual correction time from 12.5 minutes in the control group to 4.0 minutes, achieving a 68% time-saving.” |
| E4_adoption | T1 | T1 vs C | O_adoption | Full sample |  | ai_vs_no_ai | itt | Figure 2 | In the Vocational English Writing RCT, the Experimental Group versus the Control Group on Adoption rate of teaching strategies, for the full sample. | p. 5 ✓ “The A/B test based on the two-dimensional adaptation model (Equation 4.2) (Experimental Group n =126, Control Group n =118, Strategy Recommendation as the sole variable) demonstrated a 53% increase in overall adoption rate of algorithmic recommendation strategies” |
| E5_overall_efficiency | T1 | T1 vs C | O_overall_efficiency | Full sample |  | ai_vs_no_ai | itt |  | In the Vocational English Writing RCT, the Experimental Group versus the Control Group on Overall teaching efficiency, for the full sample. | p. 6 ✓ “Through composite metrics measuring time cost and strategy effectiveness, overall teaching efficiency improves by 41.8%, breaking through the efficiency bottleneck of traditional manual grading.” |
| E6_self_efficacy | T1 | T1 vs T2 | O_self_efficacy | Full sample | Post-test (16 weeks) | pre_vs_post | itt |  | In the Vocational English Writing RCT, the Experimental Group at post-test versus pre-test on Self-efficacy, for the full sample, at Post-test (16 weeks). | p. 6 ✓ “Learners demonstrate significant progress in core dimensions: grammatical error density decreases by 37.2%; industry term usage increases 2.8 times; self-efficacy scale scores rise from 3.2 to 3.8 (+19.4%, p<0.05)” |
| E7_radar | T1 | T1 vs T2 | O_competency_errors | Full sample | Post-intervention | pre_vs_post | itt | Figure 1 | In the Vocational English Writing RCT, the Experimental Group post-intervention versus pre-intervention on Competency profile error rates, for the full sample, at Post-intervention. | p. 3 ✓ “By standardizing Z-score normalization on 9-dimensional data, we generated a “pre-intervention (blue) vs post-intervention (red)” radar chart as shown in Figure” |
| E8_radar_tech | T1 | T1 vs T2 | O_competency_errors | Technical trainees | Post-intervention | pre_vs_post | itt |  | In the Vocational English Writing RCT, the Experimental Group post-intervention versus pre-intervention on Competency profile error rates, for Technical trainees, at Post-intervention. | p. 3 ✓ “Technical trainees exhibited “term proficiency (45 points) <innovation capability (79 points)”. Their error rate in terminology reached 78% before intervention... which improved to 22% post-intervention.” |
| E9_radar_arts | T1 | T1 vs T2 | O_competency_errors | Liberal arts trainees | Post-intervention | pre_vs_post | itt |  | In the Vocational English Writing RCT, the Experimental Group post-intervention versus pre-intervention on Competency profile error rates, for Liberal arts trainees, at Post-intervention. | p. 3 ✓ “Liberal arts trainees demonstrated “cultural literacy (58 points) <format mastery (90 points)”. Cultural errors initially stood at 30%... but dropped to 10% post-intervention, eliminating the gap.” |
| E10_model_eval | T2 | T4 vs T3 | O_f1_score | Full sample |  | ai_vs_ai | not_applicable |  | In the ProWritingBERT Model Evaluation, the ProWritingBERT Model versus the Grammarly Baseline on Error correction accuracy, for the full sample. | p. 5 ✓ “demonstrated that our model achieved an F1 score of 0.926 in scenarios like professional term correction... significantly outperforming Grammarly’s 0.812 (t=7.34, p<0.001).” |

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

Shows a capability radar chart comparing before and after intervention.

### Figure 2 (p. 5) — Hierarchical dependence differences in the adoption rate of teaching strategies (basic layer/professional layer stratégical layer)

Displays the hierarchical dependence differences in adoption rates of various teaching strategy layers.

### Numbers stated in the text

- p. 1 ✓ “Corporate research indicates that 68% of new employees face substantially increased communication costs due to inadequate writing skills, while traditional manual grading suffers from bottlenecks including over 72-hour feedback delays and lack of personalized insights.” — Baseline challenges in communication and manual grading.
- p. 1 ✓ “Through an AI feedback engine enhanced with industry corpora (92.6% accuracy), dynamic integration of 1.2 million job description samples, a 9-dimensional writing competency profiling system (quantitative metrics including grammar, vocabulary, logic, professionalism, and confidence), and reinforcement learning-driven dynamic teaching strategy recommendation algorithms (improving learning efficiency by 41.8%), this research establishes a "diagnosis-feedback-optimization" closed-loop system.” — Overview of the proposed big data-driven system's features and overall learning efficiency improvement.
- p. 1 ✓ “The data source layer contains a student writing database with 100,000 annotated writing materials (including keyboard input streams, revision history, and other process data, all processed through encryption and desensitization).” — Sample size of the annotated student writing materials database.
- p. 1 ✓ “The industry benchmark corpus collects 12,000 job descriptions from Fortune 500 companies and JD.com, with professional expression benchmarks constructed through compliant screening.” — Sample size of job descriptions for the industry benchmark corpus.
- p. 1 ✓ “The data processing layer utilizes the Spark stream engine to support batch processing with high-concurrency real-time computing at 1000QPS (achieved through 90G heap memory optimization for low-latency resolution).” — Performance metrics of the data processing layer.
- p. 2 ✓ “The feedback generation model within the intelligent engine layer employs a multi-strategy integrated architecture (combining rule engines with deep learning collaboration, achieving 91.2% accuracy in feedback generation).” — Accuracy rate of the feedback generation model.
- p. 2 ✓ “The strategy recommendation algorithm operates through a reinforcement learning framework (with 93.5% coverage of scenarios), dynamically generating teaching intervention strategies tailored to learners’ profiles.” — Scenario coverage capability of the strategy recommendation algorithm.
- p. 2 ✓ “In the application layer, the teacher dashboard constructs a real-time data dashboard (automatically updated every 30 seconds), visually presenting core metrics such as writing checkpoints and strategy effectiveness.” — Refresh rate of the application layer's real-time data dashboard.
- p. 2 ✓ “The student interface features a three-tier feedback system (“Grammar Standards-Logical Structure-Professional Expression”) with response latency ≤1 second, enabling instant [ 2] corrections during learning processes.” — Response latency of the student interface feedback system.
- p. 2 ✓ “A professional writing benchmark corpus was constructed using multi-platform heterogeneous data sources, aggregating 1.2 million English job descriptions (JD) [ 3] from LinkedIn (global career platform) and Zhaopin (domestic career platform).” — Sample size of job descriptions aggregated for the benchmark corpus.
- p. 2 ✓ “Through regular expression cleaning and SimHash-based deduplication/noising (with a duplicate filtering rate ≥96.8%), a standardized raw corpus was established.” — Duplicate filtering rate applied to establish the raw corpus.
- p. 2 ✓ “By employing TF-IDF global feature selection combined with BERTopic topic modeling, cross-industry generic phrases (e.g., project lifecycle management) and domain-specific phrases (e.g., agile sprint planning) were precisely extracted, forming an industry benchmark corpus containing 18,726 annotated phrases (coverage verification: ≥89.3% alignment with target JD positions).” — Size of the industry benchmark corpus phrases and its coverage alignment.
- p. 2 ✓ “A quarterly update system was implemented, incorporating new job data ( ≥50,000 entries per quarter), maintaining the corpus’s industry relevance through incremental pre-training (accuracy verification: ≥92.1% recognition of new job phrases).” — Volume of new job entries for quarterly updates and recognition accuracy.
- p. 2 ✓ “1) Foundation Tier (Comprehensive Score <40): Focusing on language fundamentals, this tier utilizes GrammarBERT’s error correction results to provide “syntax error localization with scenario-specific professional example recommendations” (examples selected from a dynamic industry corpus with ≥91.5% relevance).” — Criteria and characteristics of the Foundation Tier in dynamic adaptation.
- p. 3 ✓ “3) [ 4] Strategy Tier (Score ≥70): Boosting high-level expression competitiveness, this tier integrates metaphor detection models (trained with GPT-4few-shot) and cross-cultural expression models (trained with US/EU/Australia workplace data) to offer “rhetorical optimization prompts and cross-cultural expression adjustments” (style referencing Fortune 500 corporate copy with ≥87.2% stylistic alignment).” — Criteria and characteristics of the Strategy Tier in dynamic adaptation.
- p. 3 ✓ “For learners with low self-efficacy (confidence level ≤3 on a 1-5 scale), we provide foundational encouragement at the basic level, such as “This revision makes your expression more professional. You’ve grasped the core logic of workplace writing!”” — Confidence level criteria for low self-efficacy learners.
- p. 3 ✓ “For learners with high self-efficacy (confidence level ≥4), we add challenging tasks at the strategic level, like “Try rephrasing arguments using metaphors, referencing industry cases like Amazon’s ’flywheel’ metaphor. ”” — Confidence level criteria for high self-efficacy learners.
- p. 3 ✓ “Using a corpus of 2,000 “ideal candidate” profiles annotated by top 500 corporate recruiters, we established professional competency benchmarks: The terminology dimension scored 90 points with ≥85% coverage.” — Details of the ideal candidate profiles corpus and benchmark terminology score.
- p. 3 ✓ “Their error rate in terminology reached 78% before intervention, [ 5] showing significant **-level deviation from the benchmark, which improved to 22% post-intervention.” — Technical trainees' terminology error rates before and after intervention.
- p. 3 ✓ “Cultural errors initially stood at 30%, significantly higher than the benchmark by 5% (p<0.05), but dropped to 10% post-intervention, eliminating the gap.” — Liberal arts trainees' cultural error rates before and after intervention.
- p. 3 ✓ “The red area in the radar chart (post-intervention) shows complete contraction, with core competencies like grammar and terminology narrowing their deficits against the benchmark by 70%-85%.” — Percentage of deficits narrowed against benchmarks for core competencies post-intervention.
- p. 3 ✓ “The strategy candidate set (covering three levels: basic layer, professional layer, and strategy layer) consists of 28 sub-strategies such P(s|e)Sim(s, h)as “grammar rule explanation” and “industry term substitution”.” — Number of sub-strategies in the strategy candidate set.
- p. 4 ✓ “This model outputs the repair success rate of specific errors (e.g., grammatical errors or term misuse) for each strategy pair (e.g., “industry term substitution” has a P(s|e) =0.82 for the “insufficient term matching” error).” — Example output for the repair success rate of specific errors.
- p. 4 ✓ “Learners’ historically adopted strategies (e.g., preference for “example sentence demonstration” over “rule explanation”) are converted into feature vectors and matched with candidate strategy vectors (similarity range 0-1, threshold ≥0.6 indicates high compatibility).” — Threshold value indicating high compatibility of candidate strategy vectors.
- p. 4 ✓ “The weight coefficients 𝛼 = 0.7 (error adaptation priority) and 𝛽 = 0.3 (preference adaptation weight) were optimized through grid search (cross-validation accuracy reached 89.3%).” — Grid search optimization of weight coefficients and cross-validation accuracy.
- p. 4 ✓ “Integrating data from three rounds of iterative experiments (including 16-week experimental data from 2023.09-2024.01 and additional validation data from 2024.03-2024.07, with a cumulative sample size N =5,218), we minimized the deviation between the proposed strategy recommendation and actual repair effectiveness (loss function: cross-entropy; iteration count: 500 rounds; convergence error <0.01).” — Details of the experimental data sample size and modeling iterations.
- p. 4 ✓ “A sample of 244 third-year Business English majors from a university was selected using the following criteria: g1 Completed “Professional English Writing” course; g2 IELTS score <7.0 (to avoid ceiling effect interference).” — Sample size and selection criteria for the controlled trial participants.
- p. 4 ✓ “Through random stratification to control confounding variables (stratification dimensions: grade level, Business English course grades), the final groupings were: Experimental Group (n=126; pre-test writing score: M =62.3±8.7; Self-Efficacy Scale score: M =3.2±0.6); Control Group (n =118; pre-test writing score: M =61.9±9.1; Self-Efficacy Scale score: M =3.1±0.5).” — Final sample sizes and pre-test scores for both groups.
- p. 4 ✓ “The independent sample t-test showed that there was no significant difference between the groups in the pre-test writing performance (p=0.78) and self-efficacy (p =0.42) (p<0.05), [ 8] which ensured the baseline comparability.” — Statistical results verifying baseline comparability of the samples.
- p. 4 ✓ “Experimental Group: Post-test scores increased by 37.2% compared to pre-test (pre-test mean=52.6±7.8 vs post-test mean =72.2±6.1), significantly outperforming the control group’s improvement of +12.5% (pre-test mean=51.9±8.2 vs post-test mean =58.4±7.5).” — Comparison of writing accuracy score improvements between experimental and control groups.
- p. 4 ✓ “Independent samples t-tests demonstrated highly significant inter-group differences (p<0.001, Cohen’s d=1.23, large effect size), [ 9] indicating that the real-time grammar correction through the GrammarBERT model and vocabulary adaptation feedback via the industry-specific phrase matching algorithm effectively reduced language-level errors.” — Statistical significance and effect size for the reduction of language-level errors.
- p. 4 ✓ “The usage of professional terms was quantified using a “post-intervention vs. pre-intervention” ratio, based on the frequency of core terms (e.g., “agile management”, “ROI analysis”) extracted from the 1.2 million job-related terms in the JD corpus.” — Methodology based on JD corpus size used to quantify professional term usage.
- p. 4 ✓ “The experimental group demonstrated a 2.8-fold increase in professional term usage compared to the pre-test (M =3.2 terms per text vs. post-test M=12.1 terms per text), significantly surpassing the control group’s 0.7-fold increase (pre-test M =3.1 vs. post-test M =5.3).” — Outcome metrics showing the increase in professional term usage across groups.
- p. 4 ✓ “This highly significant inter-group difference (p =0.003, Cohen’s d =0.97, large effect size) validates the effectiveness of the platform’s dynamic industry corpus (extracted through TF-IDF+BERTopic) and professional adaptation analysis engine in enhancing terminology application, thereby aligning writing content more closely with corporate job requirements.” — Statistical evaluation and effect size for terminology application enhancement.
- p. 5 ✓ “Analysis of strategy adoption behaviors in the experimental group (n=126) reveals hierarchical differences between algorithmic recommendation strategies and natural adoption strategies, as shown in Figure 2.” — Sample size associated with the analysis of strategy adoption behaviors.
- p. 5 ✓ “At the foundational layer, grammar correction demonstrated higher acceptance rates (82.5%) due to its inherent necessity for writing quality and ease of manual verification.” — Acceptance rate for grammar correction at the foundational layer.
- p. 5 ✓ “The algorithm’s efficiency enhancement only achieved marginal improvement (+7.2%).” — Efficiency enhancement improvement attributed to the algorithm.
- p. 5 ✓ “While traditional methods required teachers to manually review 1.2 million JD.com corpora to identify “industry-specific phrase gaps, ” the platform’s dynamic industry corpus significantly improved precision, boosting adoption rates by 26.2%.” — Impact of the platform on precision and adoption rate compared to traditional methods.
- p. 5 ✓ “Leveraging metaphor detection models (Section 4.2, GPT-4 few-shot training) and learner confidence profiles (Section 4.1), the platform delivered challenging tasks to high-performing learners, activating an additional 25.3% adoption rate growth.” — Adoption rate growth from delivering challenging tasks to high-performing learners.
- p. 5 ✓ “Building upon the general BERT architecture, we conducted domain-adaptive pre-training using 1.2 million JD job descriptions (training rounds: 15; learning rate: 3 ×10⁻⁵; batch size: 32) and integrated GrammarBERT’s syntax correction module.” — Pre-training setup parameters for the domain-adaptive BERT architecture.
- p. 5 ✓ “Comparative experiments (using a test set of 2,000 professional writing errors with the same distribution as Grammarly’s test set) demonstrated that our model achieved an F1 score of 0.926 in scenarios like professional term correction (e.g., [ 10] misuse of stakeholder alignment) and format compliance verification, significantly outperforming Grammarly’s 0.812 (t=7.34, p<0.001).” — Test set sample size and comparison of model F1 scores.
- p. 5 ✓ “This improvement stems from the model’s reliance on industry-specific corpora, which reduces recognition accuracy for sector-specific expressions by 34%.” — Effect of reliance on industry-specific corpora.
- p. 5 ✓ “The A/B test based on the two-dimensional adaptation model (Equation 4.2) (Experimental Group n =126, Control Group n =118, Strategy Recommendation as the sole variable) demonstrated a 53% increase in overall adoption rate of algorithmic recommendation strategies (Occupational Level + 26.2%, Strategy Level + 25.3%), with mid-to-high-level strategies (Occupational/Strategy Level) showing over 25% adoption growth.” — A/B test outcomes highlighting the increase in overall adoption rate of recommended strategies.
- p. 5 ✓ “Through Spark stream processing engine (Section 3.1), real-time capture of process characteristics like “revision hesitation duration” and “error clustering patterns” enabled early warnings for writing bottlenecks (e.g., stagnation caused by term deficiency), reducing grammatical error rates from 52% to 20%.” — Reduction in grammatical error rates enabled by real-time early warnings.
- p. 5 ✓ “The dynamic updating of the [ 12] 9-dimensional competency profile (iterated every 7 days with learning curve correlation weights 𝛼 = 0.6) empowered teachers to customize “industry-specific phrase check-in tasks” for students with term gaps and “transition word reinforcement training” for those with logical weaknesses, creating a closed-loop system of “competency diagnosis-strategic intervention-effectiveness verification”.” — Update frequency and weight parameters for the dynamic competency profile.
- p. 5 ✓ “The dynamic industry corpus establishes a triangular closed-loop system of “enterprise needs → teaching content → learning outcomes”, with quarterly integration of 50,000 new job position data points.” — Volume of new job position data points added quarterly to the corpus.
- p. 5 ✓ “Post-experiment analysis shows students’ professional terminology usage increased by 2.8 times (5.2 sessions), while format compliance rose from 64% to 89%.” — Outcomes reflecting the increase in terminology usage and format compliance post-experiment.
- p. 6 ✓ “On the instructor dashboard, key driver features for strategy recommendations are visualized (e.g., “term matching <0.75” being the core trigger for the “industry term substitution” strategy with a SHAP value of 0.62).” — Example of a visual trigger and SHAP value for strategy recommendation on the instructor dashboard.
- p. 6 ✓ “Student feedback includes explainable annotations (e.g., “This recommendation is based on adoption records from 87% of similar learners, belowhelping improve job-specific keyword coverage”), which not only enhances learning trust but also supports metacognitive development (e.g., understanding “why this strategy was recommended”) [15].” — Annotated metric showcasing learner adoption base used for explainable feedback.
- p. 6 ✓ “This study validates through a 16-week randomized controlled trial (N=244) that the big data-driven professional writing teaching platform achieves dual leaps in “teaching efficiency and learning outcomes”.” — Sample size and trial duration validating the proposed platform.
- p. 6 ✓ “By integrating Spark stream processing (real-time process data analysis), intelligent feedback generation (multi-strategy collaborative model), and reinforcement learning recommendation algorithms, it reduces teachers’ grading time by 68% (from 12.5 minutes per essay to 4.0 minutes, 5.2 sessions) while boosting manual decision-making efficiency for error-strategy matching by 72% (from 12 minutes per essay to 3.4 minutes per essay).” — Efficiency outcomes indicating reductions in teachers' grading and decision-making time.
- p. 6 ✓ “Through composite metrics measuring time cost and strategy effectiveness, overall teaching efficiency improves by 41.8%, breaking through the efficiency bottleneck of traditional manual grading.” — Overall rate of teaching efficiency improvement achieved.
- p. 6 ✓ “Learners demonstrate significant progress in core dimensions: grammatical error density decreases by 37.2%; industry term usage increases 2.8 times; self-efficacy scale scores rise from 3.2 to 3.8 (+19.4%, p<0.05), validating the practical value of the “process-capability dual-track optimization” model (6.2 session).” — Significant progress metrics observed for learners in the core dimensions tested.

## c. The estimates mapped to the estimands

### E1_accuracy — In the Vocational English Writing RCT, the Experimental Group (VocWriteBench) versus the Control Group (Manual Correction) on Writing accuracy, for the full sample, at Post-test (16 weeks).

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_E1_main | main | text | Independent samples t-test comparing post-test versus pre-test score improvements | 118 | 58.4 | 7.5 | 126 | 72.2 | 6.1 | 244 | 1.23 | 1.23 | standardized_difference | SDs |  |  |  | <0.001 |  |  | p. 4 ✓ “Experimental Group: Post-test scores increased by 37.2% compared to pre-test (pre-test mean=52.6±7.8 vs post-test mean =72.2±6.1), significantly outperforming the control group’s improvement of +12.5% (pre-test mean=51.9±8.2 vs post-test mean =58.4±7.5).” |  |

*Why est_E1_main is the main estimate:* This is the main result of the RCT evaluating writing accuracy improvement.

### E2_terms — In the Vocational English Writing RCT, the Experimental Group (VocWriteBench) versus the Control Group (Manual Correction) on Usage of professional terms, for the full sample, at Post-test (16 weeks).

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_E2_main | main | text | Comparison of post-test term usage frequency | 118 | 5.3 |  | 126 | 12.1 |  | 244 | 0.97 | 0.97 | standardized_difference | SDs |  |  | 0.003 | 0.003 |  |  | p. 4 ✓ “The experimental group demonstrated a 2.8-fold increase in professional term usage compared to the pre-test (M =3.2 terms per text vs. post-test M=12.1 terms per text), significantly surpassing the control group’s 0.7-fold increase (pre-test M =3.1 vs. post-test M =5.3).” |  |

*Why est_E2_main is the main estimate:* This represents the primary analysis on the use of professional terms for the RCT.

### E3_teacher_efficiency — In the Vocational English Writing RCT, the Experimental Group (VocWriteBench) versus the Control Group (Manual Correction) on Teacher correction efficiency, for the full sample.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_E3_main | main | text | Comparison of manual correction time per essay |  | 12.5 |  |  | 4.0 |  |  | 68% | 68.0 | percent_change | percent |  |  |  |  |  |  | p. 6 ✓ “By integrating Spark stream processing (real-time process data analysis), intelligent feedback generation (multi-strategy collaborative model), and reinforcement learning recommendation algorithms, it reduces teachers’ grading time by 68% (from 12.5 minutes per essay to 4.0 minutes, 5.2 sessions)” |  |

*Why est_E3_main is the main estimate:* Demonstrates the core time-saving advantage and efficiency increase for teachers.

### E4_adoption — In the Vocational English Writing RCT, the Experimental Group versus the Control Group on Adoption rate of teaching strategies, for the full sample.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_E4_main | main | text | A/B test evaluating strategy adoption behavior | 118 |  |  | 126 |  |  | 244 | 53% | 53.0 | percent_change | percent |  |  |  |  |  |  | p. 5 ✓ “The A/B test based on the two-dimensional adaptation model (Equation 4.2) (Experimental Group n =126, Control Group n =118, Strategy Recommendation as the sole variable) demonstrated a 53% increase in overall adoption rate of algorithmic recommendation strategies” |  |

*Why est_E4_main is the main estimate:* Reports the primary metric regarding the increased adoption of teaching strategies.

### E5_overall_efficiency — In the Vocational English Writing RCT, the Experimental Group versus the Control Group on Overall teaching efficiency, for the full sample.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_E5_main | main | text | Composite efficiency metric tracking time cost and effectiveness |  |  |  |  |  |  |  | 41.8% | 41.8 | percent_change | percent |  |  |  |  |  |  | p. 6 ✓ “Through composite metrics measuring time cost and strategy effectiveness, overall teaching efficiency improves by 41.8%, breaking through the efficiency bottleneck of traditional manual grading.” |  |

*Why est_E5_main is the main estimate:* Provides the overall measure of teaching efficiency improvements.

### E6_self_efficacy — In the Vocational English Writing RCT, the Experimental Group at post-test versus pre-test on Self-efficacy, for the full sample, at Post-test (16 weeks).

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_E6_main | main | text | Pre-test vs post-test comparison of self-efficacy scores |  | 3.2 |  |  | 3.8 |  |  | +19.4% | 19.4 | percent_change | percent |  |  |  | <0.05 |  |  | p. 6 ✓ “self-efficacy scale scores rise from 3.2 to 3.8 (+19.4%, p<0.05)” |  |

*Why est_E6_main is the main estimate:* This summarizes the psychological outcome impact as measured by the self-efficacy scale.

### E7_radar — In the Vocational English Writing RCT, the Experimental Group post-intervention versus pre-intervention on Competency profile error rates, for the full sample, at Post-intervention.

*No estimate mapped.*

### E8_radar_tech — In the Vocational English Writing RCT, the Experimental Group post-intervention versus pre-intervention on Competency profile error rates, for Technical trainees, at Post-intervention.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_E8_main | main | text | Pre vs post intervention comparison for terminology errors of technical trainees |  | 78.0 |  |  | 22.0 |  |  |  |  | mean_difference | percent |  |  |  |  |  |  | p. 3 ✓ “Their error rate in terminology reached 78% before intervention, [ 5] showing significant **-level deviation from the benchmark, which improved to 22% post-intervention.” |  |

*Why est_E8_main is the main estimate:* Reports the focal impact explicitly measured for the technical trainees subgroup on terms.

### E9_radar_arts — In the Vocational English Writing RCT, the Experimental Group post-intervention versus pre-intervention on Competency profile error rates, for Liberal arts trainees, at Post-intervention.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_E9_main | main | text | Pre vs post intervention comparison for cultural errors of liberal arts trainees |  | 30.0 |  |  | 10.0 |  |  |  |  | mean_difference | percent |  |  |  |  |  |  | p. 3 ✓ “Cultural errors initially stood at 30%, significantly higher than the benchmark by 5% (p<0.05), but dropped to 10% post-intervention, eliminating the gap.” |  |

*Why est_E9_main is the main estimate:* Reports the focal impact explicitly measured for the liberal arts trainees subgroup on culture.

### E10_model_eval — In the ProWritingBERT Model Evaluation, the ProWritingBERT Model versus the Grammarly Baseline on Error correction accuracy, for the full sample.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_E10_main | main | text | Comparative performance on 2,000 professional writing errors |  | 0.812 |  |  | 0.926 |  | 2000 |  |  | mean_difference |  |  |  |  | <0.001 | t=7.34 |  | p. 5 ✓ “Comparative experiments (using a test set of 2,000 professional writing errors with the same distribution as Grammarly’s test set) demonstrated that our model achieved an F1 score of 0.926 in scenarios like professional term correction (e.g., [ 10] misuse of stakeholder alignment) and format compliance verification, significantly outperforming Grammarly’s 0.812 (t=7.34, p<0.001).” |  |

*Why est_E10_main is the main estimate:* This evaluates the accuracy performance of the proposed model versus the baseline product.

### Estimands without a number

- E7_radar: The text lists pre-post improvements across 6 disparate dimensions (grammar, logical coherence, format, etc.) separately but provides no aggregated composite metric corresponding to an overall profile error rate for the full sample.

### Effect estimates in the exhibits that belong to no estimand

- text, page 3: Detailed pre-post reductions in specific competency error dimensions for the full sample (grammar, vocabulary, logical coherence, format compliance, cross-cultural expression)

## d. Study, task and arm variables

| field | value |
|---|---|
| scale | "micro" (p. 4 ✓) |
| research_design | "lab_rct" (p. 4 ✓) |
| identification_strategy | "random_assignment" (p. 4 ✓) |
| experimental_design | "across_person" (p. 4 ✓) |
| unit_of_analysis | "individual" (p. 4 ✓) |
| data_source | ["experimental_data"] (p. 4 ✓) |
| period_start_year | 2023 (p. 4 ✓) |
| period_start_month | 9 |
| period_end_year | 2024 (p. 4 ✓) |
| period_end_month | 7 |
| sample_size | 244 (p. 4 ✓) |
| preregistered | "not_stated" (p. 4 ✓) |
| incentivized | "not_stated" (p. 4 ✓) |
| focus_topic | "productivity" (p. 4 ✓) |
| focus_topic_secondary | [] (p. 4 ✓) |
| focus_dimension | ["supply"] (p. 4 ✓) |
| study_notes | "Study with university students performing vocational English writing." |

### Task T1

| field | value |
|---|---|
| task_id | "T1" |
| task_name | "Vocational English Writing RCT" |
| task_label | "writing" (p. 4 ✓) |
| soc_major_group | "not_applicable" (p. 4 ✓) |
| task_structure | "open_ended" (p. 4 ✓) |
| task_embodiment | "remote" (p. 4 ✗) |
| task_notes | "Students in a Professional English Writing course." |

**Arm C**

| field | value |
|---|---|
| arm_id | "C" |
| arm_label | "Control Group (Manual Correction)" |
| is_baseline | true |
| control_type | "no_ai_concurrent" (p. 4 ✓) |
| sample_population | "third-year Business English majors" (p. 4 ✓) |
| sample_population_type | "students" (p. 4 ✓) |
| sample_expertise | "intermediate" (p. 4 ✓) |
| sample_representativeness | "non_representative_sample" (p. 4 ✓) |
| countries | ["China"] (p. 1 ✓) |
| n_arm | 118 (p. 4 ✓) |
| arm_description | "Traditional manual correction mode without technical support" (p. 4 ✓) |
| arm_notes | null |
| ai_model | null (p. 4 ✓) |
| ai_role | "none" (p. 4 ✓) |
| is_agentic | null (p. 4 ✓) |
| ai_measure | null (p. 4 ✓) |

**Arm T1**

| field | value |
|---|---|
| arm_id | "T1" |
| arm_label | "Experimental Group (VocWriteBench)" |
| is_baseline | false |
| control_type | null (p. 4 ✓) |
| sample_population | "third-year Business English majors" (p. 4 ✓) |
| sample_population_type | "students" (p. 4 ✓) |
| sample_expertise | "intermediate" (p. 4 ✓) |
| sample_representativeness | "non_representative_sample" (p. 4 ✓) |
| countries | ["China"] (p. 1 ✓) |
| n_arm | 126 (p. 4 ✓) |
| arm_description | "VocWriteBench platform providing intelligent feedback generation, learner digital portraits, and teaching strategy recommendations." (p. 4 ✓) |
| arm_notes | null |
| ai_model | "VocWriteBench platform" (p. 4 ✓) |
| ai_role | "ai_review" (p. 4 ✓) |
| is_agentic | false (p. 4 ✓) |
| ai_measure | "experimental_access" (p. 4 ✓) |

**Arm T2**

| field | value |
|---|---|
| arm_id | "T2" |
| arm_label | "Experimental Group (Pre-intervention)" |
| is_baseline | true |
| control_type | "no_ai_prior" (p. 4 ✓) |
| sample_population | "third-year Business English majors" (p. 4 ✓) |
| sample_population_type | "students" (p. 4 ✓) |
| sample_expertise | "intermediate" (p. 4 ✓) |
| sample_representativeness | "non_representative_sample" (p. 4 ✓) |
| countries | ["China"] (p. 1 ✓) |
| n_arm | 126 (p. 4 ✓) |
| arm_description | "Pre-intervention baseline for the experimental group before using the VocWriteBench platform." (p. 4 ✓) |
| arm_notes | null |
| ai_model | null (p. 4 ✓) |
| ai_role | "none" (p. 4 ✓) |
| is_agentic | null (p. 4 ✓) |
| ai_measure | null (p. 4 ✓) |

### Task T2

| field | value |
|---|---|
| task_id | "T2" |
| task_name | "ProWritingBERT Model Evaluation" |
| task_label | "editing_feedback" (p. 5 ✗) |
| soc_major_group | "not_applicable" (p. 5 ✗) |
| task_structure | "closed" (p. 5 ✓) |
| task_embodiment | "remote" (p. 5 ✗) |
| task_notes | "Model evaluation on a test set of errors." |

**Arm T3**

| field | value |
|---|---|
| arm_id | "T3" |
| arm_label | "Grammarly Baseline" |
| is_baseline | true |
| control_type | "other_ai" (p. 5 ✓) |
| sample_population | "test set of 2,000 professional writing errors" (p. 5 ✓) |
| sample_population_type | "other" [proposed: test set] (p. 5 ✓) |
| sample_expertise | "not_applicable" (p. 5 ✓) |
| sample_representativeness | "non_representative_sample" (p. 5 ✓) |
| countries | ["online, unspecified"] (p. 5 ✓) |
| n_arm | 2000 (p. 5 ✓) |
| arm_description | "Grammarly error correction tool" (p. 5 ✓) |
| arm_notes | null |
| ai_model | "Grammarly" (p. 5 ✓) |
| ai_role | "ai_only" (p. 5 ✓) |
| is_agentic | false (p. 5 ✓) |
| ai_measure | "experimental_access" (p. 5 ✓) |

**Arm T4**

| field | value |
|---|---|
| arm_id | "T4" |
| arm_label | "ProWritingBERT Model" |
| is_baseline | false |
| control_type | null (p. 5 ✓) |
| sample_population | "test set of 2,000 professional writing errors" (p. 5 ✓) |
| sample_population_type | "other" [proposed: test set] (p. 5 ✓) |
| sample_expertise | "not_applicable" (p. 5 ✓) |
| sample_representativeness | "non_representative_sample" (p. 5 ✓) |
| countries | ["online, unspecified"] (p. 5 ✓) |
| n_arm | 2000 (p. 5 ✓) |
| arm_description | "Domain-tuned BERT model (ProWritingBERT) adapted using 1.2 million JD job descriptions." (p. 5 ✓) |
| arm_notes | null |
| ai_model | "ProWritingBERT" (p. 5 ✓) |
| ai_role | "ai_only" (p. 5 ✓) |
| is_agentic | false (p. 5 ✓) |
| ai_measure | "experimental_access" (p. 5 ✓) |

## The assembled record and its checks

2 task(s), 5 arm(s), 18 result row(s) (9 reference-arm rows, 18 marked main). Quotes found: 113/117.

### Result rows

| task | arm | vs | measure | subgroup | horizon | role | main | n | mean | sd | effect | se | p | source |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| T1 | C |  | Writing accuracy | Full sample | Post-test (16 weeks) | reference | ✓ | 118 | 58.4 | 7.5 |  |  |  | text |
| T1 | T1 | C | Writing accuracy | Full sample | Post-test (16 weeks) | main | ✓ | 126 | 72.2 | 6.1 | 1.23 |  | <0.001 | text |
| T1 | C |  | Usage of professional terms | Full sample | Post-test (16 weeks) | reference | ✓ | 118 | 5.3 |  |  |  |  | text |
| T1 | T1 | C | Usage of professional terms | Full sample | Post-test (16 weeks) | main | ✓ | 126 | 12.1 |  | 0.97 |  | 0.003 | text |
| T1 | C |  | Teacher correction efficiency | Full sample |  | reference | ✓ |  | 12.5 |  |  |  |  | text |
| T1 | T1 | C | Teacher correction efficiency | Full sample |  | main | ✓ |  | 4.0 |  | 68% |  |  | text |
| T1 | C |  | Adoption rate of teaching strategies | Full sample |  | reference | ✓ | 118 |  |  |  |  |  | text |
| T1 | T1 | C | Adoption rate of teaching strategies | Full sample |  | main | ✓ | 126 |  |  | 53% |  |  | text |
| T1 | C |  | Overall teaching efficiency | Full sample |  | reference | ✓ |  |  |  |  |  |  | text |
| T1 | T1 | C | Overall teaching efficiency | Full sample |  | main | ✓ |  |  |  | 41.8% |  |  | text |
| T1 | T2 |  | Self-efficacy | Full sample | Post-test (16 weeks) | reference | ✓ |  | 3.2 |  |  |  |  | text |
| T1 | T1 | T2 | Self-efficacy | Full sample | Post-test (16 weeks) | main | ✓ |  | 3.8 |  | +19.4% |  | <0.05 | text |
| T1 | T2 |  | Competency profile error rates | Technical trainees | Post-intervention | reference | ✓ |  | 78.0 |  |  |  |  | text |
| T1 | T1 | T2 | Competency profile error rates | Technical trainees | Post-intervention | main | ✓ |  | 22.0 |  |  |  |  | text |
| T1 | T2 |  | Competency profile error rates | Liberal arts trainees | Post-intervention | reference | ✓ |  | 30.0 |  |  |  |  | text |
| T1 | T1 | T2 | Competency profile error rates | Liberal arts trainees | Post-intervention | main | ✓ |  | 10.0 |  |  |  |  | text |
| T2 | T3 |  | Error correction accuracy | Full sample |  | reference | ✓ |  | 0.812 |  |  |  |  | text |
| T2 | T4 | T3 | Error correction accuracy | Full sample |  | main | ✓ |  | 0.926 |  |  |  | <0.001 | text |

### Checks: 9 failing, 15 warnings

- **fail** `tasks[0].task_embodiment` quote_not_found: quote not found in the PDF text (p. 4): "VocWriteBench platform providing intelligent feedback generation"
- **fail** `tasks[1].task_label` quote_not_found: quote not found in the PDF text (p. 5): "evaluating the error correction performance"
- **fail** `tasks[1].soc_major_group` quote_not_found: quote not found in the PDF text (p. 5): "evaluating the error correction performance of the domain-tuned ProWritingBERT model"
- **fail** `tasks[1].task_embodiment` quote_not_found: quote not found in the PDF text (p. 5): "evaluating the error correction performance of the domain-tuned ProWritingBERT model"
- **fail** `tasks[0].results[1].effect:effect_value` number_not_in_quote: effect_value = 1.23 does not appear in its quote
- **fail** `tasks[0].results[3].effect:effect_value` number_not_in_quote: effect_value = 0.97 does not appear in its quote
- **fail** `tasks[0].arms` several_baselines: more than one baseline arm
- **fail** `tasks[0].arms` n_arm_exceeds_sample: sum of n_arm 370 exceeds sample_size 244
- **fail** `tasks[1].arms` n_arm_exceeds_sample: sum of n_arm 4000 exceeds sample_size 244
- **warn** `tasks[0].results[0].stats:n` number_on_page_not_in_quote: n = 118 is on the cited page but not in the quote
- **warn** `tasks[0].results[1].stats:n` number_on_page_not_in_quote: n = 126 is on the cited page but not in the quote
- **warn** `tasks[0].results[1].effect:n_obs` number_on_page_not_in_quote: n_obs = 244 is on the cited page but not in the quote
- **warn** `tasks[0].results[2].stats:n` number_on_page_not_in_quote: n = 118 is on the cited page but not in the quote
- **warn** `tasks[0].results[3].stats:n` number_on_page_not_in_quote: n = 126 is on the cited page but not in the quote
- **warn** `tasks[0].results[3].effect:n_obs` number_on_page_not_in_quote: n_obs = 244 is on the cited page but not in the quote
- **warn** `tasks[0].results[3].effect:p_value` number_on_page_not_in_quote: p_value = 0.003 is on the cited page but not in the quote
- **warn** `tasks[0].results[7].effect:n_obs` number_on_page_not_in_quote: n_obs = 244 is on the cited page but not in the quote
- **info** `estimands[T1]` grid_gap: task T1: no estimand for T1 vs C on O_competency_errors
- **info** `estimands[T1]` grid_gap: task T1: no estimand for T1 vs C on O_self_efficacy
- **info** `estimands[T1]` grid_gap: task T1: no estimand for T1 vs T2 on O_term_usage
- **info** `estimands[T1]` grid_gap: task T1: no estimand for T1 vs T2 on O_adoption
- **info** `estimands[T1]` grid_gap: task T1: no estimand for T1 vs T2 on O_overall_efficiency
- **info** `estimands[T1]` grid_gap: task T1: no estimand for T1 vs T2 on O_accuracy
- **info** `estimands[T1]` grid_gap: task T1: no estimand for T1 vs T2 on O_teacher_efficiency
