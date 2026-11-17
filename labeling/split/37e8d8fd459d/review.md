# Split extraction, a trial — AI- and Big Data-Driven Innovation in Vocational Education: A Case Study of “Belt and Road” Language Service Talent Development” (37e8d8fd459d)

Four passes run 2026-11-17 07:36 with gemini-3.1-pro-preview, prompt version 810861b1ac+afbb8492d2; 61,805 input and 51,390 output tokens, about $0.74. ✓ = the quote was found on its page (✗ not found). The abstract was withheld.

## a. What the paper estimates

### Tasks

| id | name | description | sample | quote |
|---|---|---|---|---|
| T1 | Pilot Experiment of Data-AI-Industry Framework | A quasi-experimental study comparing the Data-Driven – AI-Enabled – Industry-Education Integration framework against a traditional curriculum over one academic year. | 240 second-year students majoring in translation and language services | p. 8 ✓ “A quasi-experimental design was implemented in three pilot vocational institutions, involving 240 second-year students majoring in translation and language services.” |
| T2 | Kazakhstan Language Service Workshop | An international extension of the framework training local professionals for Belt and Road enterprises. | Over 100 local professionals in Kazakhstan | p. 13 ✓ “a Language Service Workshop in Kazakhstan was co-developed by Chinese and local instructors. This program has already trained over 100 local professionals...” |
| T3 | Instructors grading translations | Instructors using the automated scoring module to grade student translations. | Instructors | p. 12 ✓ “By identifying common lexical and syntactic errors, the system substantially reduced instructors’ grading workload, accelerating the feedback cycle...” |

### Arms

| id | tasks | reference | control type | label | got | sample | n | n printed in | quote |
|---|---|---|---|---|---|---|---|---|---|
| C | T1 | yes | no_ai_concurrent | Control group | Traditional curriculum emphasizing general language proficiency and limited technology integration | Second-year students majoring in translation and language services | 120 | p. 8 ✓ “and a control group (n = 120), which followed the traditional curriculum...” | p. 8 ✓ “and a control group (n = 120), which followed the traditional curriculum emphasizing general language proficiency and limited technology integration.” |
| T1 | T1 |  |  | Experimental group | Instruction under the Data-AI-Industry framework, including YiShenTong Platform and terminology database | Second-year students majoring in translation and language services | 120 | p. 8 ✓ “Participants were randomly assigned into two groups: an experimental group (n = 120)...” | p. 8 ✓ “Participants were randomly assigned into two groups: an experimental group (n = 120), which received instruction under the proposed Data–AI–Industry framework...” |
| C2 | T1 | yes | external_norm | National average | National average for CATTI exams | National exam takers |  |  | p. 12 ✓ “Within the experimental group, the pass rate for CATTI and equivalent vocational qualification exams reached 68%, compared to a national average of 42% (see Fig. 2).” |
| C3 | T1 | yes | no_ai_prior | Experimental group before VR training | Before VR-based training | Students in the experimental group |  |  | p. 12 ✓ “After approximately 20 hours of VR-based training, students exhibited a 50% improvement in on-the-spot problem-solving ability...” |
| T2 | T1 |  |  | Experimental group after VR training | 20 hours of VR-based simulation training | Students in the experimental group |  |  | p. 12 ✓ “After approximately 20 hours of VR-based training, students exhibited a 50% improvement in on-the-spot problem-solving ability...” |
| C4 | T2 | yes | no_ai_concurrent | Non-participants | Did not participate in the workshop | Local professionals in Kazakhstan |  |  | p. 13 ✓ “participants showing markedly higher employment rates and workplace adaptability in Chinese enterprises compared with non-participants.” |
| T3 | T2 |  |  | Workshop participants | Participated in the Language Service Workshop | Local professionals in Kazakhstan | 100 | p. 13 ✓ “This program has already trained over 100 local professionals...” | p. 13 ✓ “This program has already trained over 100 local professionals, with participants showing markedly higher employment rates and workplace adaptability...” |
| C5 | T3 | yes | no_ai_concurrent | Manual grading | Grading without automated scoring | Instructors |  |  | p. 12 ✓ “By identifying common lexical and syntactic errors, the system substantially reduced instructors’ grading workload...” |
| T4 | T3 |  |  | Automated scoring | Grading with BERT-based automated scoring module | Instructors |  |  | p. 12 ✓ “By identifying common lexical and syntactic errors, the system substantially reduced instructors’ grading workload...” |

### Outcomes

| id | measure | unit | better | class | kind | finding type | measured on | how measured | quote |
|---|---|---|---|---|---|---|---|---|---|
| O1 | Translation speed | words per hour | up | performance | throughput | productivity_time | worker | CAT tool log files | p. 11 ✓ “After one semester, students in the experimental group recorded a 40% average increase in translation speed (measured in words per hour) and a 25% improvement in expert-rated translation quality, compared with the control group (p < 0.01).” |
| O2 | Translation quality |  | up | performance | rating | productivity_quality | output | Expert-rated based on EMT 2024 competence descriptors | p. 11 ✓ “After one semester, students in the experimental group recorded a 40% average increase in translation speed (measured in words per hour) and a 25% improvement in expert-rated translation quality, compared with the control group (p < 0.01).” |
| O3 | Task efficiency |  | up | performance | throughput | productivity_time | worker | Enterprise feedback and operational data | p. 11 ✓ “students who regularly used the terminology database demonstrated 35% higher task efficiency and greater workplace competence compared with peers who lacked access to these tools.” |
| O4 | Workplace competence |  | up | performance | rating | productivity_quality | worker | Enterprise feedback | p. 11 ✓ “students who regularly used the terminology database demonstrated 35% higher task efficiency and greater workplace competence compared with peers who lacked access to these tools.” |
| O5 | Pass rate for CATTI and equivalent vocational qualification exams | % | up | performance | pass_rate | productivity_quality | worker | Certification exam results | p. 12 ✓ “Within the experimental group, the pass rate for CATTI and equivalent vocational qualification exams reached 68%, compared to a national average of 42% (see Fig. 2).” |
| O6 | On-the-spot problem-solving ability |  | up | performance | rating | productivity_quality | worker | Assessed during/after VR simulations | p. 12 ✓ “After approximately 20 hours of VR-based training, students exhibited a 50% improvement in on-the-spot problem-solving ability and a 38% increase in specialized terminology accuracy.” |
| O7 | Specialized terminology accuracy |  | up | performance | pass_rate | productivity_quality | worker | Accuracy measurement in VR tasks | p. 12 ✓ “After approximately 20 hours of VR-based training, students exhibited a 50% improvement in on-the-spot problem-solving ability and a 38% increase in specialized terminology accuracy.” |
| O8 | Confidence in handling unexpected communicative challenges |  | up | subjective |  | secondary_outcome | worker | Self-reported | p. 12 ✓ “Beyond statistical gains, learners reported heightened confidence in handling unexpected communicative challenges...” |
| O9 | Employment rate | % | up | labour_market |  | employment_hiring | worker | Graduate tracking | p. 13 ✓ “Employment rates among pilot graduates reached 98%, and average starting salaries were approximately 30% higher than those of graduates from traditional programs.” |
| O10 | Starting salary |  | up | labour_market |  | wages_earnings | worker | Graduate tracking | p. 13 ✓ “Employment rates among pilot graduates reached 98%, and average starting salaries were approximately 30% higher than those of graduates from traditional programs.” |
| O11 | Employment rate |  | up | labour_market |  | employment_hiring | worker | Observation and tracking | p. 13 ✓ “participants showing markedly higher employment rates and workplace adaptability in Chinese enterprises compared with non-participants.” |
| O12 | Workplace adaptability |  | up | performance | rating | productivity_quality | worker | Observation and feedback | p. 13 ✓ “participants showing markedly higher employment rates and workplace adaptability in Chinese enterprises compared with non-participants.” |
| O13 | Soft skills (teamwork, intercultural communication, client-oriented service awareness) |  | up | performance | rating | productivity_quality | worker | Enterprise report and feedback | p. 13 ✓ “enterprise partners reported that graduates trained under this model demonstrated not only technical proficiency but also stronger soft skills such as teamwork, intercultural communication, and client-oriented service awareness.” |
| O14 | Instructors' grading workload |  | down | performance | duration | productivity_time | worker | Unspecified observation | p. 12 ✓ “By identifying common lexical and syntactic errors, the system substantially reduced instructors’ grading workload, accelerating the feedback cycle...” |

### Estimands

| id | task | arm vs ref | outcome | subgroup | horizon | contrast | estimand type | exhibits | statement | quote |
|---|---|---|---|---|---|---|---|---|---|---|
| E1 | T1 | T1 vs C | O1 | full sample | After one semester | ai_vs_no_ai |  | Figure 1 | In Pilot Experiment of Data-AI-Industry Framework, Experimental group versus Control group on Translation speed, at After one semester | p. 11 ✓ “After one semester, students in the experimental group recorded a 40% average increase in translation speed (measured in words per hour) and a 25% improvement in expert-rated translation quality, compared with the control group (p < 0.01).” |
| E2 | T1 | T1 vs C | O2 | full sample | After one semester | ai_vs_no_ai |  | Figure 1 | In Pilot Experiment of Data-AI-Industry Framework, Experimental group versus Control group on Translation quality, at After one semester | p. 11 ✓ “After one semester, students in the experimental group recorded a 40% average increase in translation speed (measured in words per hour) and a 25% improvement in expert-rated translation quality, compared with the control group (p < 0.01).” |
| E3 | T1 | T1 vs C | O3 | full sample |  | ai_vs_no_ai |  | Figure 1 | In Pilot Experiment of Data-AI-Industry Framework, Experimental group versus Control group on Task efficiency | p. 11 ✓ “students who regularly used the terminology database demonstrated 35% higher task efficiency and greater workplace competence compared with peers who lacked access to these tools.” |
| E4 | T1 | T1 vs C | O4 | full sample |  | ai_vs_no_ai |  | Figure 1 | In Pilot Experiment of Data-AI-Industry Framework, Experimental group versus Control group on Workplace competence | p. 11 ✓ “students who regularly used the terminology database demonstrated 35% higher task efficiency and greater workplace competence compared with peers who lacked access to these tools.” |
| E5 | T1 | T1 vs C2 | O5 | full sample |  | vs_benchmark |  | Figure 2 | In Pilot Experiment of Data-AI-Industry Framework, Experimental group versus National average on Pass rate for CATTI and equivalent vocational qualification exams | p. 12 ✓ “Within the experimental group, the pass rate for CATTI and equivalent vocational qualification exams reached 68%, compared to a national average of 42% (see Fig. 2).” |
| E6 | T1 | T2 vs C3 | O6 | full sample | After approximately 20 hours of VR-based training | pre_vs_post |  |  | In Pilot Experiment of Data-AI-Industry Framework, Experimental group after VR training versus Experimental group before VR training on On-the-spot problem-solving ability, at After approximately 20 hours of VR-based training | p. 12 ✓ “After approximately 20 hours of VR-based training, students exhibited a 50% improvement in on-the-spot problem-solving ability and a 38% increase in specialized terminology accuracy.” |
| E7 | T1 | T2 vs C3 | O7 | full sample | After approximately 20 hours of VR-based training | pre_vs_post |  |  | In Pilot Experiment of Data-AI-Industry Framework, Experimental group after VR training versus Experimental group before VR training on Specialized terminology accuracy, at After approximately 20 hours of VR-based training | p. 12 ✓ “After approximately 20 hours of VR-based training, students exhibited a 50% improvement in on-the-spot problem-solving ability and a 38% increase in specialized terminology accuracy.” |
| E8 | T1 | T2 vs C3 | O8 | full sample | After approximately 20 hours of VR-based training | pre_vs_post |  |  | In Pilot Experiment of Data-AI-Industry Framework, Experimental group after VR training versus Experimental group before VR training on Confidence in handling unexpected communicative challenges, at After approximately 20 hours of VR-based training | p. 12 ✓ “Beyond statistical gains, learners reported heightened confidence in handling unexpected communicative challenges...” |
| E9 | T1 | T1 vs C | O9 | full sample |  | ai_vs_no_ai |  | Figure 3 | In Pilot Experiment of Data-AI-Industry Framework, Experimental group versus Control group on Employment rate | p. 13 ✓ “Employment rates among pilot graduates reached 98%, and average starting salaries were approximately 30% higher than those of graduates from traditional programs.” |
| E10 | T1 | T1 vs C | O10 | full sample |  | ai_vs_no_ai |  | Figure 3 | In Pilot Experiment of Data-AI-Industry Framework, Experimental group versus Control group on Starting salary | p. 13 ✓ “Employment rates among pilot graduates reached 98%, and average starting salaries were approximately 30% higher than those of graduates from traditional programs.” |
| E11 | T2 | T3 vs C4 | O11 | full sample |  | ai_vs_no_ai |  |  | In Kazakhstan Language Service Workshop, Workshop participants versus Non-participants on Employment rate | p. 13 ✓ “participants showing markedly higher employment rates and workplace adaptability in Chinese enterprises compared with non-participants.” |
| E12 | T2 | T3 vs C4 | O12 | full sample |  | ai_vs_no_ai |  |  | In Kazakhstan Language Service Workshop, Workshop participants versus Non-participants on Workplace adaptability | p. 13 ✓ “participants showing markedly higher employment rates and workplace adaptability in Chinese enterprises compared with non-participants.” |
| E13 | T1 | T1 vs C | O13 | full sample |  | ai_vs_no_ai |  |  | In Pilot Experiment of Data-AI-Industry Framework, Experimental group versus Control group on Soft skills (teamwork, intercultural communication, client-oriented service awareness) | p. 13 ✓ “enterprise partners reported that graduates trained under this model demonstrated not only technical proficiency but also stronger soft skills such as teamwork, intercultural communication, and client-oriented service awareness.” |
| E14 | T3 | T4 vs C5 | O14 | full sample |  | ai_vs_no_ai |  |  | In Instructors grading translations, Automated scoring versus Manual grading on Instructors' grading workload | p. 12 ✓ “By identifying common lexical and syntactic errors, the system substantially reduced instructors’ grading workload, accelerating the feedback cycle...” |

## b. The exhibits as printed

### Table 1 (p. 11) — Learner Types and Corresponding Teaching Strategies

Cells found on the page: 0/0 (empty).

| LearnerType | Characteristics | Customized Strategy |
|---|---|---|
| Cautious | Operates systematically but with lowe ciency | Enhanced AI tool training + immediatefeedback |
| Exploratory | Highly creative but lacks system | Structured tasks + process monitoring |
| Dependent | Passive learning | Scenario simulation + collaborative tasks |
| Rough | Fast but error-prone | Quality control + terminology consistencytraining |

### Figure 1 (p. 19) — Comparison of Precision Teaching Effects Using Data-Driven Approaches

The figure contains no printed numbers.

### Figure 2 (p. 20) — CATTI Pass Rate Comparison

The figure contains no printed numbers.

### Figure 3 (p. 20) — Key Data Visualization of Industry–Education Integration Outcomes

The figure contains no printed numbers.

### Numbers stated in the text

- p. 4 ✓ “Surveys indicate that over 45% of enterprises engaged in BRI projects face communication barriers due to a lack of LCTL translators and localization professionals (Wang, Zhang & Xue, 2023).” — Percentage of enterprises facing communication barriers
- p. 7 ✓ “(4) Terminology and Knowledge Management Systems – An industry-standard terminology database with 300,000 entries was co-developed with enterprises and embedded into both classroom practice and professional translation systems, enabling seamless knowledge transfer between academia and industry.” — Size of the terminology database
- p. 8 ✓ “A quasi-experimental design was implemented in three pilot vocational institutions, involving 240 second-year students majoring in translation and language services.” — Total sample size of the experimental design
- p. 8 ✓ “Participants were randomly assigned into two groups: an experimental group (n = 120), which received instruction under the proposed Data–AI–Industry framework, and a control group (n = 120), which followed the traditional curriculum emphasizing general language pro ciency and limited technology integration.” — Sample size of experimental and control groups
- p. 9 ✓ “Over 6,000 operation logs, 3,200 post-editing traces, and 4,000 test records were collected and analyzed using a range of statistical methods.” — Number of operation logs, traces, and test records analyzed
- p. 9 ✓ “To complement the quantitative  ndings, qualitative methods were employed, including semi-structured interviews with 10 industry experts from translation companies, government agencies, and multinational enterprises; focus groups involving 8 student groups of 6–8 participants each to explore their perceptions of AI-enabled learning, challenges, and motivation; and a three-round Delphi method conducted with 12 academic and industry specialists to re ne the competence model and establish consensus on evaluation criteria.” — Sample sizes for qualitative data collection
- p. 9 ✓ “To illustrate practical applications, two representative case studies were documented: a domestic pilot program involving the implementation of the "YiShenTong" platform at Sichuan Vocational College of Foreign Languages, which focused on AI-enabled CAT training and VR-based interpreting practice; and an international language service workshop jointly established in Kazakhstan, where Chinese instructors collaborated with local universities to train over 100 professionals for Belt and Road enterprises.” — Number of professionals trained in the Kazakhstan workshop
- p. 10 ✓ “This warehouse integrated parallel corpora across 12 languages and 8 professional domains, accumulating over  ve million high-quality sentence pairs.” — Volume of sentence pairs in the data warehouse
- p. 10 ✓ “Supplementary datasets included more than 6,000 student operation logs and thousands of platform-based test records generated through computer-assisted translation (CAT) tools.” — Size of supplementary datasets collected
- p. 11 ✓ “After one semester, students in the experimental group recorded a 40% average increase in translation speed (measured in words per hour) and a 25% improvement in expert-rated translation quality, compared with the control group (p < 0.01).” — Improvement in translation speed and quality
- p. 11 ✓ “Collaborating with multiple enterprises, the research team developed a domain-speci c terminology repository containing 300,000 entries.” — Size of the terminology repository
- p. 11 ✓ “Enterprise feedback con rmed the practical value of this initiative: students who regularly used the terminology database demonstrated 35% higher task e ciency and greater workplace competence compared with peers who lacked access to these tools.” — Increase in task efficiency for students using the database
- p. 12 ✓ “Within the experimental group, the pass rate for CATTI and equivalent vocational quali cation exams reached 68%, compared to a national average of 42% (see Fig. 2).” — Pass rate for qualification exams
- p. 12 ✓ “This 26-percentage-point gap provides compelling evidence that AI-enabled platforms can signi cantly narrow the distance between classroom instruction and professional certi cation standards.” — Difference in certification pass rate
- p. 12 ✓ “After approximately 20 hours of VR-based training, students exhibited a 50% improvement in on-the-spot problem-solving abilityand a 38% increase in specialized terminology accuracy.” — Improvements from VR-based training
- p. 13 ✓ “Employment rates among pilot graduates reached 98%, and average starting salaries were approximately 30% higher than those of graduates from traditional programs.” — Employment rate and salary increase for pilot graduates
- p. 13 ✓ “This program has already trained over 100 local professionals, with participants showing markedly higher employment rates and workplace adaptability in Chinese enterprises compared with non-participants.” — Number of professionals trained in the language service workshop
- p. 14 ✓ “The “1 + 2 + 3” phased model co-developed with enterprises not only raised employment rates to 98% but also improved graduates’ initial salaries by 30% compared to traditional programs.” — Employment outcomes for the phased model

## c. The estimates mapped to the estimands

### E1 — In Pilot Experiment of Data-AI-Industry Framework, Experimental group versus Control group on Translation speed, at After one semester

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E1_1 | main | text | Comparison of experimental and control groups |  |  |  |  |  |  |  | 40% | 40 | percent_change | percent |  |  |  | <0.01 |  |  | p. 11 ✓ “After one semester, students in the experimental group recorded a 40% average increase in translation speed (measured in words per hour) and a 25% improvement in expert-rated translation quality, compared with the control group (p < 0.01).” |  |

*Why E1_1 is the main estimate:* The only estimate reported in the text for this estimand.

### E2 — In Pilot Experiment of Data-AI-Industry Framework, Experimental group versus Control group on Translation quality, at After one semester

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E2_1 | main | text | Comparison of experimental and control groups |  |  |  |  |  |  |  | 25% | 25 | percent_change | percent |  |  |  | <0.01 |  |  | p. 11 ✓ “After one semester, students in the experimental group recorded a 40% average increase in translation speed (measured in words per hour) and a 25% improvement in expert-rated translation quality, compared with the control group (p < 0.01).” |  |

*Why E2_1 is the main estimate:* The only estimate reported in the text for this estimand.

### E3 — In Pilot Experiment of Data-AI-Industry Framework, Experimental group versus Control group on Task efficiency

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E3_1 | main | text | Comparison of students using the terminology database versus peers lacking access |  |  |  |  |  |  |  | 35% | 35 | percent_change | percent |  |  |  |  |  |  | p. 11 ✓ “Enterprise feedback con rmed the practical value of this initiative: students who regularly used the terminology database demonstrated 35% higher task e ciency and greater workplace competence compared with peers who lacked access to these tools.” |  |

*Why E3_1 is the main estimate:* The only estimate reported in the text for this estimand.

### E4 — In Pilot Experiment of Data-AI-Industry Framework, Experimental group versus Control group on Workplace competence

*No estimate mapped.*

### E5 — In Pilot Experiment of Data-AI-Industry Framework, Experimental group versus National average on Pass rate for CATTI and equivalent vocational qualification exams

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E5_1 | main | text | Comparison of experimental group against national average |  | 42 |  |  | 68 |  |  | 26 | 26 | mean_difference | percentage points |  |  |  |  |  |  | p. 12 ✓ “Within the experimental group, the pass rate for CATTI and equivalent vocational quali cation exams reached 68%, compared to a national average of 42% (see Fig. 2). This 26-percentage-point gap provides compelling evidence that AI-enabled platforms can signi cantly narrow the distance between classroom instruction and professional certi cation standards.” |  |

*Why E5_1 is the main estimate:* The only estimate reported in the text for this estimand.

### E6 — In Pilot Experiment of Data-AI-Industry Framework, Experimental group after VR training versus Experimental group before VR training on On-the-spot problem-solving ability, at After approximately 20 hours of VR-based training

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E6_1 | main | text | Pre-post comparison after VR-based training |  |  |  |  |  |  |  | 50% | 50 | percent_change | percent |  |  |  |  |  |  | p. 12 ✓ “After approximately 20 hours of VR-based training, students exhibited a 50% improvement in on-the-spot problem-solving abilityand a 38% increase in specialized terminology accuracy.” |  |

*Why E6_1 is the main estimate:* The only estimate reported in the text for this estimand.

### E7 — In Pilot Experiment of Data-AI-Industry Framework, Experimental group after VR training versus Experimental group before VR training on Specialized terminology accuracy, at After approximately 20 hours of VR-based training

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E7_1 | main | text | Pre-post comparison after VR-based training |  |  |  |  |  |  |  | 38% | 38 | percent_change | percent |  |  |  |  |  |  | p. 12 ✓ “After approximately 20 hours of VR-based training, students exhibited a 50% improvement in on-the-spot problem-solving abilityand a 38% increase in specialized terminology accuracy.” |  |

*Why E7_1 is the main estimate:* The only estimate reported in the text for this estimand.

### E8 — In Pilot Experiment of Data-AI-Industry Framework, Experimental group after VR training versus Experimental group before VR training on Confidence in handling unexpected communicative challenges, at After approximately 20 hours of VR-based training

*No estimate mapped.*

### E9 — In Pilot Experiment of Data-AI-Industry Framework, Experimental group versus Control group on Employment rate

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E9_1 | main | text | Comparison of experimental and control groups |  |  |  |  | 98 |  |  |  |  |  |  |  |  |  |  |  |  | p. 13 ✓ “Employment rates among pilot graduates reached 98%, and average starting salaries were approximately 30% higher than those of graduates from traditional programs.” |  |

*Why E9_1 is the main estimate:* The only estimate reported in the text for this estimand.

### E10 — In Pilot Experiment of Data-AI-Industry Framework, Experimental group versus Control group on Starting salary

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E10_1 | main | text | Comparison of experimental and control groups |  |  |  |  |  |  |  | 30% | 30 | percent_change | percent |  |  |  |  |  |  | p. 13 ✓ “Employment rates among pilot graduates reached 98%, and average starting salaries were approximately 30% higher than those of graduates from traditional programs.” |  |

*Why E10_1 is the main estimate:* The only estimate reported in the text for this estimand.

### E11 — In Kazakhstan Language Service Workshop, Workshop participants versus Non-participants on Employment rate

*No estimate mapped.*

### E12 — In Kazakhstan Language Service Workshop, Workshop participants versus Non-participants on Workplace adaptability

*No estimate mapped.*

### E13 — In Pilot Experiment of Data-AI-Industry Framework, Experimental group versus Control group on Soft skills (teamwork, intercultural communication, client-oriented service awareness)

*No estimate mapped.*

### E14 — In Instructors grading translations, Automated scoring versus Manual grading on Instructors' grading workload

*No estimate mapped.*

### Estimands without a number

- E4: The text states an improvement in workplace competence but reports no numerical value.
- E8: The text states heightened confidence but reports no numerical value.
- E11: The text states markedly higher employment rates but reports no numerical value.
- E12: The text states markedly higher workplace adaptability but reports no numerical value.
- E13: The text states stronger soft skills but reports no numerical value.
- E14: The text states a substantial reduction in grading workload but reports no numerical value.

## d. Study, task and arm variables

| field | value |
|---|---|
| scale | "micro" (p. 8 ✓) |
| research_design | "other" [proposed: quasi-experiment] (p. 8 ✓) |
| identification_strategy | "random_assignment" (p. 8 ✓) |
| experimental_design | "across_person" (p. 8 ✓) |
| unit_of_analysis | "individual" (p. 8 ✓) |
| data_source | ["experimental_data"] (p. 9 ✓) |
| period_start_year | null |
| period_start_month | null |
| period_end_year | null |
| period_end_month | null |
| sample_size | 240 (p. 8 ✓) |
| preregistered | "not_stated" |
| incentivized | "not_stated" |
| focus_topic | "other" [proposed: vocational education] (p. 3 ✓) |
| focus_topic_secondary | ["productivity"] (p. 11 ✓) |
| focus_dimension | ["supply"] (p. 3 ✓) |
| study_notes | "The paper presents a quasi-experimental design assigning students to an AI-enabled curriculum vs a traditional one." |

### Task T1

| field | value |
|---|---|
| task_id | "T1" |
| task_name | "Translation of texts in a pilot vocational program" |
| task_label | "translation" (p. 11 ✓) |
| soc_major_group | "27" (p. 8 ✓) |
| task_structure | "open_ended" (p. 8 ✓) |
| task_embodiment | "remote" (p. 10 ✓) |
| task_notes | "Quasi-experiment comparing a new AI-enabled translation curriculum with a traditional one." |

**Arm C**

| field | value |
|---|---|
| arm_id | "C" |
| arm_label | "Control group" |
| is_baseline | true |
| control_type | "no_ai_concurrent" (p. 8 ✓) |
| sample_population | "second-year students majoring in translation and language services" (p. 8 ✓) |
| sample_population_type | "students" (p. 8 ✓) |
| sample_expertise | "intermediate" (p. 8 ✓) |
| sample_representativeness | "non_representative_sample" (p. 8 ✓) |
| countries | ["China"] (p. 8 ✓) |
| n_arm | 120 (p. 8 ✓) |
| arm_description | "Traditional curriculum emphasizing general language proficiency and limited technology integration" (p. 8 ✓) |
| arm_notes | null |
| ai_model | null |
| ai_role | "none" (p. 8 ✓) |
| is_agentic | null |
| ai_measure | null |

**Arm T1**

| field | value |
|---|---|
| arm_id | "T1" |
| arm_label | "Experimental group" |
| is_baseline | false |
| control_type | null (p. 8 ✓) |
| sample_population | "second-year students majoring in translation and language services" (p. 8 ✓) |
| sample_population_type | "students" (p. 8 ✓) |
| sample_expertise | "intermediate" (p. 8 ✓) |
| sample_representativeness | "non_representative_sample" (p. 8 ✓) |
| countries | ["China"] (p. 8 ✓) |
| n_arm | 120 (p. 8 ✓) |
| arm_description | "Instruction under the Data-AI-Industry framework, including YiShenTong Platform and terminology database" (p. 8 ✓) |
| arm_notes | null |
| ai_model | "YiShenTong Platform" (p. 12 ✓) |
| ai_role | "open_ended_assistance" (p. 12 ✓) |
| is_agentic | false (p. 12 ✓) |
| ai_measure | "experimental_access" (p. 8 ✓) |

**Arm C2**

| field | value |
|---|---|
| arm_id | "C2" |
| arm_label | "National average" |
| is_baseline | true |
| control_type | "external_norm" (p. 12 ✓) |
| sample_population | "national average" (p. 12 ✓) |
| sample_population_type | "general_population" (p. 12 ✓) |
| sample_expertise | "mixed" (p. 12 ✓) |
| sample_representativeness | "population_wide" (p. 12 ✓) |
| countries | ["China"] (p. 12 ✓) |
| n_arm | null (p. 12 ✓) |
| arm_description | "National average for CATTI exams" (p. 12 ✓) |
| arm_notes | null |
| ai_model | null |
| ai_role | "none" (p. 12 ✓) |
| is_agentic | null |
| ai_measure | null |

**Arm C3**

| field | value |
|---|---|
| arm_id | "C3" |
| arm_label | "Experimental group before VR training" |
| is_baseline | true |
| control_type | "no_ai_prior" (p. 12 ✓) |
| sample_population | "students" (p. 12 ✓) |
| sample_population_type | "students" (p. 12 ✓) |
| sample_expertise | "intermediate" (p. 12 ✓) |
| sample_representativeness | "non_representative_sample" (p. 12 ✓) |
| countries | ["China"] (p. 12 ✓) |
| n_arm | null (p. 12 ✓) |
| arm_description | "Before VR-based training" (p. 12 ✓) |
| arm_notes | null |
| ai_model | null |
| ai_role | "none" (p. 12 ✓) |
| is_agentic | null |
| ai_measure | null |

**Arm T2**

| field | value |
|---|---|
| arm_id | "T2" |
| arm_label | "Experimental group after VR training" |
| is_baseline | false |
| control_type | null (p. 12 ✓) |
| sample_population | "students" (p. 12 ✓) |
| sample_population_type | "students" (p. 12 ✓) |
| sample_expertise | "intermediate" (p. 12 ✓) |
| sample_representativeness | "non_representative_sample" (p. 12 ✓) |
| countries | ["China"] (p. 12 ✓) |
| n_arm | null (p. 12 ✓) |
| arm_description | "20 hours of VR-based simulation training" (p. 12 ✓) |
| arm_notes | null |
| ai_model | "VR-based simulation training system using Unity3D" (p. 12 ✓) |
| ai_role | "open_ended_assistance" (p. 7 ✓) |
| is_agentic | false (p. 12 ✓) |
| ai_measure | "experimental_access" (p. 12 ✓) |

### Task T2

| field | value |
|---|---|
| task_id | "T2" |
| task_name | "Kazakhstan Language Service Workshop" |
| task_label | "translation" (p. 9 ✓) |
| soc_major_group | "27" (p. 9 ✓) |
| task_structure | "open_ended" (p. 13 ✓) |
| task_embodiment | "co_present" (p. 13 ✓) |
| task_notes | "Training workshop in Kazakhstan." |

**Arm C4**

| field | value |
|---|---|
| arm_id | "C4" |
| arm_label | "Non-participants" |
| is_baseline | true |
| control_type | "no_ai_concurrent" (p. 13 ✓) |
| sample_population | "non-participants" (p. 13 ✓) |
| sample_population_type | "professionals_in_domain" (p. 13 ✓) |
| sample_expertise | "expert" (p. 13 ✓) |
| sample_representativeness | "non_representative_sample" (p. 13 ✓) |
| countries | ["Kazakhstan"] (p. 13 ✓) |
| n_arm | null (p. 13 ✓) |
| arm_description | "Did not participate in the workshop" (p. 13 ✓) |
| arm_notes | null |
| ai_model | null |
| ai_role | "none" (p. 13 ✓) |
| is_agentic | null |
| ai_measure | null |

**Arm T3**

| field | value |
|---|---|
| arm_id | "T3" |
| arm_label | "Workshop participants" |
| is_baseline | false |
| control_type | null (p. 13 ✓) |
| sample_population | "local professionals" (p. 13 ✓) |
| sample_population_type | "professionals_in_domain" (p. 13 ✓) |
| sample_expertise | "expert" (p. 13 ✓) |
| sample_representativeness | "non_representative_sample" (p. 13 ✓) |
| countries | ["Kazakhstan"] (p. 13 ✓) |
| n_arm | 100 (p. 13 ✓) |
| arm_description | "Participated in the Language Service Workshop" (p. 13 ✓) |
| arm_notes | null |
| ai_model | "Data-AI-Industry framework" (p. 13 ✓) |
| ai_role | "open_ended_assistance" (p. 13 ✓) |
| is_agentic | false (p. 13 ✓) |
| ai_measure | "experimental_access" (p. 13 ✓) |

### Task T3

| field | value |
|---|---|
| task_id | "T3" |
| task_name | "Grading translations using automated scoring" |
| task_label | "evaluation_selection" (p. 12 ✓) |
| soc_major_group | "25" (p. 12 ✓) |
| task_structure | "open_ended" (p. 12 ✓) |
| task_embodiment | "remote" (p. 12 ✓) |
| task_notes | "Use of automated system to evaluate work by instructors." |

**Arm C5**

| field | value |
|---|---|
| arm_id | "C5" |
| arm_label | "Manual grading" |
| is_baseline | true |
| control_type | "no_ai_concurrent" (p. 12 ✓) |
| sample_population | "instructors" (p. 12 ✓) |
| sample_population_type | "professionals_in_domain" (p. 12 ✓) |
| sample_expertise | "expert" (p. 12 ✓) |
| sample_representativeness | "non_representative_sample" (p. 12 ✓) |
| countries | ["China"] (p. 12 ✓) |
| n_arm | null (p. 12 ✓) |
| arm_description | "Grading without automated scoring" (p. 12 ✓) |
| arm_notes | null |
| ai_model | null |
| ai_role | "none" (p. 12 ✓) |
| is_agentic | null |
| ai_measure | null |

**Arm T4**

| field | value |
|---|---|
| arm_id | "T4" |
| arm_label | "Automated scoring" |
| is_baseline | false |
| control_type | null (p. 12 ✓) |
| sample_population | "instructors" (p. 12 ✓) |
| sample_population_type | "professionals_in_domain" (p. 12 ✓) |
| sample_expertise | "expert" (p. 12 ✓) |
| sample_representativeness | "non_representative_sample" (p. 12 ✓) |
| countries | ["China"] (p. 12 ✓) |
| n_arm | null (p. 12 ✓) |
| arm_description | "Grading with BERT-based automated scoring module" (p. 12 ✓) |
| arm_notes | null |
| ai_model | "BERT-based automated scoring module" (p. 12 ✓) |
| ai_role | "ai_advice" (p. 12 ✓) |
| is_agentic | false (p. 12 ✓) |
| ai_measure | "experimental_access" (p. 12 ✓) |

## The assembled record and its checks

3 task(s), 9 arm(s), 16 result row(s) (8 reference-arm rows, 16 marked main). Quotes found: 151/151.

### Result rows

| task | arm | vs | measure | subgroup | horizon | role | main | n | mean | sd | effect | se | p | source |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| T1 | C |  | Translation speed | full sample | After one semester | reference | ✓ |  |  |  |  |  |  | text |
| T1 | T1 | C | Translation speed | full sample | After one semester | main | ✓ |  |  |  | 40% |  | <0.01 | text |
| T1 | C |  | Translation quality | full sample | After one semester | reference | ✓ |  |  |  |  |  |  | text |
| T1 | T1 | C | Translation quality | full sample | After one semester | main | ✓ |  |  |  | 25% |  | <0.01 | text |
| T1 | C |  | Task efficiency | full sample |  | reference | ✓ |  |  |  |  |  |  | text |
| T1 | T1 | C | Task efficiency | full sample |  | main | ✓ |  |  |  | 35% |  |  | text |
| T1 | C2 |  | Pass rate for CATTI and equivalent vocational qualification exams | full sample |  | reference | ✓ |  | 42 |  |  |  |  | text |
| T1 | T1 | C2 | Pass rate for CATTI and equivalent vocational qualification exams | full sample |  | main | ✓ |  | 68 |  | 26 |  |  | text |
| T1 | C3 |  | On-the-spot problem-solving ability | full sample | After approximately 20 hours of VR-based training | reference | ✓ |  |  |  |  |  |  | text |
| T1 | T2 | C3 | On-the-spot problem-solving ability | full sample | After approximately 20 hours of VR-based training | main | ✓ |  |  |  | 50% |  |  | text |
| T1 | C3 |  | Specialized terminology accuracy | full sample | After approximately 20 hours of VR-based training | reference | ✓ |  |  |  |  |  |  | text |
| T1 | T2 | C3 | Specialized terminology accuracy | full sample | After approximately 20 hours of VR-based training | main | ✓ |  |  |  | 38% |  |  | text |
| T1 | C |  | Employment rate | full sample |  | reference | ✓ |  |  |  |  |  |  | text |
| T1 | T1 | C | Employment rate | full sample |  | main | ✓ |  | 98 |  |  |  |  | text |
| T1 | C |  | Starting salary | full sample |  | reference | ✓ |  |  |  |  |  |  | text |
| T1 | T1 | C | Starting salary | full sample |  | main | ✓ |  |  |  | 30% |  |  | text |

### Checks: 0 failing, 55 warnings

- **info** `estimands[T1]` grid_gap: task T1: no estimand for T1 vs C on O7
- **info** `estimands[T1]` grid_gap: task T1: no estimand for T1 vs C on O6
- **info** `estimands[T1]` grid_gap: task T1: no estimand for T1 vs C on O5
- **info** `estimands[T1]` grid_gap: task T1: no estimand for T1 vs C on O8
- **info** `estimands[T1]` grid_gap: task T1: no estimand for T1 vs C2 on O10
- **info** `estimands[T1]` grid_gap: task T1: no estimand for T1 vs C2 on O1
- **info** `estimands[T1]` grid_gap: task T1: no estimand for T1 vs C2 on O7
- **info** `estimands[T1]` grid_gap: task T1: no estimand for T1 vs C2 on O9
- **info** `estimands[T1]` grid_gap: task T1: no estimand for T1 vs C2 on O2
- **info** `estimands[T1]` grid_gap: task T1: no estimand for T1 vs C2 on O4
- **info** `estimands[T1]` grid_gap: task T1: no estimand for T1 vs C2 on O3
- **info** `estimands[T1]` grid_gap: task T1: no estimand for T1 vs C2 on O6
- **info** `estimands[T1]` grid_gap: task T1: no estimand for T1 vs C2 on O13
- **info** `estimands[T1]` grid_gap: task T1: no estimand for T1 vs C2 on O8
- **info** `estimands[T1]` grid_gap: task T1: no estimand for T1 vs C3 on O10
- **info** `estimands[T1]` grid_gap: task T1: no estimand for T1 vs C3 on O1
- **info** `estimands[T1]` grid_gap: task T1: no estimand for T1 vs C3 on O7
- **info** `estimands[T1]` grid_gap: task T1: no estimand for T1 vs C3 on O9
- **info** `estimands[T1]` grid_gap: task T1: no estimand for T1 vs C3 on O2
- **info** `estimands[T1]` grid_gap: task T1: no estimand for T1 vs C3 on O4
- **info** `estimands[T1]` grid_gap: task T1: no estimand for T1 vs C3 on O3
- **info** `estimands[T1]` grid_gap: task T1: no estimand for T1 vs C3 on O6
- **info** `estimands[T1]` grid_gap: task T1: no estimand for T1 vs C3 on O5
- **info** `estimands[T1]` grid_gap: task T1: no estimand for T1 vs C3 on O13
- **info** `estimands[T1]` grid_gap: task T1: no estimand for T1 vs C3 on O8
- **info** `estimands[T1]` grid_gap: task T1: no estimand for T2 vs C on O10
- **info** `estimands[T1]` grid_gap: task T1: no estimand for T2 vs C on O1
- **info** `estimands[T1]` grid_gap: task T1: no estimand for T2 vs C on O7
- **info** `estimands[T1]` grid_gap: task T1: no estimand for T2 vs C on O9
- **info** `estimands[T1]` grid_gap: task T1: no estimand for T2 vs C on O2
- **info** `estimands[T1]` grid_gap: task T1: no estimand for T2 vs C on O4
- **info** `estimands[T1]` grid_gap: task T1: no estimand for T2 vs C on O3
- **info** `estimands[T1]` grid_gap: task T1: no estimand for T2 vs C on O6
- **info** `estimands[T1]` grid_gap: task T1: no estimand for T2 vs C on O5
- **info** `estimands[T1]` grid_gap: task T1: no estimand for T2 vs C on O13
- **info** `estimands[T1]` grid_gap: task T1: no estimand for T2 vs C on O8
- **info** `estimands[T1]` grid_gap: task T1: no estimand for T2 vs C2 on O10
- **info** `estimands[T1]` grid_gap: task T1: no estimand for T2 vs C2 on O1
- **info** `estimands[T1]` grid_gap: task T1: no estimand for T2 vs C2 on O7
- **info** `estimands[T1]` grid_gap: task T1: no estimand for T2 vs C2 on O9
- **info** `estimands[T1]` grid_gap: task T1: no estimand for T2 vs C2 on O2
- **info** `estimands[T1]` grid_gap: task T1: no estimand for T2 vs C2 on O4
- **info** `estimands[T1]` grid_gap: task T1: no estimand for T2 vs C2 on O3
- **info** `estimands[T1]` grid_gap: task T1: no estimand for T2 vs C2 on O6
- **info** `estimands[T1]` grid_gap: task T1: no estimand for T2 vs C2 on O5
- **info** `estimands[T1]` grid_gap: task T1: no estimand for T2 vs C2 on O13
- **info** `estimands[T1]` grid_gap: task T1: no estimand for T2 vs C2 on O8
- **info** `estimands[T1]` grid_gap: task T1: no estimand for T2 vs C3 on O10
- **info** `estimands[T1]` grid_gap: task T1: no estimand for T2 vs C3 on O1
- **info** `estimands[T1]` grid_gap: task T1: no estimand for T2 vs C3 on O9
- **info** `estimands[T1]` grid_gap: task T1: no estimand for T2 vs C3 on O2
- **info** `estimands[T1]` grid_gap: task T1: no estimand for T2 vs C3 on O4
- **info** `estimands[T1]` grid_gap: task T1: no estimand for T2 vs C3 on O3
- **info** `estimands[T1]` grid_gap: task T1: no estimand for T2 vs C3 on O5
- **info** `estimands[T1]` grid_gap: task T1: no estimand for T2 vs C3 on O13

## Stability across runs (primary vs r2)

- tasks: 3 of 3 aligned (3 in r2); arms 9 of 9; outcomes 14 of 14
- estimands: 14 in both runs, 0 only here, 0 only in r2
- estimates: 8 stable, 0 with a differing field, 0 without a counterpart in r2, 0 extra in r2
- design cells equal: study 12/14, tasks 11/12, arms 69/72
- design cells over 0 runs and the primary: 88 agree, 7 settled by a majority (uncertainty marker), 2 unsettled (for a coder)

Disagreements:

- `study.research_design`: 'other' by 2 of 3 readings; also field_rct (1)
- `study.focus_topic`: 'other' by 2 of 3 readings; also entry_level (1)
- `study.focus_topic_secondary`: ('productivity',) by 2 of 3 readings; also () (1)
- `tasks[0].arms[1].ai_role`: 3 readings, no majority: open_ended_assistance (1), human_review (1), other (1)
- `tasks[0].arms[2].sample_population_type`: 3 readings, no majority: general_population (1), other (1), students (1)
- `tasks[0].arms[4].ai_role`: 'open_ended_assistance' by 2 of 3 readings; also other (1)
- `tasks[1].task_embodiment`: 'remote' by 2 of 3 readings; also co_present (1)
- `tasks[1].arms[1].ai_role`: 'open_ended_assistance' by 2 of 3 readings; also other (1)
- `tasks[1].arms[1].ai_measure`: 'experimental_access' by 2 of 3 readings; also adoption (1)
