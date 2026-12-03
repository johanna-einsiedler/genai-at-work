# Split extraction, a trial — The Algorithmic Hand: Investigating the Impact of Artificial Intelligence on Service Delivery, Customer Interactions, And Efficiency (nd12c383148a)

Four passes run 2026-12-03 01:01 with gemini-3.1-pro-preview, prompt version db533ee319+884c340cb8; 127,762 input and 91,305 output tokens, about $1.35. ✓ = the quote was found on its page (✗ not found). The abstract was withheld.

## a. What the paper estimates

### Tasks

| id | name | description | sample | quote |
|---|---|---|---|---|
| T1 | Transactional tasks in experiments | Simple, routine activities like balance queries in a lab/online experiment. | Lab/online experiment participants | p. 13 ✓ “While conversational tones and virtual avatars improved service quality and trust (β = 0.42, p<.001) for simple activities like balance queries” |
| T2 | Relational/Complex tasks in experiments | Emotionally intelligence-intensive scenarios like complaint resolution in a lab/online experiment. | Lab/online experiment participants | p. 13 ✓ “In complaint resolution scenarios, anthropomorphic interfaces without true empathy increased unhappiness (η² = 0.18, p<.01), reinforcing Phase 1 concerns about perceived inauthenticity.” |
| T3 | Overall operational service tasks | Pooled over Task 2a and Task 2b. Overall operational service tasks. | 6 partner organizations | p. 11 ✓ “This phase uses longitudinal operational data from partner organizations before and after AI installation.” |
| T4 | Routine service tasks | Routine, high-volume transactional service interactions. | 6 partner organizations | p. 15 ✓ “AI speeds up high-volume transactional services like bank loan processing from days to hours and retail first-contact resolution by 14%” |
| T5 | Contextual/Complex service tasks | Complex or ambiguous service interactions requiring contextual understanding. | 6 partner organizations | p. 13 ✓ “The decrease in First-Contact Resolution (FCR) for contextual difficulties (-15%), highly correlated with greater escalations (r =.78, p<.05), highlights AI's shortcomings in handling ambiguity.” |
| T6 | Social Media Sentiment Analysis | Sentiment analysis of social media discourse regarding AI service experiences. | Social media users | p. 13 ✓ “In social media sentiment analysis, non-native English speakers had considerably lower satisfaction scores (0.8 SD lower, p<.001), suggesting language or cultural biases in interaction design or NLP models.” |
| T7 | Transaction Log Audit | Audit of transaction logs to assess escalation rates across different demographic segments. | Customers of service organizations | p. 13 ✓ “Transaction log audits revealed greater escalation rates for lower-income ZIP codes (χ²(3) = 12.7, p<.01), suggesting algorithmic biases in problem-solving logic or resource allocation.” |
| T8 | Customer Survey | Cross-sectional survey assessing customer perceptions and trust regarding AI service interactions. | 1,247 survey respondents | p. 10 ✓ “A large-scale cross-sectional survey of a representative customer sample will supplement the experiments' causal clarity.” |
| T9 | Voice-based hotel booking | Voice-based hotel booking systems handling customer requests. | Non-native English speakers | p. 15 ✓ “voice-based hotel booking systems failed non-native English speakers three times the industry average.” |
| T10 | Case Study Document Review | Review of organizational documents regarding AI implementation. | 6 partner organizations | p. 13 ✓ “none of the case study businesses had performed comprehensive” |
| T11 | AI outcome state experiments | Lab and online experiments controlling the outcome state (success vs. failure) of AI service interactions to assess causal attributions. | Lab/online experiment participants | p. 10 ✓ “outcome state (success vs. failure) will be controlled in lab and online experiments.” |

### Arms

| id | tasks | reference | control type | label | got | sample | n | n printed in | quote |
|---|---|---|---|---|---|---|---|---|---|
| C | T1, T2 | yes | other_ai | Low Anthropomorphism AI | AI agent with low anthropomorphism | Lab/online experiment participants |  |  | p. 10 ✓ “Agent type (AI vs. human), AI design features (anthropomorphism, personalization, explanation transparency)... will be controlled in lab and online experiments.” |
| T1 | T1, T2 |  |  | High Anthropomorphism AI | AI agent with high anthropomorphism (conversational tones and virtual avatars) | Lab/online experiment participants |  |  | p. 13 ✓ “conversational tones and virtual avatars improved service quality and trust (β = 0.42, p<.001)” |
| C2 | T3, T4, T5 | yes | no_ai_prior | Pre-AI | Service delivery before AI installation | 6 partner organizations | 6 | p. 13 ✓ “Table 8: Operational Trade-offs Post-AI Implementation, Phase 3, n=6 Orgs” | p. 13 ✓ “Pre-AI Mean \| Post-AI Mean \| Change (%)” |
| T2 | T3, T4, T5 |  |  | Post-AI | Service delivery after AI installation | 6 partner organizations | 6 | p. 13 ✓ “Table 8: Operational Trade-offs Post-AI Implementation, Phase 3, n=6 Orgs” | p. 13 ✓ “Table 8: Operational Trade-offs Post-AI Implementation, Phase 3, n=6 Orgs” |
| C3 | T6 | yes | other | Native English speakers | Native English speakers using AI (implicit reference) | Social media users |  |  | p. 14 ✓ “Algorithmic Bias \| Social Media Sentiment \| Non-native speakers: ↓ Satisfaction (0.8 SD) p < .001” |
| T3 | T6 |  |  | Non-native English speakers | Non-native English speakers using AI | Social media users |  |  | p. 13 ✓ “suggesting language or cultural biases in interaction design or NLP models.” |
| C4 | T7 | yes | other | Higher-income ZIP codes | Higher-income ZIP codes (implicit reference) | Customers of service organizations |  |  | p. 14 ✓ “Transaction Log Audit \| Lower-income ZIPs: ↑ Escalation Rates \| χ² (3) = 12.7, p < .01” |
| T4 | T7 |  |  | Lower-income ZIP codes | Lower-income ZIP codes | Customers of service organizations |  |  | p. 13 ✓ “suggesting algorithmic biases in problem-solving logic or resource allocation.” |
| C5 | T8 | yes | none | Descriptive baseline | Implicit baseline for descriptive statistics | 1,247 survey respondents | 1247 | p. 14 ✓ “Customer Survey (n=1,247)” | p. 14 ✓ “Risk Domain \| Evidence Source \| Key Finding \| Significance \| Practical Implication” |
| T5 | T8 |  |  | AI handling sensitive data | AI handling sensitive data | 1,247 survey respondents | 1247 | p. 14 ✓ “Customer Survey (n=1,247)” | p. 13 ✓ “Despite organizational promises, 61% of surveyed customers distrusted AI handling sensitive data like medical information or financial details.” |
| C6 | T9 | yes | external_norm | Industry average | Industry average failure rate | Industry average |  |  | p. 15 ✓ “voice-based hotel booking systems failed non-native English speakers three times the industry average.” |
| T6 | T9 |  |  | Voice-based AI system | Voice-based hotel booking AI | Non-native English speakers |  |  | p. 15 ✓ “voice-based hotel booking systems failed non-native English speakers three times the industry average.” |
| C7 | T10 | yes | none | Baseline | Implicit baseline for descriptive statistics | 6 partner organizations | 6 | p. 14 ✓ “Case Study Doc Review (n=6)” | p. 14 ✓ “Governance Deficit \| Case Study Doc Review (n=6) \| 0 organizations performed pre-deployment Algorithmic Impact Assessments” |
| T7 | T10 |  |  | Organizational AI implementation | Organizational AI implementation | 6 partner organizations | 6 | p. 14 ✓ “Case Study Doc Review (n=6)” | p. 14 ✓ “This lack of proactive ethical risk assessment exposes the industry to biases and possible consequences” |
| C8 | T11 | yes | other_ai | AI Success | AI success scenario | Lab/online experiment participants |  |  | p. 13 ✓ “AI triumphs were generally attributed to algorithmic skill rather than organizational effort.” |
| T8 | T11 |  |  | AI Failure | AI failure scenario | Lab/online experiment participants |  |  | p. 13 ✓ “When AI systems failed, such as delivering false loan information, 82% of respondents blamed the business” |

### Outcomes

| id | measure | unit | better | class | kind | finding type | measured on | how measured | quote |
|---|---|---|---|---|---|---|---|---|---|
| O_Sat | Satisfaction Impact | β/η² | up | subjective |  | secondary_outcome | recipient | Self-reported satisfaction | p. 13 ✓ “Table 7: Shows how anthropomorphic design affects service perceptions. ... Satisfaction Impact (β/η²)” |
| O_Trust | Trust Impact | β/η² | up | subjective |  | secondary_outcome | recipient | Self-reported trust | p. 13 ✓ “Table 7: Shows how anthropomorphic design affects service perceptions. ... Trust Impact (β/η²)” |
| O_Resp | Average Response Time | hours | down | performance | duration | productivity_time | worker | Time to respond to interactions | p. 13 ✓ “Average Response Time 8.5 hours 5.35 hours -37% t(5) = 8.24, p < .001” |
| O_Cost | Cost per Interaction | $ | down | performance | other | other | worker | Cost calculated per customer interaction | p. 13 ✓ “Cost per Interaction $12.30 $8.73 -29% t(5) = 6.91, p < .001” |
| O_Cog | Senior Agent Cognitive Load | 1-10 scale | down | subjective |  | secondary_outcome | worker | Self-reported or assessed cognitive load for senior agents | p. 13 ✓ “Senior Agent Cognitive Load (1-10) 6.2 8.7 +40% t(5) = 5.12, p < .01” |
| O_FCR | First Contact Resolution | % | up | performance | pass_rate | productivity_quality | output | Share of tasks resolved on first contact | p. 11 ✓ “First Contact Resolution (FCR) rates, cost-per-interaction, inquiry volume handling capacity” |
| O_Sat_Score | Satisfaction scores | Standard Deviations (SD) | up | subjective |  | secondary_outcome | recipient | Sentiment analysis | p. 13 ✓ “non-native English speakers had considerably lower satisfaction scores (0.8 SD lower, p<.001)” |
| O_Escalation | Escalation Rates | % | down | performance | error_count | productivity_quality | output | Transaction logs | p. 13 ✓ “Transaction log audits revealed greater escalation rates for lower-income ZIP codes” |
| O_Distrust | Distrust AI with sensitive data | % | down | subjective |  | secondary_outcome | recipient | Customer Survey | p. 14 ✓ “Privacy Distrust \| Customer Survey (n=1,247) \| 61% distrust AI with sensitive data” |
| O_Fail | Failure rate | ratio | down | performance | error_count | productivity_quality | output | System logs/audit | p. 15 ✓ “voice-based hotel booking systems failed non-native English speakers three times the industry average.” |
| O_AIA | Performed pre-deployment Algorithmic Impact Assessments | count | up | behaviour |  | adoption_usage | worker | Document review | p. 14 ✓ “Governance Deficit \| Case Study Doc Review (n=6) \| 0 organizations performed pre-deployment Algorithmic Impact Assessments” |
| O_Blame | Blamed the business | % | neutral | subjective |  | secondary_outcome | recipient | Causal attributions reported by participants | p. 13 ✓ “When AI systems failed, such as delivering false loan information, 82% of respondents blamed the business” |

### Estimands

| id | task | arm vs ref | outcome | subgroup | horizon | contrast | estimand type | exhibits | statement | quote |
|---|---|---|---|---|---|---|---|---|---|---|
| Est_Sat_1a | T1 | T1 vs C | O_Sat | full sample |  | ai_variant |  | Table 7 | In Task_1a, T1 versus C1 on Satisfaction Impact. | p. 13 ✓ “Transactional (e.g., Balance Check) \| High \| +0.42 (β) \| +0.38 (β) \| p < .001” |
| Est_Trust_1a | T1 | T1 vs C | O_Trust | full sample |  | ai_variant |  | Table 7 | In Task_1a, T1 versus C1 on Trust Impact. | p. 13 ✓ “Transactional (e.g., Balance Check) \| High \| +0.42 (β) \| +0.38 (β) \| p < .001” |
| Est_Sat_1b | T2 | T1 vs C | O_Sat | full sample |  | ai_variant |  | Table 7 | In Task_1b, T1 versus C1 on Satisfaction Impact. | p. 13 ✓ “Relational/Complex (e.g., Complaint) \| High \| -0.25 (β) / η² = 0.18 \| -0.30 (β) / η² = 0.15 \| p < .01” |
| Est_Trust_1b | T2 | T1 vs C | O_Trust | full sample |  | ai_variant |  | Table 7 | In Task_1b, T1 versus C1 on Trust Impact. | p. 13 ✓ “Relational/Complex (e.g., Complaint) \| High \| -0.25 (β) / η² = 0.18 \| -0.30 (β) / η² = 0.15 \| p < .01” |
| Est_Resp | T3 | T2 vs C2 | O_Resp | full sample |  | pre_vs_post |  | Table 8 | In Task_2, T2 versus C2 on Average Response Time. | p. 13 ✓ “Time-series analysis showed 37% and 29% response time and cost reductions.” |
| Est_Cost | T3 | T2 vs C2 | O_Cost | full sample |  | pre_vs_post |  | Table 8 | In Task_2, T2 versus C2 on Cost per Interaction. | p. 13 ✓ “Time-series analysis showed 37% and 29% response time and cost reductions.” |
| Est_Cog | T3 | T2 vs C2 | O_Cog | full sample |  | pre_vs_post |  | Table 8 | In Task_2, T2 versus C2 on Senior Agent Cognitive Load. | p. 13 ✓ “senior agents had a 40% cognitive load when AI systems escalated difficult issues.” |
| Est_FCR_R | T4 | T2 vs C2 | O_FCR | full sample |  | pre_vs_post |  | Table 8 | In Task_2a, T2 versus C2 on First Contact Resolution. | p. 15 ✓ “retail first-contact resolution by 14%, but these benefits come with concerns.” |
| Est_FCR_C | T5 | T2 vs C2 | O_FCR | full sample |  | pre_vs_post |  | Table 8 | In Task_2b, T2 versus C2 on First Contact Resolution. | p. 13 ✓ “The decrease in First-Contact Resolution (FCR) for contextual difficulties (-15%)” |
| Est_Sat_3 | T6 | T3 vs C3 | O_Sat_Score | full sample |  | association |  | Table 9 | In Task_3, T3 versus C3 on Satisfaction scores. | p. 14 ✓ “Algorithmic Bias \| Social Media Sentiment \| Non-native speakers: ↓ Satisfaction (0.8 SD) p < .001” |
| Est_Esc_4 | T7 | T4 vs C4 | O_Escalation | full sample |  | association |  | Table 9 | In Task_4, T4 versus C4 on Escalation Rates. | p. 14 ✓ “Lower-income ZIPs: ↑ Escalation Rates χ² (3) = 12.7, p < .01” |
| Est_Distrust_5 | T8 | T5 vs C5 | O_Distrust | full sample |  | other |  | Table 9 | In Task_5, T5 versus C5 on Distrust AI with sensitive data. | p. 14 ✓ “Privacy Distrust \| Customer Survey (n=1,247) \| 61% distrust AI with sensitive data” |
| Est_Fail_6 | T9 | T6 vs C6 | O_Fail | full sample |  | vs_benchmark |  |  | In Task_6, T6 versus C6 on Failure rate. | p. 15 ✓ “voice-based hotel booking systems failed non-native English speakers three times the industry average.” |
| Est_AIA_7 | T10 | T7 vs C7 | O_AIA | full sample |  | other |  | Table 9 | In Task_7, T7 versus C7 on Performed pre-deployment Algorithmic Impact Assessments. | p. 14 ✓ “Governance Deficit \| Case Study Doc Review (n=6) \| 0 organizations performed pre-deployment Algorithmic Impact Assessments” |
| Est_Blame_8 | T11 | T8 vs C8 | O_Blame | full sample |  | ai_variant |  |  | In Task_8, T8 versus C8 on Blamed the business. | p. 13 ✓ “When AI systems failed, such as delivering false loan information, 82% of respondents blamed the business... AI triumphs were generally attributed to algorithmic skill” |

## b. The exhibits as printed

### Table 1 (p. 9) — Table 1: Integrated Theoretical Framework Core Constructs and Applications

Cells found on the page: 8/8 (table_cells).

| Theoretical Lens | Core Premises | Key Constructs Relevant to AI Service | Application to AI-Mediated Service |
|---|---|---|---|
| Service-Dominant (S -D) Logic (V argo & Lusch, 2004, 2016) | V alue is co -created through interactions; Service is the fundamental basis of exchange; Operant resources (knowledge, skills) are primary . | Value Co-Creation: Interaction processes, resource integration, contextual value. Operant Resources:  AI knowledge processing, customer knowledge/participation, employee skills. Service Ecosystem:  Actors, institutions, technology . | Examines how AI acts as an operant resource enabling new forms of co-creation (V argo & Lusch, 2016). Explores shifts in actor roles (customer, employee, AI) and resource integration dynamics. Analyzes how AI reshapes service ecosystems and institutional arrangements (e.g., trust mechanisms). |
| Technology Acceptance Model (TAM) & Extensions (UTAUT2) (Davis, 1989; V enkatesh et al., 2012) | Adoption/use driven by perceived usefulness (PU) and perceived ease of use (PEOU), moderated by social influence, facilitating conditions, etc. | Perceived Usefulness (PU): Efficiency , effectiveness, task accomplishment. Perceived Ease of Use (PEOU): Effortlessness, intuitiveness. Social Influence, Facilitating Conditions, Hedonic Motivation, Habit. | Predicts customer/employee adoption of AI interfaces (Venkatesh et al., 2012). Assesses how AI design featu res (e.g., anthropomorphism, transparency) influence PU/PEOU. Identifies barriers (e.g., cognitive load, lack of trust) impacting acceptance across different user segments and contexts (e.g., high -emotion vs. routine services). |
| Organizational Justice Theo ry (Distributive, Procedural, Interactional) (Colquitt, 2001; Greenberg, 1990) | Perceptions of fairness in outcomes (distributive), processes (procedural), and interpersonal treatment (interactional) drive attitudes and behaviors. | Distributive Justice:  Fairness of AI-driven outcomes/resource allocation (e.g., loan approval, service priority). Procedural Justice: Fairness of AI decision -making processes (transparency , consistency , bias, voice/control). Interactional Justice: Perceived respect, explanation adequacy in AI interactions. | Critical for evaluating ethical AI deployment (Colquitt, 2001). Analyzes how AI algorithms and interaction designs impact customer perceptions of fairness across justice dimensions (Greenberg, 1990). Explores links between ju stice violations and outcomes like trust erosion, dissatisfaction, and disengagement. Essential for bias mitigation strategies. |
| Resource-Based View (RBV) / Dynamic Capabilities (Barney , 1991; Teece et al., 1997) | Sustainable competitive advantage stems fro m valuable, rare, inimitable, and organizationally supported (VRIO) resources and the ability to reconfigure them. | AI as a Resource:  Technical capabilities, data assets. Complementary Capabilities: Data governance, AI talent, integration skills, change man agement, ethical governance structures. Dynamic Capabilities: Sensing (identifying AI opportunities), Seizing (implementing effectively), Transforming (adapting structures/processes). | Explores AI as a potential source of operational efficiency and competit ive advantage (Barney , 1991). Identifies the critical organizational resources and capabilities (beyond the technology itself) required for successful AI implementation and value capture (Teece et al., 1997). Examine how firms build and orchestrate these c apabilities to adapt to AI -driven service transformation. |

### Table 2 (p. 11) — Table 2: Phase 1 Phase 1 Qualitative Exploration data sources and focus

Cells found on the page: 3/3 (table_cells).

| Component | Participants/Sources | Primary Focus Areas | Analysis Approach |
|---|---|---|---|
| Customer Interviews | Purposive sample of diverse users of AI service interfaces; N≈40-50 | Perceptions of quality , interaction dynamics (trust, control), benefits/drawbacks, evolving expectations, and attribution of outcomes. | Thematic Analysis |
| Provider Interviews | Service managers, supervisors, AI specialists; N≈20-25 | Implementation of  drivers/challenges, observed impacts on customers & operations, workforce changes, ethical considerations, measurement approaches. | Thematic Analysis |
| Organizational Case Studies | 3-5 organizations (e.g., leading bank, retailer, travel provider) | Strategic rationale, technology integration, workflow design (human -AI collaboration), performance metrics, workforce adaptation, and ethical governance. | Within-case & Cross-case Thematic Synthesis |

### Table 3 (p. 11) — Table 3: Phase 2 Quantitative V alidation - Methods & Analysis

Cells found on the page: 0/0 (empty).

| Component | Method | Key V ariables & Measures | Primary Analysis Techniques | Objective |
|---|---|---|---|---|
| Experimental Studies | Lab/Online Experiments | IVs: Agent Type, AI Design (Anthropomorphism, Transparency , Personalization), Task Context (Complexity, Emotion). DVs: Quality Perceptions, Satisfaction, Trust, Ease of Use/Usefulness, Attributions, Intentions. | Multivariate Analysis of V ariance (MANOV A), Analysis of Covariance (ANCOV A), Mediation Analysis. | Establish causal links between AI features/context and customer outcomes. |
| Large-Scale Survey | Cross-Sectional Survey | Measured: AI Interaction Characteristics, Perceived Quality , Ease of Use, Usefulness, Social Presence, Cognitive Load, Attributions, Satisfaction, Trust, Intentions, Individual Traits. | Structural Equation Modeling (SEM), Multiple Regression, Moderation Analysis, Exploratory Factor Analysis (EFA)/Confirmatory Factor Analysis (CFA). | Test hypothesized relationships, measure effect sizes, identify moderating influences, and validate scales. |

### Table 4 (p. 12) — Table 4: Phase 3 Operational Efficiency Analysis - Data & Metrics

Cells found on the page: 1/1 (table_cells).

| Data Type | Sources | Key Metrics | Analysis Techniques | Objective |
|---|---|---|---|---|
| Longitudinal Operational Data | Partner organizations (archival records, system logs) | Time/Cost: Avg. Handle Time (AHT), First Contact Resolution (FCR), Cost -per-Interaction. Capacity: Inquiry V olume, Peak Load Capacity , Deflection Rate.  Agent Workload: Concurrent Interactions, Handling Time for Escalations, Task Complexity Shift. | Time-Series Analysis (e.g., ARIMA modeling), Paired t-tests, Difference-in-Differences, Correlation/Regression Analysis. | Quantify changes in efficiency metrics pre/post AI; Analyze correlations between implementation strategy and outcomes. |
| Supplemental Data | Manager Interviews/Surveys (Phase 1/2) | Qualitative insights on implementation strategy , workforce adjustments, unmeasured benefits/challenges. | Integration with quantitative findings. | Provide context for efficiency results, explain anomalies, and understand workforce implications. |

### Table 5 (p. 12) — Table 5: Phase 4 Social and Ethical Analysis—Data Integration and Focus

Cells found on the page: 3/3 (table_cells).

| Integrated Data Source | Contributing Phase | Key Ethical/Societal Insights | Analysis Approach |
|---|---|---|---|
| Qualitative Narratives | Phase 1 | Emergent concerns re: bias, privacy violations, opaque decisions, job displacement, fairness perceptions. | Thematic Synthesis + Ethical Framework Application (Beneficence, Non-maleficence, Autonomy , Justice) |
| Quantitative Customer Concerns | Phase 2 | Statistical patterns in distrust, negative attributions, perceived unfairness, and privacy sensitivity across demographics. | Correlation Analysis + Disparity Mapping |
| Organizational Implementation Data | Phase 3 | Observed workfo rce impacts, data usage practices, transparency gaps in deployment, bias mitigation efforts (or lack thereof). | Comparative Case Analysis + Ethical Impact Assessment |
| Systematic Literature Review | N/A | Contextualizing findings within broader ethical discourse , governance models, and societal impact research. | Conceptual Synthesis + Framework Integration |

### Table 6 (p. 13) — Table 6: Phase-wide Data Sources and Analytical Methods

Cells found on the page: 5/5 (table_cells).

| Phase | Primary Data Sources | Secondary Data Sources | Key Analytical Methods |
|---|---|---|---|
| Phase 1 (Qual) | Customer/Provider Interviews, Case Study Docs/Observations | Industry Reports, Prior Case Studies | Thematic Analysis (Inductive/Deductive Coding), Content Analysis, Cross-Case Synthesis (NVivo) |
| Phase 2 (Quant) | Experimental Data (Lab/Online), Large-Scale Survey Responses | V alidated Scale Libraries (Service, IS, Psych Literature) | MANOV A, ANCOV A, Multiple Regression, SEM (AMOS/SPSS), EFA/CFA, Mediation/Moderation Analysis |
| Phase 3 (Ops) | Longitudinal Org. Metrics (AHT, FCR, Cost, V olume, Deflection, Workload logs) | Internal Strategy Docs, Industry Benchmarks | Time-Series Analysis (ARIMA), Paired t -tests, Diff-in-Diffs, Correlation/Regression Analysis |
| Phase 4 (Ethical) | Integrated Findings from Phases 1-3 | Social Media Data, Online Reviews, Academic Literature | Ethical Framework Application, Thematic Synthesis, Disparity Mapping, Comparative Analysis, Impact Assessment Synthesis |

### Table 7 (p. 14) — Table 7: Shows how anthropomorphic design affects service perceptions.

Cells found on the page: 9/9 (table_cells).

| Task Type & Context | Anthropomorphism Level | Satisfaction Impact (β/η²) | Trust Impact (β/η²) | Significance |
|---|---|---|---|---|
| Transactional (e.g., Balance Check) | High | +0.42 (β) | +0.38 (β) | p < .001 |
| Transactional (e.g., Balance Check) | Low | +0.15 (β) | +0.10 (β) | p < .05 |
| Relational/Complex (e.g., Complaint) | High | -0.25 (β) / η² = 0.18 | -0.30 (β) / η ² = 0.15 | p < .01 |
| Relational/Complex (e.g., Complaint) | Low | Neutral (ns) | Neutral (ns) | ns |

### Table 8 (p. 14) — Table 8: Operational Trade-offs Post-AI Implementation, Phase 3, n=6 Orgs

Cells found on the page: 21/21 (table_cells).

| Performance Metric | Pre-AI Mean | Post-AI Mean | Change (%) | Statistical Significance |
|---|---|---|---|---|
| Average Response Time | 8.5 hours | 5.35 hours | -37% | t(5) = 8.24, p < .001 |
| Cost per Interaction | 12.30 | 8.73 | -29% | t(5) = 6.91, p < .001 |
| FCR - Routine Tasks | 78% | 92% | +14% | t(5) = 4.67, p < .01 |
| FCR - Contextual/Complex Tasks | 65% | 55% | -15% | t(5) = -3.82, p < .05 |
| Senior Agent Cognitive Load (1-10) | 6.2 | 8.7 | +40% | t(5) = 5.12, p < .01 |

### Table 9 (p. 15) — Table 9: Ethical Risks and Governance Deficits

Cells found on the page: 7/7 (table_cells).

| Risk Domain | Evidence Source | Key Finding | Significance | Practical Implication |
|---|---|---|---|---|
| Algorithmic Bias | Social Media Sentiment | Non-native speakers: ↓ Satisfaction (0.8 SD) | p < .001 | Exclusion risk in language/cultural interfaces |
| Algorithmic Bias | Transaction Log Audit | Lower-income ZIPs: ↑ Escalation Rates | χ² (3) = 12.7,  p < .01 | Potential bias in problem -solving logic or resource allocation |
| Privacy Distrust | Customer Survey (n=1,247) | 61% distrust AI with sensitive data | N/A (Descriptive %) | The gap between org promises and user perception/trust |
| Governance Deficit | Case Study Doc Review (n=6) | 0 organizations performed pre-deployment Algorithmic Impact Assessments | N/A (Qualitative Observation) | Lack of proactive ethical risk assessment exposes organizations to significant harm. |

### Figure 1 (p. 9) — Figure 1 depicts micro-level UX dynamics in AI services.

Psychological and cognitive elements influencing user experience with AI services

### Numbers stated in the text

- p. 4 ✓ “JPMorgan Chase uses conversational agents with natural language processing to reduce routine inquiry costs by 30% and improve fraud detection through real-time pattern analysis (van Doorn et al., 2017), whereas Mayo Clinic uses AI triage algorithms to predict mortality in emergency admissions.” — routine inquiry cost reduction via conversational agents
- p. 4 ✗ “These advancements highlight AI's defining paradox: the very mechanisms that enable extraordinary efficiency and predictive precision—for example, Amazon's recommendation engine, which generates 35% of its revenue through hyper -personalization—often risk undermining the relational foundations of service quality.” — Amazon revenue from recommendation engine
- p. 4 ✓ “Hilton's "Connie" AI concierge exhibits this, handling over 20,000 monthly client interactions, lowering front-desk burden by 45%, and quietly adjusting room preferences based on behavioral pattern identification (Huang & Rust, 2021).” — AI concierge interactions and front-desk burden reduction
- p. 4 ✓ “Despite 92% diagnosis accuracy, Cancer Research UK's diagnostic assistant upset patients by failing to contextualize existential anxieties during delicate chemotherapy talks or recognize the emotional weight of prognoses (Castelo et al., 2019).” — AI diagnosis accuracy
- p. 4 ✓ “The expected automation of 45% of service jobs by 2030 needs large-scale reskilling projects, as shown by Unilever's shift of call -center personnel to AI supervision experts educated in emotional escalation guidelines.” — expected automation of service jobs
- p. 5 ✓ “Netflix turns dependability into predic tive accuracy, resulting in 80% audience retention; and UPS transforms responsiveness into proactive intervention using dynamic rerouting algorithms.” — Netflix audience retention from predictive accuracy
- p. 5 ✓ “Stitch Fix exhibits the potential of hyper -relevance by integrating algorithmic analysis of over 85 anthropometric data points with human stylists to increase retention by 25% (Rust & Huang, 2014).” — retention increase from algorithmic analysis
- p. 5 ✓ “Limitations in emotional intelligence are equally important: Hilton's "Connie" robots misinterpreting guest sarcasm or healthcare chatbots perceiving patient suffering as informative inquiry, resulting in 40% escalation rates (Castelo et al., 2019), degrade confidence and empathy.” — escalation rates due to AI misinterpretation
- p. 6 ✓ “This asymmetry is evident when AI excels at structured tasks (e.g., resolving 85% of routine banking inquiries) but struggles profoundly with service ambiguities—emotional nuance, contextual improvisation, and unscripted problem-solving—as evidenced by banking chatbots escalating 40% of mortgage queries when confronted with indirect expressions of financial distress, such as "I'm drowning in payments" (Gnewuch et al., 2022).” — AI resolution of routine inquiries and escalation of mortgage queries
- p. 6 ✓ “Traditional metrics such as average service time (Chase, 1981) or first -contact resolution frequently mask a critical paradox: back -office operational gains (e.g., robotic process automation reducing transaction processing from 15 minutes to 90 seconds) frequently fail to translate into improved customer -perceived efficiency.” — transaction processing time reduction
- p. 7 ✓ “Automation can replace labor in rule-based jobs, such as conversational AI for questions, resulting in cost reductions and accuracy advantages of 30-50% (Frei et al., 2021).” — cost reductions and accuracy advantages from automation
- p. 7 ✓ “Poorly linked systems cause operational dissonance, as demonstrated by Bank of America's Erica chatbot, which requires 43% of customers to repeat requests despite processing efficiency, increasing system effort.” — customers repeating requests to chatbot
- p. 7 ✓ “Cloud platforms exceed traditional capacity restrictions (for example, Amtrak's "Julie" AI handles over 5 million simultaneou s interactions).” — concurrent interactions handled by Amtrak's AI
- p. 7 ✓ “Vulnerabilities are stark: Clearview AI's non -consensual facial scraping and the Equifax incident, w hich exposed 147 million records, highlight systemic vulnerabilities.” — records exposed in Equifax incident
- p. 7 ✓ “AI's impact goes much beyond job displacement figures (for example, McKinsey 2017 estimates that 45 million US workers could be displaced by 2030).” — estimated displaced workers by 2030
- p. 8 ✓ “Current legislation (e.g., the EU AI Act) frequently fails systemically , as evidenced by Australia's "robodebt" debacle, which harmed 470,000 vulnerable Austra lians through unaccountable automation.” — vulnerable Australians harmed by robodebt automation
- p. 8 ✓ “Clearview AI's non -consensual facial scraping reveals how biometric databases are becoming surveillance arsenals, while the Equifax breach, which exposed 147 million records, highlights the catastrophic consequences of centralized data.” — records exposed in Equifax breach
- p. 8 ✓ “According to McKinsey Global Institute, AI will affect 45 million jobs in the United States by 2030.” — jobs affected by AI by 2030
- p. 8 ✓ “The deeper crisis is the polarization between "augmented" professionals (e.g., physicians using AI diagnostics) and "replaced" workers in routine roles ( e.g., call centers displaced by chatbots), which risk creating "algorithmic castes" and undervaluing human capabilities, as seen in Walmart's automation of 7,000 accounting jobs.” — accounting jobs automated at Walmart
- p. 8 ✓ “Current legislation (e.g., the EU AI Act) frequently ignores syste mic concerns, as demonstrated by Australia's "robodebt" debacle, which harmed 470,000 vulnerable Australians.” — Australians harmed by robodebt debacle
- p. 11 ✓ “Semi-structured interviews will be conducted with a wide group of customers (N≈40 -50) who have dealt with AI -powered service systems in retail banking, e -commerce, and travel.” — customer interview sample size
- p. 11 ✓ “In parallel, interview s with service managers, frontline supervisors, and AI implementation specialists (N≈20-25) examine organizational incentives, implementation challenges, customer and operational implications, workforce adaptation techniques, and ethical considerations.” — provider interview sample size
- p. 11 ✓ “These individual insights will be supplemented by extensive case studies of 3 -5 innovative AI implementation firms.” — number of case study firms
- p. 14 ✓ “While conversational tones and virtual avatars improved service quality and trust (β = 0.42, p<.001) for simple activities like balance queries, they failed in emotionally intellige nce-intensive scenarios.” — improvement in service quality and trust from virtual avatars
- p. 14 ✓ “In complaint resolution scenarios, anthropomorphic interfaces without true empathy increased unhappiness (η² = 0.18, p<.01), reinforcing Phase 1 concerns about perceived inauthenticity .” — increased unhappiness from anthropomorphic interfaces
- p. 14 ✓ “Structural equation modeling (SEM) of 1,247 survey data revealed psychological pathways.” — survey sample size
- p. 14 ✓ “PEOU, a potent mediator, directly links interface design to customer happiness (β = 0.67, p<.001).” — effect of PEOU on customer happiness
- p. 14 ✓ “Conversely , Cognitive Load significantly hindered trust building (β = -0.29, p<.01).” — effect of cognitive load on trust
- p. 14 ✓ “When AI systems failed, such as delivering false loan information, 82% of respondents blamed the business ("poor training," "choosing a bad system").” — respondents blaming business for AI failures
- p. 14 ✓ “Time-series analysis showed 37% and 29% response time and cost reductions.” — response time and cost reductions
- p. 14 ✓ “The decrease in First-Contact Resolution (FCR) for contextual difficulties (-15%), highly correlated with greater escalations (r =.78, p<.05), highlights AI's shortcomings in handling ambiguity .” — decrease in FCR for complex difficulties
- p. 14 ✓ “Junior staff had less cognitive strain when routine jobs were automated, but senior agents had a 40% cognitive load when AI systems escalated difficult issues.” — senior agent cognitive load increase
- p. 14 ✓ “In social media sentiment analysis, non-native English speakers had considerably lower satisfaction scores (0.8 SD lower, p<.001), suggesting language or cultural biases in interaction design or NLP models.” — lower satisfaction among non-native English speakers
- p. 14 ✓ “Transaction log audits revealed greater escalation rates for lower-income ZIP codes (χ²(3) = 12.7, p<.01), suggesting algorithmic biases in problem-solving logic or resource allocation.” — escalation rates for lower-income ZIP codes
- p. 14 ✓ “Despite organizational promises, 61% of surveyed customers distrusted AI handling sensitive data like medical information or financial details.” — customers distrusting AI with sensitive data
- p. 15 ✓ “This framework reveals how AI design features (anthropomorphism, transparency) interact with psychological mediators (β = -0.29, p<.01) and attribution patterns to influence service outcomes, as shown by structural equation modeling and experimental data (Table 2).” — interaction of AI design and psychological mediators
- p. 15 ✓ “Second, we reveal fundamental hu man-AI dynamics asymmetries that change service theory. Phase 2 showed that 82% of consumers blamed organizations (not algorithms) for failures and technology for successes, challenging Attribution Theory (Weiner, 1985) in service recovery.” — consumers blaming organizations for AI failures
- p. 15 ✓ “Phase 3's discovery of skill -biased workload polarization (+40% cognitive load for senior agents handling escalations) extends Resource-Based View theory (Barney, 1991) by showing how AI augments human capital value rather than displaces it, which has major implications for service workforce evolution.” — skill-biased workload polarization effect
- p. 15 ✓ “Measurements of algorithmic fairness include a 0.8 standard deviation satisfaction gap for non -native speakers and a significant escalation bias in low -income ZIP codes (χ²  (3) = 12.7, p<.01, Table 4).” — algorithmic fairness disparities
- p. 15 ✓ “The 61% skepticism in AI managing  sensitive data operationalizes privacy-risk levels not in the current literature.” — skepticism in AI managing sensitive data
- p. 15 ✓ “Use anthropomorphic interfaces for transactional tasks to improve satisfaction (β = 0.42), and minimalist designs for relational contexts to avoid the "uncanny valley" of perceived inauthenticity (Table 7).” — effect of anthropomorphism on satisfaction
- p. 15 ✓ “Effective cognitive load mitigation involves evidence -based interface designs, like progressive disclosure systems that reduce mental effort (β = -0.29 impact on trust).” — impact of mental effort reduction on trust
- p. 15 ✓ “Given the 15% FCR drop in complex scenarios, AI deployment should emphasize regular transactions where first -contact resolution increased +14% post -implementation and leave contextual jobs to human specialists.” — change in first-contact resolution
- p. 15 ✓ “Performance measures must include related task satisfaction and cognitive load indices to pres erve experience beyond efficiency benefits (37% response time decrease).” — response time decrease
- p. 16 ✓ “AI is context-sensitive and requires careful calibration, as shown by the variation in satisfaction metrics (up to 0.8 SD across demographic segments) and operational efficiency gains (37% in standardized tasks versus negligible gains in complex consultations).” — variation in satisfaction metrics and efficiency gains
- p. 16 ✓ “AI spee ds up high -volume transactional services like bank loan processing from days to hours and retail first -contact resolution by 14%, but these benefits come with concerns.” — increase in retail first-contact resolution
- p. 16 ✓ “Attribution asymmetries generate unparalleled reputational vulnerabilities, as 82% of c onsumers blame organizations rather than algorithms when conversational AI misdiagnoses insurance claims, despite specific disclaimers.” — consumers blaming organizations for AI misdiagnosis
- p. 16 ✓ “The polarization effect distributed cognitive labor unevenly throughout service workforces; senior healthcare agents had a 40% higher mental burden when treating AI-referred difficult patient cases, while junior personnel reported critical thinking skill atrophy .” — higher mental burden for senior healthcare agents
- p. 16 ✓ “Most importantly , our algorithmic audits showed that mortgage approval algorithms systematically disadvantaged a pplicants from historically redlined neighborhoods despite neutral inputs, and voice -based hotel booking systems failed non -native English speakers three times the industry average.” — failure rate for non-native English speakers

## c. The estimates mapped to the estimands

### Est_Sat_1a — In Task_1a, T1 versus C1 on Satisfaction Impact.

*No estimate mapped.*

### Est_Trust_1a — In Task_1a, T1 versus C1 on Trust Impact.

*No estimate mapped.*

### Est_Sat_1b — In Task_1b, T1 versus C1 on Satisfaction Impact.

*No estimate mapped.*

### Est_Trust_1b — In Task_1b, T1 versus C1 on Trust Impact.

*No estimate mapped.*

### Est_Resp — In Task_2, T2 versus C2 on Average Response Time.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Est_Resp_1 | main | Table 8, col Change (%), row Average Response Time | Pre-post difference | 6 | 8.5 |  | 6 | 5.35 |  | 6 | -37% | -37 | percent_change | percent |  |  |  | p < .001 | t(5) = 8.24 |  | p. 14 ✓ “Average Response Time 8.5 hours 5.35 hours -37% t(5) = 8.24, p < .001” | p. 14 ✓ “Time-series analysis showed 37% and 29% response time and cost reductions.” |

*Why Est_Resp_1 is the main estimate:* Main operational effect reported in the results section.

### Est_Cost — In Task_2, T2 versus C2 on Cost per Interaction.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Est_Cost_1 | main | Table 8, col Change (%), row Cost per Interaction | Pre-post difference | 6 | 12.3 |  | 6 | 8.73 |  | 6 | -29% | -29 | percent_change | percent |  |  |  | p < .001 | t(5) = 6.91 |  | p. 14 ✓ “Cost per Interaction 12.30 8.73 -29% t(5) = 6.91, p < .001” | p. 14 ✓ “Time-series analysis showed 37% and 29% response time and cost reductions.” |

*Why Est_Cost_1 is the main estimate:* Main operational effect reported in the results section.

### Est_Cog — In Task_2, T2 versus C2 on Senior Agent Cognitive Load.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Est_Cog_1 | main | Table 8, col Change (%), row Senior Agent Cognitive Load (1-10) | Pre-post difference | 6 | 6.2 |  | 6 | 8.7 |  | 6 | +40% | 40 | percent_change | percent |  |  |  | p < .01 | t(5) = 5.12 |  | p. 14 ✓ “Senior Agent Cognitive Load (1-10) 6.2 8.7 +40% t(5) = 5.12, p < .01” | p. 14 ✓ “senior agents had a 40% cognitive load when AI systems escalated difficult issues.” |

*Why Est_Cog_1 is the main estimate:* Main operational effect reported in the results section.

### Est_FCR_R — In Task_2a, T2 versus C2 on First Contact Resolution.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Est_FCR_R_1 | main | Table 8, col Change (%), row FCR - Routine Tasks | Pre-post difference. Means printed in percent, effect is in percentage points but labelled as % | 6 | 78.0 |  | 6 | 92.0 |  | 6 | +14% | 14 | mean_difference | percentage points |  |  |  | p < .01 | t(5) = 4.67 |  | p. 14 ✓ “FCR - Routine Tasks 78% 92% +14% t(5) = 4.67, p < .01” | p. 15 ✓ “where first -contact resolution increased +14% post -implementation” |

*Why Est_FCR_R_1 is the main estimate:* Main operational effect reported in the results section.

### Est_FCR_C — In Task_2b, T2 versus C2 on First Contact Resolution.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Est_FCR_C_1 | main | Table 8, col Change (%), row FCR - Contextual/Complex Tasks | Pre-post difference. Means printed in percent, effect is in percentage points but labelled as % | 6 | 65.0 |  | 6 | 55.0 |  | 6 | -15% | -15 | mean_difference | percentage points |  |  |  | p < .05 | t(5) = -3.82 |  | p. 14 ✓ “FCR - Contextual/Complex Tasks 65% 55% -15% t(5) = -3.82, p < .05” | p. 14 ✓ “The decrease in First-Contact Resolution (FCR) for contextual difficulties (-15%)” |

*Why Est_FCR_C_1 is the main estimate:* Main operational effect reported in the results section.

### Est_Sat_3 — In Task_3, T3 versus C3 on Satisfaction scores.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Est_Sat_3_1 | main | Table 9, col Key Finding, row Algorithmic Bias | Difference in standard deviations |  |  |  |  |  |  |  | ↓ Satisfaction (0.8 SD) | -0.8 | standardized_difference | SDs |  |  |  | p < .001 |  |  | p. 15 ✓ “Algorithmic Bias Social Media Sentiment Non-native speakers: ↓ Satisfaction (0.8 SD) p < .001” | p. 14 ✓ “non-native English speakers had considerably lower satisfaction scores (0.8 SD lower, p<.001)” |

*Why Est_Sat_3_1 is the main estimate:* Main finding reported for sentiment analysis bias.

### Est_Esc_4 — In Task_4, T4 versus C4 on Escalation Rates.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Est_Esc_4_1 | main | Table 9, col Key Finding, row Algorithmic Bias | Chi-square test of association |  |  |  |  |  |  |  |  |  |  |  |  |  |  | p < .01 | χ² (3) = 12.7 |  | p. 15 ✓ “Algorithmic Bias Transaction Log Audit Lower-income ZIPs: ↑ Escalation Rates χ² (3) = 12.7, p < .01” | p. 14 ✓ “Transaction log audits revealed greater escalation rates for lower-income ZIP codes (χ²(3) = 12.7, p<.01)” |

*Why Est_Esc_4_1 is the main estimate:* Main outcome for escalation audit showing bias.

### Est_Distrust_5 — In Task_5, T5 versus C5 on Distrust AI with sensitive data.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Est_Distrust_5_1 | main | Table 9, col Key Finding, row Privacy Distrust | Descriptive percentage | 1247 |  |  | 1247 | 61.0 |  | 1247 |  |  |  |  |  |  |  |  |  |  | p. 15 ✓ “Privacy Distrust Customer Survey (n=1,247) 61% distrust AI with sensitive data N/A (Descriptive %)” | p. 14 ✓ “61% of surveyed customers distrusted AI handling sensitive data like medical information or financial details.” |

*Why Est_Distrust_5_1 is the main estimate:* Descriptive finding highlighted in the ethical synthesis.

### Est_Fail_6 — In Task_6, T6 versus C6 on Failure rate.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Est_Fail_6_1 | main | text | Ratio compared to industry average |  |  |  |  |  |  |  | three times | 3.0 | ratio | times |  |  |  |  |  |  | p. 16 ✓ “voice-based hotel booking systems failed non-native English speakers three times the industry average.” |  |

*Why Est_Fail_6_1 is the main estimate:* Reported in text as a key finding of algorithmic bias.

### Est_AIA_7 — In Task_7, T7 versus C7 on Performed pre-deployment Algorithmic Impact Assessments.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Est_AIA_7_1 | main | Table 9, col Key Finding, row Governance Deficit | Descriptive count | 6 |  |  | 6 | 0.0 |  | 6 |  |  |  |  |  |  |  |  |  |  | p. 15 ✓ “Governance Deficit Case Study Doc Review (n=6) 0 organizations performed pre-deployment Algorithmic Impact Assessments” | p. 13 ✓ “none of the case study businesses had performed comprehensive” |

*Why Est_AIA_7_1 is the main estimate:* Key descriptive finding identifying a governance void.

### Est_Blame_8 — In Task_8, T8 versus C8 on Blamed the business.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Est_Blame_8_1 | main | text | Descriptive percentage |  |  |  |  | 82.0 |  |  |  |  |  |  |  |  |  |  |  |  | p. 14 ✓ “When AI systems failed, such as delivering false loan information, 82% of respondents blamed the business” |  |

*Why Est_Blame_8_1 is the main estimate:* Main descriptive finding characterizing attribution asymmetry.

### Estimands without a number

- Est_Sat_1a: Table 7 prints coefficients for High and Low anthropomorphism separately compared to a baseline, but not the direct contrast between them (High vs Low).
- Est_Trust_1a: Table 7 prints coefficients for High and Low anthropomorphism separately compared to a baseline, but not the direct contrast between them (High vs Low).
- Est_Sat_1b: Table 7 prints coefficients for High and Low anthropomorphism separately compared to a baseline, but not the direct contrast between them (High vs Low).
- Est_Trust_1b: Table 7 prints coefficients for High and Low anthropomorphism separately compared to a baseline, but not the direct contrast between them (High vs Low).

### Effect estimates in the exhibits that belong to no estimand

- Table 7, row Transactional (e.g., Balance Check) High, column Satisfaction Impact (β/η²): Impact of high anthropomorphism on satisfaction in transactional tasks vs baseline.
- Table 7, row Transactional (e.g., Balance Check) High, column Trust Impact (β/η²): Impact of high anthropomorphism on trust in transactional tasks vs baseline.
- Table 7, row Transactional (e.g., Balance Check) Low, column Satisfaction Impact (β/η²): Impact of low anthropomorphism on satisfaction in transactional tasks vs baseline.
- Table 7, row Transactional (e.g., Balance Check) Low, column Trust Impact (β/η²): Impact of low anthropomorphism on trust in transactional tasks vs baseline.
- Table 7, row Relational/Complex (e.g., Complaint) High, column Satisfaction Impact (β/η²): Impact of high anthropomorphism on satisfaction in relational tasks vs baseline.
- Table 7, row Relational/Complex (e.g., Complaint) High, column Trust Impact (β/η²): Impact of high anthropomorphism on trust in relational tasks vs baseline.
- Table 7, row Relational/Complex (e.g., Complaint) Low, column Satisfaction Impact (β/η²): Impact of low anthropomorphism on satisfaction in relational tasks vs baseline.
- Table 7, row Relational/Complex (e.g., Complaint) Low, column Trust Impact (β/η²): Impact of low anthropomorphism on trust in relational tasks vs baseline.

## d. Study, task and arm variables

| field | value |
|---|---|
| scale | "micro" (p. 10 ✓) |
| research_design | "lab_rct" (p. 10 ✓) |
| identification_strategy | "random_assignment" (p. 10 ✓) |
| experimental_design | "across_person" (p. 10 ✓) |
| unit_of_analysis | "individual" (p. 2 ✓) |
| data_source | ["experimental_data", "worker_household_survey", "private_admin_data", "online_platform_data"] (p. 12 ✓) |
| period_start_year | null |
| period_start_month | null |
| period_end_year | null |
| period_end_month | null |
| sample_size | -1 (p. 10 ✓) |
| preregistered | "not_stated" |
| preregistration_id | null |
| also_reported_in | null |
| incentivized | "not_stated" |
| focus_topic | "other" [proposed: service delivery] (p. 1 ✓) |
| focus_topic_secondary | ["inequality", "productivity"] (p. 4 ✓) |
| focus_dimension | ["supply"] (p. 10 ✓) |
| study_notes | "Mixed methods paper containing experiments, organizational data, and surveys." |

### Task T1

| field | value |
|---|---|
| task_id | "T1" |
| task_name | "Transactional tasks" |
| task_label | "finding_information" (p. 12 ✓) |
| soc_major_group | "not_applicable" (p. 12 ✓) |
| task_structure | "closed" (p. 12 ✓) |
| task_embodiment | "remote" (p. 12 ✗) |
| task_notes | "Participants acted as customers receiving service." |

**Arm C**

| field | value |
|---|---|
| arm_id | "C" |
| arm_label | "Low Anthropomorphism AI" |
| is_baseline | true |
| control_type | "other_ai" (p. 10 ✓) |
| sample_population | "Lab/online experiment participants" (p. 10 ✓) |
| sample_population_type | "general_population" (p. 10 ✓) |
| sample_expertise | "novice" (p. 10 ✓) |
| sample_representativeness | "non_representative_sample" (p. 10 ✓) |
| countries | ["online, unspecified"] (p. 10 ✓) |
| n_arm | null (p. 10 ✓) |
| arm_description | "AI agent with low anthropomorphism" (p. 10 ✓) |
| arm_notes | null |
| ai_model | null |
| ai_role | "ai_as_counterpart" (p. 13 ✓) |
| ai_use_required | "required" (p. 10 ✓) |
| is_agentic | true (p. 15 ✓) |
| ai_measure | "experimental_access" (p. 10 ✓) |

**Arm T1**

| field | value |
|---|---|
| arm_id | "T1" |
| arm_label | "High Anthropomorphism AI" |
| is_baseline | false |
| control_type | null (p. 13 ✓) |
| sample_population | "Lab/online experiment participants" (p. 10 ✓) |
| sample_population_type | "general_population" (p. 10 ✓) |
| sample_expertise | "novice" (p. 10 ✓) |
| sample_representativeness | "non_representative_sample" (p. 10 ✓) |
| countries | ["online, unspecified"] (p. 10 ✓) |
| n_arm | null (p. 13 ✓) |
| arm_description | "AI agent with high anthropomorphism (conversational tones and virtual avatars)" (p. 13 ✓) |
| arm_notes | null |
| ai_model | null |
| ai_role | "ai_as_counterpart" (p. 13 ✓) |
| ai_use_required | "required" (p. 10 ✓) |
| is_agentic | true (p. 13 ✓) |
| ai_measure | "experimental_access" (p. 10 ✓) |

### Task T2

| field | value |
|---|---|
| task_id | "T2" |
| task_name | "Relational/Complex tasks" |
| task_label | "analytical_problem_solving" (p. 12 ✓) |
| soc_major_group | "not_applicable" (p. 12 ✓) |
| task_structure | "open_ended" (p. 13 ✓) |
| task_embodiment | "remote" (p. 12 ✗) |
| task_notes | "Participants acted as customers receiving service." |

**Arm C**

| field | value |
|---|---|
| arm_id | "C" |
| arm_label | "Low Anthropomorphism AI" |
| is_baseline | true |
| control_type | "other_ai" (p. 10 ✓) |
| sample_population | "Lab/online experiment participants" (p. 10 ✓) |
| sample_population_type | "general_population" (p. 10 ✓) |
| sample_expertise | "novice" (p. 10 ✓) |
| sample_representativeness | "non_representative_sample" (p. 10 ✓) |
| countries | ["online, unspecified"] (p. 10 ✓) |
| n_arm | null (p. 10 ✓) |
| arm_description | "AI agent with low anthropomorphism" (p. 10 ✓) |
| arm_notes | null |
| ai_model | null |
| ai_role | "ai_as_counterpart" (p. 13 ✓) |
| ai_use_required | "required" (p. 10 ✓) |
| is_agentic | true (p. 15 ✓) |
| ai_measure | "experimental_access" (p. 10 ✓) |

**Arm T1**

| field | value |
|---|---|
| arm_id | "T1" |
| arm_label | "High Anthropomorphism AI" |
| is_baseline | false |
| control_type | null (p. 13 ✓) |
| sample_population | "Lab/online experiment participants" (p. 10 ✓) |
| sample_population_type | "general_population" (p. 10 ✓) |
| sample_expertise | "novice" (p. 10 ✓) |
| sample_representativeness | "non_representative_sample" (p. 10 ✓) |
| countries | ["online, unspecified"] (p. 10 ✓) |
| n_arm | null (p. 13 ✓) |
| arm_description | "AI agent with high anthropomorphism (conversational tones and virtual avatars)" (p. 13 ✓) |
| arm_notes | null |
| ai_model | null |
| ai_role | "ai_as_counterpart" (p. 13 ✓) |
| ai_use_required | "required" (p. 10 ✓) |
| is_agentic | true (p. 13 ✓) |
| ai_measure | "experimental_access" (p. 10 ✓) |

### Task T3

| field | value |
|---|---|
| task_id | "T3" |
| task_name | "Overall operational service tasks" |
| task_label | null |
| soc_major_group | "43" (p. 13 ✓) |
| task_structure | "open_ended" (p. 11 ✗) |
| task_embodiment | "remote" (p. 11 ✓) |
| task_notes | "General work bundle of operational service metrics." |

**Arm C2**

| field | value |
|---|---|
| arm_id | "C2" |
| arm_label | "Pre-AI" |
| is_baseline | true |
| control_type | "no_ai_prior" (p. 13 ✓) |
| sample_population | "Partner organizations" (p. 11 ✓) |
| sample_population_type | "professionals_in_domain" (p. 11 ✓) |
| sample_expertise | "expert" (p. 13 ✓) |
| sample_representativeness | "non_representative_sample" (p. 11 ✓) |
| countries | ["online, unspecified"] (p. 11 ✓) |
| n_arm | 6 (p. 13 ✓) |
| arm_description | "Service delivery before AI installation" (p. 13 ✓) |
| arm_notes | null |
| ai_model | null |
| ai_role | "none" (p. 13 ✗) |
| ai_use_required | null |
| is_agentic | null |
| ai_measure | null |

**Arm T2**

| field | value |
|---|---|
| arm_id | "T2" |
| arm_label | "Post-AI" |
| is_baseline | false |
| control_type | null (p. 13 ✓) |
| sample_population | "Partner organizations" (p. 11 ✓) |
| sample_population_type | "professionals_in_domain" (p. 11 ✓) |
| sample_expertise | "expert" (p. 13 ✓) |
| sample_representativeness | "non_representative_sample" (p. 11 ✓) |
| countries | ["online, unspecified"] (p. 11 ✓) |
| n_arm | 6 (p. 13 ✓) |
| arm_description | "Service delivery after AI installation" (p. 13 ✓) |
| arm_notes | null |
| ai_model | null |
| ai_role | "ai_acts_human_oversees" (p. 13 ✓) |
| ai_use_required | "required" (p. 11 ✓) |
| is_agentic | true (p. 13 ✓) |
| ai_measure | "adoption" (p. 11 ✓) |

### Task T4

| field | value |
|---|---|
| task_id | "T4" |
| task_name | "Routine service tasks" |
| task_label | "other" [proposed: routine customer service] (p. 13 ✓) |
| soc_major_group | "43" (p. 13 ✓) |
| task_structure | "closed" (p. 13 ✓) |
| task_embodiment | "remote" (p. 13 ✓) |
| task_notes | "Subset of operational tasks." |

**Arm C2**

| field | value |
|---|---|
| arm_id | "C2" |
| arm_label | "Pre-AI" |
| is_baseline | true |
| control_type | "no_ai_prior" (p. 13 ✓) |
| sample_population | "Partner organizations" (p. 11 ✓) |
| sample_population_type | "professionals_in_domain" (p. 11 ✓) |
| sample_expertise | "intermediate" (p. 13 ✓) |
| sample_representativeness | "non_representative_sample" (p. 11 ✓) |
| countries | ["online, unspecified"] (p. 11 ✓) |
| n_arm | 6 (p. 13 ✓) |
| arm_description | "Service delivery before AI installation" (p. 13 ✓) |
| arm_notes | null |
| ai_model | null |
| ai_role | "none" (p. 13 ✗) |
| ai_use_required | null |
| is_agentic | null |
| ai_measure | null |

**Arm T2**

| field | value |
|---|---|
| arm_id | "T2" |
| arm_label | "Post-AI" |
| is_baseline | false |
| control_type | null (p. 13 ✓) |
| sample_population | "Partner organizations" (p. 11 ✓) |
| sample_population_type | "professionals_in_domain" (p. 11 ✓) |
| sample_expertise | "intermediate" (p. 13 ✓) |
| sample_representativeness | "non_representative_sample" (p. 11 ✓) |
| countries | ["online, unspecified"] (p. 11 ✓) |
| n_arm | 6 (p. 13 ✓) |
| arm_description | "Service delivery after AI installation" (p. 13 ✓) |
| arm_notes | null |
| ai_model | null |
| ai_role | "ai_acts_human_oversees" (p. 13 ✓) |
| ai_use_required | "required" (p. 13 ✓) |
| is_agentic | true (p. 13 ✓) |
| ai_measure | "adoption" (p. 11 ✓) |

### Task T5

| field | value |
|---|---|
| task_id | "T5" |
| task_name | "Contextual/Complex service tasks" |
| task_label | "analytical_problem_solving" (p. 13 ✓) |
| soc_major_group | "43" (p. 13 ✓) |
| task_structure | "open_ended" (p. 13 ✗) |
| task_embodiment | "remote" (p. 13 ✓) |
| task_notes | "Subset of operational tasks handling difficult issues." |

**Arm C2**

| field | value |
|---|---|
| arm_id | "C2" |
| arm_label | "Pre-AI" |
| is_baseline | true |
| control_type | "no_ai_prior" (p. 13 ✓) |
| sample_population | "Partner organizations" (p. 11 ✓) |
| sample_population_type | "professionals_in_domain" (p. 11 ✓) |
| sample_expertise | "expert" (p. 13 ✓) |
| sample_representativeness | "non_representative_sample" (p. 11 ✓) |
| countries | ["online, unspecified"] (p. 11 ✓) |
| n_arm | 6 (p. 13 ✓) |
| arm_description | "Service delivery before AI installation" (p. 13 ✓) |
| arm_notes | null |
| ai_model | null |
| ai_role | "none" (p. 13 ✗) |
| ai_use_required | null |
| is_agentic | null |
| ai_measure | null |

**Arm T2**

| field | value |
|---|---|
| arm_id | "T2" |
| arm_label | "Post-AI" |
| is_baseline | false |
| control_type | null (p. 13 ✓) |
| sample_population | "Partner organizations" (p. 11 ✓) |
| sample_population_type | "professionals_in_domain" (p. 11 ✓) |
| sample_expertise | "expert" (p. 13 ✓) |
| sample_representativeness | "non_representative_sample" (p. 11 ✓) |
| countries | ["online, unspecified"] (p. 11 ✓) |
| n_arm | 6 (p. 13 ✓) |
| arm_description | "Service delivery after AI installation" (p. 13 ✓) |
| arm_notes | null |
| ai_model | null |
| ai_role | "ai_acts_human_oversees" (p. 13 ✓) |
| ai_use_required | "required" (p. 13 ✓) |
| is_agentic | true (p. 13 ✓) |
| ai_measure | "adoption" (p. 11 ✓) |

### Task T6

| field | value |
|---|---|
| task_id | "T6" |
| task_name | "Social Media Sentiment Analysis" |
| task_label | null |
| soc_major_group | "not_applicable" (p. 13 ✓) |
| task_structure | null |
| task_embodiment | null |
| task_notes | "Programme or market result entry." |

**Arm C3**

| field | value |
|---|---|
| arm_id | "C3" |
| arm_label | "Native English speakers" |
| is_baseline | true |
| control_type | "other" (p. 14 ✓) |
| sample_population | "Social media users" (p. 13 ✓) |
| sample_population_type | "general_population" (p. 13 ✓) |
| sample_expertise | "not_applicable" (p. 13 ✓) |
| sample_representativeness | "non_representative_sample" (p. 13 ✓) |
| countries | ["online, unspecified"] (p. 13 ✓) |
| n_arm | null (p. 14 ✓) |
| arm_description | "Native English speakers using AI (implicit reference)" (p. 14 ✓) |
| arm_notes | null |
| ai_model | null |
| ai_role | "other" [proposed: users sharing sentiment online] (p. 13 ✓) |
| ai_use_required | "not_stated" |
| is_agentic | null |
| ai_measure | "observed_usage" (p. 13 ✓) |

**Arm T3**

| field | value |
|---|---|
| arm_id | "T3" |
| arm_label | "Non-native English speakers" |
| is_baseline | false |
| control_type | null (p. 13 ✓) |
| sample_population | "Social media users" (p. 13 ✓) |
| sample_population_type | "general_population" (p. 13 ✓) |
| sample_expertise | "not_applicable" (p. 13 ✓) |
| sample_representativeness | "non_representative_sample" (p. 13 ✓) |
| countries | ["online, unspecified"] (p. 13 ✓) |
| n_arm | null (p. 13 ✓) |
| arm_description | "Non-native English speakers using AI" (p. 13 ✓) |
| arm_notes | null |
| ai_model | null |
| ai_role | "other" [proposed: users sharing sentiment online] (p. 13 ✓) |
| ai_use_required | "not_stated" |
| is_agentic | null |
| ai_measure | "observed_usage" (p. 13 ✓) |

### Task T7

| field | value |
|---|---|
| task_id | "T7" |
| task_name | "Transaction Log Audit" |
| task_label | null |
| soc_major_group | "not_applicable" (p. 14 ✓) |
| task_structure | null |
| task_embodiment | null |
| task_notes | "Programme or market result entry." |

**Arm C4**

| field | value |
|---|---|
| arm_id | "C4" |
| arm_label | "Higher-income ZIP codes" |
| is_baseline | true |
| control_type | "other" (p. 14 ✓) |
| sample_population | "Customers of service organizations" (p. 14 ✓) |
| sample_population_type | "general_population" (p. 14 ✓) |
| sample_expertise | "not_applicable" (p. 14 ✓) |
| sample_representativeness | "non_representative_sample" (p. 14 ✓) |
| countries | ["online, unspecified"] (p. 14 ✓) |
| n_arm | null (p. 14 ✓) |
| arm_description | "Higher-income ZIP codes (implicit reference)" (p. 14 ✓) |
| arm_notes | null |
| ai_model | null |
| ai_role | "other" [proposed: Service recipients] (p. 14 ✓) |
| ai_use_required | "not_stated" |
| is_agentic | null |
| ai_measure | "observed_usage" (p. 14 ✓) |

**Arm T4**

| field | value |
|---|---|
| arm_id | "T4" |
| arm_label | "Lower-income ZIP codes" |
| is_baseline | false |
| control_type | null (p. 13 ✓) |
| sample_population | "Customers of service organizations" (p. 14 ✓) |
| sample_population_type | "general_population" (p. 14 ✓) |
| sample_expertise | "not_applicable" (p. 14 ✓) |
| sample_representativeness | "non_representative_sample" (p. 14 ✓) |
| countries | ["online, unspecified"] (p. 14 ✓) |
| n_arm | null (p. 13 ✓) |
| arm_description | "Lower-income ZIP codes" (p. 13 ✓) |
| arm_notes | null |
| ai_model | null |
| ai_role | "other" [proposed: Service recipients] (p. 14 ✓) |
| ai_use_required | "not_stated" |
| is_agentic | null |
| ai_measure | "observed_usage" (p. 14 ✓) |

### Task T8

| field | value |
|---|---|
| task_id | "T8" |
| task_name | "Customer Survey" |
| task_label | null |
| soc_major_group | "not_applicable" (p. 14 ✓) |
| task_structure | null |
| task_embodiment | null |
| task_notes | "Survey entry." |

**Arm C5**

| field | value |
|---|---|
| arm_id | "C5" |
| arm_label | "Descriptive baseline" |
| is_baseline | true |
| control_type | "none" (p. 14 ✓) |
| sample_population | "survey respondents" (p. 14 ✓) |
| sample_population_type | "general_population" (p. 14 ✓) |
| sample_expertise | "not_applicable" (p. 14 ✓) |
| sample_representativeness | "representative_sample" (p. 14 ✓) |
| countries | ["online, unspecified"] (p. 14 ✓) |
| n_arm | 1247 (p. 14 ✓) |
| arm_description | "Implicit baseline for descriptive statistics" (p. 14 ✓) |
| arm_notes | null |
| ai_model | null |
| ai_role | "none" (p. 14 ✓) |
| ai_use_required | "not_stated" |
| is_agentic | null |
| ai_measure | null |

**Arm T5**

| field | value |
|---|---|
| arm_id | "T5" |
| arm_label | "AI handling sensitive data" |
| is_baseline | false |
| control_type | null (p. 13 ✓) |
| sample_population | "survey respondents" (p. 14 ✓) |
| sample_population_type | "general_population" (p. 14 ✓) |
| sample_expertise | "not_applicable" (p. 14 ✓) |
| sample_representativeness | "representative_sample" (p. 14 ✓) |
| countries | ["online, unspecified"] (p. 14 ✓) |
| n_arm | 1247 (p. 14 ✓) |
| arm_description | "AI handling sensitive data" (p. 13 ✓) |
| arm_notes | null |
| ai_model | null |
| ai_role | "other" [proposed: surveyed context] (p. 14 ✓) |
| ai_use_required | "not_stated" |
| is_agentic | null |
| ai_measure | "exposure" (p. 14 ✓) |

### Task T9

| field | value |
|---|---|
| task_id | "T9" |
| task_name | "Voice-based hotel booking" |
| task_label | "finding_information" (p. 15 ✗) |
| soc_major_group | "not_applicable" (p. 15 ✗) |
| task_structure | "closed" (p. 15 ✗) |
| task_embodiment | "remote" (p. 15 ✓) |
| task_notes | "Mentioned as an example of AI failing non-native speakers." |

**Arm C6**

| field | value |
|---|---|
| arm_id | "C6" |
| arm_label | "Industry average" |
| is_baseline | true |
| control_type | "external_norm" (p. 15 ✓) |
| sample_population | "Industry average" (p. 15 ✓) |
| sample_population_type | "general_population" (p. 15 ✓) |
| sample_expertise | "not_applicable" (p. 15 ✓) |
| sample_representativeness | "non_representative_sample" (p. 15 ✓) |
| countries | ["online, unspecified"] (p. 15 ✓) |
| n_arm | null (p. 15 ✓) |
| arm_description | "Industry average failure rate" (p. 15 ✓) |
| arm_notes | null |
| ai_model | null |
| ai_role | "none" (p. 15 ✓) |
| ai_use_required | null |
| is_agentic | null |
| ai_measure | null |

**Arm T6**

| field | value |
|---|---|
| arm_id | "T6" |
| arm_label | "Voice-based AI system" |
| is_baseline | false |
| control_type | null (p. 15 ✓) |
| sample_population | "Non-native English speakers" (p. 15 ✓) |
| sample_population_type | "general_population" (p. 15 ✓) |
| sample_expertise | "not_applicable" (p. 15 ✓) |
| sample_representativeness | "non_representative_sample" (p. 15 ✓) |
| countries | ["online, unspecified"] (p. 15 ✓) |
| n_arm | null (p. 15 ✓) |
| arm_description | "Voice-based hotel booking AI" (p. 15 ✓) |
| arm_notes | null |
| ai_model | null |
| ai_role | "ai_as_counterpart" (p. 15 ✓) |
| ai_use_required | "required" (p. 15 ✓) |
| is_agentic | true (p. 15 ✓) |
| ai_measure | "observed_usage" (p. 15 ✓) |

### Task T10

| field | value |
|---|---|
| task_id | "T10" |
| task_name | "Case Study Document Review" |
| task_label | null |
| soc_major_group | "not_applicable" (p. 14 ✓) |
| task_structure | null |
| task_embodiment | null |
| task_notes | "Programme entry." |

**Arm C7**

| field | value |
|---|---|
| arm_id | "C7" |
| arm_label | "Baseline" |
| is_baseline | true |
| control_type | "none" (p. 14 ✓) |
| sample_population | "6 partner organizations" (p. 14 ✓) |
| sample_population_type | "professionals_in_domain" (p. 14 ✓) |
| sample_expertise | "not_applicable" (p. 14 ✓) |
| sample_representativeness | "non_representative_sample" (p. 14 ✓) |
| countries | ["online, unspecified"] (p. 14 ✓) |
| n_arm | 6 (p. 14 ✓) |
| arm_description | "Implicit baseline for descriptive statistics" (p. 14 ✓) |
| arm_notes | null |
| ai_model | null |
| ai_role | "none" (p. 14 ✓) |
| ai_use_required | "not_stated" |
| is_agentic | null |
| ai_measure | null |

**Arm T7**

| field | value |
|---|---|
| arm_id | "T7" |
| arm_label | "Organizational AI implementation" |
| is_baseline | false |
| control_type | null (p. 14 ✓) |
| sample_population | "6 partner organizations" (p. 14 ✓) |
| sample_population_type | "professionals_in_domain" (p. 14 ✓) |
| sample_expertise | "not_applicable" (p. 14 ✓) |
| sample_representativeness | "non_representative_sample" (p. 14 ✓) |
| countries | ["online, unspecified"] (p. 14 ✓) |
| n_arm | 6 (p. 14 ✓) |
| arm_description | "Organizational AI implementation" (p. 14 ✓) |
| arm_notes | null |
| ai_model | null |
| ai_role | "other" [proposed: organizational policies] (p. 14 ✓) |
| ai_use_required | "not_stated" |
| is_agentic | null |
| ai_measure | "adoption" (p. 14 ✓) |

### Task T11

| field | value |
|---|---|
| task_id | "T11" |
| task_name | "AI outcome state experiments" |
| task_label | "other" [proposed: service interaction] (p. 10 ✗) |
| soc_major_group | "not_applicable" (p. 10 ✗) |
| task_structure | "open_ended" (p. 10 ✗) |
| task_embodiment | "remote" (p. 10 ✗) |
| task_notes | "Experiment manipulating whether AI succeeded or failed." |

**Arm C8**

| field | value |
|---|---|
| arm_id | "C8" |
| arm_label | "AI Success" |
| is_baseline | true |
| control_type | "other_ai" (p. 13 ✓) |
| sample_population | "Lab/online experiment participants" (p. 10 ✓) |
| sample_population_type | "general_population" (p. 10 ✓) |
| sample_expertise | "novice" (p. 10 ✓) |
| sample_representativeness | "non_representative_sample" (p. 10 ✓) |
| countries | ["online, unspecified"] (p. 10 ✓) |
| n_arm | null (p. 13 ✓) |
| arm_description | "AI success scenario" (p. 13 ✓) |
| arm_notes | null |
| ai_model | null |
| ai_role | "ai_as_counterpart" (p. 10 ✓) |
| ai_use_required | "required" (p. 10 ✗) |
| is_agentic | true (p. 10 ✓) |
| ai_measure | "experimental_access" (p. 10 ✗) |

**Arm T8**

| field | value |
|---|---|
| arm_id | "T8" |
| arm_label | "AI Failure" |
| is_baseline | false |
| control_type | null (p. 13 ✓) |
| sample_population | "Lab/online experiment participants" (p. 10 ✓) |
| sample_population_type | "general_population" (p. 10 ✓) |
| sample_expertise | "novice" (p. 10 ✓) |
| sample_representativeness | "non_representative_sample" (p. 10 ✓) |
| countries | ["online, unspecified"] (p. 10 ✓) |
| n_arm | null (p. 13 ✓) |
| arm_description | "AI failure scenario" (p. 13 ✓) |
| arm_notes | null |
| ai_model | null |
| ai_role | "ai_as_counterpart" (p. 10 ✓) |
| ai_use_required | "required" (p. 10 ✗) |
| is_agentic | true (p. 10 ✓) |
| ai_measure | "experimental_access" (p. 10 ✗) |

## The assembled record and its checks

11 task(s), 22 arm(s), 22 result row(s) (11 reference-arm rows, 22 marked main). Quotes found: 333/352.

### Result rows

| task | arm | vs | measure | subgroup | horizon | role | main | n | mean | sd | effect | se | p | source |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| T3 | C2 |  | Average Response Time | full sample |  | reference | ✓ | 6 | 8.5 |  |  |  |  | Table 8, col Change (%), row Average Response Time |
| T3 | T2 | C2 | Average Response Time | full sample |  | main | ✓ | 6 | 5.35 |  | -37% |  | p < .001 | Table 8, col Change (%), row Average Response Time |
| T3 | C2 |  | Cost per Interaction | full sample |  | reference | ✓ | 6 | 12.3 |  |  |  |  | Table 8, col Change (%), row Cost per Interaction |
| T3 | T2 | C2 | Cost per Interaction | full sample |  | main | ✓ | 6 | 8.73 |  | -29% |  | p < .001 | Table 8, col Change (%), row Cost per Interaction |
| T3 | C2 |  | Senior Agent Cognitive Load | full sample |  | reference | ✓ | 6 | 6.2 |  |  |  |  | Table 8, col Change (%), row Senior Agent Cognitive Load (1-10) |
| T3 | T2 | C2 | Senior Agent Cognitive Load | full sample |  | main | ✓ | 6 | 8.7 |  | +40% |  | p < .01 | Table 8, col Change (%), row Senior Agent Cognitive Load (1-10) |
| T4 | C2 |  | First Contact Resolution | full sample |  | reference | ✓ | 6 | 78.0 |  |  |  |  | Table 8, col Change (%), row FCR - Routine Tasks |
| T4 | T2 | C2 | First Contact Resolution | full sample |  | main | ✓ | 6 | 92.0 |  | +14% |  | p < .01 | Table 8, col Change (%), row FCR - Routine Tasks |
| T5 | C2 |  | First Contact Resolution | full sample |  | reference | ✓ | 6 | 65.0 |  |  |  |  | Table 8, col Change (%), row FCR - Contextual/Complex Tasks |
| T5 | T2 | C2 | First Contact Resolution | full sample |  | main | ✓ | 6 | 55.0 |  | -15% |  | p < .05 | Table 8, col Change (%), row FCR - Contextual/Complex Tasks |
| T6 | C3 |  | Satisfaction scores | full sample |  | reference | ✓ |  |  |  |  |  |  | Table 9, col Key Finding, row Algorithmic Bias |
| T6 | T3 | C3 | Satisfaction scores | full sample |  | main | ✓ |  |  |  | ↓ Satisfaction (0.8 SD) |  | p < .001 | Table 9, col Key Finding, row Algorithmic Bias |
| T7 | C4 |  | Escalation Rates | full sample |  | reference | ✓ |  |  |  |  |  |  | Table 9, col Key Finding, row Algorithmic Bias |
| T7 | T4 | C4 | Escalation Rates | full sample |  | main | ✓ |  |  |  |  |  | p < .01 | Table 9, col Key Finding, row Algorithmic Bias |
| T8 | C5 |  | Distrust AI with sensitive data | full sample |  | reference | ✓ | 1247 |  |  |  |  |  | Table 9, col Key Finding, row Privacy Distrust |
| T8 | T5 | C5 | Distrust AI with sensitive data | full sample |  | main | ✓ | 1247 | 61.0 |  |  |  |  | Table 9, col Key Finding, row Privacy Distrust |
| T9 | C6 |  | Failure rate | full sample |  | reference | ✓ |  |  |  |  |  |  | text |
| T9 | T6 | C6 | Failure rate | full sample |  | main | ✓ |  |  |  | three times |  |  | text |
| T10 | C7 |  | Performed pre-deployment Algorithmic Impact Assessments | full sample |  | reference | ✓ | 6 |  |  |  |  |  | Table 9, col Key Finding, row Governance Deficit |
| T10 | T7 | C7 | Performed pre-deployment Algorithmic Impact Assessments | full sample |  | main | ✓ | 6 | 0.0 |  |  |  |  | Table 9, col Key Finding, row Governance Deficit |
| T11 | C8 |  | Blamed the business | full sample |  | reference | ✓ |  |  |  |  |  |  | text |
| T11 | T8 | C8 | Blamed the business | full sample |  | main | ✓ |  | 82.0 |  |  |  |  | text |

### Checks: 39 failing, 25 warnings

- **fail** `tasks[0].task_embodiment` quote_not_found: quote not found in the PDF text (p. 12): "chatbot or virtual avatar"
- **fail** `tasks[1].task_embodiment` quote_not_found: quote not found in the PDF text (p. 12): "chatbot"
- **fail** `tasks[2].task_structure` quote_not_found: quote not found in the PDF text (p. 11): "Overall operational service tasks"
- **fail** `tasks[2].arms[0].ai_role` quote_not_found: quote not found in the PDF text (p. 13): "Pre-AI"
- **fail** `tasks[3].arms[0].ai_role` quote_not_found: quote not found in the PDF text (p. 13): "Pre-AI"
- **fail** `tasks[4].task_structure` quote_not_found: quote not found in the PDF text (p. 13): "complex issues"
- **fail** `tasks[4].arms[0].ai_role` quote_not_found: quote not found in the PDF text (p. 13): "Pre-AI"
- **fail** `tasks[8].task_label` quote_not_found: quote not found in the PDF text (p. 15): "voice-based hotel booking systems handling customer requests"
- **fail** `tasks[8].soc_major_group` quote_not_found: quote not found in the PDF text (p. 15): "voice-based hotel booking systems handling customer requests"
- **fail** `tasks[8].task_structure` quote_not_found: quote not found in the PDF text (p. 15): "booking systems handling customer requests"
- **fail** `tasks[10].task_label` quote_not_found: quote not found in the PDF text (p. 10): "AI service interactions to assess causal attributions"
- **fail** `tasks[10].soc_major_group` quote_not_found: quote not found in the PDF text (p. 10): "AI service interactions to assess causal attributions"
- **fail** `tasks[10].task_structure` quote_not_found: quote not found in the PDF text (p. 10): "AI service interactions to assess causal attributions"
- **fail** `tasks[10].task_embodiment` quote_not_found: quote not found in the PDF text (p. 10): "lab and online experiments controlling the outcome state"
- **fail** `tasks[10].knowledge_education` quote_not_found: quote not found in the PDF text (p. 10): "AI service interactions to assess causal attributions"
- **fail** `tasks[10].arms[0].ai_use_required` quote_not_found: quote not found in the PDF text (p. 10): "controlling the outcome state"
- **fail** `tasks[10].arms[0].ai_measure` quote_not_found: quote not found in the PDF text (p. 10): "controlling the outcome state"
- **fail** `tasks[10].arms[1].ai_use_required` quote_not_found: quote not found in the PDF text (p. 10): "controlling the outcome state"
- **fail** `tasks[10].arms[1].ai_measure` quote_not_found: quote not found in the PDF text (p. 10): "controlling the outcome state"
- **fail** `study.sample_size` number_not_in_quote: sample_size = -1 does not appear in its quote
- **fail** `tasks[8].results[1].effect:effect_value` number_not_in_quote: effect_value = 3.0 does not appear in its quote
- **fail** `tasks[5].confidence.task` low_confidence: Not a traditional work task.
- **fail** `tasks[5].confidence.complexity` low_confidence: Not applicable.
- **fail** `tasks[5].arms[0].confidence.arm` low_confidence: Observational data without clearly defined arms.
- **fail** `tasks[5].arms[1].confidence.arm` low_confidence: Observational data without clearly defined arms.
- **fail** `tasks[6].confidence.task` low_confidence: Not a task.
- **fail** `tasks[6].confidence.complexity` low_confidence: low confidence
- **fail** `tasks[6].arms[0].confidence.arm` low_confidence: Observational data.
- **fail** `tasks[6].arms[1].confidence.arm` low_confidence: Observational data.
- **fail** `tasks[7].confidence.task` low_confidence: Survey entry.
- **fail** `tasks[7].confidence.complexity` low_confidence: low confidence
- **fail** `tasks[8].arms[0].confidence.arm` low_confidence: Normative baseline.
- **fail** `tasks[8].arms[1].confidence.arm` low_confidence: low confidence
- **fail** `tasks[9].confidence.task` low_confidence: low confidence
- **fail** `tasks[9].confidence.complexity` low_confidence: low confidence
- **fail** `tasks[9].arms[0].confidence.arm` low_confidence: low confidence
- **fail** `tasks[9].arms[1].confidence.arm` low_confidence: low confidence
- **fail** `estimates[Est_Sat_3_1]` duplicate_source_cell: 2 estimates cite the same cell (Table 9, row 0, column 2): Est_Sat_3_1, Est_Esc_4_1
- **fail** `estimates[Est_Fail_6_1]` effect_reported_mismatch: effect_value 3.0 is not in effect_reported “three times”
- **warn** `tasks[2].results[0].stats:n` number_on_page_not_in_quote: n = 6 is on the cited page but not in the quote
- **warn** `tasks[2].results[1].stats:n` number_on_page_not_in_quote: n = 6 is on the cited page but not in the quote
- **warn** `tasks[2].results[1].effect:n_obs` number_on_page_not_in_quote: n_obs = 6 is on the cited page but not in the quote
- **warn** `tasks[2].results[2].stats:n` number_on_page_not_in_quote: n = 6 is on the cited page but not in the quote
- **warn** `tasks[2].results[3].stats:n` number_on_page_not_in_quote: n = 6 is on the cited page but not in the quote
- **warn** `tasks[2].results[3].effect:n_obs` number_on_page_not_in_quote: n_obs = 6 is on the cited page but not in the quote
- **warn** `tasks[2].results[4].stats:n` number_on_page_not_in_quote: n = 6 is on the cited page but not in the quote
- **warn** `tasks[2].results[5].stats:n` number_on_page_not_in_quote: n = 6 is on the cited page but not in the quote
- **warn** `tasks[2].results[5].effect:n_obs` number_on_page_not_in_quote: n_obs = 6 is on the cited page but not in the quote
- **warn** `tasks[3].results[0].stats:n` number_on_page_not_in_quote: n = 6 is on the cited page but not in the quote
- **warn** `tasks[3].results[1].stats:n` number_on_page_not_in_quote: n = 6 is on the cited page but not in the quote
- **warn** `tasks[3].results[1].effect:n_obs` number_on_page_not_in_quote: n_obs = 6 is on the cited page but not in the quote
- **warn** `tasks[4].results[0].stats:n` number_on_page_not_in_quote: n = 6 is on the cited page but not in the quote
- **warn** `tasks[4].results[1].stats:n` number_on_page_not_in_quote: n = 6 is on the cited page but not in the quote
- **warn** `tasks[4].results[1].effect:n_obs` number_on_page_not_in_quote: n_obs = 6 is on the cited page but not in the quote
- **warn** `tasks[4].results[1].effect_value` effect_vs_means: a raw difference of -15 but the means 55.0 vs 65.0 differ by -10
- **warn** `tasks[5].arms[0].control_type` other_without_term: control_type is other without a proposed term
- **warn** `tasks[6].arms[0].control_type` other_without_term: control_type is other without a proposed term
- **warn** `exhibits[Table 8].panels[0].header[1]` exhibit_column_unreferenced: column “Pre-AI Mean” of Table 8 is never cited although the panel is in use
- **warn** `exhibits[Table 8].panels[0].header[2]` exhibit_column_unreferenced: column “Post-AI Mean” of Table 8 is never cited although the panel is in use
- **warn** `exhibits[Table 8].panels[0].header[4]` exhibit_column_unreferenced: column “Statistical Significance” of Table 8 is never cited although the panel is in use
- **warn** `exhibits[Table 9].panels[0].header[1]` exhibit_column_unreferenced: column “Evidence Source” of Table 9 is never cited although the panel is in use
- **warn** `exhibits[Table 9].panels[0].header[3]` exhibit_column_unreferenced: column “Significance” of Table 9 is never cited although the panel is in use
- **warn** `exhibits[Table 9].panels[0].header[4]` exhibit_column_unreferenced: column “Practical Implication” of Table 9 is never cited although the panel is in use
- **warn** `estimates[6]` cell_text_mismatch: cell_as_printed 'Lower-income ZIPs: ↑ Escalatio' differs from the transcribed cell 'Non-native speakers: ↓ Satisfa'

## Stability across runs (primary vs r2)

- tasks: 11 of 11 aligned (11 in r2); arms 16 of 16; outcomes 12 of 12
- estimands: 15 in both runs, 0 only here, 0 only in r2
- estimates: 11 stable, 0 with a differing field, 0 without a counterpart in r2, 0 extra in r2
- design cells equal: study 8/14, tasks 21/44, arms 126/176
- design cells over 0 runs and the primary: 139 agree, 88 settled by a majority (uncertainty marker), 7 unsettled (for a coder)

Disagreements:

- `study.scale`: 'meso' by 2 of 3 readings; also micro (1)
- `study.research_design`: 'other' by 2 of 3 readings; also lab_rct (1)
- `study.identification_strategy`: 'other' by 2 of 3 readings; also random_assignment (1)
- `study.unit_of_analysis`: 'other' by 2 of 3 readings; also individual (1)
- `study.data_source`: ('experimental_data', 'online_platform_data', 'private_admin_data', 'worker_household_survey') by 2 of 3 readings; also ('experimental_data', 'private_admin_data', 'worker_household_survey') (1)
- `study.sample_size`: 1247 by 2 of 3 readings; also -1 (1)
- `study.focus_topic`: 'other' by 2 of 3 readings; also productivity (1)
- `study.focus_topic_secondary`: 3 readings, no majority: ('inequality', 'productivity') (1), ('productivity',) (1), ('other',) (1)
- `tasks[0].task_label`: 'customer_interaction' by 2 of 3 readings; also finding_information (1)
- `tasks[0].soc_major_group`: '43' by 2 of 3 readings; also not_applicable (1)
- `tasks[0].task_structure`: 'closed' by 2 of 3 readings; also open_ended (1)
- `tasks[0].arms[0].sample_population_type`: 'recipients' by 2 of 3 readings; also general_population (1)
- `tasks[0].arms[0].sample_expertise`: 'novice' by 2 of 3 readings; also not_applicable (1)
- `tasks[0].arms[0].ai_role`: 'ai_only' by 2 of 3 readings; also ai_as_counterpart (1)
- `tasks[0].arms[0].is_agentic`: True by 2 of 3 readings; also False (1)
- `tasks[0].arms[1].sample_population_type`: 'recipients' by 2 of 3 readings; also general_population (1)
- `tasks[0].arms[1].sample_expertise`: 'novice' by 2 of 3 readings; also not_applicable (1)
- `tasks[0].arms[1].ai_role`: 'ai_only' by 2 of 3 readings; also ai_as_counterpart (1)
- `tasks[0].arms[1].is_agentic`: True by 2 of 3 readings; also False (1)
- `tasks[1].task_label`: 'customer_interaction' by 2 of 3 readings; also analytical_problem_solving (1)
- `tasks[1].soc_major_group`: '43' by 2 of 3 readings; also not_applicable (1)
- `tasks[1].arms[0].sample_population_type`: 'recipients' by 2 of 3 readings; also general_population (1)
- `tasks[1].arms[0].sample_expertise`: 'novice' by 2 of 3 readings; also not_applicable (1)
- `tasks[1].arms[0].ai_role`: 'ai_only' by 2 of 3 readings; also ai_as_counterpart (1)
- `tasks[1].arms[0].is_agentic`: True by 2 of 3 readings; also False (1)
- `tasks[1].arms[1].sample_population_type`: 'recipients' by 2 of 3 readings; also general_population (1)
- `tasks[1].arms[1].sample_expertise`: 'novice' by 2 of 3 readings; also not_applicable (1)
- `tasks[1].arms[1].ai_role`: 'ai_only' by 2 of 3 readings; also ai_as_counterpart (1)
- `tasks[1].arms[1].is_agentic`: True by 2 of 3 readings; also False (1)
- `tasks[2].arms[1].ai_role`: 'ai_acts_human_oversees' by 2 of 3 readings; also other (1)
- `tasks[3].task_label`: 'customer_interaction' by 2 of 3 readings; also other (1)
- `tasks[3].arms[0].sample_expertise`: 'expert' by 2 of 3 readings; also intermediate (1)
- `tasks[3].arms[1].sample_expertise`: 'expert' by 2 of 3 readings; also intermediate (1)
- `tasks[4].task_label`: 'customer_interaction' by 2 of 3 readings; also analytical_problem_solving (1)
- `tasks[5].task_label`: None by 2 of 3 readings; also customer_interaction (1)
- `tasks[5].soc_major_group`: 'not_applicable' by 2 of 3 readings; also 43 (1)
- `tasks[5].task_structure`: None by 2 of 3 readings; also open_ended (1)
- `tasks[5].task_embodiment`: None by 2 of 3 readings; also remote (1)
- `tasks[5].arms[0].sample_population_type`: 'recipients' by 2 of 3 readings; also general_population (1)
- `tasks[5].arms[0].sample_expertise`: 'not_applicable' by 2 of 3 readings; also novice (1)
- `tasks[5].arms[0].ai_role`: 'ai_only' by 2 of 3 readings; also other (1)
- `tasks[5].arms[0].is_agentic`: 3 readings, no majority: None (1), False (1), True (1)
- `tasks[5].arms[1].sample_population_type`: 'recipients' by 2 of 3 readings; also general_population (1)
- `tasks[5].arms[1].sample_expertise`: 'not_applicable' by 2 of 3 readings; also novice (1)
- `tasks[5].arms[1].ai_role`: 'ai_only' by 2 of 3 readings; also other (1)
- `tasks[5].arms[1].is_agentic`: 3 readings, no majority: None (1), False (1), True (1)
- `tasks[6].task_label`: None by 2 of 3 readings; also customer_interaction (1)
- `tasks[6].soc_major_group`: 'not_applicable' by 2 of 3 readings; also 43 (1)
- `tasks[6].task_structure`: None by 2 of 3 readings; also open_ended (1)
- `tasks[6].task_embodiment`: None by 2 of 3 readings; also remote (1)
- `tasks[6].arms[0].sample_population_type`: 'recipients' by 2 of 3 readings; also general_population (1)
- `tasks[6].arms[0].sample_expertise`: 'not_applicable' by 2 of 3 readings; also novice (1)
- `tasks[6].arms[0].ai_role`: 'ai_only' by 2 of 3 readings; also other (1)
- `tasks[6].arms[0].is_agentic`: 3 readings, no majority: None (1), False (1), True (1)
- `tasks[6].arms[1].sample_population_type`: 'recipients' by 2 of 3 readings; also general_population (1)
- `tasks[6].arms[1].sample_expertise`: 'not_applicable' by 2 of 3 readings; also novice (1)
- `tasks[6].arms[1].ai_role`: 'ai_only' by 2 of 3 readings; also other (1)
- `tasks[6].arms[1].is_agentic`: 3 readings, no majority: None (1), False (1), True (1)
- `tasks[7].task_structure`: None by 2 of 3 readings; also open_ended (1)
- `tasks[7].task_embodiment`: None by 2 of 3 readings; also remote (1)
- `tasks[7].arms[0].sample_population_type`: 'general_population' by 2 of 3 readings; also recipients (1)
- `tasks[7].arms[0].sample_expertise`: 'not_applicable' by 2 of 3 readings; also novice (1)
- `tasks[7].arms[1].sample_population_type`: 'general_population' by 2 of 3 readings; also recipients (1)
- `tasks[7].arms[1].sample_expertise`: 'not_applicable' by 2 of 3 readings; also novice (1)
- `tasks[7].arms[1].ai_role`: 'ai_only' by 2 of 3 readings; also other (1)
- `tasks[7].arms[1].is_agentic`: 3 readings, no majority: None (1), False (1), True (1)
- `tasks[8].task_label`: 'customer_interaction' by 2 of 3 readings; also finding_information (1)
- `tasks[8].soc_major_group`: '43' by 2 of 3 readings; also not_applicable (1)
- `tasks[8].task_structure`: 'closed' by 2 of 3 readings; also open_ended (1)
- `tasks[8].arms[0].sample_population_type`: 'other' by 2 of 3 readings; also general_population (1)
- `tasks[8].arms[0].sample_expertise`: 'not_applicable' by 2 of 3 readings; also not_stated (1)
- `tasks[8].arms[0].sample_representativeness`: 'population_wide' by 2 of 3 readings; also non_representative_sample (1)
- `tasks[8].arms[1].sample_population_type`: 'recipients' by 2 of 3 readings; also general_population (1)
- `tasks[8].arms[1].sample_expertise`: 'not_applicable' by 2 of 3 readings; also novice (1)
- `tasks[8].arms[1].ai_role`: 'ai_only' by 2 of 3 readings; also ai_as_counterpart (1)
- `tasks[8].arms[1].is_agentic`: True by 2 of 3 readings; also False (1)
- `tasks[9].task_structure`: None by 2 of 3 readings; also open_ended (1)
- `tasks[9].task_embodiment`: None by 2 of 3 readings; also remote (1)
- `tasks[9].arms[0].sample_population_type`: 'professionals_in_domain' by 2 of 3 readings; also other (1)
- `tasks[9].arms[0].sample_expertise`: 'not_applicable' by 2 of 3 readings; also expert (1)
- … 15 more
