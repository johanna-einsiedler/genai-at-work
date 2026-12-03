# Split extraction, a trial — Creativity in advertising: the roles of implicit theory and AI (nd609c7ff18e)

Four passes run 2026-12-03 05:33 with gemini-3.1-pro-preview, prompt version db533ee319+884c340cb8; 148,604 input and 114,645 output tokens, about $1.67. ✓ = the quote was found on its page (✗ not found). The abstract was withheld.

## a. What the paper estimates

### Tasks

| id | name | description | sample | quote |
|---|---|---|---|---|
| T1 | Experiment 1: Alternate Uses Task (book) | Participants recalled a perfect day, rewrote the story as a video ad script, and then completed a 3-minute Alternate Uses Task for 'a book'. | 242 U.S. online participants | p. 89 ✓ “Please list as many different creative possible uses for 'a book' as possible in 3 min.” |
| T2 | Experiment 2: Alternate Uses Task (sound) | Participants created three short stories based on prompts, then completed an Alternate Uses Task for 'objects that can make a sound' in 3 minutes. | 114 laboratory participants (university students and advertising professionals in Taiwan) | p. 95 ✓ “Participants were instructed to provide as many relevant and creative answers as possible for 'objects that can make a sound'” |
| T3 | Experiment 2: Alternate Uses Task (book) | Participants completed an Alternate Uses Task for 'a book' in 3 minutes after the story creation tasks. | 114 laboratory participants (university students and advertising professionals in Taiwan) | p. 95 ✓ “Participants were instructed to provide as many relevant and creative answers as possible ... for 'a book'” |
| T4 | Experiment 2: Alternate Uses Task (phone) | Participants completed an Alternate Uses Task for 'a phone' in 3 minutes after the story creation tasks. | 114 laboratory participants (university students and advertising professionals in Taiwan) | p. 95 ✓ “Participants were instructed to provide as many relevant and creative answers as possible ... and 'a phone' in 3 min” |
| T5 | Experiment 2: Pooled creative performance across tasks | Pooled over T2, T3, and T4 to assess overall creativity and empowerment. | 114 laboratory participants (university students and advertising professionals in Taiwan) | p. 98 ✓ “To consider the general effects across the separate tasks, the results of the three tasks were combined for analysis.” |
| T6 | Follow-up Study: High creativity ad evaluation | Participants viewed a high-creativity printed advertisement (IKEA) and evaluated their attitude toward the ad and the brand. | 241 U.S. online participants | p. 104 ✓ “Participants then viewed two advertisements – one from IKEA (high creativity) ... presented in a randomized order.” |
| T7 | Follow-up Study: Low creativity ad evaluation | Participants viewed a low-creativity printed advertisement (Shell) and evaluated their attitude toward the ad and the brand. | 241 U.S. online participants | p. 104 ✓ “Participants then viewed two advertisements – ... and one from Shell (low creativity) – presented in a randomized order.” |

### Arms

| id | tasks | reference | control type | label | got | sample | n | n printed in | quote |
|---|---|---|---|---|---|---|---|---|---|
| C | T1 | yes | no_ai_concurrent | Without AI intervention (Experiment 1) | Participants rewrote a story using their own imagination without AI assistance. | U.S. online participants |  |  | p. 89 ✓ “In the condition without generative-AI intervention, participants were told to use their own imagination to craft this adapted story.” |
| T1 | T1 |  |  | With AI intervention (Experiment 1) | Participants used ChatGPT to draft and modify their story adaptation. | U.S. online participants |  |  | p. 89 ✓ “In the generative-AI intervention condition, participants were told to use generative-AI tool, ChatGPT specifically, to draft their story adaptation” |
| C2 | T2, T3, T4, T5 | yes | no_ai_concurrent | Without AI intervention (Experiment 2) | Participants created the stories using their own imagination without AI assistance. | Laboratory participants in Taiwan | 55 | p. 98 ✗ “With AI-intervention (M = 10.15, SD = 3.69, N = 59) condition scored higher in flexibility than without AI-intervention condition (M = 8.89, SD = 2.69, N = 55)” | p. 95 ✓ “participants were asked to create the story either with their own imagination” |
| T2 | T2, T3, T4, T5 |  |  | With AI intervention (Experiment 2) | Participants created the stories with the help of the ChatGPT generative AI tool. | Laboratory participants in Taiwan | 59 | p. 98 ✗ “With AI-intervention (M = 10.15, SD = 3.69, N = 59) condition scored higher in flexibility than without AI-intervention condition (M = 8.89, SD = 2.69, N = 55)” | p. 95 ✓ “with the generative AI tool (ChatGPT was used for this study) for the AI intervention condition.” |
| C3 | T6, T7 | yes | no_ai_concurrent | Human-created ad framing | Participants were informed that the ad was created entirely by a professional advertising agent. | U.S. online participants |  |  | p. 104 ✓ “human-created ad condition... ads they were about to view were... created... by a professional advertising agent.” |
| T3 | T6, T7 |  |  | AI-assisted ad framing | Participants were informed that the ad was created with the help of an AI assistant. | U.S. online participants |  |  | p. 104 ✓ “AI-assisted ad condition... ads they were about to view were either created with the help from an AI assistant” |

### Outcomes

| id | measure | unit | better | class | kind | finding type | measured on | how measured | quote |
|---|---|---|---|---|---|---|---|---|---|
| O1 | Fluency | count | up | performance | output_count | productivity_time | worker | Count of relevant responses provided by the participant, evaluated by two independent coders. | p. 90 ✓ “Fluency refers to the total number of relevant responses extended from the original prompt” |
| O2 | Flexibility | categories count | up | performance | other | productivity_quality | worker | Count of different categories the relevant responses fall into, evaluated by two independent coders. | p. 90 ✓ “flexibility resembles the number of different categories of these relevant responses.” |
| O3 | Originality | inverse frequency score | up | performance | other | productivity_quality | worker | Determined by the inverse of the occurrence frequency of the answers provided by the entire sample. | p. 90 ✓ “Originality, on the other hand, refers to the degree of unusualness of the responses generated.” |
| O4 | Sense of empowerment | 9-item scale score | up | subjective |  | secondary_outcome | worker | Self-reported on a 9-item psychological empowerment and self-efficacy subscale. | p. 96 ✓ “Sense of empowerment ... was measured by nine items of the self-efficacy subscale developed by Rogers et al. (1997).” |
| O5 | Attitude toward ad | 7-point scale score | up | subjective |  | secondary_outcome | recipient | Self-reported using a 3-item measure of positive feelings experienced upon viewing the ad. | p. 105 ✓ “The attitude toward ad is measured by three items measuring positive feelings toward the ad on a 7-point Likert scale” |
| O6 | Brand attitude | 7-point scale score | up | subjective |  | secondary_outcome | recipient | Self-reported using a 3-item bipolar scale evaluating the brand featured in the ad. | p. 105 ✓ “Attitude toward the organization was measured with three items ... on a 7-point bipolar scale ... reflecting participants' evaluations of the brand” |

### Estimands

| id | task | arm vs ref | outcome | subgroup | horizon | contrast | estimand type | exhibits | statement | quote |
|---|---|---|---|---|---|---|---|---|---|---|
| E1 | T1 | T1 vs C | O1 | full sample |  | ai_vs_no_ai |  | Table 1 | In Experiment 1: Alternate Uses Task (book), With AI intervention (Experiment 1) versus Without AI intervention (Experiment 1) on Fluency. | p. 90 ✓ “The MANOVA analysis for the fluency dimension failed to show significant main effects of the AI intervention” |
| E2 | T1 | T1 vs C | O1 | incremental theorists vs entity theorists |  | interaction |  | Table 1, Figure 1(a) | In Experiment 1: Alternate Uses Task (book), With AI intervention (Experiment 1) versus Without AI intervention (Experiment 1) on Fluency, for incremental theorists vs entity theorists. | p. 91 ✓ “More importantly, we observed a significant two-way interaction (F(1, 238) = 4.60, p = 0.033).” |
| E3 | T1 | T1 vs C | O2 | full sample |  | ai_vs_no_ai |  | Table 1 | In Experiment 1: Alternate Uses Task (book), With AI intervention (Experiment 1) versus Without AI intervention (Experiment 1) on Flexibility. | p. 91 ✓ “Similarly, the MANOVA analysis for flexibility revealed no main effect of AI intervention” |
| E4 | T1 | T1 vs C | O2 | incremental theorists vs entity theorists |  | interaction |  | Table 1, Figure 1(b) | In Experiment 1: Alternate Uses Task (book), With AI intervention (Experiment 1) versus Without AI intervention (Experiment 1) on Flexibility, for incremental theorists vs entity theorists. | p. 92 ✓ “A significant two-way interaction was also observed (F(1, 238) = 4.25, p = 0.040).” |
| E5 | T1 | T1 vs C | O3 | full sample |  | ai_vs_no_ai |  | Table 1 | In Experiment 1: Alternate Uses Task (book), With AI intervention (Experiment 1) versus Without AI intervention (Experiment 1) on Originality. | p. 92 ✓ “Lastly, MANOVA results for originality revealed no main effect or interaction.” |
| E6 | T1 | T1 vs C | O3 | incremental theorists vs entity theorists |  | interaction |  | Table 1 | In Experiment 1: Alternate Uses Task (book), With AI intervention (Experiment 1) versus Without AI intervention (Experiment 1) on Originality, for incremental theorists vs entity theorists. | p. 92 ✓ “Lastly, MANOVA results for originality revealed no main effect or interaction.” |
| E7 | T2 | T2 vs C2 | O1 | full sample |  | ai_vs_no_ai |  | Table 2 | In Experiment 2: Alternate Uses Task (sound), With AI intervention (Experiment 2) versus Without AI intervention (Experiment 2) on Fluency. | p. 96 ✓ “For task 1, a MAC OVA on fluency dimension failed to identify the main effect of AI intervention” |
| E8 | T2 | T2 vs C2 | O1 | incremental theorists vs entity theorists |  | interaction |  | Table 2, Figure 2(a) | In Experiment 2: Alternate Uses Task (sound), With AI intervention (Experiment 2) versus Without AI intervention (Experiment 2) on Fluency, for incremental theorists vs entity theorists. | p. 96 ✓ “More important, a significant two-way interaction (F(1, 107) = 9.41, p = 0.003) was observed.” |
| E9 | T2 | T2 vs C2 | O2 | full sample |  | ai_vs_no_ai |  | Table 2 | In Experiment 2: Alternate Uses Task (sound), With AI intervention (Experiment 2) versus Without AI intervention (Experiment 2) on Flexibility. | p. 96 ✓ “Similarly, a MAC OVA conducted on the flexibility dimension failed to identify the main effect of AI-intervention” |
| E10 | T2 | T2 vs C2 | O2 | incremental theorists vs entity theorists |  | interaction |  | Table 2, Figure 2(b) | In Experiment 2: Alternate Uses Task (sound), With AI intervention (Experiment 2) versus Without AI intervention (Experiment 2) on Flexibility, for incremental theorists vs entity theorists. | p. 96 ✓ “However, it revealed a significant two-way interaction (F(1, 107) = 4.60, p = 0.034).” |
| E11 | T2 | T2 vs C2 | O3 | full sample |  | ai_vs_no_ai |  | Table 2 | In Experiment 2: Alternate Uses Task (sound), With AI intervention (Experiment 2) versus Without AI intervention (Experiment 2) on Originality. | p. 96 ✓ “However, a MAC OVA on the originality dimension failed to find either the main effect or interaction” |
| E12 | T2 | T2 vs C2 | O3 | incremental theorists vs entity theorists |  | interaction |  | Table 2 | In Experiment 2: Alternate Uses Task (sound), With AI intervention (Experiment 2) versus Without AI intervention (Experiment 2) on Originality, for incremental theorists vs entity theorists. | p. 96 ✓ “However, a MAC OVA on the originality dimension failed to find either the main effect or interaction” |
| E13 | T3 | T2 vs C2 | O1 | full sample |  | ai_vs_no_ai |  | Table 2 | In Experiment 2: Alternate Uses Task (book), With AI intervention (Experiment 2) versus Without AI intervention (Experiment 2) on Fluency. | p. 96 ✓ “Surprisingly, for task 2, MAC OVA on all creative dimensions failed to identify either the main effect or interaction.” |
| E14 | T3 | T2 vs C2 | O1 | incremental theorists vs entity theorists |  | interaction |  | Table 2 | In Experiment 2: Alternate Uses Task (book), With AI intervention (Experiment 2) versus Without AI intervention (Experiment 2) on Fluency, for incremental theorists vs entity theorists. | p. 96 ✓ “Surprisingly, for task 2, MAC OVA on all creative dimensions failed to identify either the main effect or interaction.” |
| E15 | T3 | T2 vs C2 | O2 | full sample |  | ai_vs_no_ai |  | Table 2 | In Experiment 2: Alternate Uses Task (book), With AI intervention (Experiment 2) versus Without AI intervention (Experiment 2) on Flexibility. | p. 96 ✓ “Surprisingly, for task 2, MAC OVA on all creative dimensions failed to identify either the main effect or interaction.” |
| E16 | T3 | T2 vs C2 | O2 | incremental theorists vs entity theorists |  | interaction |  | Table 2 | In Experiment 2: Alternate Uses Task (book), With AI intervention (Experiment 2) versus Without AI intervention (Experiment 2) on Flexibility, for incremental theorists vs entity theorists. | p. 96 ✓ “Surprisingly, for task 2, MAC OVA on all creative dimensions failed to identify either the main effect or interaction.” |
| E17 | T3 | T2 vs C2 | O3 | full sample |  | ai_vs_no_ai |  | Table 2 | In Experiment 2: Alternate Uses Task (book), With AI intervention (Experiment 2) versus Without AI intervention (Experiment 2) on Originality. | p. 96 ✓ “Surprisingly, for task 2, MAC OVA on all creative dimensions failed to identify either the main effect or interaction.” |
| E18 | T3 | T2 vs C2 | O3 | incremental theorists vs entity theorists |  | interaction |  | Table 2 | In Experiment 2: Alternate Uses Task (book), With AI intervention (Experiment 2) versus Without AI intervention (Experiment 2) on Originality, for incremental theorists vs entity theorists. | p. 96 ✓ “Surprisingly, for task 2, MAC OVA on all creative dimensions failed to identify either the main effect or interaction.” |
| E19 | T4 | T2 vs C2 | O1 | full sample |  | ai_vs_no_ai |  | Table 2 | In Experiment 2: Alternate Uses Task (phone), With AI intervention (Experiment 2) versus Without AI intervention (Experiment 2) on Fluency. | p. 97 ✓ “For task 3, a MAC OVA on fluency dimension failed to identify the main effect of AI-intervention” |
| E20 | T4 | T2 vs C2 | O1 | incremental theorists vs entity theorists |  | interaction |  | Table 2, Figure 3(a) | In Experiment 2: Alternate Uses Task (phone), With AI intervention (Experiment 2) versus Without AI intervention (Experiment 2) on Fluency, for incremental theorists vs entity theorists. | p. 97 ✓ “A significant two-way interaction was also found (F(1, 107) = 5.66, p = 0.019).” |
| E21 | T4 | T2 vs C2 | O2 | full sample |  | ai_vs_no_ai |  | Table 2 | In Experiment 2: Alternate Uses Task (phone), With AI intervention (Experiment 2) versus Without AI intervention (Experiment 2) on Flexibility. | p. 97 ✓ “a MAC OVA on the flexibility dimension revealed a significant main effect for both AI-intervention (F(1, 107) = 4.11, p = 0.045)” |
| E22 | T4 | T2 vs C2 | O2 | incremental theorists vs entity theorists |  | interaction |  | Table 2, Figure 3(b) | In Experiment 2: Alternate Uses Task (phone), With AI intervention (Experiment 2) versus Without AI intervention (Experiment 2) on Flexibility, for incremental theorists vs entity theorists. | p. 98 ✓ “More importantly, a significant two-way interaction was observed (F(1, 107) = 6.45, p = 0.013).” |
| E23 | T4 | T2 vs C2 | O3 | full sample |  | ai_vs_no_ai |  | Table 2 | In Experiment 2: Alternate Uses Task (phone), With AI intervention (Experiment 2) versus Without AI intervention (Experiment 2) on Originality. | p. 98 ✓ “Finally, MAC OVA on the originality dimension reveals no main effect or interaction” |
| E24 | T4 | T2 vs C2 | O3 | incremental theorists vs entity theorists |  | interaction |  | Table 2 | In Experiment 2: Alternate Uses Task (phone), With AI intervention (Experiment 2) versus Without AI intervention (Experiment 2) on Originality, for incremental theorists vs entity theorists. | p. 98 ✓ “Finally, MAC OVA on the originality dimension reveals no main effect or interaction” |
| E25 | T5 | T2 vs C2 | O1 | full sample |  | ai_vs_no_ai |  | Table 2 | In Experiment 2: Pooled creative performance across tasks, With AI intervention (Experiment 2) versus Without AI intervention (Experiment 2) on Fluency. | p. 98 ✓ “A MAC OVA on the index of fluency dimensions reveals no main effect for both AI-intervention” |
| E26 | T5 | T2 vs C2 | O1 | incremental theorists vs entity theorists |  | interaction |  | Table 2, Figure 4(a), Figure 5 | In Experiment 2: Pooled creative performance across tasks, With AI intervention (Experiment 2) versus Without AI intervention (Experiment 2) on Fluency, for incremental theorists vs entity theorists. | p. 98 ✓ “However, we observed a significant two-way dimension (F(1, 107) = 10.23, p = 0.002).” |
| E27 | T5 | T2 vs C2 | O1 | incremental theorists |  | ai_vs_no_ai |  |  | In Experiment 2: Pooled creative performance across tasks, With AI intervention (Experiment 2) versus Without AI intervention (Experiment 2) on Fluency, for incremental theorists. | p. 99 ✓ “The moderating effect on fluency was significant for participants with a low score (incremental theorists) in the implicit theory of intelligence” |
| E28 | T5 | T2 vs C2 | O1 | entity theorists |  | ai_vs_no_ai |  |  | In Experiment 2: Pooled creative performance across tasks, With AI intervention (Experiment 2) versus Without AI intervention (Experiment 2) on Fluency, for entity theorists. | p. 99 ✓ “but not significant for participants with a high score (entity theory) (i.e. with 1 SD above the mean, entity theorist; β = −1.38, SE = 1.15, p = 0.231)” |
| E29 | T5 | T2 vs C2 | O2 | full sample |  | ai_vs_no_ai |  | Table 2 | In Experiment 2: Pooled creative performance across tasks, With AI intervention (Experiment 2) versus Without AI intervention (Experiment 2) on Flexibility. | p. 98 ✓ “Similarly, a MAC OVA analysis of the flexibility dimension revealed no main effect of AI-intervention” |
| E30 | T5 | T2 vs C2 | O2 | incremental theorists vs entity theorists |  | interaction |  | Table 2, Figure 4(b) | In Experiment 2: Pooled creative performance across tasks, With AI intervention (Experiment 2) versus Without AI intervention (Experiment 2) on Flexibility, for incremental theorists vs entity theorists. | p. 98 ✓ “We also found a significant two-way interaction (F(1, 107) = 7.51, p = 0.007).” |
| E31 | T5 | T2 vs C2 | O3 | full sample |  | ai_vs_no_ai |  | Table 2 | In Experiment 2: Pooled creative performance across tasks, With AI intervention (Experiment 2) versus Without AI intervention (Experiment 2) on Originality. | p. 98 ✓ “Finally, there is no main effect or interaction on the originality dimension, supporting H4c” |
| E32 | T5 | T2 vs C2 | O3 | incremental theorists vs entity theorists |  | interaction |  | Table 2 | In Experiment 2: Pooled creative performance across tasks, With AI intervention (Experiment 2) versus Without AI intervention (Experiment 2) on Originality, for incremental theorists vs entity theorists. | p. 98 ✓ “Finally, there is no main effect or interaction on the originality dimension, supporting H4c” |
| E33 | T5 | T2 vs C2 | O4 | full sample |  | ai_vs_no_ai |  |  | In Experiment 2: Pooled creative performance across tasks, With AI intervention (Experiment 2) versus Without AI intervention (Experiment 2) on Sense of empowerment. | p. 100 ✓ “The results revealed no main effect of AI intervention on empowerment” |
| E34 | T5 | T2 vs C2 | O4 | incremental theorists vs entity theorists |  | interaction |  | Figure 6 | In Experiment 2: Pooled creative performance across tasks, With AI intervention (Experiment 2) versus Without AI intervention (Experiment 2) on Sense of empowerment, for incremental theorists vs entity theorists. | p. 100 ✓ “However, there was a significant two-way interaction between AI intervention and the implicit theory of intelligence (F(1, 107) = 4.20, p = 0.043)” |
| E35 | T6 | T3 vs C3 | O5 | full sample |  | ai_vs_no_ai |  |  | In Follow-up Study: High creativity ad evaluation, AI-assisted ad framing versus Human-created ad framing on Attitude toward ad. | p. 105 ✓ “An ANOVA on attitude toward ad revealed a significant role of ad formation (F(1, 238) = 4.615, p = 0.033)” |
| E36 | T6 | T3 vs C3 | O6 | full sample |  | ai_vs_no_ai |  |  | In Follow-up Study: High creativity ad evaluation, AI-assisted ad framing versus Human-created ad framing on Brand attitude. | p. 105 ✓ “Following, an ANOVA on brand attitude in high creative ad condition also revealed a significant role of ad formation (F(1, 238) = 4.581, p = 0.033)” |
| E37 | T7 | T3 vs C3 | O5 | full sample |  | ai_vs_no_ai |  |  | In Follow-up Study: Low creativity ad evaluation, AI-assisted ad framing versus Human-created ad framing on Attitude toward ad. | p. 105 ✓ “On the contrary, an ANOVA on attitude toward ad revealed no significant result in the low creative condition (F(1, 238) = 0.789, p = 0.375).” |
| E38 | T7 | T3 vs C3 | O6 | full sample |  | ai_vs_no_ai |  |  | In Follow-up Study: Low creativity ad evaluation, AI-assisted ad framing versus Human-created ad framing on Brand attitude. | p. 105 ✓ “Similarly, an ANOVA on brand attitude showed no significant relationship (F(1, 238) = 0.147, p = 0.702).” |

## b. The exhibits as printed

### Table 1 (p. 13) — Table 1. Manova results for experiment 1.

Cells found on the page: 18/18 (table_cells).

| Outcome variable | F | p-value | F | p-value | F | p-value |
|---|---|---|---|---|---|---|
| f luency | 2.081 | 0.150 | 11.906** | 0.001 | 4.603* | 0.033 |
| f lexibility | 0.515 | 0.474 | 9.647** | 0.002 | 4.245* | 0.040 |
| o riginality | 0.001 | 0.992 | 0.015 | 0.904 | 0.006 | 0.939 |

*Notes:* Note. X = generative aI Intervention, W = Implicit t heory of Intelligence. *d enotes significant, p < 0.05, **denotes significant, p < 0.01.

### Table 2 (p. 19) — Table 2. Ma Cova results for experiment 2.

Cells found on the page: 60/60 (table_cells).

**Panel task 1: sound**

**task 1: sound**
| Outcome variable | F | p-value | F | p-value | F | p-value |
|---|---|---|---|---|---|---|
| f luency | 0.051 | 0.821 | 5.88* | 0.017 | 9.41** | 0.003 |
| f lexibility | 1.130 | 0.290 | 2.502 | 0.117 | 4.597* | 0.034 |
| o riginality | 1.532 | 0.218 | 0.264 | 0.609 | 0.968 | 0.327 |

**Panel task 2: book**

**task 2: book**
| Outcome variable | F | p-value | F | p-value | F | p-value |
|---|---|---|---|---|---|---|
| f luency | 0.069 | 0.793 | 0.505 | 0.479 | 2.020 | 0.158 |
| f lexibility | 1.256 | 0.265 | 2.127 | 0.148 | 2.411 | 0.123 |
| o riginality | 0.754 | 0.387 | 1.696 | 0.196 | 0.279 | 0.599 |

**Panel task 3: phone**

**task 3: phone**
| Outcome variable | F | p-value | F | p-value | F | p-value |
|---|---|---|---|---|---|---|
| f luency | 2.316 | 0.131 | 7.193** | 0.008 | 5.662* | 0.019 |
| f lexibility | 4.113* | 0.045 | 4.554* | 0.035 | 6.452* | 0.013 |
| o riginality | 0.034 | 0.853 | 1.547 | 0.216 | 0.560 | 0.456 |

**Panel total effect**

**total effect**
| Outcome variable | F | p-value | F | p-value | F | p-value |
|---|---|---|---|---|---|---|
| f luency | 0.259 | 0.612 | 2.874 | 0.093 | 10.230** | 0.002 |
| f lexibility | 3.381 | 0.069 | 5.114* | 0.026 | 7.508** | 0.007 |
| o riginality | 0.714 | 0.400 | 2.287 | 0.133 | 0.369 | 0.545 |

*Notes:* Note. X = generative aI Intervention; W = Implicit t heory of Intelligence. *d enotes significant, p < 0.05, **denotes significant, p < 0.01.

### Table 3 (p. 23) — Table 3. t he mediating role of creativity between the degree of match and empowerment.

Cells found on the page: 20/20 (table_cells).

**Panel M = f luency Y = empowerment
estimated model f (1, 112) = 14.89, p < 0.001 f (2, 111) = 3.95, p < 0.002**

**M = f luency Y = empowerment
estimated model f (1, 112) = 14.89, p < 0.001 f (2, 111) = 3.95, p < 0.002**
| variable | β | SE | p | β | SE | p |
|---|---|---|---|---|---|---|
| X = degree of match | 2.09 | 0.54 | 0.0002 | 0.06 | 0.12 | 0.593 |
| M = f luency | – | – | – | 0.06 | 0.02 | 0.001 |
| Indirect effect of X on Y | β = 0.14, SE = 0.06, 95% CI = 0.042 to 0.260 |  |  |  |  |  |

**Panel M = f lexibility Y = empowerment
estimated model f (1, 112) = 10.59, p < 0.002 f (2, 111) = 4.28, p = 0.016**

**M = f lexibility Y = empowerment
estimated model f (1, 112) = 10.59, p < 0.002 f (2, 111) = 4.28, p = 0.016**
| variable | B | SE | p | β | SE | p |
|---|---|---|---|---|---|---|
| X = degree of match | 1.04 | 0.32 | 0.002 | 0.12 | 0.12 | 0.539 |
| M = f lexibility | – | – | – | 0.08 | 0.03 | 0.020 |
| Indirect effect of X on Y | β = 0.08, SE = 0.05, 95% CI = 0.003 to 0.199 |  |  |  |  |  |

### Figure 1(a) (p. 12) — Figure 1. (a) Planned contrast for implicit theory on fluency in experiment 1.

A chart showing the planned contrast for implicit theory on fluency.

### Figure 1(b) (p. 12) — Figure 1. (b) Planned contrast for implicit theory on flexibility in experiment 1.

A chart showing the planned contrast for implicit theory on flexibility.

### Figure 2(a) (p. 18) — Figure 2. (a) Planned contrast for implicit theory on fluency for task 1 (sound) in experiment 2.

A chart showing the planned contrast for implicit theory on fluency for task 1.

### Figure 2(b) (p. 18) — Figure 2. (b) Planned contrast for implicit theory on flexibility for task 1 (sound) in experiment 2.

A chart showing the planned contrast for implicit theory on flexibility for task 1.

### Figure 3(a) (p. 19) — Figure 3. (a) Planned contrast for implicit theory on fluency for task 3 (phone) in experiment 2.

A chart showing the planned contrast for implicit theory on fluency for task 3.

### Figure 3(b) (p. 19) — Figure 3. (b) Planned contrast for implicit theory on flexibility for task 3 (phone) in experiment 2.

A chart showing the planned contrast for implicit theory on flexibility for task 3.

### Figure 4(a) (p. 20) — Figure 4. (a) Planned contrast for implicit theory on fluency (total effect) in experiment 2.

A chart showing the planned contrast for implicit theory on total fluency.

### Figure 4(b) (p. 20) — Figure 4. (b) Planned contrast for implicit theory on flexibility (total effect) in experiment 2.

A chart showing the planned contrast for implicit theory on total flexibility.

### Figure 5 (p. 21) — Figure 5. Johnson–neyman plot ( W = implicit theory of intelligence, Y = fluency dimension of creativity).

A Johnson-Neyman plot examining the moderating effect on fluency.

### Figure 6 (p. 21) — Figure 6. Planned contrast for implicit theory on empowerment.

A chart showing the planned contrast for implicit theory on empowerment.

### Numbers stated in the text

- p. 3 ✓ “According to the latest McKinsey Global Survey on AI, 65% of respondents reported that their organizations use generative AI in daily operations (Singla et al. 2024).” — Percentage of respondents' organizations using generative AI in daily operations.
- p. 9 ✓ “A total of 300 online participants who resided in the United States through a UK-based online consumer panel company.” — Initial sample size for Experiment 1.
- p. 9 ✓ “Thirty-three participants failed to pass the manipulation check for AI assistance induction, 14 of them failed the attention check question embedded in the study (e.g. “For this question, please select ‘strongly disagree’”), and 10 of them provided irrelevant answers to the manipulation task.” — Number of participants excluded for various data quality reasons in Experiment 1.
- p. 10 ✓ “Additionally, one outlier whose answer in several key variables deviated three standard deviations from the mean.” — Number of statistical outliers identified and excluded in Experiment 1.
- p. 10 ✓ “Therefore, these participants were considered invalid and excluded from further analysis, leaving 242 valid participants included in the final analysis.” — Final valid sample size for Experiment 1.
- p. 10 ✓ “Of these valid responses, 48.3% are female and 48.8% are male (2.9% of participants indicated their gender as nonbinary or prefer not to say).” — Gender demographic breakdown of the sample in Experiment 1.
- p. 10 ✓ “The participants had an average age of 35.6 years old (SD = 11.4) and 50% of them held bachelor’s or higher degrees.” — Average age and education level of the sample in Experiment 1.
- p. 10 ✓ “Both groups began with the same recall task: participants were instructed to reflect on and describe their ideal “perfect day” in 200–300 words from a first-person perspective, as though recounting the experience to friends and family to increase personal involvement.” — Word count requirement for the recall task in Experiment 1.
- p. 10 ✓ “In a pretest involving ten marketing experts, prompting individuals to recount an ideal personal day encourages the generation of authentic, self-relevant narratives, compared to a general prompt to write a random story, increasing involvement.” — Sample size for the pretest of the recall task in Experiment 1.
- p. 10 ✓ “Please list as many different creative possible uses for ‘a book’ as possible in 3 min.” — Time limit for the verbal Alternate Uses Task in Experiment 1.
- p. 10 ✓ “The task automatically stopped when the 3-min timer ended.” — Automatic stop timer for the creative task in Experiment 1.
- p. 11 ✓ “A total of 89% of participants passed this check, confirming that they followed the instructions accurately.” — Percentage of participants who passed the manipulation check in Experiment 1.
- p. 11 ✓ “The two coders reached 85% of interrater correlation.” — Interrater reliability for assessing fluency and flexibility.
- p. 11 ✓ “Additionally, to control for the potential skewness of fluency (number of responses), originality was divided by the number of relevant responses to form the adjusted index for originality, reaching an interrater correlation of 93%.” — Interrater reliability for assessing originality.
- p. 11 ✓ “To test for the moderating role of implicit theory, three measurement items for the implicit theory of intelligence were averaged to form the index for the implicit theory of intelligence ( α = 0.96).” — Cronbach's alpha for the implicit theory of intelligence scale.
- p. 11 ✓ “The MANOVA analysis for the fluency dimension failed to show significant main effects of the AI intervention but indicated a strong main effect of implicit theory of intelligence (F(1, 238) = 11.91, p = 0.001).” — MANOVA main effect results of implicit theory on fluency.
- p. 12 ✓ “JoURNAL oF ADVERTISING 91 higher on the fluency dimension of creativity than entity theory ( M incremental = 12.99, SD incremental = 5.84; M entity = 10.77, SD entity = 4.83” — Means and standard deviations for fluency by implicit theory group.
- p. 12 ✓ “More importantly, we observed a significant two-way interaction (F(1, 238) = 4.60, p = 0.033).” — MANOVA interaction effect results on fluency.
- p. 12 ✓ “Specifically, there is no significant difference (F(1, 238) = 0.86, p = 0.356) between incremental theorists (M = 11.88, SD = 5.71, N = 69) and entity theorists ( M = 10.98, SD = 5.52, N = 65) in fluency dimension of creativity in without AI-intervention condition.” — Simple effects analysis on fluency in the condition without AI intervention.
- p. 12 ✓ “Conversely, incremental theorists ( M = 14.36, SD = 5.78, N = 56) score higher than entity theorists ( M = 10.50, SD = 3.82, N = 52) in the fluency dimension of creativity in AI-intervention condition (F(1, 238) = 16.47, p < 0.0001) (see Figure 1(a) ).” — Simple effects analysis on fluency in the AI intervention condition.
- p. 12 ✓ “Similarly, the MANOVA analysis for flexibility revealed no main effect of AI intervention, but indicated a significant main effect for implicit theory (F(1, 238) = 9.65, p = 0.002; M incremental = 8.98, SD incremental = 3.60; M entity = 7.74, SD entity = 3.03).” — MANOVA main effect results of implicit theory on flexibility.
- p. 13 ✓ “A significant two-way interaction was also observed (F(1, 238) = 4.25, p = 0.040).” — MANOVA interaction effect results on flexibility.
- p. 13 ✓ “In AI intervention condition, incremental theorist ( M = 9.64, SD = 3.57, N = 56), compared to entity theorist ( M = 7.42, SD = 2.73, N = 52), also scored higher in the flexibility dimension of creativity (F(1, 238) = 12.99, p < 0.0001).” — Simple effects analysis on flexibility in the AI intervention condition.
- p. 13 ✓ “When without the use of AI, there is no significant difference (F(1, 238) = 0.58, p = 0.448) between incremental theorists ( M = 8.45, SD = 3.56, N = 69) and entity theorists ( M = 8.00, SD = 3.25, N = 65) (see Figure 1(b) ).” — Simple effects analysis on flexibility in the condition without AI intervention.
- p. 15 ✓ “To consider a more sustained and realistic use of ChatGPT, a series of tasks were designed requiring over 30 mins use of generative AI.” — Duration designed for the tasks to simulate realistic generative AI usage in Experiment 2.
- p. 15 ✓ “A pretest was conducted at a major university involving 21 graduate students to assess and rate the level of difficulty of 10 story creation prompts on a 5-point scale, where 5 indicated very difficult and 1 indicated not difficult at all.” — Pretest sample size and evaluation metric for rating story prompt difficulty in Experiment 2.
- p. 15 ✓ “Based on the pretest results, a series of three different story prompts were included for the experiment, each representing easy ( M = 2.52, SD = 1.29), medium ( M = 3.62, SD = 1.24), and difficult ( M = 4.14, SD = 1.01) levels of story creation difficulty (see Appendix A ).” — Difficulty levels of the selected story prompts derived from pretest results.
- p. 15 ✓ “Participants were instructed to create short stories (approximately 200–300 words) based on these prompts.” — Word count requirement for story creation tasks in Experiment 2.
- p. 16 ✓ “A total of 120 individuals participated in the laboratory experiment for a small compensation.” — Initial participant count for the laboratory experiment (Experiment 2).
- p. 16 ✓ “Among them, 85 of the participants are recruited from a large university in Taiwan.” — Number of participants recruited from a university setting for Experiment 2.
- p. 16 ✓ “The latter 35 participants were recruited outside the campus and participants were advertising- or marketing-related professions.” — Number of participants recruited from professional settings outside the campus for Experiment 2.
- p. 16 ✓ “Two participants failed to pass the attention questions and four additional responses were incomplete.” — Number of participants excluded from the laboratory experiment due to failed attention checks or incomplete responses.
- p. 16 ✓ “Therefore, the final data set was 114 participants in total.” — Final valid sample size for Experiment 2.
- p. 16 ✓ “Among our participants, 30% were male and 70% were female.” — Gender demographic breakdown of the sample in Experiment 2.
- p. 16 ✓ “The average age was 26.3 years old.” — Average age of the participants in Experiment 2.
- p. 16 ✓ “68% were participants without work experience (students) and 32% had at least one year work experience.” — Work experience demographics of the sample in Experiment 2.
- p. 16 ✓ “More importantly, 26% of participants were marketing and advertising-related professions such as academic professors, marketing managers, and advertising content creators.” — Percentage of participants holding marketing and advertising-related professions.
- p. 16 ✓ “Participants were instructed to provide as many relevant and creative answers as possible for “objects that can make a sound, ” for “a book, ” and “a phone” in 3 min for each of the three prompts.” — Time limit allocated for the creative performance tasks for each prompt in Experiment 2.
- p. 17 ✓ “Three items measured the implicit theory of intelligence ( α = 0.78) and three items measured the implicit theory of morality ( α = 0.80).” — Reliability (Cronbach's alpha) of the implicit theory measurement scales.
- p. 17 ✓ “Sense of empowerment ( α = 0.89) was measured by nine items of the self-efficacy subscale developed by Rogers et al. ( 1997).” — Reliability (Cronbach's alpha) of the empowerment measurement scale.
- p. 17 ✓ “In other words, the correlation between AI intervention and the implicit theory of intelligence is −0.096 ( p-value = 0.310), which also eliminates the potential multicollinearity issue since our two main independent variables are not correlated.” — Correlation coefficient between the AI intervention variable and implicit theory of intelligence.
- p. 17 ✓ “For task 1, a MACOVA on fluency dimension failed to identify the main effect of AI intervention but a significant main effect of implicit theory (F(1, 107) = 5.88, p = 0.017), incremental theorists ( M = 17.75, SD = 6.03, N = 56) score higher on fluency than entity theorists ( M = 14.93, SD = 5.78, N = 58).” — MACOVA main effect analysis results on fluency for task 1.
- p. 17 ✓ “More important, a significant two-way interaction (F(1, 107) = 9.41, p = 0.003) was observed.” — MACOVA interaction effect results on fluency for task 1.
- p. 17 ✓ “Consistency with our prediction, incremental theorist individuals in the AI-intervention condition scored higher on the fluency dimension of creativity than entity theorists ( M incremental = 19.47, SD incremental = 6.39; M entity = 13.55, SD entity = 4.87; F(1, 107) = 13.58, p = 0.001) (See Figure 2(a) ).” — Simple effects analysis on fluency in the AI intervention condition for task 1.
- p. 17 ✓ “Similarly, a MACOVA conducted on the flexibility dimension failed to identify the main effect of AI-intervention and implicit theory. However, it revealed a significant two-way interaction (F(1, 107) = 4.60, p = 0.034).” — MACOVA interaction effect results on flexibility for task 1.
- p. 17 ✓ “Incremental theorists also score higher on the flexibility dimension of creativity than entity theorists ( M incremental = 11.17, SD incremental = 3.71; M entity = 8.72, SD entity = 3.24; F(1, 107) = 4.59, p = 0.037), supporting H4b (see Figure 2(b) ).” — Simple effects analysis comparing incremental and entity theorists on flexibility for task 1.
- p. 18 ✓ “For task 3, a MACOVA on fluency dimension failed to identify the main effect of AI-intervention but revealed a significant main effect of implicit theory (F(1, 107) = 7.19, p = 0.008).” — MACOVA main effect analysis results of implicit theory on fluency for task 3.
- p. 18 ✓ “Overall, incremental theorists ( M = 15.66, SD = 4.79, N = 56) score higher on the fluency dimension of creativity than entity theorists ( M = 13.10, SD = 4.33, N = 58).” — Group means and standard deviations for fluency by implicit theory for task 3.
- p. 18 ✓ “A significant two-way interaction was also found (F(1, 107) = 5.66, p = 0.019).” — MACOVA interaction effect results on fluency for task 3.
- p. 18 ✓ “Specifically, incremental theorists score higher on the fluency dimension of creativity than entity theorists ( M incremental = 17.23, SD incremental = 4.85; M entity = 12.79, SD entity = 4.45; F(1, 107) = 11.29, p = 0.001).” — Simple effects analysis on fluency comparing incremental and entity theorists for task 3.
- p. 18 ✓ “Following the same pattern but slightly different, a MACOVA on the flexibility dimension revealed a significant main effect for both AI-intervention (F(1, 107) = 4.11, p = 0.045) and implicit theory (F(1, 107) = 4.54, p = 0.035).” — MACOVA main effect analysis results on flexibility for task 3.
- p. 19 ✗ “With AI-intervention (M = 10.15, SD = 3.69, N = 59) condition scored higher in flexibility than without AI-intervention condition ( M = 8.89, SD = 2.69, N = 55) and incremental theorists (M = 10.29, SD = 3.65, N = 56) have higher score in flexibility dimension than entity theorists ( M = 8.83, SD = 2.75, N = 58).” — Group means for flexibility comparing AI intervention states and implicit theory groups for task 3.
- p. 19 ✓ “More importantly, a significant two-way interaction was observed (F(1, 107) = 6.45, p = 0.013).” — MACOVA interaction effect results on flexibility for task 3.
- p. 19 ✓ “Individuals with generative-AI intervention scored higher on the flexibility dimension for incremental theorists than entity theorists ( M incremental = 11.57, SD incremental = 3.87; M entity = 8.69, SD entity = 2.88; F(1, 107) = 9.33, p = 0.004), finding support for H4b for task 3 ( Figure 3(b) ).” — Simple effects analysis on flexibility comparing implicit theorists within the AI intervention condition for task 3.
- p. 19 ✓ “However, we observed a significant two-way dimension (F(1, 107) = 10.23, p = 0.002).” — MACOVA interaction effect results on the combined fluency index.
- p. 19 ✓ “Individuals in AI-intervention condition score higher on the index of fluency for incremental theorists than for entity theorists ( M incremental = 16.47, SD incremental = 4.75; M entity = 12.34, SD entity = 3.45; F(1, 107) = 12.69, p = 0.001), supporting H4a ( Figure 4(a) ).” — Simple effects analysis on the combined fluency index in the AI intervention condition.
- p. 19 ✓ “Similarly, a MACOVA analysis of the flexibility dimension revealed no main effect of AI-intervention but a significant main effect of implicit theory (F(1, 107) = 5.11, p = 0.026).” — MACOVA main effect analysis results on the combined flexibility index.
- p. 19 ✓ “Generally, incremental theorists ( M = 9.92, SD = 2.78, N = 56) score higher on the fluency dimension of creativity than entity theorists ( M = 8.76, SD = 2.17, N = 58).” — Group means for the combined fluency index by implicit theory group.
- p. 19 ✓ “We also found a significant two-way interaction (F(1, 107) = 7.51, p = 0.007).” — MACOVA interaction effect results on the combined flexibility index.
- p. 19 ✓ “In the generative-AI intervention condition, incremental theorists also have a higher score on the index of flexibility than entity theorists ( M incremental = 10.90, SD incremental = 2.92; M entity = 8.62, SD entity = 2.42; F(1, 107) = 10.05, p = 0.003), finding support for H4b ( Figure 4(b) ).” — Simple effects analysis on the combined flexibility index in the AI intervention condition.
- p. 20 ✓ “The interaction results for total effect revealed a significant relationship for the model of fluency ( t = −2.381, p = 0.027), but not the model of flexibility or originality.” — Floodlight analysis interaction results on the total effect model for fluency.
- p. 20 ✓ “The moderating effect on fluency was significant for participants with a low score (incremental theorists) in the implicit theory of intelligence (i.e. with 1 SD below the mean, incremental theorist; β = 2.51, SE = 1.24, p = 0.045) but not significant for participants with a high score (entity theory) (i.e. with 1 SD above the mean, entity theorist; β = −1.38, SE = 1.15, p = 0.231) (Figure 5 ).” — Floodlight analysis results evaluating the conditional moderating effect on fluency.
- p. 21 ✓ “However, there was a significant two-way interaction between AI intervention and the implicit theory of intelligence (F(1, 107) = 4.20, p = 0.043) (see Figure 6 ).” — MACOVA interaction effect results on psychological empowerment.
- p. 21 ✓ “Incremental theorists in with-AI-intervention condition also scored higher on the index of empowerment than entity theorists (M incremental = 4.34, SD incremental = 0.95; M entity = 3.66, SDentity = 0.58; F(1, 107) = 4.83, p = 0.032), finding support for H6a.” — Simple effects analysis on empowerment in the AI intervention condition.
- p. 21 ✓ “Furthermore, differential effects were not found in the without-AI-intervention condition (F(1, 107) = 0.21, p = 0.652), supporting H6b.” — Simple effects analysis on empowerment in the condition without AI intervention.
- p. 23 ✓ “Degree of match revealed a positive and significant influence on the index of fluency ( β = 2.09, SE = 0.54; t = 3.86, p < 0.001), but not on empowerment.” — Regression results evaluating the effect of the degree of match on the fluency index.
- p. 23 ✓ “While the index of fluency showed a positive and significant effect on empowerment ( β = 0.06, SE = 0.54; t = 3.29, p = 0.001).” — Regression results evaluating the effect of the fluency index on empowerment.
- p. 23 ✓ “More importantly, the indirect effect is significant ( β = 0.14, SE = 0.06, 95% CI = 0.04 to 0.26), indicating a mediation relationship between degree of match and empowerment through fluency.” — Indirect mediation effect size and confidence intervals for fluency mediating empowerment.
- p. 23 ✓ “The degree of match has a positive and significant influence on the index of flexibility ( β = 1.04, SE = 0.32; t = 3.25, p = 0.002), but also not on empowerment.” — Regression results evaluating the effect of the degree of match on the flexibility index.
- p. 23 ✓ “Similarly, the index of flexibility showed a significant influence on empowerment ( β = 0.08, SE = 0.03; t = 2.36, p = 0.020) (see Table 3 ).” — Regression results evaluating the effect of the flexibility index on empowerment.
- p. 23 ✓ “The degree of match does not have a significant influence on empowerment ( β = 0.20, SE = 0.12; t = 1.70, p = 0.093).” — Regression results evaluating the direct effect of the degree of match on empowerment.
- p. 25 ✓ “Brand perceptions were pretested using a sample of 33 U.S. based participants recruited via Amazon Mechanical Turk to rate their attitudes toward each brand on a five-point scale.” — Sample size and scale range for the brand perception pretest.
- p. 25 ✓ “Results indicated that LEGO received the most favorable brand evaluations (M = 4.35, SD = 0.70), while Facebook received the least favorable ( M = 3.65, SD = 1.41).” — Descriptive statistics reflecting brand evaluations for LEGO and Facebook.
- p. 25 ✓ “To minimize the potential confounding influence of extreme brand attitudes, three brands with moderate yet positive evaluations – IKEA ( M = 4.11, SD = 0.83), McDonald’s (M = 4.05, SD = 0.95), and Shell ( M = 4.00, SD = 1.07) – were selected as focal brands for our study.” — Descriptive statistics reflecting brand evaluations for the focal brands selected for the study.
- p. 25 ✓ “A total of 37 participants from a major university in the United States were recruited to participate in a pretest.” — Sample size for the ad creativity pretest.
- p. 25 ✓ “Participants were presented 10 ads sourced from Pinterest for each of three target brands: IKEA, McDonald’s, and Shell.” — Number of advertisements presented per brand in the ad creativity pretest.
- p. 25 ✓ “They were then asked to evaluate the creativity of each ad using a 7-point Likert scale.” — Point scale used for the creativity evaluation in the ad pretest.
- p. 25 ✓ “Among these 10 ads, one of the IKEA advertisements received the highest creativity rating ( M = 5.52, SD = 0.91), while one of the Shell advertisements received the lowest rating ( M = 3.55, SD = 1.08).” — Descriptive statistics detailing ad creativity ratings for the selected high and low creativity ads.
- p. 25 ✓ “A total of 272 participants who reside in the United States were recruited from Prolific.ac.” — Initial participant count recruited for the follow-up study.
- p. 25 ✓ “Sixteen participants failed to pass the manipulation check for ad formation, 15 of them failed the attention check question embedded in the study (e.g. “For this question, please select ‘strongly disagree’”).” — Number of participants excluded from the follow-up study based on manipulation and attention checks.
- p. 25 ✓ “Therefore, the final data set resulted in 241 participants.” — Final valid sample size for the follow-up study.
- p. 25 ✓ “47.1% of participants were females, and 65% of them held college or above degrees.” — Gender and education demographics for the sample in the follow-up study.
- p. 25 ✓ “The average age of our participants is 40.1 years old.” — Average age of the participants in the follow-up study.
- p. 26 ✓ “The perceived creativity was adapted from Flaherty, Weinberger, and Gulas ( 2004) with three items asking participants’ perception toward the ad on a 7-point bipolar scale (very creative/not creative, very original/not original, very innovative/not innovative; α = 0.92 for IKEA, α = 0.96 for Shell).” — Reliability (Cronbach's alpha) and scale details for measuring perceived creativity.
- p. 26 ✓ “The attitude toward ad is measured by three items measuring positive feelings toward the ad on a 7-point Likert scale (which of the following feelings did you experience when you saw the ad? (1) Delighted (2) Happy (3) Cheerful; Howard 1992; α = 0.86 for IKEA, α = 0.93 for Shell).” — Reliability (Cronbach's alpha) and scale details for measuring attitude toward the ad.
- p. 26 ✓ “Attitude toward the organization was measured with three items ( α = 0.97 for IKEA, α = 0.93 for Shell) on a 7-point bipolar scale (What is your attitude toward the brand in the ad? (1) Good/Bad, (2) Negative/Positive, (3) Unpleasant/Pleasant), reflecting participants’ evaluations of the brand (Park, Kang, and Markman 2023).” — Reliability (Cronbach's alpha) and scale details for measuring attitude toward the organization.
- p. 26 ✓ “The perceived creativity in the high creative condition (M = 5.45) was significantly higher than the low creative condition ( M = 5.17) (t = 2.226, p = 0.027), indicating a successful manipulation of ad creativity.” — T-test results confirming successful manipulation of ad creativity.
- p. 26 ✓ “An ANOVA on attitude toward ad revealed a significant role of ad formation (F(1, 238) = 4.615, p = 0.033): ad created by an AI assistant reveal higher favorable response (M = 6.49, SD= 0.90) compared to ad created by a professional agent ( M = 6.19, SD= 1.23).” — ANOVA results and descriptive statistics reflecting attitudes toward ads created by AI versus humans.
- p. 26 ✓ “Following, an ANOVA on brand attitude in high creative ad condition also revealed a significant role of ad formation (F(1, 238) = 4.581, p = 0.033): AI-assisted ad received higher scores on brand attitude ( M = 5.83, SD= 1.15) than human-created ad ( M = 5.45, SD = 1.57).” — ANOVA results and descriptive statistics reflecting brand attitudes based on ad formation in the high creative condition.
- p. 26 ✓ “On the contrary, an AN OVA on attitude toward ad revealed no significant result in the low creative condition (F(1, 238) = 0.789, p = 0.375).” — ANOVA results regarding attitude toward the ad within the low creative condition.
- p. 26 ✓ “Similarly, an ANOVA on brand attitude showed no significant relationship (F(1, 238) = 0.147, p = 0.702).” — ANOVA results regarding brand attitude within the low creative condition.

## c. The estimates mapped to the estimands

### E1 — In Experiment 1: Alternate Uses Task (book), With AI intervention (Experiment 1) versus Without AI intervention (Experiment 1) on Fluency.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E1_1 | main | Table 1, col X F, row f luency | MANOVA main effect of generative AI intervention |  |  |  |  |  |  | 242 |  |  |  |  |  |  | 0.15 |  | 2.081 |  | p. 13 ✓ “\| f luency \| 2.081 \| 0.150 \| 11.906** \| 0.001 \| 4.603* \| 0.033 \|” | p. 11 ✓ “The MANOVA analysis for the fluency dimension failed to show significant main effects of the AI intervention...” |

*Why E1_1 is the main estimate:* Main specification testing the direct effect of AI intervention on fluency in Experiment 1.

### E2 — In Experiment 1: Alternate Uses Task (book), With AI intervention (Experiment 1) versus Without AI intervention (Experiment 1) on Fluency, for incremental theorists vs entity theorists.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E2_1 | main | Table 1, col X × W F, row f luency | MANOVA interaction effect of generative AI intervention and implicit theory |  |  |  |  |  |  | 242 |  |  |  |  |  |  | 0.033 | 0.033 | 4.603 |  | p. 13 ✓ “\| f luency \| 2.081 \| 0.150 \| 11.906** \| 0.001 \| 4.603* \| 0.033 \|” | p. 12 ✓ “More importantly, we observed a significant two-way interaction (F(1, 238) = 4.60, p = 0.033).” |

*Why E2_1 is the main estimate:* Main specification reporting the interaction between AI and implicit theory.

### E3 — In Experiment 1: Alternate Uses Task (book), With AI intervention (Experiment 1) versus Without AI intervention (Experiment 1) on Flexibility.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E3_1 | main | Table 1, col X F, row f lexibility | MANOVA main effect of generative AI intervention |  |  |  |  |  |  | 242 |  |  |  |  |  |  | 0.474 |  | 0.515 |  | p. 13 ✓ “\| f lexibility \| 0.515 \| 0.474 \| 9.647** \| 0.002 \| 4.245* \| 0.040 \|” | p. 12 ✓ “Similarly, the MANOVA analysis for flexibility revealed no main effect of AI intervention...” |

*Why E3_1 is the main estimate:* Main specification testing the direct effect on flexibility.

### E4 — In Experiment 1: Alternate Uses Task (book), With AI intervention (Experiment 1) versus Without AI intervention (Experiment 1) on Flexibility, for incremental theorists vs entity theorists.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E4_1 | main | Table 1, col X × W F, row f lexibility | MANOVA interaction effect of generative AI intervention and implicit theory |  |  |  |  |  |  | 242 |  |  |  |  |  |  | 0.04 | 0.040 | 4.245 |  | p. 13 ✓ “\| f lexibility \| 0.515 \| 0.474 \| 9.647** \| 0.002 \| 4.245* \| 0.040 \|” | p. 13 ✓ “A significant two-way interaction was also observed (F(1, 238) = 4.25, p = 0.040).” |

*Why E4_1 is the main estimate:* Main specification testing the interaction on flexibility.

### E5 — In Experiment 1: Alternate Uses Task (book), With AI intervention (Experiment 1) versus Without AI intervention (Experiment 1) on Originality.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E5_1 | main | Table 1, col X F, row o riginality | MANOVA main effect of generative AI intervention |  |  |  |  |  |  | 242 |  |  |  |  |  |  | 0.992 |  | 0.001 |  | p. 13 ✓ “\| o riginality \| 0.001 \| 0.992 \| 0.015 \| 0.904 \| 0.006 \| 0.939 \|” | p. 13 ✓ “Lastly, MANOVA results for originality revealed no main effect or interaction.” |

*Why E5_1 is the main estimate:* Main specification testing the direct effect on originality.

### E6 — In Experiment 1: Alternate Uses Task (book), With AI intervention (Experiment 1) versus Without AI intervention (Experiment 1) on Originality, for incremental theorists vs entity theorists.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E6_1 | main | Table 1, col X × W F, row o riginality | MANOVA interaction effect of generative AI intervention and implicit theory |  |  |  |  |  |  | 242 |  |  |  |  |  |  | 0.939 |  | 0.006 |  | p. 13 ✓ “\| o riginality \| 0.001 \| 0.992 \| 0.015 \| 0.904 \| 0.006 \| 0.939 \|” |  |

*Why E6_1 is the main estimate:* Main specification testing the interaction on originality.

### E7 — In Experiment 2: Alternate Uses Task (sound), With AI intervention (Experiment 2) versus Without AI intervention (Experiment 2) on Fluency.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E7_1 | main | Table 2, panel task 1: sound, col X F, row f luency | MACOVA main effect of AI intervention |  |  |  |  |  |  | 114 |  |  |  |  |  |  | 0.821 |  | 0.051 |  | p. 19 ✓ “\| f luency \| 0.051 \| 0.821 \| 5.88* \| 0.017 \| 9.41** \| 0.003 \|” | p. 17 ✓ “For task 1, a MACOVA on fluency dimension failed to identify the main effect of AI intervention...” |

*Why E7_1 is the main estimate:* Main test reported for task 1 direct effect on fluency.

### E8 — In Experiment 2: Alternate Uses Task (sound), With AI intervention (Experiment 2) versus Without AI intervention (Experiment 2) on Fluency, for incremental theorists vs entity theorists.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E8_1 | main | Table 2, panel task 1: sound, col X × W F, row f luency | MACOVA interaction effect of AI intervention and implicit theory |  |  |  |  |  |  | 114 |  |  |  |  |  |  | 0.003 | 0.003 | 9.41 |  | p. 19 ✓ “\| f luency \| 0.051 \| 0.821 \| 5.88* \| 0.017 \| 9.41** \| 0.003 \|” | p. 17 ✓ “More important, a significant two-way interaction (F(1, 107) = 9.41, p = 0.003) was observed.” |

*Why E8_1 is the main estimate:* Main test reported for task 1 interaction on fluency.

### E9 — In Experiment 2: Alternate Uses Task (sound), With AI intervention (Experiment 2) versus Without AI intervention (Experiment 2) on Flexibility.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E9_1 | main | Table 2, panel task 1: sound, col X F, row f lexibility | MACOVA main effect of AI intervention |  |  |  |  |  |  | 114 |  |  |  |  |  |  | 0.29 |  | 1.130 |  | p. 19 ✓ “\| f lexibility \| 1.130 \| 0.290 \| 2.502 \| 0.117 \| 4.597* \| 0.034 \|” | p. 17 ✓ “Similarly, a MACOVA conducted on the flexibility dimension failed to identify the main effect of AI-intervention and implicit theory.” |

*Why E9_1 is the main estimate:* Main test reported for task 1 direct effect on flexibility.

### E10 — In Experiment 2: Alternate Uses Task (sound), With AI intervention (Experiment 2) versus Without AI intervention (Experiment 2) on Flexibility, for incremental theorists vs entity theorists.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E10_1 | main | Table 2, panel task 1: sound, col X × W F, row f lexibility | MACOVA interaction effect of AI intervention and implicit theory |  |  |  |  |  |  | 114 |  |  |  |  |  |  | 0.034 | 0.034 | 4.597 |  | p. 19 ✓ “\| f lexibility \| 1.130 \| 0.290 \| 2.502 \| 0.117 \| 4.597* \| 0.034 \|” | p. 17 ✓ “However, it revealed a significant two-way interaction (F(1, 107) = 4.60, p = 0.034).” |

*Why E10_1 is the main estimate:* Main test reported for task 1 interaction on flexibility.

### E11 — In Experiment 2: Alternate Uses Task (sound), With AI intervention (Experiment 2) versus Without AI intervention (Experiment 2) on Originality.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E11_1 | main | Table 2, panel task 1: sound, col X F, row o riginality | MACOVA main effect of AI intervention |  |  |  |  |  |  | 114 |  |  |  |  |  |  | 0.218 |  | 1.532 |  | p. 19 ✓ “\| o riginality \| 1.532 \| 0.218 \| 0.264 \| 0.609 \| 0.968 \| 0.327 \|” |  |

*Why E11_1 is the main estimate:* Main test reported for task 1 direct effect on originality.

### E12 — In Experiment 2: Alternate Uses Task (sound), With AI intervention (Experiment 2) versus Without AI intervention (Experiment 2) on Originality, for incremental theorists vs entity theorists.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E12_1 | main | Table 2, panel task 1: sound, col X × W F, row o riginality | MACOVA interaction effect of AI intervention and implicit theory |  |  |  |  |  |  | 114 |  |  |  |  |  |  | 0.327 |  | 0.968 |  | p. 19 ✓ “\| o riginality \| 1.532 \| 0.218 \| 0.264 \| 0.609 \| 0.968 \| 0.327 \|” |  |

*Why E12_1 is the main estimate:* Main test reported for task 1 interaction on originality.

### E13 — In Experiment 2: Alternate Uses Task (book), With AI intervention (Experiment 2) versus Without AI intervention (Experiment 2) on Fluency.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E13_1 | main | Table 2, panel task 2: book, col X F, row f luency | MACOVA main effect of AI intervention |  |  |  |  |  |  | 114 |  |  |  |  |  |  | 0.793 |  | 0.069 |  | p. 19 ✓ “\| f luency \| 0.069 \| 0.793 \| 0.505 \| 0.479 \| 2.020 \| 0.158 \|” | p. 17 ✓ “Surprisingly, for task 2, MACOVA on all creative dimensions failed to identify either the main effect or interaction.” |

*Why E13_1 is the main estimate:* Main test reported for task 2 direct effect on fluency.

### E14 — In Experiment 2: Alternate Uses Task (book), With AI intervention (Experiment 2) versus Without AI intervention (Experiment 2) on Fluency, for incremental theorists vs entity theorists.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E14_1 | main | Table 2, panel task 2: book, col X × W F, row f luency | MACOVA interaction effect of AI intervention and implicit theory |  |  |  |  |  |  | 114 |  |  |  |  |  |  | 0.158 |  | 2.020 |  | p. 19 ✓ “\| f luency \| 0.069 \| 0.793 \| 0.505 \| 0.479 \| 2.020 \| 0.158 \|” |  |

*Why E14_1 is the main estimate:* Main test reported for task 2 interaction on fluency.

### E15 — In Experiment 2: Alternate Uses Task (book), With AI intervention (Experiment 2) versus Without AI intervention (Experiment 2) on Flexibility.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E15_1 | main | Table 2, panel task 2: book, col X F, row f lexibility | MACOVA main effect of AI intervention |  |  |  |  |  |  | 114 |  |  |  |  |  |  | 0.265 |  | 1.256 |  | p. 19 ✓ “\| f lexibility \| 1.256 \| 0.265 \| 2.127 \| 0.148 \| 2.411 \| 0.123 \|” |  |

*Why E15_1 is the main estimate:* Main test reported for task 2 direct effect on flexibility.

### E16 — In Experiment 2: Alternate Uses Task (book), With AI intervention (Experiment 2) versus Without AI intervention (Experiment 2) on Flexibility, for incremental theorists vs entity theorists.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E16_1 | main | Table 2, panel task 2: book, col X × W F, row f lexibility | MACOVA interaction effect of AI intervention and implicit theory |  |  |  |  |  |  | 114 |  |  |  |  |  |  | 0.123 |  | 2.411 |  | p. 19 ✓ “\| f lexibility \| 1.256 \| 0.265 \| 2.127 \| 0.148 \| 2.411 \| 0.123 \|” |  |

*Why E16_1 is the main estimate:* Main test reported for task 2 interaction on flexibility.

### E17 — In Experiment 2: Alternate Uses Task (book), With AI intervention (Experiment 2) versus Without AI intervention (Experiment 2) on Originality.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E17_1 | main | Table 2, panel task 2: book, col X F, row o riginality | MACOVA main effect of AI intervention |  |  |  |  |  |  | 114 |  |  |  |  |  |  | 0.387 |  | 0.754 |  | p. 19 ✓ “\| o riginality \| 0.754 \| 0.387 \| 1.696 \| 0.196 \| 0.279 \| 0.599 \|” |  |

*Why E17_1 is the main estimate:* Main test reported for task 2 direct effect on originality.

### E18 — In Experiment 2: Alternate Uses Task (book), With AI intervention (Experiment 2) versus Without AI intervention (Experiment 2) on Originality, for incremental theorists vs entity theorists.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E18_1 | main | Table 2, panel task 2: book, col X × W F, row o riginality | MACOVA interaction effect of AI intervention and implicit theory |  |  |  |  |  |  | 114 |  |  |  |  |  |  | 0.599 |  | 0.279 |  | p. 19 ✓ “\| o riginality \| 0.754 \| 0.387 \| 1.696 \| 0.196 \| 0.279 \| 0.599 \|” |  |

*Why E18_1 is the main estimate:* Main test reported for task 2 interaction on originality.

### E19 — In Experiment 2: Alternate Uses Task (phone), With AI intervention (Experiment 2) versus Without AI intervention (Experiment 2) on Fluency.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E19_1 | main | Table 2, panel task 3: phone, col X F, row f luency | MACOVA main effect of AI intervention |  |  |  |  |  |  | 114 |  |  |  |  |  |  | 0.131 |  | 2.316 |  | p. 19 ✓ “\| f luency \| 2.316 \| 0.131 \| 7.193** \| 0.008 \| 5.662* \| 0.019 \|” | p. 18 ✓ “For task 3, a MACOVA on fluency dimension failed to identify the main effect of AI-intervention...” |

*Why E19_1 is the main estimate:* Main test reported for task 3 direct effect on fluency.

### E20 — In Experiment 2: Alternate Uses Task (phone), With AI intervention (Experiment 2) versus Without AI intervention (Experiment 2) on Fluency, for incremental theorists vs entity theorists.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E20_1 | main | Table 2, panel task 3: phone, col X × W F, row f luency | MACOVA interaction effect of AI intervention and implicit theory |  |  |  |  |  |  | 114 |  |  |  |  |  |  | 0.019 |  | 5.662 |  | p. 19 ✓ “\| f luency \| 2.316 \| 0.131 \| 7.193** \| 0.008 \| 5.662* \| 0.019 \|” | p. 18 ✓ “A significant two-way interaction was also found (F(1, 107) = 5.66, p = 0.019).” |

*Why E20_1 is the main estimate:* Main test reported for task 3 interaction on fluency.

### E21 — In Experiment 2: Alternate Uses Task (phone), With AI intervention (Experiment 2) versus Without AI intervention (Experiment 2) on Flexibility.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E21_1 | main | Table 2, panel task 3: phone, col X F, row f lexibility | MACOVA main effect of AI intervention | 55 | 8.89 | 2.69 | 59 | 10.15 | 3.69 | 114 |  |  |  |  |  |  | 0.045 | 0.045 | 4.113 |  | p. 19 ✓ “\| f lexibility \| 4.113* \| 0.045 \| 4.554* \| 0.035 \| 6.452* \| 0.013 \|” | p. 19 ✗ “With AI-intervention (M = 10.15, SD = 3.69, N = 59) condition scored higher in flexibility than without AI-intervention condition ( M = 8.89, SD = 2.69, N = 55)” |

*Why E21_1 is the main estimate:* Main test reported for task 3 direct effect on flexibility.

### E22 — In Experiment 2: Alternate Uses Task (phone), With AI intervention (Experiment 2) versus Without AI intervention (Experiment 2) on Flexibility, for incremental theorists vs entity theorists.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E22_1 | main | Table 2, panel task 3: phone, col X × W F, row f lexibility | MACOVA interaction effect of AI intervention and implicit theory |  |  |  |  |  |  | 114 |  |  |  |  |  |  | 0.013 | 0.013 | 6.452 |  | p. 19 ✓ “\| f lexibility \| 4.113* \| 0.045 \| 4.554* \| 0.035 \| 6.452* \| 0.013 \|” | p. 19 ✓ “More importantly, a significant two-way interaction was observed (F(1, 107) = 6.45, p = 0.013).” |

*Why E22_1 is the main estimate:* Main test reported for task 3 interaction on flexibility.

### E23 — In Experiment 2: Alternate Uses Task (phone), With AI intervention (Experiment 2) versus Without AI intervention (Experiment 2) on Originality.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E23_1 | main | Table 2, panel task 3: phone, col X F, row o riginality | MACOVA main effect of AI intervention |  |  |  |  |  |  | 114 |  |  |  |  |  |  | 0.853 |  | 0.034 |  | p. 19 ✓ “\| o riginality \| 0.034 \| 0.853 \| 1.547 \| 0.216 \| 0.560 \| 0.456 \|” |  |

*Why E23_1 is the main estimate:* Main test reported for task 3 direct effect on originality.

### E24 — In Experiment 2: Alternate Uses Task (phone), With AI intervention (Experiment 2) versus Without AI intervention (Experiment 2) on Originality, for incremental theorists vs entity theorists.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E24_1 | main | Table 2, panel task 3: phone, col X × W F, row o riginality | MACOVA interaction effect of AI intervention and implicit theory |  |  |  |  |  |  | 114 |  |  |  |  |  |  | 0.456 |  | 0.560 |  | p. 19 ✓ “\| o riginality \| 0.034 \| 0.853 \| 1.547 \| 0.216 \| 0.560 \| 0.456 \|” |  |

*Why E24_1 is the main estimate:* Main test reported for task 3 interaction on originality.

### E25 — In Experiment 2: Pooled creative performance across tasks, With AI intervention (Experiment 2) versus Without AI intervention (Experiment 2) on Fluency.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E25_1 | main | Table 2, panel total effect, col X F, row f luency | MACOVA main effect of AI intervention on combined fluency |  |  |  |  |  |  | 114 |  |  |  |  |  |  | 0.612 |  | 0.259 |  | p. 19 ✓ “\| f luency \| 0.259 \| 0.612 \| 2.874 \| 0.093 \| 10.230** \| 0.002 \|” | p. 19 ✓ “A MACOVA on the index of fluency dimensions reveals no main effect for both AI-intervention and implicit theory.” |

*Why E25_1 is the main estimate:* Main test reported for pooled effect on fluency.

### E26 — In Experiment 2: Pooled creative performance across tasks, With AI intervention (Experiment 2) versus Without AI intervention (Experiment 2) on Fluency, for incremental theorists vs entity theorists.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E26_1 | main | Table 2, panel total effect, col X × W F, row f luency | MACOVA interaction effect of AI intervention and implicit theory on combined fluency |  |  |  |  |  |  | 114 |  |  |  |  |  |  | 0.002 | 0.002 | 10.230 |  | p. 19 ✓ “\| f luency \| 0.259 \| 0.612 \| 2.874 \| 0.093 \| 10.230** \| 0.002 \|” | p. 19 ✓ “However, we observed a significant two-way dimension (F(1, 107) = 10.23, p = 0.002).” |

*Why E26_1 is the main estimate:* Main test reported for pooled interaction on fluency.

### E27 — In Experiment 2: Pooled creative performance across tasks, With AI intervention (Experiment 2) versus Without AI intervention (Experiment 2) on Fluency, for incremental theorists.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E27_1 | main | text | Floodlight analysis using PROCESS model 1 to examine simple effect on total fluency for incremental theorists (1 SD below mean) |  |  |  |  |  |  | 114 | 2.51 | 2.51 | regression_coefficient | count | 1.24 |  | 0.045 | 0.045 |  |  | p. 20 ✓ “The moderating effect on fluency was significant for participants with a low score (incremental theorists) in the implicit theory of intelligence (i.e. with 1 SD below the mean, incremental theorist; β = 2.51, SE = 1.24, p = 0.045)” |  |

*Why E27_1 is the main estimate:* Only estimate for this subgroup comparison in the text.

### E28 — In Experiment 2: Pooled creative performance across tasks, With AI intervention (Experiment 2) versus Without AI intervention (Experiment 2) on Fluency, for entity theorists.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E28_1 | main | text | Floodlight analysis using PROCESS model 1 to examine simple effect on total fluency for entity theorists (1 SD above mean) |  |  |  |  |  |  | 114 | −1.38 | -1.38 | regression_coefficient | count | 1.15 |  | 0.231 | 0.231 |  |  | p. 20 ✓ “but not significant for participants with a high score (entity theory) (i.e. with 1 SD above the mean, entity theorist; β = −1.38, SE = 1.15, p = 0.231)” |  |

*Why E28_1 is the main estimate:* Only estimate for this subgroup comparison in the text.

### E29 — In Experiment 2: Pooled creative performance across tasks, With AI intervention (Experiment 2) versus Without AI intervention (Experiment 2) on Flexibility.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E29_1 | main | Table 2, panel total effect, col X F, row f lexibility | MACOVA main effect of AI intervention on combined flexibility |  |  |  |  |  |  | 114 |  |  |  |  |  |  | 0.069 |  | 3.381 |  | p. 19 ✓ “\| f lexibility \| 3.381 \| 0.069 \| 5.114* \| 0.026 \| 7.508** \| 0.007 \|” | p. 19 ✓ “Similarly, a MACOVA analysis of the flexibility dimension revealed no main effect of AI-intervention...” |

*Why E29_1 is the main estimate:* Main test reported for pooled direct effect on flexibility.

### E30 — In Experiment 2: Pooled creative performance across tasks, With AI intervention (Experiment 2) versus Without AI intervention (Experiment 2) on Flexibility, for incremental theorists vs entity theorists.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E30_1 | main | Table 2, panel total effect, col X × W F, row f lexibility | MACOVA interaction effect of AI intervention and implicit theory on combined flexibility |  |  |  |  |  |  | 114 |  |  |  |  |  |  | 0.007 | 0.007 | 7.508 |  | p. 19 ✓ “\| f lexibility \| 3.381 \| 0.069 \| 5.114* \| 0.026 \| 7.508** \| 0.007 \|” | p. 19 ✓ “We also found a significant two-way interaction (F(1, 107) = 7.51, p = 0.007).” |

*Why E30_1 is the main estimate:* Main test reported for pooled interaction on flexibility.

### E31 — In Experiment 2: Pooled creative performance across tasks, With AI intervention (Experiment 2) versus Without AI intervention (Experiment 2) on Originality.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E31_1 | main | Table 2, panel total effect, col X F, row o riginality | MACOVA main effect of AI intervention on combined originality |  |  |  |  |  |  | 114 |  |  |  |  |  |  | 0.4 |  | 0.714 |  | p. 19 ✓ “\| o riginality \| 0.714 \| 0.400 \| 2.287 \| 0.133 \| 0.369 \| 0.545 \|” |  |

*Why E31_1 is the main estimate:* Main test reported for pooled direct effect on originality.

### E32 — In Experiment 2: Pooled creative performance across tasks, With AI intervention (Experiment 2) versus Without AI intervention (Experiment 2) on Originality, for incremental theorists vs entity theorists.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E32_1 | main | Table 2, panel total effect, col X × W F, row o riginality | MACOVA interaction effect of AI intervention and implicit theory on combined originality |  |  |  |  |  |  | 114 |  |  |  |  |  |  | 0.545 |  | 0.369 |  | p. 19 ✓ “\| o riginality \| 0.714 \| 0.400 \| 2.287 \| 0.133 \| 0.369 \| 0.545 \|” |  |

*Why E32_1 is the main estimate:* Main test reported for pooled interaction on originality.

### E33 — In Experiment 2: Pooled creative performance across tasks, With AI intervention (Experiment 2) versus Without AI intervention (Experiment 2) on Sense of empowerment.

*No estimate mapped.*

### E34 — In Experiment 2: Pooled creative performance across tasks, With AI intervention (Experiment 2) versus Without AI intervention (Experiment 2) on Sense of empowerment, for incremental theorists vs entity theorists.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E34_1 | main | text | MACOVA interaction of AI intervention and implicit theory on psychological empowerment |  |  |  |  |  |  | 114 |  |  |  |  |  |  | 0.043 | 0.043 | 4.20 |  | p. 21 ✓ “However, there was a significant two-way interaction between AI intervention and the implicit theory of intelligence (F(1, 107) = 4.20, p = 0.043)” |  |

*Why E34_1 is the main estimate:* Main text reports this interaction specification.

### E35 — In Follow-up Study: High creativity ad evaluation, AI-assisted ad framing versus Human-created ad framing on Attitude toward ad.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E35_1 | main | text | ANOVA on attitude toward high creativity ad by ad formation |  | 6.19 | 1.23 |  | 6.49 | 0.9 | 241 |  |  |  |  |  |  | 0.033 | 0.033 | 4.615 |  | p. 26 ✓ “An ANOVA on attitude toward ad revealed a significant role of ad formation (F(1, 238) = 4.615, p = 0.033): ad created by an AI assistant reveal higher favorable response (M = 6.49, SD= 0.90) compared to ad created by a professional agent ( M = 6.19, SD= 1.23).” |  |

*Why E35_1 is the main estimate:* Main specification testing the AI effect on attitude toward the ad.

### E36 — In Follow-up Study: High creativity ad evaluation, AI-assisted ad framing versus Human-created ad framing on Brand attitude.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E36_1 | main | text | ANOVA on brand attitude in high creativity ad condition by ad formation |  | 5.45 | 1.57 |  | 5.83 | 1.15 | 241 |  |  |  |  |  |  | 0.033 | 0.033 | 4.581 |  | p. 26 ✓ “Following, an ANOVA on brand attitude in high creative ad condition also revealed a significant role of ad formation (F(1, 238) = 4.581, p = 0.033): AI-assisted ad received higher scores on brand attitude ( M = 5.83, SD= 1.15) than human-created ad ( M = 5.45, SD = 1.57).” |  |

*Why E36_1 is the main estimate:* Main specification testing the AI effect on brand attitude.

### E37 — In Follow-up Study: Low creativity ad evaluation, AI-assisted ad framing versus Human-created ad framing on Attitude toward ad.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E37_1 | main | text | ANOVA on attitude toward ad in low creativity condition by ad formation |  |  |  |  |  |  | 241 |  |  |  |  |  |  | 0.375 | 0.375 | 0.789 |  | p. 26 ✓ “On the contrary, an ANOVA on attitude toward ad revealed no significant result in the low creative condition (F(1, 238) = 0.789, p = 0.375).” |  |

*Why E37_1 is the main estimate:* Main specification testing the AI effect on attitude toward the ad.

### E38 — In Follow-up Study: Low creativity ad evaluation, AI-assisted ad framing versus Human-created ad framing on Brand attitude.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E38_1 | main | text | ANOVA on brand attitude in low creativity condition by ad formation |  |  |  |  |  |  | 241 |  |  |  |  |  |  | 0.702 | 0.702 | 0.147 |  | p. 26 ✓ “Similarly, an ANOVA on brand attitude showed no significant relationship (F(1, 238) = 0.147, p = 0.702).” |  |

*Why E38_1 is the main estimate:* Main specification testing the AI effect on brand attitude.

### Estimands without a number

- E33: The text describes testing the main effect of AI intervention on empowerment but only reports 'The results revealed no main effect of AI intervention on empowerment, not finding support for H5' without providing the F-statistic or p-value.

### Effect estimates in the exhibits that belong to no estimand

- Table 3, row X = degree of match, col β: Mediation analysis of the effect of AI x Mindset degree of match on empowerment through fluency and flexibility

## d. Study, task and arm variables

| field | value |
|---|---|
| scale | "micro" (p. 8 ✓) |
| research_design | "online_rct" (p. 9 ✓) |
| identification_strategy | "random_assignment" (p. 9 ✓) |
| experimental_design | "across_person" (p. 9 ✓) |
| unit_of_analysis | "individual" (p. 8 ✓) |
| data_source | ["experimental_data"] (p. 9 ✓) |
| period_start_year | null |
| period_start_month | null |
| period_end_year | null |
| period_end_month | null |
| sample_size | 242 (p. 9 ✓) |
| preregistered | "not_stated" (p. 8 ✓) |
| preregistration_id | null |
| also_reported_in | null |
| incentivized | "not_stated" (p. 15 ✓) |
| focus_topic | "other" [proposed: creativity] (p. 4 ✓) |
| focus_topic_secondary | [] (p. 4 ✓) |
| focus_dimension | ["supply"] (p. 4 ✓) |
| study_notes | "The paper features two distinct experimental studies, one online and one lab-based, with overlapping designs. The main research design is coded as online_rct based on Experiment 1." |

### Task T1

| field | value |
|---|---|
| task_id | "T1" |
| task_name | "Alternate Uses Task for a book" |
| task_label | "thinking_creatively" (p. 9 ✓) |
| soc_major_group | "not_applicable" (p. 9 ✓) |
| task_structure | "open_ended" (p. 10 ✓) |
| task_embodiment | "remote" (p. 9 ✓) |
| task_notes | "The AI intervention actually occurred during a prior story-adaptation task, which served to induce the AI assistance effect before participants completed the Alternate Uses Task." |

**Arm C**

| field | value |
|---|---|
| arm_id | "C" |
| arm_label | "Without AI intervention (Experiment 1)" |
| is_baseline | true |
| control_type | "no_ai_concurrent" (p. 89 ✓) |
| sample_population | "online participants who resided in the United States" (p. 8 ✓) |
| sample_population_type | "crowdworkers_online_panel" (p. 8 ✓) |
| sample_expertise | "novice" (p. 8 ✓) |
| sample_representativeness | "non_representative_sample" (p. 8 ✓) |
| countries | ["United States"] (p. 8 ✓) |
| n_arm | null (p. 89 ✓) |
| arm_description | "Participants rewrote a story using their own imagination without AI assistance." (p. 89 ✓) |
| arm_notes | null |
| ai_model | null (p. 9 ✓) |
| ai_role | "none" (p. 9 ✓) |
| ai_use_required | null (p. 9 ✓) |
| is_agentic | null (p. 9 ✓) |
| ai_measure | null (p. 9 ✓) |

**Arm T1**

| field | value |
|---|---|
| arm_id | "T1" |
| arm_label | "With AI intervention (Experiment 1)" |
| is_baseline | false |
| control_type | null (p. 89 ✓) |
| sample_population | "online participants who resided in the United States" (p. 8 ✓) |
| sample_population_type | "crowdworkers_online_panel" (p. 8 ✓) |
| sample_expertise | "novice" (p. 8 ✓) |
| sample_representativeness | "non_representative_sample" (p. 8 ✓) |
| countries | ["United States"] (p. 8 ✓) |
| n_arm | null (p. 89 ✓) |
| arm_description | "Participants used ChatGPT to draft and modify their story adaptation." (p. 89 ✓) |
| arm_notes | null |
| ai_model | "ChatGPT" (p. 9 ✓) |
| ai_role | "open_ended_assistance" (p. 9 ✓) |
| ai_use_required | "required" (p. 9 ✓) |
| is_agentic | false (p. 9 ✓) |
| ai_measure | "experimental_access" (p. 9 ✓) |

### Task T2

| field | value |
|---|---|
| task_id | "T2" |
| task_name | "Alternate Uses Task for objects that make a sound" |
| task_label | "thinking_creatively" (p. 15 ✓) |
| soc_major_group | "not_applicable" (p. 15 ✓) |
| task_structure | "open_ended" (p. 16 ✓) |
| task_embodiment | "remote" (p. 15 ✓) |
| task_notes | "AI manipulation was done during three preceding story creation tasks." |

**Arm C2**

| field | value |
|---|---|
| arm_id | "C2" |
| arm_label | "Without AI intervention (Experiment 2)" |
| is_baseline | true |
| control_type | "no_ai_concurrent" (p. 95 ✓) |
| sample_population | "participants are recruited from a large university in Taiwan" (p. 15 ✓) |
| sample_population_type | "general_population" (p. 15 ✓) |
| sample_expertise | "mixed" (p. 15 ✓) |
| sample_representativeness | "non_representative_sample" (p. 15 ✓) |
| countries | ["Taiwan"] (p. 15 ✓) |
| n_arm | 55 (p. 98 ✗) |
| arm_description | "Participants created the stories using their own imagination without AI assistance." (p. 95 ✓) |
| arm_notes | null |
| ai_model | null (p. 15 ✓) |
| ai_role | "none" (p. 15 ✓) |
| ai_use_required | null (p. 15 ✓) |
| is_agentic | null (p. 15 ✓) |
| ai_measure | null (p. 15 ✓) |

**Arm T2**

| field | value |
|---|---|
| arm_id | "T2" |
| arm_label | "With AI intervention (Experiment 2)" |
| is_baseline | false |
| control_type | null (p. 95 ✓) |
| sample_population | "participants are recruited from a large university in Taiwan" (p. 15 ✓) |
| sample_population_type | "general_population" (p. 15 ✓) |
| sample_expertise | "mixed" (p. 15 ✓) |
| sample_representativeness | "non_representative_sample" (p. 15 ✓) |
| countries | ["Taiwan"] (p. 15 ✓) |
| n_arm | 59 (p. 98 ✗) |
| arm_description | "Participants created the stories with the help of the ChatGPT generative AI tool." (p. 95 ✓) |
| arm_notes | null |
| ai_model | "ChatGPT" (p. 15 ✓) |
| ai_role | "open_ended_assistance" (p. 15 ✓) |
| ai_use_required | "required" (p. 15 ✓) |
| is_agentic | false (p. 15 ✓) |
| ai_measure | "experimental_access" (p. 15 ✓) |

### Task T3

| field | value |
|---|---|
| task_id | "T3" |
| task_name | "Alternate Uses Task for a book" |
| task_label | "thinking_creatively" (p. 15 ✓) |
| soc_major_group | "not_applicable" (p. 15 ✓) |
| task_structure | "open_ended" (p. 16 ✓) |
| task_embodiment | "remote" (p. 15 ✓) |
| task_notes | "AI manipulation was done during three preceding story creation tasks." |

**Arm C2**

| field | value |
|---|---|
| arm_id | "C2" |
| arm_label | "Without AI intervention (Experiment 2)" |
| is_baseline | true |
| control_type | "no_ai_concurrent" (p. 95 ✓) |
| sample_population | "participants are recruited from a large university in Taiwan" (p. 15 ✓) |
| sample_population_type | "general_population" (p. 15 ✓) |
| sample_expertise | "mixed" (p. 15 ✓) |
| sample_representativeness | "non_representative_sample" (p. 15 ✓) |
| countries | ["Taiwan"] (p. 15 ✓) |
| n_arm | 55 (p. 98 ✗) |
| arm_description | "Participants created the stories using their own imagination without AI assistance." (p. 95 ✓) |
| arm_notes | null |
| ai_model | null (p. 15 ✓) |
| ai_role | "none" (p. 15 ✓) |
| ai_use_required | null (p. 15 ✓) |
| is_agentic | null (p. 15 ✓) |
| ai_measure | null (p. 15 ✓) |

**Arm T2**

| field | value |
|---|---|
| arm_id | "T2" |
| arm_label | "With AI intervention (Experiment 2)" |
| is_baseline | false |
| control_type | null (p. 95 ✓) |
| sample_population | "participants are recruited from a large university in Taiwan" (p. 15 ✓) |
| sample_population_type | "general_population" (p. 15 ✓) |
| sample_expertise | "mixed" (p. 15 ✓) |
| sample_representativeness | "non_representative_sample" (p. 15 ✓) |
| countries | ["Taiwan"] (p. 15 ✓) |
| n_arm | 59 (p. 98 ✗) |
| arm_description | "Participants created the stories with the help of the ChatGPT generative AI tool." (p. 95 ✓) |
| arm_notes | null |
| ai_model | "ChatGPT" (p. 15 ✓) |
| ai_role | "open_ended_assistance" (p. 15 ✓) |
| ai_use_required | "required" (p. 15 ✓) |
| is_agentic | false (p. 15 ✓) |
| ai_measure | "experimental_access" (p. 15 ✓) |

### Task T4

| field | value |
|---|---|
| task_id | "T4" |
| task_name | "Alternate Uses Task for a phone" |
| task_label | "thinking_creatively" (p. 15 ✓) |
| soc_major_group | "not_applicable" (p. 15 ✓) |
| task_structure | "open_ended" (p. 16 ✓) |
| task_embodiment | "remote" (p. 15 ✓) |
| task_notes | "AI manipulation was done during three preceding story creation tasks." |

**Arm C2**

| field | value |
|---|---|
| arm_id | "C2" |
| arm_label | "Without AI intervention (Experiment 2)" |
| is_baseline | true |
| control_type | "no_ai_concurrent" (p. 95 ✓) |
| sample_population | "participants are recruited from a large university in Taiwan" (p. 15 ✓) |
| sample_population_type | "general_population" (p. 15 ✓) |
| sample_expertise | "mixed" (p. 15 ✓) |
| sample_representativeness | "non_representative_sample" (p. 15 ✓) |
| countries | ["Taiwan"] (p. 15 ✓) |
| n_arm | 55 (p. 98 ✗) |
| arm_description | "Participants created the stories using their own imagination without AI assistance." (p. 95 ✓) |
| arm_notes | null |
| ai_model | null (p. 15 ✓) |
| ai_role | "none" (p. 15 ✓) |
| ai_use_required | null (p. 15 ✓) |
| is_agentic | null (p. 15 ✓) |
| ai_measure | null (p. 15 ✓) |

**Arm T2**

| field | value |
|---|---|
| arm_id | "T2" |
| arm_label | "With AI intervention (Experiment 2)" |
| is_baseline | false |
| control_type | null (p. 95 ✓) |
| sample_population | "participants are recruited from a large university in Taiwan" (p. 15 ✓) |
| sample_population_type | "general_population" (p. 15 ✓) |
| sample_expertise | "mixed" (p. 15 ✓) |
| sample_representativeness | "non_representative_sample" (p. 15 ✓) |
| countries | ["Taiwan"] (p. 15 ✓) |
| n_arm | 59 (p. 98 ✗) |
| arm_description | "Participants created the stories with the help of the ChatGPT generative AI tool." (p. 95 ✓) |
| arm_notes | null |
| ai_model | "ChatGPT" (p. 15 ✓) |
| ai_role | "open_ended_assistance" (p. 15 ✓) |
| ai_use_required | "required" (p. 15 ✓) |
| is_agentic | false (p. 15 ✓) |
| ai_measure | "experimental_access" (p. 15 ✓) |

### Task T5

| field | value |
|---|---|
| task_id | "T5" |
| task_name | "Pooled creative performance across tasks" |
| task_label | null (p. 16 ✓) |
| soc_major_group | "not_applicable" (p. 16 ✓) |
| task_structure | null (p. 16 ✓) |
| task_embodiment | "remote" (p. 16 ✓) |
| task_notes | "Pooled across T2, T3, T4." |

**Arm C2**

| field | value |
|---|---|
| arm_id | "C2" |
| arm_label | "Without AI intervention (Experiment 2)" |
| is_baseline | true |
| control_type | "no_ai_concurrent" (p. 95 ✓) |
| sample_population | "participants are recruited from a large university in Taiwan" (p. 15 ✓) |
| sample_population_type | "general_population" (p. 15 ✓) |
| sample_expertise | "mixed" (p. 15 ✓) |
| sample_representativeness | "non_representative_sample" (p. 15 ✓) |
| countries | ["Taiwan"] (p. 15 ✓) |
| n_arm | 55 (p. 98 ✗) |
| arm_description | "Participants created the stories using their own imagination without AI assistance." (p. 95 ✓) |
| arm_notes | null |
| ai_model | null (p. 15 ✓) |
| ai_role | "none" (p. 15 ✓) |
| ai_use_required | null (p. 15 ✓) |
| is_agentic | null (p. 15 ✓) |
| ai_measure | null (p. 15 ✓) |

**Arm T2**

| field | value |
|---|---|
| arm_id | "T2" |
| arm_label | "With AI intervention (Experiment 2)" |
| is_baseline | false |
| control_type | null (p. 95 ✓) |
| sample_population | "participants are recruited from a large university in Taiwan" (p. 15 ✓) |
| sample_population_type | "general_population" (p. 15 ✓) |
| sample_expertise | "mixed" (p. 15 ✓) |
| sample_representativeness | "non_representative_sample" (p. 15 ✓) |
| countries | ["Taiwan"] (p. 15 ✓) |
| n_arm | 59 (p. 98 ✗) |
| arm_description | "Participants created the stories with the help of the ChatGPT generative AI tool." (p. 95 ✓) |
| arm_notes | null |
| ai_model | "ChatGPT" (p. 15 ✓) |
| ai_role | "open_ended_assistance" (p. 15 ✓) |
| ai_use_required | "required" (p. 15 ✓) |
| is_agentic | false (p. 15 ✓) |
| ai_measure | "experimental_access" (p. 15 ✓) |

### Task T6

| field | value |
|---|---|
| task_id | "T6" |
| task_name | "High creativity ad evaluation (IKEA)" |
| task_label | null (p. 24 ✓) |
| soc_major_group | "not_applicable" (p. 24 ✓) |
| task_structure | null (p. 24 ✓) |
| task_embodiment | "remote" (p. 24 ✓) |
| task_notes | "Survey evaluating framing." |

**Arm C3**

| field | value |
|---|---|
| arm_id | "C3" |
| arm_label | "Human-created ad framing" |
| is_baseline | true |
| control_type | "no_ai_concurrent" (p. 104 ✓) |
| sample_population | "participants who reside in the United States were recruited from Prolific.ac." (p. 24 ✓) |
| sample_population_type | "crowdworkers_online_panel" (p. 24 ✓) |
| sample_expertise | "novice" (p. 24 ✓) |
| sample_representativeness | "non_representative_sample" (p. 24 ✓) |
| countries | ["United States"] (p. 24 ✓) |
| n_arm | null (p. 104 ✓) |
| arm_description | "Participants were informed that the ad was created entirely by a professional advertising agent." (p. 104 ✓) |
| arm_notes | "Framing only, no actual AI tool used by participants." |
| ai_model | null (p. 24 ✓) |
| ai_role | "none" (p. 24 ✓) |
| ai_use_required | null (p. 24 ✓) |
| is_agentic | null (p. 24 ✓) |
| ai_measure | null (p. 24 ✓) |

**Arm T3**

| field | value |
|---|---|
| arm_id | "T3" |
| arm_label | "AI-assisted ad framing" |
| is_baseline | false |
| control_type | null (p. 104 ✓) |
| sample_population | "participants who reside in the United States were recruited from Prolific.ac." (p. 24 ✓) |
| sample_population_type | "crowdworkers_online_panel" (p. 24 ✓) |
| sample_expertise | "novice" (p. 24 ✓) |
| sample_representativeness | "non_representative_sample" (p. 24 ✓) |
| countries | ["United States"] (p. 24 ✓) |
| n_arm | null (p. 104 ✓) |
| arm_description | "Participants were informed that the ad was created with the help of an AI assistant." (p. 104 ✓) |
| arm_notes | "Framing only." |
| ai_model | null (p. 24 ✓) |
| ai_role | "other" [proposed: framing_only] (p. 24 ✓) |
| ai_use_required | null (p. 24 ✓) |
| is_agentic | null (p. 24 ✓) |
| ai_measure | "experimental_access" (p. 24 ✓) |

### Task T7

| field | value |
|---|---|
| task_id | "T7" |
| task_name | "Low creativity ad evaluation (Shell)" |
| task_label | null (p. 24 ✓) |
| soc_major_group | "not_applicable" (p. 24 ✓) |
| task_structure | null (p. 24 ✓) |
| task_embodiment | "remote" (p. 24 ✓) |
| task_notes | "Survey evaluating framing." |

**Arm C3**

| field | value |
|---|---|
| arm_id | "C3" |
| arm_label | "Human-created ad framing" |
| is_baseline | true |
| control_type | "no_ai_concurrent" (p. 104 ✓) |
| sample_population | "participants who reside in the United States were recruited from Prolific.ac." (p. 24 ✓) |
| sample_population_type | "crowdworkers_online_panel" (p. 24 ✓) |
| sample_expertise | "novice" (p. 24 ✓) |
| sample_representativeness | "non_representative_sample" (p. 24 ✓) |
| countries | ["United States"] (p. 24 ✓) |
| n_arm | null (p. 104 ✓) |
| arm_description | "Participants were informed that the ad was created entirely by a professional advertising agent." (p. 104 ✓) |
| arm_notes | "Framing only, no actual AI tool used by participants." |
| ai_model | null (p. 24 ✓) |
| ai_role | "none" (p. 24 ✓) |
| ai_use_required | null (p. 24 ✓) |
| is_agentic | null (p. 24 ✓) |
| ai_measure | null (p. 24 ✓) |

**Arm T3**

| field | value |
|---|---|
| arm_id | "T3" |
| arm_label | "AI-assisted ad framing" |
| is_baseline | false |
| control_type | null (p. 104 ✓) |
| sample_population | "participants who reside in the United States were recruited from Prolific.ac." (p. 24 ✓) |
| sample_population_type | "crowdworkers_online_panel" (p. 24 ✓) |
| sample_expertise | "novice" (p. 24 ✓) |
| sample_representativeness | "non_representative_sample" (p. 24 ✓) |
| countries | ["United States"] (p. 24 ✓) |
| n_arm | null (p. 104 ✓) |
| arm_description | "Participants were informed that the ad was created with the help of an AI assistant." (p. 104 ✓) |
| arm_notes | "Framing only." |
| ai_model | null (p. 24 ✓) |
| ai_role | "other" [proposed: framing_only] (p. 24 ✓) |
| ai_use_required | null (p. 24 ✓) |
| is_agentic | null (p. 24 ✓) |
| ai_measure | "experimental_access" (p. 24 ✓) |

## The assembled record and its checks

7 task(s), 14 arm(s), 74 result row(s) (37 reference-arm rows, 74 marked main). Quotes found: 350/361.

### Result rows

| task | arm | vs | measure | subgroup | horizon | role | main | n | mean | sd | effect | se | p | source |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| T1 | C |  | Fluency | full sample |  | reference | ✓ |  |  |  |  |  |  | Table 1, col X F, row f luency |
| T1 | T1 | C | Fluency | full sample |  | main | ✓ |  |  |  |  |  | 0.15 | Table 1, col X F, row f luency |
| T1 | C |  | Fluency | incremental theorists vs entity theorists |  | reference | ✓ |  |  |  |  |  |  | Table 1, col X × W F, row f luency |
| T1 | T1 | C | Fluency | incremental theorists vs entity theorists |  | main | ✓ |  |  |  |  |  | 0.033 | Table 1, col X × W F, row f luency |
| T1 | C |  | Flexibility | full sample |  | reference | ✓ |  |  |  |  |  |  | Table 1, col X F, row f lexibility |
| T1 | T1 | C | Flexibility | full sample |  | main | ✓ |  |  |  |  |  | 0.474 | Table 1, col X F, row f lexibility |
| T1 | C |  | Flexibility | incremental theorists vs entity theorists |  | reference | ✓ |  |  |  |  |  |  | Table 1, col X × W F, row f lexibility |
| T1 | T1 | C | Flexibility | incremental theorists vs entity theorists |  | main | ✓ |  |  |  |  |  | 0.04 | Table 1, col X × W F, row f lexibility |
| T1 | C |  | Originality | full sample |  | reference | ✓ |  |  |  |  |  |  | Table 1, col X F, row o riginality |
| T1 | T1 | C | Originality | full sample |  | main | ✓ |  |  |  |  |  | 0.992 | Table 1, col X F, row o riginality |
| T1 | C |  | Originality | incremental theorists vs entity theorists |  | reference | ✓ |  |  |  |  |  |  | Table 1, col X × W F, row o riginality |
| T1 | T1 | C | Originality | incremental theorists vs entity theorists |  | main | ✓ |  |  |  |  |  | 0.939 | Table 1, col X × W F, row o riginality |
| T2 | C2 |  | Fluency | full sample |  | reference | ✓ |  |  |  |  |  |  | Table 2, panel task 1: sound, col X F, row f luency |
| T2 | T2 | C2 | Fluency | full sample |  | main | ✓ |  |  |  |  |  | 0.821 | Table 2, panel task 1: sound, col X F, row f luency |
| T2 | C2 |  | Fluency | incremental theorists vs entity theorists |  | reference | ✓ |  |  |  |  |  |  | Table 2, panel task 1: sound, col X × W F, row f luency |
| T2 | T2 | C2 | Fluency | incremental theorists vs entity theorists |  | main | ✓ |  |  |  |  |  | 0.003 | Table 2, panel task 1: sound, col X × W F, row f luency |
| T2 | C2 |  | Flexibility | full sample |  | reference | ✓ |  |  |  |  |  |  | Table 2, panel task 1: sound, col X F, row f lexibility |
| T2 | T2 | C2 | Flexibility | full sample |  | main | ✓ |  |  |  |  |  | 0.29 | Table 2, panel task 1: sound, col X F, row f lexibility |
| T2 | C2 |  | Flexibility | incremental theorists vs entity theorists |  | reference | ✓ |  |  |  |  |  |  | Table 2, panel task 1: sound, col X × W F, row f lexibility |
| T2 | T2 | C2 | Flexibility | incremental theorists vs entity theorists |  | main | ✓ |  |  |  |  |  | 0.034 | Table 2, panel task 1: sound, col X × W F, row f lexibility |
| T2 | C2 |  | Originality | full sample |  | reference | ✓ |  |  |  |  |  |  | Table 2, panel task 1: sound, col X F, row o riginality |
| T2 | T2 | C2 | Originality | full sample |  | main | ✓ |  |  |  |  |  | 0.218 | Table 2, panel task 1: sound, col X F, row o riginality |
| T2 | C2 |  | Originality | incremental theorists vs entity theorists |  | reference | ✓ |  |  |  |  |  |  | Table 2, panel task 1: sound, col X × W F, row o riginality |
| T2 | T2 | C2 | Originality | incremental theorists vs entity theorists |  | main | ✓ |  |  |  |  |  | 0.327 | Table 2, panel task 1: sound, col X × W F, row o riginality |
| T3 | C2 |  | Fluency | full sample |  | reference | ✓ |  |  |  |  |  |  | Table 2, panel task 2: book, col X F, row f luency |
| T3 | T2 | C2 | Fluency | full sample |  | main | ✓ |  |  |  |  |  | 0.793 | Table 2, panel task 2: book, col X F, row f luency |
| T3 | C2 |  | Fluency | incremental theorists vs entity theorists |  | reference | ✓ |  |  |  |  |  |  | Table 2, panel task 2: book, col X × W F, row f luency |
| T3 | T2 | C2 | Fluency | incremental theorists vs entity theorists |  | main | ✓ |  |  |  |  |  | 0.158 | Table 2, panel task 2: book, col X × W F, row f luency |
| T3 | C2 |  | Flexibility | full sample |  | reference | ✓ |  |  |  |  |  |  | Table 2, panel task 2: book, col X F, row f lexibility |
| T3 | T2 | C2 | Flexibility | full sample |  | main | ✓ |  |  |  |  |  | 0.265 | Table 2, panel task 2: book, col X F, row f lexibility |
| T3 | C2 |  | Flexibility | incremental theorists vs entity theorists |  | reference | ✓ |  |  |  |  |  |  | Table 2, panel task 2: book, col X × W F, row f lexibility |
| T3 | T2 | C2 | Flexibility | incremental theorists vs entity theorists |  | main | ✓ |  |  |  |  |  | 0.123 | Table 2, panel task 2: book, col X × W F, row f lexibility |
| T3 | C2 |  | Originality | full sample |  | reference | ✓ |  |  |  |  |  |  | Table 2, panel task 2: book, col X F, row o riginality |
| T3 | T2 | C2 | Originality | full sample |  | main | ✓ |  |  |  |  |  | 0.387 | Table 2, panel task 2: book, col X F, row o riginality |
| T3 | C2 |  | Originality | incremental theorists vs entity theorists |  | reference | ✓ |  |  |  |  |  |  | Table 2, panel task 2: book, col X × W F, row o riginality |
| T3 | T2 | C2 | Originality | incremental theorists vs entity theorists |  | main | ✓ |  |  |  |  |  | 0.599 | Table 2, panel task 2: book, col X × W F, row o riginality |
| T4 | C2 |  | Fluency | full sample |  | reference | ✓ |  |  |  |  |  |  | Table 2, panel task 3: phone, col X F, row f luency |
| T4 | T2 | C2 | Fluency | full sample |  | main | ✓ |  |  |  |  |  | 0.131 | Table 2, panel task 3: phone, col X F, row f luency |
| T4 | C2 |  | Fluency | incremental theorists vs entity theorists |  | reference | ✓ |  |  |  |  |  |  | Table 2, panel task 3: phone, col X × W F, row f luency |
| T4 | T2 | C2 | Fluency | incremental theorists vs entity theorists |  | main | ✓ |  |  |  |  |  | 0.019 | Table 2, panel task 3: phone, col X × W F, row f luency |
| T4 | C2 |  | Flexibility | full sample |  | reference | ✓ | 55 | 8.89 | 2.69 |  |  |  | Table 2, panel task 3: phone, col X F, row f lexibility |
| T4 | T2 | C2 | Flexibility | full sample |  | main | ✓ | 59 | 10.15 | 3.69 |  |  | 0.045 | Table 2, panel task 3: phone, col X F, row f lexibility |
| T4 | C2 |  | Flexibility | incremental theorists vs entity theorists |  | reference | ✓ |  |  |  |  |  |  | Table 2, panel task 3: phone, col X × W F, row f lexibility |
| T4 | T2 | C2 | Flexibility | incremental theorists vs entity theorists |  | main | ✓ |  |  |  |  |  | 0.013 | Table 2, panel task 3: phone, col X × W F, row f lexibility |
| T4 | C2 |  | Originality | full sample |  | reference | ✓ |  |  |  |  |  |  | Table 2, panel task 3: phone, col X F, row o riginality |
| T4 | T2 | C2 | Originality | full sample |  | main | ✓ |  |  |  |  |  | 0.853 | Table 2, panel task 3: phone, col X F, row o riginality |
| T4 | C2 |  | Originality | incremental theorists vs entity theorists |  | reference | ✓ |  |  |  |  |  |  | Table 2, panel task 3: phone, col X × W F, row o riginality |
| T4 | T2 | C2 | Originality | incremental theorists vs entity theorists |  | main | ✓ |  |  |  |  |  | 0.456 | Table 2, panel task 3: phone, col X × W F, row o riginality |
| T5 | C2 |  | Fluency | full sample |  | reference | ✓ |  |  |  |  |  |  | Table 2, panel total effect, col X F, row f luency |
| T5 | T2 | C2 | Fluency | full sample |  | main | ✓ |  |  |  |  |  | 0.612 | Table 2, panel total effect, col X F, row f luency |
| T5 | C2 |  | Fluency | incremental theorists vs entity theorists |  | reference | ✓ |  |  |  |  |  |  | Table 2, panel total effect, col X × W F, row f luency |
| T5 | T2 | C2 | Fluency | incremental theorists vs entity theorists |  | main | ✓ |  |  |  |  |  | 0.002 | Table 2, panel total effect, col X × W F, row f luency |
| T5 | C2 |  | Fluency | incremental theorists |  | reference | ✓ |  |  |  |  |  |  | text |
| T5 | T2 | C2 | Fluency | incremental theorists |  | main | ✓ |  |  |  | 2.51 | 1.24 | 0.045 | text |
| T5 | C2 |  | Fluency | entity theorists |  | reference | ✓ |  |  |  |  |  |  | text |
| T5 | T2 | C2 | Fluency | entity theorists |  | main | ✓ |  |  |  | −1.38 | 1.15 | 0.231 | text |
| T5 | C2 |  | Flexibility | full sample |  | reference | ✓ |  |  |  |  |  |  | Table 2, panel total effect, col X F, row f lexibility |
| T5 | T2 | C2 | Flexibility | full sample |  | main | ✓ |  |  |  |  |  | 0.069 | Table 2, panel total effect, col X F, row f lexibility |
| T5 | C2 |  | Flexibility | incremental theorists vs entity theorists |  | reference | ✓ |  |  |  |  |  |  | Table 2, panel total effect, col X × W F, row f lexibility |
| T5 | T2 | C2 | Flexibility | incremental theorists vs entity theorists |  | main | ✓ |  |  |  |  |  | 0.007 | Table 2, panel total effect, col X × W F, row f lexibility |
| T5 | C2 |  | Originality | full sample |  | reference | ✓ |  |  |  |  |  |  | Table 2, panel total effect, col X F, row o riginality |
| T5 | T2 | C2 | Originality | full sample |  | main | ✓ |  |  |  |  |  | 0.4 | Table 2, panel total effect, col X F, row o riginality |
| T5 | C2 |  | Originality | incremental theorists vs entity theorists |  | reference | ✓ |  |  |  |  |  |  | Table 2, panel total effect, col X × W F, row o riginality |
| T5 | T2 | C2 | Originality | incremental theorists vs entity theorists |  | main | ✓ |  |  |  |  |  | 0.545 | Table 2, panel total effect, col X × W F, row o riginality |
| T5 | C2 |  | Sense of empowerment | incremental theorists vs entity theorists |  | reference | ✓ |  |  |  |  |  |  | text |
| T5 | T2 | C2 | Sense of empowerment | incremental theorists vs entity theorists |  | main | ✓ |  |  |  |  |  | 0.043 | text |
| T6 | C3 |  | Attitude toward ad | full sample |  | reference | ✓ |  | 6.19 | 1.23 |  |  |  | text |
| T6 | T3 | C3 | Attitude toward ad | full sample |  | main | ✓ |  | 6.49 | 0.9 |  |  | 0.033 | text |
| T6 | C3 |  | Brand attitude | full sample |  | reference | ✓ |  | 5.45 | 1.57 |  |  |  | text |
| T6 | T3 | C3 | Brand attitude | full sample |  | main | ✓ |  | 5.83 | 1.15 |  |  | 0.033 | text |
| T7 | C3 |  | Attitude toward ad | full sample |  | reference | ✓ |  |  |  |  |  |  | text |
| T7 | T3 | C3 | Attitude toward ad | full sample |  | main | ✓ |  |  |  |  |  | 0.375 | text |
| T7 | C3 |  | Brand attitude | full sample |  | reference | ✓ |  |  |  |  |  |  | text |
| T7 | T3 | C3 | Brand attitude | full sample |  | main | ✓ |  |  |  |  |  | 0.702 | text |

### Checks: 11 failing, 89 warnings

- **fail** `tasks[1].arms[0].n_arm` quote_not_found: quote not found in the PDF text (p. 98): "With AI-intervention (M = 10.15, SD = 3.69, N = 59) condition scored higher in flexibility than without AI-intervention "
- **fail** `tasks[1].arms[1].n_arm` quote_not_found: quote not found in the PDF text (p. 98): "With AI-intervention (M = 10.15, SD = 3.69, N = 59) condition scored higher in flexibility than without AI-intervention "
- **fail** `tasks[2].arms[0].n_arm` quote_not_found: quote not found in the PDF text (p. 98): "With AI-intervention (M = 10.15, SD = 3.69, N = 59) condition scored higher in flexibility than without AI-intervention "
- **fail** `tasks[2].arms[1].n_arm` quote_not_found: quote not found in the PDF text (p. 98): "With AI-intervention (M = 10.15, SD = 3.69, N = 59) condition scored higher in flexibility than without AI-intervention "
- **fail** `tasks[3].arms[0].n_arm` quote_not_found: quote not found in the PDF text (p. 98): "With AI-intervention (M = 10.15, SD = 3.69, N = 59) condition scored higher in flexibility than without AI-intervention "
- **fail** `tasks[3].arms[1].n_arm` quote_not_found: quote not found in the PDF text (p. 98): "With AI-intervention (M = 10.15, SD = 3.69, N = 59) condition scored higher in flexibility than without AI-intervention "
- **fail** `tasks[4].arms[0].n_arm` quote_not_found: quote not found in the PDF text (p. 98): "With AI-intervention (M = 10.15, SD = 3.69, N = 59) condition scored higher in flexibility than without AI-intervention "
- **fail** `tasks[4].arms[1].n_arm` quote_not_found: quote not found in the PDF text (p. 98): "With AI-intervention (M = 10.15, SD = 3.69, N = 59) condition scored higher in flexibility than without AI-intervention "
- **fail** `tasks[3].results[4].stats` quote_not_found: quote not found in the PDF text (p. 19): "With AI-intervention (M = 10.15, SD = 3.69, N = 59) condition scored higher in flexibility than without AI-intervention "
- **fail** `tasks[3].results[5].stats` quote_not_found: quote not found in the PDF text (p. 19): "| f lexibility | 4.113* | 0.045 | 4.554* | 0.035 | 6.452* | 0.013 | | With AI-intervention (M = 10.15, SD = 3.69, N = 59"
- **fail** `tasks[3].results[5].effect` quote_not_found: quote not found in the PDF text (p. 19): "| f lexibility | 4.113* | 0.045 | 4.554* | 0.035 | 6.452* | 0.013 | | With AI-intervention (M = 10.15, SD = 3.69, N = 59"
- **warn** `tasks[0].results[1].effect:n_obs` n_not_in_quote: n_obs = 242 is not in the quote (counts are often stated elsewhere)
- **warn** `tasks[0].results[3].effect:n_obs` n_not_in_quote: n_obs = 242 is not in the quote (counts are often stated elsewhere)
- **warn** `tasks[0].results[5].effect:n_obs` n_not_in_quote: n_obs = 242 is not in the quote (counts are often stated elsewhere)
- **warn** `tasks[0].results[7].effect:n_obs` n_not_in_quote: n_obs = 242 is not in the quote (counts are often stated elsewhere)
- **warn** `tasks[0].results[9].effect:n_obs` n_not_in_quote: n_obs = 242 is not in the quote (counts are often stated elsewhere)
- **warn** `tasks[0].results[11].effect:n_obs` n_not_in_quote: n_obs = 242 is not in the quote (counts are often stated elsewhere)
- **warn** `tasks[1].results[1].effect:n_obs` n_not_in_quote: n_obs = 114 is not in the quote (counts are often stated elsewhere)
- **warn** `tasks[1].results[3].effect:n_obs` n_not_in_quote: n_obs = 114 is not in the quote (counts are often stated elsewhere)
- **warn** `tasks[1].results[5].effect:n_obs` n_not_in_quote: n_obs = 114 is not in the quote (counts are often stated elsewhere)
- **warn** `tasks[1].results[7].effect:n_obs` n_not_in_quote: n_obs = 114 is not in the quote (counts are often stated elsewhere)
- **warn** `tasks[1].results[9].effect:n_obs` n_not_in_quote: n_obs = 114 is not in the quote (counts are often stated elsewhere)
- **warn** `tasks[1].results[11].effect:n_obs` n_not_in_quote: n_obs = 114 is not in the quote (counts are often stated elsewhere)
- **warn** `tasks[2].results[1].effect:n_obs` n_not_in_quote: n_obs = 114 is not in the quote (counts are often stated elsewhere)
- **warn** `tasks[2].results[3].effect:n_obs` n_not_in_quote: n_obs = 114 is not in the quote (counts are often stated elsewhere)
- **warn** `tasks[2].results[5].effect:n_obs` n_not_in_quote: n_obs = 114 is not in the quote (counts are often stated elsewhere)
- **warn** `tasks[2].results[7].effect:n_obs` n_not_in_quote: n_obs = 114 is not in the quote (counts are often stated elsewhere)
- **warn** `tasks[2].results[9].effect:n_obs` n_not_in_quote: n_obs = 114 is not in the quote (counts are often stated elsewhere)
- **warn** `tasks[2].results[11].effect:n_obs` n_not_in_quote: n_obs = 114 is not in the quote (counts are often stated elsewhere)
- **warn** `tasks[3].results[1].effect:n_obs` n_not_in_quote: n_obs = 114 is not in the quote (counts are often stated elsewhere)
- **warn** `tasks[3].results[3].effect:n_obs` n_not_in_quote: n_obs = 114 is not in the quote (counts are often stated elsewhere)
- **warn** `tasks[3].results[5].effect:n_obs` n_not_in_quote: n_obs = 114 is not in the quote (counts are often stated elsewhere)
- **warn** `tasks[3].results[7].effect:n_obs` n_not_in_quote: n_obs = 114 is not in the quote (counts are often stated elsewhere)
- **warn** `tasks[3].results[9].effect:n_obs` n_not_in_quote: n_obs = 114 is not in the quote (counts are often stated elsewhere)
- **warn** `tasks[3].results[11].effect:n_obs` n_not_in_quote: n_obs = 114 is not in the quote (counts are often stated elsewhere)
- **warn** `tasks[4].results[1].effect:n_obs` n_not_in_quote: n_obs = 114 is not in the quote (counts are often stated elsewhere)
- **warn** `tasks[4].results[3].effect:n_obs` n_not_in_quote: n_obs = 114 is not in the quote (counts are often stated elsewhere)
- **warn** `tasks[4].results[5].effect:n_obs` n_not_in_quote: n_obs = 114 is not in the quote (counts are often stated elsewhere)
- **warn** `tasks[4].results[7].effect:n_obs` n_not_in_quote: n_obs = 114 is not in the quote (counts are often stated elsewhere)
- **warn** `tasks[4].results[9].effect:n_obs` n_not_in_quote: n_obs = 114 is not in the quote (counts are often stated elsewhere)
- **warn** `tasks[4].results[11].effect:n_obs` n_not_in_quote: n_obs = 114 is not in the quote (counts are often stated elsewhere)
- **warn** `tasks[4].results[13].effect:n_obs` n_not_in_quote: n_obs = 114 is not in the quote (counts are often stated elsewhere)
- **warn** `tasks[4].results[15].effect:n_obs` n_not_in_quote: n_obs = 114 is not in the quote (counts are often stated elsewhere)
- **warn** `tasks[4].results[17].effect:n_obs` n_not_in_quote: n_obs = 114 is not in the quote (counts are often stated elsewhere)
- **warn** `tasks[5].results[1].effect:n_obs` number_on_page_not_in_quote: n_obs = 241 is on the cited page but not in the quote
- **warn** `tasks[5].results[3].effect:n_obs` number_on_page_not_in_quote: n_obs = 241 is on the cited page but not in the quote
- **warn** `tasks[6].results[1].effect:n_obs` number_on_page_not_in_quote: n_obs = 241 is on the cited page but not in the quote
- **warn** `tasks[6].results[3].effect:n_obs` number_on_page_not_in_quote: n_obs = 241 is on the cited page but not in the quote
- **warn** `estimates[E1_1]` source_column_unresolved: source column unresolved: {'exhibit': 'Table 1', 'panel': None, 'column': 'X F', 'row': 'f luency', 'page': 13}
- **warn** `estimates[E2_1]` source_column_unresolved: source column unresolved: {'exhibit': 'Table 1', 'panel': None, 'column': 'X × W F', 'row': 'f luency', 'page': 13}
- **warn** `estimates[E3_1]` source_column_unresolved: source column unresolved: {'exhibit': 'Table 1', 'panel': None, 'column': 'X F', 'row': 'f lexibility', 'page': 13}
- **warn** `estimates[E4_1]` source_column_unresolved: source column unresolved: {'exhibit': 'Table 1', 'panel': None, 'column': 'X × W F', 'row': 'f lexibility', 'page': 13}
- **warn** `estimates[E5_1]` source_column_unresolved: source column unresolved: {'exhibit': 'Table 1', 'panel': None, 'column': 'X F', 'row': 'o riginality', 'page': 13}
- **warn** `estimates[E6_1]` source_column_unresolved: source column unresolved: {'exhibit': 'Table 1', 'panel': None, 'column': 'X × W F', 'row': 'o riginality', 'page': 13}
- **warn** `estimates[E7_1]` source_column_unresolved: source column unresolved: {'exhibit': 'Table 2', 'panel': 'task 1: sound', 'column': 'X F', 'row': 'f luency', 'page': 19}
- **warn** `estimates[E8_1]` source_column_unresolved: source column unresolved: {'exhibit': 'Table 2', 'panel': 'task 1: sound', 'column': 'X × W F', 'row': 'f luency', 'page': 19}
- **warn** `estimates[E9_1]` source_column_unresolved: source column unresolved: {'exhibit': 'Table 2', 'panel': 'task 1: sound', 'column': 'X F', 'row': 'f lexibility', 'page': 19}
- **warn** `estimates[E10_1]` source_column_unresolved: source column unresolved: {'exhibit': 'Table 2', 'panel': 'task 1: sound', 'column': 'X × W F', 'row': 'f lexibility', 'page': 19}
- **warn** `estimates[E11_1]` source_column_unresolved: source column unresolved: {'exhibit': 'Table 2', 'panel': 'task 1: sound', 'column': 'X F', 'row': 'o riginality', 'page': 19}
- **warn** `estimates[E12_1]` source_column_unresolved: source column unresolved: {'exhibit': 'Table 2', 'panel': 'task 1: sound', 'column': 'X × W F', 'row': 'o riginality', 'page': 19}
- **warn** `estimates[E13_1]` source_column_unresolved: source column unresolved: {'exhibit': 'Table 2', 'panel': 'task 2: book', 'column': 'X F', 'row': 'f luency', 'page': 19}
- **warn** `estimates[E14_1]` source_column_unresolved: source column unresolved: {'exhibit': 'Table 2', 'panel': 'task 2: book', 'column': 'X × W F', 'row': 'f luency', 'page': 19}
- **warn** `estimates[E15_1]` source_column_unresolved: source column unresolved: {'exhibit': 'Table 2', 'panel': 'task 2: book', 'column': 'X F', 'row': 'f lexibility', 'page': 19}
- **warn** `estimates[E16_1]` source_column_unresolved: source column unresolved: {'exhibit': 'Table 2', 'panel': 'task 2: book', 'column': 'X × W F', 'row': 'f lexibility', 'page': 19}
- **warn** `estimates[E17_1]` source_column_unresolved: source column unresolved: {'exhibit': 'Table 2', 'panel': 'task 2: book', 'column': 'X F', 'row': 'o riginality', 'page': 19}
- **warn** `estimates[E18_1]` source_column_unresolved: source column unresolved: {'exhibit': 'Table 2', 'panel': 'task 2: book', 'column': 'X × W F', 'row': 'o riginality', 'page': 19}
- **warn** `estimates[E19_1]` source_column_unresolved: source column unresolved: {'exhibit': 'Table 2', 'panel': 'task 3: phone', 'column': 'X F', 'row': 'f luency', 'page': 19}
- **warn** `estimates[E20_1]` source_column_unresolved: source column unresolved: {'exhibit': 'Table 2', 'panel': 'task 3: phone', 'column': 'X × W F', 'row': 'f luency', 'page': 19}
- **warn** `estimates[E21_1]` source_column_unresolved: source column unresolved: {'exhibit': 'Table 2', 'panel': 'task 3: phone', 'column': 'X F', 'row': 'f lexibility', 'page': 19}
- **warn** `estimates[E21_1]` number_not_in_source_row: mean_ref = 8.89 is not in the cited row “f lexibility” nor its SE row
- **warn** `estimates[E21_1]` number_not_in_source_row: mean_treat = 10.15 is not in the cited row “f lexibility” nor its SE row
- …

## Stability across runs (primary vs r2)

- tasks: 7 of 7 aligned (7 in r2); arms 6 of 6; outcomes 6 of 6
- estimands: 38 in both runs, 0 only here, 0 only in r2
- estimates: 37 stable, 0 with a differing field, 0 without a counterpart in r2, 0 extra in r2
- design cells equal: study 13/14, tasks 27/28, arms 108/112
- design cells over 0 runs and the primary: 133 agree, 19 settled by a majority (uncertainty marker), 0 unsettled (for a coder)

Disagreements:

- `study.focus_topic`: 'productivity' by 2 of 3 readings; also other (1)
- `tasks[1].arms[0].sample_population_type`: 'general_population' by 2 of 3 readings; also other (1)
- `tasks[1].arms[1].sample_population_type`: 'general_population' by 2 of 3 readings; also other (1)
- `tasks[2].arms[0].sample_population_type`: 'general_population' by 2 of 3 readings; also other (1)
- `tasks[2].arms[1].sample_population_type`: 'general_population' by 2 of 3 readings; also other (1)
- `tasks[3].arms[0].sample_population_type`: 'general_population' by 2 of 3 readings; also other (1)
- `tasks[3].arms[1].sample_population_type`: 'general_population' by 2 of 3 readings; also other (1)
- `tasks[4].soc_major_group`: 'not_applicable' by 2 of 3 readings; also None (1)
- `tasks[4].task_embodiment`: None by 2 of 3 readings; also remote (1)
- `tasks[4].arms[0].sample_population_type`: 'general_population' by 2 of 3 readings; also other (1)
- `tasks[4].arms[1].sample_population_type`: 'general_population' by 2 of 3 readings; also other (1)
- `tasks[5].soc_major_group`: 'not_applicable' by 2 of 3 readings; also None (1)
- `tasks[5].task_embodiment`: 'remote' by 2 of 3 readings; also None (1)
- `tasks[5].arms[1].is_agentic`: None by 2 of 3 readings; also False (1)
- `tasks[5].arms[1].ai_measure`: 'experimental_access' by 2 of 3 readings; also None (1)
- `tasks[6].soc_major_group`: 'not_applicable' by 2 of 3 readings; also None (1)
- `tasks[6].task_embodiment`: 'remote' by 2 of 3 readings; also None (1)
- `tasks[6].arms[1].is_agentic`: None by 2 of 3 readings; also False (1)
- `tasks[6].arms[1].ai_measure`: 'experimental_access' by 2 of 3 readings; also None (1)
