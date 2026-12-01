# Split extraction, a trial — AI- and Big Data-Driven Innovation in Vocational Education: A Case Study of “Belt and Road” Language Service Talent Development” (37e8d8fd459d)

Four passes run 2026-11-30 20:07 with gemini-3.1-pro-preview, prompt version db533ee319+884c340cb8; 57,821 input and 61,873 output tokens, about $0.86. ✓ = the quote was found on its page (✗ not found). The abstract was withheld.

## a. What the paper estimates

### Tasks

| id | name | description | sample | quote |
|---|---|---|---|---|
| T1 | Controlled Experiment on Translation Training | Students were assigned to either a Data-AI-Industry framework or a traditional curriculum for one academic year of language services training. | 240 second-year students majoring in translation and language services | p. 8 ✓ “A quasi-experimental design was implemented in three pilot vocational institutions, involving 240 second-year students majoring in translation and language services.” |
| T2 | VR-Based Simulation Training | Students engaged in VR-based simulations of professional communicative scenarios. | Students | p. 12 ✓ “These scenarios supported multi-user collaboration and role-playing, allowing students to practice under conditions mirroring authentic workplace dynamics.” |
| T3 | CATTI Certification | Students taking CATTI and equivalent vocational qualification exams. | Experimental group students | p. 12 ✓ “The deployment of YiShenTong yielded notable improvements in student certification outcomes.” |
| T4 | Post-graduation employment | Graduates entering the labor market after completing the pilot or traditional programs. | Graduates | p. 13 ✓ “The third dimension of the reform focused on deepening industry-education integration.” |
| T5 | Terminology Database Usage | Students completing coursework and internships using a domain-specific terminology database. | Students | p. 11 ✓ “students to access authentic, industry-standard resources during coursework and internships.” |
| T6 | Kazakhstan Language Service Workshop | Local professionals participating in a Language Service Workshop in Kazakhstan. | Local professionals in Kazakhstan | p. 13 ✓ “A Language Service Workshop in Kazakhstan was co-developed by Chinese and local instructors.” |
| T7 | Automated Scoring Workload | Instructors grading translations with the help of an automated scoring module. | Instructors | p. 12 ✓ “Moreover, YiShenTong incorporated a BERT-based automated scoring module.” |

### Arms

| id | tasks | reference | control type | label | got | sample | n | n printed in | quote |
|---|---|---|---|---|---|---|---|---|---|
| C | T1 | yes | no_ai_concurrent | Control (traditional curriculum) | traditional curriculum emphasizing general language proficiency and limited technology integration | second-year students | 120 | p. 8 ✓ “a control group (n = 120)” | p. 8 ✓ “a control group (n = 120), which followed the traditional curriculum emphasizing general language proficiency and limited technology integration.” |
| T1 | T1 |  |  | Experimental (Data-AI-Industry) | instruction under the proposed Data-AI-Industry framework | second-year students | 120 | p. 8 ✓ “an experimental group (n = 120)” | p. 8 ✓ “an experimental group (n = 120), which received instruction under the proposed Data–AI–Industry framework” |
| C2 | T2 | yes | no_ai_prior | Before VR training | Before VR training | Students |  |  | p. 12 ✓ “After approximately 20 hours of VR-based training, students exhibited a 50% improvement in on-the-spot problem-solving ability and a 38% increase in specialized terminology accuracy.” |
| T2 | T2 |  |  | After VR training | VR-based training | Students |  |  | p. 12 ✓ “After approximately 20 hours of VR-based training, students exhibited a 50% improvement in on-the-spot problem-solving ability and a 38% increase in specialized terminology accuracy.” |
| C3 | T3 | yes | external_norm | National average | national average | Vocational students nationally |  |  | p. 12 ✓ “Within the experimental group, the pass rate for CATTI and equivalent vocational qualification exams reached 68%, compared to a national average of 42% (see Fig. 2).” |
| T3 | T3 |  |  | Experimental group | YiShenTong Platform deployment | Experimental group students |  |  | p. 12 ✓ “Within the experimental group, the pass rate for CATTI and equivalent vocational qualification exams reached 68%, compared to a national average of 42% (see Fig. 2).” |
| C4 | T4 | yes | no_ai_concurrent | Traditional programs | traditional programs | Graduates from traditional programs |  |  | p. 13 ✓ “Employment rates among pilot graduates reached 98%, and average starting salaries were approximately 30% higher than those of graduates from traditional programs.” |
| T4 | T4 |  |  | Pilot graduates | 1+2+3 cultivation model | Pilot graduates |  |  | p. 13 ✓ “Employment rates among pilot graduates reached 98%, and average starting salaries were approximately 30% higher than those of graduates from traditional programs.” |
| C5 | T5 | yes | no_ai_concurrent | Non-users | lacked access to these tools | Students |  |  | p. 11 ✓ “Enterprise feedback confirmed the practical value of this initiative: students who regularly used the terminology database demonstrated 35% higher task efficiency and greater workplace competence compared with peers who lacked access to these tools.” |
| T5 | T5 |  |  | Database users | regularly used the terminology database | Students |  |  | p. 11 ✓ “Enterprise feedback confirmed the practical value of this initiative: students who regularly used the terminology database demonstrated 35% higher task efficiency and greater workplace competence compared with peers who lacked access to these tools.” |
| C6 | T6 | yes | no_ai_concurrent | Non-participants | non-participants | Local professionals |  |  | p. 13 ✓ “This program has already trained over 100 local professionals, with participants showing markedly higher employment rates and workplace adaptability in Chinese enterprises compared with non-participants.” |
| T6 | T6 |  |  | Participants | Language Service Workshop | Local professionals |  |  | p. 13 ✓ “This program has already trained over 100 local professionals, with participants showing markedly higher employment rates and workplace adaptability in Chinese enterprises compared with non-participants.” |
| C7 | T7 | yes | no_ai_prior | Without automated scoring | without the automated scoring module | Instructors |  |  | p. 12 ✓ “By identifying common lexical and syntactic errors, the system substantially reduced instructors’ grading workload, accelerating the feedback cycle and allowing teachers to focus more on higher-order issues such as discourse coherence and cultural nuance.” |
| T7 | T7 |  |  | With automated scoring | BERT-based automated scoring module | Instructors |  |  | p. 12 ✓ “By identifying common lexical and syntactic errors, the system substantially reduced instructors’ grading workload, accelerating the feedback cycle and allowing teachers to focus more on higher-order issues such as discourse coherence and cultural nuance.” |

### Outcomes

| id | measure | unit | better | class | kind | finding type | measured on | how measured | quote |
|---|---|---|---|---|---|---|---|---|---|
| O1_speed | translation speed | words per hour | up | performance | throughput | productivity_time | worker | CAT tool log files | p. 11 ✓ “40% average increase in translation speed (measured in words per hour)” |
| O1_quality | translation quality |  | up | performance | rating | productivity_quality | output | expert-rated | p. 11 ✓ “and a 25% improvement in expert-rated translation quality, compared with the control group” |
| O2_problem | on-the-spot problem-solving ability |  | up | performance | rating | productivity_quality | worker | assessed performance | p. 12 ✓ “After approximately 20 hours of VR-based training, students exhibited a 50% improvement in on-the-spot problem-solving ability and a 38% increase in specialized terminology accuracy.” |
| O2_accuracy | specialized terminology accuracy |  | up | performance | pass_rate | productivity_quality | output | accuracy assessment | p. 12 ✓ “After approximately 20 hours of VR-based training, students exhibited a 50% improvement in on-the-spot problem-solving ability and a 38% increase in specialized terminology accuracy.” |
| O3_pass_rate | pass rate for CATTI and equivalent vocational qualification exams | percent | up | performance | pass_rate | productivity_quality | worker | certification exam results | p. 12 ✓ “Within the experimental group, the pass rate for CATTI and equivalent vocational qualification exams reached 68%, compared to a national average of 42% (see Fig. 2).” |
| O4_emp | Employment rates |  | up | labour_market |  | employment_hiring | worker | employment tracking | p. 13 ✓ “Employment rates among pilot graduates reached 98%, and average starting salaries were approximately 30% higher than those of graduates from traditional programs.” |
| O4_salary | starting salaries |  | up | labour_market |  | wages_earnings | worker | salary reporting | p. 13 ✓ “Employment rates among pilot graduates reached 98%, and average starting salaries were approximately 30% higher than those of graduates from traditional programs.” |
| O5_efficiency | task efficiency |  | up | performance | throughput | productivity_time | worker | enterprise feedback | p. 11 ✓ “Enterprise feedback confirmed the practical value of this initiative: students who regularly used the terminology database demonstrated 35% higher task efficiency and greater workplace competence compared with peers who lacked access to these tools.” |
| O5_competence | workplace competence |  | up | performance | rating | productivity_quality | worker | enterprise feedback | p. 11 ✓ “Enterprise feedback confirmed the practical value of this initiative: students who regularly used the terminology database demonstrated 35% higher task efficiency and greater workplace competence compared with peers who lacked access to these tools.” |
| O6_emp | employment rates |  | up | labour_market |  | employment_hiring | worker | employment tracking | p. 13 ✓ “This program has already trained over 100 local professionals, with participants showing markedly higher employment rates and workplace adaptability in Chinese enterprises compared with non-participants.” |
| O6_adaptability | workplace adaptability |  | up | performance | rating | productivity_quality | worker | employer assessment | p. 13 ✓ “This program has already trained over 100 local professionals, with participants showing markedly higher employment rates and workplace adaptability in Chinese enterprises compared with non-participants.” |
| O7_workload | grading workload |  | down | performance | duration | productivity_time | worker | observation | p. 12 ✓ “By identifying common lexical and syntactic errors, the system substantially reduced instructors’ grading workload, accelerating the feedback cycle and allowing teachers to focus more on higher-order issues such as discourse coherence and cultural nuance.” |

### Estimands

| id | task | arm vs ref | outcome | subgroup | horizon | contrast | estimand type | exhibits | statement | quote |
|---|---|---|---|---|---|---|---|---|---|---|
| E1 | T1 | T1 vs C | O1_speed | full sample | After one semester | ai_vs_no_ai |  | Figure 1 | In Controlled Experiment on Translation Training, Experimental (Data-AI-Industry) versus Control (traditional curriculum) on translation speed, for full sample, at After one semester. | p. 11 ✓ “After one semester, students in the experimental group recorded a 40% average increase in translation speed (measured in words per hour) and a 25% improvement in expert-rated translation quality, compared with the control group (p < 0.01).” |
| E2 | T1 | T1 vs C | O1_quality | full sample | After one semester | ai_vs_no_ai |  | Figure 1 | In Controlled Experiment on Translation Training, Experimental (Data-AI-Industry) versus Control (traditional curriculum) on translation quality, for full sample, at After one semester. | p. 11 ✓ “After one semester, students in the experimental group recorded a 40% average increase in translation speed (measured in words per hour) and a 25% improvement in expert-rated translation quality, compared with the control group (p < 0.01).” |
| E3 | T2 | T2 vs C2 | O2_problem | full sample | After 20 hours of training | pre_vs_post |  |  | In VR-Based Simulation Training, After VR training versus Before VR training on on-the-spot problem-solving ability, for full sample, at After 20 hours of training. | p. 12 ✓ “After approximately 20 hours of VR-based training, students exhibited a 50% improvement in on-the-spot problem-solving ability and a 38% increase in specialized terminology accuracy.” |
| E4 | T2 | T2 vs C2 | O2_accuracy | full sample | After 20 hours of training | pre_vs_post |  |  | In VR-Based Simulation Training, After VR training versus Before VR training on specialized terminology accuracy, for full sample, at After 20 hours of training. | p. 12 ✓ “After approximately 20 hours of VR-based training, students exhibited a 50% improvement in on-the-spot problem-solving ability and a 38% increase in specialized terminology accuracy.” |
| E5 | T3 | T3 vs C3 | O3_pass_rate | full sample |  | vs_benchmark |  | Figure 2 | In CATTI Certification, Experimental group versus National average on pass rate for CATTI and equivalent vocational qualification exams, for full sample. | p. 12 ✓ “Within the experimental group, the pass rate for CATTI and equivalent vocational qualification exams reached 68%, compared to a national average of 42% (see Fig. 2).” |
| E6 | T4 | T4 vs C4 | O4_emp | full sample | Six months after graduation | ai_vs_no_ai |  | Figure 3 | In Post-graduation employment, Pilot graduates versus Traditional programs on Employment rates, for full sample, at Six months after graduation. | p. 13 ✓ “Employment rates among pilot graduates reached 98%, and average starting salaries were approximately 30% higher than those of graduates from traditional programs.” |
| E7 | T4 | T4 vs C4 | O4_salary | full sample | Six months after graduation | ai_vs_no_ai |  | Figure 3 | In Post-graduation employment, Pilot graduates versus Traditional programs on starting salaries, for full sample, at Six months after graduation. | p. 13 ✓ “Employment rates among pilot graduates reached 98%, and average starting salaries were approximately 30% higher than those of graduates from traditional programs.” |
| E8 | T5 | T5 vs C5 | O5_efficiency | full sample |  | association |  | Figure 1 | In Terminology Database Usage, Database users versus Non-users on task efficiency, for full sample. | p. 11 ✓ “Enterprise feedback confirmed the practical value of this initiative: students who regularly used the terminology database demonstrated 35% higher task efficiency and greater workplace competence compared with peers who lacked access to these tools.” |
| E9 | T5 | T5 vs C5 | O5_competence | full sample |  | association |  | Figure 1 | In Terminology Database Usage, Database users versus Non-users on workplace competence, for full sample. | p. 11 ✓ “Enterprise feedback confirmed the practical value of this initiative: students who regularly used the terminology database demonstrated 35% higher task efficiency and greater workplace competence compared with peers who lacked access to these tools.” |
| E10 | T6 | T6 vs C6 | O6_emp | full sample |  | association |  |  | In Kazakhstan Language Service Workshop, Participants versus Non-participants on employment rates, for full sample. | p. 13 ✓ “This program has already trained over 100 local professionals, with participants showing markedly higher employment rates and workplace adaptability in Chinese enterprises compared with non-participants.” |
| E11 | T6 | T6 vs C6 | O6_adaptability | full sample |  | association |  |  | In Kazakhstan Language Service Workshop, Participants versus Non-participants on workplace adaptability, for full sample. | p. 13 ✓ “This program has already trained over 100 local professionals, with participants showing markedly higher employment rates and workplace adaptability in Chinese enterprises compared with non-participants.” |
| E12 | T7 | T7 vs C7 | O7_workload | full sample |  | pre_vs_post |  |  | In Automated Scoring Workload, With automated scoring versus Without automated scoring on grading workload, for full sample. | p. 12 ✓ “By identifying common lexical and syntactic errors, the system substantially reduced instructors’ grading workload, accelerating the feedback cycle and allowing teachers to focus more on higher-order issues such as discourse coherence and cultural nuance.” |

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

### E1 — In Controlled Experiment on Translation Training, Experimental (Data-AI-Industry) versus Control (traditional curriculum) on translation speed, for full sample, at After one semester.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E1_1 | main | text | Difference between experimental and control groups | 120 |  |  | 120 |  |  | 240 | 40% | 40.0 | percent_change | percent |  |  | 0.01 | <0.01 |  |  | p. 11 ✓ “After one semester, students in the experimental group recorded a 40% average increase in translation speed (measured in words per hour) and a 25% improvement in expert-rated translation quality, compared with the control group (p < 0.01).” |  |

*Why E1_1 is the main estimate:* Main text reports the results of the controlled experiment.

### E2 — In Controlled Experiment on Translation Training, Experimental (Data-AI-Industry) versus Control (traditional curriculum) on translation quality, for full sample, at After one semester.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E2_1 | main | text | Difference between experimental and control groups | 120 |  |  | 120 |  |  | 240 | 25% | 25.0 | percent_change | percent |  |  | 0.01 | <0.01 |  |  | p. 11 ✓ “After one semester, students in the experimental group recorded a 40% average increase in translation speed (measured in words per hour) and a 25% improvement in expert-rated translation quality, compared with the control group (p < 0.01).” |  |

*Why E2_1 is the main estimate:* Main text reports the results of the controlled experiment.

### E3 — In VR-Based Simulation Training, After VR training versus Before VR training on on-the-spot problem-solving ability, for full sample, at After 20 hours of training.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E3_1 | main | text | Pre-post comparison for VR-based training |  |  |  |  |  |  |  | 50% | 50.0 | percent_change | percent |  |  |  |  |  |  | p. 12 ✓ “After approximately 20 hours of VR-based training, students exhibited a 50% improvement in on-the-spot problem-solving abilityand a 38% increase in specialized terminology accuracy.” |  |

*Why E3_1 is the main estimate:* Main text reports the results of the VR-based training.

### E4 — In VR-Based Simulation Training, After VR training versus Before VR training on specialized terminology accuracy, for full sample, at After 20 hours of training.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E4_1 | main | text | Pre-post comparison for VR-based training |  |  |  |  |  |  |  | 38% | 38.0 | percent_change | percent |  |  |  |  |  |  | p. 12 ✓ “After approximately 20 hours of VR-based training, students exhibited a 50% improvement in on-the-spot problem-solving abilityand a 38% increase in specialized terminology accuracy.” |  |

*Why E4_1 is the main estimate:* Main text reports the results of the VR-based training.

### E5 — In CATTI Certification, Experimental group versus National average on pass rate for CATTI and equivalent vocational qualification exams, for full sample.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E5_1 | main | text | Comparison with national average |  | 42.0 |  |  | 68.0 |  |  | 26-percentage-point | 26.0 | mean_difference | percentage points |  |  |  |  |  |  | p. 12 ✓ “Within the experimental group, the pass rate for CATTI and equivalent vocational quali cation exams reached 68%, compared to a national average of 42% (see Fig. 2). This 26-percentage-point gap provides compelling evidence...” |  |

*Why E5_1 is the main estimate:* Main text reports the CATTI pass rates.

### E6 — In Post-graduation employment, Pilot graduates versus Traditional programs on Employment rates, for full sample, at Six months after graduation.

*No estimate mapped.*

### E7 — In Post-graduation employment, Pilot graduates versus Traditional programs on starting salaries, for full sample, at Six months after graduation.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E7_1 | main | text | Comparison with traditional programs |  |  |  |  |  |  |  | 30% | 30.0 | percent_change | percent |  |  |  |  |  |  | p. 13 ✓ “Employment rates among pilot graduates reached 98%, and average starting salaries were approximately 30% higher than those of graduates from traditional programs.” |  |

*Why E7_1 is the main estimate:* Main text reports post-graduation outcomes.

### E8 — In Terminology Database Usage, Database users versus Non-users on task efficiency, for full sample.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E8_1 | main | text | Comparison between users and non-users |  |  |  |  |  |  |  | 35% | 35.0 | percent_change | percent |  |  |  |  |  |  | p. 11 ✓ “Enterprise feedback con rmed the practical value of this initiative: students who regularly used the terminology database demonstrated 35% higher task e ciency and greater workplace competence compared with peers who lacked access to these tools.” |  |

*Why E8_1 is the main estimate:* Main text reports the enterprise feedback on database usage.

### E9 — In Terminology Database Usage, Database users versus Non-users on workplace competence, for full sample.

*No estimate mapped.*

### E10 — In Kazakhstan Language Service Workshop, Participants versus Non-participants on employment rates, for full sample.

*No estimate mapped.*

### E11 — In Kazakhstan Language Service Workshop, Participants versus Non-participants on workplace adaptability, for full sample.

*No estimate mapped.*

### E12 — In Automated Scoring Workload, With automated scoring versus Without automated scoring on grading workload, for full sample.

*No estimate mapped.*

### Estimands without a number

- E6: The text states the employment rate reached 98% for pilot graduates, but prints no number for the effect relative to the control group.
- E9: The text mentions greater workplace competence compared with peers but prints no numbers.
- E10: The text mentions markedly higher employment rates compared with non-participants but prints no numbers for the difference or levels.
- E11: The text mentions markedly higher workplace adaptability compared with non-participants but prints no numbers.
- E12: The text states the system substantially reduced grading workload but prints no numbers.

## d. Study, task and arm variables

| field | value |
|---|---|
| scale | "micro" (p. 8 ✓) |
| research_design | "quasi_experiment" (p. 8 ✓) |
| identification_strategy | "random_assignment" (p. 8 ✓) |
| experimental_design | "across_person" (p. 8 ✓) |
| unit_of_analysis | "individual" (p. 8 ✓) |
| data_source | ["experimental_data", "private_admin_data"] (p. 9 ✓) |
| period_start_year | null |
| period_start_month | null |
| period_end_year | null |
| period_end_month | null |
| sample_size | 240 (p. 8 ✓) |
| preregistered | "not_stated" |
| preregistration_id | null |
| also_reported_in | null |
| incentivized | "not_stated" |
| focus_topic | "productivity" (p. 11 ✓) |
| focus_topic_secondary | ["entry_level"] (p. 13 ✓) |
| focus_dimension | ["supply"] (p. 6 ✓) |
| study_notes | null |

### Task T1

| field | value |
|---|---|
| task_id | "T1" |
| task_name | "Translation training under Data-AI-Industry framework" |
| task_label | "translation" (p. 8 ✓) |
| soc_major_group | "27" (p. 8 ✓) |
| task_structure | "open_ended" (p. 8 ✓) |
| task_embodiment | "remote" (p. 8 ✓) |
| task_notes | "Main experimental task involving language translation performance." |

**Arm C**

| field | value |
|---|---|
| arm_id | "C" |
| arm_label | "Control (traditional curriculum)" |
| is_baseline | true |
| control_type | "no_ai_concurrent" (p. 8 ✓) |
| sample_population | "second-year students majoring in translation and language services" (p. 8 ✓) |
| sample_population_type | "students" (p. 8 ✓) |
| sample_expertise | "intermediate" (p. 8 ✓) |
| sample_representativeness | "non_representative_sample" (p. 8 ✓) |
| countries | ["China"] (p. 9 ✓) |
| n_arm | 120 (p. 8 ✓) |
| arm_description | "traditional curriculum emphasizing general language proficiency and limited technology integration" (p. 8 ✓) |
| arm_notes | null |
| ai_model | null |
| ai_role | "none" (p. 8 ✓) |
| ai_use_required | null |
| is_agentic | null |
| ai_measure | null |

**Arm T1**

| field | value |
|---|---|
| arm_id | "T1" |
| arm_label | "Experimental (Data-AI-Industry)" |
| is_baseline | false |
| control_type | null (p. 8 ✓) |
| sample_population | "second-year students majoring in translation and language services" (p. 8 ✓) |
| sample_population_type | "students" (p. 8 ✓) |
| sample_expertise | "intermediate" (p. 8 ✓) |
| sample_representativeness | "non_representative_sample" (p. 8 ✓) |
| countries | ["China"] (p. 9 ✓) |
| n_arm | 120 (p. 8 ✓) |
| arm_description | "instruction under the proposed Data-AI-Industry framework" (p. 8 ✓) |
| arm_notes | null |
| ai_model | "YiShenTong Platform" (p. 12 ✓) |
| ai_role | "human_review" (p. 12 ✓) |
| ai_use_required | "required" (p. 8 ✓) |
| is_agentic | false (p. 12 ✓) |
| ai_measure | "experimental_access" (p. 8 ✓) |

### Task T2

| field | value |
|---|---|
| task_id | "T2" |
| task_name | "VR-Based Simulation Training" |
| task_label | "translation" (p. 12 ✓) |
| soc_major_group | "27" (p. 12 ✓) |
| task_structure | "open_ended" (p. 12 ✓) |
| task_embodiment | "remote" (p. 12 ✓) |
| task_notes | null |

**Arm C2**

| field | value |
|---|---|
| arm_id | "C2" |
| arm_label | "Before VR training" |
| is_baseline | true |
| control_type | "no_ai_prior" (p. 12 ✓) |
| sample_population | "students" (p. 12 ✓) |
| sample_population_type | "students" (p. 12 ✓) |
| sample_expertise | "intermediate" (p. 12 ✓) |
| sample_representativeness | "non_representative_sample" (p. 12 ✓) |
| countries | ["China"] (p. 9 ✓) |
| n_arm | null (p. 12 ✓) |
| arm_description | "Before VR training" (p. 12 ✓) |
| arm_notes | null |
| ai_model | null |
| ai_role | "none" (p. 12 ✗) |
| ai_use_required | null |
| is_agentic | null |
| ai_measure | null |

**Arm T2**

| field | value |
|---|---|
| arm_id | "T2" |
| arm_label | "After VR training" |
| is_baseline | false |
| control_type | null (p. 12 ✓) |
| sample_population | "students" (p. 12 ✓) |
| sample_population_type | "students" (p. 12 ✓) |
| sample_expertise | "intermediate" (p. 12 ✓) |
| sample_representativeness | "non_representative_sample" (p. 12 ✓) |
| countries | ["China"] (p. 9 ✓) |
| n_arm | null (p. 12 ✓) |
| arm_description | "VR-based training" (p. 12 ✓) |
| arm_notes | null |
| ai_model | "Unity3D VR-based simulation training system" (p. 12 ✓) |
| ai_role | "other" [proposed: VR-based simulation counterpart] (p. 12 ✓) |
| ai_use_required | "required" (p. 12 ✓) |
| is_agentic | false (p. 12 ✓) |
| ai_measure | "experimental_access" (p. 12 ✓) |

### Task T3

| field | value |
|---|---|
| task_id | "T3" |
| task_name | "Taking CATTI Certification" |
| task_label | "translation" (p. 12 ✓) |
| soc_major_group | "27" (p. 12 ✓) |
| task_structure | "open_ended" (p. 12 ✓) |
| task_embodiment | "remote" (p. 12 ✓) |
| task_notes | null |

**Arm C3**

| field | value |
|---|---|
| arm_id | "C3" |
| arm_label | "National average" |
| is_baseline | true |
| control_type | "external_norm" (p. 12 ✓) |
| sample_population | "national average" (p. 12 ✓) |
| sample_population_type | "general_population" (p. 12 ✓) |
| sample_expertise | "mixed" (p. 12 ✓) |
| sample_representativeness | "population_wide" (p. 12 ✓) |
| countries | ["China"] (p. 12 ✓) |
| n_arm | null (p. 12 ✓) |
| arm_description | "national average" (p. 12 ✓) |
| arm_notes | null |
| ai_model | null |
| ai_role | "none" (p. 12 ✓) |
| ai_use_required | null |
| is_agentic | null |
| ai_measure | null |

**Arm T3**

| field | value |
|---|---|
| arm_id | "T3" |
| arm_label | "Experimental group" |
| is_baseline | false |
| control_type | null (p. 12 ✓) |
| sample_population | "experimental group" (p. 12 ✓) |
| sample_population_type | "students" (p. 12 ✓) |
| sample_expertise | "intermediate" (p. 12 ✓) |
| sample_representativeness | "non_representative_sample" (p. 12 ✓) |
| countries | ["China"] (p. 9 ✓) |
| n_arm | null (p. 12 ✓) |
| arm_description | "YiShenTong Platform deployment" (p. 12 ✓) |
| arm_notes | null |
| ai_model | "YiShenTong Platform" (p. 12 ✓) |
| ai_role | "other" [proposed: prior training] (p. 12 ✓) |
| ai_use_required | "required" (p. 12 ✓) |
| is_agentic | false (p. 12 ✓) |
| ai_measure | "experimental_access" (p. 12 ✓) |

### Task T4

| field | value |
|---|---|
| task_id | "T4" |
| task_name | "Post-graduation employment" |
| task_label | null |
| soc_major_group | null |
| task_structure | null |
| task_embodiment | null |
| task_notes | "Measures employment and salary outcomes, not a direct task." |

**Arm C4**

| field | value |
|---|---|
| arm_id | "C4" |
| arm_label | "Traditional programs" |
| is_baseline | true |
| control_type | "no_ai_concurrent" (p. 13 ✓) |
| sample_population | "graduates from traditional programs" (p. 13 ✓) |
| sample_population_type | "students" (p. 13 ✓) |
| sample_expertise | "intermediate" (p. 13 ✓) |
| sample_representativeness | "non_representative_sample" (p. 13 ✓) |
| countries | ["China"] (p. 13 ✓) |
| n_arm | null (p. 13 ✓) |
| arm_description | "traditional programs" (p. 13 ✓) |
| arm_notes | null |
| ai_model | null |
| ai_role | "none" (p. 13 ✓) |
| ai_use_required | null |
| is_agentic | null |
| ai_measure | null |

**Arm T4**

| field | value |
|---|---|
| arm_id | "T4" |
| arm_label | "Pilot graduates" |
| is_baseline | false |
| control_type | null (p. 13 ✓) |
| sample_population | "pilot graduates" (p. 13 ✓) |
| sample_population_type | "students" (p. 13 ✓) |
| sample_expertise | "intermediate" (p. 13 ✓) |
| sample_representativeness | "non_representative_sample" (p. 13 ✓) |
| countries | ["China"] (p. 13 ✓) |
| n_arm | null (p. 13 ✓) |
| arm_description | "1+2+3 cultivation model" (p. 13 ✓) |
| arm_notes | null |
| ai_model | null |
| ai_role | "other" [proposed: prior training] (p. 13 ✓) |
| ai_use_required | "required" (p. 13 ✓) |
| is_agentic | false (p. 13 ✓) |
| ai_measure | "experimental_access" (p. 13 ✓) |

### Task T5

| field | value |
|---|---|
| task_id | "T5" |
| task_name | "Terminology Database Usage" |
| task_label | "translation" (p. 11 ✓) |
| soc_major_group | "27" (p. 11 ✓) |
| task_structure | "open_ended" (p. 11 ✓) |
| task_embodiment | "remote" (p. 11 ✓) |
| task_notes | null |

**Arm C5**

| field | value |
|---|---|
| arm_id | "C5" |
| arm_label | "Non-users" |
| is_baseline | true |
| control_type | "no_ai_concurrent" (p. 11 ✓) |
| sample_population | "peers who lacked access to these tools" (p. 11 ✓) |
| sample_population_type | "students" (p. 11 ✗) |
| sample_expertise | "intermediate" (p. 11 ✗) |
| sample_representativeness | "non_representative_sample" (p. 11 ✗) |
| countries | ["China"] (p. 11 ✗) |
| n_arm | null (p. 11 ✓) |
| arm_description | "lacked access to these tools" (p. 11 ✓) |
| arm_notes | null |
| ai_model | null |
| ai_role | "none" (p. 11 ✓) |
| ai_use_required | null |
| is_agentic | null |
| ai_measure | null |

**Arm T5**

| field | value |
|---|---|
| arm_id | "T5" |
| arm_label | "Database users" |
| is_baseline | false |
| control_type | null (p. 11 ✓) |
| sample_population | "students who regularly used the terminology database" (p. 11 ✓) |
| sample_population_type | "students" (p. 11 ✓) |
| sample_expertise | "intermediate" (p. 11 ✓) |
| sample_representativeness | "non_representative_sample" (p. 11 ✓) |
| countries | ["China"] (p. 11 ✓) |
| n_arm | null (p. 11 ✓) |
| arm_description | "regularly used the terminology database" (p. 11 ✓) |
| arm_notes | null |
| ai_model | "domain-specific terminology repository" (p. 11 ✓) |
| ai_role | "open_ended_assistance" (p. 11 ✓) |
| ai_use_required | "not_stated" (p. 11 ✓) |
| is_agentic | false (p. 11 ✓) |
| ai_measure | "observed_usage" (p. 11 ✓) |

### Task T6

| field | value |
|---|---|
| task_id | "T6" |
| task_name | "Kazakhstan Language Service Workshop" |
| task_label | null |
| soc_major_group | null |
| task_structure | null |
| task_embodiment | null |
| task_notes | "Programmatic employment outcome." |

**Arm C6**

| field | value |
|---|---|
| arm_id | "C6" |
| arm_label | "Non-participants" |
| is_baseline | true |
| control_type | "no_ai_concurrent" (p. 13 ✓) |
| sample_population | "non-participants" (p. 13 ✓) |
| sample_population_type | "professionals_in_domain" (p. 13 ✓) |
| sample_expertise | "expert" (p. 13 ✓) |
| sample_representativeness | "non_representative_sample" (p. 13 ✓) |
| countries | ["Kazakhstan"] (p. 13 ✓) |
| n_arm | null (p. 13 ✓) |
| arm_description | "non-participants" (p. 13 ✓) |
| arm_notes | null |
| ai_model | null |
| ai_role | "none" (p. 13 ✓) |
| ai_use_required | null |
| is_agentic | null |
| ai_measure | null |

**Arm T6**

| field | value |
|---|---|
| arm_id | "T6" |
| arm_label | "Participants" |
| is_baseline | false |
| control_type | null (p. 13 ✓) |
| sample_population | "participants" (p. 13 ✓) |
| sample_population_type | "professionals_in_domain" (p. 13 ✓) |
| sample_expertise | "expert" (p. 13 ✓) |
| sample_representativeness | "non_representative_sample" (p. 13 ✓) |
| countries | ["Kazakhstan"] (p. 13 ✓) |
| n_arm | null (p. 13 ✓) |
| arm_description | "Language Service Workshop" (p. 13 ✓) |
| arm_notes | null |
| ai_model | null |
| ai_role | "other" [proposed: prior training] (p. 13 ✓) |
| ai_use_required | "required" (p. 13 ✓) |
| is_agentic | false (p. 13 ✓) |
| ai_measure | "experimental_access" (p. 13 ✓) |

### Task T7

| field | value |
|---|---|
| task_id | "T7" |
| task_name | "Automated Scoring Workload" |
| task_label | "evaluating_classifying" (p. 12 ✓) |
| soc_major_group | "25" (p. 12 ✓) |
| task_structure | "open_ended" (p. 12 ✓) |
| task_embodiment | "remote" (p. 12 ✓) |
| task_notes | null |

**Arm C7**

| field | value |
|---|---|
| arm_id | "C7" |
| arm_label | "Without automated scoring" |
| is_baseline | true |
| control_type | "no_ai_prior" (p. 12 ✓) |
| sample_population | "instructors" (p. 12 ✓) |
| sample_population_type | "professionals_in_domain" (p. 12 ✓) |
| sample_expertise | "expert" (p. 12 ✓) |
| sample_representativeness | "non_representative_sample" (p. 12 ✓) |
| countries | ["China"] (p. 12 ✓) |
| n_arm | null (p. 12 ✓) |
| arm_description | "without the automated scoring module" (p. 12 ✓) |
| arm_notes | null |
| ai_model | null |
| ai_role | "none" (p. 12 ✓) |
| ai_use_required | null |
| is_agentic | null |
| ai_measure | null |

**Arm T7**

| field | value |
|---|---|
| arm_id | "T7" |
| arm_label | "With automated scoring" |
| is_baseline | false |
| control_type | null (p. 12 ✓) |
| sample_population | "instructors" (p. 12 ✓) |
| sample_population_type | "professionals_in_domain" (p. 12 ✓) |
| sample_expertise | "expert" (p. 12 ✓) |
| sample_representativeness | "non_representative_sample" (p. 12 ✓) |
| countries | ["China"] (p. 12 ✓) |
| n_arm | null (p. 12 ✓) |
| arm_description | "BERT-based automated scoring module" (p. 12 ✓) |
| arm_notes | null |
| ai_model | "BERT-based automated scoring module" (p. 12 ✓) |
| ai_role | "ai_prepares_inputs" (p. 12 ✓) |
| ai_use_required | "required" (p. 12 ✓) |
| is_agentic | false (p. 12 ✓) |
| ai_measure | "experimental_access" (p. 12 ✓) |

## The assembled record and its checks

7 task(s), 14 arm(s), 14 result row(s) (7 reference-arm rows, 14 marked main). Quotes found: 223/231.

### Result rows

| task | arm | vs | measure | subgroup | horizon | role | main | n | mean | sd | effect | se | p | source |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| T1 | C |  | translation speed | full sample | After one semester | reference | ✓ | 120 |  |  |  |  |  | text |
| T1 | T1 | C | translation speed | full sample | After one semester | main | ✓ | 120 |  |  | 40% |  | <0.01 | text |
| T1 | C |  | translation quality | full sample | After one semester | reference | ✓ | 120 |  |  |  |  |  | text |
| T1 | T1 | C | translation quality | full sample | After one semester | main | ✓ | 120 |  |  | 25% |  | <0.01 | text |
| T2 | C2 |  | on-the-spot problem-solving ability | full sample | After 20 hours of training | reference | ✓ |  |  |  |  |  |  | text |
| T2 | T2 | C2 | on-the-spot problem-solving ability | full sample | After 20 hours of training | main | ✓ |  |  |  | 50% |  |  | text |
| T2 | C2 |  | specialized terminology accuracy | full sample | After 20 hours of training | reference | ✓ |  |  |  |  |  |  | text |
| T2 | T2 | C2 | specialized terminology accuracy | full sample | After 20 hours of training | main | ✓ |  |  |  | 38% |  |  | text |
| T3 | C3 |  | pass rate for CATTI and equivalent vocational qualification exams | full sample |  | reference | ✓ |  | 42.0 |  |  |  |  | text |
| T3 | T3 | C3 | pass rate for CATTI and equivalent vocational qualification exams | full sample |  | main | ✓ |  | 68.0 |  | 26-percentage-point |  |  | text |
| T4 | C4 |  | starting salaries | full sample | Six months after graduation | reference | ✓ |  |  |  |  |  |  | text |
| T4 | T4 | C4 | starting salaries | full sample | Six months after graduation | main | ✓ |  |  |  | 30% |  |  | text |
| T5 | C5 |  | task efficiency | full sample |  | reference | ✓ |  |  |  |  |  |  | text |
| T5 | T5 | C5 | task efficiency | full sample |  | main | ✓ |  |  |  | 35% |  |  | text |

### Checks: 8 failing, 6 warnings

- **fail** `tasks[1].arms[0].ai_role` quote_not_found: quote not found in the PDF text (p. 12): "Before VR training"
- **fail** `tasks[3].goal_path_specification` quote_not_found: quote not found in the PDF text (p. 13): "graduates entering the labor market after completing the pilot or traditional programs"
- **fail** `tasks[3].interdependence` quote_not_found: quote not found in the PDF text (p. 13): "graduates entering the labor market after completing the pilot or traditional programs"
- **fail** `tasks[3].resources_context` quote_not_found: quote not found in the PDF text (p. 13): "graduates entering the labor market after completing the pilot or traditional programs"
- **fail** `tasks[4].arms[0].sample_population_type` quote_not_found: quote not found in the PDF text (p. 11): "peers"
- **fail** `tasks[4].arms[0].sample_expertise` quote_not_found: quote not found in the PDF text (p. 11): "peers"
- **fail** `tasks[4].arms[0].sample_representativeness` quote_not_found: quote not found in the PDF text (p. 11): "peers"
- **fail** `tasks[4].arms[0].countries` quote_not_found: quote not found in the PDF text (p. 11): "peers"
- **warn** `tasks[0].results[0].stats:n` n_not_in_quote: n = 120 is not in the quote (counts are often stated elsewhere)
- **warn** `tasks[0].results[1].stats:n` n_not_in_quote: n = 120 is not in the quote (counts are often stated elsewhere)
- **warn** `tasks[0].results[1].effect:n_obs` n_not_in_quote: n_obs = 240 is not in the quote (counts are often stated elsewhere)
- **warn** `tasks[0].results[2].stats:n` n_not_in_quote: n = 120 is not in the quote (counts are often stated elsewhere)
- **warn** `tasks[0].results[3].stats:n` n_not_in_quote: n = 120 is not in the quote (counts are often stated elsewhere)
- **warn** `tasks[0].results[3].effect:n_obs` n_not_in_quote: n_obs = 240 is not in the quote (counts are often stated elsewhere)

## Stability across runs (primary vs r2)

- tasks: 7 of 7 aligned (7 in r2); arms 14 of 14; outcomes 12 of 12
- estimands: 12 in both runs, 0 only here, 0 only in r2
- estimates: 7 stable, 0 with a differing field, 0 without a counterpart in r2, 0 extra in r2
- design cells equal: study 11/14, tasks 23/28, arms 103/112
- design cells over 0 runs and the primary: 131 agree, 17 settled by a majority (uncertainty marker), 2 unsettled (for a coder)

Disagreements:

- `study.data_source`: ('experimental_data',) by 2 of 3 readings; also ('experimental_data', 'private_admin_data') (1)
- `study.focus_topic`: 'productivity' by 2 of 3 readings; also entry_level (1)
- `study.focus_topic_secondary`: ('entry_level',) by 2 of 3 readings; also ('productivity',) (1)
- `tasks[1].arms[1].ai_role`: 'other' by 2 of 3 readings; also ai_as_counterpart (1)
- `tasks[2].arms[0].sample_population_type`: 'general_population' by 2 of 3 readings; also other (1)
- `tasks[2].arms[0].sample_expertise`: 'mixed' by 2 of 3 readings; also not_stated (1)
- `tasks[3].soc_major_group`: 3 readings, no majority: None (1), not_applicable (1), 27 (1)
- `tasks[3].task_structure`: None by 2 of 3 readings; also open_ended (1)
- `tasks[3].task_embodiment`: None by 2 of 3 readings; also remote (1)
- `tasks[3].arms[0].sample_expertise`: 'intermediate' by 2 of 3 readings; also novice (1)
- `tasks[3].arms[1].sample_expertise`: 'intermediate' by 2 of 3 readings; also novice (1)
- `tasks[3].arms[1].ai_role`: 'other' by 2 of 3 readings; also none (1)
- `tasks[3].arms[1].is_agentic`: False by 2 of 3 readings; also None (1)
- `tasks[4].arms[1].ai_measure`: 'observed_usage' by 2 of 3 readings; also experimental_access (1)
- `tasks[5].task_label`: 'translation' by 2 of 3 readings; also None (1)
- `tasks[5].soc_major_group`: '27' by 2 of 3 readings; also None (1)
- `tasks[5].task_structure`: 'open_ended' by 2 of 3 readings; also None (1)
- `tasks[5].task_embodiment`: 3 readings, no majority: None (1), co_present (1), remote (1)
- `tasks[6].arms[1].ai_role`: 'ai_prepares_inputs' by 2 of 3 readings; also ai_advice (1)
